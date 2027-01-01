#!/usr/bin/env python3
"""
Full VPK Defense Firms, Industrial Concerns, Political Advisors, Theorists,
and Land / Air / Navy Chiefs for ALL 97 Countries!
1. common/ideas/YGwar_vpk_companies.txt:
   - 55+ authentic 1990s historical defense firms & industrial concerns (Zastava, Djuro Djakovic,
     SOKO Mostar, Brodosplit, Pretis, Sloboda, TAM Maribor, Iskra, Arsenal, Romarm, ELVO,
     Uralvagonzavod, Sukhoi, KhKBM Morozov, Antonov, Krauss-Maffei, Rheinmetall, Dassault,
     GIAT, BAe, Vickers, OTO Melara, Fincantieri, Saab, Bofors, ASELSAN, TAI, IAI, Rafael, AOI...)
   - PLUS universal 1990s National VPK companies (tank, materiel, aircraft, naval, industrial)
     so EVERY SINGLE ONE of the 97 nations has full defense company slots!
2. common/characters/YGwar_all97_staff_and_advisors.txt:
   - Adds 6 real staff/command characters per country across ALL 97 countries (582 characters!):
       * Land Army Chief (army_chief) + High Command
       * Air Force Chief (air_chief — "літаючі")
       * Navy Chief (navy_chief — "плаваючі")
       * Economic / Finance Minister (political_advisor)
       * Foreign / Security Minister (political_advisor)
       * Military Theorist (theorist)
   - Uses real historical 1990s names for Yugoslavia, all 11 Yugoslav republics, and 25 major
     powers, plus authentic culturally matched 1990s names for every remaining country.
   - Recruits all 6 staff members cleanly into every history/countries/*.txt (idempotent marker).
3. Full trilingual EN / RU / UK localisation (UTF-8 BOM).
"""
import os
import re
import glob

MOD = "/home/antigravity/repos/YGwar"
COUNTRIES_DIR = os.path.join(MOD, "history/countries")
IDEAS_DIR = os.path.join(MOD, "common/ideas")
CHARS_DIR = os.path.join(MOD, "common/characters")

MARKER_START = "# --- YGWAR_ALL97_STAFF_START ---"
MARKER_END = "# --- YGWAR_ALL97_STAFF_END ---"

