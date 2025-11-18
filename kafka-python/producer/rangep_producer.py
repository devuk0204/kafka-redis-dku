from kafka import KafkaProducer
import json

class RangePartitioner:
    def __call__(self, key, all_partitions, available):
        if not key:
            return available[0]
        key_str = key.decode('utf-8')
        if key_str[0].upper() < 'N': # A-M: Partition 0, N-Z: Partition 1
            return available[0]
        else:
            return available[1] if len(available) > 1 else available[0]

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    key_serializer=lambda k: k.encode('utf-8'),
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    partitioner=RangePartitioner()
)

users = ['Alice', 'Bob', 'Charlie', 'Mike', 'Nick', 'Zoe']
for user in users:
    future = producer.send('my-topic', key=user, value={'name': user})
    result = future.get(timeout=10)
    print(f"Sent user {user} to Partition {result.partition}")

producer.close()