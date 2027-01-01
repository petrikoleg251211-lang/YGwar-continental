#!/usr/bin/env python3
"""
Step 46: Scripted Peace Deals (Kaiserreich/TFR style) + Deep 1990s Historical & Alt-History Event Chains.
- Creates `common/decisions/categories/YGwar_scripted_peace_cat.txt` and
  `common/decisions/YGwar_scripted_peace_decisions.txt` (7 regional peace/ceasefire settlements:
  Dayton Accords, Vance-Erdut Croatia Peace, Safwan Gulf War Ceasefire, Bishkek Karabakh Truce,
  Dniestr Transnistria Truce, Caucasus Ceasefire, Khasavyurt Chechnya Accord).
- Creates `events/YGwar_1990s_expanded_events.txt` (namespace `YGwarEra`) with rich 1990s event chains:
  * USSR August 1991 GKChP Coup (branching alt-history: USSR survives vs historical collapse)
  * 1993 Russian Constitutional Crisis
  * Ukraine 1991-1994: Third-Largest Nuclear Arsenal (Keep vs Budapest), Sevastopol Black Sea Fleet Standoff,
    1994 Presidential Election
  * Balkans 1990-1998: 14th SKJ Congress Walkout, Log Revolution in Knin, Siege of Sarajevo,
    Operation Storm (Oluja), Kosovo Escalation
  * Europe & Middle East: Maastricht Treaty (EU Founding 1992), Oslo Accords (1993),
    NATO Eastern Enlargement (1997-1999), 1990 Gulf Oil Shock
- Writes complete EN / RU / UK localisation for every decision and event.
Idempotent: safe to re-run.
"""
import os

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PEACE_CAT_TXT = """YGwar_scripted_peace_cat = {
	icon = decision_category_generic_political_actions
	priority = 90
	allowed = { always = yes }
	visible = { has_war = yes }
}
"""

PEACE_DEC_TXT = """YGwar_scripted_peace_cat = {

	YGwar_peace_dayton_accords = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = BOS tag = SER tag = RSB tag = CRO }
			OR = {
				has_war_with = BOS
				has_war_with = RSB
				has_war_with = SER
			}
		}
		available = {
			date > 1993.6.1
		}
		cost = 35
		fire_only_once = yes
		ai_will_do = {
			factor = 1
			modifier = { add = 20 date > 1995.10.1 }
		}
		complete_effect = {
			every_country = {
				limit = {
					OR = { tag = BOS tag = RSB tag = SER tag = CRO tag = HRZ tag = YUG }
					has_war_with = ROOT
				}
				white_peace = ROOT
			}
			if = { limit = { country_exists = BOS country_exists = RSB BOS = { has_war_with = RSB } } BOS = { white_peace = RSB } }
			if = { limit = { country_exists = BOS country_exists = SER BOS = { has_war_with = SER } } BOS = { white_peace = SER } }
			if = { limit = { country_exists = BOS country_exists = HRZ BOS = { has_war_with = HRZ } } BOS = { white_peace = HRZ } }
			add_stability = 0.08
			add_political_power = 50
			set_global_flag = ygwar_dayton_signed
			news_event = { id = YGwarEra.100 days = 1 }
		}
	}

	YGwar_peace_erdut_croatia = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = CRO tag = RSK tag = SER }
			OR = { has_war_with = RSK has_war_with = CRO }
		}
		available = {
			date > 1992.6.1
		}
		cost = 30
		fire_only_once = yes
		ai_will_do = {
			factor = 1
			modifier = { add = 15 date > 1995.8.1 }
		}
		complete_effect = {
			if = { limit = { country_exists = CRO country_exists = RSK CRO = { has_war_with = RSK } } CRO = { white_peace = RSK } }
			if = { limit = { country_exists = CRO country_exists = SER CRO = { has_war_with = SER } } CRO = { white_peace = SER } }
			if = { limit = { country_exists = CRO country_exists = YUG CRO = { has_war_with = YUG } } CRO = { white_peace = YUG } }
			add_stability = 0.06
			set_global_flag = ygwar_erdut_signed
			news_event = { id = YGwarEra.101 days = 1 }
		}
	}

	YGwar_peace_safwan_gulf = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = ENG tag = SAU tag = IRQ }
			has_global_flag = ygwar_gulf_war_started
			OR = { has_war_with = IRQ has_war_with = ENG has_war_with = SAU }
		}
		available = {
			date > 1991.3.1
			OR = {
				NOT = { IRQ = { controls_state = 697 } }
				date > 1991.8.1
			}
		}
		cost = 30
		fire_only_once = yes
		ai_will_do = {
			factor = 5
			modifier = { add = 25 NOT = { IRQ = { controls_state = 697 } } }
		}
		complete_effect = {
			if = {
				limit = { NOT = { country_exists = KUW } }
				KUW = {
					transfer_state = 697
					transfer_state = 698
				}
			}
			else = {
				KUW = {
					if = { limit = { NOT = { owns_state = 697 } } transfer_state = 697 }
					if = { limit = { NOT = { owns_state = 698 } } transfer_state = 698 }
				}
			}
			every_country = {
				limit = { has_war_with = IRQ }
				white_peace = IRQ
			}
			set_global_flag = ygwar_gulf_war_ended
			add_stability = 0.05
			news_event = { id = YGwarEra.102 days = 1 }
		}
	}

	YGwar_peace_bishkek_karabakh = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = AZR tag = NGK tag = ARM }
			OR = { has_war_with = NGK has_war_with = AZR }
		}
		available = { date > 1993.6.1 }
		cost = 25
		fire_only_once = yes
		ai_will_do = {
			factor = 1
			modifier = { add = 20 date > 1994.5.1 }
		}
		complete_effect = {
			if = { limit = { AZR = { has_war_with = NGK } } AZR = { white_peace = NGK } }
			if = { limit = { AZR = { has_war_with = ARM } } AZR = { white_peace = ARM } }
			add_stability = 0.05
			news_event = { id = YGwarEra.103 days = 1 }
		}
	}

	YGwar_peace_dniestr_truce = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = MOL tag = PMR }
			OR = { has_war_with = PMR has_war_with = MOL }
		}
		available = { date > 1992.7.1 }
		cost = 25
		fire_only_once = yes
		ai_will_do = { factor = 15 }
		complete_effect = {
			if = { limit = { MOL = { has_war_with = PMR } } MOL = { white_peace = PMR } }
			add_stability = 0.05
			news_event = { id = YGwarEra.104 days = 1 }
		}
	}

	YGwar_peace_caucasus_ceasefire = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = GEO tag = ABK tag = SOS }
			OR = { has_war_with = ABK has_war_with = SOS has_war_with = GEO }
		}
		available = { date > 1993.6.1 }
		cost = 25
		fire_only_once = yes
		ai_will_do = { factor = 15 }
		complete_effect = {
			if = { limit = { GEO = { has_war_with = ABK } } GEO = { white_peace = ABK } }
			if = { limit = { GEO = { has_war_with = SOS } } GEO = { white_peace = SOS } }
			add_stability = 0.05
			news_event = { id = YGwarEra.105 days = 1 }
		}
	}

	YGwar_peace_khasavyurt_chechnya = {
		icon = decision_generic_political_pressure
		visible = {
			OR = { tag = SOV tag = RUS tag = CHE }
			OR = { has_war_with = CHE has_war_with = SOV has_war_with = RUS }
		}
		available = { date > 1995.8.1 }
		cost = 30
		fire_only_once = yes
		ai_will_do = {
			factor = 1
			modifier = { add = 20 date > 1996.8.1 }
		}
		complete_effect = {
			if = { limit = { SOV = { has_war_with = CHE } } SOV = { white_peace = CHE } }
			if = { limit = { RUS = { has_war_with = CHE } } RUS = { white_peace = CHE } }
			add_stability = 0.06
			news_event = { id = YGwarEra.106 days = 1 }
		}
	}
}
"""

