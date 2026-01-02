# WiFi Settings
WIFI_SSID = "WiFiSSID"
WIFI_PASSWORD = "WiFiPassword"

# MQTT Broker Settings
MQTT_BROKER = "homeassistant.local"
MQTT_PORT = 1883
MQTT_USER = ""
MQTT_PASSWORD = ""
MQTT_CLIENT_ID = "xiaomi_lightbar_esp32"

# MQTT Topics
MQTT_TOPIC_PREFIX = "xiaomi_lightbar"
MQTT_TOPIC_COMMAND = f"{MQTT_TOPIC_PREFIX}/command"
MQTT_TOPIC_STATE = f"{MQTT_TOPIC_PREFIX}/state"
MQTT_TOPIC_AVAILABILITY = f"{MQTT_TOPIC_PREFIX}/availability"

# Xiaomi Lightbar Remote ID
# This is a 3-byte identifier - use your captured remote ID
# or generate a random one (e.g., 0x123456)
REMOTE_ID = 0x5421FE

# nRF24L01 Pin Configuration (ESP32 VSPI)
# Adjust these pins based on your wiring
PIN_CE = 4      # Chip Enable
PIN_CSN = 5     # Chip Select (directly controls CS line)
PIN_SCK = 18    # SPI Clock
PIN_MOSI = 23   # Master Out Slave In
PIN_MISO = 19   # Master In Slave Out
SPI_ID = 1      # SPI bus (1=HSPI, 2=VSPI - use 1 for compatibility)

# RF Channel (default 6 = 2406 MHz)
# Alternatives: 15, 43, 68
RF_CHANNEL = 6

# Transmission Settings
TX_REPETITIONS = 20  # Number of times to repeat each command
TX_DELAY_MS = 10     # Delay between repetitions in milliseconds
