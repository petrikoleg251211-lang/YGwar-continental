#!/usr/bin/env python3
"""
Step 35: Realistic 1990 Continental Economic, Naval & Demographic Rebalance + Safe Impassable Wastelands.
- Rebalances manpower across all 61 starting countries to real 1990 historical figures (adjusted for map-edge countries).
- Rebalances civilian factories, military factories, and naval dockyards to reflect 1990 economic/military reality
  (e.g., West Germany #1 in Europe, realistic France/UK/Italy/USSR/Turkey/Algeria/Mali/Yugoslavia, coastal dockyards
  for YUG, POL, ROM, BUL, DDR, SOV, GER, FRA, ENG, ITA, SWE, NOR, FIN, DEN, GRE, ALB, etc.).
- Ensures every state's `state_category` has enough building slots for its assigned factories.
- Marks pure deep-Sahara & High-Arctic uninhabitable wastelands as `impassable = yes` (skipping any state with
  capitals, OOB units, railways, supply nodes, or key strategic corridors/resources).
Idempotent: safe to re-run.
"""
import glob
import math
import os
import re
from collections import defaultdict

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

# Vanilla HOI4 state_category -> building slots
CAT_SLOTS = {
    "wasteland": 0,
    "enclave": 0,
    "tiny_island": 0,
    "small_island": 1,
    "pastoral": 1,
    "rural": 2,
    "town": 4,
    "large_town": 5,
    "city": 6,
    "large_city": 8,
    "metropolis": 10,
    "megalopolis": 12,
}
SLOT_TO_CAT = [
    (0, "wasteland"),
    (1, "pastoral"),
    (2, "rural"),
    (4, "town"),
    (5, "large_town"),
    (6, "city"),
    (8, "large_city"),
    (10, "metropolis"),
    (12, "megalopolis"),
]

# Target 1990 figures for all 61 starting countries on the continental map:
# tag: (target_manpower_millions, target_civ, target_mil, target_dock)
# Note: SOV/CHI/PAK/ETH/SUD/MLI/NGR/CHA/SEN/SOM/AFG reflect the portion on the continental map (1990).
TARGETS = {
    # === BALKANS (Core Theatre) ===
    "YUG": (23.70, 62, 28,  6),   # SFRY 1990: strong domestic arms industry + Adriatic shipyards (Split/Rijeka/Pula/Kotor)
    "ALB": ( 3.28,  8,  4,  1),
    "BUL": ( 8.95, 22, 12,  2),
    "GRE": (10.16, 26, 12,  5),
    "HUN": (10.37, 26, 11,  0),
    "ROM": (23.21, 36, 18,  3),

    # === WESTERN & CENTRAL EUROPE ===
    "GER": (63.25, 122, 42, 12),  # West Germany: #1 European industrial giant
    "DDR": (16.11,  28, 13,  4),  # East Germany (reunifies Oct 1990 -> combined GER 150 civ / 55 mil / 16 dock)
    "FRA": (56.73, 102, 40, 12),
    "ENG": (57.24,  96, 38, 16),
    "ITA": (56.72,  82, 30, 10),
    "SPR": (38.85,  56, 20,  8),
    "POR": ( 9.90,  18,  6,  3),
    "HOL": (14.95,  38, 12,  6),
    "BEL": ( 9.97,  30, 10,  2),
    "LUX": ( 0.38,   4,  1,  0),
    "SWI": ( 6.71,  30, 10,  0),
    "AUS": ( 7.72,  28,  9,  0),
    "POL": (38.12,  44, 22,  4),
    "CZE": (15.66,  38, 19,  0),  # Czechoslovakia: major arms exporter (Skoda/ZTS/Aero)
    "IRE": ( 3.51,  12,  3,  1),
    "MLT": ( 0.35,   2,  0,  1),

    # === NORTHERN EUROPE ===
    "SWE": ( 8.56,  34, 15,  5),  # Saab/Bofors/Kockums
    "NOR": ( 4.24,  24,  8,  4),
    "FIN": ( 4.99,  24, 10,  3),
    "DEN": ( 5.14,  22,  7,  4),
    "ICE": ( 0.25,   3,  1,  1),

    # === SOVIET UNION (1990 pre-dissolution, western/central/Caucasus/Central Asia portion on map) ===
    "SOV": (248.0, 235, 160, 24), # Splits cleanly into RUS/UKR/BLR/KAZ/etc. in Dec 1991

    # === MIDDLE EAST & EASTERN MEDITERRANEAN ===
    "TUR": (56.10,  52, 26,  7),
    "CYP": ( 0.58,   4,  1,  1),
    "NCY": ( 0.17,   2,  1,  0),
    "IRQ": (18.14,  26, 24,  1),  # Heavily militarized for Aug 1990 Gulf Crisis
    "PER": (54.68,  42, 24,  4),
    "SAU": (16.20,  38, 15,  4),
    "KUW": ( 2.13,   6,  2,  1),
    "UAE": ( 1.84,  10,  4,  2),
    "QAT": ( 0.48,   4,  1,  1),
    "BHR": ( 0.50,   3,  1,  1),
    "OMA": ( 1.81,   6,  3,  1),
    "YEM": (12.02,   8,  5,  2),
    "SYR": (12.45,  14, 11,  1),
    "JOR": ( 3.45,   6,  4,  1),
    "LEB": ( 2.70,   6,  3,  1),
    "ISR": ( 4.66,  22, 16,  3),  # High-tech defense industry (IAI/Rafael/IMI)

    # === NORTH AFRICA & SAHEL / HORN / MAP EDGE ===
    "EGY": (56.30,  36, 18,  4),
    "LBA": ( 4.43,  14,  8,  2),
    "TUN": ( 8.15,  11,  4,  1),
    "ALG": (25.02,  24, 11,  2),
    "MOR": (24.49,  18,  8,  2),
    "MRT": ( 2.02,   3,  1,  1),
    "MLI": ( 8.48,   4,  2,  0),
    "SEN": ( 7.53,   5,  2,  0),
    "NGR": ( 7.80,   3,  1,  0),
    "CHA": ( 5.82,   2,  1,  0),
    "SUD": (21.50,   7,  4,  1),
    "ETH": (28.00,   8,  5,  1),
    "SOM": ( 6.50,   2,  1,  1),
    "DJI": ( 0.52,   1,  1,  1),
    "AFG": (12.50,   5,  4,  0),
    "PAK": (32.00,  14,  8,  1),  # Western Pakistan on map edge
    "CHI": (15.00,  10,  5,  0),  # Xinjiang map edge
}

