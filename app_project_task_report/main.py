from contextlib import asynccontextmanager
from typing import AsyncIterator

import aioredis
import uvicorn
from fastapi import FastAPI

from app_project_task_report.config import redis_settings
from app_project_task_report.routers.project_task_report import router
from app_project_task_report.utils.msg_creator import msg_creator
from connections.mongo import MongoTool


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    mongo_tool = MongoTool()
    mongo_tool.mongo_init()
    app.state.mongo_tool = mongo_tool

    app.state.redis = await aioredis.from_url(
        redis_settings.redis_dsn,
        decode_responses=True,
    )

    try:
        yield
    finally:
        app.state.mongo_tool.close()
        await app.state.redis.close()


app = FastAPI(lifespan=lifespan)
app.include_router(router, prefix="/api")


@app.get("/", tags=["root"])
async def root() -> dict:
    return {
        "title": msg_creator.get_root_title(),
        "description": msg_creator.get_root_description(),
        "paths": {
            "swagger": "/docs",
            "redoc": "/redoc",
        },
    }


if __name__ == "__main__":
    uvicorn.run(
        "app_project_task_report.main:app",
        host="localhost",
        port=8003,
    )