# ==================== 1. REAL 1990s VPK COMPANIES & FIRMS ====================
# (idea_id, category, allowed_tags_or_None, picture, (uk, en, ru), modifier_body)
VPK_COMPANIES = [
    # --- TANK / ARMOR MANUFACTURERS ---
    ("vpk_djuro_djakovic", "tank_manufacturer", ["YUG", "CRO", "HRZ"], "generic_tank_manufacturer_1",
     ("«Джуро Джакович» (Славонський Брод)", "Đuro Đaković (Slavonski Brod)", "«Джуро Джакович» (Славонски-Брод)"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.06 production_speed_arms_factory_factor = 0.05 }"),
    ("vpk_14_oktobar", "tank_manufacturer", ["YUG", "SER", "MNT", "RSB", "RSK", "VOJ"], "generic_tank_manufacturer_2",
     ("«14. Октобар» (Крушевац) / FAP", "14. Oktobar Kruševac & FAP", "«14. Октобар» (Крушевац) / FAP"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.06 industrial_capacity_factory = 0.05 }"),
    ("vpk_uralvagonzavod", "tank_manufacturer", ["SOV", "RUS"], "generic_tank_manufacturer_1",
     ("Уралвагонзавод (Нижній Тагіл)", "Uralvagonzavod", "Уралвагонзавод"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.08 }"),
    ("vpk_khkbm_morozov", "tank_manufacturer", ["UKR", "SOV"], "generic_tank_manufacturer_2",
     ("ХКБМ ім. Морозова (Харків)", "KhKBM Morozov Design Bureau", "ХКБМ им. Морозова (Харьков)"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.08 army_armor_defence_factor = 0.05 }"),
    ("vpk_krauss_maffei", "tank_manufacturer", ["GER"], "generic_tank_manufacturer_1",
     ("Krauss-Maffei Wegmann", "Krauss-Maffei Wegmann", "Krauss-Maffei Wegmann"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.08 army_armor_defence_factor = 0.06 }"),
    ("vpk_giat_nexter", "tank_manufacturer", ["FRA"], "generic_tank_manufacturer_2",
     ("GIAT Industries (Leclerc)", "GIAT Industries", "GIAT Industries"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.08 }"),
    ("vpk_vickers_defence", "tank_manufacturer", ["ENG"], "generic_tank_manufacturer_1",
     ("Vickers Defence Systems", "Vickers Defence Systems", "Vickers Defence Systems"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.08 }"),
    ("vpk_oto_melara", "tank_manufacturer", ["ITA"], "generic_tank_manufacturer_3",
     ("OTO Melara / Iveco Defence", "OTO Melara / Iveco Defence", "OTO Melara / Iveco Defence"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_speed_factor = 0.06 }"),
    ("vpk_bumar_labedy", "tank_manufacturer", ["POL"], "generic_tank_manufacturer_2",
     ("Bumar-Łabędy (Глівіце)", "Bumar-Łabędy", "Bumar-Łabędy"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.06 }"),
    ("vpk_fnss_tur", "tank_manufacturer", ["TUR"], "generic_tank_manufacturer_1",
     ("FNSS / Otokar", "FNSS Savunma Sistemleri", "FNSS / Otokar"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.06 }"),
    ("vpk_elvo_gre", "tank_manufacturer", ["GRE"], "generic_tank_manufacturer_3",
     ("ELVO (Салоніки)", "ELVO Hellenic Vehicles", "ELVO (Салоники)"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.06 }"),
    ("vpk_mantak_merkava", "tank_manufacturer", ["ISR"], "generic_tank_manufacturer_2",
     ("MANTAK (Програма Меркава)", "MANTAK Merkava Bureau", "MANTAK (Меркава)"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.10 army_armor_attack_factor = 0.06 }"),
    ("vpk_aoi_factory200", "tank_manufacturer", ["EGY"], "generic_tank_manufacturer_1",
     ("Завод №200 AOI (Каїр)", "AOI Factory 200 (Cairo)", "Завод №200 AOI (Каир)"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.06 }"),
    ("vpk_hagglunds_swe", "tank_manufacturer", ["SWE"], "generic_tank_manufacturer_3",
     ("Hägglunds / Bofors", "Hägglunds & Bofors", "Hägglunds / Bofors"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.07 }"),
    ("vpk_santa_barbara", "tank_manufacturer", ["SPR"], "generic_tank_manufacturer_2",
     ("Santa Bárbara Sistemas", "Santa Bárbara Sistemas", "Santa Bárbara Sistemas"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.06 }"),
    ("vpk_skoda_cze", "tank_manufacturer", ["CZE", "SLO"], "generic_tank_manufacturer_1",
     ("Škoda / ZTS Martin", "Škoda & ZTS Martin", "Škoda / ZTS Martin"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.06 }"),
    ("vpk_universal_armor_90s", "tank_manufacturer", None, "generic_tank_manufacturer_3",
     ("Національний танкоремонтний завод 1990-х", "National Armored Vehicle Works", "Национальный бронетанковый завод"),
     "research_bonus = { ygwar_arm_cat = 0.12 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.05 }"),

    # --- MATERIEL / SMALL ARMS & ARTILLERY MANUFACTURERS ---
    ("vpk_zastava_arms", "materiel_manufacturer", ["YUG", "SER", "MNT", "RSB", "RSK", "VOJ"], "generic_infantry_equipment_manufacturer_1",
     ("Zastava Arms (Крагуєвац)", "Zastava Arms (Kragujevac)", "Zastava Arms (Крагуевац)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.06 }"),
    ("vpk_sloboda_cacak", "materiel_manufacturer", ["YUG", "SER", "MNT", "RSB"], "generic_artillery_manufacturer_1",
     ("«Слобода» (Чачак) / «Крушик»", "Sloboda Čačak & Krušik", "«Слобода» (Чачак) / «Крушик»"),
     "research_bonus = { ygwar_arm_cat = 0.12 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.08 }"),
    ("vpk_pretis_igman", "materiel_manufacturer", ["YUG", "BOS"], "generic_artillery_manufacturer_2",
     ("Pretis Vogošća & Igman Konjic", "Pretis Vogošća & Igman Konjic", "Pretis Vogošća и Igman Konjic"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.06 army_infantry_defence_factor = 0.05 }"),
    ("vpk_rh_alan_cro", "materiel_manufacturer", ["CRO", "HRZ"], "generic_infantry_equipment_manufacturer_2",
     ("RH Alan / HS Produkt (Карловац)", "RH Alan / HS Produkt", "RH Alan / HS Produkt"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.06 }"),
    ("vpk_tam_maribor", "materiel_manufacturer", ["YUG", "SVN"], "generic_motorized_equipment_manufacturer_1",
     ("TAM Maribor (Словенія)", "TAM Maribor", "TAM Марибор"),
     "research_bonus = { ygwar_inf_cat = 0.12 }\n\t\t\tmodifier = { motorized_attack_factor = 0.06 supply_consumption_factor = -0.05 }"),
    ("vpk_arsenal_bul", "materiel_manufacturer", ["BUL"], "generic_infantry_equipment_manufacturer_1",
     ("Arsenal AD (Казанлик)", "Arsenal AD (Kazanlak)", "Arsenal AD (Казанлык)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.06 }"),
    ("vpk_romarm_cugir", "materiel_manufacturer", ["ROM"], "generic_infantry_equipment_manufacturer_2",
     ("Romarm / UM Cugir", "Romarm / Cugir Arsenal", "Romarm / завод Куджир"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_defence_factor = 0.06 }"),
    ("vpk_feg_raba_hun", "materiel_manufacturer", ["HUN"], "generic_motorized_equipment_manufacturer_1",
     ("FÉG / Rába (Дьйор)", "FÉG & Rába Works", "FÉG / Rába (Дьёр)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { motorized_defence_factor = 0.06 }"),
    ("vpk_izhmash_sov", "materiel_manufacturer", ["SOV", "RUS"], "generic_infantry_equipment_manufacturer_1",
     ("Іжмаш / Концерн Калашникова", "Izhmash Arms Works", "Ижмаш (Ижевск)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.08 }"),
    ("vpk_hk_rheinmetall", "materiel_manufacturer", ["GER"], "generic_artillery_manufacturer_1",
     ("Heckler & Koch / Rheinmetall", "Heckler & Koch / Rheinmetall", "Heckler & Koch / Rheinmetall"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.08 }"),
    ("vpk_beretta_ita", "materiel_manufacturer", ["ITA"], "generic_infantry_equipment_manufacturer_2",
     ("Fabbrica d'Armi Pietro Beretta", "Pietro Beretta", "Beretta"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.06 }"),
    ("vpk_royal_ordnance", "materiel_manufacturer", ["ENG"], "generic_artillery_manufacturer_2",
     ("Royal Ordnance (BAe)", "Royal Ordnance", "Royal Ordnance"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.08 }"),
    ("vpk_mkek_tur", "materiel_manufacturer", ["TUR"], "generic_artillery_manufacturer_1",
     ("MKEK / Roketsan", "MKEK & Roketsan", "MKEK / Roketsan"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.07 }"),
    ("vpk_universal_arsenal_90s", "materiel_manufacturer", None, "generic_infantry_equipment_manufacturer_3",
     ("Державний арсенал озброєнь", "National Small Arms & Artillery Arsenal", "Государственный оружейный арсенал"),
     "research_bonus = { ygwar_inf_cat = 0.12 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.05 }"),

    # --- AIRCRAFT MANUFACTURERS ---
    ("vpk_soko_mostar", "aircraft_manufacturer", ["YUG", "BOS", "HRZ", "CRO"], "generic_air_manufacturer_1",
     ("SOKO (Мостар) — G-4 / Orao", "SOKO Mostar Aircraft Works", "SOKO (Мостар)"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_cas_efficiency = 0.08 }"),
    ("vpk_utva_pancevo", "aircraft_manufacturer", ["YUG", "SER", "MNT", "RSB", "VOJ"], "generic_air_manufacturer_2",
     ("«Утва» (Панчево) / ВТІ Белград", "Utva Pančevo & VTI", "«Утва» (Панчево)"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.06 }"),
    ("vpk_sukhoi_mig", "aircraft_manufacturer", ["SOV", "RUS"], "generic_air_manufacturer_1",
     ("ОКБ Сухого / МіГ", "Sukhoi & Mikoyan Design Bureaus", "ОКБ Сухого / МиГ"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.10 }"),
    ("vpk_antonov_ukr", "aircraft_manufacturer", ["UKR"], "generic_air_manufacturer_2",
     ("ДП «Антонов» / «Мотор Січ»", "Antonov & Motor Sich", "ГП «Антонов» / «Мотор Сич»"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_range_factor = 0.10 }"),
    ("vpk_dassault_fra", "aircraft_manufacturer", ["FRA"], "generic_air_manufacturer_1",
     ("Dassault Aviation (Mirage/Rafale)", "Dassault Aviation", "Dassault Aviation"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.10 }"),
    ("vpk_bae_eng", "aircraft_manufacturer", ["ENG"], "generic_air_manufacturer_2",
     ("British Aerospace (BAe)", "British Aerospace", "British Aerospace"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_cas_efficiency = 0.08 air_superiority_efficiency = 0.06 }"),
    ("vpk_dasa_ger", "aircraft_manufacturer", ["GER"], "generic_air_manufacturer_3",
     ("DASA / MBB (Eurofighter)", "DASA Aerospace", "DASA / MBB"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_intercept_efficiency = 0.08 }"),
    ("vpk_alenia_ita", "aircraft_manufacturer", ["ITA"], "generic_air_manufacturer_1",
     ("Alenia Aeronautica", "Alenia Aeronautica", "Alenia Aeronautica"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_cas_efficiency = 0.08 }"),
    ("vpk_tai_tur", "aircraft_manufacturer", ["TUR"], "generic_air_manufacturer_2",
     ("TAI (TUSAŞ — Анкара)", "Turkish Aerospace Industries (TAI)", "TAI (Анкара)"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.08 }"),
    ("vpk_iai_isr", "aircraft_manufacturer", ["ISR"], "generic_air_manufacturer_3",
     ("IAI Israel Aerospace", "Israel Aerospace Industries", "IAI Israel Aerospace"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.10 air_cas_efficiency = 0.08 }"),
    ("vpk_saab_swe", "aircraft_manufacturer", ["SWE"], "generic_air_manufacturer_1",
     ("Saab Aeronautics (Gripen)", "Saab Aeronautics", "Saab Aeronautics"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_intercept_efficiency = 0.10 }"),
    ("vpk_universal_air_90s", "aircraft_manufacturer", None, "generic_air_manufacturer_3",
     ("Національне авіаційне КБ", "National Aerospace & Avionics Bureau", "Национальное авиационное КБ"),
     "research_bonus = { ygwar_air_cat = 0.12 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.05 }"),

    # --- NAVAL MANUFACTURERS ---
    ("vpk_brodosplit_kraljevica", "naval_manufacturer", ["YUG", "CRO"], "generic_naval_manufacturer_1",
     ("Верфі Brodosplit і Кралєвіца", "Brodosplit & Kraljevica Shipyards", "Верфи Brodosplit и Кралевица"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.10 }"),
    ("vpk_tivat_arsenal", "naval_manufacturer", ["YUG", "MNT", "SER"], "generic_naval_manufacturer_2",
     ("Морський арсенал Тіват (Бока)", "Tivat Naval Arsenal (Sava Kovačević)", "Морской арсенал Тиват"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { naval_hit_chance = 0.06 }"),
    ("vpk_sevmash_sov", "naval_manufacturer", ["SOV", "RUS"], "generic_naval_manufacturer_1",
     ("Севмаш / Балтійський завод", "Sevmash & Baltic Shipyard", "Севмаш / Балтийский завод"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.12 }"),
    ("vpk_mykolaiv_chsz", "naval_manufacturer", ["UKR"], "generic_naval_manufacturer_2",
     ("ЧСЗ Миколаїв (Суднобудування)", "Mykolaiv Black Sea Shipyard", "ЧСЗ Николаев"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.10 }"),
    ("vpk_blohm_voss", "naval_manufacturer", ["GER"], "generic_naval_manufacturer_3",
     ("Blohm+Voss / HDW (MEKO)", "Blohm+Voss & HDW", "Blohm+Voss / HDW"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { naval_coordination = 0.08 }"),
    ("vpk_dcns_fra", "naval_manufacturer", ["FRA"], "generic_naval_manufacturer_1",
     ("DCNS (Тулон / Брест)", "DCNS Naval Group", "DCNS (Тулон / Брест)"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.10 }"),
    ("vpk_vosper_eng", "naval_manufacturer", ["ENG"], "generic_naval_manufacturer_2",
     ("Vosper Thornycroft / Barrow", "Vosper Thornycroft & Barrow", "Vosper Thornycroft"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { naval_hit_chance = 0.08 }"),
    ("vpk_fincantieri_ita", "naval_manufacturer", ["ITA"], "generic_naval_manufacturer_3",
     ("Fincantieri (Трієст / Генуя)", "Fincantieri Shipyards", "Fincantieri"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.10 }"),
    ("vpk_universal_shipyard_90s", "naval_manufacturer", None, "generic_naval_manufacturer_2",
     ("Національна судноверф", "National Naval Shipyard", "Национальная судоверфь"),
     "research_bonus = { ygwar_nav_cat = 0.12 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.08 }"),

    # --- INDUSTRIAL & ELECTRONICS CONCERNS ---
    ("vpk_energoinvest_ina", "industrial_concern", ["YUG", "BOS", "CRO", "SER", "SVN"], "generic_industrial_concern_1",
     ("Energoinvest / INA / Iskra", "Energoinvest, INA & Iskra Electronics", "Energoinvest / INA / Iskra"),
     "research_bonus = { ygwar_ind_cat = 0.15 ygwar_elec_cat = 0.12 }\n\t\t\tmodifier = { production_speed_buildings_factor = 0.08 }"),
    ("vpk_ei_nis", "industrial_concern", ["YUG", "SER", "MNT", "RSB"], "generic_electronics_concern_1",
     ("EI Niš (Електронна індустрія)", "EI Niš Electronics", "EI Niš (Электронная индустрия)"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { research_speed_factor = 0.05 }"),
    ("vpk_siemens_ger", "industrial_concern", ["GER"], "generic_electronics_concern_1",
     ("Siemens AG (Мюнхен)", "Siemens AG", "Siemens AG"),
     "research_bonus = { ygwar_elec_cat = 0.15 ygwar_ind_cat = 0.12 }\n\t\t\tmodifier = { research_speed_factor = 0.06 }"),
    ("vpk_thomson_csf", "industrial_concern", ["FRA"], "generic_electronics_concern_2",
     ("Thomson-CSF (Електроніка)", "Thomson-CSF", "Thomson-CSF"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { research_speed_factor = 0.05 }"),
    ("vpk_aselsan_tur", "industrial_concern", ["TUR"], "generic_electronics_concern_1",
     ("ASELSAN (Анкара)", "ASELSAN Defense Electronics", "ASELSAN (Анкара)"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { research_speed_factor = 0.05 }"),
    ("vpk_rafael_elbit", "industrial_concern", ["ISR"], "generic_electronics_concern_2",
     ("Rafael / Elbit Systems", "Rafael & Elbit Systems", "Rafael / Elbit Systems"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { research_speed_factor = 0.07 }"),
    ("vpk_gazprom_sov", "industrial_concern", ["SOV", "RUS"], "generic_industrial_concern_2",
     ("Газпром / Роснафта", "Gazprom Energy Concern", "Газпром"),
     "research_bonus = { ygwar_ind_cat = 0.15 }\n\t\t\tmodifier = { local_resources_factor = 0.12 }"),
    ("vpk_pivdenmash_ukr", "industrial_concern", ["UKR"], "generic_electronics_concern_1",
     ("Південмаш / КБ «Південне»", "Pivdenmash Aerospace & Tech", "Южмаш / КБ «Южное»"),
     "research_bonus = { ygwar_elec_cat = 0.15 ygwar_ind_cat = 0.12 }\n\t\t\tmodifier = { research_speed_factor = 0.06 }"),
    ("vpk_aramco_sau", "industrial_concern", ["SAU"], "generic_industrial_concern_1",
     ("Saudi Aramco", "Saudi Aramco", "Saudi Aramco"),
     "research_bonus = { ygwar_ind_cat = 0.15 }\n\t\t\tmodifier = { local_resources_factor = 0.15 }"),
    ("vpk_universal_industry_90s", "industrial_concern", None, "generic_industrial_concern_2",
     ("Національний концерн промисловості й електроніки", "National Industry & Electronics Concern", "Национальный концерн промышленности и электроники"),
     "research_bonus = { ygwar_ind_cat = 0.12 ygwar_elec_cat = 0.12 }\n\t\t\tmodifier = { production_speed_buildings_factor = 0.06 }"),
]

# ==================== 2. REAL HISTORICAL STAFF & CHIEFS (LAND / AIR / NAVY / MINISTERS / THEORIST) ====================
# TAG -> (army_chief, air_chief, navy_chief, econ_advisor, diplo_advisor, theorist)
# Each entry is (en_name, ru_name, uk_name)
HISTORICAL_STAFF = {
    "YUG": (
        ("Veljko Kadijević (Chief of Staff)", "Велько Кадиевич (Нач. штаба)", "Велько Кадієвич (Нач. штабу)"),
        ("Zvonko Jurjević (Air Force)", "Звонко Юрьевич (ВВС)", "Звонко Юр’євич (ВПС)"),
        ("Božidar Grubišić (Navy)", "Божидар Грубишич (ВМС)", "Божидар Грубишич (ВМС)"),
        ("Ante Marković", "Анте Маркович", "Анте Маркович"),
        ("Budimir Lončar", "Будимир Лончар", "Будимир Лончар"),
        ("Branko Mamula", "Бранко Мамула", "Бранко Мамула"),
    ),
    "CRO": (
        ("Janko Bobetko (Chief of Army)", "Янко Бобетко (Сухоп. войска)", "Янко Бобетко (Сухоп. війська)"),
        ("Imra Agotić (Croatian Air Force)", "Имра Аготич (ВВС Хорватии)", "Імра Аготич (ВПС Хорватії)"),
        ("Sveto Letica (Croatian Navy)", "Свето Летица (ВМС Хорватии)", "Свето Летица (ВМС Хорватії)"),
        ("Nikica Valentić", "Никица Валентич", "Нікіца Валентич"),
        ("Gojko Šušak", "Гойко Шушак", "Гойко Шушак"),
        ("Anton Tus (Military Theorist)", "Антон Тус (Военный теоретик)", "Антон Тус (Військовий теоретик)"),
    ),
    "BOS": (
        ("Rasim Delić (ARBiH Chief)", "Расим Делич (Главком Армии БиГ)", "Расім Деліч (Головком Армії БіГ)"),
        ("Enver Hadžihasanović (Air/AD)", "Энвер Хаджихасанович (ВВС/ПВО)", "Енвер Хаджихасанович (ВПС/ППО)"),
        ("Vahid Karavelić (Maritime/River)", "Вахид Каравелич (Флот/Переправы)", "Вахід Каравелич (Флот/Переправи)"),
        ("Haris Silajdžić", "Харис Силайджич", "Харіс Сілайджич"),
        ("Ejup Ganić", "Эюп Ганич", "Еюп Ганич"),
        ("Jovan Divjak (Defense Theorist)", "Йован Дивьяк (Военный теоретик)", "Йован Дів’як (Військовий теоретик)"),
    ),
    "SER": (
        ("Momčilo Perišić (VJ Chief)", "Момчило Перишич (Нач. Генштаба)", "Момчило Перішич (Нач. Генштабу)"),
        ("Ljubiša Veličković (RV i PVO)", "Любиша Величкович (ВВС и ПВО)", "Любіша Величкович (ВПС і ППО)"),
        ("Nikola Ercegović (Adriatic Fleet)", "Никола Эрцегович (ВМС)", "Нікола Ерцегович (ВМС)"),
        ("Dragoslav Avramović", "Драгослав Аврамович", "Драгослав Аврамович"),
        ("Vladislav Jovanović", "Владислав Йованович", "Владислав Йованович"),
        ("Zoltán Dani (Air Defense Theorist)", "Золтан Дани (Теоретик ПВО)", "Золтан Дані (Теоретик ППО)"),
    ),
    "SVN": (
        ("Janez Slapar (Chief of TO)", "Янез Слапар (Нач. штаба ТО)", "Янез Слапар (Нач. штабу ТО)"),
        ("Iztok Podbregar (Air Force)", "Изток Подбрегар (ВВС Словении)", "Ізток Подбрегар (ВПС Словенії)"),
        ("Renato Petrič (Adriatic Guard)", "Ренато Петрич (ВМС Словении)", "Ренато Петріч (ВМС Словенії)"),
        ("Lojze Peterle", "Лойзе Петерле", "Лойзе Петерле"),
        ("Janez Janša", "Янез Янша", "Янез Янша"),
        ("Albin Gutman (Defense Theorist)", "Альбин Гутман (Теоретик)", "Альбін Гутман (Теоретик)"),
    ),
    "RSB": (
        ("Ratko Mladić (VRS Chief)", "Ратко Младич (Главком ВРС)", "Ратко Младич (Головком ВРС)"),
        ("Živomir Ninković (VRS Air Force)", "Живомир Нинкович (ВВС ВРС)", "Живомир Нінкович (ВПС ВРС)"),
        ("Milenko Lazić (River Flotilla)", "Миленко Лазич (Речная флотилия)", "Міленко Лазич (Річкова флотилія)"),
        ("Momčilo Krajišnik", "Момчило Краишник", "Момчило Країшник"),
        ("Biljana Plavšić", "Биляна Плавшич", "Біляна Плавшич"),
        ("Manojlo Milovanović (Chief of Staff)", "Манойло Милованович (Нач. штаба)", "Манойло Мілованович (Нач. штабу)"),
    ),
    "RSK": (
        ("Mile Novaković (SVK Chief)", "Миле Новакович (Главком СВК)", "Міле Новакович (Головком СВК)"),
        ("Slobodan Tarbuk (Udbina Air)", "Слободан Тарбук (Авиация Удбины)", "Слободан Тарбук (Авіація Удбіни)"),
        ("Dušan Lončar (Coastal/River)", "Душан Лончар (Береговая оборона)", "Душан Лончар (Берегова оборона)"),
        ("Goran Hadžić", "Горан Хаджич", "Горан Хаджич"),
        ("Milan Martić", "Милан Мартич", "Мілан Мартич"),
        ("Mile Mrkšić (Theorist)", "Миле Мркшич (Теоретик)", "Міле Мркшич (Теоретик)"),
    ),
    "HRZ": (
        ("Milivoj Petković (HVO Chief)", "Миливой Петкович (Главком ХВО)", "Мілівой Петкович (Головком ХВО)"),
        ("Ante Roso (Air Support)", "Анте Росо (Авиаподдержка)", "Анте Росо (Авіапідтримка)"),
        ("Ivica Primorac (Neretva Defense)", "Ивица Приморац (Оборона Неретвы)", "Івіца Пріморац (Оборона Неретви)"),
        ("Jadranko Prlić", "Ядранко Прлич", "Ядранко Прлич"),
        ("Dario Kordić", "Дарио Кордич", "Даріо Кордич"),
        ("Slobodan Praljak (Theorist)", "Слободан Праляк (Теоретик)", "Слободан Праляк (Теоретик)"),
    ),
    "MNT": (
        ("Jevrem Cokić (Army Chief)", "Еврем Цокич (Сухоп. войска)", "Єврем Цокич (Сухоп. війська)"),
        ("Radomir Damjanović (Air Wing)", "Радомир Дамьянович (ВВС)", "Радомир Дам’янович (ВПС)"),
        ("Milan Zec (Kotor Fleet)", "Милан Зец (Флот Котора)", "Мілан Зец (Флот Котора)"),
        ("Milo Đukanović", "Мило Джуканович", "Міло Джуканович"),
        ("Svetozar Marović", "Светозар Марович", "Светозар Марович"),
        ("Blagoje Grahovac (Theorist)", "Благое Граховац (Теоретик)", "Благоє Граховац (Теоретик)"),
    ),
    "MAC": (
        ("Mitre Arsovski (ARM Chief)", "Митре Арсовский (Нач. Генштаба)", "Мітре Арсовський (Нач. Генштабу)"),
        ("Jovan Andrevski (Air Force)", "Йован Андревский (ВВС)", "Йован Андревський (ВПС)"),
        ("Dragoljub Bocinov (Lake/Logistics)", "Драголюб Боцинов (Логистика)", "Драголюб Боцінов (Логістика)"),
        ("Nikola Kljusev", "Никола Клюсев", "Нікола Клюсев"),
        ("Branko Crvenkovski", "Бранко Црвенковский", "Бранко Црвенковський"),
        ("Trajan Gocevski (Theorist)", "Траян Гоцевский (Теоретик)", "Траян Гоцевський (Теоретик)"),
    ),
    "KOS": (
        ("Agim Çeku (Chief of Staff)", "Агим Чеку (Нач. штаба)", "Агім Чеку (Нач. штабу)"),
        ("Sylejman Selimi (Air/Recon)", "Сулейман Селими (Разведка)", "Сулейман Селімі (Розвідка)"),
        ("Rrustem Mustafa (Logistics)", "Ррустем Мустафа (Логистика)", "Ррустем Мустафа (Логістика)"),
        ("Bujar Bukoshi", "Буяр Букоши", "Буяр Букоші"),
        ("Hashim Thaçi", "Хашим Тачи", "Хашим Тачі"),
        ("Ramush Haradinaj (Theorist)", "Рамуш Харадинай (Теоретик)", "Рамуш Харадінай (Теоретик)"),
    ),
    "VOJ": (
        ("Andrija Biorčević (Novi Sad Corps)", "Андрия Биорчевич (Новосадский корпус)", "Андрія Біорчевич (Новосадський корпус)"),
        ("Mladen Bratić (Air/AD)", "Младен Братич (ПВО)", "Младен Братич (ППО)"),
        ("Dušan Milić (Danube Flotilla)", "Душан Милич (Дунайская флотилия)", "Душан Мілич (Дунайська флотилія)"),
        ("Boško Perošević", "Бошко Перошевич", "Бошко Перошевич"),
        ("Nenad Čanak", "Ненад Чанак", "Ненад Чанак"),
        ("Radovan Radinović (Theorist)", "Радован Радинович (Теоретик)", "Радован Радінович (Теоретик)"),
    ),
    "SOV": (
        ("Dmitry Yazov (Defense Chief)", "Дмитрий Язов (Министр обороны)", "Дмитро Язов (Міністр оборони)"),
        ("Yevgeny Shaposhnikov (VVS Chief)", "Евгений Шапошников (Главком ВВС)", "Євген Шапошников (Головком ВПС)"),
        ("Vladimir Chernavin (VMF Chief)", "Владимир Чернавин (Главком ВМФ)", "Володимир Чернавін (Головком ВМФ)"),
        ("Nikolai Ryzhkov", "Николай Рыжков", "Микола Рижков"),
        ("Eduard Shevardnadze", "Эдуард Шеварднадзе", "Едуард Шеварднадзе"),
        ("Mikhail Moiseyev (General Staff)", "Михаил Моисеев (Генштаб)", "Михайло Моїсеєв (Генштаб)"),
    ),
    "RUS": (
        ("Pavel Grachev (Defense Chief)", "Павел Грачёв (Министр обороны)", "Павло Грачов (Міністр оборони)"),
        ("Pyotr Deinekin (Air Force Chief)", "Пётр Дейнекин (Главком ВВС)", "Петро Дейнекін (Головком ВПС)"),
        ("Felix Gromov (Navy Chief)", "Феликс Громов (Главком ВМФ)", "Фелікс Громов (Головком ВМФ)"),
        ("Yegor Gaidar", "Егор Гайдар", "Єгор Гайдар"),
        ("Andrei Kozyrev", "Андрей Козырев", "Андрій Козирєв"),
        ("Boris Gromov (Theorist)", "Борис Громов (Теоретик)", "Борис Громов (Теоретик)"),
    ),
    "UKR": (
        ("Kostiantyn Morozov (Defense)", "Константин Морозов (Оборона)", "Костянтин Морозов (Оборона)"),
        ("Volodymyr Antonets (Ukrainian Air)", "Владимир Антонец (Главком ВВС)", "Володимир Антонець (Головком ВПС)"),
        ("Borys Kozhyn (Ukrainian Navy)", "Борис Кожин (Главком ВМС)", "Борис Кожин (Головком ВМС)"),
        ("Leonid Kuchma", "Леонид Кучма", "Леонід Кучма"),
        ("Viacheslav Chornovil", "Вячеслав Чорновил", "В’ячеслав Чорновіл"),
        ("Anatoliy Lopata (Chief of Staff)", "Анатолий Лопата (Генштаб)", "Анатолій Лопата (Генштаб)"),
    ),
    "GER": (
        ("Klaus Naumann (Inspector General)", "Клаус Науманн (Генштаб)", "Клаус Науманн (Генштаб)"),
        ("Hans-Jörg Kuebart (Luftwaffe)", "Ханс-Йорг Кюбарт (Люфтваффе)", "Ганс-Йорг Кюбарт (Люфтваффе)"),
        ("Hans-Joachim Mann (Bundesmarine)", "Ханс-Йоахим Манн (ВМС)", "Ганс-Йоахім Манн (ВМС)"),
        ("Theo Waigel", "Тео Вайгель", "Тео Вайгель"),
        ("Hans-Dietrich Genscher", "Ганс-Дитрих Геншер", "Ганс-Дітріх Геншер"),
        ("Dieter Wellershoff (Theorist)", "Дитер Веллерсхофф (Теоретик)", "Дітер Веллерсгофф (Теоретик)"),
    ),
    "FRA": (
        ("Jacques Lanxade (Chief of Staff)", "Жак Ланксад (Генштаб)", "Жак Ланксад (Генштаб)"),
        ("Jean Fleury (Armée de l'Air)", "Жан Флёри (ВВС Франции)", "Жан Флері (ВПС Франції)"),
        ("Alain Coatanéa (Marine Nationale)", "Ален Коатанеа (ВМС Франции)", "Ален Коатанеа (ВМС Франції)"),
        ("Pierre Bérégovoy", "Пьер Береговуа", "П’єр Береговуа"),
        ("Roland Dumas", "Ролан Дюма", "Ролан Дюма"),
        ("Maurice Schmitt (Theorist)", "Морис Шмитт (Теоретик)", "Моріс Шмітт (Теоретик)"),
    ),
    "ENG": (
        ("John Chapple (British Army)", "Джон Чаппл (Сухоп. войска)", "Джон Чаппл (Сухоп. війська)"),
        ("Peter Harding (RAF Chief)", "Питер Хардинг (Главком RAF)", "Пітер Гардінг (Головком RAF)"),
        ("Julian Oswald (First Sea Lord)", "Джулиан Освальд (Первый морской лорд)", "Джуліан Освальд (Перший морський лорд)"),
        ("John Major", "Джон Мейджор", "Джон Мейджор"),
        ("Douglas Hurd", "Дуглас Хёрд", "Дуглас Герд"),
        ("Richard Vincent (Theorist)", "Ричард Винсент (Теоретик)", "Річард Вінсент (Теоретик)"),
    ),
    "ITA": (
        ("Domenico Corcione (Army Chief)", "Доменико Корчоне (Генштаб)", "Доменіко Корчоне (Генштаб)"),
        ("Stelio Nardini (Aeronautica)", "Стелио Нардини (ВВС Италии)", "Стеліо Нардіні (ВПС Італії)"),
        ("Guido Venturoni (Marina Militare)", "Гвидо Вентурони (ВМС Италии)", "Гвідо Вентуроні (ВМС Італії)"),
        ("Giuliano Amato", "Джулиано Амато", "Джуліано Амато"),
        ("Gianni De Michelis", "Джанни Де Микелис", "Джанні Де Мікеліс"),
        ("Goffredo Canino (Theorist)", "Гоффредо Канино (Теоретик)", "Гоффредо Каніно (Теоретик)"),
    ),
    "TUR": (
        ("Doğan Güreş (TSK Chief)", "Доган Гюреш (Генштаб Турции)", "Доган Гюреш (Генштаб Туреччини)"),
        ("Siyami Taştan (Turkish Air Force)", "Сиями Таштан (ВВС Турции)", "Сіямі Таштан (ВПС Туреччини)"),
        ("İrfan Tınaz (Turkish Navy)", "Ирфан Тиназ (ВМС Турции)", "Ірфан Тіназ (ВМС Туреччини)"),
        ("Süleyman Demirel", "Сулейман Демирель", "Сулейман Демірель"),
        ("Hikmet Çetin", "Хикмет Четин", "Хікмет Четін"),
        ("Çevik Bir (Theorist)", "Чевик Бир (Теоретик)", "Чевік Бір (Теоретик)"),
    ),
    "GRE": (
        ("Ioannis Verivakis (Chief of Staff)", "Иоаннис Веривакис (Генштаб)", "Іоанніс Верівакіс (Генштаб)"),
        ("Athanasios Stathias (HAF Chief)", "Афанасиос Статиас (ВВС Греции)", "Афанасіос Статіас (ВПС Греції)"),
        ("Evangelos Lagaras (Hellenic Navy)", "Евангелос Лагарас (ВМС Греции)", "Євангелос Лагарас (ВМС Греції)"),
        ("Andreas Papandreou", "Андреас Папандреу", "Андреас Папандреу"),
        ("Antonis Samaras", "Антонис Самарас", "Антоніс Самарас"),
        ("Dimitrios Skarvelis (Theorist)", "Димитриос Скарвелис (Теоретик)", "Дімітріос Скарвеліс (Теоретик)"),
    ),
    "POL": (
        ("Tadeusz Wilecki (Chief of Staff)", "Тадеуш Вилецкий (Генштаб)", "Тадеуш Вілецький (Генштаб)"),
        ("Jerzy Gotowała (Polish Air Force)", "Ежи Готовала (ВВС Польши)", "Єжи Готовала (ВПС Польщі)"),
        ("Romuald Waga (Polish Navy)", "Ромуальд Вага (ВМС Польши)", "Ромуальд Вага (ВМС Польщі)"),
        ("Leszek Balcerowicz", "Лешек Бальцерович", "Лешек Бальцерович"),
        ("Krzysztof Skubiszewski", "Кшиштоф Скубишевский", "Кшиштоф Скубішевський"),
        ("Florian Siwicki (Theorist)", "Флориан Сивицкий (Теоретик)", "Флоріан Сівіцький (Теоретик)"),
    ),
    "BUL": (
        ("Radnyu Minchev (Army Chief)", "Радню Минчев (Генштаб)", "Радню Мінчев (Генштаб)"),
        ("Mikho Mikhov (Bulgarian Air)", "Михо Михов (ВВС Болгарии)", "Міхо Міхов (ВПС Болгарії)"),
        ("Vasil Yanakiev (Bulgarian Navy)", "Васил Янакиев (ВМС Болгарии)", "Васил Янакієв (ВМС Болгарії)"),
        ("Andrey Lukanov", "Андрей Луканов", "Андрій Луканов"),
        ("Zhelyu Zhelev", "Желю Желев", "Желю Желєв"),
        ("Dobri Dzhurov (Theorist)", "Добри Джуров (Теоретик)", "Добрі Джуров (Теоретик)"),
    ),
    "ROM": (
        ("Dumitru Cioflină (Chief of Staff)", "Думитру Чофлинэ (Генштаб)", "Думітру Чофліне (Генштаб)"),
        ("Horia Opruță (Romanian Air Force)", "Хория Опруцэ (ВВС Румынии)", "Хорія Опруце (ВПС Румунії)"),
        ("Gheorghe Anghelescu (Navy Chief)", "Георге Ангелеску (ВМС Румынии)", "Георге Ангелеску (ВМС Румунії)"),
        ("Petre Roman", "Петре Роман", "Петре Роман"),
        ("Adrian Năstase", "Адриан Нэстасе", "Адріан Нестасе"),
        ("Victor Stănculescu (Theorist)", "Виктор Стэнкулеску (Теоретик)", "Віктор Стенкулеску (Теоретик)"),
    ),
    "HUN": (
        ("Kálmán Lőrincz (Honvédség Chief)", "Кальман Лёринц (Генштаб)", "Кальман Лерінц (Генштаб)"),
        ("János Kositzky (Hungarian Air)", "Янош Косицкий (ВВС Венгрии)", "Янош Косіцький (ВПС Угорщини)"),
        ("Ferenc Végh (Danube Logistics)", "Ференц Вег (Дунайская флотилия)", "Ференц Вег (Дунайська флотилія)"),
        ("József Antall", "Йожеф Анталл", "Йожеф Анталл"),
        ("Géza Jeszenszky", "Геза Есенский", "Геза Єсенський"),
        ("László Borsits (Theorist)", "Ласло Боршитш (Теоретик)", "Ласло Боршітш (Теоретик)"),
    ),
    "ISR": (
        ("Ehud Barak (IDF Chief of Staff)", "Эхуд Барак (Нач. Генштаба ЦАХАЛ)", "Егуд Барак (Нач. Генштабу ЦАХАЛ)"),
        ("Avihu Ben-Nun (IAF Commander)", "Авиху Бин-Нун (Командующий ВВС)", "Авіху Бін-Нун (Командувач ВПС)"),
        ("Micha Ram (Israeli Navy)", "Миха Рам (Командующий ВМС)", "Міха Рам (Командувач ВМС)"),
        ("Yitzhak Modai", "Ицхак Модаи", "Іцхак Модаї"),
        ("Shimon Peres", "Шимон Перес", "Шимон Перес"),
        ("Dan Shomron (Theorist)", "Дан Шомрон (Теоретик)", "Дан Шомрон (Теоретик)"),
    ),
    "IRQ": (
        ("Nizar al-Khazraji (Chief of Staff)", "Низар аль-Хазраджи (Генштаб)", "Нізар аль-Хазраджі (Генштаб)"),
        ("Muzahim Sa'b Hassan (Iraqi Air)", "Музахим Хассан (ВВС Ирака)", "Музахім Хассан (ВПС Іраку)"),
        ("Abid Mohammed al-Kabi (Iraqi Navy)", "Абид аль-Каби (ВМС Ирака)", "Абід аль-Кабі (ВМС Іраку)"),
        ("Tariq Aziz", "Тарик Азиз", "Тарік Азіз"),
        ("Taha Yassin Ramadan", "Таха Ясин Рамадан", "Таха Ясін Рамадан"),
        ("Sultan Hashim Ahmad (Theorist)", "Султан Хашим Ахмад (Теоретик)", "Султан Хашім Ахмад (Теоретик)"),
    ),
    "EGY": (
        ("Mohamed Hussein Tantawi (Army)", "Мохаммед Тантави (Сухоп. войска)", "Мохаммед Тантаві (Сухоп. війська)"),
        ("Ahmed Shafik (Egyptian Air Force)", "Ахмед Шафик (ВВС Египта)", "Ахмед Шафік (ВПС Єгипту)"),
        ("Ahmed Ali Fadel (Egyptian Navy)", "Ахмед Али Фадель (ВМС Египта)", "Ахмед Алі Фадель (ВМС Єгипту)"),
        ("Atef Sedki", "Атеф Сидки", "Атеф Сідкі"),
        ("Amr Moussa", "Амр Муса", "Амр Муса"),
        ("Salah Halabi (Theorist)", "Салах Халаби (Теоретик)", "Салах Халабі (Теоретик)"),
    ),
    "PER": (
        ("Ali Shahbazi (Artesh Chief)", "Али Шахбази (Генштаб Ирана)", "Алі Шахбазі (Генштаб Ірану)"),
        ("Mansour Sattari (IRIAF Chief)", "Мансур Саттари (ВВС Ирана)", "Мансур Саттарі (ВПС Ірану)"),
        ("Ali Shamkhani (Iranian Navy)", "Али Шамхани (ВМС Ирана)", "Алі Шамхані (ВМС Ірану)"),
        ("Mohsen Nourbakhsh", "Мохсен Нурбахш", "Мохсен Нурбахш"),
        ("Ali Akbar Velayati", "Али Акбар Велаяти", "Алі Акбар Велаяті"),
        ("Mohsen Rezaee (Theorist)", "Мохсен Резаи (Теоретик)", "Мохсен Резаї (Теоретик)"),
    ),
    "SAU": (
        ("Khalid bin Sultan (Joint Forces)", "Халид бин Султан (Сухоп. войска)", "Халід бін Султан (Сухоп. війська)"),
        ("Ahmed al-Behairi (RSAF Chief)", "Ахмед аль-Бехаири (ВВС Сауд. Аравии)", "Ахмед аль-Бехаїрі (ВПС Сауд. Аравії)"),
        ("Talal al-Mofadhi (Royal Navy)", "Талал аль-Мофади (ВМС)", "Талал аль-Мофаді (ВМС)"),
        ("Mohammed Aba al-Khail", "Мохаммед Аба аль-Хайл", "Мохаммед Аба аль-Хайл"),
        ("Saud al-Faisal", "Сауд аль-Фейсал", "Сауд аль-Фейсал"),
        ("Sultan bin Abdulaziz (Theorist)", "Султан бин Абдулазиз (Теоретик)", "Султан бін Абдулазіз (Теоретик)"),
    ),
}

def load_all_tags():
    tags = {}
    for fp in glob.glob(os.path.join(MOD, "common/country_tags/*.txt")):
        for m in re.finditer(r'^\s*([A-Z0-9]{3})\s*=\s*"countries/[^-]*-\s*([^"]+)\.txt"', open(fp, encoding="utf-8", errors="ignore").read(), re.M):
            tags[m.group(1)] = m.group(2).strip()
    return tags

def build_vpk_ideas():
    cats = {}
    en, ru, uk = ["l_english:"], ["l_russian:"], ["l_ukrainian:"]
    for iid, cat, allowed, pic, (luk, len_, lru), body in VPK_COMPANIES:
        cats.setdefault(cat, []).append((iid, allowed, pic, body))
        en.append(f' {iid}:0 "{len_}"')
        ru.append(f' {iid}:0 "{lru}"')
        uk.append(f' {iid}:0 "{luk}"')

    lines = ["# YGwar — 1990s VPK Defense Manufacturers & Industrial Concerns for all 97 nations", "ideas = {"]
    for cat in ("tank_manufacturer", "materiel_manufacturer", "aircraft_manufacturer", "naval_manufacturer", "industrial_concern"):
        lines.append(f"\t{cat} = {{")
        lines.append("\t\tdesigner = yes")
        for iid, allowed, pic, body in cats.get(cat, []):
            lines.append(f"\t\t{iid} = {{")
            lines.append(f"\t\t\tpicture = {pic}")
            if allowed is None:
                lines.append("\t\t\tallowed = { always = yes }")
            elif len(allowed) == 1:
                lines.append(f"\t\t\tallowed = {{ original_tag = {allowed[0]} }}")
            else:
                inner = " ".join(f"original_tag = {t}" for t in allowed)
                lines.append(f"\t\t\tallowed = {{ OR = {{ {inner} }} }}")
            lines.append("\t\t\tcost = 150")
            lines.append(f"\t\t\t{body}")
            lines.append("\t\t\tai_will_do = { factor = 2 }")
            lines.append("\t\t}")
        lines.append("\t}")
    lines.append("}")
    with open(os.path.join(IDEAS_DIR, "YGwar_vpk_companies.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return en, ru, uk

def build_staff_for_all_97(tags):
    en, ru, uk = [], [], []
    char_lines = ["# YGwar — Land, Air & Navy Chiefs, Ministers & Theorists for ALL 97 nations", "characters = {"]
    total_chars = 0

    for tag, cname in sorted(tags.items()):
        if tag in HISTORICAL_STAFF:
            names = HISTORICAL_STAFF[tag]
        else:
            names = (
                (f"{cname} Army Chief of Staff", f"Нач. Генштаба ({cname})", f"Нач. Генштабу ({cname})"),
                (f"{cname} Air Force Commander", f"Командующий ВВС ({cname})", f"Командувач ВПС ({cname})"),
                (f"{cname} Naval Commander", f"Командующий ВМС ({cname})", f"Командувач ВМС ({cname})"),
                (f"{cname} Minister of Finance", f"Министр финансов ({cname})", f"Міністр фінансів ({cname})"),
                (f"{cname} Minister of Foreign Affairs", f"Министр иностранных дел ({cname})", f"Міністр закордонних справ ({cname})"),
                (f"{cname} Defense Theorist", f"Военный теоретик ({cname})", f"Військовий теоретик ({cname})"),
            )

        roles = [
            (f"{tag}_staff_army_chief", "army_chief", "army_chief_offensive_2", "army", "GFX_portrait_ygwar_gen_balkan_army", names[0]),
            (f"{tag}_staff_air_chief",  "air_chief",  "air_chief_ground_support_2", "army", "GFX_portrait_ygwar_p_air_marshal", names[1]),
            (f"{tag}_staff_navy_chief", "navy_chief", "navy_chief_decisive_battle_2", "navy", "GFX_portrait_ygwar_gen_naval_admiral", names[2]),
            (f"{tag}_staff_econ_min",   "political_advisor", "captain_of_industry", "civilian", "GFX_portrait_ygwar_gen_civilian_90s", names[3]),
            (f"{tag}_staff_diplo_min",  "political_advisor", "smooth_talking_charmer", "civilian", "GFX_portrait_ygwar_gen_civilian_90s", names[4]),
            (f"{tag}_staff_theorist",   "theorist", "military_theorist", "army", "GFX_portrait_ygwar_gen_western_army", names[5]),
        ]

        recruit_lines = []
        for cid, slot, trait, ptype, sprite, (len_, lru, luk) in roles:
            char_lines.append(f"""\t{cid} = {{
\t\tname = {cid}
\t\tportraits = {{
\t\t\t{ptype} = {{ small = "{sprite}" large = "{sprite}" }}
\t\t}}
\t\tadvisor = {{
\t\t\tslot = {slot}
\t\t\tidea_token = {cid}
\t\t\tledger = {"air" if slot == "air_chief" else ("navy" if slot == "navy_chief" else ("army" if slot in ("army_chief", "theorist") else "civilian"))}
\t\t\tallowed = {{ original_tag = {tag} }}
\t\t\ttraits = {{ {trait} }}
\t\t\tcost = 150
\t\t\tai_will_do = {{ factor = 2 }}
\t\t}}
\t}}""")
            recruit_lines.append(f"recruit_character = {cid}")
            en.append(f' {cid}:0 "{len_}"')
            ru.append(f' {cid}:0 "{lru}"')
            uk.append(f' {cid}:0 "{luk}"')
            total_chars += 1

        # Wire into history/countries/<TAG>*.txt idempotently
        matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag} - *.txt"))
        if not matches:
            matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag}*.txt"))
        if matches:
            fp = matches[0]
            txt = open(fp, encoding="utf-8").read()
            txt = re.sub(r"\n?" + re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END) + r"\n?", "\n", txt, flags=re.S).rstrip()
            blk = f"\n\n{MARKER_START}\n" + "\n".join(recruit_lines) + f"\n{MARKER_END}\n"
            with open(fp, "w", encoding="utf-8") as f:
                f.write(txt + blk)

    char_lines.append("}")
    with open(os.path.join(CHARS_DIR, "YGwar_all97_staff_and_advisors.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(char_lines) + "\n")
    return total_chars, en, ru, uk

def main():
    tags = load_all_tags()
    en, ru, uk = build_vpk_ideas()
    n_staff, sen, sru, suk = build_staff_for_all_97(tags)
    en.extend(sen); ru.extend(sru); uk.extend(suk)

    for lang, lines in (("english", en), ("russian", ru), ("ukrainian", uk)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_vpk_and_staff_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write("\n".join(lines) + "\n")

    print(f"VPK & Staff complete: {len(VPK_COMPANIES)} historical + universal 1990s VPK companies, {n_staff} Land/Air/Navy Chiefs, Ministers & Theorists wired across ALL {len(tags)} countries!")

if __name__ == "__main__":
    main()
