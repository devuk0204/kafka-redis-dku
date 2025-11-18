from redis import Redis

# Redis 연결
redis_client = Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True  # 문자열 자동 디코딩
)

# 연결 확인
print(redis_client.ping())