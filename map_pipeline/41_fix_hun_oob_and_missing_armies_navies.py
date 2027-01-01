#!/usr/bin/env python3
"""
Step 41: Fix Hungary OOB Wiring + Build 17 Missing 1990 Land OOBs & 12 Key Naval OOBs.
- Fixes `history/countries/HUN - Hungary.txt` by wiring existing `oob = "HUN_OOB"`.
- Creates realistic 1990 land OOBs (`history/units/<TAG>_1990.txt`) for all 17 previously army-less
  starting countries: BHR, CHA, CHI, CYP, DJI, ICE, LEB, LUX, MLI, MLT, MRT, NCY, NGR, QAT, SEN, SOM, UAE.
- Creates both MTG and Legacy 1990 naval OOBs for 12 key coastal countries missing fleets:
  SAU, IRQ, SYR, FIN, BEL, MOR, TUN, PAK, ALB, UAE, KUW, OMA.
- All land locations are verified passable provinces owned by the country; all naval bases are verified
  `naval_base` provinces owned by the country.
Idempotent: safe to re-run.
"""
import glob
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COUNTRIES_DIR = os.path.join(MOD_DIR, "history", "countries")
STATES_DIR = os.path.join(MOD_DIR, "history", "states")
UNITS_DIR = os.path.join(MOD_DIR, "history", "units")

# 17 missing land OOBs: tag -> (template_name, div_prefix, count, exp, use_motorized_count)
MISSING_LAND_OOBS = {
    "CYP": ("Cypriot National Guard Brigade", "National Guard Brigade", 3, 0.30, 1),
    "NCY": ("Turkish Cypriot Security Brigade", "Security Forces Regiment", 2, 0.30, 0),
    "UAE": ("UAE Armed Forces Brigade", "Union Defense Brigade", 4, 0.30, 2),
    "QAT": ("Qatari Emiri Brigade", "Emiri Guard Brigade", 2, 0.25, 1),
    "BHR": ("Bahrain Defence Force Brigade", "Bahrain Defense Brigade", 2, 0.25, 1),
    "LEB": ("Lebanese Army Brigade", "Lebanese Infantry Brigade", 4, 0.25, 1),
    "CHI": ("PLA Xinjiang Garrison Division", "Xinjiang Border Division", 6, 0.30, 1),
    "LUX": ("Luxembourg Army Battalion", "1st Luxembourg Battalion", 1, 0.30, 0),
    "MLT": ("Armed Forces of Malta Regiment", "Malta Defense Regiment", 1, 0.25, 0),
    "ICE": ("Icelandic Coast & Civil Guard", "Reykjavik Defense Unit", 1, 0.20, 0),
    "MLI": ("Malian Infantry Regiment", "Malian Infantry Brigade", 3, 0.20, 0),
    "SEN": ("Senegalese Infantry Brigade", "Senegalese Brigade", 3, 0.25, 1),
    "NGR": ("Nigerien Desert Regiment", "Nigerien Defense Brigade", 2, 0.20, 0),
    "CHA": ("Chadian National Army Brigade", "FANT Motorized Brigade", 3, 0.30, 1),
    "MRT": ("Mauritanian Desert Brigade", "Mauritanian Infantry Brigade", 2, 0.20, 0),
    "SOM": ("Somali National Army Brigade", "Somali Infantry Brigade", 3, 0.20, 0),
    "DJI": ("Djiboutian Guard Regiment", "Djibouti Defense Regiment", 1, 0.25, 0),
}