# Verified pure deep-desert & High-Arctic uninhabitable wasteland states
# (Zero capitals, zero OOBs, zero railways, zero supply nodes, no critical resources/corridors)
SAFE_IMPASSABLE_STATES = {
    # Deep Sahara interior (Algeria, Libya, Chad, Egypt)
    225,  # In Salah
    226,  # Tamanghasset South / Hoggar
    231,  # Tanezrouft (Adrar South)
    281,  # Tibesti
    329,  # Great Sand Sea (Western Desert North)
    330,  # Gilf Kebir (Western Desert South)
    715,  # Kufra Desert (At Taj)
    716,  # Rebiana Sand Sea (Al Kufrah South)
    719,  # Murzuk Desert
    720,  # Erg Murzuq
    725,  # Tassili / Ghat Desert
    # High Arctic Greenland Ice Sheet & Svalbard
    553,  # Northeast Greenland Ice Cap
    555,  # North Greenland Ice Cap
    557,  # East Greenland Ice Cap
    788,  # Svalbard
    # High Arctic Siberian / Polar Tundra & Novaya Zemlya (no rails/nodes/OOBs)
    952, 953, 954,
    1059, 1060, 1061,
    1074,
    1077, 1078, 1079, 1080, 1081, 1082, 1083, 1085, 1087, 1088, 1090,
}

# Wasteland states that SHOULD be passable pastoral (have rails, OOBs, resources, or inhabited regions)
UPGRADE_FROM_WASTELAND = {
    236,   # Tindouf (has rail)
    238,   # Illizi (oil basin)
    326,   # Hala'ib (coastal corridor)
    396,   # Lapland (has OOB + Kemi chromium + rail)
    550,   # Labrador (has supply node)
    552,   # West Greenland
    559,   # South Greenland
    572,   # North-East Iceland
    573,   # East Iceland
    721,   # Ghadamis (has rail)
    773,   # Oued el Dahab (coastal)
    777,   # Tiris Zemmour (Zouérat iron ore)
    804,   # Finnmark (NATO northern flank)
    1039,  # Kostomuksha (Karelia)
    1222,  # Jämtland (has rail)
    1396,  # Western Sahara (WES core, rail, node)
}


