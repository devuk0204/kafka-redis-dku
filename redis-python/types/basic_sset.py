from redis import Redis

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

# 요소 추가
redis_client.zadd('leaderboard2', {
    'player1': 100,
    'player2': 85,
    'player3': 92
})

# 오름차순 조회
players = redis_client.zrange('leaderboard2', 0, -1)
print(players)  

# Score와 함께
players_with_scores = redis_client.zrange('leaderboard2', 0, -1, withscores=True)
print(players_with_scores)

# 내림차순 (순위표)
top_players = redis_client.zrevrange('leaderboard2', 0, -1, withscores=True)
print(top_players)