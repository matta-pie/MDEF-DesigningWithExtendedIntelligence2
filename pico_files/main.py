"""
Example usage of Micro-MCP library for Raspberry Pi Pico 2 W

This file demonstrates how to use the Micro-MCP library to create
a custom MCP server with your own tools and resources.

This version uses USB serial communication instead of WiFi/HTTP.
"""

import json
import time

from machine import Pin

from mcp_server import MCPServer

# Initialize MCP Server
mcp = MCPServer(name="pico2w-iot-server", version="1.0.0")

# Onboard LED
led_onboard = Pin("LED", Pin.OUT)

@mcp.tool(
    name="led_onboard",
    description="Control the onboard LED on the Pico 2 W",
    input_schema={
        "type": "object",
        "properties": {
            "state": {
                "type": "string",
                "enum": ["on", "off", "toggle"],
                "description": "LED state to set"
            }
        },
        "required": ["state"]
    }
)
def led_onboard_control(state):
    """Control the onboard LED"""
    if state == "on":
        led_onboard.on()
        return {"status": "success", "led_state": "on"}
    elif state == "off":
        led_onboard.off()
        return {"status": "success", "led_state": "off"}
    elif state == "toggle":
        led_onboard.toggle()
        return {"status": "success", "led_state": "toggled"}


# External LED on GP02
led_external = Pin(2, Pin.OUT)

@mcp.tool(
    name="led_external",
    description="Control the external LED connected to GPIO2 (GP02)",
    input_schema={
        "type": "object",
        "properties": {
            "state": {
                "type": "string",
                "enum": ["on", "off", "toggle"],
                "description": "LED state to set"
            }
        },
        "required": ["state"]
    }
)
def led_external_control(state):
    """Control the external LED on GP02"""
    if state == "on":
        led_external.on()
        return {"status": "success", "led_state": "on"}
    elif state == "off":
        led_external.off()
        return {"status": "success", "led_state": "off"}
    elif state == "toggle":
        led_external.toggle()
        return {"status": "success", "led_state": "toggled"}


# Buzzer on GP04
buzzer = Pin(4, Pin.OUT)

@mcp.tool(
    name="buzzer_beep",
    description="Make the buzzer connected to GPIO4 (GP04) beep for 0.1 seconds",
    input_schema={
        "type": "object",
        "properties": {}
    }
)
def buzzer_beep():
    """Make the buzzer on GP04 beep for 0.1 seconds"""
    buzzer.on()
    time.sleep(0.1)
    buzzer.off()
    return {"status": "success", "action": "beeped", "duration_seconds": 0.5}



# DHT11 Temperature & Humidity Sensor on GPIO3

@mcp.tool(
    name="read_temperature",
    description="Read temperature and humidity from DHT11 sensor connected to GPIO3",
    input_schema={
        "type": "object",
        "properties": {}
    }
)
def read_temperature():
    """Read DHT11 sensor on GPIO3"""
    try:
        from dht import DHT11
        sensor = DHT11(Pin(3))
        sensor.measure()
        return {
            "status": "success",
            "temperature_c": sensor.temperature(),
            "humidity_percent": sensor.humidity(),
            "sensor_type": "DHT11",
            "gpio_pin": 3
        }
    except OSError as e:
        return {
            "status": "error",
            "error": str(e),
            "message": "Failed to read DHT11 sensor. Check wiring and connections."
        }


# Main execution
if __name__ == "__main__":
    import sys
    print("Starting MCP server over USB serial...", file=sys.stderr)
    # Start the MCP server in stdio mode (USB serial)
    mcp.run_stdio()



# # Example 2: Register GPIO read tool
# @mcp.tool(
#     name="read_gpio",
#     description="Read the digital state of a GPIO pin",
#     input_schema={
#         "type": "object",
#         "properties": {
#             "pin": {
#                 "type": "integer",
#                 "description": "GPIO pin number (0-28)",
#                 "minimum": 0,
#                 "maximum": 28
#             }
#         },
#         "required": ["pin"]
#     }
# )
# def read_gpio(pin):
#     """Read a GPIO pin"""
#     try:
#         gpio = Pin(pin, Pin.IN)
#         value = gpio.value()
#         return {
#             "pin": pin,
#             "value": value,
#             "state": "HIGH" if value else "LOW"
#         }
#     except Exception as e:
#         return {"error": str(e)}

# # Example 3: Register GPIO write tool
# @mcp.tool(
#     name="write_gpio",
#     description="Set a GPIO pin to HIGH or LOW",
#     input_schema={
#         "type": "object",
#         "properties": {
#             "pin": {
#                 "type": "integer",
#                 "description": "GPIO pin number (0-28)",
#                 "minimum": 0,
#                 "maximum": 28
#             },
#             "state": {
#                 "type": "string",
#                 "enum": ["HIGH", "LOW"],
#                 "description": "Pin state to set"
#             }
#         },
#         "required": ["pin", "state"]
#     }
# )
# def write_gpio(pin, state):
#     """Write to a GPIO pin"""
#     try:
#         gpio = Pin(pin, Pin.OUT)
#         value = 1 if state == "HIGH" else 0
#         gpio.value(value)
#         return {
#             "pin": pin,
#             "state": state,
#             "success": True
#         }
#     except Exception as e:
#         return {"error": str(e)}

# # Example 4: Register PWM control tool
# @mcp.tool(
#     name="set_pwm",
#     description="Set PWM duty cycle on a pin (for LED brightness, motor speed, etc.)",
#     input_schema={
#         "type": "object",
#         "properties": {
#             "pin": {
#                 "type": "integer",
#                 "description": "GPIO pin number",
#                 "minimum": 0,
#                 "maximum": 28
#             },
#             "duty": {
#                 "type": "integer",
#                 "description": "PWM duty cycle (0-65535)",
#                 "minimum": 0,
#                 "maximum": 65535
#             },
#             "frequency": {
#                 "type": "integer",
#                 "description": "PWM frequency in Hz (default: 1000)",
#                 "default": 1000
#             }
#         },
#         "required": ["pin", "duty"]
#     }
# )
# def set_pwm(pin, duty, frequency=1000):
#     """Set PWM on a pin"""
#     try:
#         from machine import PWM
#         pwm = PWM(Pin(pin))
#         pwm.freq(frequency)
#         pwm.duty_u16(duty)
#         return {
#             "pin": pin,
#             "duty": duty,
#             "frequency": frequency,
#             "success": True
#         }
#     except Exception as e:
#         return {"error": str(e)}

# # Example 5: Register a tool programmatically (without decorator)
# def get_system_info():
#     """Get system information"""
#     import binascii
#     import gc

#     from machine import unique_id
    
#     return {
#         "device": "Raspberry Pi Pico 2 W",
#         "device_id": binascii.hexlify(unique_id()).decode(),
#         "free_memory": gc.mem_free(),
#         "allocated_memory": gc.mem_alloc(),
#         "uptime_ms": time.ticks_ms()
#     }

# mcp.register_tool(
#     name="system_info",
#     description="Get Pico 2 W system information and status",
#     input_schema={"type": "object", "properties": {}},
#     handler=get_system_info
# )

# # Example 6: Register a resource (for data that can be read)
# @mcp.resource(
#     uri="device://pico2w/status",
#     name="Device Status",
#     description="Current device status information",
#     mime_type="application/json"
# )
# def device_status_resource():
#     """Provide device status as a resource"""
#     import gc
#     return json.dumps({
#         "led_state": "on" if led.value() else "off",
#         "memory_free": gc.mem_free(),
#         "uptime_ms": time.ticks_ms()
#     })

