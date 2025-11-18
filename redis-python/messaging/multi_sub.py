from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 여러 채널 구독
def multi_channel_subscriber():
    pubsub = redis_client.pubsub()
    pubsub.subscribe('news', 'sports', 'weather')
    
    for message in pubsub.listen():
        if message['type'] == 'message':
            channel = message['channel']
            data = message['data']
            print(f"[{channel}] {data}")
