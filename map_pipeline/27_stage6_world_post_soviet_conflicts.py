#!/usr/bin/env python3
"""
STAGE 6: World & Post-Soviet Geopolitics (1990-1999)
Extends existing events/YGwar_continental_events.txt (which already handles
1990 German Reunification, 1990-1991 Gulf War, 1991 Warsaw Pact & USSR Dissolution,
and 1993 Velvet Divorce of Czechoslovakia) by adding:
 1. August 1991 Coup (GKChP) in SOV — historical failure or player alt-history hold
 2. Five dynamic post-Soviet conflict breakaway tags (created ONLY by event, not at 1990 start):
    - PMR (Transnistria, state 753-Bender, March 1992 war with MOL)
    - NGK (Nagorno-Karabakh, state 254-Ganja sector, Feb 1992 war with AZR + ARM alliance)
    - SOS (South Ossetia, state 491-Shida_Kartli, Jan 1992 conflict with GEO)
    - ABK (Abkhazia, state 490-Abkhazia, Aug 1992 war with GEO)
    - CHE (Chechen Republic of Ichkeria, state 1036-Chechnya, Dec 1994 First Chechen War + 1996 Khasavyurt)
All 5 tags get valid country_tags, common/countries, colors.txt entries, 32-bit TGA flags
(base/medium/small), history/countries, historical leaders (with unified 2D portraits),
and trilingual EN/RU/UK localisation.
"""
import os
import re
from PIL import Image, ImageDraw

MOD = "/home/antigravity/repos/YGwar"

NEW_TAGS = [
    ("PMR", "Transnistria", "Придністров’я", "Приднестровье", 753, (148, 52, 56), "communism", "leninism", "Igor Smirnov", "Ігор Смірнов", "Игорь Смирнов"),
    ("NGK", "Nagorno-Karabakh", "Нагірний Карабах", "Нагорный Карабах", 254, (192, 112, 58), "neutrality", "despotism", "Robert Kocharyan", "Роберт Кочарян", "Роберт Кочарян"),
    ("ABK", "Abkhazia", "Абхазія", "Абхазия", 490, (56, 128, 86), "neutrality", "despotism", "Vladislav Ardzinba", "Владислав Ардзінба", "Владислав Ардзинба"),
    ("SOS", "South Ossetia", "Південна Осетія", "Южная Осетия", 491, (186, 152, 62), "neutrality", "despotism", "Ludwig Chibirov", "Людвіг Чібіров", "Людвиг Чибиров"),
    ("CHE", "Chechnya (Ichkeria)", "Чеченська Республіка Ічкерія", "Чеченская Республика Ичкерия", 1036, (38, 108, 64), "neutrality", "despotism", "Dzhokhar Dudayev", "Джохар Дудаєв", "Джохар Дудаев"),
]