EVENTS_TXT = """add_namespace = YGwarEra

#########################################################
# 1. AUGUST 1991 — SOVIET AUGUST COUP (GKChP BRANCH)
#########################################################
country_event = {
	id = YGwarEra.1
	title = YGwarEra.1.t
	desc = YGwarEra.1.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		tag = SOV
		date > 1991.8.18
		NOT = { has_global_flag = ygwar_ussr_dissolved }
	}
	mean_time_to_happen = { days = 2 }

	# Historical: Coup fails, Yeltsin rallies Moscow
	option = {
		name = YGwarEra.1.a
		ai_chance = {
			factor = 90
			modifier = { factor = 0 has_game_rule = { rule = YGWAR_SOV_FATE_PATH option = SOV_GKCHP_SURVIVAL } }
		}
		add_stability = -0.08
		add_popularity = { ideology = democratic popularity = 0.20 }
		if = {
			limit = { has_power_balance = { id = SOV_union_bop } }
			add_power_balance_value = { id = SOV_union_bop value = 0.45 }
		}
		set_global_flag = ygwar_gkchp_failed
		news_event = { id = YGwarEra.2 days = 1 }
	}

	# Alt-History: GKChP secures Moscow, USSR survives under hardliners!
	option = {
		name = YGwarEra.1.b
		ai_chance = {
			factor = 10
			modifier = { add = 100 has_game_rule = { rule = YGWAR_SOV_FATE_PATH option = SOV_GKCHP_SURVIVAL } }
		}
		set_global_flag = ygwar_gkchp_victory
		add_stability = -0.15
		add_war_support = 0.15
		add_political_power = -100
		add_popularity = { ideology = communism popularity = 0.25 }
		if = {
			limit = { has_power_balance = { id = SOV_union_bop } }
			add_power_balance_value = { id = SOV_union_bop value = -0.60 }
		}
		news_event = { id = YGwarEra.2 days = 1 }
	}
}

news_event = {
	id = YGwarEra.2
	title = YGwarEra.2.t
	desc = YGwarEra.2.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.2.a }
}

# October 1993 — Russian Constitutional Crisis
country_event = {
	id = YGwarEra.3
	title = YGwarEra.3.t
	desc = YGwarEra.3.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		tag = SOV
		has_global_flag = ygwar_ussr_dissolved
		date > 1993.10.2
	}
	mean_time_to_happen = { days = 3 }

	option = {
		name = YGwarEra.3.a
		ai_chance = { factor = 80 }
		add_stability = -0.06
		add_political_power = 100
		add_popularity = { ideology = democratic popularity = 0.12 }
	}
	option = {
		name = YGwarEra.3.b
		ai_chance = { factor = 20 }
		add_stability = 0.04
		add_political_power = -60
		add_popularity = { ideology = communism popularity = 0.15 }
	}
}

#########################################################
# 2. UKRAINE 1991-1994 — NUCLEAR ARSENAL, CRIMEA FLEET & ELECTION
#########################################################
country_event = {
	id = YGwarEra.5
	title = YGwarEra.5.t
	desc = YGwarEra.5.d
	picture = GFX_report_event_generic_sign_treaty2
	fire_only_once = yes
	trigger = {
		tag = UKR
		country_exists = UKR
		date > 1992.4.1
	}
	mean_time_to_happen = { days = 15 }

	# Historical: Budapest Memorandum & Denuclearization
	option = {
		name = YGwarEra.5.a
		ai_chance = { factor = 75 }
		add_stability = 0.06
		add_political_power = 80
		random_owned_controlled_state = {
			limit = { is_core_of = UKR }
			add_extra_state_shared_building_slots = 2
			add_building_construction = { type = industrial_complex level = 2 instant_build = yes }
		}
		add_opinion_modifier = { target = ENG modifier = large_increase }
		add_opinion_modifier = { target = GER modifier = large_increase }
		add_opinion_modifier = { target = FRA modifier = large_increase }
		if = { limit = { has_power_balance = { id = UKR_geopolitics_bop } } add_power_balance_value = { id = UKR_geopolitics_bop value = 0.25 } }
		set_country_flag = ukr_signed_budapest
	}

	# Alt-History: Retain the Third-Largest Nuclear Deterrent!
	option = {
		name = YGwarEra.5.b
		ai_chance = { factor = 25 }
		add_war_support = 0.15
		add_stability = -0.05
		army_experience = 40
		add_tech_bonus = { name = YGwarEra.5.b bonus = 1.0 uses = 2 category = nuclear }
		if = { limit = { has_power_balance = { id = UKR_geopolitics_bop } } add_power_balance_value = { id = UKR_geopolitics_bop value = 0.35 } }
		set_country_flag = ukr_kept_nukes
		news_event = { id = YGwarEra.8 days = 2 }
	}
}

news_event = {
	id = YGwarEra.8
	title = YGwarEra.8.t
	desc = YGwarEra.8.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.8.a }
}

# Sevastopol & Black Sea Fleet Standoff (Crimea = 1108)
country_event = {
	id = YGwarEra.6
	title = YGwarEra.6.t
	desc = YGwarEra.6.d
	picture = GFX_report_event_generic_sign_treaty1
	fire_only_once = yes
	trigger = {
		tag = UKR
		owns_state = 1108
		date > 1992.6.1
	}
	mean_time_to_happen = { days = 20 }

	option = {
		name = YGwarEra.6.a
		ai_chance = { factor = 75 }
		navy_experience = 35
		add_stability = 0.05
		1108 = {
			add_extra_state_shared_building_slots = 2
			add_building_construction = { type = dockyard level = 2 instant_build = yes }
		}
	}
	option = {
		name = YGwarEra.6.b
		ai_chance = { factor = 25 }
		navy_experience = 60
		add_war_support = 0.08
		add_equipment_to_stockpile = { type = convoy amount = 30 producer = UKR }
		SOV = { add_opinion_modifier = { target = UKR modifier = medium_decrease } }
	}
}

# July 1994 — Ukrainian Presidential Election
country_event = {
	id = YGwarEra.7
	title = YGwarEra.7.t
	desc = YGwarEra.7.d
	picture = GFX_report_event_generic_read_write
	fire_only_once = yes
	trigger = {
		tag = UKR
		date > 1994.7.10
	}
	mean_time_to_happen = { days = 5 }

	option = {
		name = YGwarEra.7.a
		ai_chance = { factor = 60 }
		add_political_power = 75
		add_stability = 0.04
		if = { limit = { has_power_balance = { id = UKR_geopolitics_bop } } add_power_balance_value = { id = UKR_geopolitics_bop value = -0.20 } }
	}
	option = {
		name = YGwarEra.7.b
		ai_chance = { factor = 40 }
		add_political_power = 50
		add_war_support = 0.04
		if = { limit = { has_power_balance = { id = UKR_geopolitics_bop } } add_power_balance_value = { id = UKR_geopolitics_bop value = 0.25 } }
	}
}

#########################################################
# 3. BALKANS 1990-1998 — SKJ CONGRESS, KNIN, SARAJEVO, STORM, KOSOVO
#########################################################
country_event = {
	id = YGwarEra.10
	title = YGwarEra.10.t
	desc = YGwarEra.10.d
	picture = GFX_report_event_generic_rally_3
	fire_only_once = yes
	trigger = {
		tag = YUG
		date > 1990.1.22
	}
	mean_time_to_happen = { days = 2 }

	# Historical deadlock
	option = {
		name = YGwarEra.10.a
		ai_chance = {
			factor = 70
			modifier = { factor = 0 has_game_rule = { rule = YGWAR_YUG_CRISIS_PATH option = YUG_MARKOVIC_SURVIVAL } }
			modifier = { factor = 0 has_game_rule = { rule = YGWAR_YUG_CRISIS_PATH option = YUG_JNA_TAKEOVER } }
		}
		add_stability = -0.06
		add_political_power = -40
		if = { limit = { has_power_balance = { id = YUG_federation_bop } } add_power_balance_value = { id = YUG_federation_bop value = -0.15 } }
	}

	# Markovic Reform Compromise
	option = {
		name = YGwarEra.10.b
		ai_chance = {
			factor = 20
			modifier = { add = 100 has_game_rule = { rule = YGWAR_YUG_CRISIS_PATH option = YUG_MARKOVIC_SURVIVAL } }
		}
		add_stability = 0.05
		add_political_power = -50
		if = { limit = { has_power_balance = { id = YUG_federation_bop } } add_power_balance_value = { id = YUG_federation_bop value = 0.30 } }
	}

	# Emergency JNA Federal Mandate
	option = {
		name = YGwarEra.10.c
		ai_chance = {
			factor = 10
			modifier = { add = 100 has_game_rule = { rule = YGWAR_YUG_CRISIS_PATH option = YUG_JNA_TAKEOVER } }
		}
		add_war_support = 0.10
		add_stability = -0.10
		army_experience = 25
		if = { limit = { has_power_balance = { id = YUG_federation_bop } } add_power_balance_value = { id = YUG_federation_bop value = -0.35 } }
	}
}

# August 1990 — Log Revolution in Knin
country_event = {
	id = YGwarEra.11
	title = YGwarEra.11.t
	desc = YGwarEra.11.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		tag = YUG
		date > 1990.8.17
	}
	mean_time_to_happen = { days = 3 }

	option = {
		name = YGwarEra.11.a
		add_stability = -0.05
		add_war_support = 0.05
		add_named_threat = { threat = 3 name = YGwarEra.11.t }
	}
}

# 1992 — Siege of Sarajevo
country_event = {
	id = YGwarEra.12
	title = YGwarEra.12.t
	desc = YGwarEra.12.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		tag = BOS
		has_war = yes
		date > 1992.4.5
	}
	mean_time_to_happen = { days = 5 }

	option = {
		name = YGwarEra.12.a
		add_war_support = 0.12
		add_manpower = 25000
		add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = BOS }
	}
}

# August 1995 — Operation Storm (Oluja)
country_event = {
	id = YGwarEra.13
	title = YGwarEra.13.t
	desc = YGwarEra.13.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		tag = CRO
		country_exists = RSK
		date > 1995.8.1
	}
	mean_time_to_happen = { days = 4 }

	option = {
		name = YGwarEra.13.a
		ai_chance = { factor = 90 }
		add_war_support = 0.10
		army_experience = 40
		if = {
			limit = { NOT = { has_war_with = RSK } }
			declare_war_on = { target = RSK type = annex_everything }
		}
	}
	option = {
		name = YGwarEra.13.b
		ai_chance = { factor = 10 }
		add_political_power = 50
		add_stability = 0.05
	}
}

# 1998 — Kosovo Escalation
country_event = {
	id = YGwarEra.14
	title = YGwarEra.14.t
	desc = YGwarEra.14.d
	picture = GFX_report_event_generic_army
	fire_only_once = yes
	trigger = {
		OR = { tag = SER tag = YUG }
		controls_state = 54
		date > 1998.3.1
	}
	mean_time_to_happen = { days = 15 }

	option = {
		name = YGwarEra.14.a
		ai_chance = { factor = 80 }
		add_war_support = 0.08
		add_stability = -0.05
		add_named_threat = { threat = 6 name = YGwarEra.14.t }
	}
	option = {
		name = YGwarEra.14.b
		ai_chance = { factor = 20 }
		add_political_power = -75
		add_stability = 0.05
	}
}

#########################################################
# 4. EUROPE & MIDDLE EAST 1990s MILESTONES
#########################################################
# February 1992 — Treaty of Maastricht (Founding of the European Union)
country_event = {
	id = YGwarEra.16
	title = YGwarEra.16.t
	desc = YGwarEra.16.d
	picture = GFX_report_event_generic_sign_treaty2
	fire_only_once = yes
	trigger = {
		tag = GER
		date > 1992.2.7
		has_government = democratic
	}
	mean_time_to_happen = { days = 3 }

	option = {
		name = YGwarEra.16.a
		every_country = {
			limit = {
				OR = { tag = GER tag = FRA tag = ITA tag = ENG tag = HOL tag = BEL tag = LUX tag = SPR tag = POR tag = GRE tag = DEN tag = IRE }
				has_government = democratic
			}
			add_political_power = 60
			add_stability = 0.04
		}
		set_global_flag = ygwar_maastricht_signed
		news_event = { id = YGwarEra.17 days = 1 }
	}
}

news_event = {
	id = YGwarEra.17
	title = YGwarEra.17.t
	desc = YGwarEra.17.d
	picture = GFX_news_event_ygwar_berlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.17.a }
}

# September 1993 — Oslo Accords
country_event = {
	id = YGwarEra.18
	title = YGwarEra.18.t
	desc = YGwarEra.18.d
	picture = GFX_report_event_generic_sign_treaty1
	fire_only_once = yes
	trigger = {
		tag = ISR
		date > 1993.9.13
	}
	mean_time_to_happen = { days = 5 }

	option = {
		name = YGwarEra.18.a
		ai_chance = { factor = 80 }
		add_stability = 0.06
		add_political_power = 60
		add_opinion_modifier = { target = EGY modifier = medium_increase }
		add_opinion_modifier = { target = JOR modifier = medium_increase }
		news_event = { id = YGwarEra.19 days = 1 }
	}
	option = {
		name = YGwarEra.18.b
		ai_chance = { factor = 20 }
		add_war_support = 0.08
		add_stability = -0.04
	}
}

news_event = {
	id = YGwarEra.19
	title = YGwarEra.19.t
	desc = YGwarEra.19.d
	picture = GFX_news_event_ygwar_gulf
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.19.a }
}

# 1999 — NATO Eastern Enlargement (Poland, Hungary, Czech Republic)
country_event = {
	id = YGwarEra.20
	title = YGwarEra.20.t
	desc = YGwarEra.20.d
	picture = GFX_report_event_generic_sign_treaty2
	fire_only_once = yes
	trigger = {
		tag = ENG
		is_faction_leader = yes
		has_global_flag = ygwar_warsaw_pact_dissolved
		date > 1999.3.12
	}
	mean_time_to_happen = { days = 5 }

	option = {
		name = YGwarEra.20.a
		ai_chance = { factor = 90 }
		every_country = {
			limit = {
				OR = { tag = POL tag = HUN tag = CZE }
				is_in_faction = no
				has_government = democratic
				has_war = no
			}
			ENG = { add_to_faction = PREV }
		}
		news_event = { id = YGwarEra.21 days = 1 }
	}
	option = {
		name = YGwarEra.20.b
		ai_chance = { factor = 10 }
		add_political_power = -50
	}
}

news_event = {
	id = YGwarEra.21
	title = YGwarEra.21.t
	desc = YGwarEra.21.d
	picture = GFX_news_event_ygwar_berlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.21.a }
}

# 1990 Gulf Oil Price Shock
country_event = {
	id = YGwarEra.22
	title = YGwarEra.22.t
	desc = YGwarEra.22.d
	picture = GFX_report_event_generic_read_write
	fire_only_once = yes
	trigger = {
		tag = SAU
		has_global_flag = ygwar_gulf_war_started
	}
	mean_time_to_happen = { days = 10 }

	option = {
		name = YGwarEra.22.a
		add_political_power = 120
		add_fuel = 100000
		NOR = { add_political_power = 80 }
		SOV = { add_political_power = 80 }
		ENG = { add_political_power = 60 }
	}
}

#########################################################
# 5. SCRIPTED PEACE WORLD NEWS EVENTS (100..106)
#########################################################
news_event = {
	id = YGwarEra.100
	title = YGwarEra.100.t
	desc = YGwarEra.100.d
	picture = GFX_news_event_ygwar_berlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.100.a }
}
news_event = {
	id = YGwarEra.101
	title = YGwarEra.101.t
	desc = YGwarEra.101.d
	picture = GFX_news_event_ygwar_berlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.101.a }
}
news_event = {
	id = YGwarEra.102
	title = YGwarEra.102.t
	desc = YGwarEra.102.d
	picture = GFX_news_event_ygwar_gulf
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.102.a }
}
news_event = {
	id = YGwarEra.103
	title = YGwarEra.103.t
	desc = YGwarEra.103.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.103.a }
}
news_event = {
	id = YGwarEra.104
	title = YGwarEra.104.t
	desc = YGwarEra.104.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.104.a }
}
news_event = {
	id = YGwarEra.105
	title = YGwarEra.105.t
	desc = YGwarEra.105.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.105.a }
}
news_event = {
	id = YGwarEra.106
	title = YGwarEra.106.t
	desc = YGwarEra.106.d
	picture = GFX_news_event_ygwar_kremlin
	major = yes
	is_triggered_only = yes
	option = { name = YGwarEra.106.a }
}
"""

