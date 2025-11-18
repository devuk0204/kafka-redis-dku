from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 특정 필드만 업데이트
def update_user_email(user_id, new_email):
    key = f'user:{user_id}'
    redis_client.hset(key, 'email', new_email)

update_user_email(1, 'newalice@example.com')

# 여러 필드 조회
def get_user_basic_info(user_id):
    key = f'user:{user_id}'
    values = redis_client.hmget(key, ['name', 'email'])
    return {
        'name': values[0],
        'email': values[1]
    }

info = get_user_basic_info(1)
print(info)