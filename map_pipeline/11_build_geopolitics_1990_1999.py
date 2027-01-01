#!/usr/bin/env python3
"""
Module 2: 1990 Starting Factions (NATO & Warsaw Pact) + 1990-1999 Continental
Historical Events (Gulf War, German Reunification, Warsaw Pact Dissolution,
USSR Dissolution + Russian Federation cosmetic tag, Velvet Divorce,
Eritrean Independence, 1999 NATO Kosovo Crisis).
Idempotent.
"""
import os
import re
import glob
import shutil

MOD_DIR = "/home/antigravity/repos/YGwar"
COUNTRIES_DIR = os.path.join(MOD_DIR, "history", "countries")
EVENTS_DIR = os.path.join(MOD_DIR, "events")
FLAGS_DIR = os.path.join(MOD_DIR, "gfx", "flags")
CHARS_DIR = os.path.join(MOD_DIR, "common", "characters")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

MARKER_START = "# --- YGWAR_FACTIONS_1990_START ---"
MARKER_END = "# --- YGWAR_FACTIONS_1990_END ---"

def find_country_file(tag):
    matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag} - *.txt"))
    if not matches:
        matches = glob.glob(os.path.join(COUNTRIES_DIR, f"{tag}*.txt"))
    if not matches:
        raise FileNotFoundError(f"Country history file not found for {tag}")
    return matches[0]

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

def setup_factions():
    eng_block = """
create_faction = NATO_FACTION
add_to_faction = GER
add_to_faction = FRA
add_to_faction = ITA
add_to_faction = BEL
add_to_faction = HOL
add_to_faction = LUX
add_to_faction = DEN
add_to_faction = NOR
add_to_faction = ICE
add_to_faction = POR
add_to_faction = SPR
add_to_faction = GRE
add_to_faction = TUR
"""
    sov_block = """
create_faction = WARSAW_PACT_FACTION
add_to_faction = DDR
add_to_faction = POL
add_to_faction = CZE
add_to_faction = HUN
add_to_faction = ROM
add_to_faction = BUL
recruit_character = SOV_boris_yeltsin
"""
    upsert_block(find_country_file("ENG"), eng_block)
    upsert_block(find_country_file("SOV"), sov_block)

    # Ensure SOV_boris_yeltsin character exists cleanly in a dedicated file
    yeltsin_path = os.path.join(CHARS_DIR, "YGwar_historical_transitions.txt")
    yeltsin_txt = """characters = {
\tSOV_boris_yeltsin = {
\t\tname = SOV_boris_yeltsin
\t\tportraits = {
\t\t\tcivilian = {
\t\t\t\tlarge = "GFX_portrait_RUS_boris_yeltsin"
\t\t\t}
\t\t}
\t\tcountry_leader = {
\t\t\tideology = liberalism
\t\t\texpire = "2008.1.1.1"
\t\t\tid = -1
\t\t}
\t}
}
"""
    with open(yeltsin_path, "w", encoding="utf-8") as f:
        f.write(yeltsin_txt)

    # Copy RUS flags to SOV_RUSSIAN_FEDERATION cosmetic tag flags (base, medium, small)
    for sub in ("", "medium", "small"):
        d = os.path.join(FLAGS_DIR, sub) if sub else FLAGS_DIR
        src = os.path.join(d, "RUS.tga")
        if os.path.exists(src):
            for suffix in ("", "_democratic", "_communism", "_fascism", "_neutrality"):
                dst = os.path.join(d, f"SOV_RUSSIAN_FEDERATION{suffix}.tga")
                shutil.copy2(src, dst)

