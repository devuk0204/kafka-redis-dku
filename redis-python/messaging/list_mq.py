from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Producer
def enqueue(queue_name, task):
    task_json = json.dumps(task)
    redis_client.lpush(queue_name, task_json)
    print(f"Enqueued: {task}")

# Consumer
def dequeue(queue_name, timeout=0):
    result = redis_client.brpop(queue_name, timeout=timeout)
    if result:
        _, task_json = result
        return json.loads(task_json)
    return None

# 사용
enqueue('tasks', {'type': 'email', 'to': 'user@example.com'})
enqueue('tasks', {'type': 'sms', 'to': '+1234567890'})

task = dequeue('tasks')
print(f"Processing: {task}")