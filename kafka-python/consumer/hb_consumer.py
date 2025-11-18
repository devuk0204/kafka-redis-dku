from kafka import KafkaConsumer

def process_quickly(message):
    pass

consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    
    # Session Timeout
    # Heartbeat 없으면 Consumer 죽은 것으로 간주
    session_timeout_ms=10000,  # 10초
    
    # Heartbeat 간격 (session_timeout의 1/3 권장)
    heartbeat_interval_ms=3000,  # 3초
    
    # Max Poll Interval
    # poll() 호출 간격 제한, 초과 시 제거
    max_poll_interval_ms=300000  # 5분
)

# poll()을 주기적으로 호출해야 함
for message in consumer:
    process_quickly(message)