from kafka import KafkaProducer

def on_success(record_metadata):
    print(f"Success: {record_metadata.topic}-{record_metadata.partition}:{record_metadata.offset}")

def on_error(exception):
    print(f"Error: {exception}")

producer = KafkaProducer(
    bootstrap_servers='localhost:9092'
)

# 비동기 전송 + 콜백
producer.send('my-topic', b'Hello') \
    .add_callback(on_success) \
    .add_errback(on_error)

producer.flush()

producer.close()