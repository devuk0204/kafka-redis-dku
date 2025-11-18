from redis import Redis
import json, time, random

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

QUEUES = ['queue:high', 'queue:default']
MAX_RETRIES = 3

def process_task(task):
    print(f"Processing {task['task_id']} ({task['type']})...")
    time.sleep(1)
    
    return {
        'task_id': task['task_id'],
        'type': task['type'],
        'status': 'completed',
        'processed_at': time.time(),
        'data': task.get('data', {})
    }

def save_result(task_id, result):
    result_key = f'result:{task_id}'
    redis_client.hset(result_key, mapping={
        'status': result['status'],
        'type': result['type'],
        'processed_at': result['processed_at'],
        'data': json.dumps(result['data'])
    })
    redis_client.expire(result_key, 3600)
    redis_client.zadd('results:completed', {task_id: result['processed_at']})

print("Worker started")

while True:
    result = redis_client.brpop(QUEUES, timeout=5)
    
    if not result:
        print("No tasks, waiting...")
        continue
    
    queue_name, task_json = result
    task = json.loads(task_json)
    
    try:
        # 처리
        result = process_task(task)
        save_result(task['task_id'], result)
        redis_client.incr('stats:processed')
        print(f"Completed: {task['task_id']}")
        
    except Exception as e:
        retry_count = task.get('retry_count', 0)
        
        if retry_count < MAX_RETRIES:
            # 재시도
            task['retry_count'] = retry_count + 1
            redis_client.lpush(queue_name, json.dumps(task))
            redis_client.incr('stats:retried')
            print(f"Retry {retry_count + 1}/{MAX_RETRIES}: {task['task_id']}")
        else:
            # DLQ 이동
            redis_client.lpush('queue:dlq', json.dumps({
                'task': task,
                'error': str(e)
            }))
            redis_client.incr('stats:failed')
            print(f"DLQ: {task['task_id']} (max retries exceeded)")