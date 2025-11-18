from kafka import KafkaProducer
import json

# Key와 Value 모두 Serializer 지정
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    key_serializer=lambda k: k.encode('utf-8'),
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Key와 Value 함께 전송
producer.send(
    'my-topic',
    key='user1',
    value={'action': 'login', 'time': '10:00'}
)

producer.close()