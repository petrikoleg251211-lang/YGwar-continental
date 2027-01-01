#!/usr/bin/env python3
"""
STAGE 4: Federation Unity (0-100) System — extends existing `federation_cohesion`
variable and `YGwar_on_actions.txt` without duplicating existing systems.
Features:
 - Dynamic unity tier ideas (80-100 Stable, 55-79 Strained, 30-54 Crisis, 0-29 Collapse)
 - Weekly recalculation driven by economy/inflation, elections, repression, talks & external pressure
 - Two mutually exclusive strategic branches:
     * Forceful Suppression (YUG_branch_forceful_suppression)
     * Self-Determination / Confederation (YUG_branch_self_determination)
 - Threshold events (namespace YGwarU): 1990 republic elections, mass rallies, JNA desertion,
   external diplomatic pressure, and critical secession collapse (<25).
 - Trilingual EN/RU/UK localisation (UTF-8 BOM).
"""
import os

MOD = "/home/antigravity/repos/YGwar"

IDEAS_TXT = """# YGwar Stage 4 — Federation Unity (0-100) Tier Modifiers
ideas = {
\tcountry = {
\t\tYUG_unity_stable = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.08
\t\t\t\tpolitical_power_gain = 0.10
\t\t\t}
\t\t}
\t\tYUG_unity_strained = {
\t\t\tpicture = generic_disjointed_gov
\t\t\tmodifier = {
\t\t\t\tstability_factor = -0.05
\t\t\t\tpolitical_power_gain = -0.05
\t\t\t}
\t\t}
\t\tYUG_unity_crisis = {
\t\t\tpicture = generic_disjointed_gov
\t\t\tmodifier = {
\t\t\t\tstability_factor = -0.15
\t\t\t\tpolitical_power_gain = -0.15
\t\t\t\tindustrial_capacity_factory = -0.10
\t\t\t\tconscription_factor = -0.15
\t\t\t}
\t\t}
\t\tYUG_unity_collapse = {
\t\t\tpicture = generic_disjointed_gov
\t\t\tmodifier = {
\t\t\t\tstability_factor = -0.28
\t\t\t\tpolitical_power_gain = -0.30
\t\t\t\tarmy_org_factor = -0.18
\t\t\t\tconscription_factor = -0.35
\t\t\t\tsurrender_limit = -0.10
\t\t\t}
\t\t}
\t\tYUG_forceful_suppression_doctrine = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tarmy_attack_factor = 0.06
\t\t\t\tstability_factor = -0.06
\t\t\t}
\t\t}
\t\tYUG_self_determination_doctrine = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.08
\t\t\t\tpolitical_power_gain = 0.12
\t\t\t\tdemocratic_drift = 0.04
\t\t\t}
\t\t}
\t}
}
"""

