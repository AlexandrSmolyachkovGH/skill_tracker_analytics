import json

import httpx
from fastapi import (
    HTTPException,
    Request,
    status,
)

from app_project_task_report.config import (
    auth_service_settings,
    redis_settings,
)


async def verify_token_with_cache(request: Request) -> dict:
    redis = request.app.state.redis
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid Authorization header",
        )

    token = auth_header.split(" ", 1)[1]

    cached_payload = await redis.get(f"{redis_settings.TOKEN_PREFIX}{token}")
    if cached_payload:
        return json.loads(cached_payload)

    async with httpx.AsyncClient() as client:
        resp = await client.get(
            auth_service_settings.AUTH_URI,
            headers={"Authorization": f"Bearer {token}"},
        )

    if resp.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    data = resp.json()
    payload = data["payload"]

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Auth service returned no payload",
        )

    await redis.setex(
        f"{redis_settings.TOKEN_PREFIX}{token}",
        redis_settings.TOKEN_LIFETIME,
        json.dumps(payload),
    )

    return payload
