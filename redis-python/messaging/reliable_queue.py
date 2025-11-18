from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def reliable_dequeue(queue_name, processing_queue):
    task_json = redis_client.brpoplpush(
        queue_name, 
        processing_queue, 
        timeout=0
    )
    return json.loads(task_json)

def complete_task(processing_queue, task):
    task_json = json.dumps(task)
    redis_client.lrem(processing_queue, 1, task_json)

def requeue_failed(processing_queue, main_queue):
    while True:
        task_json = redis_client.rpoplpush(processing_queue, main_queue)
        if not task_json:
            break

# 사용
redis_client.lpush('tasks', json.dumps({'id': 1}))

task = reliable_dequeue('tasks', 'processing')
print(f"Processing: {task}")

complete_task('processing', task)

# 실패 시 재큐잉
# requeue_failed('processing', 'tasks')