# 12 key coastal nations without naval OOBs:
# tag -> (fleet_name, prefix, [(ship_name, role), ...]) where role in ("destroyer", "light_cruiser", "submarine")
NEW_NAVAL_OOBS = {
    "SAU": ("Royal Saudi Navy", "HMS", [
        ("Al Madinah", "destroyer"), ("Hofouf", "destroyer"), ("Abha", "destroyer"), ("Taif", "destroyer"),
        ("Badr", "destroyer"), ("Al Yarmook", "destroyer"), ("Hitteen", "destroyer"), ("Tabuk", "destroyer"),
    ]),
    "IRQ": ("Iraqi Navy", "INS", [
        ("Hittin", "destroyer"), ("Thi Qar", "destroyer"), ("Al Qadisiyah", "destroyer"), ("Al Yarmouk", "destroyer"),
        ("Mussa Ben Nussair", "destroyer"), ("Tariq Ibn Ziyad", "destroyer"),
    ]),
    "SYR": ("Syrian Arab Navy", "SNS", [
        ("Al Assad", "destroyer"), ("Al Hirasa", "destroyer"), ("Latakia", "destroyer"), ("Tartus", "destroyer"),
        ("S-101", "submarine"), ("S-102", "submarine"),
    ]),
    "FIN": ("Finnish Navy", "FNS", [
        ("Turunmaa", "destroyer"), ("Karjala", "destroyer"), ("Pohjanmaa", "destroyer"),
        ("Helsinki", "destroyer"), ("Turku", "destroyer"), ("Oulu", "destroyer"),
    ]),
    "BEL": ("Belgian Navy", "BNS", [
        ("Wielingen", "destroyer"), ("Westdiep", "destroyer"), ("Wandelaar", "destroyer"), ("Westhinder", "destroyer"),
    ]),
    "MOR": ("Royal Moroccan Navy", "RMNS", [
        ("Lieutenant-Colonel Errahmani", "destroyer"), ("Commandant El Khattabi", "destroyer"),
        ("Commandant Boutouba", "destroyer"), ("Commandant El Harty", "destroyer"),
    ]),
    "TUN": ("Tunisian National Navy", "TNS", [
        ("President Bourguiba", "destroyer"), ("La Galite", "destroyer"), ("Tunis", "destroyer"),
    ]),
    "PAK": ("Pakistan Navy", "PNS", [
        ("Babur", "light_cruiser"), ("Tariq", "destroyer"), ("Khaibar", "destroyer"), ("Badr", "destroyer"),
        ("Shah Jahan", "destroyer"), ("Shamsher", "destroyer"), ("Zulfiquar", "destroyer"),
        ("Hangor", "submarine"), ("Shushuk", "submarine"), ("Mangro", "submarine"), ("Hashmat", "submarine"),
    ]),
    "ALB": ("Albanian Naval Force", "ANS", [
        ("Durrës", "destroyer"), ("Vlorë", "destroyer"),
        ("N-510", "submarine"), ("N-512", "submarine"), ("N-514", "submarine"), ("N-516", "submarine"),
    ]),
    "UAE": ("United Arab Emirates Navy", "UAENS", [
        ("Muray-Jib", "destroyer"), ("Das", "destroyer"), ("Bani Yas", "destroyer"), ("Marban", "destroyer"),
    ]),
    "KUW": ("Kuwaiti Naval Force", "KNS", [
        ("Al Boom", "destroyer"), ("Al Betteel", "destroyer"), ("Istiqlal", "destroyer"),
    ]),
    "OMA": ("Royal Navy of Oman", "SNV", [
        ("Dhofar", "destroyer"), ("Al Sharqiyah", "destroyer"), ("Al Batnah", "destroyer"), ("Mussandam", "destroyer"),
    ]),
}


