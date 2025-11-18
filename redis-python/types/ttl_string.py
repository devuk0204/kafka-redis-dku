from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# SETEX: 초 단위 TTL
redis_client.setex('session:123', 3600, 'user_data')

# TTL 확인
ttl = redis_client.ttl('session:123')
print(f"TTL: {ttl} seconds")

# SET + EXPIRE 조합
redis_client.set('cache:data', 'some_value')
redis_client.expire('cache:data', 60)

# 밀리초 단위
redis_client.psetex('temp', 5000, '5 seconds')

# TTL 제거
redis_client.persist('cache:data')

# 만료 패턴
import time

redis_client.setex('temp_key', 5, 'expires soon')
print(redis_client.get('temp_key'))  # expires soon
time.sleep(6)
print(redis_client.get('temp_key'))  # None (만료됨)