#!/usr/bin/env python3
"""
Step 36: Fix Historical 1990 Cores, Claims & Disputed Borders.
- Fixes Crimea (1108): replaces RUS core with UKR core so USSR dissolution transfers Crimea to Ukraine (1991 borders).
- Adds starting separatist cores for post-Soviet flashpoints (ABK 490, SOS 491, PMR 753, NGK 254, CHE 1036)
  and WES core on Oued el Dahab (773), plus CYP core on Northern Cyprus (782).
- Adds SER cores on Kosovo (7,28,54,79,82) and Vojvodina (4,11,18,30,49,55,68,71,88) (1990 autonomous provinces of SR Serbia).
- Adds historically grounded 1990 territorial claims (`add_claim_by`) across the continent (Gulf War, Cyprus,
  Caucasus, Balkans, Transylvania, Bessarabia, Golan/Hatay, Aegean, Hala'ib).
Idempotent: safe to re-run without creating duplicate lines.
"""
import glob
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

# Cores to remove: {state_id: [tags]}
REMOVE_CORES = {
    1108: ["RUS"],  # Crimea belonged to Ukrainian SSR in 1990/1991
}

# Cores to add: {state_id: [tags]}
ADD_CORES = {
    # Ukraine (1990/1991 Soviet republic borders)
    1108: ["UKR"],  # Crimea

    # Post-Soviet frozen-conflict / separatist entities (matching YGwar_continental_events.txt)
    490:  ["ABK"],  # Abkhazia
    491:  ["SOS"],  # Shida Kartli / South Ossetia
    753:  ["PMR"],  # Bender / Transnistria
    254:  ["NGK"],  # Ganja / Nagorno-Karabakh
    1036: ["CHE"],  # Chechnya (Ichkeria)

    # Divided Cyprus & Western Sahara
    782:  ["CYP"],  # Northern Cyprus claimed as core territory by Republic of Cyprus
    773:  ["WES"],  # Oued el Dahab (southern Western Sahara)

    # SR Serbia autonomous provinces in 1990 (Kosovo & Vojvodina)
    7:    ["SER"],
    28:   ["SER"],
    54:   ["SER"],
    79:   ["SER"],
    82:   ["SER"],
    4:    ["SER"],
    11:   ["SER"],
    18:   ["SER"],
    30:   ["SER"],
    49:   ["SER"],
    55:   ["SER"],
    68:   ["SER"],
    71:   ["SER"],
    88:   ["SER"],
}

# Historical 1990 territorial claims: {state_id: [tags]}
ADD_CLAIMS = {
    # August 1990 Gulf Crisis: Iraq claims Kuwait ("19th Province")
    697:  ["IRQ"],
    698:  ["IRQ"],

    # Divided Cyprus & Aegean tensions
    285:  ["NCY"],
    782:  ["GRE"],
    546:  ["TUR"],  # Rhodes (Dodecanese)
    547:  ["TUR"],  # Chios (Eastern Aegean)

    # Levant: Syria claims Hatay & Golan Heights; Palestine claims Gaza/central coast
    1288: ["SYR"],  # Hatay
    602:  ["SYR"],  # HaZafon / Golan
    600:  ["PAL"],  # HaDarom / Gaza
    601:  ["PAL"],  # HaMerkaz

    # Caucasus: Nagorno-Karabakh & Zangezur
    254:  ["ARM"],
    256:  ["ARM"],
    241:  ["AZR"],

    # Bessarabia / Moldova unionist claim (1990-1991)
    753:  ["ROM"],
    754:  ["ROM"],
    755:  ["ROM"],
    756:  ["ROM"],

    # Balkans: Albanian claims on Kosovo & western Macedonia
    7:    ["ALB"],
    28:   ["ALB"],
    54:   ["ALB"],
    79:   ["ALB"],
    82:   ["ALB"],
    13:   ["ALB"],  # Ohrid
    77:   ["ALB"],  # Gostivar

    # Balkans: Bulgarian historical claims on Macedonia
    2:    ["BUL"],
    13:   ["BUL"],
    37:   ["BUL"],
    42:   ["BUL"],
    67:   ["BUL"],
    77:   ["BUL"],

    # Hungarian historical claims on Northern Vojvodina & Szeklerland/Northern Transylvania
    11:   ["HUN"],  # Severna Bačka
    30:   ["HUN"],  # Severni Banat
    55:   ["HUN"],  # Južna Bačka
    71:   ["HUN"],  # Potisje
    912:  ["HUN"],  # Cluj
    917:  ["HUN"],  # Mures
    918:  ["HUN"],  # Bihor
    925:  ["HUN"],  # Satu Mare
    943:  ["HUN"],  # Covasna
    947:  ["HUN"],  # Harghita

    # Northeast Africa: Hala'ib Triangle dispute (Egypt vs Sudan)
    326:  ["SUD"],
}


