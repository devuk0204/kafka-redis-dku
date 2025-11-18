from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 요소 추가
redis_client.sadd('fruits', 'apple', 'banana', 'cherry')

# 모든 요소 조회
members = redis_client.smembers('fruits')
print(members)  

# 요소 개수
count = redis_client.scard('fruits')
print(f"Count: {count}")

# 존재 확인
exists = redis_client.sismember('fruits', 'apple')
print(exists)

# 요소 제거
redis_client.srem('fruits', 'banana')

# 랜덤 요소 조회
random_item = redis_client.srandmember('fruits')
print(random_item)

# 랜덤 요소 제거
popped = redis_client.spop('fruits')
print(popped)