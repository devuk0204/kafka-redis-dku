from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Pipeline 사용
pipe = redis_client.pipeline()

pipe.set('key1', 'value1')
pipe.set('key2', 'value2')
pipe.set('key3', 'value3')
pipe.get('key1')
pipe.get('key2')

# 일괄 실행
results = pipe.execute()
print(results)
# [True, True, True, 'value1', 'value2']