from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings


class BaseConfig(BaseSettings):
    class Config:
        env_file = Path(__file__).resolve().parent.parent / ".env"
        env_file_encoding = "utf-8"
        extra = "allow"


class MongoSettings(BaseConfig):
    MONGO_HOST: str
    MONGO_PORT: str
    MONGO_DB_NAME: str
    MONGO_COLLECTION: str
    MONGO_INITDB_ROOT_USERNAME: str
    MONGO_INITDB_ROOT_PASSWORD: SecretStr
    ME_CONFIG_BASICAUTH_USERNAME: str
    ME_CONFIG_BASICAUTH_PASSWORD: SecretStr
    PROJECT_TASK_COLLECTION: str


class KafkaSettings(BaseConfig):
    ENTRY_POINT: str
    PROJECT_ANALYTICS_TOPIC: str

    @property
    def consumer_config(self) -> dict:
        return {
            "bootstrap_servers": self.ENTRY_POINT,
            "auto_offset_reset": "earliest",
            # "group_id": "analytics_group",
            "group_id": f"analytics_group_{int(__import__('time').time())}",
            "enable_auto_commit": False,
            "max_poll_records": 100,
            "session_timeout_ms": 10000,
        }


class AuthSettings(BaseConfig):
    AUTH_URI: str


class RedisSettings(BaseConfig):
    REDIS_HOST: str
    REDIS_PORT: int
    REDIS_PASSWORD: SecretStr
    TOKEN_LIFETIME: int
    TOKEN_PREFIX: str

    @property
    def redis_dsn(self) -> str:
        password = self.REDIS_PASSWORD.get_secret_value()
        return f"redis://:{password}@{self.REDIS_HOST}:{self.REDIS_PORT}/0"


mongo_settings = MongoSettings()
kafka_settings = KafkaSettings()
auth_service_settings = AuthSettings()
redis_settings = RedisSettings()
