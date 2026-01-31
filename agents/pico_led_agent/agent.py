"""
Pico LED Control Agent
A minimal Google ADK agent that connects to a Raspberry Pi Pico MCP server
to control the onboard LED.
"""

import os
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

# Load environment variables
load_dotenv()

# MCP server configuration
PICO_MCP_URL = "http://172.20.10.2:8080/mcp"

# Configure remote MCP toolset
pico_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=PICO_MCP_URL
    )
)

# Define the root agent (required entry point for Google ADK)
root_agent = Agent(
    model="gemini-2.0-flash-exp",
    name="pico_led_agent",
    description="Agent that controls a Raspberry Pi Pico's onboard LED via MCP",
    instruction="You are a helpful assistant that can control a Raspberry Pi Pico's onboard LED. "
                "Use the led_control tool to turn the LED on, off, or toggle it based on user requests.",
    tools=[pico_tools]
)


def main():
    """Main interaction loop for the agent"""
    print("Pico LED Control Agent")
    print("=" * 50)
    print(f"Connected to MCP: {PICO_MCP_URL}")
    print("Type 'quit' to exit")
    print("=" * 50)

    session = root_agent.new_session()

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break

        if not user_input:
            continue

        try:
            response = session.run(user_input)
            print(f"\nAgent: {response.content}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()