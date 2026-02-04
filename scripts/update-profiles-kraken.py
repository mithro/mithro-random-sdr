#!/usr/bin/env python3
"""Update OpenWebRX+ settings.json with comprehensive SDR profiles for KrakenSDR.

Covers all notable radio frequency allocations within the RTL-SDR's
~24 MHz -- 1766 MHz range for Australia and internationally.

Each of the 5 RTL-SDR receivers gets the full profile set so users
can tune each receiver independently to any frequency of interest.

Usage:
    python3 update-profiles-kraken.py settings.json
"""

import json
import sys
from collections import OrderedDict

SR = 2_400_000   # 2.4 MHz standard sample rate
RF_GAIN = 49.6   # Max RTL-SDR R820T2 gain (dB) — needed for ADS-B at 1090 MHz

# Receiver location — 38 Arlington Tce, Welland SA 5007 (street front left)
RECEIVER_GPS = {"lat": -34.9010, "lon": 138.5604}
RECEIVER_GRID = "PF95gc"
RECEIVER_LOCATION = "Welland, Adelaide, Australia"
RECEIVER_ASL = 23  # metres above sea level

# All background service decoders to enable.
# Each requires specific binaries installed on the target system:
#   wsjtx:          ft8 ft4 jt65 jt9 wspr fst4 fst4w q65
#   js8call:        js8
#   built-in:       navtex dsc sstv fax
#   direwolf:       packet ais
#   multimon-ng:    page eas
#   csdr-skimmer:   cwskimmer rttyskimmer
#   rtl_433:        ism wmbus
#   dumphfdl:       hfdl
#   dumpvdl2:       vdl2
#   acarsdec:       acars
#   dump1090:       adsb
#   dump978:        uat
#   sonde-decoders: sonde-rs41 sonde-dfm9 sonde-dfm17 sonde-mts01 sonde-m10 sonde-m20
#   lame:           audio
SERVICE_DECODERS = [
    "ft8", "ft4", "jt65", "jt9", "wspr", "fst4", "fst4w", "q65",
    "js8",
    "navtex", "dsc",
    "packet", "ais",
    "page",
    "cwskimmer", "rttyskimmer",
    "sstv", "fax",
    "eas",
    "ism", "wmbus",
    "hfdl", "vdl2", "acars", "adsb", "uat",
    "sonde-rs41", "sonde-dfm9", "sonde-dfm17", "sonde-mts01", "sonde-m10", "sonde-m20",
    "audio",
]

