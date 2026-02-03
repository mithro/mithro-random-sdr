# Radio Frequency Allocations: 325 MHz -- 3800 MHz

**Scope:** Notable allocations receivable/observable with an ADALM-PLUTO SDR (325--3800 MHz range).
**Location context:** Adelaide, South Australia (ITU Region 3).
**Date:** 2026-01-31

Each entry includes a suggested center frequency for a 2.4 MHz wide SDR profile.
Demodulation modes: NFM = narrowband FM, AM = amplitude modulation, USB = upper sideband, WFM = wideband FM, RAW = observe on waterfall only (digital/spread-spectrum).

---

## Sorted by Frequency

### 1. Deuterium Line (Radio Astronomy)

| Field | Value |
|---|---|
| **Frequency range** | 327.0--327.8 MHz |
| **Center for SDR** | 327.400 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | Hyperfine transition of deuterium at 327.4 MHz (92 cm wavelength). Extremely weak signal -- roughly 50 dB below the hydrogen line. Radio astronomy research frequency. Not practically receivable with consumer SDR but theoretically within the PlutoSDR range. |

---

### 2. Military UHF Air Band (lower portion)

| Field | Value |
|---|---|
| **Frequency range** | 325.000--400.000 MHz |
| **Center for SDR** | 340.000 MHz |
| **Mode** | AM |
| **Region** | International (NATO/allied) |
| **Description** | Military aircraft voice communications (225--400 MHz band). AM modulation, 25 kHz channel spacing. Includes air-to-air, air-to-ground tactical voice, and UHF SATCOM. The PlutoSDR only covers from 325 MHz upward. 243 MHz (guard/emergency) is below the PlutoSDR range. Encrypted and frequency-hopping traffic is common, but unencrypted AM voice is sometimes present. |

---

### 3. Radiosondes (Weather Balloons)

| Field | Value |
|---|---|
| **Frequency range** | 400.000--406.000 MHz |
| **Center for SDR** | 401.500 MHz |
| **Mode** | NFM / RAW |
| **Region** | International (Australia uses 400--403 MHz) |
| **Description** | Bureau of Meteorology launches Vaisala RS41 radiosondes from Adelaide Airport twice daily (2315 and 1115 UTC). Typical frequencies: 400.5, 401.5, 402.5 MHz. Woomera uses 402.8 MHz. GFSK modulation at 2400 bps, 60 mW output, 4.8 kHz deviation. Decodable with radiosonde_auto_rx software (Project Horus). Excellent SDR target -- strong, predictable signals. |

---

### 4. Cospas-Sarsat Emergency Beacons (EPIRB/ELT/PLB)

| Field | Value |
|---|---|
| **Frequency range** | 406.000--406.100 MHz |
| **Center for SDR** | 406.050 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | Satellite-based search and rescue distress beacons. EPIRBs (maritime), ELTs (aviation), PLBs (personal). Transmit every 50 seconds when activated. Digital burst signal. Only active during genuine emergencies or testing. GPS-equipped beacons provide 100 m accuracy. 100 kHz bandwidth allocation. |

---

### 5. P25 / Government Trunked Radio (SA)

| Field | Value |
|---|---|
| **Frequency range** | 403.000--430.000 MHz |
| **Center for SDR** | 415.000 MHz |
| **Mode** | NFM / RAW |
| **Region** | Australia-specific |
| **Description** | SAGRN (South Australian Government Radio Network) -- digital P25 Phase 1 trunked radio for police, fire (MFS/CFS), ambulance, and government agencies. UHF band, 12.5 kHz channel spacing. Encrypted traffic (voice is not decodable), but RF activity is clearly visible on waterfall. Very active band in metropolitan Adelaide. |

---

### 6. Amateur Radio 70cm Band

| Field | Value |
|---|---|
| **Frequency range** | 430.000--450.000 MHz |
| **Center for SDR** | 439.000 MHz |
| **Mode** | NFM |
| **Region** | International (ITU Region 3 allocation for Australia) |
| **Description** | Amateur radio UHF band. Available to Foundation, Standard, and Advanced licence holders in VK (Australia). Includes FM voice repeaters (typically 438--440 MHz outputs in VK5), SSB/CW (432.1 MHz calling), digital modes (DMR, D-STAR, C4FM), ATV, satellite uplinks. 70cm repeaters are very active in Adelaide. Secondary to defence (radiolocation). |

---

### 7. ISM Band 433 MHz

