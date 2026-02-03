# Web-Based SDR Platform Comparison: KiwiSDR vs WebSDR vs OpenWebRX

**Date:** 2026-01-30

## Overview

Three major platforms exist for providing web-browser-accessible software-defined radio receivers. Each takes a fundamentally different approach to the problem.

|                        | KiwiSDR                        | WebSDR                        | OpenWebRX / OpenWebRX+      |
|------------------------|--------------------------------|-------------------------------|-----------------------------|
| **Type**               | Integrated hardware + software | Closed-source server software | Open-source server software |
| **Creator**            | John Seamons (ZL4VO)           | Pieter-Tjerk de Boer (PA3FWM) | HA7ILM / DD5JFK / luarvique |
| **First released**     | ~2016                          | 2008                          | ~2014                       |
| **Licence**            | GPLv2 (open source)            | Closed source / freeware      | AGPLv3 (open source)        |
| **Active development** | Yes                            | Minimal / paused              | Yes (both forks)            |

---

## Hardware

### KiwiSDR

A **dedicated hardware product** -- a purpose-built "cape" board for the BeagleBone single-board computer.

- **ADC:** LTC 14-bit 65 MHz
- **FPGA:** Xilinx Artix-7 A35 (handles multi-channel DDC in hardware)
- **GPS:** Built-in MAX2769B front-end with software-defined GPS receiver
- **RF input:** Balanced SMA, with digital attenuator
- **Price:** USD $395 (complete kit with BeagleBone Green, enclosure, GPS antenna) or USD $295 (cape only)
- **KiwiSDR 2** shipped from February 2024, replacing the original which was affected by supply chain issues

Cannot be used with any other SDR hardware.

### WebSDR

Runs on a **general-purpose Linux PC** with SDR hardware attached. Supports:

