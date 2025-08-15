from datetime import (
    datetime,
    timedelta,
    timezone,
)

from motor.motor_asyncio import AsyncIOMotorDatabase

from app_project_task_report.config import mongo_settings
from logger.logger_conf import logger


class ProjectTaskService:
    async def get_docs(
        self,
        mongo_db: AsyncIOMotorDatabase,
        project_id: str,
    ) -> list:
        """
        Retrieve all docs from mongodb for relevant project
        """
        collection = mongo_db[mongo_settings.MONGO_COLLECTION]
        cursor = collection.find({"project_id": str(project_id)})
        docs = await cursor.to_list(length=None)
        logger.info(f"{docs}")
        return docs

    def base_verification(
        self,
        docs: list[dict],
        user_payload: dict,
    ) -> bool:
        """
        Check user access to documents in mongo
        """
        if not docs:
            return False

        if user_payload["role"] == "USER":
            return any(
                user_payload["user_id"] == doc["user_id"] for doc in docs
            )

        return True

    async def get_project_stats(
        self,
        mongo_db: AsyncIOMotorDatabase,
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        docs = await self.get_docs(mongo_db, project_id)

        project_stats = self.process_project_stats(
            docs=docs,
            project_id=project_id,
            user_payload=user_payload,
        )
        return project_stats

    def process_project_stats(
        self,
        docs: list[dict],
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        """
        Process docs from mongodb to calculate project statistics
        """
        if not self.base_verification(docs, user_payload):
            return None

        tasks = [doc for doc in docs if doc["event_type"] == "task_created"]
        tasks_count = len(tasks)

        participants = [
            doc for doc in docs if doc["event_type"] == "project_member_added"
        ]

        participants_count = len(participants)

        return {
            "project_id": project_id,
            "tasks_count": tasks_count,
            "participants_count": participants_count,
        }

    async def get_task_statuses(
        self,
        mongo_db: AsyncIOMotorDatabase,
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        docs = await self.get_docs(mongo_db, project_id)

        task_statuses = self.process_task_statuses(
            docs=docs,
            project_id=project_id,
            user_payload=user_payload,
        )
        return task_statuses

    def process_task_statuses(
        self,
        docs: list[dict],
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        """
        Process docs from mongodb to calculate task-status statistics
        """
        if not self.base_verification(docs, user_payload):
            return None

        created_tasks = [
            doc for doc in docs if doc["event_type"] == "task_created"
        ]
        tasks_changed = [
            doc["task_id"]
            for doc in docs
            if doc["event_type"] == "task_status_changed"
        ]
        unique_task_changed = set(tasks_changed)
        completed_tasks = [
            doc for doc in docs if doc["event_type"] == "task_completed"
        ]
        if len(created_tasks) > 0:
            created_percent = 100
            changed_percent = (
                len(unique_task_changed) / len(created_tasks) * 100
            )
            completed_percent = len(completed_tasks) / len(created_tasks) * 100

        else:
            created_percent, changed_percent, completed_percent = 0, 0, 0

        return {
            "project_id": project_id,
            "status_percentages": {
                "created": created_percent,
                "changed": round(changed_percent),
                "completed": round(completed_percent),
            },
        }

    async def get_weekly_completed_tasks(
        self,
        mongo_db: AsyncIOMotorDatabase,
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        docs = await self.get_docs(mongo_db, project_id)

        completed_tasks = self.process_weekly_completed_tasks(
            docs=docs,
            project_id=project_id,
            user_payload=user_payload,
        )
        return completed_tasks

    def process_weekly_completed_tasks(
        self,
        docs: list[dict],
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        """
        Process docs from mongodb to calculate weekly completed tasks
        """
        if not self.base_verification(docs, user_payload):
            return None

        week_ago = datetime.now(timezone.utc) - timedelta(days=7)
        completed_tasks = []
        for doc in docs:
            if doc["event_type"] != "task_completed":
                continue

            ts = datetime.fromisoformat(
                doc["timestamp"].replace("Z", "+00:00")
            )
            if ts >= week_ago:
                completed_tasks.append(doc)

        return {
            "project_id": project_id,
            "completed_tasks_by_user": {
                "number_of_completed_tasks": len(completed_tasks),
            },
        }

    async def get_average_task_time(
        self,
        mongo_db: AsyncIOMotorDatabase,
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        docs = await self.get_docs(mongo_db, project_id)

        completed_tasks = self.process_average_task_time(
            docs=docs,
            project_id=project_id,
            user_payload=user_payload,
        )
        return completed_tasks

    def process_average_task_time(
        self,
        docs: list[dict],
        project_id: str,
        user_payload: dict,
    ) -> dict | None:
        """
        Process docs to calculate average completion task time
        """
        if not self.base_verification(docs, user_payload):
            return None

        completed_tasks = [
            doc for doc in docs if doc["event_type"] == "task_completed"
        ]

        durations = []

        for completed_doc in completed_tasks:
            completed_ts = datetime.fromisoformat(
                completed_doc["timestamp"].replace("Z", "+00:00")
            )

            created_doc = next(
                (
                    doc
                    for doc in docs
                    if doc["event_type"] == "task_created"
                    and doc["task_id"] == completed_doc["task_id"]
                ),
                None,
            )

            if created_doc:
                created_ts = datetime.fromisoformat(
                    created_doc["timestamp"].replace("Z", "+00:00")
                )
                durations.append(
                    (completed_ts - created_ts).total_seconds() / 3600
                )

        avg_hours = (
            round(sum(durations) / len(durations), 2) if durations else 0
        )
        return {
            "project_id": project_id,
            "average_completion_time_hours": avg_hours,
        }


project_task_service = ProjectTaskService()
