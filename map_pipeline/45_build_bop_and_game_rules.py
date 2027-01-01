#!/usr/bin/env python3
"""
Step 45: Balance of Power (YUG, SOV, UKR) + 1990s Custom Pre-Game Rules.
- Creates `common/bop/YGwar_bop.txt` with 3 rich interactive Balance of Power scales:
  * YUG_federation_bop (Belgrade Centralism & JNA <-> Markovic Confederal Reforms)
  * SOV_union_bop (Hardline GKChP Conservatives <-> Sovereign Republics & Reformers)
  * UKR_geopolitics_bop (CIS Multi-Vector <-> Euro-Atlantic & Deterrence Vector)
- Creates BoP shift decisions in `common/decisions/YGwar_bop_decisions.txt` + category.
- Hooks automatic BoP initialization into `common/on_actions/YGwar_on_actions.txt`.
- Creates `common/game_rules/YGwar_1990s_rules.txt` with 4 AI path rules (YUG, SOV, GER, Gulf War)
  and wires them into `events/YGwar_continental_events.txt` AI chances.
- Writes complete trilingual (EN / RU / UK) localisation.
Idempotent: safe to re-run.
"""
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BOP_TXT = """# YGwar 1990s Balance of Power Systems

YUG_federation_bop = {
	initial_value = 0.0
	left_side = YUG_bop_centralism_side
	right_side = YUG_bop_confederal_side
	decision_category = YGwar_bop_decisions_cat

	range = {
		id = YUG_bop_equilibrium
		min = -0.15
		max = 0.15
		modifier = {
			political_power_factor = 0.05
			stability_factor = 0.03
		}
	}

	side = {
		id = YUG_bop_centralism_side
		icon = GFX_idea_generic_manpower_bonus

		range = {
			id = YUG_bop_centralism_low
			min = -0.55
			max = -0.15
			modifier = {
				war_support_factor = 0.06
				army_org_factor = 0.04
				stability_factor = -0.04
			}
		}
		range = {
			id = YUG_bop_centralism_high
			min = -1.0
			max = -0.55
			modifier = {
				war_support_factor = 0.12
				army_org_factor = 0.08
				mobilization_speed = 0.15
				stability_factor = -0.10
			}
		}
	}

	side = {
		id = YUG_bop_confederal_side
		icon = GFX_idea_generic_pp_unity_bonus

		range = {
			id = YUG_bop_confederal_low
			min = 0.15
			max = 0.55
			modifier = {
				stability_factor = 0.05
				production_speed_industrial_complex_factor = 0.08
				war_support_factor = -0.04
			}
		}
		range = {
			id = YUG_bop_confederal_high
			min = 0.55
			max = 1.0
			modifier = {
				stability_factor = 0.10
				consumer_goods_factor = -0.05
				production_speed_buildings_factor = 0.10
				war_support_factor = -0.10
			}
		}
	}
}

SOV_union_bop = {
	initial_value = 0.0
	left_side = SOV_bop_gkchp_side
	right_side = SOV_bop_reform_side
	decision_category = YGwar_bop_decisions_cat

	range = {
		id = SOV_bop_perestroika_center
		min = -0.15
		max = 0.15
		modifier = {
			political_power_factor = 0.05
			research_speed_factor = 0.03
		}
	}

	side = {
		id = SOV_bop_gkchp_side
		icon = GFX_idea_generic_communism_drift_bonus

		range = {
			id = SOV_bop_gkchp_low
			min = -0.55
			max = -0.15
			modifier = {
				industrial_capacity_factory = 0.06
				war_support_factor = 0.06
				stability_factor = -0.04
			}
		}
		range = {
			id = SOV_bop_gkchp_high
			min = -1.0
			max = -0.55
			modifier = {
				industrial_capacity_factory = 0.12
				war_support_factor = 0.12
				command_power_gain_mult = 0.20
				stability_factor = -0.10
			}
		}
	}

	side = {
		id = SOV_bop_reform_side
		icon = GFX_idea_generic_democratic_drift_bonus

		range = {
			id = SOV_bop_reform_low
			min = 0.15
			max = 0.55
			modifier = {
				production_speed_industrial_complex_factor = 0.08
				trade_opinion_factor = 0.15
				war_support_factor = -0.05
			}
		}
		range = {
			id = SOV_bop_reform_high
			min = 0.55
			max = 1.0
			modifier = {
				production_speed_industrial_complex_factor = 0.14
				consumer_goods_factor = -0.05
				research_speed_factor = 0.06
				war_support_factor = -0.10
			}
		}
	}
}

UKR_geopolitics_bop = {
	initial_value = 0.0
	left_side = UKR_bop_multivector_side
	right_side = UKR_bop_euroatlantic_side
	decision_category = YGwar_bop_decisions_cat

	range = {
		id = UKR_bop_sovereign_center
		min = -0.15
		max = 0.15
		modifier = {
			stability_factor = 0.05
			political_power_factor = 0.05
		}
	}

	side = {
		id = UKR_bop_multivector_side
		icon = GFX_idea_generic_production_bonus

		range = {
			id = UKR_bop_multivector_low
			min = -0.55
			max = -0.15
			modifier = {
				local_resources_factor = 0.08
				production_speed_industrial_complex_factor = 0.06
			}
		}
		range = {
			id = UKR_bop_multivector_high
			min = -1.0
			max = -0.55
			modifier = {
				local_resources_factor = 0.15
				production_speed_industrial_complex_factor = 0.12
				trade_opinion_factor = 0.15
			}
		}
	}

	side = {
		id = UKR_bop_euroatlantic_side
		icon = GFX_idea_generic_morale_bonus

		range = {
			id = UKR_bop_euroatlantic_low
			min = 0.15
			max = 0.55
			modifier = {
				army_org_factor = 0.05
				research_speed_factor = 0.04
			}
		}
		range = {
			id = UKR_bop_euroatlantic_high
			min = 0.55
			max = 1.0
			modifier = {
				army_org_factor = 0.10
				army_defence_factor = 0.08
				research_speed_factor = 0.08
				war_support_factor = 0.08
			}
		}
	}
}
"""