| Field | Value |
|---|---|
| **Frequency range** | 433.050--434.790 MHz |
| **Center for SDR** | 433.920 MHz |
| **Mode** | NFM / RAW |
| **Region** | International (ISM in Europe; overlaps amateur in Australia) |
| **Description** | ISM (Industrial, Scientific, Medical) band centered on 433.92 MHz. Used globally by car key fobs, weather stations, garage door openers, remote controls, IoT sensors, LoRa devices (in EU). In Australia this overlaps the amateur 70cm band. Very busy with short bursty transmissions -- visible as brief spikes on waterfall. |

---

### 8. PMR446 (European Licence-Free Radios)

| Field | Value |
|---|---|
| **Frequency range** | 446.000--446.200 MHz |
| **Center for SDR** | 446.100 MHz |
| **Mode** | NFM |
| **Region** | Europe / Middle East / SE Asia (NOT used in Australia) |
| **Description** | European licence-free walkie-talkie band. 16 channels at 12.5 kHz spacing, 500 mW max. Analogue FM and digital (dPMR446/DMR Tier 1). Not used in Australia -- included for reference. Australian equivalent is UHF CB (below). |

---

### 9. Australian UHF CB Radio

| Field | Value |
|---|---|
| **Frequency range** | 476.425--477.4125 MHz |
| **Center for SDR** | 476.900 MHz |
| **Mode** | NFM |
| **Region** | Australia-specific |
| **Description** | 80-channel licence-free UHF Citizens Band. 12.5 kHz spacing, 5 W max, FM voice. Key channels: Ch 5 (476.525 MHz) = emergency, Ch 11 (476.675 MHz) = calling, Ch 40 (477.400 MHz) = road/truckers. Channels 22-23 are data-only (telemetry). 16 repeater pairs available. Very active on Australian roads and in rural areas. Excellent SDR target. |

---

### 10. DVB-T -- Adelaide UHF Television (Mt Lofty)

#### C44 Community Television (Mt Lofty)

| Field | Value |
|---|---|
| **Frequency range** | 561.000--568.000 MHz (UHF Ch 33) |
| **Center for SDR** | 564.500 MHz |
| **Mode** | RAW |
| **Region** | Australia-specific (Adelaide only) |
| **Description** | C44 Adelaide community television. DVB-T digital broadcast from Mt Lofty, 7.5 kW. UHF channel 33, center 564.5 MHz, 7 MHz bandwidth. Only UHF channel from Mt Lofty main transmitter (all other networks are VHF). QAM64, 8k mode, guard interval 1/16. Not demodulatable with standard SDR demodulators but the 7 MHz DVB-T signal is clearly visible on the waterfall. |

#### Adelaide Grenfell Street Retransmitter (Foothills)

The Grenfell Street CBD retransmitter rebroadcasts all five networks on UHF for Adelaide foothills reception (1 kW each, horizontal polarisation, directional):

| Network | UHF Ch | Center (MHz) | Band edges (MHz) |
|---|---|---|---|
| SBS | 34 | 571.500 | 568.000--575.000 |
| Seven | 35 | 578.500 | 575.000--582.000 |
| Nine | 36 | 585.500 | 582.000--589.000 |
| Ten | 37 | 592.500 | 589.000--596.000 |
| ABC | 39 | 606.500 | 603.000--610.000 |

| Field | Value |
|---|---|
| **Frequency range** | 568.000--610.000 MHz (UHF Ch 34--39) |
| **Center for SDR** | 585.500 MHz (to see SBS through Ten) |
| **Mode** | RAW |
| **Region** | Australia-specific (Adelaide only) |
| **Description** | All five free-to-air networks on UHF from Grenfell Street retransmitter. DVB-T, 7 MHz per channel, 1 kW directional. Receivable in Adelaide foothills. A 2.4 MHz SDR window cannot capture a full 7 MHz DVB-T channel, but the signal envelope is visible. |

---

### 11. LTE Band 28 -- 700 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 758.000--803.000 MHz (downlink) |
| **Center for SDR** | 780.000 MHz |
| **Mode** | RAW |
| **Region** | Australia-specific (APT band plan, also NZ, SE Asia) |
| **Description** | Primary Australian 4G/5G low-band. FDD downlink 758--803 MHz. Carriers: Optus (758--768), Telstra (768--788), Vodafone (788--803). Also used for 5G NR n28. Excellent propagation and indoor penetration. "Digital dividend" spectrum from analogue TV switch-off. OFDM signal visible as flat-topped blocks on waterfall. |

---

### 12. LTE Band 5 -- 850 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 869.000--890.000 MHz (downlink) |
| **Center for SDR** | 880.000 MHz |
| **Mode** | RAW |
| **Region** | International (also used in Americas) |
| **Description** | 850 MHz cellular downlink. Adelaide: Vodafone (870--880), Telstra (880--890). Also Telstra 5G NR n5/n26. Former 3G band, now repurposed for 4G/5G. OFDM signal blocks visible on waterfall. |

