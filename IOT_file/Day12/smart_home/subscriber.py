import paho.mqtt.client as mqtt
from database import insert_sensor_data

intensity = None
temperature = None


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT Broker")

    client.subscribe("sensor/ldr")
    client.subscribe("sensor/lm35")


def on_message(client, userdata, msg):
    global intensity, temperature

    value = float(msg.payload.decode())

    if msg.topic == "sensor/ldr":
        intensity = value
        print("LDR Intensity:", intensity)

    elif msg.topic == "sensor/lm35":
        temperature = value
        print("LM35 Temperature:", temperature)

    if intensity is not None and temperature is not None:

        insert_sensor_data(intensity, temperature)

        print("Data saved in MySQL")

        intensity = None
        temperature = None


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="smart_home_subscriber"
)

client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)

print("Waiting for sensor data...")

client.loop_forever()