from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers='localhost:9092'
)

# 동기 전송 (전송 완료까지 대기)
future = producer.send('my-topic', b'Hello')
record_metadata = future.get(timeout=10)

print(f"Topic: {record_metadata.topic}")
print(f"Partition: {record_metadata.partition}")
print(f"Offset: {record_metadata.offset}")

producer.close()