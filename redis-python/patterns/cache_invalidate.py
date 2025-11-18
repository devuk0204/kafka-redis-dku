from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 특정 캐시 삭제
def invalidate_cache(key):
    redis_client.delete(key)

# 패턴으로 삭제
def invalidate_pattern(pattern):
    keys = redis_client.keys(pattern)
    if keys:
        redis_client.delete(*keys)

# 사용
invalidate_cache('user:1')
invalidate_pattern('user:*')