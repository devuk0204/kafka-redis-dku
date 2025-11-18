from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

redis_client.set('counter', 0) # 카운터 초기화

redis_client.incr('counter') # 1 증가/감소
redis_client.incr('counter') 
redis_client.decr('counter')


redis_client.incrby('counter', 10) # 지정 값만큼
redis_client.decrby('counter', 5)   
result = redis_client.get('counter')
print(result)  # 6

redis_client.set('price', 10.5) # 실수 연산
redis_client.incrbyfloat('price', 2.3)  # 12.8