BOP_CAT_TXT = """YGwar_bop_decisions_cat = {
	icon = decision_category_generic_political_actions
	priority = 95
	allowed = {
		OR = {
			original_tag = YUG
			original_tag = SOV
			original_tag = UKR
		}
	}
	visible = {
		has_any_power_balance = yes
	}
}
"""

BOP_DEC_TXT = """YGwar_bop_decisions_cat = {
	YGwar_bop_yug_empower_jna = {
		icon = decision_generic_military_pressure
		visible = { tag = YUG has_power_balance = { id = YUG_federation_bop } }
		cost = 35
		days_re_enable = 60
		ai_will_do = { factor = 2 }
		complete_effect = {
			add_power_balance_value = { id = YUG_federation_bop value = -0.15 }
			army_experience = 10
		}
	}
	YGwar_bop_yug_markovic_reforms = {
		icon = decision_generic_political_pressure
		visible = { tag = YUG has_power_balance = { id = YUG_federation_bop } }
		cost = 35
		days_re_enable = 60
		ai_will_do = { factor = 2 }
		complete_effect = {
			add_power_balance_value = { id = YUG_federation_bop value = 0.15 }
			add_stability = 0.02
		}
	}
	YGwar_bop_sov_empower_gkchp = {
		icon = decision_generic_military_pressure
		visible = { tag = SOV has_power_balance = { id = SOV_union_bop } NOT = { has_global_flag = ygwar_ussr_dissolved } }
		cost = 40
		days_re_enable = 60
		ai_will_do = {
			factor = 1
			modifier = { add = 10 has_game_rule = { rule = YGWAR_SOV_FATE_PATH option = SOV_GKCHP_SURVIVAL } }
		}
		complete_effect = {
			add_power_balance_value = { id = SOV_union_bop value = -0.18 }
			add_war_support = 0.03
		}
	}
	YGwar_bop_sov_republic_concessions = {
		icon = decision_generic_political_pressure
		visible = { tag = SOV has_power_balance = { id = SOV_union_bop } NOT = { has_global_flag = ygwar_ussr_dissolved } }
		cost = 40
		days_re_enable = 60
		ai_will_do = { factor = 2 }
		complete_effect = {
			add_power_balance_value = { id = SOV_union_bop value = 0.18 }
			add_stability = 0.02
		}
	}
	YGwar_bop_ukr_euroatlantic_drive = {
		icon = decision_generic_political_pressure
		visible = { tag = UKR has_power_balance = { id = UKR_geopolitics_bop } }
		cost = 35
		days_re_enable = 60
		ai_will_do = { factor = 3 }
		complete_effect = {
			add_power_balance_value = { id = UKR_geopolitics_bop value = 0.18 }
			army_experience = 10
		}
	}
	YGwar_bop_ukr_cis_trade_links = {
		icon = decision_generic_industry
		visible = { tag = UKR has_power_balance = { id = UKR_geopolitics_bop } }
		cost = 35
		days_re_enable = 60
		ai_will_do = { factor = 2 }
		complete_effect = {
			add_power_balance_value = { id = UKR_geopolitics_bop value = -0.18 }
			add_political_power = 25
		}
	}
}
"""

