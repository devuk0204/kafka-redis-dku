from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 메시지 추가
message_id = redis_client.xadd('mystream', {
    'user': 'alice',
    'action': 'login'
})
print(f"Added: {message_id}")

# 메시지 읽기
messages = redis_client.xread({'mystream': '0'}, count=10)

for stream_name, stream_messages in messages:
    for msg_id, data in stream_messages:
        print(f"[{msg_id}] {data}")