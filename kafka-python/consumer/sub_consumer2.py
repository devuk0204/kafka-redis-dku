from kafka import KafkaConsumer

consumer = KafkaConsumer(
    bootstrap_servers='localhost:9092',
    group_id='my-group'
)
# 초기 구독
consumer.subscribe(['my-topic'])
# 구독 중인 Topic 확인
print(consumer.subscription())
# 구독 변경
consumer.subscribe(['my-topic', 'my-topic2'])
print(consumer.subscription())
# 구독 해제
consumer.unsubscribe()
print(consumer.subscription())
