from kafka import KafkaProducer
from kafka.partitioner import DefaultPartitioner

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    key_serializer=lambda k: k.encode('utf-8'),
    value_serializer=lambda v: v.encode('utf-8')
)

# 어느 Partition으로 갈지 확인
partitioner = DefaultPartitioner()
num_partitions = 3

keys = ['user1', 'user2', 'user3', 'user1']
for key in keys:
    partition = partitioner(
        key.encode('utf-8'),
        all_partitions=list(range(num_partitions)),
        available=list(range(num_partitions))
    )
    print(f"Key: {key} -> Partition: {partition}")

producer.close()