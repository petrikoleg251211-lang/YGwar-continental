#!/usr/bin/env python3
"""
Module 4: Starting 1990 Navies & Air Wings for 30 continental and Balkan powers.
Generates BOTH Man the Guns + Legacy naval OOBs and BOTH By Blood Alone + Legacy
air OOBs, strictly verified against actual owned naval_base provinces and air_base
states in history/states/*.txt. Idempotent.
"""
import os
import re
import glob

MOD_DIR = "/home/antigravity/repos/YGwar"
STATES_DIR = os.path.join(MOD_DIR, "history", "states")
COUNTRIES_DIR = os.path.join(MOD_DIR, "history", "countries")
UNITS_DIR = os.path.join(MOD_DIR, "history", "units")

MARKER_START = "# --- YGWAR_AIR_NAVY_1990_START ---"
MARKER_END = "# --- YGWAR_AIR_NAVY_1990_END ---"

# Fleet definitions: TAG -> (fleet_name, [(cruisers, destroyers, subs)], [ship_names_cruiser], [ship_names_dd], [ship_names_ss])
NAVAL_FORCES = {
    "YUG": ("Jugoslavenska Ratna Mornarica", (0, 4, 5), [],
            ["VPBR-31 Split", "VPBR-32 Koper", "VPBR-33 Kotor", "VPBR-34 Pula"],
            ["P-821 Heroj", "P-822 Junak", "P-823 Uskok", "P-831 Sava", "P-832 Drava"]),
    "SOV": ("Voenno-Morskoy Flot SSSR", (6, 20, 18),
            ["Kirov", "Frunze", "Kalinin", "Slava", "Marshal Ustinov", "Chervona Ukraina"],
            ["Sovremenny", "Otchayanny", "Otlichny", "Osmotritelny", "Bezuprechny", "Boyevoy",
             "Stoyky", "Okrylyonny", "Burny", "Gremyashchy", "Udaloy", "Vice-Admiral Kulakov",
             "Marshal Vasilevsky", "Admiral Zakharov", "Admiral Spiridonov", "Admiral Tributs",
             "Marshal Shaposhnikov", "Severomorsk", "Admiral Levchenko", "Admiral Vinogradov"],
            ["B-806 Dmitrov", "B-871 Alrosa", "B-401 Novosibirsk", "B-402 Vologda", "B-808 Yaroslavl",
             "B-800 Kaluga", "B-459 Vladikavkaz", "B-471 Magnitogorsk", "B-177 Lipetsk",
             "K-263 Barnaul", "K-322 Kashalot", "K-391 Bratsk", "K-331 Magadan", "K-419 Kuzbass",
             "K-284 Akula", "K-480 Ak Bars", "K-317 Pantera", "K-461 Volk"]),
    "ENG": ("Royal Navy Home & Mediterranean Fleet", (4, 16, 10),
            ["HMS Invincible", "HMS Illustrious", "HMS Ark Royal", "HMS Bristol"],
            ["HMS Sheffield", "HMS Coventry", "HMS Birmingham", "HMS Newcastle", "HMS Glasgow",
             "HMS Exeter", "HMS Southampton", "HMS Nottingham", "HMS Liverpool", "HMS Manchester",
             "HMS Gloucester", "HMS Edinburgh", "HMS York", "HMS Broadsword", "HMS Brilliant", "HMS Cornwall"],
            ["HMS Trafalgar", "HMS Turbulent", "HMS Tireless", "HMS Torbay", "HMS Trenchant",
             "HMS Talent", "HMS Swiftsure", "HMS Sovereign", "HMS Superb", "HMS Sceptre"]),
    "FRA": ("Marine Nationale", (3, 14, 10),
            ["FS Clemenceau", "FS Foch", "FS Colbert"],
            ["FS Suffren", "FS Duquesne", "FS Tourville", "FS Duguay-Trouin", "FS De Grasse",
             "FS Georges Leygues", "FS Dupleix", "FS Montcalm", "FS Jean de Vienne",
             "FS Primauguet", "FS La Motte-Picquet", "FS Latouche-Tréville", "FS Cassard", "FS Jean Bart"],
            ["FS Rubis", "FS Saphir", "FS Casabianca", "FS Émeraude", "FS Améthyste",
             "FS Agosta", "FS Bévéziers", "FS La Praya", "FS Ouessant", "FS Daphné"]),
    "ITA": ("Marina Militare Italiana", (3, 12, 8),
            ["ITS Giuseppe Garibaldi", "ITS Vittorio Veneto", "ITS Andrea Doria"],
            ["ITS Audace", "ITS Ardito", "ITS Maestrale", "ITS Grecale", "ITS Libeccio",
             "ITS Scirocco", "ITS Aliseo", "ITS Euro", "ITS Espero", "ITS Zeffiro",
             "ITS Lupo", "ITS Sagittario"],
            ["ITS Nazario Sauro", "ITS Carlo Fecia di Cossato", "ITS Leonardo da Vinci",
             "ITS Guglielmo Marconi", "ITS Salvatore Pelosi", "ITS Giuliano Prini",
             "ITS Enrico Toti", "ITS Attilio Bagnolini"]),
    "GER": ("Bundesmarine", (0, 10, 8), [],
            ["FGS Lütjens", "FGS Mölders", "FGS Rommel", "FGS Bremen", "FGS Niedersachsen",
             "FGS Rheinland-Pfalz", "FGS Emden", "FGS Köln", "FGS Karlsruhe", "FGS Augsburg"],
            ["U-13", "U-14", "U-15", "U-16", "U-17", "U-18", "U-19", "U-20"]),
    "DDR": ("Volksmarine", (0, 3, 0), [],
            ["Rostock", "Berlin", "Halle"], []),
    "SPR": ("Armada Española", (2, 10, 6),
            ["SPS Príncipe de Asturias", "SPS Baleares"],
            ["SPS Andalucía", "SPS Cataluña", "SPS Asturias", "SPS Extremadura", "SPS Santa María",
             "SPS Victoria", "SPS Numancia", "SPS Reina Sofía", "SPS Descubierta", "SPS Diana"],
            ["SPS Galerna", "SPS Siroco", "SPS Mistral", "SPS Tramontana", "SPS Delfín", "SPS Tonina"]),
    "GRE": ("Hellenic Navy", (0, 10, 8), [],
            ["HS Elli", "HS Limnos", "HS Themistoklis", "HS Miaoulis", "HS Kanaris",
             "HS Kountouriotis", "HS Sachtouris", "HS Tompazis", "HS Apostolis", "HS Kriezis"],
            ["HS Glavkos", "HS Nirefs", "HS Triton", "HS Protefs", "HS Poseidon",
             "HS Amfitriti", "HS Okeanos", "HS Pontos"]),
    "TUR": ("Türk Deniz Kuvvetleri", (0, 12, 10), [],
            ["TCG Yavuz", "TCG Turgutreis", "TCG Fatih", "TCG Yıldırım", "TCG Berk", "TCG Peyk",
             "TCG Yücetepe", "TCG Savaştepe", "TCG Kılıç Ali Paşa", "TCG Piyalepaşa",
             "TCG Alçıtepe", "TCG Anıttepe"],
            ["TCG Atılay", "TCG Saldıray", "TCG Batıray", "TCG Yıldıray", "TCG Doğanay",
             "TCG Dolunay", "TCG Preveze", "TCG Sakarya", "TCG Burakreis", "TCG Muratreis"]),
    "BUL": ("Bulgarian Navy", (0, 2, 2), [], ["Smeli", "Druzki"], ["Slava", "Nadezhda"]),
    "ROM": ("Romanian Naval Forces", (0, 4, 1), [],
            ["Mărășești", "Amiral Petre Bărbuneanu", "Contraamiral Eustațiu Sebastian", "Tetal-II"],
            ["Delfinul"]),
    "POL": ("Marynarka Wojenna", (0, 3, 3), [],
            ["ORP Warszawa", "ORP Kaszub", "ORP Górnik"],
            ["ORP Orzeł", "ORP Wilk", "ORP Dzik"]),
    "SWE": ("Svenska Marinen", (0, 4, 8), [],
            ["HSwMS Stockholm", "HSwMS Malmö", "HSwMS Göteborg", "HSwMS Gävle"],
            ["HSwMS Västergötland", "HSwMS Hälsingland", "HSwMS Södermanland", "HSwMS Östergötland",
             "HSwMS Näcken", "HSwMS Najad", "HSwMS Neptun", "HSwMS Sjöormen"]),
    "NOR": ("Kongelige Norske Sjøforsvaret", (0, 5, 6), [],
            ["HNoMS Oslo", "HNoMS Bergen", "HNoMS Trondheim", "HNoMS Stavanger", "HNoMS Narvik"],
            ["HNoMS Ula", "HNoMS Utsira", "HNoMS Utstein", "HNoMS Utvær", "HNoMS Uthaug", "HNoMS Uredd"]),
    "HOL": ("Koninklijke Marine", (0, 10, 4), [],
            ["HNLMS Tromp", "HNLMS De Ruyter", "HNLMS Kortenaer", "HNLMS Callenburgh", "HNLMS Van Kinsbergen",
             "HNLMS Banckert", "HNLMS Piet Heyn", "HNLMS Abraham Crijnssen", "HNLMS Philips van Almonde", "HNLMS Jacob van Heemskerck"],
            ["HNLMS Walrus", "HNLMS Zeeleeuw", "HNLMS Zwaardvis", "HNLMS Tijgerhaai"]),
    "DEN": ("Søværnet", (0, 4, 3), [],
            ["HDMS Niels Juel", "HDMS Olfert Fischer", "HDMS Peter Tordenskiold", "HDMS Thetis"],
            ["HDMS Tumleren", "HDMS Sælen", "HDMS Springeren"]),
    "POR": ("Marinha Portuguesa", (0, 4, 3), [],
            ["NRP Vasco da Gama", "NRP Álvares Cabral", "NRP João Belo", "NRP Hermenegildo Capelo"],
            ["NRP Albacora", "NRP Barracuda", "NRP Delfim"]),
    "EGY": ("Egyptian Navy", (0, 6, 4), [],
            ["ENS El Suez", "ENS Abou Qir", "ENS El Nasser", "ENS El Zaffer", "ENS Damyat", "ENS Rashid"],
            ["ENS Romeo 849", "ENS Romeo 852", "ENS Romeo 855", "ENS Romeo 858"]),
    "PER": ("Islamic Republic of Iran Navy", (0, 5, 1), [],
            ["IRIS Alvand", "IRIS Alborz", "IRIS Sabalan", "IRIS Damavand", "IRIS Babr"],
            ["IRIS Taregh"]),
    "ISR": ("Israeli Sea Corps", (0, 4, 3), [],
            ["INS Reshef", "INS Aliya", "INS Geula", "INS Romach"],
            ["INS Gal", "INS Tanin", "INS Rahav"]),
    "LBA": ("Libyan Navy", (0, 3, 4), [],
            ["Al Hani", "Al Qirdabiya", "Dat Assawari"],
            ["Al Badr", "Al Fateh", "Al Ahad", "Al Mitraka"]),
    "ALG": ("Algerian National Navy", (0, 3, 2), [],
            ["Mourad Rais", "Rais Kellich", "Rais Korfo"],
            ["Rais Hadj Mubarek", "El Hadj Slimane"]),
}

