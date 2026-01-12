import json
import paho.mqtt.client as mqtt

BROKER = "172.30.30.19"
PORT = 1883

USERNAME = "iotbull"
PASSWORD = "Nhb;ls<sr-3"

client = mqtt.Client()


client.username_pw_set(USERNAME, PASSWORD)

client.connect(BROKER, PORT, 60)

data = {
    "type": "temperature",
    "value": 24.7
}

client.publish("test/devprog/sensor1", json.dumps(data))
client.disconnect()
