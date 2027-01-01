#!/usr/bin/env python3
"""
STAGE 5: Dated Yugoslav Wars Historical Event Chain (1991-1999)
Namespace: YGwarWar
Uses existing verified YGwar_secede_* effects and Stage 3 YGwar_spawn_republic_forces
so every seceding republic receives real states, cores, divisions & stockpiles.
AI follows historical path by default (ai_chance = 90..95); player can alter history.
Covers:
 1. Slovenia: June 25, 1991 Ten-Day War + July 7, 1991 Brioni Agreement
 2. Croatia: June 25, 1991 Independence + RSK Rebellion, Jan 1992 Vance Plan, Aug 1995 Operation Storm
 3. Macedonia: Sept 8, 1991 Peaceful Independence (or alt forceful hold)
 4. Bosnia: March 1992 Independence + RSB & HRZ, 1994 Washington Accord, Nov 1995 Dayton Agreement
 5. Kosovo: March 1998 KLA Uprising + March 1999 NATO Crisis + June 1999 Kumanovo Accord
Trilingual EN/RU/UK localisation (UTF-8 BOM).
"""
import os

MOD = "/home/antigravity/repos/YGwar"

EVENTS_TXT = """add_namespace = YGwarWar

############################################################
# 1. SLOVENIA: JUNE 25, 1991 — TEN-DAY WAR & BRIONI ACCORD
############################################################
country_event = {
\tid = YGwarWar.1
\ttitle = YGwarWar.1.t
\tdesc = YGwarWar.1.d
\tpicture = GFX_news_event_ygwar_balkans
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1991.6.24
\t\tNOT = { country_exists = SVN }
\t\tNOT = { has_country_flag = YGwar_federation_stabilized }
\t}
\tmean_time_to_happen = { days = 2 }

\t# Historical: Ten-Day War (JNA intervenes to hold border posts)
\toption = {
\t\tname = YGwarWar.1.a
\t\tai_chance = { factor = 90 }
\t\tset_country_flag = YGwar_dissolution_started
\t\tYGwar_secede_SVN_all = yes
\t\tSVN = { YGwar_spawn_republic_forces = yes }
\t\tdeclare_war_on = { target = SVN type = annex_everything }
\t\tset_global_flag = ygwar_slovenian_war_active
\t\tnews_event = { id = YGwarWar.2 days = 1 }
\t}

\t# Alt-history: Recognize Slovenia peacefully
\toption = {
\t\tname = YGwarWar.1.b
\t\tai_chance = { factor = 10 }
\t\tset_country_flag = YGwar_dissolution_started
\t\tYGwar_secede_SVN_all = yes
\t\tSVN = { YGwar_spawn_republic_forces = yes }
\t\tadd_stability = 0.04
\t\tnews_event = { id = YGwarWar.2 days = 1 }
\t}
}

news_event = {
\tid = YGwarWar.2
\ttitle = YGwarWar.2.t
\tdesc = YGwarWar.2.d
\tpicture = GFX_news_event_ygwar_balkans
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.2.a }
}

# July 7, 1991 — The Brioni Agreement
country_event = {
\tid = YGwarWar.3
\ttitle = YGwarWar.3.t
\tdesc = YGwarWar.3.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1991.7.6
\t\thas_war_with = SVN
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Sign Brioni Agreement & withdraw JNA from Slovenia
\toption = {
\t\tname = YGwarWar.3.a
\t\tai_chance = { factor = 90 }
\t\twhite_peace = SVN
\t\tset_global_flag = ygwar_brioni_signed
\t\tadd_political_power = 40
\t\tnews_event = { id = YGwarWar.4 days = 1 }
\t}

\t# Alt-history: Reject Brioni & push full JNA offensive into Ljubljana
\toption = {
\t\tname = YGwarWar.3.b
\t\tai_chance = { factor = 10 }
\t\tadd_war_support = 0.06
\t\tadd_stability = -0.05
\t\tadd_named_threat = { threat = 5 name = YGwarWar_brioni_rejected }
\t}
}

news_event = {
\tid = YGwarWar.4
\ttitle = YGwarWar.4.t
\tdesc = YGwarWar.4.d
\tpicture = GFX_news_event_ygwar_berlin
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.4.a }
}

############################################################
# 2. CROATIA: 1991-1995 — RSK, VANCE PLAN, OPERATION STORM
############################################################
country_event = {
\tid = YGwarWar.5
\ttitle = YGwarWar.5.t
\tdesc = YGwarWar.5.d
\tpicture = GFX_news_event_ygwar_adriatic
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1991.6.28
\t\tNOT = { country_exists = CRO }
\t\tNOT = { has_country_flag = YGwar_federation_stabilized }
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Croatia secedes, RSK breaks away in Krajina, war erupts
\toption = {
\t\tname = YGwarWar.5.a
\t\tai_chance = { factor = 92 }
\t\tset_country_flag = YGwar_dissolution_started
\t\tYGwar_secede_CRO_core = yes
\t\tYGwar_secede_RSK_all = yes
\t\tCRO = { YGwar_spawn_republic_forces = yes }
\t\tRSK = { YGwar_spawn_republic_forces = yes }
\t\tdeclare_war_on = { target = CRO type = annex_everything }
\t\tRSK = { declare_war_on = { target = CRO type = annex_everything } }
\t\tset_global_flag = ygwar_croatian_war_active
\t\tnews_event = { id = YGwarWar.6 days = 1 }
\t}

\t# Alt-history: Negotiated peaceful Croatian independence
\toption = {
\t\tname = YGwarWar.5.b
\t\tai_chance = { factor = 8 }
\t\tset_country_flag = YGwar_dissolution_started
\t\tYGwar_secede_CRO_all = yes
\t\tCRO = { YGwar_spawn_republic_forces = yes }
\t\tadd_stability = 0.04
\t\tnews_event = { id = YGwarWar.6 days = 1 }
\t}
}

news_event = {
\tid = YGwarWar.6
\ttitle = YGwarWar.6.t
\tdesc = YGwarWar.6.d
\tpicture = GFX_news_event_ygwar_adriatic
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.6.a }
}

# January 2, 1992 — The Vance Plan (Sarajevo Ceasefire & UNPROFOR)
country_event = {
\tid = YGwarWar.7
\ttitle = YGwarWar.7.t
\tdesc = YGwarWar.7.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = CRO
\t\tdate > 1992.1.2
\t\tOR = { has_war_with = YUG has_war_with = RSK }
\t}
\tmean_time_to_happen = { days = 4 }

\t# Historical: Accept Vance Plan ceasefire, JNA withdraws, RSK frozen under UNPA
\toption = {
\t\tname = YGwarWar.7.a
\t\tai_chance = { factor = 90 }
\t\tif = { limit = { has_war_with = YUG } white_peace = YUG }
\t\tif = { limit = { has_war_with = RSK } white_peace = RSK }
\t\tset_global_flag = ygwar_vance_plan_signed
\t\tadd_stability = 0.06
\t\tadd_political_power = 60
\t}

\t# Alt-history: Refuse ceasefire and keep fighting
\toption = {
\t\tname = YGwarWar.7.b
\t\tai_chance = { factor = 10 }
\t\tadd_war_support = 0.08
\t\tadd_stability = -0.04
\t}
}

# August 4, 1995 — Operation Storm (Oluja)
country_event = {
\tid = YGwarWar.8
\ttitle = YGwarWar.8.t
\tdesc = YGwarWar.8.d
\tpicture = GFX_news_event_ygwar_balkans
\tfire_only_once = yes
\ttrigger = {
\t\ttag = CRO
\t\tdate > 1995.8.3
\t\tcountry_exists = RSK
\t\tNOT = { has_war_with = RSK }
\t}
\tmean_time_to_happen = { days = 2 }

\t# Historical: Launch Operation Storm against RSK
\toption = {
\t\tname = YGwarWar.8.a
\t\tai_chance = { factor = 95 }
\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 6000 producer = CRO }
\t\tadd_equipment_to_stockpile = { type = yug_m84_equipment amount = 60 producer = CRO }
\t\tdeclare_war_on = { target = RSK type = annex_everything }
\t\tset_global_flag = ygwar_operation_storm_launched
\t\tnews_event = { id = YGwarWar.9 days = 1 }
\t}

\t# Alt-history: Pursue Z-4 Plan Autonomy Agreement
\toption = {
\t\tname = YGwarWar.8.b
\t\tai_chance = { factor = 5 }
\t\tadd_political_power = 80
\t\tadd_stability = 0.05
\t\tpuppet = RSK
\t}
}

news_event = {
\tid = YGwarWar.9
\ttitle = YGwarWar.9.t
\tdesc = YGwarWar.9.d
\tpicture = GFX_news_event_ygwar_balkans
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.9.a }
}

############################################################
# 3. MACEDONIA: SEPTEMBER 8, 1991 — PEACEFUL INDEPENDENCE
############################################################
country_event = {
\tid = YGwarWar.10
\ttitle = YGwarWar.10.t
\tdesc = YGwarWar.10.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1991.9.7
\t\tNOT = { country_exists = MAC }
\t\tNOT = { has_country_flag = YGwar_federation_stabilized }
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Peaceful withdrawal of JNA & Macedonian independence
\toption = {
\t\tname = YGwarWar.10.a
\t\tai_chance = { factor = 92 }
\t\tYGwar_secede_MAC_all = yes
\t\tMAC = { YGwar_spawn_republic_forces = yes }
\t\tadd_political_power = 30
\t\tset_global_flag = ygwar_macedonia_peaceful
\t}

\t# Alt-history: Refuse withdrawal and open a southern front
\toption = {
\t\tname = YGwarWar.10.b
\t\tai_chance = { factor = 8 }
\t\tYGwar_secede_MAC_all = yes
\t\tMAC = { YGwar_spawn_republic_forces = yes }
\t\tdeclare_war_on = { target = MAC type = annex_everything }
\t\tadd_stability = -0.05
\t}
}

############################################################
# 4. BOSNIA: 1992-1995 — RSB, HRZ, WASHINGTON & DAYTON
############################################################
country_event = {
\tid = YGwarWar.11
\ttitle = YGwarWar.11.t
\tdesc = YGwarWar.11.d
\tpicture = GFX_news_event_ygwar_balkans
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1992.3.2
\t\tNOT = { country_exists = BOS }
\t\tNOT = { has_country_flag = YGwar_federation_stabilized }
\t}
\tmean_time_to_happen = { days = 3 }

\t# Historical: Bosnia declares independence; RSB & HRZ emerge; Bosnian War begins
\toption = {
\t\tname = YGwarWar.11.a
\t\tai_chance = { factor = 92 }
\t\tYGwar_secede_BOS_core = yes
\t\tYGwar_secede_RSB_all = yes
\t\tYGwar_secede_HRZ_all = yes
\t\tBOS = { YGwar_spawn_republic_forces = yes }
\t\tRSB = { YGwar_spawn_republic_forces = yes }
\t\tHRZ = { YGwar_spawn_republic_forces = yes }
\t\tRSB = { declare_war_on = { target = BOS type = annex_everything } }
\t\tset_global_flag = ygwar_bosnian_war_active
\t\tnews_event = { id = YGwarWar.12 days = 1 }
\t}

\t# Alt-history: Lisbon Cutileiro Cantonization Peace Plan
\toption = {
\t\tname = YGwarWar.11.b
\t\tai_chance = { factor = 8 }
\t\tYGwar_secede_BOS_all = yes
\t\tBOS = { YGwar_spawn_republic_forces = yes }
\t\tadd_stability = 0.05
\t\tnews_event = { id = YGwarWar.12 days = 1 }
\t}
}

news_event = {
\tid = YGwarWar.12
\ttitle = YGwarWar.12.t
\tdesc = YGwarWar.12.d
\tpicture = GFX_news_event_ygwar_balkans
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.12.a }
}

# March 18, 1994 — Washington Agreement (Federation of BiH: BOS + HRZ peace/union)
country_event = {
\tid = YGwarWar.13
\ttitle = YGwarWar.13.t
\tdesc = YGwarWar.13.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = BOS
\t\tdate > 1994.3.18
\t\tcountry_exists = HRZ
\t}
\tmean_time_to_happen = { days = 5 }

\toption = {
\t\tname = YGwarWar.13.a
\t\tai_chance = { factor = 90 }
\t\tif = { limit = { has_war_with = HRZ } white_peace = HRZ }
\t\tannex_country = { target = HRZ transfer_troops = yes }
\t\tadd_stability = 0.06
\t\tset_global_flag = ygwar_washington_accord
\t}
\toption = {
\t\tname = YGwarWar.13.b
\t\tai_chance = { factor = 10 }
\t\tadd_war_support = 0.05
\t}
}

# November 21, 1995 — The Dayton Peace Agreement
country_event = {
\tid = YGwarWar.14
\ttitle = YGwarWar.14.t
\tdesc = YGwarWar.14.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = BOS
\t\tdate > 1995.11.20
\t\tOR = { has_war_with = RSB has_war_with = YUG has_war_with = SER }
\t}
\tmean_time_to_happen = { days = 4 }

\t# Historical: Sign Dayton Accords ending the Bosnian War
\toption = {
\t\tname = YGwarWar.14.a
\t\tai_chance = { factor = 90 }
\t\tif = { limit = { has_war_with = RSB } white_peace = RSB }
\t\tif = { limit = { has_war_with = YUG } white_peace = YUG }
\t\tif = { limit = { has_war_with = SER } white_peace = SER }
\t\tset_global_flag = ygwar_dayton_signed
\t\tadd_stability = 0.12
\t\tnews_event = { id = YGwarWar.15 days = 1 }
\t}

\t# Alt-history: Reject Dayton and continue fighting for total victory
\toption = {
\t\tname = YGwarWar.14.b
\t\tai_chance = { factor = 10 }
\t\tadd_war_support = 0.08
\t\tadd_stability = -0.06
\t}
}

news_event = {
\tid = YGwarWar.15
\ttitle = YGwarWar.15.t
\tdesc = YGwarWar.15.d
\tpicture = GFX_news_event_ygwar_berlin
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.15.a }
}

############################################################
# 5. KOSOVO: 1998-1999 — KLA UPRISING & KUMANOVO ACCORD
############################################################
country_event = {
\tid = YGwarWar.16
\ttitle = YGwarWar.16.t
\tdesc = YGwarWar.16.d
\tpicture = GFX_news_event_ygwar_kosovo
\tfire_only_once = yes
\ttrigger = {
\t\tOR = { tag = YUG tag = SER }
\t\tdate > 1998.3.5
\t\tNOT = { country_exists = KOS }
\t\tNOT = { has_country_flag = YGwar_federation_stabilized }
\t}
\tmean_time_to_happen = { days = 5 }

\t# Historical: KLA uprising escalates into Kosovo War
\toption = {
\t\tname = YGwarWar.16.a
\t\tai_chance = { factor = 90 }
\t\tYGwar_secede_KOS_all = yes
\t\tKOS = { YGwar_spawn_republic_forces = yes }
\t\tdeclare_war_on = { target = KOS type = annex_everything }
\t\tset_global_flag = ygwar_kosovo_war_active
\t\tnews_event = { id = YGwarWar.17 days = 1 }
\t}

\t# Alt-history: Restore broad Kosovo autonomy peacefully
\toption = {
\t\tname = YGwarWar.16.b
\t\tai_chance = { factor = 10 }
\t\tYGwar_secede_KOS_all = yes
\t\tpuppet = KOS
\t\tadd_stability = 0.04
\t\tadd_political_power = -80
\t}
}

news_event = {
\tid = YGwarWar.17
\ttitle = YGwarWar.17.t
\tdesc = YGwarWar.17.d
\tpicture = GFX_news_event_ygwar_kosovo
\tmajor = yes
\tis_triggered_only = yes
\toption = { name = YGwarWar.17.a }
}

# June 9, 1999 — Kumanovo Military Technical Agreement (UNMIK / KFOR)
country_event = {
\tid = YGwarWar.18
\ttitle = YGwarWar.18.t
\tdesc = YGwarWar.18.d
\tpicture = GFX_news_event_ygwar_kosovo
\tfire_only_once = yes
\ttrigger = {
\t\tOR = { tag = YUG tag = SER }
\t\tdate > 1999.6.9
\t\thas_war_with = KOS
\t}
\tmean_time_to_happen = { days = 4 }

\toption = {
\t\tname = YGwarWar.18.a
\t\tai_chance = { factor = 88 }
\t\twhite_peace = KOS
\t\tif = { limit = { has_war_with = ENG } white_peace = ENG }
\t\tset_global_flag = ygwar_kumanovo_signed
\t\tadd_stability = 0.06
\t}
\toption = {
\t\tname = YGwarWar.18.b
\t\tai_chance = { factor = 12 }
\t\tadd_war_support = 0.10
\t\tadd_stability = -0.08
\t}
}
"""