---

### 13. LTE Band 8 -- 900 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 935.000--960.000 MHz (downlink) |
| **Center for SDR** | 947.000 MHz |
| **Mode** | RAW |
| **Region** | International (also Europe, Asia) |
| **Description** | 900 MHz cellular downlink. In Australia, Optus holds the full 2x25 MHz (935--960 MHz downlink). Also used for Optus 5G NR n8. Former GSM 900 band. OFDM blocks visible on waterfall. |

---

### 14. ISM Band 915 MHz / LoRa / IoT

| Field | Value |
|---|---|
| **Frequency range** | 915.000--928.000 MHz |
| **Center for SDR** | 918.000 MHz |
| **Mode** | RAW |
| **Region** | Australia, Americas, Israel (ITU Region 2 + specific Region 3 countries) |
| **Description** | Licence-free ISM/LIPD band for Australia (AS/NZS 4268). Used by LoRaWAN (AU915-928 plan, channels at 200 kHz spacing from 915.2--927.8 MHz), Zigbee, Z-Wave (~921.4 MHz in AU), RFID (UHF backscatter), Meshtastic, various IoT devices. 1 W EIRP max. The Things Network uses sub-band 2 (916.8--918.2 MHz). Bursty signals visible on waterfall. |

---

### 15. DME / TACAN (Aviation Distance Measuring)

| Field | Value |
|---|---|
| **Frequency range** | 962.000--1213.000 MHz |
| **Center for SDR** | 1090.000 MHz |
| **Mode** | RAW / AM (pulse) |
| **Region** | International |
| **Description** | Distance Measuring Equipment used by aircraft navigation. Pulsed signals, paired with VOR stations. TACAN is the military equivalent. Shares band with ADS-B and Mode S. Strong pulsed signals visible across the entire band on waterfall. |

---

### 16. ADS-B / Mode S (1090 MHz)

| Field | Value |
|---|---|
| **Frequency range** | 1088.800--1091.200 MHz |
| **Center for SDR** | 1090.000 MHz |
| **Mode** | RAW (pulse position modulation) |
| **Region** | International |
| **Description** | ADS-B 1090ES (Extended Squitter) -- aircraft broadcast position, altitude, speed, callsign. Mode S transponder replies on 1090 MHz, interrogations on 1030 MHz. Decodable with dump1090 / readsb software. Extremely active -- one of the best SDR targets. Every aircraft with a transponder is visible. Also carries TCAS and military IFF replies. |

---

### 17. Mode S Interrogation (1030 MHz)

| Field | Value |
|---|---|
| **Frequency range** | 1028.800--1031.200 MHz |
| **Center for SDR** | 1030.000 MHz |
| **Mode** | RAW (pulse) |
| **Region** | International |
| **Description** | Secondary surveillance radar interrogation frequency. Ground-based radar and TCAS interrogate aircraft transponders on 1030 MHz; aircraft reply on 1090 MHz. Pulsed signals visible on waterfall near airports. |

---

### 18. GPS L5 / Galileo E5a / BeiDou B2a

| Field | Value |
|---|---|
| **Frequency range** | 1164.000--1189.000 MHz |
| **Center for SDR** | 1176.450 MHz |
| **Mode** | RAW (CDMA/BPSK spread spectrum) |
| **Region** | International |
| **Description** | Shared GNSS frequency at 1176.45 MHz. GPS L5 (civil safety-of-life), Galileo E5a, BeiDou B2a, QZSS L5, NavIC L5, SBAS L5. Spread-spectrum signals below noise floor for individual satellites, but the combined "hump" from all satellites is visible on waterfall with a good antenna and LNA. |

---

### 19. GLONASS L3

| Field | Value |
|---|---|
| **Frequency range** | 1200.000--1209.000 MHz |
| **Center for SDR** | 1202.025 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | GLONASS G3 (L3) signal at 1202.025 MHz. Currently only a few satellites broadcasting. Nearby: Galileo E5b (1207.14 MHz) and BeiDou B2I/B2b (1207.14 MHz). Weak spread-spectrum signals. |

---

### 20. GPS L2

| Field | Value |
|---|---|
| **Frequency range** | 1215.000--1240.000 MHz |
| **Center for SDR** | 1227.600 MHz |
| **Mode** | RAW (CDMA spread spectrum) |
| **Region** | International |
| **Description** | GPS L2 at 1227.60 MHz. Carries civilian L2C signal (available on most modern GPS satellites) and military P(Y) code. Also QZSS L2. Spread-spectrum, below noise floor for individual satellites. |

