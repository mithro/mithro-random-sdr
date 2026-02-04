#!/usr/bin/env python3
"""Update OpenWebRX+ settings.json with comprehensive SDR profiles.

Covers all notable radio frequency allocations within the PlutoSDR's
325 MHz -- 3.8 GHz range for Australia and internationally.

Usage:
    # Fetch, update, and push back:
    scp -6 tim@rpi-sdr-pluto.welland.mithis.com:/var/lib/openwebrx/settings.json settings.json
    python3 update-profiles.py settings.json
    scp -6 settings.json tim@rpi-sdr-pluto.welland.mithis.com:/tmp/settings.json
    ssh -6 tim@rpi-sdr-pluto.welland.mithis.com 'sudo cp /tmp/settings.json /var/lib/openwebrx/settings.json && sudo systemctl restart openwebrx'
"""

import json
import sys
from collections import OrderedDict

SR = 2_400_000  # 2.4 MHz standard sample rate
RF_GAIN = 73    # PlutoSDR gain (dB)

# Receiver location — 38 Arlington Tce, Welland SA 5007 (street front left)
RECEIVER_GPS = {"lat": -34.9010, "lon": 138.5604}
RECEIVER_GRID = "PF95gc"
RECEIVER_LOCATION = "Welland, Adelaide, Australia"
RECEIVER_ASL = 23  # metres above sea level

