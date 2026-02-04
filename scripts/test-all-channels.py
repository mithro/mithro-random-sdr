#!/usr/bin/env python3
"""Test all KrakenSDR channels on ADS-B 1090 MHz simultaneously.

Opens 5 WebSocket connections to OpenWebRX+ (one per channel), each
selecting the adsb1090 profile. Verifies all 5 RTL-SDR sources start
and compares the combined dump1090 aircraft data.
"""

import asyncio
import json
import subprocess
import sys
import time

import websockets

URL = "ws://localhost:8073/ws/"
HANDSHAKE = "SERVER DE CLIENT client=openwebrx-test type=receiver"
CHANNELS = ["ch0", "ch1", "ch2", "ch3", "ch4"]
SETTLE_TIME = 30


async def connect_channel(ch: str, retries: int = 10) -> websockets.ClientConnection:
    """Connect a WebSocket client and select ADS-B on the given channel."""
    for attempt in range(retries):
        try:
            ws = await websockets.connect(URL, ping_interval=None, ping_timeout=None)
            await ws.send(HANDSHAKE)
            resp = await ws.recv()
            if isinstance(resp, bytes):
                resp = resp.decode("utf-8", errors="replace")
            profile = f"{ch}|adsb1090"
            await ws.send(json.dumps({"type": "selectprofile", "params": {"profile": profile}}))
            print(f"  {ch}: connected, selected {profile}")
            return ws
        except OSError:
            if attempt < retries - 1:
                await asyncio.sleep(2)
    raise ConnectionError(f"Failed to connect after {retries} attempts")


async def drain(ws) -> None:
    """Consume messages to keep the connection alive."""
    try:
        async for _ in ws:
            pass
    except Exception:
        pass


def get_rtl_connectors():
    """Return list of (serial, freq) tuples for running rtl_connectors."""
    ps = subprocess.run(["ps", "aux"], capture_output=True, text=True)
    results = []
    for line in ps.stdout.splitlines():
        if "rtl_connector" in line and "grep" not in line:
            parts = line.split()
            cmd = " ".join(parts[10:])
            # Extract -d (serial) and -f (freq) from command.
            serial = freq = "?"
            tokens = cmd.split()
            for i, tok in enumerate(tokens):
                if tok == "-d" and i + 1 < len(tokens):
                    serial = tokens[i + 1]
                elif tok == "-f" and i + 1 < len(tokens):
                    freq = tokens[i + 1]
            results.append((serial, freq))
    return results


def get_dump1090_aircraft():
    """Read the shared dump1090 aircraft.json."""
    try:
        with open("/tmp/dump1090/aircraft.json") as f:
            data = json.load(f)
        return [
            a for a in data.get("aircraft", [])
            if a.get("messages", 0) > 0
        ]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


async def main() -> None:
    print(f"Connecting all {len(CHANNELS)} channels to ADS-B 1090 MHz...\n")

    connections = []
    drain_tasks = []

    for ch in CHANNELS:
        try:
            ws = await connect_channel(ch)
            connections.append(ws)
            drain_tasks.append(asyncio.create_task(drain(ws)))
        except Exception as e:
            print(f"  {ch}: FAILED - {e}")
        # Small delay to let OpenWebRX+ start each source.
        await asyncio.sleep(3)

    print(f"\nWaiting {SETTLE_TIME}s for sources to start and data to accumulate...\n")
    await asyncio.sleep(SETTLE_TIME)

    # Check running sources.
    connectors = get_rtl_connectors()
    print(f"Active RTL connectors: {len(connectors)}/5")
    serials_seen = set()
    for serial, freq in connectors:
        freq_mhz = int(freq) / 1e6 if freq.isdigit() else freq
        print(f"  SN {serial}  {freq_mhz} MHz")
        serials_seen.add(serial)

    # Check which channels are NOT running.
    expected = {"1000", "1001", "1002", "1003", "1004"}
    missing = expected - serials_seen
    if missing:
        print(f"\n  Missing serials: {', '.join(sorted(missing))}")

    # Get aircraft data.
    aircraft = get_dump1090_aircraft()
    print(f"\nAircraft detected (combined from all active sources): {len(aircraft)}")
    if aircraft:
        print(f"\n{'ICAO':>6s}  {'Flight':>8s}  {'Alt':>7s}  {'RSSI':>7s}  {'Msgs':>5s}")
        print("-" * 42)
        for a in sorted(aircraft, key=lambda x: x.get("messages", 0), reverse=True):
            icao = a.get("hex", "?")
            flight = a.get("flight", "").strip()
            alt = str(a.get("alt_baro", "?"))
            rssi = a.get("rssi", "?")
            msgs = a.get("messages", 0)
            rssi_str = f"{rssi:.1f}dB" if isinstance(rssi, (int, float)) else str(rssi)
            print(f"{icao:>6s}  {flight:>8s}  {alt:>6s}ft  {rssi_str:>7s}  {msgs:>5d}")

    # Clean up.
    print("\nClosing connections...")
    for t in drain_tasks:
        t.cancel()
    for ws in connections:
        await ws.close()

    # Summary.
    print(f"\nResult: {len(connectors)}/5 channels active, {len(aircraft)} aircraft detected")
    if len(connectors) == 5:
        print("ALL CHANNELS WORKING")
    else:
        print(f"CHANNELS MISSING: {', '.join(sorted(missing))}")


if __name__ == "__main__":
    asyncio.run(main())