- Soundcard-based SDRs (SoftRock, FiFi-SDR) -- up to 192 kHz bandwidth
- RTL-SDR -- up to 2 MHz bandwidth (8-bit ADC)
- SDRplay, Airspy, FunCube Dongle, Afedri
- Custom wideband FPGA boards (the University of Twente installation uses PA3FWM's custom board sampling the full 0--29 MHz HF band via gigabit Ethernet)
- FIFO interface for arbitrary high-rate sources (e.g. RX-888)

Server hardware: Intel PC recommended for wideband; Raspberry Pi 3/4 can handle limited bandwidth (~1--2 MHz).

### OpenWebRX

The widest hardware support of the three. Runs on **any Linux machine** with an SDR device:

- RTL-SDR (all variants, including V3 with direct sampling for HF)
- SDRplay RSP series (RSP1, RSP1A, RSP2, RSPdx, RSPduo)
- Airspy R2 / Mini / HF+ / Discovery
- HackRF One (1 MHz -- 6 GHz)
- LimeSDR / LimeSDR Mini
- ADALM-Pluto (via SoapyPlutoSDR)
- Perseus, Hermes-Lite 2, Radioberry 2, HPSDR
- FiFi-SDR, FunCube Dongle Pro+
- Any SoapySDR-supported device (including over network via SoapyRemote)

Multiple SDR devices can be configured simultaneously with multiple profiles per device.

Server hardware: Raspberry Pi 4 handles 2--5 users; an Intel i5 or better handles 20+.

---

## Frequency Coverage

| Platform      | Range               | Notes                                                                                                                                            |
|---------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **KiwiSDR**   | 10 kHz -- 30 MHz    | Fixed. Entire HF spectrum digitised simultaneously (32 MHz instantaneous bandwidth). HF only -- no VHF/UHF.                                      |
| **WebSDR**    | Depends on hardware | Per-receiver bandwidth: 192 kHz (soundcard), 2 MHz (RTL-SDR), or full HF band (custom wideband hardware). VHF/UHF possible with appropriate SDR. |
| **OpenWebRX** | Depends on hardware | From 0.5 kHz (Airspy HF+) to 6 GHz (HackRF). Multiple devices provide multi-band coverage.                                                       |

---

## Simultaneous Users and Independence

This is where the platforms differ most significantly.

| Platform      | Max simultaneous users                 | User independence                                                                                                                                                                                               |
|---------------|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **KiwiSDR**   | 4 (standard) or 8 (expanded mode)      | **Fully independent.** Each user gets a dedicated DDC channel in the FPGA. Each can tune any frequency in the 0--30 MHz range with independent waterfall, passband, and audio.                                  |
| **WebSDR**    | **Hundreds** (500+ at Univ. of Twente) | **Fully independent.** Server-side per-user DDC and demodulation. Limited by upload bandwidth (~100 kbit/s per user at slow waterfall).                                                                         |
| **OpenWebRX** | 2--5 (RPi 4) to 20+ (desktop PC)       | **Shared band, independent tuning.** All users sharing an SDR device see the same band/profile. Switching profiles affects all users of that device. Each user tunes independently within the shared bandwidth. |

`★ Key distinction:` On KiwiSDR and WebSDR, each user is completely independent -- one user on 7 MHz and another on 14 MHz works fine. On OpenWebRX, all users of a given SDR device share the same slice of spectrum (determined by the hardware's bandwidth). To cover multiple bands, you need multiple SDR devices or profiles that switch the entire receiver.

---

## Demodulation Modes

### KiwiSDR
AM, AMN, AMW, LSB, USB, CW, CWN, NBFM, DRM, IQ output

### WebSDR
AM, FM, USB, LSB, CW. No built-in digital mode decoding -- users route audio to external software (WSJT-X, Fldigi, etc.)

### OpenWebRX (jketterl upstream)
AM, NFM, WFM, USB, LSB, CW, SAM (synchronous AM)
- **Digital voice:** DMR, D-Star, YSF, NXDN, M17, FreeDV
- **Data modes:** FT8, FT4, WSPR, JT65, JT9, FST4, FST4W, Q65, JS8Call
- **Other:** APRS, POCSAG, DRM

### OpenWebRX+ (luarvique fork) -- adds:
- CW decoder, RTTY, SITOR-B
- AIS (maritime), HFDL, VDL2, ADSB, ACARS (aviation)
- SSTV, FAX (with background decoding and image browser)
- FLEX (paging)
- RDS (FM broadcast data)
- SELCALL decoders (DTMF, EEA, EIA, CCIR, ZVEY variants)
- CW Skimmer (decodes all CW signals in 24 kHz simultaneously)
- ISM band decoding

---

## Built-in Extensions and Decoders

| Feature              | KiwiSDR | WebSDR          | OpenWebRX      | OpenWebRX+       |
|----------------------|---------|-----------------|----------------|------------------|
| WSPR decode + upload | Yes     | Background only | Yes            | Yes              |
| FT8/FT4 decode       | Yes     | No              | Yes            | Yes              |
| CW decoder           | Yes     | No              | No             | Yes              |
| DRM                  | Yes     | No              | Yes            | Yes              |
| Weather FAX          | Yes     | No              | No             | Yes (background) |
| SSTV                 | Yes     | No              | No             | Yes (background) |
| HFDL (aviation)      | Yes     | No              | No             | Yes              |
| ALE 2G               | Yes     | No              | No             | No               |
| DMR / D-Star / YSF   | No      | No              | Yes            | Yes              |
| APRS                 | No      | No              | Yes (with map) | Yes (with map)   |
| AIS (maritime)       | No      | No              | No             | Yes              |
| ADSB / ACARS         | No      | No              | No             | Yes              |
| POCSAG (paging)      | No      | No              | Yes            | Yes              |
| NAVTEX / DSC         | Yes     | No              | No             | No               |
| Noise reduction      | No      | No              | No             | Yes              |
| Scanner              | No      | No              | No             | Yes              |
| Audio recording      | No      | Yes             | No             | Yes              |
| In-browser chat      | No      | Yes (some)      | No             | Yes              |

---

## Unique Features by Platform

### KiwiSDR
- **GPS-disciplined oscillator:** Automatic frequency calibration, accurate time, precise location
- **TDoA direction finding:** Multiple GPS-synchronised KiwiSDRs cooperate to geolocate transmitters via time-difference-of-arrival -- the first freely accessible public RF direction finding network
- **Frequency databases:** Built-in EiBi (shortwave broadcast), community database, DX spots integration
- **Antenna switch extension:** Control external antenna switches from the web interface
- **External tools ecosystem:** kiwirecorder.py, WsprDaemon, SuperSDR (CAT integration), GNURadio source block

### WebSDR
- **Massive scalability:** Serves hundreds of simultaneous users from a single installation
- **GPU acceleration:** University of Twente installation uses GPU processing for the full HF band
- **Proven reliability:** 17+ years of continuous operation at flagship installations
- **Very efficient per-user bandwidth:** ~100 kbit/s per user at slow waterfall speed

### OpenWebRX / OpenWebRX+
- **Widest hardware support:** Works with virtually any SDR device via SoapySDR abstraction
- **VHF/UHF/microwave capable:** Not limited to HF
- **Digital voice decoding:** DMR, D-Star, YSF, NXDN, M17, FreeDV built-in
- **Multiple deployment options:** Docker images, Debian packages, pre-built Raspberry Pi SD card images, source build
- **Web-based admin interface:** Full configuration via browser
- **Plugin system** (OpenWebRX+): Extensible via JavaScript/CSS plugins
- **Background decoding station mode:** Automatic reporting to pskreporter.info, wsprnet.org, etc.

---

## Setup Complexity

| Platform      | Difficulty           | Notes                                                                                                                                                                      |
|---------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **KiwiSDR**   | **Very easy**        | Plug-and-play. Connect power, Ethernet, and antenna. Auto-registers on kiwisdr.com. Web-based admin.                                                                       |
| **WebSDR**    | **Difficult**        | Must contact PA3FWM directly (distribution paused). Linux-only, requires deprecated libraries (libpng12, libssl1.0). Config via text files. No Docker or pre-built images. |
| **OpenWebRX** | **Easy to moderate** | Pre-built RPi SD card images (easiest), Docker (`docker pull jketterl/openwebrx`), Debian packages, or source build. Web-based admin panel. Good documentation.            |

---

## Community and Network Size

| Platform      | Public receivers            | Directory                       | Community                                                                           |
|---------------|-----------------------------|---------------------------------|-------------------------------------------------------------------------------------|
| **KiwiSDR**   | ~866+                       | kiwisdr.com/public (list + map) | Active forum at forum.kiwisdr.com                                                   |
| **WebSDR**    | ~100--200 active            | websdr.org                      | Primarily individual operators; no centralised forum                                |
| **OpenWebRX** | Hundreds (shared directory) | receiverbook.de                 | GitHub (~1,200 stars upstream, ~535 stars OpenWebRX+); multiple active contributors |

---

## Licensing and Sustainability

| Platform      | Licence                                       | Risk                                                                                                                                                                                            |
|---------------|-----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **KiwiSDR**   | GPLv2 (software + hardware designs on GitHub) | Single developer, but open source means community can continue. Commercial hardware sales fund development.                                                                                     |
| **WebSDR**    | Closed source, free for public SDR sites only | **High risk.** Single developer, source not available, distribution paused. If PA3FWM stops, platform stagnates (partially already happening). Cannot be modified or maintained by anyone else. |
| **OpenWebRX** | AGPLv3 (dual-licence available)               | **Lowest risk.** Fully open source, multiple active forks, Docker ecosystem, community contributions. Two independent maintainers (DD5JFK and luarvique).                                       |

---

## Cost

| Platform      | Software             | Hardware (minimum viable)   | Total         |
|---------------|----------------------|-----------------------------|---------------|
| **KiwiSDR**   | Free (included)      | KiwiSDR 2 kit: USD $395     | **~USD $395** |
| **WebSDR**    | Free (if obtainable) | RTL-SDR ($30) + RPi 4 ($55) | **~USD $85**  |
| **OpenWebRX** | Free                 | RTL-SDR ($30) + RPi 4 ($55) | **~USD $85**  |

For wideband HF coverage comparable to KiwiSDR, the cost of WebSDR/OpenWebRX increases significantly (e.g. RX-888 MK II ~$180, SDRplay RSPdx ~$250, plus a capable host PC).

---

## Emerging Alternatives

- **Web-888:** Third-party hardware (16-bit ADC, 62 MHz bandwidth, 1 kHz -- 62 MHz + 118--145 MHz VHF, 13 simultaneous channels) running modified KiwiSDR software
- **PhantomSDR:** Open-source WebSDR optimised for GPU-based processing; can handle thousands of users with an RX-888 MK II
- **NovaSDR:** Newer platform some operators are evaluating

---

## Recommendation Summary

- **KiwiSDR** is best for: turnkey HF monitoring, GPS-synchronised timing, TDoA direction finding, joining the largest public SDR network, guaranteed per-user independence
- **WebSDR** is best for: serving hundreds of simultaneous users from a single installation -- but is increasingly difficult to adopt for new installations
- **OpenWebRX / OpenWebRX+** is best for: maximum hardware flexibility, VHF/UHF/microwave coverage, built-in digital mode decoding, low-cost deployment, active open-source development, and the widest range of deployment options