def load_safety_sets():
    capitals = set()
    for fp in glob.glob(os.path.join(MOD_DIR, "history/countries/*.txt")):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        m = re.search(r"\bset_capital\s*=\s*\{\s*state\s*=\s*(\d+)", txt)
        if m:
            capitals.add(int(m.group(1)))

    oob_provs = set()
    for fp in glob.glob(os.path.join(MOD_DIR, "history/units/*.txt")):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"\blocation\s*=\s*(\d+)", txt):
            oob_provs.add(int(m.group(1)))

    rail_provs = set()
    rail_fp = os.path.join(MOD_DIR, "map/railways.txt")
    if os.path.exists(rail_fp):
        for line in open(rail_fp, encoding="utf-8", errors="ignore"):
            nums = [int(x) for x in re.findall(r"\d+", line)]
            if len(nums) >= 3:
                rail_provs.update(nums[2:])

    node_provs = set()
    node_fp = os.path.join(MOD_DIR, "map/supply_nodes.txt")
    if os.path.exists(node_fp):
        for line in open(node_fp, encoding="utf-8", errors="ignore"):
            nums = [int(x) for x in re.findall(r"\d+", line)]
            if len(nums) >= 2:
                node_provs.add(nums[1])

    coastal_provs = set()
    with open(os.path.join(MOD_DIR, "map/definition.csv"), encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.strip().split(";")
            if len(parts) >= 6 and parts[0].isdigit():
                if parts[4] == "land" and parts[5].lower() == "true":
                    coastal_provs.add(int(parts[0]))

    return capitals, oob_provs, rail_provs, node_provs, coastal_provs


def parse_states(coastal_provs):
    states = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        sid = int(re.search(r"\bid\s*=\s*(\d+)", txt).group(1))
        own = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt).group(1)
        mp = int(re.search(r"\bmanpower\s*=\s*(\d+)", txt).group(1))
        cat = re.search(r"\bstate_category\s*=\s*(\w+)", txt).group(1)
        provs = [int(x) for x in re.findall(r"\d+", re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S).group(1))]
        vps = sum(int(v) for _, v in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", txt))
        civ = sum(int(x) for x in re.findall(r"\bindustrial_complex\s*=\s*(\d+)", txt))
        mil = sum(int(x) for x in re.findall(r"\barms_factory\s*=\s*(\d+)", txt))
        dock = sum(int(x) for x in re.findall(r"\bdockyard\s*=\s*(\d+)", txt))
        has_naval_base = "naval_base" in txt
        is_coastal = any(p in coastal_provs for p in provs)
        states[sid] = {
            "sid": sid,
            "fp": fp,
            "txt": txt,
            "owner": own,
            "mp": mp,
            "cat": cat,
            "provs": provs,
            "vps": vps,
            "civ": civ,
            "mil": mil,
            "dock": dock,
            "is_coastal": is_coastal,
            "has_naval_base": has_naval_base,
        }
    return states


def min_cat_for_slots(needed_slots, current_cat):
    cur_slots = CAT_SLOTS.get(current_cat, 4)
    # Keep at least 1 extra free slot if possible, up to megalopolis (12)
    req = min(12, max(cur_slots, needed_slots))
    for slots, cat in SLOT_TO_CAT:
        if slots >= req:
            return cat
    return "megalopolis"


def allocate_integer_weighted(candidates, total, max_per_state_fn):
    """Allocate `total` integer units across candidate states proportionally to their weights, respecting per-state caps."""
    alloc = {s["sid"]: 0 for s in candidates}
    if total <= 0 or not candidates:
        return alloc

    weights = {}
    for s in candidates:
        # Weight combines manpower, victory points, and existing industrial weight
        w = max(1.0, (s["mp"] / 100000.0) ** 0.75 + s["vps"] * 0.65 + (s["civ"] + s["mil"]) * 0.8)
        if s["is_capital"]:
            w *= 1.8
        weights[s["sid"]] = w

    # First pass: proportional floor
    w_sum = sum(weights.values())
    rem_list = []
    assigned = 0
    for s in candidates:
        sid = s["sid"]
        cap = max_per_state_fn(s)
        exact = total * (weights[sid] / w_sum)
        val = min(cap, int(math.floor(exact)))
        alloc[sid] = val
        assigned += val
        rem_list.append((exact - val, weights[sid], sid, cap))

    # Distribute remainder greedily by largest fractional remainder then weight
    left = total - assigned
    while left > 0:
        progressed = False
        rem_list.sort(key=lambda x: (-x[0], -x[1], x[2]))
        new_rem = []
        for frac, w, sid, cap in rem_list:
            if left > 0 and alloc[sid] < cap:
                alloc[sid] += 1
                left -= 1
                progressed = True
                new_rem.append((0.0, w * 0.75, sid, cap))
            else:
                new_rem.append((frac, w, sid, cap))
        rem_list = new_rem
        if not progressed:
            break

    return alloc


def rewrite_state_file(st, new_mp, new_cat, new_civ, new_mil, new_dock, set_impassable):
    txt = st["txt"]

    # 1. Update manpower
    txt = re.sub(r"(\bmanpower\s*=\s*)\d+", rf"\g<1>{new_mp}", txt, count=1)

    # 2. Update state_category
    txt = re.sub(r"(\bstate_category\s*=\s*)\w+", rf"\g<1>{new_cat}", txt, count=1)

    # 3. Manage impassable = yes (top-level inside state={ ... })
    txt = re.sub(r"^\s*impassable\s*=\s*yes\s*\n", "", txt, flags=re.M)
    if set_impassable:
        txt = re.sub(
            r"(^\s*state_category\s*=\s*\w+\s*\n)",
            r"\1\timpassable = yes\n",
            txt,
            count=1,
            flags=re.M,
        )

    # 4. Update buildings = { ... } cleanly without touching province sub-blocks (e.g. naval_base) or infrastructure/air_base
    m_bld = re.search(r"(\bbuildings\s*=\s*\{)", txt)
    if m_bld:
        start = m_bld.end()
        # Find matching closing brace of buildings = { ... }
        depth = 1
        i = start
        while i < len(txt) and depth > 0:
            if txt[i] == "{":
                depth += 1
            elif txt[i] == "}":
                depth -= 1
            i += 1
        end = i - 1
        body = txt[start:end]

        # Remove existing top-level industrial_complex, arms_factory, dockyard lines inside buildings block
        lines = body.splitlines(keepends=True)
        kept = []
        sub_depth = 0
        for line in lines:
            if sub_depth == 0 and re.match(r"^\s*(?:industrial_complex|arms_factory|dockyard)\s*=\s*\d+\s*$", line):
                continue
            kept.append(line)
            sub_depth += line.count("{") - line.count("}")

        # Build insertion lines right after infrastructure (or at top of buildings)
        ins_lines = []
        if new_civ > 0:
            ins_lines.append(f"\t\t\tindustrial_complex = {new_civ}\n")
        if new_mil > 0:
            ins_lines.append(f"\t\t\tarms_factory = {new_mil}\n")
        if new_dock > 0:
            ins_lines.append(f"\t\t\tdockyard = {new_dock}\n")

        if ins_lines:
            inserted = False
            out_lines = []
            sub_depth = 0
            for line in kept:
                out_lines.append(line)
                if not inserted and sub_depth == 0 and re.match(r"^\s*infrastructure\s*=", line):
                    out_lines.extend(ins_lines)
                    inserted = True
                sub_depth += line.count("{") - line.count("}")
            if not inserted:
                out_lines = ["\n"] + ins_lines + kept
            new_body = "".join(out_lines)
        else:
            new_body = "".join(kept)

        txt = txt[:start] + new_body + txt[end:]

    with open(st["fp"], "w", encoding="utf-8") as f:
        f.write(txt)


def main():
    capitals, oob_provs, rail_provs, node_provs, coastal_provs = load_safety_sets()
    states = parse_states(coastal_provs)

    by_owner = defaultdict(list)
    for sid, st in states.items():
        st["is_capital"] = sid in capitals
        st["has_oob"] = any(p in oob_provs for p in st["provs"])
        st["has_rail"] = any(p in rail_provs for p in st["provs"])
        st["has_node"] = any(p in node_provs for p in st["provs"])
        by_owner[st["owner"]].append(st)

    # Verify SAFE_IMPASSABLE_STATES really have no capital/oob/rail/node
    final_impassable = set()
    for sid in sorted(SAFE_IMPASSABLE_STATES):
        st = states.get(sid)
        if not st:
            continue
        if st["is_capital"] or st["has_oob"] or st["has_rail"] or st["has_node"]:
            print(f"[SKIP IMPASSABLE] State {sid} has safety flag!")
            continue
        final_impassable.add(sid)

    print(f"Verified safe impassable wasteland states: {len(final_impassable)}")

    total_civ_after = 0
    total_mil_after = 0
    total_dock_after = 0

    for owner, st_list in sorted(by_owner.items()):
        if owner not in TARGETS:
            print(f"[WARN] No rebalance target for {owner}, skipping")
            continue
        tgt_mp_m, tgt_civ, tgt_mil, tgt_dock = TARGETS[owner]
        tgt_mp = int(round(tgt_mp_m * 1_000_000))

        # 1. Rebalance manpower proportionally (keeping impassable states low at 5000..15000)
        passable = [s for s in st_list if s["sid"] not in final_impassable]
        impass = [s for s in st_list if s["sid"] in final_impassable]
        if not passable:
            passable = st_list
            impass = []

        impass_mp = {s["sid"]: min(s["mp"], 10000) for s in impass}
        rem_mp = max(len(passable) * 10000, tgt_mp - sum(impass_mp.values()))
        cur_pass_mp = sum(max(1000, s["mp"]) for s in passable)
        new_mp_map = dict(impass_mp)
        for s in passable:
            scaled = int(round(rem_mp * (max(1000, s["mp"]) / cur_pass_mp)))
            new_mp_map[s["sid"]] = max(12000, scaled)

        # 2. Allocate dockyards ONLY to coastal passable states (prefer naval_base states)
        coastal_pass = [s for s in passable if s["is_coastal"]]
        # Prioritize states with existing naval_base when assigning dockyards
        coastal_sorted = sorted(
            coastal_pass,
            key=lambda s: (not s["has_naval_base"], -s["vps"], -new_mp_map[s["sid"]], s["sid"]),
        )
        # Temporarily boost weights of naval_base states for dock allocation
        dock_candidates = [s for s in coastal_sorted if s["has_naval_base"]] or coastal_sorted
        if len(dock_candidates) * 4 < tgt_dock:
            dock_candidates = coastal_sorted
        dock_alloc = allocate_integer_weighted(
            dock_candidates,
            min(tgt_dock, len(dock_candidates) * 5),
            lambda s: 5 if (s["vps"] >= 10 or s["is_capital"]) else 3,
        )

        # 3. Allocate civ & mil across passable states
        # Give slightly higher per-state caps to capitals/major cities
        def civ_cap(s):
            base = 8 if (s["is_capital"] or s["vps"] >= 15) else (6 if s["vps"] >= 5 else 4)
            return max(1, base - dock_alloc.get(s["sid"], 0) // 2)

        def mil_cap(s):
            base = 6 if (s["is_capital"] or s["vps"] >= 15) else (4 if s["vps"] >= 5 else 3)
            return max(1, base)

        civ_alloc = allocate_integer_weighted(passable, tgt_civ, civ_cap)
        mil_alloc = allocate_integer_weighted(passable, tgt_mil, mil_cap)

        # 4. Enforce combined slot cap (<= 11 per state, leaving >=1 free slot in megalopolis)
        for s in st_list:
            sid = s["sid"]
            is_imp = sid in final_impassable
            if is_imp:
                nc, nm, nd = 0, 0, 0
                ncat = "wasteland"
            else:
                nc = civ_alloc.get(sid, 0)
                nm = mil_alloc.get(sid, 0)
                nd = dock_alloc.get(sid, 0)
                # Ensure total <= 11
                while nc + nm + nd > 11:
                    if nc >= nm and nc > 0:
                        nc -= 1
                    elif nm > 0:
                        nm -= 1
                    else:
                        nd -= 1
                base_cat = "pastoral" if (sid in UPGRADE_FROM_WASTELAND and s["cat"] == "wasteland") else s["cat"]
                if base_cat == "wasteland" and (nc + nm + nd) > 0:
                    base_cat = "pastoral"
                # Ensure state_category has enough slots (+1 headroom if <=10)
                needed = nc + nm + nd + (1 if (nc + nm + nd) in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10) else 0)
                ncat = min_cat_for_slots(min(12, needed), base_cat)

            rewrite_state_file(s, new_mp_map[sid], ncat, nc, nm, nd, is_imp)
            total_civ_after += nc
            total_mil_after += nm
            total_dock_after += nd

    print(f"Rebalance complete! Total factories across 1,402 states: CIV={total_civ_after}, MIL={total_mil_after}, DOCK={total_dock_after}")


if __name__ == "__main__":
    main()
