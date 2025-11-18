from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# SET/GET
redis_client.set('name', 'Redis')
name = redis_client.get('name')
print(name)  # Redis

# 존재하지 않는 키
result = redis_client.get('nonexistent')
print(result)  # None

# NX/XX 옵션
redis_client.set('key1', 'value1', nx=True)  # 없을 때만
redis_client.set('key1', 'value2', xx=True)  # 있을 때만
result = redis_client.get('key1')
print(result)  # value1