GAME_RULES_TXT = """# YGwar 1990s Custom AI & Scenario Game Rules

YGWAR_YUG_CRISIS_PATH = {
	name = "YGWAR_YUG_CRISIS_PATH"
	group = "RULE_GROUP_AI_BEHAVIOR"
	default = {
		name = DEFAULT
		text = "RULE_OPTION_DEFAULT"
		desc = "YGWAR_YUG_CRISIS_DEFAULT_DESC"
	}
	option = {
		name = YUG_HISTORICAL_BREAKUP
		text = "YGWAR_RULE_YUG_HISTORICAL"
		desc = "YGWAR_RULE_YUG_HISTORICAL_DESC"
	}
	option = {
		name = YUG_MARKOVIC_SURVIVAL
		text = "YGWAR_RULE_YUG_MARKOVIC"
		desc = "YGWAR_RULE_YUG_MARKOVIC_DESC"
	}
	option = {
		name = YUG_JNA_TAKEOVER
		text = "YGWAR_RULE_YUG_JNA"
		desc = "YGWAR_RULE_YUG_JNA_DESC"
	}
}

YGWAR_SOV_FATE_PATH = {
	name = "YGWAR_SOV_FATE_PATH"
	group = "RULE_GROUP_AI_BEHAVIOR"
	default = {
		name = DEFAULT
		text = "RULE_OPTION_DEFAULT"
		desc = "YGWAR_SOV_FATE_DEFAULT_DESC"
	}
	option = {
		name = SOV_HISTORICAL_DISSOLUTION
		text = "YGWAR_RULE_SOV_HISTORICAL"
		desc = "YGWAR_RULE_SOV_HISTORICAL_DESC"
	}
	option = {
		name = SOV_GKCHP_SURVIVAL
		text = "YGWAR_RULE_SOV_GKCHP"
		desc = "YGWAR_RULE_SOV_GKCHP_DESC"
	}
}

YGWAR_GER_REUNIFICATION_PATH = {
	name = "YGWAR_GER_REUNIFICATION_PATH"
	group = "RULE_GROUP_AI_BEHAVIOR"
	default = {
		name = DEFAULT
		text = "RULE_OPTION_DEFAULT"
		desc = "YGWAR_GER_DEFAULT_DESC"
	}
	option = {
		name = GER_HISTORICAL_REUNIFICATION
		text = "YGWAR_RULE_GER_HISTORICAL"
		desc = "YGWAR_RULE_GER_HISTORICAL_DESC"
	}
	option = {
		name = GER_INDEPENDENT_DDR
		text = "YGWAR_RULE_GER_DDR_STAYS"
		desc = "YGWAR_RULE_GER_DDR_STAYS_DESC"
	}
}

YGWAR_GULF_CRISIS_PATH = {
	name = "YGWAR_GULF_CRISIS_PATH"
	group = "RULE_GROUP_AI_BEHAVIOR"
	default = {
		name = DEFAULT
		text = "RULE_OPTION_DEFAULT"
		desc = "YGWAR_GULF_DEFAULT_DESC"
	}
	option = {
		name = GULF_HISTORICAL_WAR
		text = "YGWAR_RULE_GULF_WAR"
		desc = "YGWAR_RULE_GULF_WAR_DESC"
	}
	option = {
		name = GULF_PEACEFUL_SETTLEMENT
		text = "YGWAR_RULE_GULF_PEACE"
		desc = "YGWAR_RULE_GULF_PEACE_DESC"
	}
}
"""

