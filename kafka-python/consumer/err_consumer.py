from kafka import KafkaConsumer
from kafka.errors import KafkaError
import logging

def process_message(value):
    pass

def send_to_dlq(message):
    pass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    value_deserializer=lambda v: v.decode('utf-8'),
    enable_auto_commit=False
)

try:
    for message in consumer:
        try:
            process_message(message.value)
            consumer.commit()
        except ValueError as e:
            logger.error(f"Processing error: {e}")
            send_to_dlq(message)
            consumer.commit()
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
except KafkaError as e:
    logger.error(f"Kafka error: {e}")
finally:
    consumer.close()