LOC_EN = """l_english:
 YGwarWar_brioni_rejected:0 "Rejection of Brioni Agreement"
 YGwarWar.1.t:0 "Slovenian Independence & the Ten-Day War"
 YGwarWar.1.d:0 "On June 25, 1991, Slovenia declared independence and seized federal border crossings. JNA armored columns stand poised to intervene."
 YGwarWar.1.a:0 "Order the JNA to secure the Slovenian border posts!"
 YGwarWar.1.b:0 "Allow Slovenia to leave peacefully."
 YGwarWar.2.t:0 "War Erupts in Slovenia"
 YGwarWar.2.d:0 "Clashes between JNA armored columns and Slovenian Territorial Defense units mark the first armed conflict of Yugoslavia's breakup."
 YGwarWar.2.a:0 "The powder keg has ignited."
 YGwarWar.3.t:0 "The Brioni Agreement (July 1991)"
 YGwarWar.3.d:0 "European Community mediators have drafted the Brioni Agreement: a three-month moratorium and withdrawal of JNA forces from Slovenia."
 YGwarWar.3.a:0 "Sign the Brioni Agreement and withdraw JNA units."
 YGwarWar.3.b:0 "Reject the accord and escalate the offensive!"
 YGwarWar.4.t:0 "Brioni Agreement Signed"
 YGwarWar.4.d:0 "Belgrade and Ljubljana have signed the Brioni Accord, ending the Ten-Day War in Slovenia as attention shifts violently to Croatia."
 YGwarWar.4.a:0 "A brief pause before a wider storm."
 YGwarWar.5.t:0 "Croatian Independence & Krajina Rebellion"
 YGwarWar.5.d:0 "Croatia has proclaimed sovereignty while Serb-majority Krajina establishes the Republic of Serbian Krajina (RSK). Fighting is erupting across Slavonia and Dalmatia."
 YGwarWar.5.a:0 "Back the RSK and march to hold Yugoslav territory!"
 YGwarWar.5.b:0 "Negotiate a peaceful settlement with Zagreb."
 YGwarWar.6.t:0 "The Croatian War of Independence"
 YGwarWar.6.d:0 "Full-scale war has engulfed Croatia as Vukovar, Osijek, and Krajina become fierce battlegrounds between Croatian forces, the RSK, and the JNA."
 YGwarWar.6.a:0 "The Adriatic coast is aflame."
 YGwarWar.7.t:0 "The Vance Plan (January 1992)"
 YGwarWar.7.d:0 "UN envoy Cyrus Vance proposes an immediate ceasefire, JNA withdrawal from Croatia, and UNPROFOR peacekeeping zones in Krajina."
 YGwarWar.7.a:0 "Sign the Vance Plan ceasefire."
 YGwarWar.7.b:0 "Reject the ceasefire and push on!"
 YGwarWar.8.t:0 "Operation Storm (August 1995)"
 YGwarWar.8.d:0 "Rebuilt and rearmed Croatian Guards brigades stand ready along the Krajina perimeter to launch Operation Storm (Oluja) and reclaim Knin."
 YGwarWar.8.a:0 "Launch Operation Storm!"
 YGwarWar.8.b:0 "Offer the Z-4 Autonomy Plan instead."
 YGwarWar.9.t:0 "Croatia Launches Operation Storm"
 YGwarWar.9.d:0 "Croatian armored and infantry brigades have launched a massive coordinated offensive across Krajina toward Knin."
 YGwarWar.9.a:0 "A decisive turning point in the Balkans."
 YGwarWar.10.t:0 "Macedonian Independence Referendum (September 1991)"
 YGwarWar.10.d:0 "Voters in Macedonia have overwhelmingly backed independence. Skopje requests a peaceful, orderly withdrawal of JNA garrisons."
 YGwarWar.10.a:0 "Withdraw peacefully and recognize Macedonia."
 YGwarWar.10.b:0 "Refuse withdrawal — hold Macedonia by force!"
 YGwarWar.11.t:0 "Bosnian Independence & Outbreak of the Bosnian War"
 YGwarWar.11.d:0 "Following the March 1992 referendum, Bosnia and Herzegovina declares independence. Bosnian Serbs proclaim Republika Srpska (RSB) while Croats organize Herceg-Bosna (HRZ)."
 YGwarWar.11.a:0 "Bosnia descends into three-way war!"
 YGwarWar.11.b:0 "Accept the Lisbon Cantonization Peace Plan."
 YGwarWar.12.t:0 "The Bosnian War Begins"
 YGwarWar.12.d:0 "Shelling echoes across Sarajevo and the Drina valley as Bosnia and Herzegovina fractures into the bloodiest European conflict since 1945."
 YGwarWar.12.a:0 "Darkness falls over Sarajevo."
 YGwarWar.13.t:0 "The Washington Agreement (March 1994)"
 YGwarWar.13.d:0 "International mediators broker the Washington Agreement uniting Bosniak and Bosnian Croat (HRZ) territories into the Federation of Bosnia and Herzegovina."
 YGwarWar.13.a:0 "Sign the Washington Agreement and unite forces."
 YGwarWar.13.b:0 "Reject unification."
 YGwarWar.14.t:0 "The Dayton Peace Agreement (November 1995)"
 YGwarWar.14.d:0 "After three and a half years of devastating war, leaders meet at Dayton to sign a comprehensive peace accord halting hostilities across Bosnia."
 YGwarWar.14.a:0 "Sign the Dayton Peace Agreement."
 YGwarWar.14.b:0 "Continue the war for total victory!"
 YGwarWar.15.t:0 "Dayton Accords End the Bosnian War"
 YGwarWar.15.d:0 "Guns fall silent across Bosnia and Herzegovina as the Dayton Peace Agreement takes effect."
 YGwarWar.15.a:0 "Peace returns to a scarred land."
 YGwarWar.16.t:0 "The Kosovo Uprising (1998)"
 YGwarWar.16.d:0 "Armed clashes between the Kosovo Liberation Army (KLA) and Serbian MUP/Army forces in Drenica have ignited open insurgency across Kosovo."
 YGwarWar.16.a:0 "Launch full security operations to crush the uprising!"
 YGwarWar.16.b:0 "Grant broad Kosovo autonomy to avert war."
 YGwarWar.17.t:0 "War Erupts in Kosovo"
 YGwarWar.17.d:0 "Heavy fighting across Kosovo draws urgent warnings from NATO capitals as another Balkan war unfolds."
 YGwarWar.17.a:0 "The decade ends as it began—in fire."
 YGwarWar.18.t:0 "The Kumanovo Agreement (June 1999)"
 YGwarWar.18.d:0 "Following months of conflict and NATO airstrikes, military commanders negotiate the Kumanovo Agreement establishing a ceasefire and KFOR peacekeeping deployment."
 YGwarWar.18.a:0 "Sign the Kumanovo Agreement."
 YGwarWar.18.b:0 "Defy the ultimatum and fight on!"
"""

