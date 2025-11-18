from kafka import KafkaConsumer
from redis import Redis
import json

consumer = KafkaConsumer(
    'work-events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    group_id='redis-bridge',
    auto_offset_reset='earliest'
)

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def validate_task(task):
    required = ['task_id', 'type', 'priority']
    for field in required:
        if field not in task:
            return False, f"Missing: {field}"
    
    if task['priority'] not in ['high', 'normal', 'low']:
        return False, "Invalid priority"
    
    return True, None

print("Bridge started")

for message in consumer:
    task = message.value
    
    # JSON 검증
    valid, error = validate_task(task)
    if not valid:
        redis_client.lpush('queue:dlq', json.dumps({'task': task, 'error': error}))
        redis_client.incr('stats:invalid')
        print(f"[DLQ] {task.get('task_id', 'unknown')}: {error}")
        continue
    
    # priority 기반 라우팅
    queue = 'queue:high' if task['priority'] == 'high' else 'queue:default'
    redis_client.lpush(queue, json.dumps(task))
    
    # 이벤트 별 통계
    redis_client.hincrby('stats:by_type', task['type'], 1)
    redis_client.hincrby('stats:by_priority', task['priority'], 1)
    redis_client.incr('stats:total')
    
    print(f"[OK] {task['task_id']} → {queue}")