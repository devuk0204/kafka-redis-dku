from kafka import KafkaProducer
import json
# JSON Serializer
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)
# Dictionary를 JSON으로 전송
data = {
    'user_id': 'user1',
    'action': 'login',
    'timestamp': '2025-01-01T00:00:00'
}
future = producer.send('my-topic', data)
record_metadata = future.get(timeout=10)
print(f"Partition: {record_metadata.partition}")
producer.close()
