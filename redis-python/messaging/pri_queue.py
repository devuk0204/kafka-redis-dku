from redis import Redis
import json, time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def enqueue_priority(task, priority): # 우선순위와 함께 추가
    task_id = f"task:{time.time()}"
    task_data = json.dumps(task)
    
    redis_client.zadd('priority_queue', {task_data: priority}) # Score로 우선순위 지정
    print(f"Enqueued [Priority {priority}]: {task}")


def dequeue_priority(): # 가장 높은 우선순위 작업 가져오기
    result = redis_client.zpopmin('priority_queue', 1)
    if result:
        task_json, priority = result[0]
        return json.loads(task_json), priority
    return None, None

# 사용
enqueue_priority({'type': 'email', 'to': 'user@example.com'}, priority=3)
enqueue_priority({'type': 'urgent', 'alert': 'critical'}, priority=1)
enqueue_priority({'type': 'report', 'id': 123}, priority=5)

task, priority = dequeue_priority()
print(f"Processing [Priority {priority}]: {task}")