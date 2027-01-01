#!/usr/bin/env python3
"""Fetch ESA CCI Land Cover 1992 (300 m, v2.0.7) tiles from the Microsoft Planetary Computer.

Uses the documented anonymous SAS token endpoint of the Planetary Computer.
1992 is the earliest CCI epoch and the closest available land cover to the
YGwar period (1990-1999).
"""
import json, os, sys, urllib.request, pathlib

DATA = pathlib.Path(os.environ.get("YGW_DATA", pathlib.Path.home() / "ygwar_data")) / "raw" / "landcover"
DATA.mkdir(parents=True, exist_ok=True)
STAC = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
body = json.dumps({"collections": ["esa-cci-lc"], "bbox": [-40, 0, 89, 89],
                   "datetime": "1992-01-01/1992-12-31", "limit": 50}).encode()
req = urllib.request.Request(STAC, data=body, headers={"Content-Type": "application/json"})
items = json.load(urllib.request.urlopen(req))["features"]
token = json.load(urllib.request.urlopen(
    "https://planetarycomputer.microsoft.com/api/sas/v1/token/esa-cci-lc"))["token"]
for it in items:
    href = it["assets"]["lccs_class"]["href"]
    out = DATA / os.path.basename(href)
    if out.exists() and out.stat().st_size > 0:
        print("skip", out.name); continue
    print("get ", out.name, flush=True)
    tmp = out.with_suffix(".part")
    urllib.request.urlretrieve(href + "?" + token, tmp)
    tmp.rename(out)
print("landcover done:", len(items), "tiles")
