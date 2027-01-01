#!/usr/bin/env python3
"""Fetch geoBoundaries ADM1/ADM2 for the Balkans and download WorldPop 2000 1km mosaic."""
import json, pathlib, subprocess, urllib.request
from config import RAW

GB_DIR = RAW / "geoboundaries"
POP_DIR = RAW / "pop"
GB_DIR.mkdir(parents=True, exist_ok=True)
POP_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "YGwar-MapPipeline/1.0 (+https://github.com/petrikoleg251211-lang/YGwar)"}

BALKAN_GB = [
    ("BIH", "ADM1"), ("BIH", "ADM2"),
    ("HRV", "ADM1"),
    ("SRB", "ADM1"),
    ("SVN", "ADM1"),
    ("MNE", "ADM1"),
    ("MKD", "ADM1"),
    ("ALB", "ADM1"),
    ("BGR", "ADM1"),
    ("HUN", "ADM1"),
    ("ROU", "ADM1"),
    ("GRC", "ADM1"),
    ("XKO", "ADM1"),
]

for iso, adm in BALKAN_GB:
    out = GB_DIR / f"{iso}_{adm}.geojson"
    if out.exists() and out.stat().st_size > 1000:
        print(f"skip {out.name}")
        continue
    url = f"https://www.geoboundaries.org/api/current/gbOpen/{iso}/{adm}/"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        meta = json.load(urllib.request.urlopen(req, timeout=25))
        gj_url = meta.get("simplifiedGeometryGeoJSON") or meta.get("gjDownloadURL")
        print(f"get  {out.name}", flush=True)
        req2 = urllib.request.Request(gj_url, headers=HEADERS)
        data = urllib.request.urlopen(req2, timeout=60).read()
        out.write_bytes(data)
    except Exception as e:
        print(f"WARN {iso} {adm}: {e}", flush=True)

# Download WorldPop 2000 1km mosaic
wp_out = POP_DIR / "ppp_2000_1km_Aggregated.tif"
if not (wp_out.exists() and wp_out.stat().st_size > 1_000_000_000):
    wp_url = "https://data.worldpop.org/GIS/Population/Global_2000_2020/2000/0_Mosaicked/ppp_2000_1km_Aggregated.tif"
    print("downloading WorldPop 2000 1km...", flush=True)
    subprocess.run(
        ["curl", "-fL", "--retry", "3", "-sS", "-o", str(wp_out) + ".part", wp_url],
        check=True,
    )
    pathlib.Path(str(wp_out) + ".part").rename(wp_out)
    print(f"saved {wp_out} ({wp_out.stat().st_size / 1e6:.1f} MB)", flush=True)
else:
    print("skip WorldPop 2000")
