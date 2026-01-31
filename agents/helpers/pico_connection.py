"""
Pico MCP Connection Helper

Provides a standardized way to connect to Raspberry Pi Pico MCP servers
via USB serial using the stdio transport bridge.
"""

import os
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StdioConnectionParams,
    StdioServerParameters
)


def create_pico_toolset(serial_port=None):
    """
    Create an MCP toolset for connecting to a Raspberry Pi Pico.

    This function sets up the complete connection chain:
    1. Reads serial port from environment or uses default
    2. Locates the serial_bridge.py script
    3. Configures stdio transport with the bridge
    4. Returns a ready-to-use McpToolset

    Args:
        serial_port (str, optional): Serial port path. If None, uses PICO_SERIAL_PORT
                                     environment variable or defaults to "/dev/tty.usbmodem*"

    Returns:
        McpToolset: Configured MCP toolset ready to use with Google ADK Agent

    Example:
        ```python
        from helpers import create_pico_toolset

        # Use default configuration
        pico_tools = create_pico_toolset()

        # Override serial port
        pico_tools = create_pico_toolset(serial_port="/dev/tty.usbmodem14101")

        # Use in agent
        root_agent = Agent(
            model=LiteLlm(model="anthropic/claude-haiku-4-5-20251001"),
            name="my_pico_agent",
            tools=[pico_tools]
        )
        ```

    Environment Variables:
        PICO_SERIAL_PORT: Default serial port if not specified in function call
    """
    # Determine serial port
    port = serial_port or os.getenv("PICO_SERIAL_PORT", "/dev/tty.usbmodem*")

    # Locate serial bridge script (now in same helpers directory)
    bridge_script = os.path.join(os.path.dirname(__file__), "serial_bridge.py")

    # Configure MCP toolset with stdio transport
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command="python3",
                args=[bridge_script, port]
            )
        )
    )