LOC_RU = """l_russian:
 YGwarWar_brioni_rejected:0 "Отказ от Брионского соглашения"
 YGwarWar.1.t:0 "Независимость Словении и Десятидневная война"
 YGwarWar.1.d:0 "25 июня 1991 года Словения провозгласила независимость и заняла пограничные посты. Колонны ЮНА готовы к выдвижению."
 YGwarWar.1.a:0 "Приказать ЮНА вернуть контроль над границей!"
 YGwarWar.1.b:0 "Позволить Словении уйти мирно."
 YGwarWar.2.t:0 "Началась война в Словении"
 YGwarWar.2.d:0 "Столкновения частей ЮНА с территориальной обороной Словении открыли череду югославских войн."
 YGwarWar.2.a:0 "Пороховая бочка взорвалась."
 YGwarWar.3.t:0 "Брионское соглашение (июль 1991)"
 YGwarWar.3.d:0 "Посредники ЕС подготовили Брионское соглашение о моратории и выводе частей ЮНА из Словении."
 YGwarWar.3.a:0 "Подписать Брионское соглашение и вывести войска."
 YGwarWar.3.b:0 "Отвергнуть соглашение и продолжить наступление!"
 YGwarWar.4.t:0 "Подписано Брионское соглашение"
 YGwarWar.4.d:0 "Белград и Любляна прекратили Десятидневную войну, но кризис стремительно перекидывается на Хорватию."
 YGwarWar.4.a:0 "Короткая передышка перед большой бурей."
 YGwarWar.5.t:0 "Независимость Хорватии и восстание в Краине"
 YGwarWar.5.d:0 "Хорватия провозглашает суверенитет, а сербская Краина создаёт Республику Сербская Краина (РСК)."
 YGwarWar.5.a:0 "Поддержать РСК и удержать югославские земли!"
 YGwarWar.5.b:0 "Договориться о мирном выходе Хорватии."
 YGwarWar.6.t:0 "Война в Хорватии"
 YGwarWar.6.d:0 "Полномасштабные бои охватили Славонию, Вуковар и Далмацию между силами Хорватии, РСК и ЮНА."
 YGwarWar.6.a:0 "Адриатика охвачена огнём."
 YGwarWar.7.t:0 "План Венса (январь 1992)"
 YGwarWar.7.d:0 "Посланник ООН Сайрус Вэнс предлагает прекращение огня, вывод ЮНА и ввод миротворцев UNPROFOR в Краину."
 YGwarWar.7.a:0 "Подписать перемирие по плану Венса."
 YGwarWar.7.b:0 "Отвергнуть перемирие и продолжить войну!"
 YGwarWar.8.t:0 "Операция «Буря» (август 1995)"
 YGwarWar.8.d:0 "Перевооружённые хорватские гвардейские бригады готовы начать операцию «Буря» для возвращения Книна."
 YGwarWar.8.a:0 "Начать операцию «Буря»!"
 YGwarWar.8.b:0 "Предложить план автономии Z-4."
 YGwarWar.9.t:0 "Хорватия начала операцию «Буря»"
 YGwarWar.9.d:0 "Хорватские войска перешли в массированное наступление на Книн и позиции РСК."
 YGwarWar.9.a:0 "Переломный момент войны."
 YGwarWar.10.t:0 "Референдум в Македонии (сентябрь 1991)"
 YGwarWar.10.d:0 "Жители Македонии проголосовали за независимость. Скопье просит мирно вывести гарнизоны ЮНА."
 YGwarWar.10.a:0 "Мирно вывести войска и признать Македонию."
 YGwarWar.10.b:0 "Отказаться от вывода — удержать Македонию силой!"
 YGwarWar.11.t:0 "Независимость Боснии и начало Боснийской войны"
 YGwarWar.11.d:0 "После референдума Босния и Герцеговина провозглашает независимость. Возникают Республика Сербская (RSB) и Герцег-Босна (HRZ)."
 YGwarWar.11.a:0 "Босния погружается в войну!"
 YGwarWar.11.b:0 "Принять Лиссабонский план кантонизации."
 YGwarWar.12.t:0 "Началась Боснийская война"
 YGwarWar.12.d:0 "Вокруг Сараево и в долине Дрины гремят залпы — начинается самый кровопролитный конфликт в Европе после 1945 года."
 YGwarWar.12.a:0 "Тьма сгущается над Сараево."
 YGwarWar.13.t:0 "Вашингтонское соглашение (март 1994)"
 YGwarWar.13.d:0 "Международные посредники предлагают объединить силы Боснии и Герцег-Босны в Федерацию БиГ."
 YGwarWar.13.a:0 "Подписать Вашингтонское соглашение."
 YGwarWar.13.b:0 "Отказаться от объединения."
 YGwarWar.14.t:0 "Дейтонское соглашение (ноябрь 1995)"
 YGwarWar.14.d:0 "После трёх с половиной лет разрушительной войны стороны готовы подписать мир в Дейтоне."
 YGwarWar.14.a:0 "Подписать Дейтонский мир."
 YGwarWar.14.b:0 "Отвергнуть мир и сражаться до конца!"
 YGwarWar.15.t:0 "Дейтонский мир завершил войну в Боснии"
 YGwarWar.15.d:0 "Орудия замолкают по всей Боснии и Герцеговине."
 YGwarWar.15.a:0 "Долгожданный мир на израненной земле."
 YGwarWar.16.t:0 "Восстание в Косово (1998)"
 YGwarWar.16.d:0 "Бои между отрядами АОК и силами МВД и армии в Дренице перерастают в открытую войну в Косово."
 YGwarWar.16.a:0 "Начать полномасштабную операцию в Косово!"
 YGwarWar.16.b:0 "Предоставить широкую автономию ради мира."
 YGwarWar.17.t:0 "Вспыхнула война в Косово"
 YGwarWar.17.d:0 "Ожесточённые бои в Косово вызывают резкую реакцию в столицах НАТО."
 YGwarWar.17.a:0 "Десятилетие заканчивается в огне."
 YGwarWar.18.t:0 "Кумановское соглашение (июнь 1999)"
 YGwarWar.18.d:0 "После месяцев боёв и авиаударов НАТО стороны согласуют Кумановское перемирие и ввод KFOR."
 YGwarWar.18.a:0 "Подписать Кумановское соглашение."
 YGwarWar.18.b:0 "Отвергнуть ультиматум и продолжить бой!"
"""

