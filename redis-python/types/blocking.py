from redis import Redis
import threading
import time

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# Consumer (Blocking)
def consumer():
    print("Consumer: Waiting for tasks...")
    while True:
        # 타임아웃 10초
        result = redis_client.blpop('task_queue', timeout=10)
        if result:
            queue_name, task = result
            print(f"Consumer: Received {task}")
        else:
            print("Consumer: Timeout, no tasks")
            break

# Producer
def producer():
    time.sleep(2)  # 2초 대기
    print("Producer: Sending task1")
    redis_client.rpush('task_queue', 'task1')

# 실행
consumer_thread = threading.Thread(target=consumer)
producer_thread = threading.Thread(target=producer)

consumer_thread.start()
producer_thread.start()

consumer_thread.join()
producer_thread.join()