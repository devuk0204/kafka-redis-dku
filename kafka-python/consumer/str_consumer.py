from kafka import KafkaConsumer

# value_deserializer로 자동 디코딩
consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    #value_deserializer=lambda v: v.decode('utf-8')
)

for message in consumer:
    # 이미 문자열로 변환됨
    print(f"Received: {message.value}")