# (key, name, center_freq_hz, start_freq_hz, start_mod)
# Ordered by center frequency. Covers ~24 MHz to ~1766 MHz (RTL-SDR range).
PROFILES = [
    # --- ADS-B (default profile — loads first) ---
    ("adsb1090",      "1090 MHz ADS-B",                    1_090_000_000, 1_090_000_000, "adsb"),
    # --- Broadcast ---
    ("fm_broadcast",  "FM Broadcast (88-108 MHz)",            98_000_000,  98_000_000, "wfm"),
    # --- VHF Air ---
    ("airband_low",   "118 MHz VHF Airband (Tower/Ground)",  121_500_000, 121_500_000, "am"),
    ("airband_high",  "130 MHz VHF Airband (Enroute/ATIS)",  130_000_000, 127_600_000, "am"),
    # --- Weather Satellites ---
    ("noaa_apt",      "137 MHz NOAA Weather Satellite",      137_500_000, 137_100_000, "wfm"),
    # --- 2m Amateur ---
    ("2m_fm",         "2m FM Repeaters (146 MHz)",           146_000_000, 146_000_000, "nfm"),
    ("2m_ssb",        "2m SSB/CW (144.1 MHz)",              144_100_000, 144_100_000, "usb"),
    # --- VHF Marine ---
    ("marine_vhf",    "156 MHz Marine VHF (Ch 16)",          156_800_000, 156_800_000, "nfm"),
    # --- Radio Astronomy ---
    ("deuterium",     "327 MHz Deuterium Line",              327_400_000, 327_400_000, "usb"),
    # --- Military ---
    ("mil_uhf",       "340 MHz Military UHF Air",            340_000_000, 340_000_000, "am"),
    # --- Weather / Science ---
    ("sonde",         "Radiosondes (400-405 MHz)",           402_500_000, 402_500_000, "nfm"),
    ("epirb",         "406 MHz EPIRB / COSPAS-SARSAT",       406_050_000, 406_050_000, "nfm"),
    # --- Public Safety ---
    ("p25_sagrn",     "415 MHz P25 SAGRN Emergency Svcs",    415_000_000, 415_000_000, "nfm"),
    # --- Amateur 70cm digital ---
    ("70cm_digital",  "70cm Digital (weak-signal modes)",     432_200_000, 432_174_000, "usb"),
    # --- ISM ---
    ("ism433",        "433 MHz ISM",                         433_920_000, 433_920_000, "nfm"),
    # --- Amateur 70cm voice ---
    ("70cm",          "70cm Amateur",                        439_000_000, 439_000_000, "nfm"),
    # --- PMR446 ---
    ("pmr446",        "446 MHz PMR446",                      446_100_000, 446_093_750, "nfm"),
    # --- Australian UHF CB ---
    ("uhf_cb",        "477 MHz Australian UHF CB",           476_900_000, 476_425_000, "nfm"),
    # --- DVB-T Adelaide ---
    ("dvbt_c44",      "564 MHz DVB-T C44 Adelaide",          564_500_000, 564_500_000, "nfm"),
    ("dvbt_sbs",      "571 MHz DVB-T SBS Adelaide",          571_500_000, 571_500_000, "nfm"),
    ("dvbt_seven",    "578 MHz DVB-T Seven Adelaide",        578_500_000, 578_500_000, "nfm"),
    ("dvbt_nine",     "585 MHz DVB-T Nine Adelaide",         585_500_000, 585_500_000, "nfm"),
    ("dvbt_ten",      "592 MHz DVB-T Ten Adelaide",          592_500_000, 592_500_000, "nfm"),
    ("dvbt_abc",      "606 MHz DVB-T ABC Adelaide",          606_500_000, 606_500_000, "nfm"),
    # --- Cellular ---
    ("lte_700",       "780 MHz LTE Band 28 (700 DL)",        780_000_000, 780_000_000, "nfm"),
    ("lte_850",       "880 MHz LTE Band 5 (850 DL)",         880_000_000, 880_000_000, "nfm"),
    # --- ISM 868 ---
    ("ism868",        "868 MHz ISM / Wireless M-Bus",        868_000_000, 868_000_000, "nfm"),
    # --- ISM 915 AU ---
    ("ism915",        "920 MHz ISM / LoRa AU",               920_000_000, 920_000_000, "nfm"),
    # --- Cellular 900 ---
    ("lte_900",       "947 MHz LTE Band 8 (900 DL)",         947_000_000, 947_000_000, "nfm"),
    # --- UAT ---
    ("uat978",        "978 MHz UAT",                         978_000_000, 978_000_000, "nfm"),
    # --- Aviation ---
    ("mode_s",        "1030 MHz Mode S Interrogation",     1_030_000_000, 1_030_000_000, "nfm"),
    # --- GNSS ---
    ("gnss_l5",       "1176 MHz GNSS L5 / Galileo E5a",   1_176_450_000, 1_176_450_000, "usb"),
    ("gnss_l2",       "1227 MHz GPS L2",                   1_227_600_000, 1_227_600_000, "usb"),
    # --- Amateur 23cm ---
    ("23cm",          "23cm Amateur (1296 MHz)",           1_296_000_000, 1_296_100_000, "usb"),
    # --- Radio Astronomy ---
    ("hline",         "1420 MHz Hydrogen Line (21cm)",     1_420_405_000, 1_420_405_000, "usb"),
    # --- Satellite ---
    ("inmarsat",      "1541 MHz Inmarsat L-band",          1_541_000_000, 1_541_000_000, "nfm"),
    ("gps_l1",        "1575 MHz GPS L1 / Galileo E1",     1_575_420_000, 1_575_420_000, "usb"),
    ("glonass_l1",    "1602 MHz GLONASS L1",               1_602_000_000, 1_602_000_000, "usb"),
    ("iridium",       "1621 MHz Iridium",                  1_621_250_000, 1_621_250_000, "nfm"),
    # --- Satellite imagery ---
    ("lrit",          "1691 MHz Elektro-L LRIT",           1_691_000_000, 1_691_000_000, "nfm"),
    ("goes_hrit",     "1694 MHz GOES HRIT",                1_694_100_000, 1_694_100_000, "nfm"),
]