# Air Forces: TAG -> (fighters_count, strike_bomber_count)
AIR_FORCES = {
    "YUG": (120, 80),
    "SOV": (650, 380),
    "ENG": (260, 180),
    "FRA": (240, 160),
    "GER": (260, 180),
    "DDR": (110, 60),
    "ITA": (180, 110),
    "SPR": (120, 60),
    "TUR": (220, 120),
    "GRE": (180, 80),
    "BUL": (100, 60),
    "ROM": (110, 60),
    "POL": (180, 90),
    "CZE": (140, 80),
    "HUN": (80, 40),
    "SWE": (160, 60),
    "NOR": (70, 30),
    "FIN": (60, 20),
    "HOL": (110, 40),
    "BEL": (90, 30),
    "SWI": (90, 30),
    "AUS": (30, 15),
    "IRQ": (240, 160),
    "PER": (140, 90),
    "ISR": (280, 160),
    "SYR": (180, 100),
    "EGY": (200, 100),
    "SAU": (150, 80),
    "LBA": (120, 60),
    "ALG": (100, 50),
}

def scan_states():
    """Return owner -> list of (naval_base_level, prov_id) and owner -> list of (air_base_level, state_id)."""
    naval_bases = {}
    air_bases = {}
    any_state = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
        m_id = re.search(r"\bid\s*=\s*(\d+)", txt)
        m_own = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt)
        if not m_id or not m_own:
            continue
        sid = int(m_id.group(1))
        own = m_own.group(1)
        any_state.setdefault(own, []).append(sid)

        m_ab = re.search(r"\bair_base\s*=\s*(\d+)", txt)
        if m_ab and int(m_ab.group(1)) > 0:
            air_bases.setdefault(own, []).append((int(m_ab.group(1)), sid))

        for m_nb in re.finditer(r"(\d+)\s*=\s*\{\s*naval_base\s*=\s*(\d+)", txt):
            prov = int(m_nb.group(1))
            lvl = int(m_nb.group(2))
            if lvl > 0:
                naval_bases.setdefault(own, []).append((lvl, prov))

    for k in naval_bases:
        naval_bases[k].sort(reverse=True)
    for k in air_bases:
        air_bases[k].sort(reverse=True)
    return naval_bases, air_bases, any_state

