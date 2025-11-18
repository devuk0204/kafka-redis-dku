from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def process_with_retry(queue_name, max_retries=3):
    while True:
        result = redis_client.brpop(queue_name, timeout=5)
        if not result:
            break
        
        _, task_json = result
        task = json.loads(task_json)
        
        retry_count = task.get('retry_count', 0)
        
        try:
            # 작업 처리
            print(f"Processing: {task}")
            process_task(task)
        except Exception as e:
            retry_count += 1
            
            if retry_count >= max_retries:
                # DLQ로 이동
                print(f"Moving to DLQ: {task}")
                redis_client.lpush('dlq', task_json)
            else:
                # 재시도
                task['retry_count'] = retry_count
                redis_client.lpush(queue_name, json.dumps(task))
                print(f"Retry {retry_count}/{max_retries}")

def process_task(task):
    # 작업 처리 로직
    if task['id'] % 2 == 0:
        raise Exception("Processing failed")

# 사용
redis_client.lpush('tasks', json.dumps({'id': 1}))
redis_client.lpush('tasks', json.dumps({'id': 2}))

process_with_retry('tasks', max_retries=3)