LOC = {
    # Scripted Peace category & decisions
    "YGwar_scripted_peace_cat": ("Diplomatic Settlements & Ceasefires", "Мирные соглашения и перемирия", "Мирні угоди та перемир'я"),
    "YGwar_scripted_peace_cat_desc": ("Negotiate historical or conditional peace treaties to conclude regional 1990s conflicts without endless total war.", "Заключайте региональные мирные соглашения для завершения конфликтов 1990-х.", "Укладайте регіональні мирні угоди та перемир'я для завершення конфліктів 1990-х без нескінченної тотальної війни."),
    "YGwar_peace_dayton_accords": ("Sign the Dayton Peace Accords", "Подписать Дейтонские соглашения", "Підписати Дейтонські угоди"),
    "YGwar_peace_erdut_croatia": ("Sign the Vance–Erdut Peace Agreement", "Подписать Эрдутское мирное соглашение", "Підписати Ердутську мирну угоду"),
    "YGwar_peace_safwan_gulf": ("Conclude the Safwan Ceasefire (Gulf War)", "Подписать перемирие в Сафване", "Укласти Сафванське перемир'я (Затока)"),
    "YGwar_peace_bishkek_karabakh": ("Sign the Bishkek Protocol (Karabakh Truce)", "Подписать Бишкекский протокол (Карабах)", "Підписати Бішкекський протокол (Карабах)"),
    "YGwar_peace_dniestr_truce": ("Sign the Dniestr Ceasefire Agreement", "Подписать перемирие на Днестре", "Підписати перемир'я на Дністрі"),
    "YGwar_peace_caucasus_ceasefire": ("Sign the Sochi Caucasus Ceasefire", "Подписать Сочинское перемирие", "Підписати перемир'я на Кавказі"),
    "YGwar_peace_khasavyurt_chechnya": ("Sign the Khasavyurt Peace Accord", "Подписать Хасавюртовские соглашения", "Підписати Хасав'юртівські угоди"),

    # Events 1-22 & 100-106
    "YGwarEra.1.t": ("The August Coup in Moscow!", "Августовский путч ГКЧП в Москве!", "Серпневий путч ГКЧП у Москві!"),
    "YGwarEra.1.d": ("Hardline Soviet officials forming the State Committee on the State of Emergency (GKChP) have sent tanks into central Moscow to halt the New Union Treaty. The fate of the USSR hangs in the balance.", "Консерваторы из ГКЧП ввели танки в центр Москвы, пытаясь сорвать подписание нового Союзного договора. Судьба СССР решается на баррикадах у Белого дома.", "Консерватори з ГКЧП ввели танки до центру Москви, намагаючись зірвати розпад Союзу. Доля СРСР вирішується прямо зараз."),
    "YGwarEra.1.a": ("The coup collapses — Moscow rallies behind reform!", "Путч проваливается — Москва отстаивает перемены!", "Путч провалюється — республіки йдуть до незалежності!"),
    "YGwarEra.1.b": ("The GKChP secures Moscow — the USSR holds the line!", "ГКЧП берёт Москву — Союз сохраняется силой!", "ГКЧП бере контроль — СРСР утримується силою!"),

    "YGwarEra.2.t": ("Tanks on the Streets of Moscow", "Танки на улицах Москвы", "Танки на вулицях Москви"),
    "YGwarEra.2.d": ("Dramatic days in Moscow have reshaped the future of the Soviet superpower, sending shockwaves across Europe and the Balkans.", "Драматические события в Москве определили будущее советской сверхдержавы и потрясли всю Европу.", "Драматичні події в Москві визначили майбутнє радянської наддержави та сколихнули всю Європу й Балкани."),
    "YGwarEra.2.a": ("History holds its breath.", "История замерла в ожидании.", "Історія затамувала подих."),

    "YGwarEra.3.t": ("Russian Constitutional Crisis", "Конституционный кризис 1993 года", "Конституційна криза 1993 року в Росії"),
    "YGwarEra.3.d": ("A violent standoff has erupted in Moscow between President Yeltsin and the Supreme Soviet over economic shock therapy and executive powers.", "В Москве вспыхнуло вооружённое противостояние между президентом Ельциным и Верховным Советом.", "У Москві спалахнуло збройне протистояння між президентом Єльциним і Верховною Радою."),
    "YGwarEra.3.a": ("Enforce the Presidential Constitution", "Утвердить президентскую конституцию", "Затвердити президентську конституцію"),
    "YGwarEra.3.b": ("Negotiate a Parliamentary Compromise", "Пойти на парламентский компромисс", "Піти на парламентський компроміс"),

    "YGwarEra.5.t": ("The Third-Largest Nuclear Arsenal", "Третий ядерный арсенал мира", "Третій ядерний арсенал світу"),
    "YGwarEra.5.d": ("Upon independence, Ukraine inherited over 1,700 strategic nuclear warheads and ICBMs. Western powers and Moscow demand denuclearization in exchange for security assurances, while military voices urge retaining a sovereign deterrent.", "Обретя независимость, Украина унаследовала третий по величине ядерный арсенал в мире. Запад и Москва требуют разоружения в обмен на гарантии, но часть генералитета настаивает на сохранении ядерного щита.", "Здобувши незалежність, Україна успадкувала третій за величиною ядерний арсенал у світі. Захід і Москва вимагають роззброєння в обмін на гарантії Будапештського меморандуму, але військові пропонують зберегти ядерний щит."),
    "YGwarEra.5.a": ("Sign the Budapest Memorandum for Western Support", "Подписать Будапештский меморандум ради поддержки Запада", "Підписати Будапештський меморандум заради підтримки Заходу"),
    "YGwarEra.5.b": ("Retain Our Strategic Nuclear Deterrent!", "Сохранить стратегический ядерный щит!", "Зберегти стратегічний ядерний щит України!"),

    "YGwarEra.8.t": ("Ukraine Declares Independent Nuclear Deterrent!", "Украина сохраняет ядерный арсенал!", "Україна зберігає ядерний арсенал!"),
    "YGwarEra.8.d": ("Kyiv has shocked NATO and Moscow alike by announcing that Ukraine will retain operational control over its strategic nuclear weapons as the guarantor of Eastern European security.", "Киев потряс НАТО и Москву заявлением о сохранении оперативного контроля над своим ядерным арсеналом.", "Київ приголомшив НАТО й Москву заявою про збереження оперативного контролю над стратегічним ядерним арсеналом як гарантом безпеки."),
    "YGwarEra.8.a": ("A new nuclear power in Europe!", "В Европе появилась новая ядерная держава!", "У Європі з'явилася нова ядерна держава!"),

    "YGwarEra.6.t": ("Sevastopol and the Black Sea Fleet", "Севастополь и раздел Черноморского флота", "Севастополь і доля Чорноморського флоту"),
    "YGwarEra.6.d": ("With Crimea under Ukrainian sovereignty, tensions flare in Sevastopol over the ownership and basing of the former Soviet Black Sea Fleet.", "Крым находится в составе Украины, но в Севастополе разгорается спор о разделе бывшего советского Черноморского флота.", "Крим у складі України, але в Севастополі розгортається гостра суперечка щодо поділу колишнього радянського Чорноморського флоту."),
    "YGwarEra.6.a": ("Negotiate Fleet Partition and Expand Crimean Shipyards", "Согласовать раздел флота и развить крымские верфи", "Узгодити поділ флоту та розбудувати кримські верфі"),
    "YGwarEra.6.b": ("Assert Full Ukrainian Command over Sevastopol", "Установить полный контроль над флотом в Севастополе", "Встановити повний український контроль над Севастополем"),

    "YGwarEra.7.t": ("1994 Ukrainian Presidential Election", "Выборы президента Украины 1994 года", "Президентські вибори в Україні 1994 року"),
    "YGwarEra.7.d": ("Voters across Ukraine head to the polls in a pivotal election deciding between industrial multi-vector pragmatism and an accelerated Western national-democratic course.", "Граждане Украины выбирают между прагматичной многовекторностью и ускоренным западным курсом.", "Громадяни України обирають між прагматичною багатовекторністю та прискореним західним націонал-демократичним курсом."),
    "YGwarEra.7.a": ("Embrace Industrial Pragmatism and Multi-Vector Balance", "Курс на индустриальный прагматизм и баланс", "Курс на індустріальний прагматизм і багатовекторність"),
    "YGwarEra.7.b": ("Accelerate National-Democratic and Western Reforms", "Ускорить национал-демократические и западные реформы", "Прискорити націонал-демократичні та євроатлантичні реформи"),

    "YGwarEra.10.t": ("Walkout at the 14th Congress of the SKJ", "Раскол на XIV съезде СКЮ", "Розкол на XIV з'їзді Союзу комуністів Югославії"),
    "YGwarEra.10.d": ("The Slovenian and Croatian delegations have walked out of the 14th Extraordinary Congress in Belgrade after clashes with Slobodan Milošević over federal voting rules.", "Делегации Словении и Хорватии покинули XIV съезд СКЮ в Белграде после резкого конфликта с Милошевичем.", "Делегації Словенії та Хорватії залишили XIV з'їзд СКЮ в Белграді після конфлікту з Мілошевичем щодо майбутнього федерації."),
    "YGwarEra.10.a": ("The party fractures — the crisis deepens", "Партия расколота — кризис углубляется", "Партія розколота — криза поглиблюється"),
    "YGwarEra.10.b": ("Back Ante Marković's federal reform compromise", "Поддержать реформаторский компромисс Анте Марковича", "Підтримати реформаторський компроміс Анте Марковича"),
    "YGwarEra.10.c": ("Place the JNA on high alert to guard unity", "Привести ЮНА в повышенную готовность", "Привести ЮНА у підвищену боєготовність"),

    "YGwarEra.11.t": ("The Log Revolution in Knin", "«Революция брёвен» в Книне", "«Революція колод» у Книні"),
    "YGwarEra.11.d": ("Armed Serb militias in Dalmatian Krajina have felled trees across rail and road arteries around Knin, rejecting Zagreb's police authority.", "Вооружённые отряды в Книнской Краине перекрыли дороги и железные дороги, отказавшись подчиняться Загребу.", "Озброєні загони в Книнській Країні перекрили дороги й залізниці навколо Книна, відмовившись підпорядковуватися Загребу."),
    "YGwarEra.11.a": ("The Balkans are inching toward war...", "Балканы на пороге войны...", "Балкани на порозі великої війни..."),

    "YGwarEra.12.t": ("The Siege of Sarajevo", "Осада Сараева", "Облога Сараєва"),
    "YGwarEra.12.d": ("Artillery encircles the Bosnian capital as citizens and freshly formed territorial brigades dig in to defend Sarajevo street by street.", "Артиллерия окружила столицу Боснии; горожане и бригады территориальной обороны готовятся защищать Сараево.", "Артилерія оточила столицю Боснії; містяни та новостворені бригади тероборони тримають оборону Сараєва."),
    "YGwarEra.12.a": ("Sarajevo will not fall!", "Сараево не сдастся!", "Сараєво не здасться!"),

    "YGwarEra.13.t": ("Operation Storm (Oluja)", "Операция «Буря» (Олуя)", "Операція «Буря» (Олуя)"),
    "YGwarEra.13.d": ("After years of buildup and modernization, the Croatian Army stands poised along the Krajina front for a decisive lightning offensive.", "После нескольких лет модернизации хорватская армия готова к решающему наступлению в Краине.", "Після років розбудови та модернізації хорватська армія готова до вирішального наступу на Країну."),
    "YGwarEra.13.a": ("Launch Operation Storm!", "Начать операцию «Буря»!", "Розпочати операцію «Буря»!"),
    "YGwarEra.13.b": ("Pursue further diplomatic negotiations", "Продолжить дипломатические переговоры", "Продовжити дипломатичні переговори"),

    "YGwarEra.14.t": ("Escalation in Kosovo", "Обострение кризиса в Косово", "Загострення кризи в Косові"),
    "YGwarEra.14.d": ("Clashes between security forces and KLA insurgents have escalated across Kosovo, drawing sharp warnings from NATO capitals.", "Столкновения силовиков с повстанцами ОАК в Косово обострились, вызвав жёсткую реакцию НАТО.", "Зіткнення силовиків із повстанцями АВК у Косові різко загострилися, викликавши ультиматум з боку НАТО."),
    "YGwarEra.14.a": ("Reinforce the Kosovo security perimeter", "Усилить силовой контроль в Косово", "Посилити силовий контроль у Косові"),
    "YGwarEra.14.b": ("Offer broad autonomy under international mediation", "Предложить широкую автономию при посредничестве", "Запропонувати широку автономію за міжнародного посередництва"),

    "YGwarEra.16.t": ("The Treaty of Maastricht", "Маастрихтский договор", "Маастрихтський договір"),
    "YGwarEra.16.d": ("Twelve Western European nations have signed the historic Treaty of Maastricht, establishing the European Union and laying the groundwork for a single market and common currency.", "Двенадцать стран Западной Европы подписали Маастрихтский договор, учредив Европейский союз.", "Дванадцять держав Західної Європи підписали Маастрихтський договір, заснувавши Європейський Союз та єдиний ринок."),
    "YGwarEra.16.a": ("A united Europe for a new century!", "Единая Европа нового столетия!", "Єдина Європа нового століття!"),

    "YGwarEra.17.t": ("Birth of the European Union", "Рождение Европейского союза", "Народження Європейського Союзу"),
    "YGwarEra.17.d": ("With the signing of the Maastricht Treaty, Western Europe enters a new era of deep economic and political integration.", "С подписанием Маастрихтского договора Западная Европа вступает в эпоху глубокой интеграции.", "Із підписанням Маастрихтського договору Західна Європа вступає в нову епоху політичної та економічної інтеграції."),
    "YGwarEra.17.a": ("A milestone in European history.", "Веха в истории Европы.", "Історична віха для Європи."),

    "YGwarEra.18.t": ("The Oslo Accords", "Соглашения в Осло", "Угоди в Осло"),
    "YGwarEra.18.d": ("Secret back-channel talks in Norway have produced a landmark interim framework between Israel and the Palestinian leadership.", "Тайные переговоры в Норвегии привели к историческому рамочному соглашению на Ближнем Востоке.", "Таємні переговори в Норвегії привели до історичної рамкової угоди між Ізраїлем та палестинським керівництвом."),
    "YGwarEra.18.a": ("Sign the Oslo Framework for Peace", "Подписать рамочные соглашения Осло", "Підписати мирну рамкову угоду в Осло"),
    "YGwarEra.18.b": ("Reject concessions — prioritize unilateral security", "Отвергнуть уступки ради безопасности", "Відхилити поступки заради односторонньої безпеки"),

    "YGwarEra.19.t": ("Historic Handshake: The Oslo Accords", "Историческое рукопожатие в Осло", "Історичні угоди в Осло"),
    "YGwarEra.19.d": ("Israel and Palestinian negotiators have signed the Oslo Accords, raising hopes for a lasting Middle East settlement.", "Израиль и палестинская сторона подписали соглашения Осло.", "Ізраїль та палестинська сторона підписали угоди в Осло, відкривши шанс на врегулювання на Близькому Сході."),
    "YGwarEra.19.a": ("May peace endure.", "Пусть мир окажется прочным.", "Хай мир виявиться тривким."),

    "YGwarEra.20.t": ("NATO Eastern Enlargement", "Расширение НАТО на Восток", "Розширення НАТО на Схід"),
    "YGwarEra.20.d": ("Following the dissolution of the Warsaw Pact, Poland, Hungary, and the Czech Republic have completed democratic and military reforms and seek admission into NATO.", "После роспуска Варшавского договора Польша, Венгрия и Чехия готовы вступить в НАТО.", "Після розпуску Варшавського договору Польща, Угорщина та Чехія завершили реформи й прагнуть приєднатися до НАТО."),
    "YGwarEra.20.a": ("Welcome Central Europe into the Alliance!", "Принять Центральную Европу в Альянс!", "Прийняти Центральну Європу до Альянсу!"),
    "YGwarEra.20.b": ("Keep the Alliance at its Cold War borders", "Сохранить прежние границы Альянса", "Залишити межі Альянсу без змін"),

    "YGwarEra.21.t": ("Central Europe Joins NATO", "Центральная Европа вступает в НАТО", "Центральна Європа приєднується до НАТО"),
    "YGwarEra.21.d": ("Former Warsaw Pact states have formally acceded to the North Atlantic Alliance, redrawing Europe's post-Cold War security architecture.", "Бывшие страны Варшавского договора официально вступили в Североатлантический альянс.", "Колишні держави Варшавського договору офіційно вступили до НАТО, змінивши архітектуру безпеки Європи."),
    "YGwarEra.21.a": ("A new European security order.", "Новый порядок безопасности в Европе.", "Нова архітектура безпеки Європи."),

    "YGwarEra.22.t": ("The 1990 Gulf Oil Price Shock", "Нефтяной шок 1990 года", "Нафтовий шок 1990 року"),
    "YGwarEra.22.d": ("War in Kuwait has sent global crude prices soaring overnight, handing windfall revenues to Saudi Arabia, Norway, Britain, and the Soviet Union.", "Война в Кувейте взвинтила мировые цены на нефть, принеся огромные доходы ведущим экспортёрам.", "Війна в Кувейті різко підняла світові ціни на нафту, забезпечивши надприбутки Саудівській Аравії, Норвегії, Британії та СРСР."),
    "YGwarEra.22.a": ("Open the reserve taps to stabilize markets!", "Открыть резервные мощности для стабилизации рынка!", "Наростити видобуток і скористатися кон'юнктурою!"),

    # Scripted peace news
    "YGwarEra.100.t": ("The Dayton Peace Accords Signed!", "Подписаны Дейтонские мирные соглашения!", "Підписано Дейтонські мирні угоди!"),
    "YGwarEra.100.d": ("After years of brutal fighting across Bosnia and Herzegovina, warring factions have agreed to a comprehensive ceasefire and territorial settlement.", "После лет ожесточённых боёв стороны боснийского конфликта подписали мирное соглашение.", "Після років запеклих боїв сторони боснійського конфлікту підписали мирну угоду, що зупинила кровопролиття."),
    "YGwarEra.100.a": ("Guns fall silent over Bosnia.", "Орудия замолкают над Боснией.", "Гармати замовкають над Боснією."),

    "YGwarEra.101.t": ("Peace Returns to Croatia (Erdut Settlement)", "Мирное урегулирование в Хорватии", "Мирне врегулювання в Хорватії (Ердут)"),
    "YGwarEra.101.d": ("A formal peace settlement has brought hostilities along the Croatian-Krajina frontlines to an end.", "Официальное соглашение остановило боевые действия на хорватском фронте.", "Офіційна угода припинила бойові дії на хорватському фронті."),
    "YGwarEra.101.a": ("Stability returns to the Adriatic.", "На Адриатику возвращается мир.", "На Адріатику повертається мир."),

    "YGwarEra.102.t": ("The Safwan Ceasefire Ends the Gulf War", "Перемирие в Сафване завершает войну в Заливе", "Сафванське перемир'я завершує війну в Затоці"),
    "YGwarEra.102.d": ("Kuwait's sovereignty has been restored and Coalition forces have concluded major combat operations against Iraq under the Safwan ceasefire.", "Суверенитет Кувейта восстановлен, а коалиция и Ирак подписали перемирие в Сафване.", "Суверенітет Кувейту відновлено, а коаліція та Ірак підписали Сафванське перемир'я."),
    "YGwarEra.102.a": ("Desert Storm concludes.", "Операция «Буря в пустыне» завершена.", "Операція «Буря в пустелі» завершена."),

    "YGwarEra.103.t": ("The Bishkek Protocol Freezes Karabakh Front", "Бишкекский протокол остановил войну в Карабахе", "Бішкекський протокол заморозив фронт у Карабасі"),
    "YGwarEra.103.d": ("Negotiators have brokered an indefinite ceasefire halting active fighting over Nagorno-Karabakh.", "Подписан бессрочный протокол о прекращении огня в Нагорном Карабахе.", "Підписано безстрокове припинення вогню у Нагірному Карабасі."),
    "YGwarEra.103.a": ("An uneasy ceasefire in the Caucasus.", "Хрупкое перемирие на Кавказе.", "Хитке перемир'я на Кавказі."),

    "YGwarEra.104.t": ("Ceasefire Signed on the Dniestr", "Перемирие на Днестре", "Підписано перемир'я на Дністрі"),
    "YGwarEra.104.d": ("Hostilities between Chisinau and Tiraspol have been halted under a regional truce agreement.", "Боевые действия между Кишинёвом и Тирасполем прекращены.", "Бойові дії між Кишиневом і Тирасполем зупинено угодою про перемир'я."),
    "YGwarEra.104.a": ("A frozen line along the river.", "Линия разграничения по Днестру.", "Заморожена лінія вздовж Дністра."),

    "YGwarEra.105.t": ("Caucasus Ceasefire Halts Fighting in Georgia", "Перемирие остановило бои в Грузии", "Перемир'я зупинило бої в Грузії"),
    "YGwarEra.105.d": ("Regional mediation has brought an end to open warfare in Abkhazia and South Ossetia.", "При международном посредничестве боевые действия в Абхазии и Южной Осетии остановлены.", "За міжнародного посередництва бойові дії в Абхазії та Південній Осетії зупинено."),
    "YGwarEra.105.a": ("Peacekeepers deploy to the line.", "Миротворцы выходят на линию разграничения.", "Миротворці виходять на лінію розмежування."),

    "YGwarEra.106.t": ("The Khasavyurt Accord Ends the Chechen War", "Хасавюртовские соглашения остановили войну в Чечне", "Хасав'юртівські угоди зупинили Першу чеченську війну"),
    "YGwarEra.106.d": ("Following grueling urban combat in Grozny, both sides have signed the Khasavyurt Accord withdrawing federal troops and halting hostilities.", "После тяжёлых боёв в Грозном стороны подписали Хасавюртовские соглашения о прекращении огня.", "Після запеклих боїв у Грозному сторони підписали Хасав'юртівські угоди про припинення вогню."),
    "YGwarEra.106.a": ("A bitter truce in the North Caucasus.", "Тяжёлое перемирие на Северном Кавказе.", "Важке перемир'я на Північному Кавказі."),
}


def main():
    with open(os.path.join(MOD_DIR, "common/decisions/categories/YGwar_scripted_peace_cat.txt"), "w", encoding="utf-8") as f:
        f.write(PEACE_CAT_TXT)
    with open(os.path.join(MOD_DIR, "common/decisions/YGwar_scripted_peace_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(PEACE_DEC_TXT)
    with open(os.path.join(MOD_DIR, "events/YGwar_1990s_expanded_events.txt"), "w", encoding="utf-8") as f:
        f.write(EVENTS_TXT)

    for idx, lang in enumerate(["english", "russian", "ukrainian"]):
        fp = os.path.join(MOD_DIR, "localisation", lang, f"YGwar_1990s_era_events_l_{lang}.yml")
        lines = [f"l_{lang}:\n"]
        for k, vals in LOC.items():
            lines.append(f' {k}:0 "{vals[idx]}"\n')
        with open(fp, "w", encoding="utf-8-sig") as f:
            f.writelines(lines)

    print("Created 7 scripted peace decisions, 24 new 1990s historical/alt-history events (YGwarEra), and full EN/RU/UK loc.")


if __name__ == "__main__":
    main()