ON_ACTIONS_TXT = """on_actions = {
	# Game start: guarantee cores and initialize 1990s Balance of Power scales.
	on_startup = {
		effect = {
			YUG = {
				YGwar_ensure_cores = yes
				set_power_balance = {
					id = YUG_federation_bop
					left_side = YUG_bop_centralism_side
					right_side = YUG_bop_confederal_side
				}
			}
			SOV = {
				set_power_balance = {
					id = SOV_union_bop
					left_side = SOV_bop_gkchp_side
					right_side = SOV_bop_reform_side
				}
			}
		}
	}
	# Weekly tick: YUG federation crisis & unity + UKR BoP activation upon independence.
	on_weekly = {
		effect = {
			if = {
				limit = { tag = YUG }
				YGwar_crisis_tick = yes
				YGwar_unity_weekly_eval = yes
			}
			if = {
				limit = {
					tag = UKR
					NOT = { has_any_power_balance = yes }
				}
				set_power_balance = {
					id = UKR_geopolitics_bop
					left_side = UKR_bop_multivector_side
					right_side = UKR_bop_euroatlantic_side
				}
			}
		}
	}
	on_weekly_YUG = {
		random_events = {
			25 = YGwar.1
			75 = 0
		}
	}
}
"""

LOC = {
    # BoP UI strings
    "YUG_federation_bop": ("Yugoslav Federation Balance", "Баланс Югославской Федерации", "Баланс Югославської Федерації"),
    "YUG_bop_centralism_side": ("Belgrade Centralism & JNA", "Централизм Белграда и ЮНА", "Централізм Белграда та ЮНА"),
    "YUG_bop_confederal_side": ("Confederal Republics", "Конфедерация республик", "Конфедерація республік"),
    "YUG_bop_equilibrium": ("Federal Presidency Equilibrium", "Равновесие Президиума", "Рівновага Президії"),
    "YUG_bop_centralism_low": ("Centralist Leaning", "Уклон к централизму", "Ухил до централізму"),
    "YUG_bop_centralism_high": ("JNA Central Dominance", "Доминирование ЮНА и Белграда", "Домінування ЮНА та Белграда"),
    "YUG_bop_confederal_low": ("Reformist Decentralization", "Децентрализация реформ", "Реформістська децентралізація"),
    "YUG_bop_confederal_high": ("Confederal Autonomy", "Конфедеративная автономия", "Конфедеративна автономія"),

    "SOV_union_bop": ("Soviet Union Power Struggle", "Борьба за власть в СССР", "Боротьба за владу в СРСР"),
    "SOV_bop_gkchp_side": ("Hardline Apparatus (GKChP)", "Жёсткий аппарат (ГКЧП)", "Жорсткий апарат (ГКЧП)"),
    "SOV_bop_reform_side": ("Reformers & Republics", "Реформаторы и республики", "Реформатори та республіки"),
    "SOV_bop_perestroika_center": ("Perestroika Equilibrium", "Баланс Перестройки", "Баланс Перебудови"),
    "SOV_bop_gkchp_low": ("Conservative Resurgence", "Усиление консерваторов", "Посилення консерваторів"),
    "SOV_bop_gkchp_high": ("Emergency Committee Dominance", "Диктат ГКЧП", "Диктат ГКЧП"),
    "SOV_bop_reform_low": ("Republican Sovereignty Wave", "Парад суверенитетов", "Парад суверенітетів"),
    "SOV_bop_reform_high": ("Confederal Dissolution Momentum", "Необратимые реформы", "Незворотний курс суверенітетів"),

    "UKR_geopolitics_bop": ("Ukrainian Strategic Vector", "Стратегический вектор Украины", "Стратегічний вектор України"),
    "UKR_bop_multivector_side": ("CIS Multi-Vector Course", "Многовекторность и СНГ", "Багатовекторність і СНД"),
    "UKR_bop_euroatlantic_side": ("Euro-Atlantic & Deterrence", "Евроатлантический вектор", "Євроатлантичний і оборонний курс"),
    "UKR_bop_sovereign_center": ("Non-Aligned Balance", "Внеблоковый баланс", "Позаблоковий суверенітет"),
    "UKR_bop_multivector_low": ("Eastern Economic Ties", "Экономические связи с Востоком", "Економічні зв'язки зі Сходом"),
    "UKR_bop_multivector_high": ("Deep CIS Integration", "Глубокая интеграция в СНГ", "Глибока інтеграція з СНД"),
    "UKR_bop_euroatlantic_low": ("Western Partnership", "Партнёрство с Западом", "Партнерство із Заходом"),
    "UKR_bop_euroatlantic_high": ("Euro-Atlantic Defense Shield", "Евроатлантический щит", "Євроатлантичний оборонний щит"),

    # BoP decisions
    "YGwar_bop_decisions_cat": ("Internal Balance of Power", "Внутренний баланс сил", "Внутрішній баланс сил"),
    "YGwar_bop_decisions_cat_desc": ("Manage the delicate 1990s political struggle shaping the future of the state.", "Управляйте политической борьбой 1990-х, определяющей судьбу государства.", "Керуйте гострою політичною боротьбою 1990-х, що визначає долю держави."),
    "YGwar_bop_yug_empower_jna": ("Back Federal JNA Command", "Поддержать командование ЮНА", "Підтримати командування ЮНА"),
    "YGwar_bop_yug_markovic_reforms": ("Advance Marković Economic Reforms", "Продвигать реформы Марковича", "Просувати реформи Марковича"),
    "YGwar_bop_sov_empower_gkchp": ("Strengthen Union Security Organs", "Усилить союзные силовые органы", "Посилити союзні силові органи"),
    "YGwar_bop_sov_republic_concessions": ("Grant Republican Concessions", "Пойти на уступки республикам", "Піти на поступки республікам"),
    "YGwar_bop_ukr_euroatlantic_drive": ("Deepen Euro-Atlantic Cooperation", "Углубить евроатлантический курс", "Поглибити євроатлантичний курс"),
    "YGwar_bop_ukr_cis_trade_links": ("Expand Regional Trade Corridors", "Расширить региональные торговые связи", "Розширити регіональні торгові зв'язки"),

    # Custom Game Rules
    "YGWAR_YUG_CRISIS_PATH": ("Yugoslavia — 1990s Crisis Path", "Югославия — Сценарий кризиса 1990-х", "Югославія — Сценарій кризи 1990-х"),
    "YGWAR_YUG_CRISIS_DEFAULT_DESC": ("Yugoslavia follows dynamic 1990s AI choices.", "Югославия действует по стандартной логике ИИ.", "Югославія діє за стандартною логікою ШІ."),
    "YGWAR_RULE_YUG_HISTORICAL": ("Historical Breakup (1991-1995)", "Исторический распад (1991-1995)", "Історичний розпад (1991-1995)"),
    "YGWAR_RULE_YUG_HISTORICAL_DESC": ("The federation fractures along historical republic lines.", "Федерация распадается по историческому сценарию.", "Федерація розпадається за історичним сценарієм."),
    "YGWAR_RULE_YUG_MARKOVIC": ("Alt-History: Marković Federal Survival", "Альт-история: Реформы Марковича", "Альт-історія: Реформи Марковича"),
    "YGWAR_RULE_YUG_MARKOVIC_DESC": ("AI prioritizes reformist stabilization to keep Yugoslavia united.", "ИИ делает ставку на реформы и сохранение единой СФРЮ.", "ШІ робить ставку на реформи й збереження єдиної СФРЮ."),
    "YGWAR_RULE_YUG_JNA": ("Alt-History: JNA Military Crackdown", "Альт-история: Военный переворот ЮНА", "Альт-історія: Військовий переворот ЮНА"),
    "YGWAR_RULE_YUG_JNA_DESC": ("The JNA seizes power in Belgrade to enforce unity by force.", "ЮНА захватывает власть в Белграде для силового удержания страны.", "ЮНА бере владу в Белграді для силового утримання федерації."),

    "YGWAR_SOV_FATE_PATH": ("Soviet Union — Fate of the USSR", "СССР — Судьба Советского Союза", "СРСР — Доля Радянського Союзу"),
    "YGWAR_SOV_FATE_DEFAULT_DESC": ("Historical 1991 dissolution unless altered by player or rare AI roll.", "Исторический распад в декабре 1991 года.", "Історичний розпад у грудні 1991 року."),
    "YGWAR_RULE_SOV_HISTORICAL": ("Historical Dissolution (Dec 1991)", "Исторический распад (декабрь 1991)", "Історичний розпад (грудень 1991)"),
    "YGWAR_RULE_SOV_HISTORICAL_DESC": ("The USSR dissolves into 15 sovereign republics in December 1991.", "СССР распадается на 15 независимых республик.", "СРСР розпадається на 15 суверенних республік."),
    "YGWAR_RULE_SOV_GKCHP": ("Alt-History: GKChP Coup Succeeds (USSR Survives)", "Альт-история: Победа ГКЧП (СССР сохраняется)", "Альт-історія: Перемога ГКЧП (СРСР виживає)"),
    "YGWAR_RULE_SOV_GKCHP_DESC": ("Hardliners win in August 1991 and preserve the Soviet Union (Baltics still break away).", "Консерваторы удерживают СССР после августа 1991 года.", "Консерватори утримують СРСР після серпня 1991 року (Балтія все одно виходить)."),

    "YGWAR_GER_REUNIFICATION_PATH": ("Germany — 1990 Reunification", "Германия — Объединение 1990", "Німеччина — Об'єднання 1990"),
    "YGWAR_GER_DEFAULT_DESC": ("West and East Germany reunify historically in October 1990.", "Историческое объединение ФРГ и ГДР в октябре 1990.", "Історичне об'єднання ФРН і НДР у жовтні 1990."),
    "YGWAR_RULE_GER_HISTORICAL": ("Historical Reunification (Oct 1990)", "Историческое объединение (октябрь 1990)", "Історичне об'єднання (жовтень 1990)"),
    "YGWAR_RULE_GER_HISTORICAL_DESC": ("Germany unites peacefully in October 1990.", "Германия мирно объединяется в октябре 1990 года.", "Німеччина мирно об'єднується у жовтні 1990 року."),
    "YGWAR_RULE_GER_DDR_STAYS": ("Alt-History: Independent Reformed DDR", "Альт-история: Независимая ГДР", "Альт-історія: Незалежна реформована НДР"),
    "YGWAR_RULE_GER_DDR_STAYS_DESC": ("East Germany remains a separate state throughout the 1990s.", "ГДР сохраняет независимость в 1990-е годы.", "НДР залишається окремою державою у 1990-ті роки."),

    "YGWAR_GULF_CRISIS_PATH": ("Middle East — 1990 Gulf Crisis", "Ближний Восток — Кризис в Заливе 1990", "Близький Схід — Криза в Затоці 1990"),
    "YGWAR_GULF_DEFAULT_DESC": ("Iraq invades Kuwait in August 1990.", "Ирак вторгается в Кувейт в августе 1990 года.", "Ірак вторгається в Кувейт у серпні 1990 року."),
    "YGWAR_RULE_GULF_WAR": ("Historical Gulf War (Aug 1990)", "Историческая война в Заливе (1990)", "Історична війна в Затоці (1990)"),
    "YGWAR_RULE_GULF_WAR_DESC": ("Iraq invades Kuwait, triggering Operation Desert Storm.", "Вторжение в Кувейт и операция «Буря в пустыне».", "Вторгнення в Кувейт та операція «Буря в пустелі»."),
    "YGWAR_RULE_GULF_PEACE": ("Alt-History: Diplomatic Oil Settlement", "Альт-история: Дипломатическое урегулирование", "Альт-історія: Дипломатичне врегулювання"),
    "YGWAR_RULE_GULF_PEACE_DESC": ("Baghdad and Kuwait settle the oil dispute peacefully.", "Багдад и Кувейт избегают войны.", "Багдад і Кувейт врегульовують суперечку без війни."),
}