RECEIVER_NAMES = {
    "ch0": "Ch0",
    "ch1": "Ch1",
    "ch2": "Ch2",
    "ch3": "Ch3",
    "ch4": "Ch4",
}


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <settings.json>")
        sys.exit(1)

    path = sys.argv[1]
    with open(path) as f:
        settings = json.load(f)

    total_added = 0
    total_kept = 0

    for sdr_key, sdr in settings["sdrs"].items():
        old_profiles = sdr.get("profiles", {})
        new_profiles = OrderedDict()

        for key, name, center_freq, start_freq, start_mod in PROFILES:
            profile = {
                "name": name,
                "center_freq": center_freq,
                "samp_rate": SR,
                "start_freq": start_freq,
                "start_mod": start_mod,
            }
            # Preserve extra keys from old profiles (tuning_step, etc.)
            if key in old_profiles:
                for k, v in old_profiles[key].items():
                    if k not in profile:
                        profile[k] = v
            new_profiles[key] = profile

        sdr["profiles"] = new_profiles

        sdr["name"] = RECEIVER_NAMES.get(sdr_key, sdr_key)
        sdr["rf_gain"] = RF_GAIN

        added = set(new_profiles) - set(old_profiles)
        kept = set(new_profiles) & set(old_profiles)
        total_added += len(added)
        total_kept += len(kept)

        print(f"{sdr_key}: {len(old_profiles)} -> {len(new_profiles)} profiles "
              f"({len(added)} new, {len(kept)} kept)")

    # Receiver metadata
    settings["receiver_gps"] = RECEIVER_GPS
    settings["receiver_grid"] = RECEIVER_GRID
    settings["receiver_location"] = RECEIVER_LOCATION
    settings["receiver_asl"] = RECEIVER_ASL

    # Enable all background service decoders
    settings["services_enabled"] = True
    settings["services_decoders"] = SERVICE_DECODERS

    # MQTT reporting to central broker
    settings["mqtt_enabled"] = True
    settings["mqtt_host"] = "sdr-mqtt.iot.welland.mithis.com"
    settings["mqtt_client_id"] = "openwebrx-kraken"
    settings["mqtt_use_ssl"] = False
    settings["mqtt_topic"] = "sdr/kraken"
    settings["report_clients"] = True
    settings["report_radio"] = True
    settings["mqtt_chat"] = True
    settings["mqtt_aircraft"] = True
    settings["mqtt_ais"] = True
    settings["mqtt_aprs"] = True
    settings["mqtt_wsjt"] = True
    settings["mqtt_sonde"] = True

    # Disable bot banning so the phantom WebSocket client isn't blocked.
    settings["bot_ban_enabled"] = False

    with open(path, "w") as f:
        json.dump(settings, f, indent=2)
        f.write("\n")

    print(f"\nTotal: {total_added} new profiles across {len(settings['sdrs'])} receivers")
    print(f"Service decoders: {len(SERVICE_DECODERS)} enabled")
    print(f"\nAll {len(PROFILES)} profiles:")
    for key, name, center_freq, _, start_mod in PROFILES:
        freq_mhz = center_freq / 1e6
        print(f"  {key:20s} {freq_mhz:10.3f} MHz  {start_mod:4s}  {name}")


if __name__ == "__main__":
    main()
