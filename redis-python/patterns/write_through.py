from redis import Redis
import json

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def update_user(user_id, data):
    key = f'user:{user_id}'
    
    # 1. DB 업데이트
    save_to_db(user_id, data)
    
    # 2. 캐시 업데이트
    redis_client.setex(key, 3600, json.dumps(data))

def save_to_db(user_id, data):
    print(f"Saved user {user_id} to DB")