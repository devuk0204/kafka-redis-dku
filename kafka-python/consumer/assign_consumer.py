from kafka import KafkaConsumer, TopicPartition

consumer = KafkaConsumer(
    bootstrap_servers='localhost:9092',
    group_id='my-group'
)

# 특정 Partition 직접 할당
tp1 = TopicPartition('my-topic', 0)
tp2 = TopicPartition('my-topic', 1)
consumer.assign([tp1, tp2])

# 현재 할당된 Partition 확인
print(consumer.assignment())

# Partition 재할당 (1번만)
consumer.assign([tp1])
print(consumer.assignment())

# Partition 해제
consumer.assign([])
print(consumer.assignment())

