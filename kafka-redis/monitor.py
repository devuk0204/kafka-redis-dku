from redis import Redis
import time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

while True:
    print("\n" + "="*50)
    print("SYSTEM STATISTICS")
    print("="*50)
    
    # 전체 통계
    total = int(redis_client.get('stats:total') or 0)
    processed = int(redis_client.get('stats:processed') or 0)
    retried = int(redis_client.get('stats:retried') or 0)
    failed = int(redis_client.get('stats:failed') or 0)
    invalid = int(redis_client.get('stats:invalid') or 0)
    
    print(f"\nTotal: {total}")
    print(f"Processed: {processed}")
    print(f"Retried: {retried}")
    print(f"Failed: {failed}")
    print(f"Invalid: {invalid}")
    
    # 타입별
    print("\nBy Type:")
    types = redis_client.hgetall('stats:by_type')
    for task_type, count in types.items():
        print(f"  {task_type}: {count}")
    
    # 우선순위별
    print("\nBy Priority:")
    priorities = redis_client.hgetall('stats:by_priority')
    for priority, count in priorities.items():
        print(f"  {priority}: {count}")
    
    # 큐 상태
    high = redis_client.llen('queue:high')
    default = redis_client.llen('queue:default')
    dlq = redis_client.llen('queue:dlq')
    
    print(f"\nQueues:")
    print(f"  High: {high}")
    print(f"  Default: {default}")
    print(f"  DLQ: {dlq}")
    
    time.sleep(5)