---

### 21. Amateur Radio 23cm Band

| Field | Value |
|---|---|
| **Frequency range** | 1240.000--1300.000 MHz |
| **Center for SDR** | 1296.100 MHz |
| **Mode** | USB / NFM |
| **Region** | International (ITU Region 3) |
| **Description** | Amateur 23cm microwave band. SSB calling frequency 1296.1 MHz (USB). Used for weak-signal work, Earth-Moon-Earth (EME), amateur satellite uplinks/downlinks, ATV, and digital modes. Advanced and Standard licence holders in VK. Low activity but rewarding when active. Shared with aeronautical radionavigation. |

---

### 22. GLONASS G2 (L2)

| Field | Value |
|---|---|
| **Frequency range** | 1242.937--1248.625 MHz |
| **Center for SDR** | 1246.000 MHz |
| **Mode** | RAW (FDMA spread spectrum) |
| **Region** | International |
| **Description** | GLONASS L2 band. FDMA -- each satellite uses a slightly different frequency around 1246 MHz center. Overlaps with the amateur 23cm band. Spread-spectrum, below noise floor individually. |

---

### 23. Galileo E6 / BeiDou B3

| Field | Value |
|---|---|
| **Frequency range** | 1260.000--1300.000 MHz |
| **Center for SDR** | 1278.750 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | Galileo E6 at 1278.75 MHz (encrypted high-precision commercial service) and BeiDou B3 at 1268.52 MHz. Also QZSS L6 at 1278.75 MHz. Within the amateur 23cm band allocation. |

---

### 24. Hydrogen Line (Radio Astronomy)

| Field | Value |
|---|---|
| **Frequency range** | 1400.000--1427.000 MHz (protected) |
| **Center for SDR** | 1420.406 MHz |
| **Mode** | RAW (natural emission) |
| **Region** | International (ITU protected band -- no transmissions allowed) |
| **Description** | 21cm hydrogen line at 1420.405752 MHz. The most important frequency in radio astronomy. Produced by the spin-flip transition of neutral hydrogen atoms. ITU prohibits active transmissions in 1400--1427 MHz. With a suitable dish antenna and LNA, the galactic hydrogen emission is detectable with an SDR. The Milky Way's spiral arms can be mapped. A popular amateur radio astronomy project. |

---

### 25. Inmarsat L-Band Downlink

| Field | Value |
|---|---|
| **Frequency range** | 1525.000--1559.000 MHz |
| **Center for SDR** | 1541.000 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | Inmarsat geostationary satellite downlink. Maritime, aviation, and land-mobile satellite communications. Aeronautical services cluster around 1545 MHz. Also Thuraya satellite phones (1525--1559 MHz downlink). Requires LHCP antenna and LNA for good reception. Signals are continuous and relatively strong with proper antenna. Decodable with Jaero software for ACARS-over-satellite messages. |

---

### 26. BeiDou B1I

