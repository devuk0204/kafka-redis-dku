from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def get_result(task_id):
    # 작업 결과
    result = redis_client.hgetall(f'result:{task_id}')
    if result:
        result['task_id'] = task_id  # task_id 추가
        result['data'] = json.loads(result['data'])
        return result
    return None

def get_completed_tasks(limit=10):
    # 최근 완료 작업
    task_ids = redis_client.zrevrange('results:completed', 0, limit-1)
    
    results = []
    for tid in task_ids:
        result = get_result(tid)
        if result:  # None이 아닐 때만 추가
            results.append(result)
    
    return results

# 조회
result = get_result('task_0')
if result:
    print("Task result:", result)
else:
    print("No result found for task_0")

print("\nRecent 5:")
completed = get_completed_tasks(5)
if completed:
    for r in completed:
        print(f"  {r['task_id']}: {r['status']}")
else:
    print("No completed tasks yet")