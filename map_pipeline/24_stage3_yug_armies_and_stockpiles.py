#!/usr/bin/env python3
"""
STAGE 3: Yugoslav Armies (JNA, Territorial Defense TO, Special Police MUP,
Paramilitary Units), Full Starting Stockpiles, Custom Yugoslav Navy (Koncar,
Kotor, Heroj) & Air Force (MiG-29, MiG-21, J-22 Orao, G-4 Super Galeb),
Republic Secession Army Templates, and Mobilization Decisions.
All state & province IDs are read strictly from history/states/*.txt (Rule 3).
"""
import os
import re
import glob

MOD = "/home/antigravity/repos/YGwar"
STATES_DIR = os.path.join(MOD, "history/states")
UNITS_DIR = os.path.join(MOD, "history/units")
COUNTRIES_DIR = os.path.join(MOD, "history/countries")
EFF_DIR = os.path.join(MOD, "common/scripted_effects")
DEC_DIR = os.path.join(MOD, "common/decisions")
CAT_DIR = os.path.join(DEC_DIR, "categories")

def scan_yug_states():
    """Read real YUG states, their cores, first land province, air_base, and naval_base."""
    by_core = {}
    yug_all = []
    naval_bases = []
    air_bases = []
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
        mid = re.search(r"\bid\s*=\s*(\d+)", txt)
        mown = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt)
        mpr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if not mid or not mown or not mpr or mown.group(1) != "YUG":
            continue
        sid = int(mid.group(1))
        provs = [int(x) for x in re.findall(r"\d+", mpr.group(1))]
        vp_m = re.search(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", txt)
        anchor_prov = int(vp_m.group(1)) if vp_m else provs[0]
        vp_val = int(vp_m.group(2)) if vp_m else 0
        cores = re.findall(r"add_core_of\s*=\s*([A-Z0-9]{3})", txt)
        info = {"sid": sid, "prov": anchor_prov, "vp": vp_val, "cores": cores, "file": os.path.basename(fp)}
        yug_all.append(info)
        for c in cores:
            if c != "YUG":
                by_core.setdefault(c, []).append(info)

        mab = re.search(r"\bair_base\s*=\s*(\d+)", txt)
        if mab and int(mab.group(1)) > 0:
            air_bases.append((int(mab.group(1)), sid))
        for mnb in re.finditer(r"(\d+)\s*=\s*\{\s*naval_base\s*=\s*(\d+)", txt):
            naval_bases.append((int(mnb.group(2)), int(mnb.group(1)), sid))

    for k in by_core:
        by_core[k].sort(key=lambda x: (-x["vp"], x["sid"]))
    yug_all.sort(key=lambda x: (-x["vp"], x["sid"]))
    air_bases.sort(reverse=True)
    naval_bases.sort(reverse=True)
    return yug_all, by_core, air_bases, naval_bases

TEMPLATES_BLOCK = """# YGwar Stage 3 — JNA, Territorial Defense (TO), Special Police (MUP), Paramilitaries
division_template = {
\tname = "Механізована бригада ЮНА"
\tregiments = {
\t\tyug_mbt_battalion = { x = 0 y = 0 }
\t\tyug_mbt_battalion = { x = 0 y = 1 }
\t\tmechanized = { x = 1 y = 0 }
\t\tmechanized = { x = 1 y = 1 }
\t\tmechanized = { x = 1 y = 2 }
\t\tmechanized = { x = 2 y = 0 }
\t\tartillery_brigade = { x = 2 y = 1 }
\t}
\tsupport = {
\t\tengineer = { x = 0 y = 0 }
\t\trecon = { x = 0 y = 1 }
\t\tartillery = { x = 0 y = 2 }
\t\tanti_air = { x = 0 y = 3 }
\t}
}

division_template = {
\tname = "Піхотна бригада ЮНА"
\tregiments = {
\t\tinfantry = { x = 0 y = 0 }
\t\tinfantry = { x = 0 y = 1 }
\t\tinfantry = { x = 0 y = 2 }
\t\tinfantry = { x = 1 y = 0 }
\t\tinfantry = { x = 1 y = 1 }
\t\tinfantry = { x = 1 y = 2 }
\t\tartillery_brigade = { x = 2 y = 0 }
\t}
\tsupport = {
\t\tengineer = { x = 0 y = 0 }
\t\trecon = { x = 0 y = 1 }
\t\tanti_tank = { x = 0 y = 2 }
\t}
}

division_template = {
\tname = "Бригада Територіальної оборони (ТО)"
\tregiments = {
\t\tyug_to_militia = { x = 0 y = 0 }
\t\tyug_to_militia = { x = 0 y = 1 }
\t\tyug_to_militia = { x = 0 y = 2 }
\t\tyug_to_militia = { x = 1 y = 0 }
\t\tyug_to_militia = { x = 1 y = 1 }
\t\tyug_to_militia = { x = 1 y = 2 }
\t}
\tsupport = {
\t\tengineer = { x = 0 y = 0 }
\t\trecon = { x = 0 y = 1 }
\t}
}

division_template = {
\tname = "Спеціальна поліція (МВС)"
\tregiments = {
\t\tyug_milicija = { x = 0 y = 0 }
\t\tyug_milicija = { x = 0 y = 1 }
\t\tyug_milicija = { x = 0 y = 2 }
\t\tyug_milicija = { x = 1 y = 0 }
\t\tmotorized = { x = 1 y = 1 }
\t}
\tsupport = {
\t\trecon = { x = 0 y = 0 }
\t}
}

division_template = {
\tname = "Воєнізоване формування"
\tregiments = {
\t\tyug_paramilitary = { x = 0 y = 0 }
\t\tyug_paramilitary = { x = 0 y = 1 }
\t\tyug_paramilitary = { x = 0 y = 2 }
\t\tyug_paramilitary = { x = 1 y = 0 }
\t}
\tsupport = {
\t\trecon = { x = 0 y = 0 }
\t}
}
"""

def build_yug_oob(yug_all, by_core):
    lines = [TEMPLATES_BLOCK, "units = {"]
    idx = 1

    def add_div(name, prov, tmpl, exp=0.30, eq=1.0):
        lines.extend([
            "\tdivision = {",
            f'\t\tname = "{name}"',
            f"\t\tlocation = {prov}",
            f'\t\tdivision_template = "{tmpl}"',
            f"\t\tstart_experience_factor = {exp:.2f}",
            f"\t\tstart_equipment_factor = {eq:.2f}",
            "\t}",
        ])

    # Place authentic JNA Mechanized, Infantry, TO, and MUP units across all 6 republics + 2 provinces
    plan = [
        # (core_tag, mech_n, inf_n, to_n, mup_n, label)
        ("SER", 4, 7, 3, 2, "1-ша Воєнна область (Сербія)"),
        ("VOJ", 2, 3, 2, 1, "Новосадський корпус (Воєводина)"),
        ("KOS", 1, 2, 1, 2, "Приштинський корпус (Косово)"),
        ("CRO", 3, 5, 3, 1, "5-та Воєнна область (Хорватія)"),
        ("BOS", 2, 5, 3, 1, "Сараєвсько-Баньялуцький корпус (БіГ)"),
        ("SVN", 1, 2, 2, 1, "Люблянський корпус (Словенія)"),
        ("MNT", 1, 2, 1, 1, "Титоградський корпус (Чорногорія)"),
        ("MAC", 1, 3, 2, 1, "3-тя Воєнна область (Македонія)"),
    ]

    for ctag, n_mech, n_inf, n_to, n_mup, desc in plan:
        pool = by_core.get(ctag, yug_all)
        lines.append(f"\t# {desc}")
        for i in range(n_mech):
            st = pool[i % len(pool)]
            add_div(f"{idx}-та механізована бригада ЮНА", st["prov"], "Механізована бригада ЮНА", 0.45, 1.0)
            idx += 1
        for i in range(n_inf):
            st = pool[(i + 1) % len(pool)]
            add_div(f"{idx}-та піхотна бригада ЮНА", st["prov"], "Піхотна бригада ЮНА", 0.30, 1.0)
            idx += 1
        for i in range(n_to):
            st = pool[(i + 2) % len(pool)]
            add_div(f"Бригада ТО {ctag} №{i+1}", st["prov"], "Бригада Територіальної оборони (ТО)", 0.25, 1.0)
            idx += 1
        for i in range(n_mup):
            st = pool[i % len(pool)]
            add_div(f"Спецзагін міліції {ctag} №{i+1}", st["prov"], "Спеціальна поліція (МВС)", 0.35, 1.0)
            idx += 1

    lines.append("}")
    with open(os.path.join(UNITS_DIR, "YUG_OOB.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return idx - 1

def build_yug_custom_navy_and_air(air_bases, naval_bases):
    # Custom Yugoslav Navy using Koncar, Kotor, Heroj/Sava equipment (DLC-independent!)
    base_prov = naval_bases[0][1]
    navy_txt = f"""units = {{
\tfleet = {{
\t\tname = "Jugoslavenska Ratna Mornarica (JRM)"
\t\tnaval_base = {base_prov}
\t\ttask_force = {{
\t\t\tname = "Адріатична ракетна флотилія"
\t\t\tlocation = {base_prov}
\t\t\tship = {{ name = "VPBR-33 Kotor" definition = yug_surface_unit equipment = {{ yug_kotor_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "VPBR-34 Pula" definition = yug_surface_unit equipment = {{ yug_kotor_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "RTOP-401 Rade Končar" definition = yug_surface_unit equipment = {{ yug_koncar_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "RTOP-402 Vlado Ćetković" definition = yug_surface_unit equipment = {{ yug_koncar_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "RTOP-404 Hasan Zahirović" definition = yug_surface_unit equipment = {{ yug_koncar_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "RTOP-405 Jordan Nikolov" definition = yug_surface_unit equipment = {{ yug_koncar_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "P-821 Heroj" definition = yug_sub_unit equipment = {{ yug_heroj_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "P-822 Junak" definition = yug_sub_unit equipment = {{ yug_heroj_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "P-831 Sava" definition = yug_sub_unit equipment = {{ yug_heroj_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t\tship = {{ name = "P-832 Drava" definition = yug_sub_unit equipment = {{ yug_heroj_equipment = {{ amount = 1 owner = YUG }} }} }}
\t\t}}
\t}}
}}
"""
    with open(os.path.join(UNITS_DIR, "YUG_1990_jrm_navy.txt"), "w", encoding="utf-8") as f:
        f.write(navy_txt)

    # Custom Yugoslav Air Force (RV i PVO) using MiG-29, MiG-21, J-22 Orao, G-4 Super Galeb
    s1 = air_bases[0][1]
    s2 = air_bases[1][1] if len(air_bases) > 1 else s1
    air_txt = f"""air_wings = {{
\t{s1} = {{
\t\tyug_mig29_equipment = {{ owner = "YUG" amount = 16 }}
\t\tyug_mig21_equipment = {{ owner = "YUG" amount = 60 }}
\t\tyug_orao_equipment = {{ owner = "YUG" amount = 40 }}
\t}}
\t{s2} = {{
\t\tyug_mig21_equipment = {{ owner = "YUG" amount = 40 }}
\t\tyug_g4_equipment = {{ owner = "YUG" amount = 48 }}
\t\tyug_orao_equipment = {{ owner = "YUG" amount = 24 }}
\t}}
}}
"""
    with open(os.path.join(UNITS_DIR, "YUG_1990_rvpvo_air.txt"), "w", encoding="utf-8") as f:
        f.write(air_txt)

def wire_yug_stockpiles_and_oobs():
    fp = os.path.join(COUNTRIES_DIR, "YUG - Yugoslavia.txt")
    txt = open(fp, encoding="utf-8").read()
    m1 = "# --- YGWAR_STAGE3_ARMIES_START ---"
    m2 = "# --- YGWAR_STAGE3_ARMIES_END ---"
    txt = re.sub(r"\n?" + re.escape(m1) + r".*?" + re.escape(m2) + r"\n?", "\n", txt, flags=re.S).rstrip()

    block = f"""

{m1}
set_naval_oob = "YUG_1990_jrm_navy"
set_air_oob = "YUG_1990_rvpvo_air"
add_equipment_to_stockpile = {{ type = yug_m70_equipment amount = 32000 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_m84_equipment amount = 340 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_t55_equipment amount = 650 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_m80_equipment amount = 520 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_bov_equipment amount = 600 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_2s1_equipment amount = 600 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_osa_equipment amount = 500 producer = YUG }}
add_equipment_to_stockpile = {{ type = yug_strela_equipment amount = 400 producer = YUG }}
add_equipment_to_stockpile = {{ type = support_equipment amount = 2200 producer = YUG }}
{m2}
"""
    with open(fp, "w", encoding="utf-8") as f:
        f.write(txt + block)

def write_republic_army_effect_and_mobilization():
    # Scripted effect so any seceding Yugoslav republic immediately gets full templates, stockpiles & starting divisions!
    eff_txt = """# YGwar Stage 3 — Republic Mobilization Templates & Stockpiles on Secession
YGwar_spawn_republic_forces = {
\tdivision_template = {
\t\tname = "Бригада Територіальної оборони (ТО)"
\t\tregiments = {
\t\t\tyug_to_militia = { x = 0 y = 0 }
\t\t\tyug_to_militia = { x = 0 y = 1 }
\t\t\tyug_to_militia = { x = 0 y = 2 }
\t\t\tyug_to_militia = { x = 1 y = 0 }
\t\t\tyug_to_militia = { x = 1 y = 1 }
\t\t}
\t\tsupport = {
\t\t\tengineer = { x = 0 y = 0 }
\t\t\trecon = { x = 0 y = 1 }
\t\t}
\t}
\tdivision_template = {
\t\tname = "Спеціальна поліція (МВС)"
\t\tregiments = {
\t\t\tyug_milicija = { x = 0 y = 0 }
\t\t\tyug_milicija = { x = 0 y = 1 }
\t\t\tyug_milicija = { x = 0 y = 2 }
\t\t\tmotorized = { x = 1 y = 0 }
\t\t}
\t\tsupport = {
\t\t\trecon = { x = 0 y = 0 }
\t\t}
\t}
\tdivision_template = {
\t\tname = "Воєнізоване формування"
\t\tregiments = {
\t\t\tyug_paramilitary = { x = 0 y = 0 }
\t\t\tyug_paramilitary = { x = 0 y = 1 }
\t\t\tyug_paramilitary = { x = 0 y = 2 }
\t\t\tyug_paramilitary = { x = 1 y = 0 }
\t\t}
\t}
\tdivision_template = {
\t\tname = "Гвардійська механізована бригада"
\t\tregiments = {
\t\t\tyug_mbt_battalion = { x = 0 y = 0 }
\t\t\tmechanized = { x = 1 y = 0 }
\t\t\tmechanized = { x = 1 y = 1 }
\t\t\tinfantry = { x = 2 y = 0 }
\t\t\tinfantry = { x = 2 y = 1 }
\t\t\tartillery_brigade = { x = 2 y = 2 }
\t\t}
\t\tsupport = {
\t\t\tengineer = { x = 0 y = 0 }
\t\t\trecon = { x = 0 y = 1 }
\t\t\tanti_tank = { x = 0 y = 2 }
\t\t}
\t}
\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 8500 producer = ROOT }
\tadd_equipment_to_stockpile = { type = yug_t55_equipment amount = 90 producer = ROOT }
\tadd_equipment_to_stockpile = { type = yug_m80_equipment amount = 110 producer = ROOT }
\tadd_equipment_to_stockpile = { type = yug_bov_equipment amount = 140 producer = ROOT }
\tadd_equipment_to_stockpile = { type = yug_2s1_equipment amount = 120 producer = ROOT }
\tadd_equipment_to_stockpile = { type = yug_osa_equipment amount = 160 producer = ROOT }
\tadd_equipment_to_stockpile = { type = support_equipment amount = 450 producer = ROOT }
\tcapital_scope = {
\t\tcreate_unit = { division = "name = \\"1-ша бригада ТО\\" division_template = \\"Бригада Територіальної оборони (ТО)\\" start_experience_factor = 0.25 start_equipment_factor = 1.0" owner = PREV }
\t\tcreate_unit = { division = "name = \\"2-га бригада ТО\\" division_template = \\"Бригада Територіальної оборони (ТО)\\" start_experience_factor = 0.25 start_equipment_factor = 1.0" owner = PREV }
\t\tcreate_unit = { division = "name = \\"3-тя бригада ТО\\" division_template = \\"Бригада Територіальної оборони (ТО)\\" start_experience_factor = 0.20 start_equipment_factor = 1.0" owner = PREV }
\t\tcreate_unit = { division = "name = \\"Загін спецполіції МВС\\" division_template = \\"Спеціальна поліція (МВС)\\" start_experience_factor = 0.35 start_equipment_factor = 1.0" owner = PREV }
\t\tcreate_unit = { division = "name = \\"1-ша гвардійська бригада\\" division_template = \\"Гвардійська механізована бригада\\" start_experience_factor = 0.35 start_equipment_factor = 1.0" owner = PREV }
\t}
}
"""
    with open(os.path.join(EFF_DIR, "YGwar_army_mobilization_effects.txt"), "w", encoding="utf-8") as f:
        f.write(eff_txt)

    # Mobilization Decisions Category & Decisions for all 12 Yugoslav tags
    cat_txt = """YGwar_yug_mobilization_cat = {
\ticon = decision_category_military_operation
\tpriority = 92
\tvisible = {
\t\tYGwar_is_yugoslav_tag = yes
\t}
}
"""
    dec_txt = """YGwar_yug_mobilization_cat = {
\tYGwar_mob_call_to_brigades = {
\t\ticon = generic_prepare_civil_war
\t\tcost = 40
\t\tdays_re_enable = 120
\t\tavailable = {
\t\t\tOR = { has_war = yes threat > 0.15 }
\t\t}
\t\tai_will_do = { factor = 8 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 2200 producer = ROOT }
\t\t\tcapital_scope = {
\t\t\t\tcreate_unit = { division = "name = \\"Мобілізована бригада ТО\\" division_template = \\"Бригада Територіальної оборони (ТО)\\" start_experience_factor = 0.15 start_equipment_factor = 0.90" owner = ROOT }
\t\t\t}
\t\t}
\t}

\tYGwar_mob_special_police = {
\t\ticon = generic_army_support
\t\tcost = 45
\t\tdays_re_enable = 150
\t\tai_will_do = { factor = 5 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 1200 producer = ROOT }
\t\t\tadd_equipment_to_stockpile = { type = yug_bov_equipment amount = 45 producer = ROOT }
\t\t\tcapital_scope = {
\t\t\t\tcreate_unit = { division = "name = \\"Оперативний загін МВС\\" division_template = \\"Спеціальна поліція (МВС)\\" start_experience_factor = 0.30 start_equipment_factor = 1.0" owner = ROOT }
\t\t\t}
\t\t}
\t}

\tYGwar_mob_volunteer_paramilitaries = {
\t\ticon = generic_nationalism
\t\tcost = 30
\t\tdays_re_enable = 120
\t\tavailable = { has_war = yes }
\t\tai_will_do = { factor = 4 }
\t\tcomplete_effect = {
\t\t\tadd_stability = -0.02
\t\t\tadd_war_support = 0.04
\t\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 1600 producer = ROOT }
\t\t\tcapital_scope = {
\t\t\t\tcreate_unit = { division = "name = \\"Добровольчий штурмовий загін\\" division_template = \\"Воєнізоване формування\\" start_experience_factor = 0.25 start_equipment_factor = 0.95" owner = ROOT }
\t\t\t}
\t\t}
\t}

\tYGwar_mob_open_jna_depots = {
\t\ticon = generic_industry
\t\tcost = 60
\t\tdays_re_enable = 180
\t\tavailable = { has_war = yes }
\t\tai_will_do = { factor = 10 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 4500 producer = ROOT }
\t\t\tadd_equipment_to_stockpile = { type = yug_2s1_equipment amount = 90 producer = ROOT }
\t\t\tadd_equipment_to_stockpile = { type = yug_osa_equipment amount = 120 producer = ROOT }
\t\t\tadd_equipment_to_stockpile = { type = yug_t55_equipment amount = 40 producer = ROOT }
\t\t\tadd_equipment_to_stockpile = { type = support_equipment amount = 250 producer = ROOT }
\t\t}
\t}
}
"""
    with open(os.path.join(CAT_DIR, "YGwar_yug_mobilization_cat.txt"), "w", encoding="utf-8") as f:
        f.write(cat_txt)
    with open(os.path.join(DEC_DIR, "YGwar_yug_mobilization_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(dec_txt)

    loc = {
        "english": """l_english:
 YGwar_yug_mobilization_cat:0 "Mobilization, TO & Armed Depots"
 YGwar_yug_mobilization_cat_desc:0 "Call up Territorial Defense brigades, Special Police MUP detachments, volunteer paramilitaries, and open federal reserve depots."
 YGwar_mob_call_to_brigades:0 "Mobilize Territorial Defense Brigade (TO)"
 YGwar_mob_call_to_brigades_desc:0 "Activate local Territorial Defense reservists armed with Zastava M70 rifles."
 YGwar_mob_special_police:0 "Form Special Police Detachment (MUP)"
 YGwar_mob_special_police_desc:0 "Deploy heavily armed Special Police units mounted on BOV armored carriers."
 YGwar_mob_volunteer_paramilitaries:0 "Raise Volunteer Paramilitary Unit"
 YGwar_mob_volunteer_paramilitaries_desc:0 "Allow nationalist volunteer detachments to deploy to the front line at a cost to domestic stability."
 YGwar_mob_open_jna_depots:0 "Open Strategic JNA Reserve Depots"
 YGwar_mob_open_jna_depots_desc:0 "Break open strategic Cold War reserve stockpiles of rifles, T-55 tanks, artillery, and AT weapons."
""",
        "russian": """l_russian:
 YGwar_yug_mobilization_cat:0 "Мобилизация, ТО и склады вооружений"
 YGwar_yug_mobilization_cat_desc:0 "Призыв бригад территориальной обороны, спецподразделений милиции МВД, добровольцев и вскрытие складов ЮНА."
 YGwar_mob_call_to_brigades:0 "Мобилизовать бригаду ТО"
 YGwar_mob_call_to_brigades_desc:0 "Призвать резервистов территориальной обороны, вооружённых автоматами M70."
 YGwar_mob_special_police:0 "Сформировать отряд спецполиции МВД"
 YGwar_mob_special_police_desc:0 "Развернуть усиленные отряды милиции на бронемашинах BOV."
 YGwar_mob_volunteer_paramilitaries:0 "Сформировать добровольческий отряд"
 YGwar_mob_volunteer_paramilitaries_desc:0 "Направить военизированные отряды добровольцев на фронт ценой снижения стабильности."
 YGwar_mob_open_jna_depots:0 "Вскрыть стратегические склады ЮНА"
 YGwar_mob_open_jna_depots_desc:0 "Расконсервировать запасы стрелкового оружия, танков Т-55, артиллерии и ПТРК."
""",
        "ukrainian": """l_ukrainian:
 YGwar_yug_mobilization_cat:0 "Мобілізація, ТО та склади озброєнь"
 YGwar_yug_mobilization_cat_desc:0 "Призов бригад територіальної оборони, загонів спецполіції МВС, добровольчих формувань і розконсервація складів ЮНА."
 YGwar_mob_call_to_brigades:0 "Мобілізувати бригаду Територіальної оборони (ТО)"
 YGwar_mob_call_to_brigades_desc:0 "Підняти резервістів ТО, озброєних автоматами Zastava M70."
 YGwar_mob_special_police:0 "Сформувати загін спеціальної поліції (МВС)"
 YGwar_mob_special_police_desc:0 "Розгорнути оперативний загін спецполіції на бронетранспортерах BOV."
 YGwar_mob_volunteer_paramilitaries:0 "Сформувати воєнізований загін добровольців"
 YGwar_mob_volunteer_paramilitaries_desc:0 "Залучити воєнізовані добровольчі формування на фронт ціною зниження стабільності."
 YGwar_mob_open_jna_depots:0 "Відкрити стратегічні склади ЮНА"
 YGwar_mob_open_jna_depots_desc:0 "Розконсервувати резервні запаси автоматів, танків T-55, САУ 2С1 і ПТРК."
""",
    }
    for lang, body in loc.items():
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_mobilization_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write(body)

def main():
    yug_all, by_core, air_bases, naval_bases = scan_yug_states()
    n_divs = build_yug_oob(yug_all, by_core)
    build_yug_custom_navy_and_air(air_bases, naval_bases)
    wire_yug_stockpiles_and_oobs()
    write_republic_army_effect_and_mobilization()
    print(f"Stage 3 complete: YUG OOB rebuilt ({n_divs} fully equipped JNA/TO/MUP divisions across 8 military districts), JRM Navy (Kotor/Koncar/Heroj at prov {naval_bases[0][1]}), RV i PVO Air (MiG-29/MiG-21/Orao/G-4 at states {air_bases[0][1]},{air_bases[1][1]}), full starting stockpiles, and mobilization decisions.")

if __name__ == "__main__":
    main()
