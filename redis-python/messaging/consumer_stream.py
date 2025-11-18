from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Consumer Group 생성
try:
    redis_client.xgroup_create('mystream', 'mygroup', id='0', mkstream=True)
except:
    pass

# Consumer로 읽기
messages = redis_client.xreadgroup(
    'mygroup',
    'consumer1',
    {'mystream': '>'},
    count=10
)

for stream_name, stream_messages in messages:
    for msg_id, data in stream_messages:
        print(f"Processing: {data}")
        # ACK
        redis_client.xack('mystream', 'mygroup', msg_id)