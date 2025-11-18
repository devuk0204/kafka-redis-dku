from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 여러 키 설정
redis_client.mset({
    'key1': 'value1',
    'key2': 'value2',
    'key3': 'value3'
})

# 여러 키 조회
values = redis_client.mget(['key1', 'key2', 'key3'])
print(values)  # ['value1', 'value2', 'value3']

# 일부 키가 없는 경우
values = redis_client.mget(['key1', 'nonexistent', 'key3'])
print(values)  # ['value1', None, 'value3']

# MSETNX
result = redis_client.msetnx({
    'key4': 'v4',
    'key5': 'v5'
})
print(result)