#!/usr/bin/env python3
"""
Step 38: Expand Verified Straits & Island Crossings in map/adjacencies.csv.
- Adds 12 geographically verified narrow sea/causeway crossings (Cres-Istria, Pag Bridge,
  King Fahd Causeway Bahrain-Saudi, Storstrom Denmark, Corfu-Epirus, Chios-Cesme,
  Lesbos-Ayvalik, Rhodes-Marmaris, Estonia-Hiiumaa, Pentland Firth Orkney, Djerba Causeway,
  Strait of Tiran Sinai-Saudi).
- Validates every From/To is a passable land province and Through is a valid sea province in definition.csv.
- Preserves CRLF line endings and the terminating `-1;-1;;-1;-1;-1;-1;-1;-1` row.
Idempotent: safe to re-run without duplicating rows.
"""
import glob
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADJ_PATH = os.path.join(MOD_DIR, "map", "adjacencies.csv")
DEF_PATH = os.path.join(MOD_DIR, "map", "definition.csv")
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

# Verified non-touching (From_land, To_land, Type, Through_sea, rule, Comment)
NEW_CROSSINGS = [
    (1442,  1720,  "sea", 15563, "", "Cres-Istria (Brestova-Porozina)"),
    (1710,  1463,  "sea", 16999, "", "Pag Bridge (Dalmatia)"),
    (814,   11700, "sea", 14999, "", "King Fahd Causeway (Bahrain-Saudi)"),
    (2113,  2108,  "sea", 15850, "", "Storstrom (Lolland-Zealand)"),
    (4353,  4324,  "sea", 17143, "", "Corfu-Epirus Strait"),
    (4359,  13624, "sea", 15809, "", "Chios-Cesme Strait"),
    (4356,  13727, "sea", 15101, "", "Lesbos-Ayvalik Strait"),
    (4381,  13851, "sea", 16192, "", "Rhodes-Marmaris Strait"),
    (2694,  2709,  "sea", 16805, "", "Estonia-Hiiumaa"),
    (2307,  2582,  "sea", 16442, "", "Pentland Firth (Orkney-Scotland)"),
    (13443, 13365, "sea", 15320, "", "Djerba Causeway (Tunisia)"),
    (2118,  11742, "sea", 16051, "", "Strait of Tiran (Sinai-Saudi)"),
]


def load_prov_types():
    pt = {}
    with open(DEF_PATH, encoding="utf-8", errors="ignore") as f:
        for line in f:
            p = line.strip().split(";")
            if len(p) >= 5 and p[0].isdigit():
                pt[int(p[0])] = p[4]
    return pt


def load_impassable_provs():
    imp = set()
    for fp in glob.glob(os.path.join(STATES_DIR, "*.txt")):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        if "impassable = yes" in txt:
            m = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
            if m:
                imp.update(int(x) for x in re.findall(r"\d+", m.group(1)))
    return imp


def main():
    pt = load_prov_types()
    imp = load_impassable_provs()

    raw_lines = open(ADJ_PATH, "r", encoding="utf-8", errors="ignore").read().splitlines()
    header = raw_lines[0]
    body = []
    existing_pairs = set()
    terminator = "-1;-1;;-1;-1;-1;-1;-1;-1"

    for line in raw_lines[1:]:
        s = line.strip()
        if not s:
            continue
        if s.startswith("-1;-1;"):
            terminator = s
            continue
        parts = s.split(";")
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            a, b = int(parts[0]), int(parts[1])
            existing_pairs.add((min(a, b), max(a, b)))
        body.append(s)

    added = 0
    for frm, to, typ, thr, rule, comment in NEW_CROSSINGS:
        assert pt.get(frm) == "land", f"From {frm} is not land!"
        assert pt.get(to) == "land", f"To {to} is not land!"
        assert pt.get(thr) == "sea", f"Through {thr} is not sea!"
        assert frm not in imp and to not in imp, f"Endpoint in impassable state: {frm}/{to}"
        pair = (min(frm, to), max(frm, to))
        if pair in existing_pairs:
            continue
        body.append(f"{frm};{to};{typ};{thr};-1;-1;-1;-1;{rule};{comment}")
        existing_pairs.add(pair)
        added += 1

    out_lines = [header] + body + [terminator]
    with open(ADJ_PATH, "wb") as f:
        f.write(("\r\n".join(out_lines) + "\r\n").encode("utf-8"))

    print(f"Updated map/adjacencies.csv: added {added} crossings (total={len(body)}).")


if __name__ == "__main__":
    main()
