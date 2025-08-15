from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Request,
    status,
)
from pydantic import ValidationError

from app_project_task_report.schemes.ProjectTaskScheme import (
    AverageTaskCompletionTime,
    ProjectStats,
    ProjectTaskStatuses,
    WeeklyCompletedTasks,
)
from app_project_task_report.services.project_task_report import (
    project_task_service,
)
from app_project_task_report.utils.auth import verify_token_with_cache

router = APIRouter()


@router.get(
    path="/project/{project_id}/stats/",
    response_model=ProjectStats,
    description="Get all project",
    status_code=status.HTTP_200_OK,
)
async def get_project_stats(
    project_id: str,
    request: Request,
    user_payload: dict = Depends(verify_token_with_cache),  # noqa: B008
) -> ProjectStats:
    project_stats = await project_task_service.get_project_stats(
        mongo_db=request.app.state.mongo_tool.mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )
    if not project_stats:
        raise HTTPException(
            detail="Content not found or not accessible",
            status_code=status.HTTP_404_NOT_FOUND,
        )

    try:
        return ProjectStats.model_validate(project_stats)

    except ValidationError as e:
        raise HTTPException(
            detail="Content not found",
            status_code=status.HTTP_404_NOT_FOUND,
        ) from e


@router.get(
    path="/project/{project_id}/task-statuses/",
    response_model=ProjectTaskStatuses,
    description="Get statuses of tasks in the project",
    status_code=status.HTTP_200_OK,
)
async def get_task_statuses(
    project_id: str,
    request: Request,
    user_payload: dict = Depends(verify_token_with_cache),  # noqa: B008
) -> ProjectTaskStatuses:
    task_statuses = await project_task_service.get_task_statuses(
        mongo_db=request.app.state.mongo_tool.mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )
    if not task_statuses:
        raise HTTPException(
            detail="Content not found or not accessible",
            status_code=status.HTTP_404_NOT_FOUND,
        )

    try:
        return ProjectTaskStatuses.model_validate(task_statuses)

    except ValidationError as e:
        raise HTTPException(
            detail="Content not found",
            status_code=status.HTTP_404_NOT_FOUND,
        ) from e


@router.get(
    path="/project/{project_id}/weekly-completed-tasks/",
    response_model=WeeklyCompletedTasks,
    description="Get only completed tasks for the last week",
    status_code=status.HTTP_200_OK,
)
async def get_weekly_completed_tasks(
    project_id: str,
    request: Request,
    user_payload: dict = Depends(verify_token_with_cache),  # noqa: B008
) -> WeeklyCompletedTasks:
    completed_tasks = await project_task_service.get_weekly_completed_tasks(
        mongo_db=request.app.state.mongo_tool.mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )
    if not completed_tasks:
        raise HTTPException(
            detail="Content not found or not accessible",
            status_code=status.HTTP_404_NOT_FOUND,
        )

    try:
        return WeeklyCompletedTasks.model_validate(completed_tasks)

    except ValidationError as e:
        raise HTTPException(
            detail="Content not found",
            status_code=status.HTTP_404_NOT_FOUND,
        ) from e


@router.get(
    path="/project/{project_id}/average-task-time/",
    response_model=AverageTaskCompletionTime,
    description="Get average time for tasks completion in the project",
    status_code=status.HTTP_200_OK,
)
async def get_average_task_completion_time(
    project_id: str,
    request: Request,
    user_payload: dict = Depends(verify_token_with_cache),  # noqa: B008
) -> AverageTaskCompletionTime:
    completed_tasks = await project_task_service.get_average_task_time(
        mongo_db=request.app.state.mongo_tool.mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )
    if not completed_tasks:
        raise HTTPException(
            detail="Content not found or not accessible",
            status_code=status.HTTP_404_NOT_FOUND,
        )

    try:
        return AverageTaskCompletionTime.model_validate(completed_tasks)

    except ValidationError as e:
        raise HTTPException(
            detail="Content not found",
            status_code=status.HTTP_404_NOT_FOUND,
        ) from e