EFFECTS_TXT = """# YGwar Stage 4 — Weekly Federation Unity (0-100) Evaluator
# Called from on_weekly for YUG alongside YGwar_crisis_tick.
YGwar_unity_weekly_eval = {
\tif = {
\t\tlimit = { tag = YUG NOT = { has_country_flag = YGwar_dissolution_finished } }

\t\t# Economic & inflation drag
\t\tif = {
\t\t\tlimit = { check_variable = { YGwar_inflation > 45 } }
\t\t\tadd_to_variable = { federation_cohesion = -1 }
\t\t}
\t\t# External pressure / embargo drag
\t\tif = {
\t\t\tlimit = { OR = { has_idea = YGwarI_embargo_strict has_idea = YGwarI_embargo_grey } }
\t\t\tadd_to_variable = { federation_cohesion = -1 }
\t\t}
\t\t# Active branch effects
\t\tif = {
\t\t\tlimit = { has_country_flag = YGwar_branch_force }
\t\t\tadd_to_variable = { federation_cohesion = -1 }
\t\t}
\t\tif = {
\t\t\tlimit = { has_country_flag = YGwar_branch_self_det }
\t\t\tadd_to_variable = { federation_cohesion = 0.5 }
\t\t}
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }

\t\t# Sync tier spirit (0-100)
\t\tremove_ideas = YUG_unity_stable
\t\tremove_ideas = YUG_unity_strained
\t\tremove_ideas = YUG_unity_crisis
\t\tremove_ideas = YUG_unity_collapse
\t\tif = {
\t\t\tlimit = { check_variable = { federation_cohesion > 79 } }
\t\t\tadd_ideas = YUG_unity_stable
\t\t}
\t\telse_if = {
\t\t\tlimit = { check_variable = { federation_cohesion > 54 } }
\t\t\tadd_ideas = YUG_unity_strained
\t\t}
\t\telse_if = {
\t\t\tlimit = { check_variable = { federation_cohesion > 29 } }
\t\t\tadd_ideas = YUG_unity_crisis
\t\t}
\t\telse = {
\t\t\tadd_ideas = YUG_unity_collapse
\t\t}

\t\t# Threshold triggers: Rallies (<60), Desertion (<45), Critical Secession (<25)
\t\tif = {
\t\t\tlimit = { check_variable = { federation_cohesion < 60 } NOT = { has_country_flag = YGwarU_rallies_fired } }
\t\t\tset_country_flag = YGwarU_rallies_fired
\t\t\tcountry_event = { id = YGwarU.2 days = 2 }
\t\t}
\t\tif = {
\t\t\tlimit = { check_variable = { federation_cohesion < 45 } NOT = { has_country_flag = YGwarU_desertion_fired } }
\t\t\tset_country_flag = YGwarU_desertion_fired
\t\t\tcountry_event = { id = YGwarU.3 days = 2 }
\t\t}
\t\tif = {
\t\t\tlimit = { check_variable = { federation_cohesion < 25 } NOT = { has_country_flag = YGwarU_collapse_fired } NOT = { has_country_flag = YGwar_federation_stabilized } }
\t\t\tset_country_flag = YGwarU_collapse_fired
\t\t\tcountry_event = { id = YGwarU.4 days = 2 }
\t\t}
\t}
}
"""

DECISIONS_TXT = """# YGwar Stage 4 — Federation Unity (0-100) Strategic Branches & Controls
YGwar_federal_category = {
\tYUG_branch_forceful_suppression = {
\t\ticon = decision_generic_military_pressure
\t\tpriority = 20
\t\tvisible = {
\t\t\ttag = YUG
\t\t\tNOT = { has_country_flag = YGwar_branch_force }
\t\t\tNOT = { has_country_flag = YGwar_branch_self_det }
\t\t}
\t\tcost = 50
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 8 }
\t\tcomplete_effect = {
\t\t\tset_country_flag = YGwar_branch_force
\t\t\tadd_ideas = YUG_forceful_suppression_doctrine
\t\t\tadd_to_variable = { militia_loyalty = 15 }
\t\t\tclamp_variable = { var = militia_loyalty min = 0 max = 100 }
\t\t\tadd_to_variable = { federation_cohesion = -12 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t}
\t}

\tYUG_branch_self_determination = {
\t\ticon = decision_generic_political_pressure
\t\tpriority = 19
\t\tvisible = {
\t\t\ttag = YUG
\t\t\tNOT = { has_country_flag = YGwar_branch_force }
\t\t\tNOT = { has_country_flag = YGwar_branch_self_det }
\t\t}
\t\tcost = 50
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 2 }
\t\tcomplete_effect = {
\t\t\tset_country_flag = YGwar_branch_self_det
\t\t\tadd_ideas = YUG_self_determination_doctrine
\t\t\tadd_to_variable = { federation_cohesion = 14 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t\tadd_stability = 0.05
\t\t}
\t}

\tYUG_disarm_republic_to_depots = {
\t\ticon = generic_prepare_civil_war
\t\tpriority = 15
\t\tvisible = { tag = YUG has_country_flag = YGwar_branch_force }
\t\tcost = 45
\t\tdays_re_enable = 120
\t\tai_will_do = { factor = 6 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = { type = yug_m70_equipment amount = 3500 producer = YUG }
\t\t\tadd_to_variable = { federation_cohesion = -8 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t\tadd_war_support = 0.04
\t\t}
\t}

\tYUG_suppress_protest_rallies = {
\t\ticon = generic_army_support
\t\tpriority = 14
\t\tvisible = { tag = YUG has_country_flag = YGwar_branch_force }
\t\tcost = 35
\t\tdays_re_enable = 90
\t\tai_will_do = { factor = 4 }
\t\tcomplete_effect = {
\t\t\tadd_stability = 0.04
\t\t\tadd_to_variable = { militia_loyalty = 8 }
\t\t\tclamp_variable = { var = militia_loyalty min = 0 max = 100 }
\t\t\tadd_to_variable = { federation_cohesion = -6 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t}
\t}

\tYUG_asymmetric_confederation_summit = {
\t\ticon = decision_generic_political_pressure
\t\tpriority = 15
\t\tvisible = { tag = YUG has_country_flag = YGwar_branch_self_det }
\t\tcost = 60
\t\tdays_re_enable = 120
\t\tai_will_do = { factor = 6 }
\t\tcomplete_effect = {
\t\t\tadd_to_variable = { federation_cohesion = 10 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t\tadd_stability = 0.04
\t\t\tadd_political_power = 30
\t\t}
\t}

\tYUG_republic_economic_autonomy = {
\t\ticon = decision_generic_construct_civilian
\t\tpriority = 14
\t\tvisible = { tag = YUG has_country_flag = YGwar_branch_self_det }
\t\tcost = 50
\t\tdays_re_enable = 120
\t\tai_will_do = { factor = 5 }
\t\tcomplete_effect = {
\t\t\tadd_to_variable = { federation_cohesion = 8 }
\t\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\t\tadd_to_variable = { YGwar_inflation = -6 }
\t\t\tclamp_variable = { var = YGwar_inflation min = 0 max = 100 }
\t\t}
\t}
}
"""

