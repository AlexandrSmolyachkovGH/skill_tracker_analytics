from unittest.mock import AsyncMock, MagicMock

import pytest


@pytest.fixture
def project_id() -> str:
    return "adc109ab-57df-46d3-a0e9-2340400b8ca8"


@pytest.fixture
def admin_payload() -> dict:
    return {
        "role": "ADMIN",
        "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df1",
    }


@pytest.fixture
def user_payload():
    return {
        "role": "USER",
        "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
    }


@pytest.fixture
def mock_project_stats() -> dict:
    return {
        "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
        "tasks_count": 1,
        "participants_count": 1,
    }


@pytest.fixture
def mock_task_statuses() -> dict:
    return {
        "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
        "status_percentages": {
            "created": 100.0,
            "changed": 100.0,
            "completed": 100.0,
        },
    }


@pytest.fixture
def mock_weekly_completed_tasks() -> dict:
    return {
        "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
        "completed_tasks_by_user": {
            "number_of_completed_tasks": 1,
        },
    }


@pytest.fixture
def mock_average_task_time() -> dict:
    return {
        "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
        "average_completion_time_hours": 1.95,
    }


@pytest.fixture
def mock_docs() -> list[dict]:
    return [
        {
            "_id": "689e00b484ab1a6ea330e2fc",
            "event_id": "237a367d-bce9-4316-9c06-9339859b4417",
            "timestamp": "2025-08-13T17:14:44.799Z",
            "event_type": "project_created",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": None,
            "metadata": None,
        },
        {
            "_id": "689e00b484ab1a6ea330e2fd",
            "event_id": "06f07e06-b3cf-42f1-a6cc-07344bb57b36",
            "timestamp": "2025-08-13T17:14:44.804Z",
            "event_type": "project_member_added",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": None,
            "metadata": None,
        },
        {
            "_id": "689e00b484ab1a6ea330e2fe",
            "event_id": "02a669b8-121c-4f10-8bc7-706983a151cf",
            "timestamp": "2025-08-13T19:16:59.291Z",
            "event_type": "task_status_changed",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": "8b9839c6-4fc1-42e7-a905-6e33ae08eb8e",
            "metadata": None,
        },
        {
            "_id": "689e00b484ab1a6ea330e2ff",
            "event_id": "4bd3e1e6-ef3e-4ae6-b59f-9e386ca1ec3d",
            "timestamp": "2025-08-13T17:18:44.701Z",
            "event_type": "task_created",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": "8b9839c6-4fc1-42e7-a905-6e33ae08eb8e",
            "metadata": None,
        },
        {
            "_id": "689e00b484ab1a6ea330e300",
            "event_id": "14b5b549-b888-42fc-8227-460545f680ae",
            "timestamp": "2025-08-13T19:15:55.726Z",
            "event_type": "task_status_changed",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": "8b9839c6-4fc1-42e7-a905-6e33ae08eb8e",
            "metadata": None,
        },
        {
            "_id": "689e00b484ab1a6ea330e301",
            "event_id": "0282e4e8-e25f-495e-8db5-baf57efd6d6a",
            "timestamp": "2025-08-13T19:15:55.726Z",
            "event_type": "task_completed",
            "project_id": "adc109ab-57df-46d3-a0e9-2340400b8ca8",
            "user_id": "f1e3fdd5-b814-46ca-bb40-9906219b4df8",
            "task_id": "8b9839c6-4fc1-42e7-a905-6e33ae08eb8e",
            "metadata": None,
        },
    ]


@pytest.fixture
def mongo_db_with_mock_docs(
    mock_docs: list[dict],
) -> tuple[MagicMock, MagicMock]:
    collection_mock = MagicMock()
    cursor_mock = AsyncMock()

    cursor_mock.to_list.return_value = mock_docs
    collection_mock.find.return_value = cursor_mock

    mongo_mock = MagicMock()
    mongo_mock.__getitem__.return_value = collection_mock

    return mongo_mock, collection_mock
