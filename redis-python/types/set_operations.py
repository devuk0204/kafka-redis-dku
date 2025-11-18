from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 집합 생성
redis_client.sadd('set1', 'a', 'b', 'c', 'd')
redis_client.sadd('set2', 'c', 'd', 'e', 'f')

# 교집합
inter = redis_client.sinter('set1', 'set2')
print(f"Intersection: {inter}") 

# 합집합
union = redis_client.sunion('set1', 'set2')
print(f"Union: {union}")  

# 차집합
diff = redis_client.sdiff('set1', 'set2')
print(f"Difference: {diff}") 

# 결과 저장
redis_client.sinterstore('result', 'set1', 'set2')