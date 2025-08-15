from app_project_task_report.config import (
    kafka_settings,
    redis_settings,
)


def test_kafka_settings() -> None:
    config = kafka_settings.consumer_config

    assert isinstance(config, dict)
    assert config["bootstrap_servers"] == kafka_settings.ENTRY_POINT


def test_redis_settings() -> None:
    redis_dsn = redis_settings.redis_dsn

    assert isinstance(redis_dsn, str)
    assert redis_dsn.startswith("redis://:")
