from redis import Redis
import json, threading, time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def worker(worker_id, queue_name):
    print(f"Worker {worker_id} started")
    
    while True:
        result = redis_client.brpop(queue_name, timeout=5)
        
        if result:
            _, task_json = result
            task = json.loads(task_json)
            
            print(f"[Worker {worker_id}] Processing: {task}")
            time.sleep(1)  # 작업 시뮬레이션
            print(f"[Worker {worker_id}] Completed")
        else:
            print(f"[Worker {worker_id}] No tasks, waiting...")
            break

# 여러 워커 실행
workers = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i, 'tasks'))
    t.start()
    workers.append(t)

# 작업 추가
for i in range(10):
    redis_client.lpush('tasks', json.dumps({'id': i}))

for t in workers:
    t.join()