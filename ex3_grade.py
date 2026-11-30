from redis.cluster import RedisCluster

rc = RedisCluster(host="localhost", port=7000, decode_responses=True)

#add grades
rc.zadd("{nota}lab1", {"Alice": 7, "Bob": 7, "Charlie":6})
rc.zadd("{nota}lab2", {"Alice": 8, "Bob": 7, "Charlie":7})
rc.zadd("{nota}lab3", {"Alice": 9, "Bob": 8, "Charlie":6})
#compute final grade
rc.zunionstore("{nota}final", {"{nota}lab1": 0.2, "{nota}lab2": 0.2, "{nota}lab3": 0.6})
#show grades
for student, grade in rc.zrange("{nota}final", 0, -1, withscores=True, desc=True):
    print(student, grade)