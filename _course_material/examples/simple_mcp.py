import time

import network
from machine import Pin
from micro_mcp import MCPServer

# Connect to WiFi (required for network access)
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("Iaac-Wifi", "********")

# Wait for connection
while not wlan.isconnected():
    time.sleep(1)

# Create MCP server
mcp = MCPServer(name="my-server", version="1.0.0")

# Register a tool using decorator
@mcp.tool(
    name="read_temperature",
    description="Read temperature from DHT22 sensor",
    input_schema={
        "type": "object",
        "properties": {
            "pin": {
                "type": "integer",
                "description": "GPIO pin where DHT22 is connected"
            }
        },
        "required": ["pin"]
    }
)
def read_temperature(pin):
    from dht import DHT22
    sensor = DHT22(Pin(pin))
    sensor.measure()
    return {
        "temperature_c": sensor.temperature(),
        "humidity": sensor.humidity()
    }

# Start the server
mcp.run(port=8080)