import asyncio
import json
from datetime import (
    datetime,
    timedelta,
)
from typing import cast

from aiokafka import AIOKafkaConsumer
from motor.motor_asyncio import (
    AsyncIOMotorDatabase,
)

from app_project_task_report.config import (
    kafka_settings,
)
from custom_exceptions.exceptions import (
    KafkaConsumerException,
    ProjectTaskException,
)
from kafka.consumer_conf import KafkaConsumer
from logger.logger_conf import logger


def init_project_task_consumer() -> KafkaConsumer:
    """
    Consumer initialization with the appropriate settings
    """
    analytics: KafkaConsumer = KafkaConsumer()
    analytics.get_config()
    analytics.add_topic(kafka_settings.PROJECT_ANALYTICS_TOPIC)
    return analytics


async def consume_project_task_data(
    mongo_db: AsyncIOMotorDatabase,
    db_collection: str,
    max_batch_size: int = 100,
    timeout_seconds: int = 3,
) -> None:
    """
    Handler for project-task entities in Kafka.
    """
    collection = mongo_db[db_collection]
    while True:
        analytics = init_project_task_consumer()
        try:
            await analytics.init_consumer()
            analytics.subscribe_topics()
            consumer = analytics.consumer
            consumer = cast(AIOKafkaConsumer, consumer)

            await consumer.start()
            logger.info("Consumer started")

            batch = []
            execution_timer = datetime.now()

            async for msg in consumer:
                try:
                    logger.info(f"{msg.topic} {msg.partition} {msg.value}")
                    event_data = json.loads(msg.value.decode("utf-8"))
                    batch.append(event_data)

                    if len(
                        batch
                    ) >= max_batch_size or datetime.now() - execution_timer > timedelta(
                        seconds=timeout_seconds
                    ):
                        await collection.insert_many(batch)
                        await consumer.commit()
                        batch.clear()
                        execution_timer = datetime.now()

                except ProjectTaskException as e:
                    logger.error(e)
                    raise

        except KafkaConsumerException as e:
            logger.error(f"Consumer error: {e}. Restarting in 3 seconds...")
            await asyncio.sleep(3)

        finally:
            if analytics.consumer:
                await analytics.consumer.stop()
