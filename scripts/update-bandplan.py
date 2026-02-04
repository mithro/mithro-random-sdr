#!/usr/bin/env python3
"""Update OpenWebRX+ bandplan with entries for new profiles/decoders.

Adds bandplan entries that don't already exist for frequency ranges
covered by the expanded profile set.

Usage:
    scp -6 tim@rpi-sdr-pluto.welland.mithis.com:/etc/openwebrx/bands-r3.json bands-r3.json
    python3 update-bandplan.py bands-r3.json
    scp -6 bands-r3.json tim@rpi-sdr-pluto.welland.mithis.com:/tmp/bands-r3.json
    ssh -6 tim@rpi-sdr-pluto.welland.mithis.com 'sudo cp /tmp/bands-r3.json /etc/openwebrx/bands-r3.json'
"""

import json
import sys


# New band entries to add (only if a band with the same name doesn't exist)
NEW_BANDS = [
    {
        "name": "EPIRB/SAR",
        "lower_bound": 406000000,
        "upper_bound": 406100000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "P25/SAGRN",
        "lower_bound": 403000000,
        "upper_bound": 430000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "PMR446",
        "lower_bound": 446000000,
        "upper_bound": 446200000,
        "tags": ["public"],
        "frequencies": {}
    },
    {
        "name": "UHF CB Australia",
        "lower_bound": 476425000,
        "upper_bound": 477412500,
        "tags": ["public"],
        "frequencies": {}
    },
    {
        "name": "UHF TV Band IV",
        "lower_bound": 526000000,
        "upper_bound": 620000000,
        "tags": ["broadcast"],
        "frequencies": {}
    },
    {
        "name": "LTE 700 DL",
        "lower_bound": 758000000,
        "upper_bound": 803000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "LTE 850 DL",
        "lower_bound": 869000000,
        "upper_bound": 894000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "LTE 900 DL",
        "lower_bound": 935000000,
        "upper_bound": 960000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "Mode S / SSR",
        "lower_bound": 1025000000,
        "upper_bound": 1035000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "GNSS L5",
        "lower_bound": 1164000000,
        "upper_bound": 1189000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "GNSS L2",
        "lower_bound": 1215000000,
        "upper_bound": 1240000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "Hydrogen Line",
        "lower_bound": 1400000000,
        "upper_bound": 1427000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "Inmarsat L-band",
        "lower_bound": 1525000000,
        "upper_bound": 1559000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "GLONASS L1",
        "lower_bound": 1598000000,
        "upper_bound": 1606000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "Iridium",
        "lower_bound": 1616000000,
        "upper_bound": 1626500000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "GOES HRIT",
        "lower_bound": 1692000000,
        "upper_bound": 1696000000,
        "tags": ["service"],
        "frequencies": {
            "elektro-lrit": 1694100000
        }
    },
    {
        "name": "LTE 1800 DL",
        "lower_bound": 1805000000,
        "upper_bound": 1880000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "DECT",
        "lower_bound": 1880000000,
        "upper_bound": 1900000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "LTE 2100 DL",
        "lower_bound": 2110000000,
        "upper_bound": 2170000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "LTE 2300 TDD",
        "lower_bound": 2300000000,
        "upper_bound": 2400000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "Globalstar S-band",
        "lower_bound": 2483500000,
        "upper_bound": 2500000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "LTE 2600 DL",
        "lower_bound": 2620000000,
        "upper_bound": 2690000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "S-Band Weather Radar",
        "lower_bound": 2700000000,
        "upper_bound": 2900000000,
        "tags": ["service"],
        "frequencies": {}
    },
    {
        "name": "5G n78",
        "lower_bound": 3300000000,
        "upper_bound": 3800000000,
        "tags": ["service"],
        "frequencies": {}
    },
]


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <bands-r3.json>")
        sys.exit(1)

    path = sys.argv[1]
    with open(path) as f:
        bands = json.load(f)

    existing_names = {b["name"] for b in bands}
    added = 0

    for new_band in NEW_BANDS:
        if new_band["name"] not in existing_names:
            bands.append(new_band)
            print(f"  Added: {new_band['name']} ({new_band['lower_bound']/1e6:.0f}-{new_band['upper_bound']/1e6:.0f} MHz)")
            added += 1
        else:
            print(f"  Exists: {new_band['name']}")

    with open(path, "w") as f:
        json.dump(bands, f, indent=2)
        f.write("\n")

    print(f"\nBandplan: {len(bands)} entries ({added} added)")


if __name__ == "__main__":
    main()
