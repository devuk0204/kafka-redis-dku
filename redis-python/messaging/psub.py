from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 패턴으로 구독
def pattern_subscriber():
    pubsub = redis_client.pubsub()
    
    # 'user:*' 패턴 구독
    pubsub.psubscribe('user:*')
    
    for message in pubsub.listen():
        if message['type'] == 'pmessage':
            pattern = message['pattern']
            channel = message['channel']
            data = message['data']
            print(f"[{pattern}] {channel}: {data}")