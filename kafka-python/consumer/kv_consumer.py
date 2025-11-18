from kafka import KafkaConsumer
import json

# Key와 Value 모두 Deserializer 지정
consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    #key_deserializer=lambda k: k.decode('utf-8'),
    #value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

for message in consumer:
    print(f"Key: {message.key}")
    print(f"Value: {message.value}")