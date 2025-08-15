import json
from unittest.mock import (
    AsyncMock,
    MagicMock,
    patch,
)

import pytest
from fastapi import Request

from app_project_task_report.config import redis_settings
from app_project_task_report.utils.auth import verify_token_with_cache


@pytest.mark.asyncio
async def test_verify_token_from_cache() -> None:
    redis_mock = AsyncMock()
    payload = {"user_id": 123}
    redis_mock.get.return_value = json.dumps(payload)

    request = AsyncMock(spec=Request)
    request.headers = {"Authorization": "Bearer testtoken"}
    request.app.state.redis = redis_mock

    result = await verify_token_with_cache(request)

    redis_mock.get.assert_awaited_once_with(
        f"{redis_settings.TOKEN_PREFIX}testtoken"
    )
    assert result == payload


@pytest.mark.asyncio
async def test_verify_token_no_cache_calls_auth() -> None:
    redis_mock = AsyncMock()
    redis_mock.get.return_value = None

    request = AsyncMock(spec=Request)
    request.headers = {"Authorization": "Bearer testtoken"}
    request.app.state.redis = redis_mock

    auth_response_mock = MagicMock()
    auth_response_mock.status_code = 200
    auth_response_mock.json.return_value = {"payload": {"user_id": 123}}

    with patch(
        "app_project_task_report.utils.auth.httpx.AsyncClient"
    ) as client_mock:
        client_instance = AsyncMock()
        client_instance.get.return_value = auth_response_mock
        client_mock.return_value.__aenter__.return_value = client_instance

        result = await verify_token_with_cache(request)

    redis_mock.setex.assert_awaited_once()
    assert result == {"user_id": 123}
