from redis.cluster import RedisCluster

rc = RedisCluster(host="localhost", port=7000, decode_responses=True)

for n in range(1,1001):
    rc.set(n,n)