def find_country_file(tag):
    matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag} - *.txt"))
    if not matches:
        matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag}*.txt"))
    return matches[0] if matches else None

def upsert_block(filepath, block_body):
    txt = open(filepath, "r", encoding="utf-8").read()
    pattern = re.compile(
        r"\n?" + re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END) + r"\n?",
        re.S,
    )
    txt = pattern.sub("\n", txt).rstrip()
    block = f"\n\n{MARKER_START}\n{block_body.strip()}\n{MARKER_END}\n"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(txt + block)

def write_naval_oobs(tag, fleet_name, counts, cl_names, dd_names, ss_names, base_prov):
    n_cl, n_dd, n_ss = counts

    def build_ships(is_mtg):
        lines = ["units = {", "\tfleet = {", f'\t\tname = "{fleet_name}"', f"\t\tnaval_base = {base_prov}", "\t\ttask_force = {", f'\t\t\tname = "{fleet_name}"', f"\t\t\tlocation = {base_prov}"]
        for i in range(n_cl):
            sname = cl_names[i] if i < len(cl_names) else f"{tag} Cruiser {i+1}"
            if is_mtg:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = light_cruiser equipment = {{ ship_hull_cruiser_1 = {{ amount = 1 owner = {tag} version_name = "1990 Guided Missile Cruiser" }} }} }}')
            else:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = light_cruiser equipment = {{ light_cruiser_1 = {{ amount = 1 owner = {tag} }} }} }}')
        for i in range(n_dd):
            sname = dd_names[i] if i < len(dd_names) else f"{tag} Frigate {i+1}"
            if is_mtg:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = destroyer equipment = {{ ship_hull_light_1 = {{ amount = 1 owner = {tag} version_name = "1990 Frigate Class" }} }} }}')
            else:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = destroyer equipment = {{ destroyer_1 = {{ amount = 1 owner = {tag} }} }} }}')
        for i in range(n_ss):
            sname = ss_names[i] if i < len(ss_names) else f"{tag} Sub {i+1}"
            if is_mtg:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = submarine equipment = {{ ship_hull_submarine_1 = {{ amount = 1 owner = {tag} version_name = "1990 Attack Submarine" }} }} }}')
            else:
                lines.append(f'\t\t\tship = {{ name = "{sname}" definition = submarine equipment = {{ submarine_1 = {{ amount = 1 owner = {tag} }} }} }}')
        lines.extend(["\t\t}", "\t}", "}"])
        return "\n".join(lines) + "\n"

    with open(os.path.join(UNITS_DIR, f"{tag}_1990_naval_mtg.txt"), "w", encoding="utf-8") as f:
        f.write(build_ships(True))
    with open(os.path.join(UNITS_DIR, f"{tag}_1990_naval_legacy.txt"), "w", encoding="utf-8") as f:
        f.write(build_ships(False))

