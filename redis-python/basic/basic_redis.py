from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

redis_client.set('user:1:name', 'Alice')
redis_client.set('user:1:age', '30')
redis_client.set('user:2:name', 'Bob')
redis_client.set('user:2:age', '25')

# 데이터 조회
user1_name = redis_client.get('user:1:name')
user1_age = redis_client.get('user:1:age')

print(f"User 1: {user1_name}, Age: {user1_age}")

# 키 삭제
redis_client.delete('user:1:name')
keys = redis_client.keys('user:*')
print(f"keys after deletion: {keys}")


# 연결 종료
redis_client.close()