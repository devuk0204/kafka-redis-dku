from kafka import KafkaProducer

class RoundRobinPartitioner:
    def __init__(self):
        self.counter = 0
    def __call__(self, key, all_partitions, available):
        partition = available[self.counter % len(available)]
        self.counter += 1
        return partition

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: v.encode('utf-8'),
    partitioner=RoundRobinPartitioner()
)

for i in range(10):
    future = producer.send('my-topic2', f'Message {i}')
    result = future.get(timeout=10)
    print(f"Sent Message {i} to Partition {result.partition}")

producer.close()