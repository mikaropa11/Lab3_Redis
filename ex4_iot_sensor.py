import sys
import time
import json
import random
from datetime import datetime

from ex4_redis_connection import r

def main():
    if len(sys.argv) != 2:
        print("Usage: python iot_sensor.py <city>")
        sys.exit(1)

    city = sys.argv[1].lower()
    channel = f"temp_updates:{city}"

    temperature = random.uniform(10, 30)

    try:
        while True:
            temperature += random.uniform(-1, 1)

            message = {
                "city": city,
                "temperature": round(temperature, 2),
                "timestamp": datetime.now().isoformat()
            }

            # Publish through the cluster client.
            r.publish(channel, json.dumps(message))

            print(f"{city}: {temperature:.2f} °C")

            time.sleep(30)

    except KeyboardInterrupt:
        print("Sensor stopped.")

    finally:
        r.close()


if __name__ == "__main__":
    main()