EVENTS_TXT = """add_namespace = YGwarGeo

#########################################################
# 1. AUGUST 1990 — IRAQI INVASION OF KUWAIT (GULF CRISIS)
#########################################################
country_event = {
\tid = YGwarGeo.1
\ttitle = YGwarGeo.1.t
\tdesc = YGwarGeo.1.d
\tpicture = GFX_report_event_generic_army

\tfire_only_once = yes

\ttrigger = {
\t\ttag = IRQ
\t\tdate > 1990.8.1
\t\tcountry_exists = KUW
\t\tNOT = { has_war_with = KUW }
\t}

\tmean_time_to_happen = { days = 3 }

\toption = {
\t\tname = YGwarGeo.1.a
\t\tai_chance = { factor = 95 }
\t\tadd_named_threat = { threat = 12 name = YGwarGeo_gulf_threat }
\t\tdeclare_war_on = {
\t\t\ttarget = KUW
\t\t\ttype = annex_everything
\t\t}
\t\tset_global_flag = ygwar_gulf_war_started
\t\tnews_event = { id = YGwarGeo.2 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.1.b
\t\tai_chance = { factor = 5 }
\t\tadd_political_power = -75
\t\tadd_stability = -0.05
\t}
}

news_event = {
\tid = YGwarGeo.2
\ttitle = YGwarGeo.2.t
\tdesc = YGwarGeo.2.d
\tpicture = GFX_news_event_generic_army
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.2.a
\t}
}

# January 1991 — Operation Desert Storm Coalition Response
country_event = {
\tid = YGwarGeo.3
\ttitle = YGwarGeo.3.t
\tdesc = YGwarGeo.3.d
\tpicture = GFX_report_event_generic_sign_treaty1

\tfire_only_once = yes

\ttrigger = {
\t\ttag = ENG
\t\tdate > 1991.1.15
\t\thas_global_flag = ygwar_gulf_war_started
\t\tcountry_exists = IRQ
\t\tNOT = { has_war_with = IRQ }
\t\tOR = {
\t\t\tIRQ = { has_war_with = KUW }
\t\t\tNOT = { country_exists = KUW }
\t\t}
\t}

\tmean_time_to_happen = { days = 5 }

\toption = {
\t\tname = YGwarGeo.3.a
\t\tai_chance = { factor = 85 }
\t\tadd_war_support = 0.05
\t\tSAU = {
\t\t\tif = {
\t\t\t\tlimit = { exists = yes NOT = { has_war_with = IRQ } }
\t\t\t\tdeclare_war_on = { target = IRQ type = topple_government }
\t\t\t}
\t\t}
\t\tdeclare_war_on = { target = IRQ type = topple_government }
\t\tnews_event = { id = YGwarGeo.16 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.3.b
\t\tai_chance = { factor = 15 }
\t\tadd_political_power = -50
\t}
}

news_event = {
\tid = YGwarGeo.16
\ttitle = YGwarGeo.16.t
\tdesc = YGwarGeo.16.d
\tpicture = GFX_news_event_generic_army
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.16.a
\t}
}

#########################################################
# 2. OCTOBER 1990 — GERMAN REUNIFICATION
#########################################################
country_event = {
\tid = YGwarGeo.4
\ttitle = YGwarGeo.4.t
\tdesc = YGwarGeo.4.d
\tpicture = GFX_report_event_generic_sign_treaty2

\tfire_only_once = yes

\ttrigger = {
\t\ttag = GER
\t\tdate > 1990.10.2
\t\tcountry_exists = DDR
\t\tNOT = { has_war_with = DDR }
\t}

\tmean_time_to_happen = { days = 2 }

\toption = {
\t\tname = YGwarGeo.4.a
\t\tai_chance = { factor = 100 }
\t\tDDR = {
\t\t\tif = {
\t\t\t\tlimit = { is_in_faction = yes }
\t\t\t\tleave_faction = yes
\t\t\t}
\t\t}
\t\tannex_country = {
\t\t\ttarget = DDR
\t\t\ttransfer_troops = yes
\t\t}
\t\tadd_stability = 0.05
\t\tadd_political_power = 100
\t\tset_global_flag = ygwar_germany_reunified
\t\tnews_event = { id = YGwarGeo.5 days = 1 }
\t}
}

news_event = {
\tid = YGwarGeo.5
\ttitle = YGwarGeo.5.t
\tdesc = YGwarGeo.5.d
\tpicture = GFX_news_event_generic_sign_treaty1
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.5.a
\t}
}

#########################################################
# 3. JULY 1991 — DISSOLUTION OF THE WARSAW PACT
#########################################################
country_event = {
\tid = YGwarGeo.6
\ttitle = YGwarGeo.6.t
\tdesc = YGwarGeo.6.d
\tpicture = GFX_report_event_generic_sign_treaty1

\tfire_only_once = yes

\ttrigger = {
\t\ttag = SOV
\t\tdate > 1991.7.1
\t\tis_faction_leader = yes
\t}

\tmean_time_to_happen = { days = 4 }

\toption = {
\t\tname = YGwarGeo.6.a
\t\tai_chance = { factor = 95 }
\t\tdismantle_faction = yes
\t\tadd_political_power = -50
\t\tset_global_flag = ygwar_warsaw_pact_dissolved
\t\tnews_event = { id = YGwarGeo.7 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.6.b
\t\tai_chance = { factor = 5 }
\t\tadd_stability = -0.15
\t\tadd_political_power = -150
\t}
}

news_event = {
\tid = YGwarGeo.7
\ttitle = YGwarGeo.7.t
\tdesc = YGwarGeo.7.d
\tpicture = GFX_news_event_generic_sign_treaty2
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.7.a
\t}
}

#########################################################
# 4. DECEMBER 1991 — DISSOLUTION OF THE SOVIET UNION
#########################################################
country_event = {
\tid = YGwarGeo.8
\ttitle = YGwarGeo.8.t
\tdesc = YGwarGeo.8.d
\tpicture = GFX_report_event_generic_sign_treaty2

\tfire_only_once = yes

\ttrigger = {
\t\ttag = SOV
\t\tdate > 1991.12.24
\t}

\tmean_time_to_happen = { days = 3 }

\toption = {
\t\tname = YGwarGeo.8.a
\t\tai_chance = { factor = 95 }
\t\tif = {
\t\t\tlimit = { is_faction_leader = yes }
\t\t\tdismantle_faction = yes
\t\t}
\t\trelease = UKR
\t\trelease = BLR
\t\trelease = EST
\t\trelease = LAT
\t\trelease = LIT
\t\trelease = MOL
\t\trelease = GEO
\t\trelease = ARM
\t\trelease = AZR
\t\trelease = KAZ
\t\trelease = TMS
\t\trelease = UZB
\t\trelease = KYR
\t\trelease = TAJ
\t\tset_cosmetic_tag = SOV_RUSSIAN_FEDERATION
\t\tset_politics = {
\t\t\truling_party = democratic
\t\t\telections_allowed = yes
\t\t}
\t\tset_popularities = {
\t\t\tdemocratic = 55
\t\t\tcommunism = 25
\t\t\tneutrality = 15
\t\t\tfascism = 5
\t\t}
\t\tpromote_character = SOV_boris_yeltsin
\t\tadd_stability = -0.10
\t\tset_global_flag = ygwar_ussr_dissolved
\t\tnews_event = { id = YGwarGeo.9 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.8.b
\t\tai_chance = { factor = 5 }
\t\tadd_stability = -0.25
\t\tadd_war_support = -0.15
\t\tadd_political_power = -200
\t\t# Baltics still break away even in hardline preservation
\t\trelease = EST
\t\trelease = LAT
\t\trelease = LIT
\t}
}

news_event = {
\tid = YGwarGeo.9
\ttitle = YGwarGeo.9.t
\tdesc = YGwarGeo.9.d
\tpicture = GFX_news_event_generic_sign_treaty1
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.9.a
\t}
}

#########################################################
# 5. JANUARY 1993 — VELVET DIVORCE OF CZECHOSLOVAKIA
#########################################################
country_event = {
\tid = YGwarGeo.10
\ttitle = YGwarGeo.10.t
\tdesc = YGwarGeo.10.d
\tpicture = GFX_report_event_generic_sign_treaty1

\tfire_only_once = yes

\ttrigger = {
\t\ttag = CZE
\t\tdate > 1993.1.1
\t\tNOT = { country_exists = SLO }
\t}

\tmean_time_to_happen = { days = 2 }

\toption = {
\t\tname = YGwarGeo.10.a
\t\tai_chance = { factor = 95 }
\t\trelease = SLO
\t\tadd_stability = 0.05
\t\tset_global_flag = ygwar_velvet_divorce
\t\tnews_event = { id = YGwarGeo.11 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.10.b
\t\tai_chance = { factor = 5 }
\t\tadd_stability = -0.15
\t\tadd_political_power = -100
\t}
}

news_event = {
\tid = YGwarGeo.11
\ttitle = YGwarGeo.11.t
\tdesc = YGwarGeo.11.d
\tpicture = GFX_news_event_generic_sign_treaty2
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.11.a
\t}
}

#########################################################
# 6. MAY 1993 — INDEPENDENCE OF ERITREA
#########################################################
country_event = {
\tid = YGwarGeo.12
\ttitle = YGwarGeo.12.t
\tdesc = YGwarGeo.12.d
\tpicture = GFX_report_event_generic_sign_treaty1

\tfire_only_once = yes

\ttrigger = {
\t\ttag = ETH
\t\tdate > 1993.5.24
\t\tNOT = { country_exists = ERI }
\t}

\tmean_time_to_happen = { days = 3 }

\toption = {
\t\tname = YGwarGeo.12.a
\t\tai_chance = { factor = 95 }
\t\trelease = ERI
\t\tadd_stability = 0.05
\t\tnews_event = { id = YGwarGeo.13 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.12.b
\t\tai_chance = { factor = 5 }
\t\tadd_stability = -0.10
\t}
}

news_event = {
\tid = YGwarGeo.13
\ttitle = YGwarGeo.13.t
\tdesc = YGwarGeo.13.d
\tpicture = GFX_news_event_generic_sign_treaty1
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.13.a
\t}
}

#########################################################
# 7. MARCH 1999 — NATO KOSOVO INTERVENTION CRISIS
#########################################################
country_event = {
\tid = YGwarGeo.14
\ttitle = YGwarGeo.14.t
\tdesc = YGwarGeo.14.d
\tpicture = GFX_report_event_generic_army

\tfire_only_once = yes

\ttrigger = {
\t\ttag = ENG
\t\tdate > 1999.3.20
\t\tis_faction_leader = yes
\t\tOR = {
\t\t\tcountry_exists = YUG
\t\t\tcountry_exists = SER
\t\t}
\t}

\tmean_time_to_happen = { days = 4 }

\toption = {
\t\tname = YGwarGeo.14.a
\t\tai_chance = { factor = 80 }
\t\tadd_war_support = 0.05
\t\tadd_named_threat = { threat = 8 name = YGwarGeo_kosovo_threat }
\t\tif = {
\t\t\tlimit = { country_exists = KOS }
\t\t\tgive_guarantee = KOS
\t\t}
\t\tif = {
\t\t\tlimit = { country_exists = SER }
\t\t\tcreate_wargoal = { type = puppet_wargoal_focus target = SER }
\t\t}
\t\telse_if = {
\t\t\tlimit = { country_exists = YUG }
\t\t\tcreate_wargoal = { type = puppet_wargoal_focus target = YUG }
\t\t}
\t\tnews_event = { id = YGwarGeo.15 days = 1 }
\t}

\toption = {
\t\tname = YGwarGeo.14.b
\t\tai_chance = { factor = 20 }
\t\tadd_political_power = -50
\t\tnews_event = { id = YGwarGeo.15 days = 1 }
\t}
}

news_event = {
\tid = YGwarGeo.15
\ttitle = YGwarGeo.15.t
\tdesc = YGwarGeo.15.d
\tpicture = GFX_news_event_generic_army
\tmajor = yes
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarGeo.15.a
\t}
}
"""