LOC_UK = """l_ukrainian:
 YGwarWar_brioni_rejected:0 "Відмова від Бріонської угоди"
 YGwarWar.1.t:0 "Незалежність Словенії та Десятиденна війна"
 YGwarWar.1.d:0 "25 червня 1991 року Словенія проголосила незалежність і взяла під контроль прикордонні пости. Бронеколони ЮНА готові до втручання."
 YGwarWar.1.a:0 "Наказати ЮНА повернути контроль над кордонами!"
 YGwarWar.1.b:0 "Дозволити Словенії вийти мирно."
 YGwarWar.2.t:0 "Почалася війна в Словенії"
 YGwarWar.2.d:0 "Бої між колонами ЮНА та Територіальною обороною Словенії розпочали низку югославських воєн."
 YGwarWar.2.a:0 "Порохова бочка вибухнула."
 YGwarWar.3.t:0 "Бріонська угода (липень 1991)"
 YGwarWar.3.d:0 "Посередники ЄС підготували Бріонську угоду про тримісячний мораторій і виведення ЮНА зі Словенії."
 YGwarWar.3.a:0 "Підписати Бріонську угоду та вивести війська."
 YGwarWar.3.b:0 "Відкинути угоду й посилити наступ!"
 YGwarWar.4.t:0 "Підписано Бріонську угоду"
 YGwarWar.4.d:0 "Белград і Любляна завершили Десятиденну війну, але вогонь стрімко перекидається на Хорватію."
 YGwarWar.4.a:0 "Коротка пауза перед більшою бурею."
 YGwarWar.5.t:0 "Незалежність Хорватії та повстання в Країні"
 YGwarWar.5.d:0 "Хорватія проголошує суверенітет, а сербська Країна утворює Республіку Сербську Країну (РСК). Спалахують бої в Славонії та Далмації."
 YGwarWar.5.a:0 "Підтримати РСК і втримати югославські землі!"
 YGwarWar.5.b:0 "Домовитися про мирний вихід Хорватії."
 YGwarWar.6.t:0 "Війна за незалежність Хорватії"
 YGwarWar.6.d:0 "Повномасштабна війна охопила Хорватію: Вуковар, Осієк і Країна стали ареною запеклих боїв."
 YGwarWar.6.a:0 "Узбережжя Адріатики у вогні."
 YGwarWar.7.t:0 "План Венса (січень 1992)"
 YGwarWar.7.d:0 "Посланець ООН Сайрус Венс пропонує перемир’я, виведення ЮНА та розгортання миротворців UNPROFOR у Країні."
 YGwarWar.7.a:0 "Підписати перемир’я за планом Венса."
 YGwarWar.7.b:0 "Відкинути перемир’я й продовжити бої!"
 YGwarWar.8.t:0 "Операція «Буря» (серпень 1995)"
 YGwarWar.8.d:0 "Оновлені хорватські гвардійські бригади готові розпочати вирішальну операцію «Буря» (Oluja) на Кнін."
 YGwarWar.8.a:0 "Розпочати операцію «Буря»!"
 YGwarWar.8.b:0 "Запропонувати план автономії Z-4."
 YGwarWar.9.t:0 "Хорватія розпочала операцію «Буря»"
 YGwarWar.9.d:0 "Хорватські війська перейшли в масштабний наступ по всьому периметру Країни на Кнін."
 YGwarWar.9.a:0 "Вирішальний перелом війни."
 YGwarWar.10.t:0 "Референдум у Македонії (вересень 1991)"
 YGwarWar.10.d:0 "Громадяни Македонії проголосували за незалежність. Скоп’є просить мирно вивести гарнізони ЮНА."
 YGwarWar.10.a:0 "Мирно вивести ЮНА та визнати Македонію."
 YGwarWar.10.b:0 "Відмовитися від виведення — утримати Македонію силою!"
 YGwarWar.11.t:0 "Незалежність Боснії та початок Боснійської війни"
 YGwarWar.11.d:0 "Після березневого референдуму Боснія і Герцеговина проголошує незалежність. Постають Республіка Сербська (RSB) та Герцег-Босна (HRZ)."
 YGwarWar.11.a:0 "Боснія поринає у тристоронню війну!"
 YGwarWar.11.b:0 "Прийняти Лісабонський план кантонізації."
 YGwarWar.12.t:0 "Почалася Боснійська війна"
 YGwarWar.12.d:0 "Обстріли лунають над Сараєво та долиною Дрини — починається найкривавіший конфлікт у Європі з 1945 року."
 YGwarWar.12.a:0 "Темрява опускається на Сараєво."
 YGwarWar.13.t:0 "Вашингтонська угода (березень 1994)"
 YGwarWar.13.d:0 "Міжнародні посередники пропонують об’єднати Боснію та Герцег-Босну у Федерацію БіГ."
 YGwarWar.13.a:0 "Підписати Вашингтонську угоду й об’єднати сили."
 YGwarWar.13.b:0 "Відмовитися від об’єднання."
 YGwarWar.14.t:0 "Дейтонська мирна угода (листопад 1995)"
 YGwarWar.14.d:0 "Після трьох із половиною років руйнівної війни лідери збираються в Дейтоні для підписання миру."
 YGwarWar.14.a:0 "Підписати Дейтонську угоду."
 YGwarWar.14.b:0 "Відкинути мир і битися до кінця!"
 YGwarWar.15.t:0 "Дейтонські угоди завершили Боснійську війну"
 YGwarWar.15.d:0 "Гармати замовкають по всій Боснії і Герцеговині."
 YGwarWar.15.a:0 "Мир повертається на зранену землю."
 YGwarWar.16.t:0 "Косовське повстання (1998)"
 YGwarWar.16.d:0 "Сутички між Армією визволення Косова (АОК) і силами МВС та армії в Дрениці переросли у відкриту війну."
 YGwarWar.16.a:0 "Розпочати повномасштабну операцію в Косово!"
 YGwarWar.16.b:0 "Повернути широку автономію Косово заради миру."
 YGwarWar.17.t:0 "Спалахнула війна в Косово"
 YGwarWar.17.d:0 "Запеклі бої в Косово викликають різкі попередження зі столиць НАТО."
 YGwarWar.17.a:0 "Десятиліття завершується так само, як почалося — у вогні."
 YGwarWar.18.t:0 "Кумановська угода (червень 1999)"
 YGwarWar.18.d:0 "Після місяців боїв і авіаударів НАТО сторони погоджують Кумановське перемир’я та введення сил KFOR."
 YGwarWar.18.a:0 "Підписати Кумановську угоду."
 YGwarWar.18.b:0 "Відкинути ультиматум і продовжити боротьбу!"
"""

def main():
    with open(os.path.join(MOD, "events/YGwar_wars_timeline.txt"), "w", encoding="utf-8") as f:
        f.write(EVENTS_TXT)
    for lang, body in (("english", LOC_EN), ("russian", LOC_RU), ("ukrainian", LOC_UK)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_wars_timeline_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write(body)
    print("Stage 5 complete: 18 dated Yugoslav Wars events (Slovenia/Brioni, Croatia/RSK/Vance/Storm, Macedonia, Bosnia/RSB/HRZ/Washington/Dayton, Kosovo 1998-99) + EN/RU/UK loc.")

if __name__ == "__main__":
    main()
