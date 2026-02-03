#!/usr/bin/env python3
"""Phantom WebSocket client for OpenWebRX+ ADS-B decoding.

Maintains a persistent WebSocket connection to OpenWebRX+ with the ADS-B
1090 MHz profile selected, keeping the PlutoSDR active so background
decoders (dump1090) continuously decode and publish aircraft data to MQTT.

When a real user connects and switches profiles, the SDR follows them.
When they disconnect, this phantom client's ADS-B profile takes over.

Usage:
    python3 phantom-client.py [--url URL] [--profile PROFILE]
"""

import argparse
import asyncio
import json
import logging
import signal

import websockets

log = logging.getLogger("phantom-client")

DEFAULT_URL = "ws://localhost:8073/ws/"
DEFAULT_PROFILE = "plutosdr|adsb1090"

HANDSHAKE = "SERVER DE CLIENT client=openwebrx-phantom type=receiver"

# Exponential backoff parameters (seconds).
BACKOFF_INITIAL = 5
BACKOFF_MAX = 60
BACKOFF_FACTOR = 2


async def run_client(url: str, profile: str) -> None:
    """Connect to OpenWebRX+ and keep the ADS-B profile selected."""
    backoff = BACKOFF_INITIAL

    while True:
        try:
            log.info("Connecting to %s", url)
            async with websockets.connect(
                url, ping_interval=None, ping_timeout=None,
            ) as ws:
                # Step 1: Send handshake.
                await ws.send(HANDSHAKE)
                log.info("Sent handshake")

                # Step 2: Wait for server response.
                response = await ws.recv()
                if isinstance(response, bytes):
                    response = response.decode("utf-8", errors="replace")
                log.info("Server: %s", response[:120])

                if not response.startswith("CLIENT DE SERVER"):
                    log.warning("Unexpected server response, continuing anyway")

                # Step 3: Select the ADS-B profile.
                select_msg = json.dumps({
                    "type": "selectprofile",
                    "params": {"profile": profile},
                })
                await ws.send(select_msg)
                log.info("Selected profile: %s", profile)

                # Reset backoff on successful connection.
                backoff = BACKOFF_INITIAL

                # Step 4: Receive loop — discard everything.
                async for _msg in ws:
                    pass

        except websockets.ConnectionClosed as exc:
            log.warning("Connection closed: %s", exc)
        except OSError as exc:
            log.warning("Connection error: %s", exc)
        except asyncio.CancelledError:
            log.info("Shutting down")
            return

        log.info("Reconnecting in %ds", backoff)
        await asyncio.sleep(backoff)
        backoff = min(backoff * BACKOFF_FACTOR, BACKOFF_MAX)


async def main() -> None:
    parser = argparse.ArgumentParser(
        description="Phantom WebSocket client for OpenWebRX+ ADS-B decoding",
    )
    parser.add_argument(
        "--url",
        default=DEFAULT_URL,
        help=f"WebSocket URL (default: {DEFAULT_URL})",
    )
    parser.add_argument(
        "--profile",
        default=DEFAULT_PROFILE,
        help=f"Profile to select (default: {DEFAULT_PROFILE})",
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
    )

    loop = asyncio.get_running_loop()
    task = asyncio.create_task(run_client(args.url, args.profile))

    # Handle SIGTERM/SIGINT for clean shutdown.
    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, task.cancel)

    try:
        await task
    except asyncio.CancelledError:
        pass

    log.info("Exited cleanly")


if __name__ == "__main__":
    asyncio.run(main())
