from redis import Redis
import threading, time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Subscriber
def subscriber():
    pubsub = redis_client.pubsub()
    pubsub.subscribe('news')
    
    print("Subscriber: Listening...")
    for message in pubsub.listen():
        if message['type'] == 'message':
            print(f"Received: {message['data']}")

# Publisher
def publisher():
    time.sleep(1)  # Subscriber 준비 대기
    for i in range(5):
        redis_client.publish('news', f'News {i}')
        print(f"Published: News {i}")
        time.sleep(1)

# 실행
sub_thread = threading.Thread(target=subscriber)
pub_thread = threading.Thread(target=publisher)

sub_thread.start()
pub_thread.start()

pub_thread.join()