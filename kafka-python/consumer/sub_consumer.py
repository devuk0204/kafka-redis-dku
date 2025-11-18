from kafka import KafkaConsumer

# Consumer 생성 및 Topic 구독
consumer = KafkaConsumer(
    bootstrap_servers='localhost:9092',
    group_id='my-group-1'  # Consumer Group ID
)

consumer.subscribe(['my-topic', 'my-topic2'])

# 메시지 소비 (무한 스트리밍)
for message in consumer:
    print(f"Received: {message.value}")