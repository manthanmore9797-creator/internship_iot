import paho.mqtt.client as mqtt
import random
import time

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.connect("localhost", 1883, 60)

client.loop_start()

try:

    while True:

        intensity = random.randint(100, 1000)
        temperature = round(random.uniform(20, 40), 2)

        client.publish("sensor/ldr", str(intensity))
        client.publish("sensor/lm35", str(temperature))

        print("Intensity:", intensity)
        print("Temperature:", temperature)

        time.sleep(5)

except KeyboardInterrupt:
    print("Publisher stopped")

finally:
    client.loop_stop()
    client.disconnect()