from redis.cluster import RedisCluster

r = RedisCluster(
    host="127.0.0.1",
    port=7000,
    decode_responses=True
)