EVENTS_TXT = """add_namespace = YGwarU

# 1. April 1990 — Multi-Party Republic Elections
country_event = {
\tid = YGwarU.1
\ttitle = YGwarU.1.t
\tdesc = YGwarU.1.d
\tpicture = GFX_news_event_ygwar_balkans
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1990.4.22
\t}
\tmean_time_to_happen = { days = 3 }

\toption = {
\t\tname = YGwarU.1.a
\t\tai_chance = { factor = 80 }
\t\tadd_to_variable = { federation_cohesion = -14 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\tset_country_flag = YGwar_branch_force
\t\tadd_ideas = YUG_forceful_suppression_doctrine
\t}
\toption = {
\t\tname = YGwarU.1.b
\t\tai_chance = { factor = 20 }
\t\tadd_to_variable = { federation_cohesion = 8 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\tset_country_flag = YGwar_branch_self_det
\t\tadd_ideas = YUG_self_determination_doctrine
\t\tadd_political_power = -60
\t}
}

# 2. Threshold <60: Mass Rallies & Strikes Across the Republics
country_event = {
\tid = YGwarU.2
\ttitle = YGwarU.2.t
\tdesc = YGwarU.2.d
\tpicture = GFX_news_event_ygwar_balkans
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarU.2.a
\t\tai_chance = { factor = 75 }
\t\tadd_stability = -0.05
\t\tadd_to_variable = { federation_cohesion = -8 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\tadd_to_variable = { militia_loyalty = 6 }
\t\tclamp_variable = { var = militia_loyalty min = 0 max = 100 }
\t}
\toption = {
\t\tname = YGwarU.2.b
\t\tai_chance = { factor = 25 }
\t\tadd_political_power = -75
\t\tadd_to_variable = { federation_cohesion = 6 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t}
}

# 3. Threshold <45: Wave of Conscript Desertion from JNA
country_event = {
\tid = YGwarU.3
\ttitle = YGwarU.3.t
\tdesc = YGwarU.3.d
\tpicture = GFX_news_event_ygwar_balkans
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarU.3.a
\t\tai_chance = { factor = 80 }
\t\tadd_manpower = -35000
\t\tadd_to_variable = { militia_loyalty = -12 }
\t\tclamp_variable = { var = militia_loyalty min = 0 max = 100 }
\t\tadd_to_variable = { federation_cohesion = -8 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t}
\toption = {
\t\tname = YGwarU.3.b
\t\tai_chance = { factor = 20 }
\t\tadd_manpower = -50000
\t\tadd_political_power = -50
\t\tadd_to_variable = { federation_cohesion = 5 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t}
}

# 4. Threshold <25: Critical Collapse of Federal Authority
country_event = {
\tid = YGwarU.4
\ttitle = YGwarU.4.t
\tdesc = YGwarU.4.d
\tpicture = GFX_news_event_ygwar_balkans
\tis_triggered_only = yes

\toption = {
\t\tname = YGwarU.4.a
\t\tai_chance = { factor = 85 }
\t\tadd_stability = -0.10
\t\tadd_war_support = 0.10
\t\tset_country_flag = YGwar_unity_critical_collapse
\t}
\toption = {
\t\tname = YGwarU.4.b
\t\tai_chance = { factor = 15 }
\t\tset_country_flag = YGwar_peaceful_dissolution_path
\t\tadd_stability = 0.05
\t\tadd_political_power = -100
\t}
}

# 5. External Diplomatic Pressure (EC Troika & Western Ultimatum)
country_event = {
\tid = YGwarU.5
\ttitle = YGwarU.5.t
\tdesc = YGwarU.5.d
\tpicture = GFX_news_event_ygwar_berlin
\tfire_only_once = yes
\ttrigger = {
\t\ttag = YUG
\t\tdate > 1991.5.15
\t}
\tmean_time_to_happen = { days = 5 }

\toption = {
\t\tname = YGwarU.5.a
\t\tai_chance = { factor = 80 }
\t\tadd_to_variable = { federation_cohesion = -10 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\tadd_war_support = 0.06
\t}
\toption = {
\t\tname = YGwarU.5.b
\t\tai_chance = { factor = 20 }
\t\tadd_to_variable = { federation_cohesion = 6 }
\t\tclamp_variable = { var = federation_cohesion min = 0 max = 100 }
\t\tadd_political_power = -60
\t}
}
"""