def draw_flag(tag, size=(82, 52)):
    w, h = size
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    if tag == "PMR":
        d.rectangle([0, 0, w, h], fill=(196, 26, 36, 255))
        d.rectangle([0, int(h * 0.38), w, int(h * 0.62)], fill=(22, 134, 58, 255))
    elif tag == "NGK":
        d.rectangle([0, 0, w, h // 3], fill=(208, 24, 34, 255))
        d.rectangle([0, h // 3, w, 2 * h // 3], fill=(18, 56, 154, 255))
        d.rectangle([0, 2 * h // 3, w, h], fill=(232, 146, 24, 255))
        d.polygon([(w, 0), (int(w * 0.68), h // 2), (w, h)], fill=(242, 242, 242, 255))
    elif tag == "ABK":
        for i in range(7):
            y0, y1 = int(i * h / 7), int((i + 1) * h / 7)
            col = (24, 128, 56, 255) if i % 2 == 0 else (242, 242, 242, 255)
            d.rectangle([0, y0, w, y1], fill=col)
        d.rectangle([0, 0, int(w * 0.42), int(h * 0.48)], fill=(196, 24, 34, 255))
    elif tag == "SOS":
        d.rectangle([0, 0, w, h // 3], fill=(242, 242, 242, 255))
        d.rectangle([0, h // 3, w, 2 * h // 3], fill=(204, 26, 34, 255))
        d.rectangle([0, 2 * h // 3, w, h], fill=(240, 198, 24, 255))
    elif tag == "CHE":
        d.rectangle([0, 0, w, h], fill=(20, 118, 58, 255))
        d.rectangle([0, int(h * 0.64), w, int(h * 0.72)], fill=(242, 242, 242, 255))
        d.rectangle([0, int(h * 0.72), w, int(h * 0.84)], fill=(196, 24, 34, 255))
        d.rectangle([0, int(h * 0.84), w, int(h * 0.90)], fill=(242, 242, 242, 255))
    return im

def register_new_tags():
    # 1. common/country_tags/YGwar_post_soviet_tags.txt
    tag_lines = ["# YGwar Stage 6 — Dynamic Post-Soviet Conflict Entities"]
    for tag, en, *_ in NEW_TAGS:
        tag_lines.append(f'{tag} = "countries/{tag} - {en}.txt"')
    with open(os.path.join(MOD, "common/country_tags/YGwar_post_soviet_tags.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(tag_lines) + "\n")

    # 2. common/countries/<TAG> - <Name>.txt & colors.txt
    col_path = os.path.join(MOD, "common/countries/colors.txt")
    col_txt = open(col_path, encoding="utf-8").read()
    m1 = "# --- YGWAR_POST_SOVIET_COLORS_START ---"
    m2 = "# --- YGWAR_POST_SOVIET_COLORS_END ---"
    col_txt = re.sub(r"\n?" + re.escape(m1) + r".*?" + re.escape(m2) + r"\n?", "\n", col_txt, flags=re.S).rstrip()
    col_add = [m1]

    char_lines = ["characters = {"]

    for tag, en, uk, ru, cap, rgb, party, sub_ideo, ldr_en, ldr_uk, ldr_ru in NEW_TAGS:
        # Country definition
        with open(os.path.join(MOD, f"common/countries/{tag} - {en}.txt"), "w", encoding="utf-8") as f:
            f.write(f"""graphical_culture = eastern_european_gfx
graphical_culture_2d = eastern_european_2d
color = {{ {rgb[0]} {rgb[1]} {rgb[2]} }}
""")
        col_add.append(f"{tag} = {{ color = rgb {{ {rgb[0]} {rgb[1]} {rgb[2]} }} color_ui = rgb {{ {rgb[0]} {rgb[1]} {rgb[2]} }} }}")

        # Flags (32-bit uncompressed TGA in root, medium, small)
        for sub, sz in (("", (82, 52)), ("medium", (41, 26)), ("small", (10, 7))):
            d = os.path.join(MOD, "gfx/flags", sub) if sub else os.path.join(MOD, "gfx/flags")
            os.makedirs(d, exist_ok=True)
            fl = draw_flag(tag, sz)
            for sfx in ("", "_democratic", "_communism", "_fascism", "_neutrality"):
                fl.save(os.path.join(d, f"{tag}{sfx}.tga"))

        # Character leader (uses unified 2D signature regional portrait)
        cid = f"{tag}_leader_1991"
        char_lines.append(f"""\t{cid} = {{
\t\tname = {cid}
\t\tportraits = {{
\t\t\tcivilian = {{ large = "GFX_portrait_ygwar_gen_eastern_army" }}
\t\t\tarmy = {{ large = "GFX_portrait_ygwar_gen_eastern_army" }}
\t\t}}
\t\tcountry_leader = {{
\t\t\tideology = {sub_ideo}
\t\t\texpire = "2020.1.1"
\t\t\tid = -1
\t\t}}
\t}}""")

        # History country file
        with open(os.path.join(MOD, f"history/countries/{tag} - {en}.txt"), "w", encoding="utf-8") as f:
            f.write(f"""capital = {cap}
set_research_slots = 2
set_stability = 0.55
set_war_support = 0.70

set_politics = {{
\truling_party = {party}
\tlast_election = "1990.1.1"
\telection_frequency = 48
\telections_allowed = no
}}
set_popularities = {{
\tdemocratic = 15
\tcommunism = 35
\tneutrality = 45
\tfascism = 5
}}
set_technology = {{
\tinfantry_weapons = 1
\tinfantry_weapons1 = 1
\ttech_support = 1
\tgw_artillery = 1
\tygwar_inf_1990 = 1
\tygwar_arty_1990 = 1
\tygwar_ind_1990 = 1
}}
recruit_character = {cid}
""")

    col_add.append(m2)
    with open(col_path, "w", encoding="utf-8") as f:
        f.write(col_txt + "\n\n" + "\n".join(col_add) + "\n")

    char_lines.append("}")
    with open(os.path.join(MOD, "common/characters/YGwar_post_soviet_leaders.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(char_lines) + "\n")

POST_SOVIET_EVENTS = """
# --- YGWAR_STAGE6_POST_SOVIET_START ---
#########################################################
# 8. AUGUST 19, 1991 — THE AUGUST COUP (GKChP) IN MOSCOW
#########################################################
country_event = {
\tid = YGwarGeo.17
\ttitle = YGwarGeo.17.t
\tdesc = YGwarGeo.17.d
\tpicture = GFX_news_event_ygwar_kremlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = SOV
\t\tdate > 1991.8.18
\t\tNOT = { has_global_flag = ygwar_ussr_dissolved }
\t}
\tmean_time_to_happen = { days = 2 }

\t# Historical: Coup collapses after 3 days -> fatal blow to USSR
\toption = {
\t\tname = YGwarGeo.17.a
\t\tai_chance = { factor = 90 }
\t\tadd_stability = -0.20
\t\tadd_political_power = -150
\t\tset_global_flag = ygwar_august_coup_failed
\t\tnews_event = { id = YGwarGeo.18 days = 1 }
\t}

\t# Alt-history: GKChP seizes full control of Moscow
\toption = {
\t\tname = YGwarGeo.17.b
\t\tai_chance = { factor = 10 }
\t\tadd_stability = -0.15
\t\tadd_war_support = 0.15
\t\tset_country_flag = ygwar_gkchp_succeeded
\t\tnews_event = { id = YGwarGeo.18 days = 1 }
\t}
}

news_event = {
\tid = YGwarGeo.18
\ttitle = YGwarGeo.18.t
\tdesc = YGwarGeo.18.d
\tpicture = GFX_news_event_ygwar_kremlin
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarGeo.18.a }
}

#########################################################
# 9. MARCH 1992 — TRANSNISTRIA SECESSION & WAR (STATE 753)
#########################################################
country_event = {
\tid = YGwarGeo.19
\ttitle = YGwarGeo.19.t
\tdesc = YGwarGeo.19.d
\tpicture = GFX_news_event_ygwar_kremlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = MOL
\t\tdate > 1992.3.1
\t\towns_state = 753
\t\tNOT = { country_exists = PMR }
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Transnistria breaks away along the Dniester -> conflict erupts
\toption = {
\t\tname = YGwarGeo.19.a
\t\tai_chance = { factor = 90 }
\t\t753 = { add_core_of = PMR }
\t\tPMR = {
\t\t\ttransfer_state = 753
\t\t\tset_capital = { state = 753 }
\t\t\tdivision_template = { name = "Гвардія ПМР" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } } }
\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 4500 producer = PMR }
\t\t\t753 = {
\t\t\t\tcreate_unit = { division = "name = \\"1-ша гвардійська бригада ПМР\\" division_template = \\"Гвардія ПМР\\" start_experience_factor = 0.35 start_equipment_factor = 1.0" owner = PMR }
\t\t\t\tcreate_unit = { division = "name = \\"2-га бригада ПМР\\" division_template = \\"Гвардія ПМР\\" start_experience_factor = 0.30 start_equipment_factor = 1.0" owner = PMR }
\t\t\t}
\t\t}
\t\tdeclare_war_on = { target = PMR type = annex_everything }
\t\tnews_event = { id = YGwarGeo.20 days = 1 }
\t}

\t# Alt-history: Grant Transnistria broad autonomy without war
\toption = {
\t\tname = YGwarGeo.19.b
\t\tai_chance = { factor = 10 }
\t\t753 = { add_core_of = PMR }
\t\tPMR = { transfer_state = 753 set_capital = { state = 753 } }
\t\tpuppet = PMR
\t\tadd_stability = -0.04
\t}
}

news_event = {
\tid = YGwarGeo.20
\ttitle = YGwarGeo.20.t
\tdesc = YGwarGeo.20.d
\tpicture = GFX_news_event_ygwar_kremlin
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarGeo.20.a }
}

#########################################################
# 10. FEBRUARY 1992 — FIRST NAGORNO-KARABAKH WAR (STATE 254)
#########################################################
country_event = {
\tid = YGwarGeo.21
\ttitle = YGwarGeo.21.t
\tdesc = YGwarGeo.21.d
\tpicture = GFX_news_event_ygwar_balkans
\tfire_only_once = yes
\ttrigger = {
\t\ttag = AZR
\t\tdate > 1992.2.15
\t\towns_state = 254
\t\tcountry_exists = ARM
\t\tNOT = { country_exists = NGK }
\t}
\tmean_time_to_happen = { days = 4 }

\toption = {
\t\tname = YGwarGeo.21.a
\t\tai_chance = { factor = 92 }
\t\t254 = { add_core_of = NGK }
\t\tNGK = {
\t\t\ttransfer_state = 254
\t\t\tset_capital = { state = 254 }
\t\t\tdivision_template = { name = "Армія оборони Карабаху" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } } }
\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 5000 producer = NGK }
\t\t\t254 = {
\t\t\t\tcreate_unit = { division = "name = \\"1-ша дивізія Арцаху\\" division_template = \\"Армія оборони Карабаху\\" start_experience_factor = 0.40 start_equipment_factor = 1.0" owner = NGK }
\t\t\t\tcreate_unit = { division = "name = \\"2-га дивізія Арцаху\\" division_template = \\"Армія оборони Карабаху\\" start_experience_factor = 0.35 start_equipment_factor = 1.0" owner = NGK }
\t\t\t}
\t\t}
\t\tdeclare_war_on = { target = NGK type = annex_everything }
\t\tARM = { declare_war_on = { target = AZR type = annex_everything } }
\t\tnews_event = { id = YGwarGeo.22 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.21.b
\t\tai_chance = { factor = 8 }
\t\tadd_stability = -0.06
\t\tadd_political_power = -80
\t}
}

news_event = {
\tid = YGwarGeo.22
\ttitle = YGwarGeo.22.t
\tdesc = YGwarGeo.22.d
\tpicture = GFX_news_event_ygwar_balkans
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarGeo.22.a }
}

#########################################################
# 11. 1992 — SOUTH OSSETIA (491) & ABKHAZIA (490) IN GEORGIA
#########################################################
country_event = {
\tid = YGwarGeo.23
\ttitle = YGwarGeo.23.t
\tdesc = YGwarGeo.23.d
\tpicture = GFX_news_event_ygwar_kremlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = GEO
\t\tdate > 1992.1.20
\t\towns_state = 491
\t\tNOT = { country_exists = SOS }
\t}
\tmean_time_to_happen = { days = 4 }

\toption = {
\t\tname = YGwarGeo.23.a
\t\tai_chance = { factor = 90 }
\t\t491 = { add_core_of = SOS }
\t\tSOS = {
\t\t\ttransfer_state = 491
\t\t\tset_capital = { state = 491 }
\t\t\tdivision_template = { name = "Гвардія Південної Осетії" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } } }
\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = SOS }
\t\t\t491 = { create_unit = { division = "name = \\"Цхінвальський загін\\" division_template = \\"Гвардія Південної Осетії\\" start_experience_factor = 0.30 start_equipment_factor = 1.0" owner = SOS } }
\t\t}
\t\tdeclare_war_on = { target = SOS type = annex_everything }
\t}
\toption = {
\t\tname = YGwarGeo.23.b
\t\tai_chance = { factor = 10 }
\t\tadd_political_power = -75
\t\tadd_stability = 0.04
\t}
}

country_event = {
\tid = YGwarGeo.24
\ttitle = YGwarGeo.24.t
\tdesc = YGwarGeo.24.d
\tpicture = GFX_news_event_ygwar_adriatic
\tfire_only_once = yes
\ttrigger = {
\t\ttag = GEO
\t\tdate > 1992.8.14
\t\towns_state = 490
\t\tNOT = { country_exists = ABK }
\t}
\tmean_time_to_happen = { days = 3 }

\toption = {
\t\tname = YGwarGeo.24.a
\t\tai_chance = { factor = 90 }
\t\t490 = { add_core_of = ABK }
\t\tABK = {
\t\t\ttransfer_state = 490
\t\t\tset_capital = { state = 490 }
\t\t\tdivision_template = { name = "Гвардія Абхазії" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } } }
\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 4500 producer = ABK }
\t\t\t490 = {
\t\t\t\tcreate_unit = { division = "name = \\"Сухумська бригада\\" division_template = \\"Гвардія Абхазії\\" start_experience_factor = 0.35 start_equipment_factor = 1.0" owner = ABK }
\t\t\t\tcreate_unit = { division = "name = \\"Гудаутський полк\\" division_template = \\"Гвардія Абхазії\\" start_experience_factor = 0.30 start_equipment_factor = 1.0" owner = ABK }
\t\t\t}
\t\t}
\t\tdeclare_war_on = { target = ABK type = annex_everything }
\t\tnews_event = { id = YGwarGeo.25 days = 1 }
\t}
\toption = {
\t\tname = YGwarGeo.24.b
\t\tai_chance = { factor = 10 }
\t\t490 = { add_core_of = ABK }
\t\tABK = { transfer_state = 490 set_capital = { state = 490 } }
\t\tpuppet = ABK
\t\tadd_stability = -0.05
\t}
}

news_event = {
\tid = YGwarGeo.25
\ttitle = YGwarGeo.25.t
\tdesc = YGwarGeo.25.d
\tpicture = GFX_news_event_ygwar_adriatic
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarGeo.25.a }
}

#########################################################
# 12. DECEMBER 1994 — FIRST CHECHEN WAR (STATE 1036)
#########################################################
country_event = {
\tid = YGwarGeo.26
\ttitle = YGwarGeo.26.t
\tdesc = YGwarGeo.26.d
\tpicture = GFX_news_event_ygwar_kremlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = SOV
\t\thas_global_flag = ygwar_ussr_dissolved
\t\tdate > 1994.12.10
\t\towns_state = 1036
\t\tNOT = { country_exists = CHE }
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Chechnya (Ichkeria) breaks away -> First Chechen War
\toption = {
\t\tname = YGwarGeo.26.a
\t\tai_chance = { factor = 90 }
\t\t1036 = { add_core_of = CHE }
\t\tCHE = {
\t\t\ttransfer_state = 1036
\t\t\tset_capital = { state = 1036 }
\t\t\tdivision_template = { name = "Гвардія Ічкерії" regiments = { infantry = { x = 0 y = 0 } infantry = { x = 0 y = 1 } infantry = { x = 0 y = 2 } infantry = { x = 1 y = 0 } } }
\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 6000 producer = CHE }
\t\t\t1036 = {
\t\t\t\tcreate_unit = { division = "name = \\"Грозненський гарнізон\\" division_template = \\"Гвардія Ічкерії\\" start_experience_factor = 0.45 start_equipment_factor = 1.0" owner = CHE }
\t\t\t\tcreate_unit = { division = "name = \\"Аргунський полк\\" division_template = \\"Гвардія Ічкерії\\" start_experience_factor = 0.40 start_equipment_factor = 1.0" owner = CHE }
\t\t\t\tcreate_unit = { division = "name = \\"Веденський загін\\" division_template = \\"Гвардія Ічкерії\\" start_experience_factor = 0.40 start_equipment_factor = 1.0" owner = CHE }
\t\t\t}
\t\t}
\t\tdeclare_war_on = { target = CHE type = annex_everything }
\t\tnews_event = { id = YGwarGeo.27 days = 1 }
\t}

\t# Alt-history: Negotiate Tatarstan-style broad treaty with Grozny
\toption = {
\t\tname = YGwarGeo.26.b
\t\tai_chance = { factor = 10 }
\t\tadd_political_power = -120
\t\tadd_stability = 0.04
\t}
}

news_event = {
\tid = YGwarGeo.27
\ttitle = YGwarGeo.27.t
\tdesc = YGwarGeo.27.d
\tpicture = GFX_news_event_ygwar_kremlin
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarGeo.27.a }
}

# August 1996 — Khasavyurt Accord (Ceasefire in Chechnya)
country_event = {
\tid = YGwarGeo.28
\ttitle = YGwarGeo.28.t
\tdesc = YGwarGeo.28.d
\tpicture = GFX_news_event_ygwar_kremlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = SOV
\t\tdate > 1996.8.30
\t\thas_war_with = CHE
\t}
\tmean_time_to_happen = { days = 5 }

\toption = {
\t\tname = YGwarGeo.28.a
\t\tai_chance = { factor = 85 }
\t\twhite_peace = CHE
\t\tadd_stability = 0.06
\t}
\toption = {
\t\tname = YGwarGeo.28.b
\t\tai_chance = { factor = 15 }
\t\tadd_war_support = 0.06
\t\tadd_stability = -0.05
\t}
}
# --- YGWAR_STAGE6_POST_SOVIET_END ---
"""

def append_events():
    ev_path = os.path.join(MOD, "events/YGwar_continental_events.txt")
    txt = open(ev_path, encoding="utf-8").read()
    m1 = "# --- YGWAR_STAGE6_POST_SOVIET_START ---"
    m2 = "# --- YGWAR_STAGE6_POST_SOVIET_END ---"
    txt = re.sub(r"\n?" + re.escape(m1) + r".*?" + re.escape(m2) + r"\n?", "\n", txt, flags=re.S).rstrip()
    with open(ev_path, "w", encoding="utf-8") as f:
        f.write(txt + "\n" + POST_SOVIET_EVENTS.lstrip("\n"))

def write_loc():
    en_extra = []
    ru_extra = []
    uk_extra = []
    for tag, en, uk, ru, _, _, _, _, len_, luk, lru in NEW_TAGS:
        for sfx in ("", "_democratic", "_communism", "_fascism", "_neutrality", "_DEF", "_ADJ"):
            en_extra.append(f' {tag}{sfx}:0 "{en}"')
            ru_extra.append(f' {tag}{sfx}:0 "{ru}"')
            uk_extra.append(f' {tag}{sfx}:0 "{uk}"')
        en_extra.append(f' {tag}_leader_1991:0 "{len_}"')
        ru_extra.append(f' {tag}_leader_1991:0 "{lru}"')
        uk_extra.append(f' {tag}_leader_1991:0 "{luk}"')

    en_body = "l_english:\n" + "\n".join(en_extra) + """
 YGwarGeo.17.t:0 "The August Coup in Moscow (August 1991)"
 YGwarGeo.17.d:0 "Hardline Soviet officials forming the State Committee on the State of Emergency (GKChP) have placed Mikhail Gorbachev under house arrest and rolled tanks into Moscow."
 YGwarGeo.17.a:0 "The coup collapses as crowds rally around the White House."
 YGwarGeo.17.b:0 "The GKChP crushes resistance and seizes absolute power!"
 YGwarGeo.18.t:0 "Coup Attempt Rocks Moscow"
 YGwarGeo.18.d:0 "Armored vehicles fill central Moscow as the fate of the Soviet Union hangs in the balance."
 YGwarGeo.18.a:0 "The world watches the Kremlin."
 YGwarGeo.19.t:0 "The Transnistria Secession Crisis (March 1992)"
 YGwarGeo.19.d:0 "Pro-Russian authorities on the left bank of the Dniester have proclaimed the Pridnestrovian Moldavian Republic (PMR) backed by local garrisons."
 YGwarGeo.19.a:0 "Move Moldovan forces to restore control over Bender!"
 YGwarGeo.19.b:0 "Grant broad autonomy along the Dniester."
 YGwarGeo.20.t:0 "War Erupts in Transnistria"
 YGwarGeo.20.d:0 "Heavy fighting has broken out along the Dniester River between Moldova and breakaway Transnistria."
 YGwarGeo.20.a:0 "Another post-Soviet flashpoint ignites."
 YGwarGeo.21.t:0 "The Nagorno-Karabakh War (1992)"
 YGwarGeo.21.d:0 "Following the Soviet breakup, ethnic clashes in Nagorno-Karabakh have escalated into full-scale conventional war between Azerbaijan, Karabakh forces, and Armenia."
 YGwarGeo.21.a:0 "Defend territorial integrity in Karabakh!"
 YGwarGeo.21.b:0 "Seek OSCE Minsk mediation immediately."
 YGwarGeo.22.t:0 "Full-Scale War in Nagorno-Karabakh"
 YGwarGeo.22.d:0 "Armenian and Azerbaijani divisions clash across the Caucasus mountains over Nagorno-Karabakh."
 YGwarGeo.22.a:0 "The Caucasus is in flames."
 YGwarGeo.23.t:0 "South Ossetia Conflict (1992)"
 YGwarGeo.23.d:0 "Authorities in Tskhinvali have declared separation from Tbilisi, sparking clashes across Shida Kartli."
 YGwarGeo.23.a:0 "Deploy Georgian National Guard units!"
 YGwarGeo.23.b:0 "Freeze the conflict through negotiations."
 YGwarGeo.24.t:0 "War in Abkhazia (August 1992)"
 YGwarGeo.24.d:0 "Separatist forces in Sukhumi have broken with Tbilisi, plunging Georgia's Black Sea coast into bitter war."
 YGwarGeo.24.a:0 "Advance into Abkhazia to preserve Georgia!"
 YGwarGeo.24.b:0 "Accept Abkhaz autonomy to stop the bloodshed."
 YGwarGeo.25.t:0 "Conflict Engulfs Abkhazia"
 YGwarGeo.25.d:0 "Fierce battles rage along the Black Sea coast between Georgian and Abkhaz forces."
 YGwarGeo.25.a:0 "Turmoil deepens across Georgia."
 YGwarGeo.26.t:0 "The Chechen Crisis (December 1994)"
 YGwarGeo.26.d:0 "Dzhokhar Dudayev's Chechen Republic of Ichkeria refuses federal authority in Grozny. Russian armored columns mass on the Chechen border."
 YGwarGeo.26.a:0 "Order federal troops into Grozny!"
 YGwarGeo.26.b:0 "Sign a power-sharing autonomy treaty with Grozny."
 YGwarGeo.27.t:0 "First Chechen War Begins"
 YGwarGeo.27.d:0 "Russian mechanized columns have entered Chechnya, meeting fierce urban resistance in Grozny."
 YGwarGeo.27.a:0 "A brutal winter campaign begins."
 YGwarGeo.28.t:0 "The Khasavyurt Accord (August 1996)"
 YGwarGeo.28.d:0 "Following intense fighting in Grozny, Alexander Lebed negotiates the Khasavyurt ceasefire suspending the conflict in Chechnya."
 YGwarGeo.28.a:0 "Sign the Khasavyurt Accord."
 YGwarGeo.28.b:0 "Continue the military campaign!"
"""

    ru_body = "l_russian:\n" + "\n".join(ru_extra) + """
 YGwarGeo.17.t:0 "Августовский путч ГКЧП (август 1991)"
 YGwarGeo.17.d:0 "Члены ГКЧП отстранили Михаила Горбачёва и ввели бронетехнику в Москву ради сохранения СССР."
 YGwarGeo.17.a:0 "Путч проваливается под давлением сторонников Белого дома."
 YGwarGeo.17.b:0 "ГКЧП подавляет сопротивление и берёт всю власть!"
 YGwarGeo.18.t:0 "Попытка переворота в Москве"
 YGwarGeo.18.d:0 "Танки на улицах Москвы: судьба Советского Союза висит на волоске."
 YGwarGeo.18.a:0 "Весь мир следит за Кремлём."
 YGwarGeo.19.t:0 "Кризис в Приднестровье (март 1992)"
 YGwarGeo.19.d:0 "Власти левобережья Днестра провозгласили Приднестровскую Молдавскую Республику (ПМР)."
 YGwarGeo.19.a:0 "Направить силы Молдовы для возврата контроля над Бендерами!"
 YGwarGeo.19.b:0 "Предоставить Приднестровью широкую автономию."
 YGwarGeo.20.t:0 "Война в Приднестровье"
 YGwarGeo.20.d:0 "На берегах Днестра разгорелись бои между Молдовой и силами Приднестровья."
 YGwarGeo.20.a:0 "Ещё одна горячая точка на постсоветском пространстве."
 YGwarGeo.21.t:0 "Карабахская война (1992)"
 YGwarGeo.21.d:0 "После распада СССР конфликт в Нагорном Карабахе перерос в полномасштабную войну с участием Азербайджана, Карабаха и Армении."
 YGwarGeo.21.a:0 "Отстоять территориальную целостность в Карабахе!"
 YGwarGeo.21.b:0 "Немедленно обратиться к посредничеству ОБСЕ."
 YGwarGeo.22.t:0 "Полномасштабная война в Карабахе"
 YGwarGeo.22.d:0 "Армянские и азербайджанские части ведут ожесточённые бои в горах Кавказа."
 YGwarGeo.22.a:0 "Кавказ объят пламенем."
 YGwarGeo.23.t:0 "Конфликт в Южной Осетии (1992)"
 YGwarGeo.23.d:0 "Власти Цхинвали объявили об отделении от Тбилиси, в регионе вспыхнули столкновения."
 YGwarGeo.23.a:0 "Ввести Национальную гвардию Грузии!"
 YGwarGeo.23.b:0 "Заморозить конфликт переговорами."
 YGwarGeo.24.t:0 "Война в Абхазии (август 1992)"
 YGwarGeo.24.d:0 "Власти в Сухуми разорвали отношения с Тбилиси, черноморское побережье Грузии охвачено войной."
 YGwarGeo.24.a:0 "Ввести войска в Абхазию ради единства Грузии!"
 YGwarGeo.24.b:0 "Принять широкую автономию Абхазии."
 YGwarGeo.25.t:0 "Бои в Абхазии"
 YGwarGeo.25.d:0 "Вдоль черноморского побережья идут тяжёлые бои между грузинскими и абхазскими силами."
 YGwarGeo.25.a:0 "Кризис в Грузии углубляется."
 YGwarGeo.26.t:0 "Чеченский кризис (декабрь 1994)"
 YGwarGeo.26.d:0 "Чеченская Республика Ичкерия Джохара Дудаева не признаёт федеральную власть. На границе сосредоточены федеральные войска."
 YGwarGeo.26.a:0 "Ввести войска для восстановления порядка в Грозном!"
 YGwarGeo.26.b:0 "Подписать договор о широкой автономии с Грозным."
 YGwarGeo.27.t:0 "Началась Первая чеченская война"
 YGwarGeo.27.d:0 "Механизированные колонны вошли в Чечню, встретив ожесточённое сопротивление в Грозном."
 YGwarGeo.27.a:0 "Начинается тяжёлая зимняя кампания."
 YGwarGeo.28.t:0 "Хасавюртовские соглашения (август 1996)"
 YGwarGeo.28.d:0 "После ожесточённых боёв за Грозный Александр Лебедь договаривается о прекращении огня в Хасавюрте."
 YGwarGeo.28.a:0 "Подписать Хасавюртовские соглашения."
 YGwarGeo.28.b:0 "Продолжить военную операцию!"
"""

    uk_body = "l_ukrainian:\n" + "\n".join(uk_extra) + """
 YGwarGeo.17.t:0 "Серпневий путч ДКНС (серпень 1991)"
 YGwarGeo.17.d:0 "Члени ДКНС (ГКЧП) ізолювали Михайла Горбачова та ввели бронетехніку в Москву, намагаючись врятувати СРСР."
 YGwarGeo.17.a:0 "Путч зазнає краху під тиском захисників Білого дому."
 YGwarGeo.17.b:0 "ДКНС придушує опір і захоплює всю владу!"
 YGwarGeo.18.t:0 "Спроба перевороту в Москві"
 YGwarGeo.18.d:0 "Танки на вулицях Москви: доля Радянського Союзу вирішується просто зараз."
 YGwarGeo.18.a:0 "Весь світ стежить за Кремлем."
 YGwarGeo.19.t:0 "Відокремлення Придністров’я (березень 1992)"
 YGwarGeo.19.d:0 "Проросійські сили лівобережжя Дністра проголосили Придністровську Молдавську Республіку (ПМР)."
 YGwarGeo.19.a:0 "Направити сили Молдови на відновлення контролю над Бендерами!"
 YGwarGeo.19.b:0 "Надати Придністров’ю широку автономію."
 YGwarGeo.20.t:0 "Спалахнула війна в Придністров’ї"
 YGwarGeo.20.d:0 "На берегах Дністра розгорілися запеклі бої між Молдовою та Придністров’ям."
 YGwarGeo.20.a:0 "Ще одна гаряча точка пострадянського простору."
 YGwarGeo.21.t:0 "Війна за Нагірний Карабах (1992)"
 YGwarGeo.21.d:0 "Після розпаду СРСР конфлікт у Нагірному Карабасі переріс у повномасштабну війну Азербайджану, Карабаху та Вірменії."
 YGwarGeo.21.a:0 "Відстояти територіальну цілісність у Карабасі!"
 YGwarGeo.21.b:0 "Звернутися до посередництва ОБСЄ."
 YGwarGeo.22.t:0 "Повномасштабна війна в Карабасі"
 YGwarGeo.22.d:0 "Вірменські та азербайджанські війська ведуть важкі бої в горах Кавказу."
 YGwarGeo.22.a:0 "Кавказ охоплений полум’ям."
 YGwarGeo.23.t:0 "Конфлікт у Південній Осетії (1992)"
 YGwarGeo.23.d:0 "Влада в Цхінвалі оголосила вихід з-під контролю Тбілісі, у регіоні спалахнули бої."
 YGwarGeo.23.a:0 "Ввести Національну гвардію Грузії!"
 YGwarGeo.23.b:0 "Заморозити конфлікт шляхом переговорів."
 YGwarGeo.24.t:0 "Війна в Абхазії (серпень 1992)"
 YGwarGeo.24.d:0 "Сепаратистські сили в Сухумі розірвали зв’язки з Тбілісі — узбережжя Чорного моря охоплене війною."
 YGwarGeo.24.a:0 "Ввести війська в Абхазію заради єдності Грузії!"
 YGwarGeo.24.b:0 "Погодитися на автономію Абхазії."
 YGwarGeo.25.t:0 "Бої в Абхазії"
 YGwarGeo.25.d:0 "Уздовж чорноморського узбережжя тривають запеклі бої між грузинськими й абхазькими загонами."
 YGwarGeo.25.a:0 "Криза в Грузії поглиблюється."
 YGwarGeo.26.t:0 "Чеченський кризис (грудень 1994)"
 YGwarGeo.26.d:0 "Чеченська Республіка Ічкерія Джохара Дудаєва не визнає федеральної влади. Федеральні колони зосереджені на кордоні."
 YGwarGeo.26.a:0 "Ввести федеральні війська до Грозного!"
 YGwarGeo.26.b:0 "Підписати договір про широку автономію з Грозним."
 YGwarGeo.27.t:0 "Почалася Перша чеченська війна"
 YGwarGeo.27.d:0 "Механізовані колони увійшли в Чечню, зустрівши запеклий опір у Грозному."
 YGwarGeo.27.a:0 "Починається важка зимова кампанія."
 YGwarGeo.28.t:0 "Хасав’юртівські угоди (серпень 1996)"
 YGwarGeo.28.d:0 "Після боїв у Грозному Олександр Лебедь підписує Хасав’юртівське перемир’я."
 YGwarGeo.28.a:0 "Підписати Хасав’юртівські угоди."
 YGwarGeo.28.b:0 "Продовжити військову кампанію!"
"""
    for lang, body in (("english", en_body), ("russian", ru_body), ("ukrainian", uk_body)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_post_soviet_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write(body)

def main():
    register_new_tags()
    append_events()
    write_loc()
    print("Stage 6 complete: Added August 1991 Coup + 5 dynamic post-Soviet conflict entities (PMR/753, NGK/254, ABK/490, SOS/491, CHE/1036) with TGA flags, leaders, armies, events & EN/RU/UK loc.")

if __name__ == "__main__":
    main()
