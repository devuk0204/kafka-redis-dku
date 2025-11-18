from kafka import KafkaProducer
from kafka.errors import KafkaError

producer = KafkaProducer(
    bootstrap_servers='localhost:9999'
)

try:
    future = producer.send('my-topic', b'Hello')
    record_metadata = future.get(timeout=10)
    print(f"Success: {record_metadata.offset}")

except KafkaError as e:
    print(f"Failed to send message: {e}")

finally:
    producer.close()