# Exposing your Pico web server with Cloudflare Tunnel

Your Raspberry Pi Pico runs a small HTTP server (e.g. the MCP server on port 8080). **The Pico cannot run Cloudflare Tunnel** — it has no full OS and very limited RAM. Instead, you run **cloudflared on another machine** on the same network and have it forward traffic to the Pico.

## Architecture

```
Internet → Cloudflare → cloudflared (on your PC/Pi) → Pico IP:8080
```

- **Pico**: stays as-is, server on port 8080, connected to WiFi (same LAN as the host).
- **Host**: a computer on the same WiFi (e.g. your laptop, a Raspberry Pi, a NAS) that can reach the Pico’s IP. This machine runs `cloudflared`.

## 1. Find your Pico’s IP

After the Pico connects to WiFi, print or note its IP (e.g. add `print(wlan.ifconfig()[0])` in `main.py`). Example: `192.168.1.42`.

## 2. Install cloudflared on the host

On the machine that’s on the same network as the Pico:

**macOS (Homebrew):**
```bash
brew install cloudflared
```

**Linux:**
```bash
# Download and install from https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/
# Or use package manager if available
```

**Windows:**  
Download from [Cloudflare Tunnel docs](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/).

## 3. Expose the Pico with a quick tunnel (no account)

From the host, run (replace with your Pico’s IP if different):

```bash
cloudflared tunnel --url http://192.168.1.42:8080
```

You’ll get a temporary URL like `https://xxxx-xx-xx-xx-xx.xx.trycloudflare.com`. That URL forwards to your Pico. When you stop the command, the URL stops working.
