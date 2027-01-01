#!/usr/bin/env python3
"""
Step 40: Add Realistic 1990 Starting Convoys (`set_convoys`) & Verify Coastal Naval Bases.
- Sets `set_convoys = N` in `history/countries/*.txt` for all 50 starting coastal countries
  plus coastal releasables (UKR, RUS, CRO, MNT, SVN, BOS, EST, LAT, LIT, GEO, AZR, ERI, GRL, ABK, PAL, WES)
  so maritime resource trade, island supply, and naval invasions work from Day 1.
- Verifies every starting coastal country has at least one naval_base (and upgrades major/medium
  maritime capitals' primary port to >= 3 if currently 1-2).
Idempotent: safe to re-run.
"""
import glob
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COUNTRIES_DIR = os.path.join(MOD_DIR, "history", "countries")
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

# Realistic 1990 merchant fleet & naval transport convoy counts
CONVOYS = {
    # Major European & Soviet maritime powers
    "ENG": 450,
    "SOV": 320,
    "GRE": 300,   # Largest merchant fleet in Europe in 1990
    "NOR": 260,
    "GER": 220,
    "FRA": 220,
    "ITA": 200,
    "HOL": 180,
    "SPR": 160,
    "TUR": 140,
    "DEN": 140,
    "SWE": 120,
    "POL": 110,
    "YUG": 100,   # Jugolinija / Atlantska / Splitska Plovidba
    "CYP":  90,   # Major open-registry merchant fleet
    "BEL":  85,
    "POR":  80,
    "FIN":  80,
    "ROM":  75,
    "DDR":  65,
    "BUL":  60,
    "IRE":  55,
    "MLT":  50,
    "ICE":  45,
    "ALB":  25,
    "NCY":  15,

    # Middle East & North Africa
    "SAU": 120,
    "EGY": 100,
    "PER": 100,
    "UAE":  75,
    "ISR":  65,
    "KUW":  65,
    "ALG":  60,
    "PAK":  60,
    "MOR":  55,
    "LBA":  50,
    "IRQ":  50,
    "TUN":  40,
    "OMA":  40,
    "SYR":  35,
    "QAT":  35,
    "BHR":  30,
    "YEM":  30,
    "LEB":  30,
    "JOR":  25,
    "SUD":  25,
    "ETH":  20,
    "MRT":  15,
    "SOM":  15,
    "DJI":  15,

    # Coastal releasable / breakaway countries (ready on emergence)
    "RUS": 180,
    "UKR":  90,
    "CRO":  55,
    "EST":  30,
    "LAT":  30,
    "LIT":  25,
    "GEO":  25,
    "AZR":  25,
    "MNT":  20,
    "SVN":  20,
    "BOS":  10,
    "ERI":  15,
    "GRL":  15,
    "ABK":  10,
    "PAL":  10,
    "WES":  10,
}


def set_country_convoys():
    updated = 0
    for fp in sorted(glob.glob(os.path.join(COUNTRIES_DIR, "*.txt"))):
        tag = os.path.basename(fp)[:3]
        if tag not in CONVOYS:
            continue
        amt = CONVOYS[tag]
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
        if re.search(r"^\s*set_convoys\s*=\s*\d+", txt, flags=re.M):
            new_txt = re.sub(r"^(\s*set_convoys\s*=\s*)\d+", rf"\g<1>{amt}", txt, count=1, flags=re.M)
        else:
            # Insert right after capital = ... (or set_research_slots = ...)
            m = re.search(r"^\s*(?:capital|set_research_slots)\s*=\s*[^\n]+\n", txt, flags=re.M)
            if m:
                new_txt = txt[:m.end()] + f"set_convoys = {amt}\n" + txt[m.end():]
            else:
                new_txt = f"set_convoys = {amt}\n" + txt
        if new_txt != txt:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(new_txt)
            updated += 1
    return updated


def verify_coastal_ports():
    coastal_provs = set()
    with open(os.path.join(MOD_DIR, "map/definition.csv"), encoding="utf-8", errors="ignore") as f:
        for line in f:
            p = line.strip().split(";")
            if len(p) >= 6 and p[0].isdigit() and p[4] == "land" and p[5].lower() == "true":
                coastal_provs.add(int(p[0]))

    owner_ports = {}
    owner_coastal_states = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
        own = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt).group(1)
        provs = [int(x) for x in re.findall(r"\d+", re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S).group(1))]
        c_provs = [p for p in provs if p in coastal_provs]
        if not c_provs:
            continue
        owner_coastal_states.setdefault(own, []).append((fp, c_provs[0], txt))
        for m in re.finditer(r"(\d+)\s*=\s*\{\s*naval_base\s*=\s*(\d+)", txt):
            owner_ports.setdefault(own, []).append((fp, int(m.group(1)), int(m.group(2))))

    added_ports = 0
    upgraded_ports = 0
    for own, c_states in sorted(owner_coastal_states.items()):
        ports = owner_ports.get(own, [])
        if not ports:
            # Add a level 2 naval_base in the first coastal state's first coastal province
            fp, pid, txt = c_states[0]
            m = re.search(r"(^\s*infrastructure\s*=\s*\d+\s*\n)", txt, flags=re.M)
            if m:
                ins = f"\t\t\t{pid} = {{\n\t\t\t\tnaval_base = 2\n\t\t\t}}\n"
                txt = txt[:m.end()] + ins + txt[m.end():]
                with open(fp, "w", encoding="utf-8") as f:
                    f.write(txt)
                added_ports += 1
                print(f"  [ADDED PORT] {own} -> prov {pid} in {os.path.basename(fp)}")
        else:
            # Ensure primary port is at least level 3 for countries with >= 40 convoys
            max_lvl = max(x[2] for x in ports)
            if CONVOYS.get(own, 0) >= 40 and max_lvl < 3:
                fp, pid, lvl = max(ports, key=lambda x: x[2])
                txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
                new_txt = re.sub(
                    rf"(\b{pid}\s*=\s*\{{\s*naval_base\s*=\s*){lvl}\b",
                    r"\g<1>3",
                    txt,
                    count=1,
                )
                if new_txt != txt:
                    with open(fp, "w", encoding="utf-8") as f:
                        f.write(new_txt)
                    upgraded_ports += 1
                    print(f"  [UPGRADED PORT] {own} prov {pid}: {lvl} -> 3")

    return added_ports, upgraded_ports


def main():
    u = set_country_convoys()
    ap, up = verify_coastal_ports()
    print(f"Updated set_convoys in {u} country files; added {ap} missing ports, upgraded {up} primary ports.")


if __name__ == "__main__":
    main()
