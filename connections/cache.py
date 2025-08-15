import aioredis

from app_project_task_report.config import redis_settings


async def get_redis() -> aioredis.Redis:
    return await aioredis.from_url(
        redis_settings.redis_dsn,
        decode_responses=True,
    )