def index_state_files():
    by_id = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        m = re.search(r"\bid\s*=\s*(\d+)", txt)
        if m:
            by_id[int(m.group(1))] = fp
    return by_id


def update_state(fp, rem_cores, add_cores, add_claims):
    txt = open(fp, encoding="utf-8", errors="ignore").read()
    changed = False

    # Remove unwanted cores
    for tag in rem_cores:
        new_txt = re.sub(rf"^\s*add_core_of\s*=\s*{tag}\s*\n", "", txt, flags=re.M)
        if new_txt != txt:
            txt = new_txt
            changed = True

    # Find history = { ... } block boundaries
    m_hist = re.search(r"(\bhistory\s*=\s*\{)", txt)
    if not m_hist:
        return False

    existing_cores = set(re.findall(r"\badd_core_of\s*=\s*([A-Z0-9]{3})", txt))
    existing_claims = set(re.findall(r"\badd_claim_by\s*=\s*([A-Z0-9]{3})", txt))

    to_insert = []
    for tag in add_cores:
        if tag not in existing_cores:
            to_insert.append(f"\t\tadd_core_of = {tag}\n")
    for tag in add_claims:
        if tag not in existing_claims:
            to_insert.append(f"\t\tadd_claim_by = {tag}\n")

    if to_insert:
        # Insert immediately after the last add_core_of line, or after owner = XXX
        matches = list(re.finditer(r"^\s*add_core_of\s*=\s*[A-Z0-9]{3}\s*\n", txt, flags=re.M))
        if matches:
            pos = matches[-1].end()
        else:
            m_own = re.search(r"^\s*owner\s*=\s*[A-Z0-9]{3}\s*\n", txt, flags=re.M)
            pos = m_own.end() if m_own else m_hist.end()
        txt = txt[:pos] + "".join(to_insert) + txt[pos:]
        changed = True

    if changed:
        with open(fp, "w", encoding="utf-8") as f:
            f.write(txt)
    return changed


def main():
    by_id = index_state_files()
    all_sids = sorted(set(REMOVE_CORES) | set(ADD_CORES) | set(ADD_CLAIMS))
    modified = 0
    for sid in all_sids:
        fp = by_id.get(sid)
        if not fp:
            print(f"[WARN] State {sid} not found!")
            continue
        if update_state(
            fp,
            REMOVE_CORES.get(sid, []),
            ADD_CORES.get(sid, []),
            ADD_CLAIMS.get(sid, []),
        ):
            modified += 1

    # Also add SER claim on RSK & RSB states, and CRO claim on HRZ states (realistic 1990-1992 claims)
    extra = 0
    for sid, fp in sorted(by_id.items()):
        if sid > 120:
            continue
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        cores = set(re.findall(r"\badd_core_of\s*=\s*([A-Z0-9]{3})", txt))
        claims_to_add = []
        if "RSB" in cores or "RSK" in cores:
            claims_to_add.append("SER")
        if "HRZ" in cores:
            claims_to_add.append("CRO")
        if claims_to_add and update_state(fp, [], [], claims_to_add):
            extra += 1

    print(f"Updated cores/claims across {modified} curated states + {extra} Balkan conflict states.")


if __name__ == "__main__":
    main()
