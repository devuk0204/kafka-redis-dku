# Kafka Topic 생성
kafka-topics.sh --create \
  --topic work-events \
  --bootstrap-server localhost:9092 \
  --partitions 3 \
  --replication-factor 1

# Topic 확인
kafka-topics.sh --list \
  --bootstrap-server localhost:9092