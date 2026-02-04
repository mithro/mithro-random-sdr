#!/bin/bash
# Deploy expanded SDR profiles and bandplan to rpi-sdr-kraken (OpenWebRX+).
# Run from the sdr project directory.
set -euo pipefail

HOST="tim@wlan0.rpi-sdr-kraken.welland.mithis.com"
SSH="ssh -6 $HOST"
SCP="scp -6"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK_DIR="$(mktemp -d "${SCRIPT_DIR}/../.tmp-deploy-XXXXXX")"
trap 'rm -rf "$WORK_DIR"' EXIT

echo "=== Fetching current config from rpi-sdr-kraken ==="
$SCP "$HOST:/var/lib/openwebrx/settings.json" "$WORK_DIR/settings.json"
$SSH "cat /etc/openwebrx/bands-r3.json" > "$WORK_DIR/bands-r3.json"

echo "=== Updating profiles ==="
uv run "$SCRIPT_DIR/update-profiles-kraken.py" "$WORK_DIR/settings.json"

echo ""
echo "=== Updating bandplan ==="
uv run "$SCRIPT_DIR/update-bandplan.py" "$WORK_DIR/bands-r3.json"

echo ""
echo "=== Deploying to rpi-sdr-kraken ==="
$SCP "$WORK_DIR/settings.json" "$HOST:/tmp/settings.json"
$SCP "$WORK_DIR/bands-r3.json" "$HOST:/tmp/bands-r3.json"
$SSH "sudo cp /tmp/settings.json /var/lib/openwebrx/settings.json && sudo cp /tmp/bands-r3.json /etc/openwebrx/bands-r3.json && rm /tmp/settings.json /tmp/bands-r3.json"

echo "=== Restarting OpenWebRX+ ==="
$SSH "sudo systemctl restart openwebrx"

echo ""
echo "=== Done. Waiting for service to start... ==="
sleep 3
$SSH "sudo systemctl status openwebrx --no-pager -l | head -15"
