from kafka import KafkaConsumer
import json

# JSON Deserializer
consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

for message in consumer:
    data = message.value
    print(f"User: {data['user_id']}, Action: {data['action']}")