import asyncio

from app_project_task_report.config import mongo_settings
from connections.mongo import MongoTool
from kafka.utils.project_task_handler import consume_project_task_data
from logger.logger_conf import logger


async def run_consumer() -> None:
    mongo_tool = MongoTool()
    mongo_tool.mongo_init()
    logger.info("mongo initialized")

    try:
        await consume_project_task_data(
            mongo_db=mongo_tool.mongo_db,
            db_collection=mongo_settings.PROJECT_TASK_COLLECTION,
        )
    finally:
        mongo_tool.close()


if __name__ == "__main__":
    asyncio.run(run_consumer())