def hook_on_actions():
    p = os.path.join(MOD, "common/on_actions/YGwar_on_actions.txt")
    txt = open(p, encoding="utf-8").read()
    if "YGwar_unity_weekly_eval = yes" not in txt:
        txt = txt.replace("YGwar_crisis_tick = yes", "YGwar_crisis_tick = yes\n\t\t\t\tYGwar_unity_weekly_eval = yes")
        with open(p, "w", encoding="utf-8") as f:
            f.write(txt)

def write_loc():
    en = """l_english:
 YUG_unity_stable:0 "Federation Unity: Stable (80-100)"
 YUG_unity_stable_desc:0 "Federal institutions retain broad authority across the six republics."
 YUG_unity_strained:0 "Federation Unity: Strained (55-79)"
 YUG_unity_strained_desc:0 "Growing constitutional disputes and economic tension test federal cohesion."
 YUG_unity_crisis:0 "Federation Unity: Deep Crisis (30-54)"
 YUG_unity_crisis_desc:0 "Mass rallies, boycotts, and republican defiance paralyze federal governance."
 YUG_unity_collapse:0 "Federation Unity: Imminent Collapse (0-29)"
 YUG_unity_collapse_desc:0 "Desertions, parallel armies, and republican sovereignty push Yugoslavia to breakup."
 YUG_forceful_suppression_doctrine:0 "Doctrine of Forceful Preservation"
 YUG_forceful_suppression_doctrine_desc:0 "Belgrade relies on JNA military strength and special police to hold the federation together."
 YUG_self_determination_doctrine:0 "Doctrine of Self-Determination"
 YUG_self_determination_doctrine_desc:0 "Belgrade seeks negotiated confederation or peaceful constitutional separation."
 YUG_branch_forceful_suppression:0 "Path of Forceful Suppression"
 YUG_branch_forceful_suppression_desc:0 "Authorize the JNA and federal security forces to suppress secession by force."
 YUG_branch_self_determination:0 "Path of Self-Determination & Confederation"
 YUG_branch_self_determination_desc:0 "Open sovereign negotiations with the republics toward an asymmetric confederation."
 YUG_disarm_republic_to_depots:0 "Confiscate Republic TO Arsenals"
 YUG_disarm_republic_to_depots_desc:0 "Order the JNA to seize Territorial Defense weapons depots into federal stocks."
 YUG_suppress_protest_rallies:0 "Deploy Special Police Against Rallies"
 YUG_suppress_protest_rallies_desc:0 "Use federal security detachments to disperse anti-government protests."
 YUG_asymmetric_confederation_summit:0 "Convene Presidents' Confederation Summit"
 YUG_asymmetric_confederation_summit_desc:0 "Host federal negotiations to restore republican confidence and unity."
 YUG_republic_economic_autonomy:0 "Grant Republic Fiscal Autonomy"
 YUG_republic_economic_autonomy_desc:0 "Ease federal budget transfers and stabilize dinar inflation across the republics."
 YGwarU.1.t:0 "1990 Multi-Party Elections in the Republics"
 YGwarU.1.d:0 "Nationalist and reformist movements have swept multi-party elections in Slovenia and Croatia, openly challenging Belgrade's federal model. The Presidency must decide between forceful centralization or negotiated self-determination."
 YGwarU.1.a:0 "Hold the Federation by Force!"
 YGwarU.1.b:0 "Negotiate a Reformed Confederation."
 YGwarU.2.t:0 "Mass Rallies and Strikes Erupt"
 YGwarU.2.d:0 "Falling unity and spiraling economic hardship have brought hundreds of thousands onto the streets of Belgrade, Zagreb, and Ljubljana."
 YGwarU.2.a:0 "Deploy riot police and maintain order!"
 YGwarU.2.b:0 "Make political concessions to calm the streets."
 YGwarU.3.t:0 "Wave of Conscript Desertions Hits the JNA"
 YGwarU.3.d:0 "As federation unity plunges below 45, thousands of Slovenian, Croatian, and Kosovar conscripts are refusing JNA call-ups or deserting back to their home republics."
 YGwarU.3.a:0 "Enforce military tribunals and tighten JNA ranks."
 YGwarU.3.b:0 "Release reluctant conscripts to avoid mutiny."
 YGwarU.4.t:0 "Collapse of Federal Authority"
 YGwarU.4.d:0 "Federation unity has fallen below the point of no return (25). Republican parliaments are declaring full sovereignty and arming their own forces."
 YGwarU.4.a:0 "Mobilize the JNA — no republic leaves without a fight!"
 YGwarU.4.b:0 "Accept peaceful constitutional separation."
 YGwarU.5.t:0 "European Community Diplomatic Ultimatum"
 YGwarU.5.d:0 "Envoys from the European Community warn Belgrade that using military force against the republics will trigger economic sanctions and diplomatic isolation."
 YGwarU.5.a:0 "Reject foreign interference in Yugoslav affairs!"
 YGwarU.5.b:0 "Accept EC mediation talks."
"""
    ru = """l_russian:
 YUG_unity_stable:0 "Единство Федерации: стабильно (80–100)"
 YUG_unity_stable_desc:0 "Федеральные институты сохраняют авторитет во всех шести республиках."
 YUG_unity_strained:0 "Единство Федерации: напряжённость (55–79)"
 YUG_unity_strained_desc:0 "Конституционные споры и экономический кризис расшатывают союз."
 YUG_unity_crisis:0 "Единство Федерации: глубокий кризис (30–54)"
 YUG_unity_crisis_desc:0 "Массовые митинги, бойкоты и неповиновение республик парализуют власть."
 YUG_unity_collapse:0 "Единство Федерации: угроза распада (0–29)"
 YUG_unity_collapse_desc:0 "Дезертирство, параллельные армии и провозглашение суверенитета ведут к распаду."
 YUG_forceful_suppression_doctrine:0 "Доктрина силового удержания"
 YUG_forceful_suppression_doctrine_desc:0 "Белград опирается на ЮНА и спецполицию для удержания федерации силой."
 YUG_self_determination_doctrine:0 "Доктрина самоопределения"
 YUG_self_determination_doctrine_desc:0 "Белград ведёт переговоры о конфедерации или мирном разводе."
 YUG_branch_forceful_suppression:0 "Курс силового подавления"
 YUG_branch_forceful_suppression_desc:0 "Уполномочить ЮНА и органы безопасности подавить сепаратизм силой."
 YUG_branch_self_determination:0 "Курс самоопределения и конфедерации"
 YUG_branch_self_determination_desc:0 "Начать переговоры с республиками об асимметричной конфедерации."
 YUG_disarm_republic_to_depots:0 "Изъять арсеналы республиканской ТО"
 YUG_disarm_republic_to_depots_desc:0 "Приказать ЮНА забрать склады территориальной обороны под федеральный контроль."
 YUG_suppress_protest_rallies:0 "Разогнать протестные митинги"
 YUG_suppress_protest_rallies_desc:0 "Направить спецподразделения милиции против уличных протестов."
 YUG_asymmetric_confederation_summit:0 "Созвать саммит президентов республик"
 YUG_asymmetric_confederation_summit_desc:0 "Провести переговоры для восстановления доверия и единства."
 YUG_republic_economic_autonomy:0 "Расширить экономическую автономию"
 YUG_republic_economic_autonomy_desc:0 "Ослабить бюджетный диктат и сдержать инфляцию динара."
 YGwarU.1.t:0 "Многопартийные выборы 1990 года в республиках"
 YGwarU.1.d:0 "Национальные и реформистские партии побеждают на выборах в Словении и Хорватии, оспаривая белградскую модель федерации."
 YGwarU.1.a:0 "Удержать Федерацию силой!"
 YGwarU.1.b:0 "Начать переговоры о конфедерации."
 YGwarU.2.t:0 "Массовые митинги и забастовки"
 YGwarU.2.d:0 "Падение единства и экономические потрясения вывели сотни тысяч людей на улицы Белграда, Загреба и Любляны."
 YGwarU.2.a:0 "Ввести спецподразделения милиции!"
 YGwarU.2.b:0 "Пойти на политические уступки."
 YGwarU.3.t:0 "Волна дезертирства в ЮНА"
 YGwarU.3.d:0 "Единство упало ниже 45: тысячи призывников из Словении, Хорватии и Косово уклоняются от службы или покидают части ЮНА."
 YGwarU.3.a:0 "Ужесточить трибуналы и дисциплину!"
 YGwarU.3.b:0 "Демобилизовать ненадёжных призывников."
 YGwarU.4.t:0 "Крах федеральной власти"
 YGwarU.4.d:0 "Единство Федерации опустилось ниже критической отметки (25). Парламенты республик провозглашают суверенитет."
 YGwarU.4.a:0 "Мобилизовать ЮНА — ни одна республика не уйдёт без боя!"
 YGwarU.4.b:0 "Согласиться на мирное разделение."
 YGwarU.5.t:0 "Дипломатический ультиматум ЕС"
 YGwarU.5.d:0 "Посредники Европейского сообщества предупреждают Белград о санкциях в случае применения армии против республик."
 YGwarU.5.a:0 "Отвергнуть иностранное вмешательство!"
 YGwarU.5.b:0 "Принять посредничество ЕС."
"""
    uk = """l_ukrainian:
 YUG_unity_stable:0 "Єдність Федерації: стабільна (80–100)"
 YUG_unity_stable_desc:0 "Федеральні інститути зберігають авторитет у всіх шести республіках."
 YUG_unity_strained:0 "Єдність Федерації: напружена (55–79)"
 YUG_unity_strained_desc:0 "Конституційні суперечки та економічна криза розхитують союз."
 YUG_unity_crisis:0 "Єдність Федерації: глибока криза (30–54)"
 YUG_unity_crisis_desc:0 "Масові мітинги, бойкоти й непокора республік паралізують центр."
 YUG_unity_collapse:0 "Єдність Федерації: загроза розпаду (0–29)"
 YUG_unity_collapse_desc:0 "Дезертирство, паралельні армії та проголошення суверенітету ведуть до розпаду."
 YUG_forceful_suppression_doctrine:0 "Доктрина силового придушення"
 YUG_forceful_suppression_doctrine_desc:0 "Белград спирається на ЮНА та спецполіцію для утримання федерації силою."
 YUG_self_determination_doctrine:0 "Доктрина самовизначення"
 YUG_self_determination_doctrine_desc:0 "Белград веде переговори про конфедерацію або мирне розлучення."
 YUG_branch_forceful_suppression:0 "Гілка: Силове придушення"
 YUG_branch_forceful_suppression_desc:0 "Уповноважити ЮНА та органи безпеки придушити відокремлення силою."
 YUG_branch_self_determination:0 "Гілка: Самовизначення та конфедерація"
 YUG_branch_self_determination_desc:0 "Розпочати переговори з республіками про асиметричну конфедерацію."
 YUG_disarm_republic_to_depots:0 "Вилучити арсенали республіканської ТО"
 YUG_disarm_republic_to_depots_desc:0 "Наказати ЮНА перевести склади територіальної оборони під федеральний контроль."
 YUG_suppress_protest_rallies:0 "Придушити протестні мітинги"
 YUG_suppress_protest_rallies_desc:0 "Направити загони спецполіції для розгону вуличних протестів."
 YUG_asymmetric_confederation_summit:0 "Скликати саміт президентів республік"
 YUG_asymmetric_confederation_summit_desc:0 "Провести переговори для відновлення довіри та єдності."
 YUG_republic_economic_autonomy:0 "Надати економічну автономію республікам"
 YUG_republic_economic_autonomy_desc:0 "Послабити бюджетний тиск і приборкати інфляцію динара."
 YGwarU.1.t:0 "Багатопартійні вибори 1990 року в республіках"
 YGwarU.1.d:0 "Національні та реформістські рухи перемагають на виборах у Словенії та Хорватії, кидаючи виклик белградській моделі федерації."
 YGwarU.1.a:0 "Утримати Федерацію силою!"
 YGwarU.1.b:0 "Почати переговори про оновлену конфедерацію."
 YGwarU.2.t:0 "Масові мітинги та страйки в республіках"
 YGwarU.2.d:0 "Падіння єдності та економічний спад вивели сотні тисяч людей на вулиці Белграда, Загреба і Любляни."
 YGwarU.2.a:0 "Кинути спецполіцію на відновлення порядку!"
 YGwarU.2.b:0 "Піти на політичні поступки."
 YGwarU.3.t:0 "Хвиля дезертирства призовників із ЮНА"
 YGwarU.3.d:0 "Єдність впала нижче 45: тисячі призовників зі Словенії, Хорватії та Косово відмовляються служити або залишають частини ЮНА."
 YGwarU.3.a:0 "Запровадити військові трибунали й жорстку дисципліну!"
 YGwarU.3.b:0 "Демобілізувати нелояльних призовників."
 YGwarU.4.t:0 "Крах федеральної влади"
 YGwarU.4.d:0 "Єдність Федерації впала нижче критичної межі (25). Парламенти республік проголошують повний суверенітет."
 YGwarU.4.a:0 "Мобілізувати ЮНА — жодна республіка не вийде без бою!"
 YGwarU.4.b:0 "Погодитися на мирне конституційне розділення."
 YGwarU.5.t:0 "Дипломатичний тиск Європейської спільноти"
 YGwarU.5.d:0 "Посередники ЄС попереджають Белград про санкції в разі силового сценарію проти республік."
 YGwarU.5.a:0 "Відкинути зовнішнє втручання!"
 YGwarU.5.b:0 "Прийняти переговори за посередництва ЄС."
"""
    for lang, body in (("english", en), ("russian", ru), ("ukrainian", uk)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_unity_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write(body)

def main():
    with open(os.path.join(MOD, "common/ideas/YGwar_unity_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)
    with open(os.path.join(MOD, "common/scripted_effects/YGwar_unity_effects.txt"), "w", encoding="utf-8") as f:
        f.write(EFFECTS_TXT)
    with open(os.path.join(MOD, "common/decisions/YGwar_unity_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(DECISIONS_TXT)
    with open(os.path.join(MOD, "events/YGwar_unity_events.txt"), "w", encoding="utf-8") as f:
        f.write(EVENTS_TXT)
    hook_on_actions()
    write_loc()
    print("Stage 4 complete: Federation Unity 0-100 dynamic tiers, Force vs Self-Determination branches, 6 unity decisions, 5 threshold events (elections/rallies/desertion/collapse/EC pressure), EN/RU/UK loc.")

if __name__ == "__main__":
    main()