def wire_rules_into_continental_events():
    fp = os.path.join(MOD_DIR, "events", "YGwar_continental_events.txt")
    txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
    if "YGWAR_GULF_CRISIS_PATH" in txt:
        return False

    # 1. Gulf Crisis (YGwarGeo.1): respect GULF_PEACEFUL_SETTLEMENT
    txt = txt.replace(
        "\toption = {\n\t\tname = YGwarGeo.1.a\n\t\tai_chance = { factor = 95 }",
        "\toption = {\n\t\tname = YGwarGeo.1.a\n\t\tai_chance = {\n\t\t\tfactor = 95\n\t\t\tmodifier = { factor = 0 has_game_rule = { rule = YGWAR_GULF_CRISIS_PATH option = GULF_PEACEFUL_SETTLEMENT } }\n\t\t}",
        1,
    )
    txt = txt.replace(
        "\toption = {\n\t\tname = YGwarGeo.1.b\n\t\tai_chance = { factor = 5 }",
        "\toption = {\n\t\tname = YGwarGeo.1.b\n\t\tai_chance = {\n\t\t\tfactor = 5\n\t\t\tmodifier = { add = 100 has_game_rule = { rule = YGWAR_GULF_CRISIS_PATH option = GULF_PEACEFUL_SETTLEMENT } }\n\t\t}",
        1,
    )

    # 2. German Reunification (YGwarGeo.4): skip trigger if GER_INDEPENDENT_DDR
    txt = txt.replace(
        "\ttrigger = {\n\t\ttag = GER\n\t\tdate > 1990.10.2\n\t\tcountry_exists = DDR",
        "\ttrigger = {\n\t\ttag = GER\n\t\tdate > 1990.10.2\n\t\tcountry_exists = DDR\n\t\tNOT = { has_game_rule = { rule = YGWAR_GER_REUNIFICATION_PATH option = GER_INDEPENDENT_DDR } }",
        1,
    )

    # 3. USSR Dissolution (YGwarGeo.8): respect SOV_GKCHP_SURVIVAL & BoP!
    txt = txt.replace(
        "\toption = {\n\t\tname = YGwarGeo.8.a\n\t\tai_chance = { factor = 95 }",
        "\toption = {\n\t\tname = YGwarGeo.8.a\n\t\tai_chance = {\n\t\t\tfactor = 95\n\t\t\tmodifier = { factor = 0 has_game_rule = { rule = YGWAR_SOV_FATE_PATH option = SOV_GKCHP_SURVIVAL } }\n\t\t\tmodifier = { factor = 0 has_global_flag = ygwar_gkchp_victory }\n\t\t}",
        1,
    )
    txt = txt.replace(
        "\toption = {\n\t\tname = YGwarGeo.8.b\n\t\tai_chance = { factor = 5 }",
        "\toption = {\n\t\tname = YGwarGeo.8.b\n\t\tai_chance = {\n\t\t\tfactor = 5\n\t\t\tmodifier = { add = 100 has_game_rule = { rule = YGWAR_SOV_FATE_PATH option = SOV_GKCHP_SURVIVAL } }\n\t\t\tmodifier = { add = 100 has_global_flag = ygwar_gkchp_victory }\n\t\t}",
        1,
    )

    with open(fp, "w", encoding="utf-8") as f:
        f.write(txt)
    return True