# All background service decoders to enable.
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
# Ordered by center frequency for a logical dropdown in OpenWebRX+.
PROFILES = [
    # --- Radio Astronomy ---
    ("deuterium",    "327 MHz Deuterium Line",               327_400_000, 327_400_000, "usb"),
    # --- Military ---
    ("mil_uhf",      "340 MHz Military UHF Air",             340_000_000, 340_000_000, "am"),
    # --- Weather / Science ---
    ("sonde",        "Radiosondes (400-405 MHz)",            402_500_000, 402_500_000, "nfm"),
    ("epirb",        "406 MHz EPIRB / COSPAS-SARSAT",        406_050_000, 406_050_000, "nfm"),
    # --- Public Safety ---
    ("p25_sagrn",    "415 MHz P25 SAGRN Emergency Svcs",     415_000_000, 415_000_000, "nfm"),
    # --- Amateur 70cm digital ---
    ("70cm_digital", "70cm Digital (weak-signal modes)",      432_200_000, 432_174_000, "usb"),
    # --- ISM ---
    ("ism433",       "433 MHz ISM",                          433_920_000, 433_920_000, "nfm"),
    # --- Amateur 70cm voice ---
    ("70cm",         "70cm Amateur",                         439_000_000, 439_000_000, "nfm"),
    # --- PMR446 ---
    ("pmr446",       "446 MHz PMR446",                       446_100_000, 446_093_750, "nfm"),
    # --- Australian UHF CB ---
    ("uhf_cb",       "477 MHz Australian UHF CB",            476_900_000, 476_425_000, "nfm"),
    # --- DVB-T Adelaide ---
    ("dvbt_c44",     "564 MHz DVB-T C44 Adelaide",           564_500_000, 564_500_000, "nfm"),
    ("dvbt_sbs",     "571 MHz DVB-T SBS Adelaide",           571_500_000, 571_500_000, "nfm"),
    ("dvbt_seven",   "578 MHz DVB-T Seven Adelaide",         578_500_000, 578_500_000, "nfm"),
    ("dvbt_nine",    "585 MHz DVB-T Nine Adelaide",          585_500_000, 585_500_000, "nfm"),
    ("dvbt_ten",     "592 MHz DVB-T Ten Adelaide",           592_500_000, 592_500_000, "nfm"),
    ("dvbt_abc",     "606 MHz DVB-T ABC Adelaide",           606_500_000, 606_500_000, "nfm"),
    # --- Cellular ---
    ("lte_700",      "780 MHz LTE Band 28 (700 DL)",         780_000_000, 780_000_000, "nfm"),
    ("lte_850",      "880 MHz LTE Band 5 (850 DL)",          880_000_000, 880_000_000, "nfm"),
    # --- ISM 868 ---
    ("ism868",       "868 MHz ISM / Wireless M-Bus",         868_000_000, 868_000_000, "nfm"),
    # --- ISM 915 AU ---
    ("ism915",       "920 MHz ISM / LoRa AU",                920_000_000, 920_000_000, "nfm"),
    # --- Cellular 900 ---
    ("lte_900",      "947 MHz LTE Band 8 (900 DL)",          947_000_000, 947_000_000, "nfm"),
    # --- UAT ---
    ("uat978",       "978 MHz UAT",                          978_000_000, 978_000_000, "nfm"),
    # --- Aviation ---
    ("mode_s",       "1030 MHz Mode S Interrogation",      1_030_000_000, 1_030_000_000, "nfm"),
    ("adsb1090",     "1090 MHz ADS-B",                     1_090_000_000, 1_090_000_000, "nfm"),
    # --- GNSS ---
    ("gnss_l5",      "1176 MHz GNSS L5 / Galileo E5a",    1_176_450_000, 1_176_450_000, "usb"),
    ("gnss_l2",      "1227 MHz GPS L2",                    1_227_600_000, 1_227_600_000, "usb"),
    # --- Amateur 23cm ---
    ("23cm",         "23cm Amateur (1296 MHz)",            1_296_000_000, 1_296_100_000, "usb"),
    # --- Radio Astronomy ---
    ("hline",        "1420 MHz Hydrogen Line (21cm)",      1_420_405_000, 1_420_405_000, "usb"),
    # --- Satellite ---
    ("inmarsat",     "1541 MHz Inmarsat L-band",           1_541_000_000, 1_541_000_000, "nfm"),
    ("gps_l1",       "1575 MHz GPS L1 / Galileo E1",      1_575_420_000, 1_575_420_000, "usb"),
    ("glonass_l1",   "1602 MHz GLONASS L1",                1_602_000_000, 1_602_000_000, "usb"),
    ("iridium",      "1621 MHz Iridium",                   1_621_250_000, 1_621_250_000, "nfm"),
    # --- Satellite imagery ---
    ("lrit",         "1691 MHz Elektro-L LRIT",            1_691_000_000, 1_691_000_000, "nfm"),
    ("goes_hrit",    "1694 MHz GOES HRIT",                 1_694_100_000, 1_694_100_000, "nfm"),
    # --- Cellular 1800 ---
    ("lte_1800",     "1842 MHz LTE Band 3 (1800 DL)",     1_842_500_000, 1_842_500_000, "nfm"),
    # --- DECT ---
    ("dect",         "1890 MHz DECT Cordless Phones",      1_890_000_000, 1_890_000_000, "nfm"),
    # --- Cellular 2100 ---
    ("lte_2100",     "2140 MHz LTE Band 1 (2100 DL)",     2_140_000_000, 2_140_000_000, "nfm"),
    # --- Cellular 2300 ---
    ("lte_2300",     "2350 MHz LTE Band 40 TDD",          2_350_000_000, 2_350_000_000, "nfm"),
    # --- WiFi ---
    ("wifi_ch1",     "2412 MHz Wi-Fi Channel 1",          2_412_000_000, 2_412_000_000, "nfm"),
    ("wifi24",       "2437 MHz Wi-Fi Channel 6",          2_437_000_000, 2_437_000_000, "nfm"),
    ("wifi_ch11",    "2462 MHz Wi-Fi Channel 11",         2_462_000_000, 2_462_000_000, "nfm"),
    # --- Satellite ---
    ("globalstar",   "2491 MHz Globalstar Downlink",      2_491_750_000, 2_491_750_000, "nfm"),
    # --- Cellular 2600 ---
    ("lte_2600",     "2655 MHz LTE Band 7 (2600 DL)",     2_655_000_000, 2_655_000_000, "nfm"),
    # --- Weather Radar ---
    ("wxradar",      "2800 MHz S-Band Weather Radar",     2_800_000_000, 2_800_000_000, "nfm"),
    # --- Amateur 9cm ---
    ("9cm",          "3400 MHz 9cm Amateur",              3_400_000_000, 3_400_065_000, "usb"),
    # --- 5G ---
    ("5g_telstra",   "3592 MHz 5G n78 (Telstra Adelaide)", 3_592_500_000, 3_592_500_000, "nfm"),
    ("5g_tpg",       "3640 MHz 5G n78 (TPG Adelaide)",     3_640_000_000, 3_640_000_000, "nfm"),
    ("5g_upper",     "3750 MHz 5G n78 (Upper)",            3_750_000_000, 3_750_000_000, "nfm"),
]


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <settings.json>")
        sys.exit(1)

    path = sys.argv[1]
    with open(path) as f:
        settings = json.load(f)

    old_profiles = settings["sdrs"]["plutosdr"]["profiles"]
    new_profiles = OrderedDict()

    for key, name, center_freq, start_freq, start_mod in PROFILES:
        profile = {
            "name": name,
            "center_freq": center_freq,
            "samp_rate": SR,
            "start_freq": start_freq,
            "start_mod": start_mod,
        }
        # Preserve any extra keys from old profiles (rf_gain, etc.)
        if key in old_profiles:
            for k, v in old_profiles[key].items():
                if k not in profile:
                    profile[k] = v
        new_profiles[key] = profile

    settings["sdrs"]["plutosdr"]["profiles"] = new_profiles
    settings["sdrs"]["plutosdr"]["rf_gain"] = RF_GAIN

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
    settings["mqtt_client_id"] = "openwebrx-pluto"
    settings["mqtt_use_ssl"] = False
    settings["mqtt_topic"] = "sdr/pluto"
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

    removed = set(old_profiles) - set(new_profiles)
    added = set(new_profiles) - set(old_profiles)
    kept = set(old_profiles) & set(new_profiles)

    print(f"Profiles: {len(old_profiles)} -> {len(new_profiles)}")
    print(f"  Kept:    {len(kept)}")
    print(f"  Added:   {len(added)}")
    if removed:
        print(f"  Removed: {removed}")
    print()
    for key, p in new_profiles.items():
        marker = " NEW" if key in added else "    "
        freq_mhz = p["center_freq"] / 1e6
        print(f"  {marker} {key:20s} {freq_mhz:10.3f} MHz  {p['start_mod']:4s}  {p['name']}")


if __name__ == "__main__":
    main()
