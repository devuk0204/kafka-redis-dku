# str_producer.py
from kafka import KafkaProducer

# value_serializer로 자동 인코딩
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: v.encode('utf-8')
)

# 문자열 그대로 전송 가능
future = producer.send('my-topic', 'Hello Kafka')
record_metadata = future.get(timeout=10)

print(f"Topic: {record_metadata.topic}")
print(f"Partition: {record_metadata.partition}")
print(f"Offset: {record_metadata.offset}")

producer.flush()
producer.close()