def write_air_oobs(tag, fighters, bombers, air_states):
    # Split across up to 2 airbases if large
    s1 = air_states[0]
    s2 = air_states[1] if len(air_states) > 1 and (fighters + bombers) >= 200 else s1

    def build_air(is_bba):
        lines = ["air_wings = {"]
        if s1 == s2:
            lines.append(f"\t{s1} = {{")
            if is_bba:
                lines.append(f'\t\tsmall_plane_airframe_0 = {{ owner = "{tag}" amount = {fighters} version_name = "1990 Multirole Fighter" }}')
                lines.append(f'\t\tmedium_plane_airframe_0 = {{ owner = "{tag}" amount = {bombers} version_name = "1990 Strike Aircraft" }}')
            else:
                lines.append(f'\t\tfighter_equipment_0 = {{ owner = "{tag}" amount = {fighters} }}')
                lines.append(f'\t\ttac_bomber_equipment_0 = {{ owner = "{tag}" amount = {bombers} }}')
            lines.append("\t}")
        else:
            f1 = fighters // 2
            f2 = fighters - f1
            b1 = bombers // 2
            b2 = bombers - b1
            for sid, fc, bc in ((s1, f1, b1), (s2, f2, b2)):
                lines.append(f"\t{sid} = {{")
                if is_bba:
                    lines.append(f'\t\tsmall_plane_airframe_0 = {{ owner = "{tag}" amount = {fc} version_name = "1990 Multirole Fighter" }}')
                    lines.append(f'\t\tmedium_plane_airframe_0 = {{ owner = "{tag}" amount = {bc} version_name = "1990 Strike Aircraft" }}')
                else:
                    lines.append(f'\t\tfighter_equipment_0 = {{ owner = "{tag}" amount = {fc} }}')
                    lines.append(f'\t\ttac_bomber_equipment_0 = {{ owner = "{tag}" amount = {bc} }}')
                lines.append("\t}")
        lines.append("}")
        return "\n".join(lines) + "\n"

    with open(os.path.join(UNITS_DIR, f"{tag}_1990_air_bba.txt"), "w", encoding="utf-8") as f:
        f.write(build_air(True))
    with open(os.path.join(UNITS_DIR, f"{tag}_1990_air_legacy.txt"), "w", encoding="utf-8") as f:
        f.write(build_air(False))

