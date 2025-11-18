from redis import Redis
import json
import functools

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def cache(ttl=3600):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 캐시 키
            key = f"{func.__name__}:{args}:{kwargs}"
            
            # 캐시 확인
            cached = redis_client.get(key)
            if cached:
                return json.loads(cached)
            
            # 함수 실행
            result = func(*args, **kwargs)
            redis_client.setex(key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator

@cache(ttl=3600)
def get_product(product_id):
    print(f"DB query: {product_id}")
    return {'id': product_id, 'name': f'Product{product_id}'}

# 사용
product = get_product(1)  # DB query
product = get_product(1)  # Cache hit