# Pico LED Control Agent

A minimal Google ADK agent that connects to a Raspberry Pi Pico MCP server to control the onboard LED.

## Project Structure

Following Google ADK best practices:
```
agents/
    agent.py      # Main agent with root_agent definition
    .env          # API keys
    __init__.py   # Package initialization
```

## Setup

1. Install dependencies with UV:
```bash
uv sync
```

2. Set your Google API key in `.env`:
```
GOOGLE_API_KEY=your-api-key-here
```

3. Ensure your Pico is running and accessible at `http://172.20.10.2:8080/mcp`

## Usage

Run the agent:
```bash
uv run python agent.py
```

Or use the installed script:
```bash
uv run pico-led-agent
```

Then interact with the agent:
- "Turn on the LED"
- "Turn off the LED"
- "Toggle the LED"

## How it works

The agent uses Google ADK's remote MCP server integration to automatically discover and use the `led_control` tool exposed by your Pico's MCP server. The `root_agent` definition follows Google ADK conventions as the required entry point.