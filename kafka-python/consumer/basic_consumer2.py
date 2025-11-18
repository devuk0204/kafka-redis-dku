from kafka import KafkaConsumer

# Consumer 생성 및 Topic 구독
consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group-1'  # Consumer Group ID
)

# 메시지 소비 (무한 스트리밍)
for message in consumer:
    print(f"Received: {message.value}")