# Redis 실행 확인
redis-cli ping

# 기존 데이터 초기화
redis-cli FLUSHDB

# Key 확인
redis-cli KEYS '*'