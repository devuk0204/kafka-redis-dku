from kafka import KafkaConsumer

def process_topic1(value):
    print(f"Processing my-topic: {value}")

def process_topic2(value):
    print(f"Processing my-topic2: {value}")

consumer = KafkaConsumer(
    'my-topic', 'my-topic2',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    value_deserializer=lambda v: v.decode('utf-8')
)

for message in consumer:
    if message.topic == 'my-topic':
        process_topic1(message.value)
    elif message.topic == 'my-topic2':
        process_topic2(message.value)