from kafka import KafkaConsumer

def process_batch(messages):
    print(f"Processing {len(messages)} messages")
    # DB 일괄 삽입 등

consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    value_deserializer=lambda v: v.decode('utf-8')
)

batch = []
batch_size = 100

for message in consumer:
    batch.append(message.value)
    
    if len(batch) >= batch_size:
        process_batch(batch)
        batch = []

