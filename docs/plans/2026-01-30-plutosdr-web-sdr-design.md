# PlutoSDR Web-Based SDR Environment

**Date:** 2026-01-30
**Device:** ADALM-PLUTO (PlutoSDR) Rev.B with AD9363A, firmware v0.30
**Host:** Raspberry Pi 5, Debian Trixie (arm64), hostname `rpi-sdr-pluto`
**Network:** PlutoSDR at 192.168.2.1 via `eth-pluto` interface

## Architecture

```
Browser (any device on network)
    | HTTPS port 443
nginx reverse proxy (TLS termination, WebSocket upgrade)
    | HTTP port 8073 (localhost)
OpenWebRX+ (web SDR receiver)
    | SoapySDR API
SoapyPlutoSDR driver
    | libiio
PlutoSDR hardware (USB/network at 192.168.2.1)
```

## Software Stack

1. **libiio + libiio-utils** (v0.26) -- IIO framework for PlutoSDR communication
2. **libad9361** -- AD936x gain tables and calibration
3. **SoapySDR + SoapyPlutoSDR** -- Universal SDR abstraction layer
4. **OpenWebRX+** (v1.2.105) -- Web-based SDR receiver with waterfall, demodulation, multi-user
5. **nginx** -- Reverse proxy with TLS termination and WebSocket support
6. **certbot** -- Let's Encrypt SSL certificate management (auto-renewal enabled)
7. **satdump + satdump-data** -- Satellite data decoder (Elektro-L LRIT, METEOR LRPT, etc.)
8. **sox** -- Audio processing toolkit (weather fax decoding)

## Configuration

