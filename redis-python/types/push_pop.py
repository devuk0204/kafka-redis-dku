from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 왼쪽에 추가
redis_client.lpush('mylist', 'first')
redis_client.lpush('mylist', 'second')

# 오른쪽에 추가
redis_client.rpush('mylist', 'third')
redis_client.rpush('mylist', 'fourth')

# 왼쪽에서 제거
item = redis_client.lpop('mylist')
print(item)  # second

# 오른쪽에서 제거
item = redis_client.rpop('mylist')
print(item)  # fourth

# 여러 개 한 번에 추가
redis_client.rpush('queue', 'task1', 'task2', 'task3')