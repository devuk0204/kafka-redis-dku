from redis import Redis
import json, time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def schedule_task(task, delay_seconds):
    execute_at = time.time() + delay_seconds
    task_json = json.dumps(task)
    redis_client.zadd('delayed_queue', {task_json: execute_at})
    print(f"Scheduled in {delay_seconds}s: {task}")

def get_ready_tasks():
    now = time.time()
    results = redis_client.zrangebyscore(
        'delayed_queue', 
        0, 
        now, 
        withscores=True
    )
    ready_tasks = []
    for task_json, execute_at in results:
        task = json.loads(task_json)
        ready_tasks.append(task)
        redis_client.zrem('delayed_queue', task_json)
    return ready_tasks

# 사용
schedule_task({'action': 'send_reminder'}, delay_seconds=5)
schedule_task({'action': 'cleanup'}, delay_seconds=10)

time.sleep(6)
ready = get_ready_tasks()
print(f"Ready tasks: {ready}")