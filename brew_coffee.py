import time
import random
import uuid

from redis_connection import r

LOCK_NAME = "coffee_machine_lock"
LOCK_EXPIRATION = 1000  

client_id = str(uuid.uuid4())


def acquire_lock():
    return bool(r.set(
        LOCK_NAME,
        client_id,
        nx=True,
        px=LOCK_EXPIRATION
    ))


def release_lock():
    lua_script = """
    if redis.call("GET", KEYS[1]) == ARGV[1] then
        return redis.call("DEL", KEYS[1])
    else
        return 0
    end
    """

    return r.eval(lua_script, 1, LOCK_NAME, client_id)


def brew_coffee():
    # This function simulates a shared resource (coffee machine)
    # that can only be used by a single user (process)
    # at the same time. It takes 300ms to prepare a cup of coffee
    for i in range(3):
        print(".", end=" ", flush=True)
        time.sleep(0.1)
    print("Ready!")


def main():
    while True:
        if acquire_lock():
            brew_coffee()
            release_lock()
        else:
            print("I also need my coffee!")
            time.sleep(0.2)
        time.sleep(0.03)


if __name__ == "__main__":
    main()