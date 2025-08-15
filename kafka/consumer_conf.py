from aiokafka import AIOKafkaConsumer
from aiokafka.errors import KafkaError

from app_project_task_report.config import kafka_settings


class KafkaConsumer:
    def __init__(self) -> None:
        self.consumer: AIOKafkaConsumer | None = None
        self.topics: list[str] | None = None

    def get_config(self, new_conf: dict | None = None) -> dict:
        """
        Get consumer configuration
        """
        if new_conf is None:
            return kafka_settings.consumer_config
        return new_conf

    def add_topic(self, topic: str) -> list[str]:
        """
        Add a topic to the topic collection.
        """
        if self.topics is None:
            self.topics = []
            self.topics.append(topic)
        else:
            self.topics.append(topic)
        return self.topics

    def subscribe_topics(self) -> None:
        """
        Subscribe new topics to Kafka.
        """
        if self.topics is None:
            raise KafkaError("Kafka consumer has no topics")

        if self.consumer is None:
            raise KafkaError("Kafka consumer not initialized")

        self.consumer.subscribe(self.topics)

    async def init_consumer(
        self,
        new_conf: dict | None = None,
    ) -> None:
        conf = self.get_config(new_conf)
        self.consumer = AIOKafkaConsumer(**conf)