def build_country_block(tag, has_navy, has_air):
    parts = []
    if has_navy:
        parts.append(f"""if = {{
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
\tset_naval_oob = "{tag}_1990_naval_mtg"
}}
else = {{
\tset_technology = {{
\t\tearly_destroyer = 1
\t\tearly_light_cruiser = 1
\t\tearly_submarine = 1
\t}}
\tset_naval_oob = "{tag}_1990_naval_legacy"
}}""")
    if has_air:
        parts.append(f"""if = {{
\tlimit = {{ has_dlc = "By Blood Alone" }}
\tset_technology = {{
\t\tiw_small_airframe = 1
\t\tiw_medium_airframe = 1
\t\taa_lmg = 1
\t\tengines_1 = 1
\t\tearly_bombs = 1
\t}}
\tcreate_equipment_variant = {{
\t\tname = "1990 Multirole Fighter"
\t\ttype = small_plane_airframe_0
\t\tmodules = {{
\t\t\tfixed_main_weapon_slot = light_mg_2x
\t\t\tengine_type_slot = engine_1_1x
\t\t}}
\t}}
\tcreate_equipment_variant = {{
\t\tname = "1990 Strike Aircraft"
\t\ttype = medium_plane_airframe_0
\t\tmodules = {{
\t\t\tfixed_main_weapon_slot = medium_bomb_bay
\t\t\tengine_type_slot = engine_1_2x
\t\t}}
\t}}
\tset_air_oob = "{tag}_1990_air_bba"
}}
else = {{
\tset_technology = {{
\t\tearly_fighter = 1
\t\tearly_bomber = 1
\t}}
\tset_air_oob = "{tag}_1990_air_legacy"
}}""")
    return "\n".join(parts)

def main():
    naval_bases, air_bases, any_state = scan_states()
    os.makedirs(UNITS_DIR, exist_ok=True)

    all_tags = sorted(set(NAVAL_FORCES.keys()) | set(AIR_FORCES.keys()))
    navy_count, air_count, total_ships, total_planes = 0, 0, 0, 0

    for tag in all_tags:
        cfp = find_country_file(tag)
        if not cfp:
            print(f"WARN: no country file for {tag}")
            continue
        has_navy = False
        has_air = False

        if tag in NAVAL_FORCES and naval_bases.get(tag):
            fleet_name, counts, cl_n, dd_n, ss_n = NAVAL_FORCES[tag]
            base_prov = naval_bases[tag][0][1]
            write_naval_oobs(tag, fleet_name, counts, cl_n, dd_n, ss_n, base_prov)
            has_navy = True
            navy_count += 1
            total_ships += sum(counts)

        if tag in AIR_FORCES and air_bases.get(tag):
            fc, bc = AIR_FORCES[tag]
            astates = [s for _, s in air_bases[tag]]
            write_air_oobs(tag, fc, bc, astates)
            has_air = True
            air_count += 1
            total_planes += fc + bc

        if has_navy or has_air:
            upsert_block(cfp, build_country_block(tag, has_navy, has_air))

    print(f"Generated 1990 Navies for {navy_count} nations ({total_ships} warships, MtG + Legacy) and Air Forces for {air_count} nations ({total_planes} aircraft, BBA + Legacy).")

if __name__ == "__main__":
    main()
