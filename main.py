import json
import paho.mqtt.client as mqtt

# ---- НАСТРОЙКИ ----

BROKER = "172.30.30.19"
PORT = 1883

USERNAME = "iotbull"      # ← логин EMQX
PASSWORD = "Nhb;ls<sr-3"  # ← пароль EMQX

TOPIC = "test/devprog/sensor1"
# TOPIC = "iotbull/temperature"

CLIENT_ID = "mqtt_server_1"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Подключён к MQTT брокеру")
        client.subscribe(TOPIC)
        print(f"📡 Подписка на: {TOPIC}")
    else:
        print("❌ Ошибка подключения, rc =", rc)

def on_disconnect(client, userdata, rc):
    print("⚠️ Отключён от брокера, rc =", rc)

def on_message(client, userdata, msg):
    payload = msg.payload.decode("utf-8")
    print(f"\n📩 Топик: {msg.topic}")
    print(f"📦 Сообщение: {payload}")

    try:
        data = json.loads(payload)
    except json.JSONDecodeError:
        data = payload

    handle_message(msg.topic, data)

# ---- BUSINESS LOGIC ----

def handle_message(topic, data):
    print("🔧 Обработка данных:", data)

    if isinstance(data, dict):
        if data.get("type") == "temperature":
            value = data.get("value")
            print(f"🌡 Температура: {value}")

# ---- MAIN ----

def main():
    client = mqtt.Client(
        client_id=CLIENT_ID,
        clean_session=False
    )


    client.username_pw_set(USERNAME, PASSWORD)


    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect

    # Автопереподключение
    client.reconnect_delay_set(min_delay=1, max_delay=30)

    # Подключение
    client.connect(BROKER, PORT, keepalive=60)

    print("🚀 MQTT сервер запущен и ждёт сообщения...")
    client.loop_forever()

if __name__ == "__main__":
    main()