def main():
    with open(os.path.join(MOD_DIR, "common/bop/YGwar_bop.txt"), "w", encoding="utf-8") as f:
        f.write(BOP_TXT)
    with open(os.path.join(MOD_DIR, "common/decisions/categories/YGwar_bop_cat.txt"), "w", encoding="utf-8") as f:
        f.write(BOP_CAT_TXT)
    with open(os.path.join(MOD_DIR, "common/decisions/YGwar_bop_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(BOP_DEC_TXT)
    with open(os.path.join(MOD_DIR, "common/game_rules/YGwar_1990s_rules.txt"), "w", encoding="utf-8") as f:
        f.write(GAME_RULES_TXT)
    with open(os.path.join(MOD_DIR, "common/on_actions/YGwar_on_actions.txt"), "w", encoding="utf-8") as f:
        f.write(ON_ACTIONS_TXT)

    wired = wire_rules_into_continental_events()

    for idx, lang in enumerate(["english", "russian", "ukrainian"]):
        fp = os.path.join(MOD_DIR, "localisation", lang, f"YGwar_bop_and_rules_l_{lang}.yml")
        lines = [f"l_{lang}:\n"]
        for k, vals in LOC.items():
            lines.append(f' {k}:0 "{vals[idx]}"\n')
        with open(fp, "w", encoding="utf-8-sig") as f:
            f.writelines(lines)

    print(f"Created BoP (YUG/SOV/UKR), BoP decisions, 4 custom 1990s game rules (wired={wired}), and EN/RU/UK loc.")


if __name__ == "__main__":
    main()
