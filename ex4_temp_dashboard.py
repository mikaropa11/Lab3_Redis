import json
import redis

last_temperatures = {}

r = redis.Redis(
    host="127.0.0.1",
    port=7000,
    decode_responses=True
)

pubsub = r.pubsub()

try:
    pubsub.psubscribe("temp_updates:*")

    print("Dashboard listening to all cities...")

    for message in pubsub.listen():

        if message["type"] != "pmessage":
            continue

        data = json.loads(message["data"])

        city = data["city"]
        temperature = data["temperature"]

        if city in last_temperatures:
            difference = temperature - last_temperatures[city]

            print(
                f"{city}: {temperature:.2f} °C "
                f"({difference:+.2f} °C)"
            )
        else:
            print(
                f"{city}: {temperature:.2f} °C "
                "(first reading)"
            )

        last_temperatures[city] = temperature

except KeyboardInterrupt:
    print("Dashboard stopped.")

finally:
    pubsub.close()
    r.close()