LOC_EN_YML = """l_english:
 NATO_FACTION:0 "NATO"
 WARSAW_PACT_FACTION:0 "Warsaw Pact"
 SOV_boris_yeltsin:0 "Boris Yeltsin"
 SOV_RUSSIAN_FEDERATION:0 "Russian Federation"
 SOV_RUSSIAN_FEDERATION_DEF:0 "the Russian Federation"
 SOV_RUSSIAN_FEDERATION_ADJ:0 "Russian"
 SOV_RUSSIAN_FEDERATION_democratic:0 "Russian Federation"
 SOV_RUSSIAN_FEDERATION_democratic_DEF:0 "the Russian Federation"
 SOV_RUSSIAN_FEDERATION_neutrality:0 "Russian Federation"
 SOV_RUSSIAN_FEDERATION_neutrality_DEF:0 "the Russian Federation"
 YGwarGeo_gulf_threat:0 "Iraqi Invasion of Kuwait"
 YGwarGeo_kosovo_threat:0 "NATO Kosovo Ultimatum"

 YGwarGeo.1.t:0 "The Invasion of Kuwait"
 YGwarGeo.1.d:0 "Following months of bitter disputes over war debts and oil quotas, Republican Guard divisions stand massed along the Kuwaiti frontier. Baghdad must decide whether to seize the emirate by force."
 YGwarGeo.1.a:0 "Launch the armored offensive into Kuwait!"
 YGwarGeo.1.b:0 "Stand down and seek Arab League mediation."
 YGwarGeo.2.t:0 "Iraq Invades Kuwait!"
 YGwarGeo.2.d:0 "Iraqi armored columns have crossed the border into Kuwait, rapidly advancing on Kuwait City. Emergency sessions have been called at the United Nations as oil markets surge worldwide."
 YGwarGeo.2.a:0 "The Persian Gulf erupts into war."

 YGwarGeo.3.t:0 "Operation Desert Storm"
 YGwarGeo.3.d:0 "With the UN Security Council deadline expired and Iraqi forces refusing to evacuate Kuwait, coalition forces stationed in Saudi Arabia are ready to launch a decisive air and ground campaign."
 YGwarGeo.3.a:0 "Authorize coalition military intervention!"
 YGwarGeo.3.b:0 "Maintain economic sanctions instead."
 YGwarGeo.16.t:0 "Operation Desert Storm Begins"
 YGwarGeo.16.d:0 "Coalition aircraft and armored divisions have launched a massive offensive against Iraqi forces to liberate Kuwait and secure the Gulf oil fields."
 YGwarGeo.16.a:0 "A new era of high-tech warfare."

 YGwarGeo.4.t:0 "German Reunification"
 YGwarGeo.4.d:0 "Following the fall of the Berlin Wall and the Two Plus Four Treaty, the German Democratic Republic has formally acceded to the Federal Republic of Germany. After forty-five years of division, Germany is one nation again."
 YGwarGeo.4.a:0 "Einigkeit und Recht und Freiheit!"
 YGwarGeo.5.t:0 "Germany Reunified!"
 YGwarGeo.5.d:0 "Celebrations erupted across Berlin as West and East Germany formally united into a single sovereign state inside NATO, redrawing the political heart of Europe."
 YGwarGeo.5.a:0 "The Cold War order is crumbling."

 YGwarGeo.6.t:0 "Dissolution of the Warsaw Pact"
 YGwarGeo.6.d:0 "With democratic governments taking power across Eastern Europe and Soviet forces withdrawing westward, the military structures of the Warsaw Treaty Organization have become untenable."
 YGwarGeo.6.a:0 "Sign the Prague Protocol and dissolve the Pact."
 YGwarGeo.6.b:0 "Refuse to yield — enforce alliance discipline!"
 YGwarGeo.7.t:0 "The Warsaw Pact Is Dissolved"
 YGwarGeo.7.d:0 "Delegates meeting in Prague have formally dissolved the Warsaw Pact, bringing thirty-six years of Eastern Bloc military integration to an end."
 YGwarGeo.7.a:0 "A historic shift in European security."

 YGwarGeo.8.t:0 "The Belovezha Accords"
 YGwarGeo.8.d:0 "Following the failed August Coup and declarations of independence across the republics, leaders of Russia, Ukraine, and Belarus have declared that the Union of Soviet Socialist Republics ceases to exist as a subject of international law."
 YGwarGeo.8.a:0 "Dissolve the Union and proclaim the Russian Federation."
 YGwarGeo.8.b:0 "Reject the accords — hold the remaining Union by force!"
 YGwarGeo.9.t:0 "Collapse of the Soviet Union"
 YGwarGeo.9.d:0 "The red banner has been lowered over the Kremlin for the last time. Fifteen independent states now emerge across Eurasia as the Russian Federation assumes the USSR's international seat."
 YGwarGeo.9.a:0 "The Cold War is over."

 YGwarGeo.10.t:0 "The Velvet Divorce"
 YGwarGeo.10.d:0 "After peaceful constitutional negotiations in Prague and Bratislava, Czech and Slovak political leaders have agreed to dissolve the Czechoslovak Federation into two independent republics."
 YGwarGeo.10.a:0 "Proceed peacefully with the separation."
 YGwarGeo.10.b:0 "Preserve the federal republic at all costs."
 YGwarGeo.11.t:0 "Czechoslovakia Splits Peacefully"
 YGwarGeo.11.d:0 "In stark contrast to the bloodshed engulfing Yugoslavia, the Czech Republic and Slovakia have parted ways without a single shot fired."
 YGwarGeo.11.a:0 "A rare peaceful transition."

 YGwarGeo.12.t:0 "Independence of Eritrea"
 YGwarGeo.12.d:0 "Following a decisive UN-monitored referendum after decades of armed struggle, Eritrea has formally declared independence along the Red Sea coast."
 YGwarGeo.12.a:0 "Recognize Eritrean sovereignty."
 YGwarGeo.12.b:0 "Refuse to relinquish the Red Sea ports."
 YGwarGeo.13.t:0 "Eritrea Gains Independence"
 YGwarGeo.13.d:0 "Asmara celebrates formal statehood as Eritrea enters the international community, leaving Ethiopia landlocked."
 YGwarGeo.13.a:0 "A new state on the Red Sea."

 YGwarGeo.14.t:0 "The Kosovo Crisis & Rambouillet Ultimatum"
 YGwarGeo.14.d:0 "Escalating hostilities in Kosovo and the collapse of the Rambouillet negotiations have brought NATO to the brink of direct air intervention in the Balkans."
 YGwarGeo.14.a:0 "Issue the NATO ultimatum and prepare Allied Force!"
 YGwarGeo.14.b:0 "Continue diplomatic pressure without direct force."
 YGwarGeo.15.t:0 "NATO Confronts Belgrade Over Kosovo"
 YGwarGeo.15.d:0 "Alliance aircraft are deploying to Italian and Adriatic airbases as tensions over Kosovo reach their highest pitch since the Bosnian War."
 YGwarGeo.15.a:0 "The Balkans face another storm."
"""

