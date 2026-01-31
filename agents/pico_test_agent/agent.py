"""
Pico Test Agent
A Google ADK agent that connects to a Raspberry Pi Pico MCP server
to control I/O devices (LEDs, temperature sensor, etc.)
"""

from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

# Import Pico connection helper
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from helpers import create_pico_toolset

# Load environment variables
load_dotenv()

# Create Pico MCP toolset (uses PICO_SERIAL_PORT env var if set)
pico_tools = create_pico_toolset()

# Define the root agent (required entry point for Google ADK)
root_agent = Agent(
    model=LiteLlm(model="anthropic/claude-haiku-4-5"),
    name="pico_test_agent",
    description="Agent that controls a Raspberry Pi Pico's onboard LED via MCP as well as other test tools.",
    instruction="""
    You are a helpful assistant that controls I/O devices connected to a Raspberry Pi Pico.

    Available tools:
    - read_temperature: Get temperature and humidity from DHT11 sensor
    - led_onboard: Control the onboard LED (on/off/toggle)
    - led_external: Control the external LED on GP02 (on/off/toggle)
    - buzzer_beep: Make the buzzer on GP04 beep for 0.05 seconds

    Important guidelines:
    - Execute tool calls and trust the results - if a tool returns success, the operation worked
    - After completing a multi-step task, summarize what you did once and stop
    - When a task is done, it's done - move on. Don't repeat yourself, don't apologize.
    - Be concise and confident in your responses
    """,
    tools=[pico_tools]
)

def main():
    """Entry point for running the agent"""
    root_agent.cli()
