import time
import uuid

from redis_connection import r

LOCK_NAME = "coffee_machine_lock"
LOCK_EXPIRATION = 15 


def acquire_lock(client_id):
    return r.set(
        LOCK_NAME,
        client_id,
        nx=True,
        ex=LOCK_EXPIRATION
    )


# DELEX and IFEQ implementation 
# def release_lock(client_id):
#     return r.execute_command(
#         "DELEX",
#         LOCK_NAME,
#         "IFEQ",
#         client_id
#     )

def release_lock(client_id):
    lua_script = """
    if redis.call("GET", KEYS[1]) == ARGV[1] then
        return redis.call("DEL", KEYS[1])
    else
        return 0
    end
    """

    return r.eval(lua_script, 1, LOCK_NAME, client_id)

def brew_coffee(client_id):
    print(f"{client_id} is brewing coffee...")

    time.sleep(5)

    print(f"{client_id} finished brewing coffee!")


def main():
    client_id = str(uuid.uuid4())

    print(f"Client {client_id} wants coffee.")

    try:
        if acquire_lock(client_id):
            print("Lock acquired!")

            try:
                brew_coffee(client_id)
            finally:
                if release_lock(client_id):
                    print("Lock released.")
                else:
                    print("Lock expired or ownership lost.")

        else:
            print("Coffee machine is busy! Try again later.")

    finally:
        r.close()


if __name__ == "__main__":
    main()
