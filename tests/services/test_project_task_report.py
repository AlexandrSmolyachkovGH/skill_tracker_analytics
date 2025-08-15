from unittest.mock import (
    AsyncMock,
    MagicMock,
)

import pytest

from app_project_task_report.services.project_task_report import (
    project_task_service,
)


@pytest.mark.asyncio
async def test_get_docs(
    mongo_db_with_mock_docs: tuple[MagicMock, MagicMock],
    mock_docs: list[dict],
    project_id: str,
) -> None:
    mongo_db, collection_mock = mongo_db_with_mock_docs

    result = await project_task_service.get_docs(
        mongo_db,
        project_id,
    )

    assert result == mock_docs
    collection_mock.find.assert_called_once_with(
        {"project_id": project_id},
    )


def test_base_verification(
    mock_docs: list[dict],
    user_payload: dict,
    admin_payload: dict,
) -> None:
    user_with_docs = project_task_service.base_verification(
        docs=mock_docs,
        user_payload=user_payload,
    )
    assert user_with_docs is True

    admin_with_docs = project_task_service.base_verification(
        docs=mock_docs,
        user_payload=admin_payload,
    )
    assert admin_with_docs is True

    user_without_docs = project_task_service.base_verification(
        docs=None,
        user_payload=user_payload,
    )
    assert user_without_docs is False


def test_process_project_stats(
    user_payload: dict,
    mock_docs: list[dict],
    project_id: str,
    mock_project_stats: dict,
):
    result = project_task_service.process_project_stats(
        docs=mock_docs,
        project_id=project_id,
        user_payload=user_payload,
    )
    assert result == mock_project_stats


@pytest.mark.asyncio
async def test_get_project_stats(
    mongo_db_with_mock_docs: AsyncMock,
    project_id: str,
    user_payload: dict,
    mock_project_stats: dict,
) -> None:
    mongo_db, _ = mongo_db_with_mock_docs

    project_stats = await project_task_service.get_project_stats(
        mongo_db=mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )
    assert project_stats == mock_project_stats


def test_process_task_statuses(
    user_payload: dict,
    mock_docs: list[dict],
    project_id: str,
    mock_task_statuses: dict,
) -> None:
    result = project_task_service.process_task_statuses(
        docs=mock_docs,
        project_id=project_id,
        user_payload=user_payload,
    )
    assert result == mock_task_statuses


@pytest.mark.asyncio
async def test_get_task_statuses(
    mongo_db_with_mock_docs: AsyncMock,
    project_id: str,
    user_payload: dict,
    mock_task_statuses: dict,
) -> None:
    mongo_db, _ = mongo_db_with_mock_docs

    task_statuses = await project_task_service.get_task_statuses(
        mongo_db=mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )

    assert task_statuses == mock_task_statuses


def test_process_weekly_completed_tasks(
    user_payload: dict,
    mock_docs: list[dict],
    project_id: str,
    mock_weekly_completed_tasks: dict,
) -> None:
    result = project_task_service.process_weekly_completed_tasks(
        docs=mock_docs,
        project_id=project_id,
        user_payload=user_payload,
    )
    assert result == mock_weekly_completed_tasks


@pytest.mark.asyncio
async def test_get_weekly_completed_tasks(
    mongo_db_with_mock_docs: AsyncMock,
    project_id: str,
    user_payload: dict,
    mock_weekly_completed_tasks: dict,
) -> None:
    mongo_db, _ = mongo_db_with_mock_docs

    completed_tasks = await project_task_service.get_weekly_completed_tasks(
        mongo_db=mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )

    assert completed_tasks == mock_weekly_completed_tasks


def test_process_average_task_time(
    user_payload: dict,
    mock_docs: list[dict],
    project_id: str,
    mock_average_task_time: dict,
) -> None:
    result = project_task_service.process_average_task_time(
        docs=mock_docs,
        project_id=project_id,
        user_payload=user_payload,
    )
    assert result == mock_average_task_time


@pytest.mark.asyncio
async def test_get_average_task_time(
    mongo_db_with_mock_docs: AsyncMock,
    project_id: str,
    user_payload: dict,
    mock_average_task_time: dict,
) -> None:
    mongo_db, _ = mongo_db_with_mock_docs

    avg_task_time = await project_task_service.get_average_task_time(
        mongo_db=mongo_db,
        project_id=project_id,
        user_payload=user_payload,
    )

    assert avg_task_time == mock_average_task_time
