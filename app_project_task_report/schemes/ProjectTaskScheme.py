from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class AnalyticsEventType(str, Enum):
    PROJECT_CREATED = "project_created"
    PROJECT_MEMBER_ADDED = "project_member_added"
    TASK_CREATED = "task_created"
    TASK_STATUS_CHANGED = "task_status_changed"
    TASK_COMPLETED = "task_completed"


class AnalyticsEvent(BaseModel):
    event_id: str
    timestamp: datetime
    event_type: AnalyticsEventType
    project_id: str
    user_id: str
    task_id: str | None = None
    metadata: dict | None = None


class ProjectStats(BaseModel):
    project_id: str
    tasks_count: int
    participants_count: int


class ProjectTaskStatuses(BaseModel):
    project_id: str
    status_percentages: dict[str, float]


class WeeklyCompletedTasks(BaseModel):
    project_id: str
    completed_tasks_by_user: dict[str, int]


class AverageTaskCompletionTime(BaseModel):
    project_id: str
    average_completion_time_hours: float
