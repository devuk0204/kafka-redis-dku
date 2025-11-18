from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 필드 설정
redis_client.hset('user:1', 'name', 'Alice')
redis_client.hset('user:1', 'email', 'alice@example.com')
redis_client.hset('user:1', 'age', 30)

# 필드 조회
name = redis_client.hget('user:1', 'name')
print(name) 

# 모든 필드 조회
user = redis_client.hgetall('user:1')
print(user)

# 여러 필드 한 번에 설정
redis_client.hset('user:2', mapping={
    'name': 'Bob',
    'email': 'bob@example.com',
    'age': 25
})