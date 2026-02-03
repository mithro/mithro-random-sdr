#!/bin/bash
# Deploy the phantom WebSocket client to rpi-sdr-kraken.
# Run from the sdr project directory.
set -euo pipefail

HOST="tim@wlan0.rpi-sdr-kraken.welland.mithis.com"
SSH="ssh -6 $HOST"
SCP="scp -6"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

echo "=== Installing python3-websockets on rpi-sdr-kraken ==="
$SSH "sudo apt-get install -y python3-websockets"

echo ""
echo "=== Deploying phantom client ==="
$SSH "sudo mkdir -p /opt/openwebrx-phantom"
$SCP "$SCRIPT_DIR/phantom-client.py" "$HOST:/tmp/phantom-client.py"
$SSH "sudo cp /tmp/phantom-client.py /opt/openwebrx-phantom/phantom-client.py && rm /tmp/phantom-client.py"

echo ""
echo "=== Deploying systemd service ==="
$SCP "$PROJECT_DIR/systemd/openwebrx-phantom-kraken.service" "$HOST:/tmp/openwebrx-phantom.service"
$SSH "sudo cp /tmp/openwebrx-phantom.service /etc/systemd/system/openwebrx-phantom.service && rm /tmp/openwebrx-phantom.service"

echo ""
echo "=== Enabling and starting service ==="
$SSH "sudo systemctl daemon-reload && sudo systemctl enable openwebrx-phantom && sudo systemctl restart openwebrx-phantom"

echo ""
echo "=== Service status ==="
sleep 2
$SSH "sudo systemctl status openwebrx-phantom --no-pager -l | head -15"

echo ""
echo "=== Done. Verify with: ==="
echo "  mosquitto_sub -h sdr-mqtt.iot.welland.mithis.com -t 'sdr/kraken/ADSB' -v -C 5"