- SDR device string: `driver=plutosdr,uri=ip:192.168.2.1`
- Default frequency: 433 MHz (ISM band, within PlutoSDR's 325 MHz--3.8 GHz range)
- Sample rate: 2.4 MHz per profile
- Web UI bound to `0.0.0.0:8073`
- Runs as systemd service `openwebrx`

## SDR Profiles

48 profiles covering all notable allocations within the PlutoSDR's 325 MHz--3.8 GHz range.
Ordered by frequency. See `docs/frequency-allocations-325-3800mhz.md` for full allocation details.

| Profile | Centre Freq | Mode | Purpose |
|---------|------------|------|---------|
| Deuterium Line | 327.4 MHz | USB | Radio astronomy (extremely weak) |
| Military UHF Air | 340 MHz | AM | Military aircraft voice |
| Radiosondes | 402.5 MHz | NFM | BoM weather balloon telemetry (RS41, DFM, M10/M20) |
| EPIRB / COSPAS-SARSAT | 406.05 MHz | NFM | Emergency distress beacons |
| P25 SAGRN | 415 MHz | NFM | SA Government Radio Network (encrypted) |
| 70cm Digital | 432.2 MHz | USB | FT8, FT4, WSPR, Q65, JT65, JT9, JS8, FST4/W |
| 433 MHz ISM | 433.92 MHz | NFM | IoT devices, weather stations, remotes |
| 70cm Amateur | 439 MHz | NFM | FM repeaters, pagers (POCSAG/FLEX), packet |
| PMR446 | 446.1 MHz | NFM | Licence-free handheld radios |
| AU UHF CB | 476.9 MHz | NFM | Australian UHF Citizens Band (80 channels) |
| DVB-T C44 Adelaide | 564.5 MHz | NFM | Community TV (UHF Ch 33) |
| DVB-T SBS Adelaide | 571.5 MHz | NFM | SBS (Grenfell St retransmitter) |
| DVB-T Seven Adelaide | 578.5 MHz | NFM | Seven Network (Grenfell St) |
| DVB-T Nine Adelaide | 585.5 MHz | NFM | Nine Network (Grenfell St) |
| DVB-T Ten Adelaide | 592.5 MHz | NFM | Network Ten (Grenfell St) |
| DVB-T ABC Adelaide | 606.5 MHz | NFM | ABC (Grenfell St) |
| LTE Band 28 (700 DL) | 780 MHz | NFM | 4G/5G 700 MHz downlink |
| LTE Band 5 (850 DL) | 880 MHz | NFM | 4G/5G 850 MHz downlink |
| 868 MHz ISM | 868 MHz | NFM | Wireless M-Bus, European IoT |
| 920 MHz ISM / LoRa AU | 920 MHz | NFM | Australian ISM, LoRaWAN, Meshtastic |
| LTE Band 8 (900 DL) | 947 MHz | NFM | 4G/5G 900 MHz downlink |
| 978 MHz UAT | 978 MHz | NFM | UAT ADS-B (US system) |
| Mode S Interrogation | 1030 MHz | NFM | Secondary Surveillance Radar |
| 1090 MHz ADS-B | 1090 MHz | NFM | Aircraft transponder tracking |
| GNSS L5 / Galileo E5a | 1176.45 MHz | USB | GPS L5, Galileo E5a, BeiDou B2a |
| GPS L2 | 1227.6 MHz | USB | GPS L2 civilian signal |
| 23cm Amateur | 1296 MHz | USB | Microwave amateur, SSTV |
| Hydrogen Line (21cm) | 1420.405 MHz | USB | Radio astronomy HI line |
| Inmarsat L-band | 1541 MHz | NFM | Geostationary satellite comms |
| GPS L1 / Galileo E1 | 1575.42 MHz | USB | Primary GNSS frequency |
| GLONASS L1 | 1602 MHz | USB | Russian GNSS |
| Iridium | 1621.25 MHz | NFM | LEO satellite bursts |
| Elektro-L LRIT | 1691 MHz | NFM | Russian geostationary satellite imagery |
| GOES HRIT | 1694.1 MHz | NFM | US weather satellite imagery |
| LTE Band 3 (1800 DL) | 1842.5 MHz | NFM | 4G/5G 1800 MHz downlink |
| DECT | 1890 MHz | NFM | Cordless phones |
| LTE Band 1 (2100 DL) | 2140 MHz | NFM | 4G/5G 2100 MHz downlink |
| LTE Band 40 TDD | 2350 MHz | NFM | 4G/5G 2300 MHz TDD |
| Wi-Fi Channel 1 | 2412 MHz | NFM | 802.11 b/g/n/ax |
| Wi-Fi Channel 6 | 2437 MHz | NFM | 802.11 b/g/n/ax |
| Wi-Fi Channel 11 | 2462 MHz | NFM | 802.11 b/g/n/ax |
| Globalstar Downlink | 2491.75 MHz | NFM | LEO satellite S-band |
| LTE Band 7 (2600 DL) | 2655 MHz | NFM | 4G/5G 2600 MHz downlink |
| S-Band Weather Radar | 2800 MHz | NFM | BoM weather radar (Buckland Park) |
| 9cm Amateur | 3400 MHz | USB | Microwave amateur (restricted by 5G) |
| 5G n78 Telstra | 3592.5 MHz | NFM | 5G NR TDD Adelaide |
| 5G n78 TPG | 3640 MHz | NFM | 5G NR TDD Adelaide |
| 5G n78 Upper | 3750 MHz | NFM | 5G NR TDD Adelaide |

## Background Decoders

Enabled decoders (activate automatically when bandplan frequencies fall within the current profile's bandwidth):

| Decoder | Frequency | What it decodes |
|---------|-----------|-----------------|
| ISM (rtl_433) | 433.920 MHz | IoT devices, weather stations, car remotes |
| ADS-B (dump1090) | 1090 MHz | Aircraft transponder data |
| Page (multimon-ng) | 439.988 MHz | POCSAG/FLEX pager messages |
| FT8 (WSJT-X) | 432.174 MHz | Weak-signal amateur radio contacts |
| FT4 (WSJT-X) | 432.170 MHz | Fast weak-signal contacts |
| WSPR (WSJT-X) | 432.301 MHz | Propagation beacon reports |
| Q65 (WSJT-X) | 432.065+ MHz | Weak-signal (EME, troposcatter) |
| JT65 (WSJT-X) | 432.065 MHz | Weak-signal contacts (legacy mode) |
| JT9 (WSJT-X) | 432.078 MHz | Weak-signal contacts |
| JS8 (JS8Call) | 432.174 MHz | Keyboard-to-keyboard weak-signal messaging |
| FST4 (WSJT-X) | 432.065 MHz | Sub-audio weak-signal mode |
| FST4W (WSJT-X) | 432.301 MHz | Sub-audio WSPR-like beacon mode |
| WMBus | 868.300 / 868.950 MHz | Wireless M-Bus smart meter data (S1/T1 modes) |
| Packet (direwolf) | 439.100 MHz | AX.25 packet radio / APRS |
| SSTV | 1296.500 MHz | Slow-scan television images |
| Fax (sox) | -- | Weather fax decoding (HF, no active bandplan freq) |
| UAT | 978 MHz | UAT ADS-B (US system) |
| Elektro-L LRIT (satdump) | 1691 MHz | Russian geostationary satellite imagery |
| Sonde RS41 | 401--404 MHz | Vaisala RS41 radiosondes (Australian BoM) |
| Sonde DFM9/17 | 402--403 MHz | Graw DFM radiosondes |
| Sonde M10/M20 | 402--404 MHz | Meteomodem radiosondes |
| Sonde MTS01 | 403 MHz | Meteo-Technik radiosondes |

Custom bandplan additions in `/etc/openwebrx/bands-r3.json`:
- Meteorological band (400--406 MHz) with radiosonde dial frequencies
- ISM 868 band (863--870 MHz) with Wireless M-Bus frequencies
- ISM 915 AU band (915--928 MHz)
- UAT 978 band (975--981 MHz)
- L-Band Satellite (1690--1710 MHz) with Elektro-L LRIT
- FT8/FT4/WSPR/Q65/JT65/JT9/JS8/FST4/FST4W on 70cm band
- Packet on 70cm band (439.100 MHz)
- SSTV on 23cm band

## Access

- Web UI: `https://rpi-sdr-pluto.welland.mithis.com/`
- Also via: `https://eth0.rpi-sdr-pluto.welland.mithis.com/`
- Also via: `https://wlan0.rpi-sdr-pluto.welland.mithis.com/`
- HTTP (port 80) redirects to HTTPS (serves only ACME challenges)
- Let's Encrypt certificate expires 2026-04-30 (auto-renewed by certbot timer)
- Direct access on port 8073 also available (no TLS)

## MQTT Telemetry

**Broker:** Eclipse Mosquitto 2.0.22 running in Docker on `ten64.welland.mithis.com`
**Address:** `sdr-mqtt.iot.welland.mithis.com:1883` (10.1.90.3 / 2404:e80:a137:190::3)
**Network:** macvlan on br-iot (IoT VLAN)

Configuration:
- Client ID: `openwebrx-pluto`
- Base topic: `sdr/openwebrx`
- Protocol: MQTTv5, no authentication (LAN only)
- All message types enabled: chat, WSJT, aircraft, APRS, AIS, sonde, clients, radio

Published topics:

| Topic | Trigger | Content |
|-------|---------|---------|
| `sdr/openwebrx/RX` | SDR state change, server start/stop | Source name, state, frequency, GPS location, version |
| `sdr/openwebrx/CLIENT` | WebSocket connect/disconnect | Client IP, ban status, client count |
| `sdr/openwebrx/ISM` | rtl_433 decode | Device type, data fields, RSSI |
| `sdr/openwebrx/ADSB` | dump1090 decode | ICAO, callsign, altitude, position |
| `sdr/openwebrx/Page` | POCSAG/FLEX decode | Address, message text |
| `sdr/openwebrx/FT8` | FT8 decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/FT4` | FT4 decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/WSPR` | WSPR decode | Callsign, grid, power, drift |
| `sdr/openwebrx/Q65` | Q65 decode | Callsign, grid, SNR |
| `sdr/openwebrx/JT65` | JT65 decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/JT9` | JT9 decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/JS8` | JS8Call decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/FST4` | FST4 decode | Callsign, grid, SNR, frequency |
| `sdr/openwebrx/FST4W` | FST4W decode | Callsign, grid, power, drift |
| `sdr/openwebrx/WMBus` | Wireless M-Bus decode | Meter ID, data fields |
| `sdr/openwebrx/Packet` | AX.25 packet decode | Callsign, data |
| `sdr/openwebrx/UAT` | UAT ADS-B decode | ICAO, callsign, altitude, position |
| `sdr/openwebrx/Sonde` | Radiosonde decode | Serial, lat/lon/alt, temp, humidity |

Docker Compose: `/opt/sdr-mqtt/docker-compose.yml` on ten64
Mosquitto config: `/opt/sdr-mqtt/mosquitto.conf` on ten64
