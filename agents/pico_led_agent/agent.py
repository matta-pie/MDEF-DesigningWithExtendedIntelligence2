"""
Pico LED Control Agent
A minimal Google ADK agent that connects to a Raspberry Pi Pico MCP server
to control the onboard LED.
"""

import os
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StdioConnectionParams,
    StdioServerParameters
)

# Load environment variables
load_dotenv()

# MCP server configuration for USB serial
PICO_SERIAL_PORT = os.getenv("PICO_SERIAL_PORT", "/dev/tty.usbmodem*")
BRIDGE_SCRIPT = os.path.join(os.path.dirname(__file__), "..", "serial_bridge.py")

# Configure MCP toolset using stdio transport with serial bridge
pico_tools = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="python3",
            args=[BRIDGE_SCRIPT, PICO_SERIAL_PORT]
        )
    )
)

# Define the root agent (required entry point for Google ADK)
root_agent = Agent(
    model=LiteLlm(model="anthropic/claude-haiku-4-5-20251001"),
    name="pico_led_agent",
    description="Agent that controls a Raspberry Pi Pico's onboard LED via MCP",
    instruction="You are a helpful assistant that can control a Raspberry Pi Pico's onboard LED. "
                "Use the led_control tool to turn the LED on, off, or toggle it based on user requests.",
    tools=[pico_tools]
)

def main():
    """Entry point for running the agent"""
    root_agent.cli()
