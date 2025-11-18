from kafka import KafkaConsumer
from kafka.consumer.subscription_state import ConsumerRebalanceListener

class MyListener(ConsumerRebalanceListener):
    def on_partitions_revoked(self, revoked): 
        print(f"Revoked: {revoked}")
        # Offset Commit, 리소스 정리
    
    def on_partitions_assigned(self, assigned):
        print(f"Assigned: {assigned}")
        # 초기화 작업

consumer = KafkaConsumer(
    bootstrap_servers='localhost:9092',
    group_id='my-group',
    enable_auto_commit=False
)

consumer.subscribe(['my-topic'], listener=MyListener())

for message in consumer:
    print(f"P{message.partition}: {message.value}")