def load_country_locations():
    """Return per-owner list of verified passable land VP/provinces and verified naval_base provinces."""
    land_locs = {}
    port_locs = {}
    capitals = {}

    for fp in glob.glob(os.path.join(COUNTRIES_DIR, "*.txt")):
        tag = os.path.basename(fp)[:3]
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        m = re.search(r"\bcapital\s*=\s*(\d+)", txt)
        if m:
            capitals[tag] = int(m.group(1))

    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        if "impassable = yes" in txt:
            continue
        sid = int(re.search(r"\bid\s*=\s*(\d+)", txt).group(1))
        own = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt).group(1)
        provs = [int(x) for x in re.findall(r"\d+", re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S).group(1))]
        vps = [(int(p), int(v)) for p, v in re.findall(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", txt)]
        is_cap = (capitals.get(own) == sid)

        if vps:
            for p, v in vps:
                land_locs.setdefault(own, []).append((is_cap, v, p))
        elif provs:
            land_locs.setdefault(own, []).append((is_cap, 0, provs[0]))

        for m in re.finditer(r"(\d+)\s*=\s*\{\s*naval_base\s*=\s*(\d+)", txt):
            port_locs.setdefault(own, []).append((int(m.group(2)), is_cap, int(m.group(1))))

    # Sort best locations first
    best_land = {}
    for own, lst in land_locs.items():
        lst.sort(key=lambda x: (-int(x[0]), -x[1], x[2]))
        seen = []
        for _, _, p in lst:
            if p not in seen:
                seen.append(p)
        best_land[own] = seen

    best_port = {}
    for own, lst in port_locs.items():
        lst.sort(key=lambda x: (-x[0], -int(x[1]), x[2]))
        best_port[own] = lst[0][2]

    return best_land, best_port


def find_country_file(tag):
    matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag} - *.txt"))
    return matches[0] if matches else None


def fix_hungary_oob():
    fp = find_country_file("HUN")
    txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
    if re.search(r'^\s*oob\s*=\s*"HUN_OOB"', txt, flags=re.M):
        return False
    m = re.search(r"^\s*capital\s*=\s*\d+\s*\n", txt, flags=re.M)
    if m:
        txt = txt[:m.end()] + 'oob = "HUN_OOB"\n' + txt[m.end():]
    else:
        txt = 'oob = "HUN_OOB"\n' + txt
    with open(fp, "w", encoding="utf-8") as f:
        f.write(txt)
    return True


def create_missing_land_oobs(best_land):
    created = 0
    for tag, (tpl_name, div_prefix, count, exp, mot_cnt) in sorted(MISSING_LAND_OOBS.items()):
        locs = best_land.get(tag)
        if not locs:
            print(f"[WARN] No land locations for {tag}")
            continue
        oob_name = f"{tag}_1990"
        oob_path = os.path.join(UNITS_DIR, f"{oob_name}.txt")

        lines = [
            f"# {oob_name} — Historical 1990 Order of Battle for YGwar Continental Map\n",
            "division_template = {",
            f'\tname = "{tpl_name}"',
            "\tregiments = {",
            "\t\tinfantry = { x = 0 y = 0 }",
            "\t\tinfantry = { x = 0 y = 1 }",
            "\t\tinfantry = { x = 0 y = 2 }",
            "\t\tinfantry = { x = 1 y = 0 }",
            "\t\tinfantry = { x = 1 y = 1 }",
            "\t\tinfantry = { x = 1 y = 2 }",
            "\t}",
            "\tsupport = {",
            "\t\tengineer = { x = 0 y = 0 }",
            "\t}",
            "}\n",
        ]
        mot_tpl = f"{tag} Motorized Brigade"
        if mot_cnt > 0:
            lines.extend([
                "division_template = {",
                f'\tname = "{mot_tpl}"',
                "\tregiments = {",
                "\t\tmotorized = { x = 0 y = 0 }",
                "\t\tmotorized = { x = 0 y = 1 }",
                "\t\tmotorized = { x = 0 y = 2 }",
                "\t\tmotorized = { x = 1 y = 0 }",
                "\t}",
                "\tsupport = {",
                "\t\tengineer = { x = 0 y = 0 }",
                "\t\trecon = { x = 0 y = 1 }",
                "\t}",
                "}\n",
            ])

        lines.append("units = {")
        for i in range(count):
            loc = locs[i % len(locs)]
            use_tpl = mot_tpl if i < mot_cnt else tpl_name
            lines.extend([
                "\tdivision = {",
                f'\t\tname = "{i+1}. {div_prefix}"',
                f"\t\tlocation = {loc}",
                f'\t\tdivision_template = "{use_tpl}"',
                f"\t\tstart_experience_factor = {exp:.2f}",
                "\t\tstart_equipment_factor = 1.0",
                "\t}",
            ])
        lines.append("}\n")

        with open(oob_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        # Wire OOB + ensure base infantry/motorized techs in country file
        cfp = find_country_file(tag)
        if cfp:
            ctxt = open(cfp, "r", encoding="utf-8", errors="ignore").read()
            if not re.search(r'^\s*oob\s*=', ctxt, flags=re.M):
                m = re.search(r"^\s*capital\s*=\s*\d+\s*\n", ctxt, flags=re.M)
                ins = f'oob = "{oob_name}"\n'
                if m:
                    ctxt = ctxt[:m.end()] + ins + ctxt[m.end():]
                else:
                    ctxt = ins + ctxt
            if mot_cnt > 0 and "motorised_infantry" not in ctxt:
                ctxt = re.sub(
                    r"(set_technology\s*=\s*\{)",
                    r"\1\n\tmotorised_infantry = 1",
                    ctxt,
                    count=1,
                )
            with open(cfp, "w", encoding="utf-8") as f:
                f.write(ctxt)
        created += 1
    return created


def create_new_naval_oobs(best_port):
    created = 0
    for tag, (fleet_name, prefix, ships) in sorted(NEW_NAVAL_OOBS.items()):
        port = best_port.get(tag)
        if not port:
            print(f"[WARN] No naval_base for {tag}")
            continue

        mtg_name = f"{tag}_1990_naval_mtg"
        leg_name = f"{tag}_1990_naval_legacy"

        # MTG naval OOB
        mtg_lines = [
            "units = {",
            "\tfleet = {",
            f'\t\tname = "{fleet_name}"',
            f"\t\tnaval_base = {port}",
            "\t\ttask_force = {",
            f'\t\t\tname = "{fleet_name}"',
            f"\t\t\tlocation = {port}",
        ]
        leg_lines = list(mtg_lines)

        for sname, role in ships:
            full_name = f"{prefix} {sname}" if prefix else sname
            if role == "destroyer":
                mtg_eq = f'ship_hull_light_1 = {{ amount = 1 owner = {tag} version_name = "1990 Frigate Class" }}'
                leg_eq = f"destroyer_1 = {{ amount = 1 owner = {tag} }}"
            elif role == "light_cruiser":
                mtg_eq = f'ship_hull_cruiser_1 = {{ amount = 1 owner = {tag} version_name = "1990 Guided Missile Cruiser" }}'
                leg_eq = f"light_cruiser_1 = {{ amount = 1 owner = {tag} }}"
            else:
                mtg_eq = f'ship_hull_submarine_1 = {{ amount = 1 owner = {tag} version_name = "1990 Attack Submarine" }}'
                leg_eq = f"submarine_1 = {{ amount = 1 owner = {tag} }}"
            mtg_lines.append(f'\t\t\tship = {{ name = "{full_name}" definition = {role} equipment = {{ {mtg_eq} }} }}')
            leg_lines.append(f'\t\t\tship = {{ name = "{full_name}" definition = {role} equipment = {{ {leg_eq} }} }}')

        for lines, fn in ((mtg_lines, mtg_name), (leg_lines, leg_name)):
            lines.extend(["\t\t}", "\t}", "}\n"])
            with open(os.path.join(UNITS_DIR, f"{fn}.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

        # Wire into country file idempotently
        cfp = find_country_file(tag)
        if cfp:
            ctxt = open(cfp, "r", encoding="utf-8", errors="ignore").read()
            if "set_naval_oob" not in ctxt:
                naval_block = f"""
# --- YGWAR_NAVAL_1990_EXPANSION_START ---
if = {{
\tlimit = {{ has_dlc = "Man the Guns" }}
\tset_technology = {{
\t\tearly_ship_hull_light = 1
\t\tearly_ship_hull_cruiser = 1
\t\tearly_ship_hull_submarine = 1
\t\tbasic_battery = 1
\t\tbasic_torpedo = 1
\t\tbasic_depth_charges = 1
\t}}
\tcreate_equipment_variant = {{
\t\tname = "1990 Frigate Class"
\t\ttype = ship_hull_light_1
\t\tmodules = {{
\t\t\tfixed_ship_battery_slot = ship_light_battery_1
\t\t\tfixed_ship_anti_air_slot = ship_anti_air_1
\t\t\tfixed_ship_engine_slot = light_ship_engine_1
\t\t\tfixed_ship_torpedo_slot = ship_torpedo_1
\t\t}}
\t}}
\tcreate_equipment_variant = {{
\t\tname = "1990 Guided Missile Cruiser"
\t\ttype = ship_hull_cruiser_1
\t\tmodules = {{
\t\t\tfixed_ship_battery_slot = ship_light_medium_battery_1
\t\t\tfixed_ship_anti_air_slot = ship_anti_air_1
\t\t\tfixed_ship_engine_slot = cruiser_ship_engine_1
\t\t}}
\t}}
\tcreate_equipment_variant = {{
\t\tname = "1990 Attack Submarine"
\t\ttype = ship_hull_submarine_1
\t\tmodules = {{
\t\t\tfixed_ship_torpedo_slot = ship_torpedo_sub_1
\t\t\tfixed_ship_engine_slot = sub_ship_engine_1
\t\t}}
\t}}
\tset_naval_oob = "{mtg_name}"
}}
else = {{
\tset_technology = {{
\t\tearly_destroyer = 1
\t\tearly_light_cruiser = 1
\t\tearly_submarine = 1
\t}}
\tset_naval_oob = "{leg_name}"
}}
# --- YGWAR_NAVAL_1990_EXPANSION_END ---
"""
                ctxt = ctxt.rstrip() + "\n" + naval_block
                with open(cfp, "w", encoding="utf-8") as f:
                    f.write(ctxt)
        created += 1
    return created


def main():
    best_land, best_port = load_country_locations()
    hun_fixed = fix_hungary_oob()
    land_cnt = create_missing_land_oobs(best_land)
    naval_cnt = create_new_naval_oobs(best_port)
    print(f"Hungary OOB wired: {hun_fixed} | Created {land_cnt} missing land OOBs | Created {naval_cnt} naval OOB pairs (MTG+Legacy).")


if __name__ == "__main__":
    main()
