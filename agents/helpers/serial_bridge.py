#!/usr/bin/env python3
"""
Serial Bridge for Pico MCP Server

This script acts as a bridge between Google ADK's stdio transport and the
Raspberry Pi Pico's USB serial port. It translates line-delimited JSON-RPC
messages between stdin/stdout (Google ADK) and the serial port (Pico).

Usage:
    python3 serial_bridge.py <serial_port>

Examples:
    macOS:   python3 serial_bridge.py /dev/tty.usbmodem14101
    Linux:   python3 serial_bridge.py /dev/ttyACM0
    Windows: python serial_bridge.py COM3
"""

import sys
import json
import serial
import select
import glob
import platform
from typing import Optional


def find_pico_port() -> Optional[str]:
    """
    Attempt to find the Pico's serial port automatically.
    Returns the first matching port or None if not found.
    Supports Windows (COM ports), macOS, and Linux.
    """
    system = platform.system()

    if system == "Windows":
        # On Windows, scan common COM ports (COM3-COM20)
        # COM1 and COM2 are usually reserved for legacy hardware
        for i in range(3, 21):
            port = f"COM{i}"
            try:
                # Try to open the port briefly to check if it exists and is accessible
                test_serial = serial.Serial(port, timeout=0)
                test_serial.close()
                return port
            except (serial.SerialException, OSError):
                # Port doesn't exist or is in use
                continue
        return None

    else:
        # macOS/Linux: try common USB serial patterns
        # macOS: /dev/tty.usbmodem* (Pico shows up here)
        ports = glob.glob("/dev/tty.usbmodem*")
        if ports:
            return ports[0]

        # Linux: /dev/ttyACM* (common for Pico on Linux)
        ports = glob.glob("/dev/ttyACM*")
        if ports:
            return ports[0]

        # Linux alternative: /dev/ttyUSB*
        ports = glob.glob("/dev/ttyUSB*")
        if ports:
            return ports[0]

        return None


def log(message: str):
    """Log to stderr so it doesn't interfere with stdin/stdout protocol."""
    print(f"[BRIDGE] {message}", file=sys.stderr, flush=True)


def main():
    if len(sys.argv) < 2:
        # Try auto-discovery
        port = find_pico_port()
        if not port:
            log("ERROR: No serial port specified and auto-discovery failed")
            log("Usage: python3 serial_bridge.py <serial_port>")
            log("Examples:")
            log("  macOS:   python3 serial_bridge.py /dev/tty.usbmodem14101")
            log("  Linux:   python3 serial_bridge.py /dev/ttyACM0")
            log("  Windows: python serial_bridge.py COM3")
            sys.exit(1)
        log(f"Auto-discovered Pico port: {port}")
    else:
        port = sys.argv[1]
        # Handle glob pattern in port name
        if "*" in port:
            ports = glob.glob(port)
            if not ports:
                log(f"ERROR: No ports match pattern: {port}")
                sys.exit(1)
            port = ports[0]
            log(f"Matched port: {port}")

    log(f"Connecting to Pico on {port}...")

    try:
        # Open serial connection
        ser = serial.Serial(
            port=port,
            baudrate=115200,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=0.1,  # Non-blocking with short timeout
            xonxoff=False,
            rtscts=False,
            dsrdtr=False
        )
        log(f"Connected to {port} at 115200 baud")
    except serial.SerialException as e:
        log(f"ERROR: Failed to open serial port: {e}")
        sys.exit(1)

    # Set stdin to line-buffered mode
    sys.stdin.reconfigure(line_buffering=True)
    sys.stdout.reconfigure(line_buffering=True)

    log("Bridge ready - forwarding messages between stdin/stdout and serial port")

    serial_buffer = ""

    try:
        while True:
            # Check if there's data available on stdin (from Google ADK)
            if select.select([sys.stdin], [], [], 0)[0]:
                line = sys.stdin.readline()
                if not line:  # EOF on stdin
                    log("EOF on stdin - shutting down")
                    break

                line = line.strip()
                if line:
                    log(f"→ Pico: {line[:100]}{'...' if len(line) > 100 else ''}")
                    # Forward to Pico via serial (add newline)
                    ser.write((line + "\n").encode('utf-8'))
                    ser.flush()

            # Check if there's data available from serial port (from Pico)
            if ser.in_waiting > 0:
                chunk = ser.read(ser.in_waiting).decode('utf-8', errors='replace')
                serial_buffer += chunk

                # Process complete lines
                while '\n' in serial_buffer:
                    line, serial_buffer = serial_buffer.split('\n', 1)
                    line = line.strip()
                    if line:
                        log(f"← Pico: {line[:100]}{'...' if len(line) > 100 else ''}")
                        # Forward to Google ADK via stdout
                        print(line, flush=True)

    except KeyboardInterrupt:
        log("Interrupted by user")
    except Exception as e:
        log(f"ERROR: {e}")
        import traceback
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)
    finally:
        log("Closing serial connection")
        ser.close()
        log("Bridge shutdown complete")


if __name__ == "__main__":
    main()