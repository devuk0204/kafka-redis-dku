from redis import Redis
import functools

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def rate_limit(limit=10, window=60):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user_id, *args, **kwargs):
            key = f'rate:{func.__name__}:{user_id}'
            
            current = redis_client.get(key)
            if current is None:
                redis_client.setex(key, window, 1)
            elif int(current) >= limit:
                raise Exception("Rate limit exceeded")
            else:
                redis_client.incr(key)
            
            return func(user_id, *args, **kwargs)
        return wrapper
    return decorator

@rate_limit(limit=5, window=60)
def api_call(user_id, data):
    print(f"API call for {user_id}: {data}")
    return {"status": "success"}

# 사용
try:
    api_call('user123', {'action': 'test'})
except Exception as e:
    print(f"Error: {e}")