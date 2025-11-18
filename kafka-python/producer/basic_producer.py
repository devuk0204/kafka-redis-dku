from kafka import KafkaProducer

# Producer 생성
producer = KafkaProducer(
    bootstrap_servers='localhost:9092'
)

# 여러 메시지 전송
for i in range(10):
    message = f'Message {i}'.encode('utf-8')
    producer.send('my-topic', message)

# 버퍼에 남은 메시지 전송 대기
producer.flush()

print("Kafka message send completed.")

# Producer 종료
producer.close()