| Field | Value |
|---|---|
| **Frequency range** | 1559.000--1563.000 MHz |
| **Center for SDR** | 1561.098 MHz |
| **Mode** | RAW |
| **Region** | International (China's GNSS) |
| **Description** | BeiDou-2 B1I signal at 1561.098 MHz. Legacy BeiDou signal, still transmitted by newer BeiDou-3 satellites alongside B1C. CDMA spread spectrum. |

---

### 27. GPS L1 / Galileo E1 / BeiDou B1C / GLONASS G1

| Field | Value |
|---|---|
| **Frequency range** | 1563.000--1610.000 MHz |
| **Center for SDR** | 1575.420 MHz |
| **Mode** | RAW (CDMA/FDMA spread spectrum) |
| **Region** | International |
| **Description** | The primary GNSS frequency. GPS L1 C/A at 1575.42 MHz, Galileo E1, BeiDou B1C, QZSS L1, SBAS L1. GLONASS G1 (L1) spans 1598--1605 MHz using FDMA. This is the densest GNSS frequency allocation. With a patch antenna and LNA, the combined spread-spectrum "hump" is visible on waterfall. GPS signals are decodable with gnss-sdr software. |

---

### 28. Iridium Satellite Constellation

| Field | Value |
|---|---|
| **Frequency range** | 1616.000--1626.500 MHz |
| **Center for SDR** | 1621.250 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | Iridium LEO satellite constellation. 66 active satellites in 6 orbital planes. TDD on 1616--1626.5 MHz for both uplink and downlink to user terminals. DEQPSK modulation, 31.5 kHz occupied bandwidth per channel. Ring alerts and simplex messaging on 1626.0--1626.5 MHz. Strong, frequent bursts visible with an SDR and simple antenna. Decodable with iridium-toolkit and gr-iridium. Historically famous for "Iridium flares" (optical, now gone with NEXT satellites). |

---

### 29. GOES HRIT/EMWIN Weather Satellite

| Field | Value |
|---|---|
| **Frequency range** | 1693.000--1695.200 MHz |
| **Center for SDR** | 1694.100 MHz |
| **Mode** | RAW (BPSK) |
| **Region** | International (primarily Americas, but receivable globally) |
| **Description** | GOES-R series (GOES-16/18) HRIT/EMWIN combined downlink at 1694.1 MHz. 400 kbps BPSK, 1.2 MHz bandwidth. Weather imagery, EMWIN text products. Requires a ~1m dish and LNA from Australia (low elevation angles to Pacific GOES satellites). Legacy LRIT was at 1691.0 MHz. Russian Elektro-L satellites also transmit LRIT on 1691 MHz and are better positioned for Australian reception. |

---

### 30. LTE Band 3 -- 1800 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 1805.000--1880.000 MHz (downlink) |
| **Center for SDR** | 1842.500 MHz |
| **Mode** | RAW |
| **Region** | International (global LTE band) |
| **Description** | 1800 MHz cellular downlink. Major Australian 4G band used by Telstra, Optus, and Vodafone. 75 MHz of downlink spectrum. Also Vodafone 5G NR n3. OFDM signal blocks clearly visible on waterfall. One of the busiest cellular bands. |

---

### 31. DECT Cordless Phones

| Field | Value |
|---|---|
| **Frequency range** | 1880.000--1900.000 MHz |
| **Center for SDR** | 1890.000 MHz |
| **Mode** | RAW |
| **Region** | Australia, Europe, Asia, NZ |
| **Description** | Digital Enhanced Cordless Telecommunications. 10 channels from 1881.792 to 1897.344 MHz, 1.728 MHz channel spacing. FDMA/TDMA. Used by cordless home phones, business DECT systems, baby monitors. Operates under ACMA class licence in Australia. DECT-2020 NR and DECT evolution technologies are upcoming. Active in residential areas. |

---

### 32. LTE Band 1 -- 2100 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 2110.000--2170.000 MHz (downlink) |
| **Center for SDR** | 2140.000 MHz |
| **Mode** | RAW |
| **Region** | International (global LTE/5G band) |
| **Description** | 2100 MHz cellular downlink. FDD, 60 MHz bandwidth. In Australia: Optus and Vodafone 5G NR n1. Previously Telstra 3G (now shutdown). OFDM blocks visible on waterfall. |

---

### 33. Amateur Radio 13cm Band (lower segment)

| Field | Value |
|---|---|
| **Frequency range** | 2300.000--2302.000 MHz |
| **Center for SDR** | 2301.000 MHz |
| **Mode** | USB / NFM |
| **Region** | Australia (ITU Region 3) |
| **Description** | Narrow 2 MHz amateur allocation at the bottom of the 13cm band. Advanced licence holders only. Very low activity. Adjacent to cellular Band 40. |

---

### 34. LTE Band 40 -- 2300 MHz (4G/5G TDD)

| Field | Value |
|---|---|
| **Frequency range** | 2300.000--2400.000 MHz |
| **Center for SDR** | 2350.000 MHz |
| **Mode** | RAW |
| **Region** | International (TDD band) |
| **Description** | 2300 MHz TDD cellular band. In Australia: Optus 4G/5G (from old Vivid Wireless spectrum) in metro areas, NBN in some regional areas. 100 MHz total bandwidth, shared uplink/downlink via time division. Overlaps with the amateur 13cm lower segment. TDD bursts visible on waterfall. |

---

### 35. WiFi 2.4 GHz / Bluetooth / Zigbee (ISM 2400 MHz)

| Field | Value |
|---|---|
| **Frequency range** | 2400.000--2483.500 MHz |
| **Center for SDR** | 2437.000 MHz (WiFi Ch 6) |
| **Mode** | RAW |
| **Region** | International (global ISM band) |
| **Description** | The most congested ISM band globally. WiFi 802.11b/g/n/ax (channels 1--13, each 20--40 MHz wide, centered 2412--2472 MHz), Bluetooth (2402--2480 MHz, 79 channels at 1 MHz for Classic, 40 at 2 MHz for BLE), Zigbee (2.4 GHz band, 16 channels), amateur radio 13cm band (2400--2450 MHz in VK). Also microwave ovens (~2450 MHz), wireless mice/keyboards, baby monitors. Extremely busy -- always something visible on waterfall. |

---

### 36. Amateur Radio 13cm Band (upper segment)

| Field | Value |
|---|---|
| **Frequency range** | 2400.000--2450.000 MHz |
| **Center for SDR** | 2400.100 MHz |
| **Mode** | USB / NFM |
| **Region** | International (ITU Region 3) |
| **Description** | Amateur 13cm allocation overlapping the 2.4 GHz ISM band. Available to Advanced and Standard licence holders in VK. Used for weak-signal work, satellite, and ATV. Heavily shared with WiFi/Bluetooth/consumer devices. SSB calling frequency around 2400.1 MHz. |

---

### 37. Globalstar Satellite Downlink

| Field | Value |
|---|---|
| **Frequency range** | 2483.500--2500.000 MHz |
| **Center for SDR** | 2491.750 MHz |
| **Mode** | RAW (CDMA) |
| **Region** | International |
| **Description** | Globalstar LEO satellite constellation downlink (S-band). 32 satellites in 8 orbital planes at 52deg inclination. CDMA access, voice and low-rate data services. Uplink is on L-band (1610--1626.5 MHz). Signals are spread-spectrum and below noise floor without specialized processing, but the band shows some energy with a good antenna. Adjacent to (just above) the 2.4 GHz ISM band. |

---

### 38. LTE Band 7 -- 2600 MHz (4G/5G)

| Field | Value |
|---|---|
| **Frequency range** | 2620.000--2690.000 MHz (downlink) |
| **Center for SDR** | 2655.000 MHz |
| **Mode** | RAW |
| **Region** | International |
| **Description** | 2600 MHz FDD cellular downlink. In Australia: Optus and Telstra 4G/5G. 70 MHz downlink bandwidth. Also Telstra 5G NR n7. Telstra has reserved 2620--2630 MHz for SpaceX satellite-to-mobile. OFDM blocks visible on waterfall. High-capacity urban band. |

---

### 39. S-Band Weather Radar

| Field | Value |
|---|---|
| **Frequency range** | 2700.000--2900.000 MHz |
| **Center for SDR** | 2800.000 MHz |
| **Mode** | RAW (pulsed) |
| **Region** | International |
| **Description** | Bureau of Meteorology S-band weather radars operate in 2700--2900 MHz. Adelaide has a Doppler dual-polarisation radar (Buckland Park, north of Adelaide). Peak power up to ~750 kW, pulsed. Extremely strong signals near the radar site -- can overwhelm SDR front-end. Visible as periodic sweeping bursts on waterfall. Also used by airport surveillance radar. |

---

### 40. Amateur Radio 9cm Band

| Field | Value |
|---|---|
| **Frequency range** | 3300.000--3600.000 MHz |
| **Center for SDR** | 3400.000 MHz |
| **Mode** | USB / NFM |
| **Region** | International (ITU Region 3) |
| **Description** | Amateur 9cm microwave band. Advanced licence only in VK. 3400--3600 MHz is now restricted due to 5G n78 allocation. Very low amateur activity. Weak-signal SSB/CW work. This band is being progressively reallocated to 5G cellular in Australia. |

---

### 41. 5G NR n78 -- 3500 MHz (5G TDD)

| Field | Value |
|---|---|
| **Frequency range** | 3400.000--3800.000 MHz |
| **Center for SDR** | 3600.000 MHz |
| **Mode** | RAW |
| **Region** | International (primary global 5G band) |
| **Description** | The primary 5G band in Australia. TDD operation across 3400--3800 MHz. Adelaide allocations from the 2018 and 2023 ACMA auctions: Telstra 3575--3610 MHz + 3700--3770 MHz, TPG/Vodafone 3610--3670 MHz + 3770--3800 MHz. All three carriers (Telstra, Optus, Vodafone) deploy n78 in metro Adelaide. Massive MIMO with beamforming. TDD pattern shows alternating uplink/downlink bursts on waterfall. Very active in urban areas. |

---

### 42. FPV Drone Video (1.3 GHz)

| Field | Value |
|---|---|
| **Frequency range** | 1240.000--1300.000 MHz |
| **Center for SDR** | 1280.000 MHz |
| **Mode** | WFM / RAW |
| **Region** | International (amateur band, licence required) |
| **Description** | 1.2/1.3 GHz FPV video transmission used by drone operators (requires amateur licence in most countries). Good range and obstacle penetration. Shares the amateur 23cm band. Wideband FM analogue video or digital video links. Not common in Australia due to regulatory restrictions but occasionally seen. |

---

## Quick Reference: Suggested SDR Profiles

Sorted by center frequency for easy scrolling in OpenWebRX+ or similar software.

| # | Profile Name | Center (MHz) | Mode | Notes |
|---|---|---|---|---|
| 1 | Deuterium Line | 327.400 | RAW | Radio astronomy, extremely weak |
| 2 | Military UHF Air | 340.000 | AM | Military aircraft voice |
| 3 | Radiosondes | 401.500 | NFM | BOM weather balloons, twice daily |
| 4 | EPIRB/SAR 406 | 406.050 | RAW | Emergency beacons |
| 5 | P25 SAGRN | 415.000 | NFM | SA government/emergency services |
| 6 | 70cm Amateur | 439.000 | NFM | VK5 repeater outputs |
| 7 | ISM 433 MHz | 433.920 | RAW | Key fobs, weather stations, IoT |
| 8 | PMR446 | 446.100 | NFM | European walkie-talkies (reference) |
| 9 | AU UHF CB | 476.900 | NFM | Australian CB radio |
| 10 | C44 Adelaide TV | 564.500 | RAW | Community TV (UHF Ch 33) |
| 11 | Adelaide SBS (city) | 571.500 | RAW | SBS UHF (Grenfell retransmitter) |
| 12 | Adelaide Seven (city) | 578.500 | RAW | Seven UHF (Grenfell retransmitter) |
| 13 | Adelaide Nine (city) | 585.500 | RAW | Nine UHF (Grenfell retransmitter) |
| 14 | Adelaide Ten (city) | 592.500 | RAW | Ten UHF (Grenfell retransmitter) |
| 15 | Adelaide ABC (city) | 606.500 | RAW | ABC UHF (Grenfell retransmitter) |
| 16 | LTE 700 DL | 780.000 | RAW | 4G/5G Band 28 downlink |
| 17 | LTE 850 DL | 880.000 | RAW | 4G/5G Band 5 downlink |
| 18 | LTE 900 DL | 947.000 | RAW | 4G/5G Band 8 downlink |
| 19 | ISM 915 / LoRa | 918.000 | RAW | LoRaWAN AU915, IoT, Meshtastic |
| 20 | ADS-B 1090 | 1090.000 | RAW | Aircraft tracking |
| 21 | Mode S Interrogation | 1030.000 | RAW | SSR interrogation |
| 22 | GNSS L5/E5a | 1176.450 | RAW | GPS L5, Galileo E5a, BeiDou B2a |
| 23 | GNSS L2 | 1227.600 | RAW | GPS L2, GLONASS L2 nearby |
| 24 | 23cm Amateur | 1296.100 | USB | SSB calling frequency |
| 25 | Hydrogen Line | 1420.406 | RAW | Radio astronomy, 21cm HI line |
| 26 | Inmarsat L-band | 1541.000 | RAW | Satellite comms downlink |
| 27 | GPS L1 / Galileo E1 | 1575.420 | RAW | Primary GNSS frequency |
| 28 | GLONASS G1 | 1602.000 | RAW | Russian GNSS L1 |
| 29 | Iridium | 1621.250 | RAW | LEO satellite bursts |
| 30 | GOES HRIT | 1694.100 | RAW | Weather satellite imagery |
| 31 | LTE 1800 DL | 1842.500 | RAW | 4G/5G Band 3 downlink |
| 32 | DECT | 1890.000 | RAW | Cordless phones |
| 33 | LTE 2100 DL | 2140.000 | RAW | 4G/5G Band 1 downlink |
| 34 | LTE 2300 TDD | 2350.000 | RAW | 4G/5G Band 40 TDD |
| 35 | WiFi Ch 1 | 2412.000 | RAW | 802.11 b/g/n/ax |
| 36 | WiFi Ch 6 | 2437.000 | RAW | 802.11 b/g/n/ax |
| 37 | WiFi Ch 11 | 2462.000 | RAW | 802.11 b/g/n/ax |
| 38 | Globalstar DL | 2491.750 | RAW | LEO satellite CDMA |
| 39 | LTE 2600 DL | 2655.000 | RAW | 4G/5G Band 7 downlink |
| 40 | S-Band Wx Radar | 2800.000 | RAW | BOM weather radar |
| 41 | 9cm Amateur | 3400.000 | USB | Amateur microwave (restricted) |
| 42 | 5G n78 (Telstra) | 3592.500 | RAW | 5G TDD Adelaide |
| 43 | 5G n78 (TPG/VHA) | 3640.000 | RAW | 5G TDD Adelaide |
| 44 | 5G n78 (upper) | 3750.000 | RAW | 5G TDD Adelaide (3.7 GHz) |

---

## Notes

### What the PlutoSDR Cannot Receive (Below 325 MHz)

For completeness, notable allocations just below the PlutoSDR's range:

- **AIS Maritime** -- 161.975 / 162.025 MHz (VHF marine channels 87B/88B)
- **VHF Airband** -- 118--136 MHz
- **FM Broadcast** -- 87.5--108 MHz
- **DAB+ Digital Radio** -- 174--230 MHz (Adelaide uses Band III)
- **Adelaide VHF TV** -- 177.5--226.5 MHz (Seven, SBS, Nine, Ten, ABC from Mt Lofty)
- **Military UHF** -- 225--325 MHz (lower portion)
- **Amateur 2m band** -- 144--148 MHz
- **NOAA/Meteor weather satellites** -- 137 MHz
- **Orbcomm satellites** -- 137--138 MHz

### What the PlutoSDR Cannot Receive (Above 3800 MHz)

- **WiFi 5 GHz** -- 5.150--5.850 GHz
- **FPV Drone Video 5.8 GHz** -- 5.650--5.925 GHz
- **Starlink Ku-band** -- 10.7--12.7 GHz

### SDR Tips

1. **Best beginner targets:** UHF CB (476.9 MHz), ADS-B (1090 MHz), radiosondes (401.5 MHz), and ISM 433 MHz are all highly active and easy to receive.
2. **L-band satellites** (Inmarsat, Iridium, GNSS): Require an LNA and appropriate antenna (patch or helix with correct polarisation).
3. **Cellular bands:** Cannot be decoded (encrypted) but the OFDM signal structure is clearly visible and interesting on waterfall.
4. **Weather radar:** Be cautious near radar sites -- the pulsed signal can saturate the SDR front-end.
5. **DVB-T:** Each channel is 7 MHz wide, wider than a 2.4 MHz SDR profile. You can see the signal envelope but cannot demodulate it at 2.4 MHz sample rate.

### Sources

- [ACMA Australian Radiofrequency Spectrum Plan](https://www.acma.gov.au/australian-radiofrequency-spectrum-plan)
- [ACMA Band Plans](https://www.acma.gov.au/band-plans-allocate-spectrum)
- [Whirlpool Australian Mobile Network Frequencies](https://whirlpool.net.au/wiki/mobile_phone_frequencies)
- [Whirlpool Digital TV Channels](https://whirlpool.net.au/wiki/digital_channels)
- [OzDigitalTV Adelaide Crafers](https://ozdigitaltv.com/transmitters/SA/218-Crafers)
- [OzDigitalTV Adelaide Grenfell](https://ozdigitaltv.com/transmitters/SA/420-Adelaide)
- [VKHam Amateur Frequency Allocations](https://www.vkham.com/resources/vk-general-radio-info/amateur-frequencies)
- [Australian Amateur Band Plans (WIA)](https://vkradioamateurs.org/wp-content/uploads/2018/02/Australian-Amateur-Band-Plans.pdf)
- [RadioReference UHF CB Australia](https://www.radioreference.com/db/aid/10724)
- [ACMA UHF CB Class Licence](https://www.acma.gov.au/licences/citizen-band-radio-stations-class-licence)
- [Australian LTE Band 28](https://www.frequencycheck.com/bands/lte-band-28-700-apt)
- [ACMA 3.6 GHz Auction Results](https://www.acma.gov.au/auction-summary-36-ghz-band-2018)
- [ACMA 3.4/3.7 GHz Allocation Summary](https://www.acma.gov.au/allocation-summary-3437-ghz-bands-2023)
- [AREG Automatic Radiosonde Reception](https://www.areg.org.au/archives/209471)
- [GNSS Frequency Bands (NovAtel)](https://novatel.com/support/known-solutions/gnss-frequencies-and-signals)
- [Iridium Signal ID Wiki](https://www.sigidwiki.com/wiki/Iridium)
- [NOAA GOES HRIT](https://www.noaasis.noaa.gov/GOES/HRIT/reception.html)
- [Wikipedia: Statewide Government Trunked Radio Systems in Australia](https://en.wikipedia.org/wiki/Statewide_government_trunked_radio_systems_in_Australia)
- [PMR446 Wikipedia](https://en.wikipedia.org/wiki/PMR446)
- [ISM Radio Band Wikipedia](https://en.wikipedia.org/wiki/ISM_radio_band)
- [LoRa Frequency Australia (RF Wireless World)](https://www.rfwireless-world.com/terminology/lora-frequency-australia)
- [Hydrogen Line Wikipedia](https://en.wikipedia.org/wiki/Hydrogen_line)
- [ACMA DECT 1.9 GHz](https://www.acma.gov.au/19-ghz-spectrum-arrangements)
