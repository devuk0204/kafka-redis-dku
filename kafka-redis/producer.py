from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

task_types = ['email', 'sms', 'report', 'backup', 'cleanup']
priorities = ['high', 'normal', 'low']

print("Generating events...")

for i in range(20):
    event = {
        'task_id': f'task_{i}',
        'type': random.choice(task_types),
        'priority': random.choice(priorities),
        'data': {
            'user_id': f'user{random.randint(1, 5)}',
            'value': random.randint(1, 100)
        },
        'timestamp': time.time()
    }
    
    producer.send('work-events', event)
    print(f"Sent: {event['task_id']} ({event['type']}, {event['priority']})")
    time.sleep(0.5)

producer.flush()
producer.close()
print("Done!")