from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Read-through: 캐시 없으면 자동으로 DB 조회
def get_user(user_id):
    key = f'user:{user_id}'
    
    # 1. 캐시 확인
    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)
    
    # 2. DB 조회
    user = fetch_from_db(user_id)
    
    # 3. 캐시 저장
    redis_client.setex(key, 3600, json.dumps(user))
    return user

def fetch_from_db(user_id):
    return {'id': user_id, 'name': f'User{user_id}'}