LOC_RU_YML = """l_russian:
 NATO_FACTION:0 "НАТО"
 WARSAW_PACT_FACTION:0 "Варшавский договор"
 SOV_boris_yeltsin:0 "Борис Ельцин"
 SOV_RUSSIAN_FEDERATION:0 "Российская Федерация"
 SOV_RUSSIAN_FEDERATION_DEF:0 "Российская Федерация"
 SOV_RUSSIAN_FEDERATION_ADJ:0 "Российск."
 SOV_RUSSIAN_FEDERATION_democratic:0 "Российская Федерация"
 SOV_RUSSIAN_FEDERATION_democratic_DEF:0 "Российская Федерация"
 SOV_RUSSIAN_FEDERATION_neutrality:0 "Российская Федерация"
 SOV_RUSSIAN_FEDERATION_neutrality_DEF:0 "Российская Федерация"
 YGwarGeo_gulf_threat:0 "Вторжение Ирака в Кувейт"
 YGwarGeo_kosovo_threat:0 "Ультиматум НАТО по Косово"

 YGwarGeo.1.t:0 "Вторжение в Кувейт"
 YGwarGeo.1.d:0 "После месяцев острых споров о долгах и нефтяных квотах дивизии Республиканской гвардии сосредоточены на границе с Кувейтом. Багдад должен решить, захватывать ли эмират силой."
 YGwarGeo.1.a:0 "Начать бронетанковое наступление на Кувейт!"
 YGwarGeo.1.b:0 "Отвести войска и обратиться к Лиге арабских государств."
 YGwarGeo.2.t:0 "Ирак вторгся в Кувейт!"
 YGwarGeo.2.d:0 "Иракские бронетанковые колонны пересекли границу Кувейта и стремительно наступают на столицу. Совбез ООН созвал экстренное заседание, а цены на нефть резко выросли."
 YGwarGeo.2.a:0 "Персидский залив охвачен войной."

 YGwarGeo.3.t:0 "Операция «Буря в пустыне»"
 YGwarGeo.3.d:0 "Срок ультиматума ООН истёк, а иракские войска не покинули Кувейт. Силы коалиции в Саудовской Аравии готовы начать массированную воздушную и наземную операцию."
 YGwarGeo.3.a:0 "Начать военную операцию коалиции!"
 YGwarGeo.3.b:0 "Ограничиться экономическими санкциями."
 YGwarGeo.16.t:0 "Началась операция «Буря в пустыне»"
 YGwarGeo.16.d:0 "Авиация и бронетанковые части коалиции нанесли массированный удар по иракским войскам для освобождения Кувейта."
 YGwarGeo.16.a:0 "Новая эпоха высокотехнологичной войны."

 YGwarGeo.4.t:0 "Объединение Германии"
 YGwarGeo.4.d:0 "После падения Берлинской стены и договора «Два плюс четыре» Германская Демократическая Республика официально вошла в состав ФРГ. После 45 лет разделения Германия вновь едина."
 YGwarGeo.4.a:0 "Единство, право и свобода!"
 YGwarGeo.5.t:0 "Германия объединилась!"
 YGwarGeo.5.d:0 "По всему Берлину проходят торжества: Западная и Восточная Германия официально объединились в единое государство в составе НАТО."
 YGwarGeo.5.a:0 "Порядок Холодной войны рушится."

 YGwarGeo.6.t:0 "Роспуск Варшавского договора"
 YGwarGeo.6.d:0 "На фоне смены правительств в Восточной Европе и вывода советских войск военная организация Варшавского договора утратила реальную силу."
 YGwarGeo.6.a:0 "Подписать Пражский протокол о роспуске."
 YGwarGeo.6.b:0 "Отказаться и удержать союз силой!"
 YGwarGeo.7.t:0 "Варшавский договор распущен"
 YGwarGeo.7.d:0 "Представители государств-участников в Праге официально объявили о прекращении действия Варшавского договора."
 YGwarGeo.7.a:0 "Исторический поворот в Европе."

 YGwarGeo.8.t:0 "Беловежские соглашения"
 YGwarGeo.8.d:0 "После провала августовского путча и парада суверенитетов лидеры России, Украины и Беларуси заявили о прекращении существования СССР."
 YGwarGeo.8.a:0 "Распустить Союз и провозгласить Российскую Федерацию."
 YGwarGeo.8.b:0 "Отвергнуть соглашения и удержать Союз силой!"
 YGwarGeo.9.t:0 "Распад Советского Союза"
 YGwarGeo.9.d:0 "Красный флаг спущен над Кремлём. На политической карте Евразии появились пятнадцать независимых государств."
 YGwarGeo.9.a:0 "Холодная война окончена."

 YGwarGeo.10.t:0 "Бархатный развод"
 YGwarGeo.10.d:0 "После мирных переговоров между Прагой и Братиславой руководство Чехословакии согласовало разделение федерации на два независимых государства."
 YGwarGeo.10.a:0 "Провести мирное разделение."
 YGwarGeo.10.b:0 "Сохранить федерацию любой ценой."
 YGwarGeo.11.t:0 "Мирный распад Чехословакии"
 YGwarGeo.11.d:0 "В резком контрасте с войной в Югославии Чехия и Словакия разделились без единого выстрела."
 YGwarGeo.11.a:0 "Редкий пример мирного перехода."

 YGwarGeo.12.t:0 "Независимость Эритреи"
 YGwarGeo.12.d:0 "После референдума под наблюдением ООН Эритрея официально провозгласила независимость на побережье Красного моря."
 YGwarGeo.12.a:0 "Признать суверенитет Эритреи."
 YGwarGeo.12.b:0 "Не отдавать порты Красного моря."
 YGwarGeo.13.t:0 "Эритрея обрела независимость"
 YGwarGeo.13.d:0 "Асмэра празднует обретение государственности, а Эфиопия лишается выхода к морю."
 YGwarGeo.13.a:0 "Новое государство на Красном море."

 YGwarGeo.14.t:0 "Косовский кризис и ультиматум в Рамбуйе"
 YGwarGeo.14.d:0 "Эскалация боёв в Косово и провал переговоров в Рамбуйе поставили НАТО на грань прямой воздушной операции на Балканах."
 YGwarGeo.14.a:0 "Выдвинуть ультиматум НАТО и готовить «Союзную силу»!"
 YGwarGeo.14.b:0 "Ограничиться дипломатическим давлением."
 YGwarGeo.15.t:0 "НАТО усиливает давление на Белград"
 YGwarGeo.15.d:0 "Авиация альянса перебрасывается на базы в Италии и Адриатике, напряжённость вокруг Косово достигла пика."
 YGwarGeo.15.a:0 "Балканы на пороге новой бури."
"""

def main():
    setup_factions()
    os.makedirs(EVENTS_DIR, exist_ok=True)
    with open(os.path.join(EVENTS_DIR, "YGwar_continental_events.txt"), "w", encoding="utf-8") as f:
        f.write(EVENTS_TXT)
    os.makedirs(LOC_EN, exist_ok=True)
    os.makedirs(LOC_RU, exist_ok=True)
    with open(os.path.join(LOC_EN, "YGwar_continental_events_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write(LOC_EN_YML)
    with open(os.path.join(LOC_RU, "YGwar_continental_events_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write(LOC_RU_YML)
    print("Configured NATO (14 members) & Warsaw Pact (7 members), SOV_RUSSIAN_FEDERATION flags, and 16 historical 1990-1999 events.")

if __name__ == "__main__":
    main()
