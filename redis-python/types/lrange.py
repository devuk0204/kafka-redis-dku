from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 리스트 생성
redis_client.delete('numbers')
redis_client.rpush('numbers', *range(1, 11))

# 전체 조회
all_items = redis_client.lrange('numbers', 0, -1)
print(all_items)  # ['1', '2', ..., '10']

# 범위 조회
items = redis_client.lrange('numbers', 0, 4)
print(items)  # ['1', '2', '3', '4', '5']

# 리스트 길이
length = redis_client.llen('numbers')
print(f"Length: {length}")  # 10

# 인덱스로 조회
item = redis_client.lindex('numbers', 0)
print(item)  # 1