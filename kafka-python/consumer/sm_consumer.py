from kafka import KafkaConsumer

# 재시작 시 Rebalancing 방지
consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    
    # Static Member ID (고유값)
    group_instance_id='consumer-1',
    
    # Session Timeout 증가
    session_timeout_ms=45000  # 45초
)

# 45초 내 재시작하면 Rebalancing 없음!
for message in consumer:
    print(f"P{message.partition}: {message.value}")