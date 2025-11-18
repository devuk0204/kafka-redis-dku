from redis import Redis
import uuid, time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def acquire_lock(resource, ttl=10):
    lock_key = f'lock:{resource}'
    lock_value = str(uuid.uuid4())
    
    # 락 획득 시도
    acquired = redis_client.set(lock_key, lock_value, nx=True, ex=ttl)
    
    if acquired:
        return lock_value
    return None

def release_lock(resource, lock_value):
    lock_key = f'lock:{resource}'
    
    # 자신이 획득한 락인지 확인 후 해제
    if redis_client.get(lock_key) == lock_value:
        redis_client.delete(lock_key)
        return True
    return False

# 사용
lock_value = acquire_lock('resource1', ttl=10)
if lock_value:
    try:
        # 임계 영역
        print("Working on resource...")
        time.sleep(10)
    finally:
        release_lock('resource1', lock_value)