from kafka import KafkaProducer
from kafka.partitioner.default import DefaultPartitioner

class CustomPartitioner:
    def __call__(self, key, all_partitions, available):
        if key == b'vip':
            return 0  # VIP는 항상 Partition 0
        
        # 나머지는 기본 로직
        key_hash = hash(key)
        return (key_hash % len(available))

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    key_serializer=lambda k: k.encode('utf-8'),
    value_serializer=lambda v: v.encode('utf-8'),
    partitioner=CustomPartitioner()
)

future = producer.send('my-topic', key='vip', value='VIP data')
metadata = future.get(timeout=10)
print(f"[VIP] Partition={metadata.partition}")

producer.close()