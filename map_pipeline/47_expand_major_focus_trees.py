#!/usr/bin/env python3
"""
Step 47: Expand 8 Major Focus Trees (UKR, SOV, GER, TUR, IRQ, SER, CRO, BOS) with 144 New Focuses.
- Adds 18 deep 1990s historical & alt-history focuses to each of the 8 flagship countries (total +144 focuses),
  cleanly positioned in a non-overlapping right-hand strategic wing (x=24..34 or x=16..26).
- Creates 16 new national spirit ideas in `common/ideas/YGwar_1990s_expansion_ideas.txt`.
- Uses only guaranteed vanilla GFX_goal_generic_* / GFX_goal_support_* icons (zero missing GFX).
- Writes full EN / RU / UK localisation for every new focus, description, and national spirit.
Idempotent: strips any previous `# --- YGWAR_FOCUS_EXPANSION_START ---` block before inserting.
"""
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOCUS_DIR = os.path.join(MOD_DIR, "common", "national_focus")
IDEAS_DIR = os.path.join(MOD_DIR, "common", "ideas")

START_MARK = "\t# --- YGWAR_FOCUS_EXPANSION_START ---"
END_MARK = "\t# --- YGWAR_FOCUS_EXPANSION_END ---"

EXPANSION_IDEAS_TXT = """ideas = {
	country = {
		UKR_exp_nuclear_shield_idea = {
			picture = generic_secret_weapon
			modifier = {
				army_defence_factor = 0.12
				war_support_factor = 0.10
				justify_war_goal_time = 0.25
			}
		}
		UKR_exp_euro_reform_idea = {
			picture = generic_democratic_drift_bonus
			modifier = {
				production_speed_buildings_factor = 0.12
				research_speed_factor = 0.08
				stability_factor = 0.08
			}
		}
		SOV_exp_gkchp_mobilization_idea = {
			picture = generic_communism_drift_bonus
			modifier = {
				industrial_capacity_factory = 0.12
				conscription_factor = 0.10
				stability_factor = -0.05
			}
		}
		SOV_exp_energy_giant_idea = {
			picture = generic_production_bonus
			modifier = {
				fuel_gain_factor = 0.25
				local_resources_factor = 0.15
				consumer_goods_factor = -0.05
			}
		}
		GER_exp_maastricht_engine_idea = {
			picture = generic_goods_red_bonus
			modifier = {
				production_speed_industrial_complex_factor = 0.15
				trade_opinion_factor = 0.25
				research_speed_factor = 0.06
			}
		}
		GER_exp_bundeswehr_2000_idea = {
			picture = generic_army_bonus
			modifier = {
				army_org_factor = 0.10
				army_armor_attack_factor = 0.10
				planning_speed = 0.15
			}
		}
		TUR_exp_turkic_bridge_idea = {
			picture = generic_pp_unity_bonus
			modifier = {
				political_power_factor = 0.12
				trade_opinion_factor = 0.20
				production_speed_infrastructure_factor = 0.15
			}
		}
		TUR_exp_defense_boom_idea = {
			picture = generic_production_bonus
			modifier = {
				industrial_capacity_factory = 0.10
				army_infantry_attack_factor = 0.08
				experience_gain_air = 0.10
			}
		}
		IRQ_exp_republican_guard_idea = {
			picture = generic_manpower_bonus
			modifier = {
				army_core_defence_factor = 0.12
				army_armor_attack_factor = 0.10
				war_support_factor = 0.10
			}
		}
		IRQ_exp_sanctions_survival_idea = {
			picture = generic_production_bonus
			modifier = {
				production_factory_max_efficiency_factor = 0.10
				local_resources_factor = 0.15
				stability_factor = 0.06
			}
		}
		SER_exp_fortress_serbia_idea = {
			picture = generic_fortify_the_borders
			modifier = {
				army_core_defence_factor = 0.15
				army_org_factor = 0.08
				war_support_factor = 0.10
			}
		}
		SER_exp_balkan_renewal_idea = {
			picture = generic_democratic_drift_bonus
			modifier = {
				production_speed_buildings_factor = 0.12
				stability_factor = 0.10
				trade_opinion_factor = 0.20
			}
		}
		CRO_exp_guards_brigades_idea = {
			picture = generic_morale_bonus
			modifier = {
				army_attack_factor = 0.10
				army_speed_factor = 0.08
				planning_speed = 0.15
			}
		}
		CRO_exp_adriatic_boom_idea = {
			picture = generic_goods_red_bonus
			modifier = {
				industrial_capacity_dockyard = 0.15
				production_speed_industrial_complex_factor = 0.12
				stability_factor = 0.06
			}
		}
		BOS_exp_unbroken_bosnia_idea = {
			picture = generic_manpower_bonus
			modifier = {
				army_core_defence_factor = 0.18
				dig_in_speed_factor = 0.20
				war_support_factor = 0.12
			}
		}
		BOS_exp_dayton_rebuild_idea = {
			picture = generic_production_bonus
			modifier = {
				production_speed_buildings_factor = 0.15
				stability_factor = 0.12
				consumer_goods_factor = -0.05
			}
		}
	}
}
"""

# Specification for each of the 8 countries:
# file, base_x, list of 18 focuses:
# (id, icon, dx, y, cost, prereqs, mut_excl, reward_str, EN_title, RU_title, UK_title)
TREE_EXPANSIONS = {
    "YGwar_UKR_focus.txt": (28, [
        ("UKR_exp_crossroads", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 100\n\t\t\tadd_stability = 0.04",
         "Strategic Crossroads of the 1990s", "Стратегический выбор 1990-х", "Стратегічний вибір 1990-х"),

        # Branch A: Nuclear Shield & Intermarium (dx = -4)
        ("UKR_exp_rocket_forces", "GFX_goal_generic_secret_weapon", -4, 1, 7, ["UKR_exp_crossroads"], ["UKR_exp_hryvnia_reform"],
         "add_war_support = 0.10\n\t\t\tadd_tech_bonus = { name = UKR_exp_rocket_forces bonus = 0.75 uses = 2 category = rocketry }",
         "Secure Strategic Rocket Forces", "Сохранить ракетные войска", "Зберегти ракетні війська"),
        ("UKR_exp_malyshev_oplot", "GFX_goal_generic_army_tanks", -4, 2, 7, ["UKR_exp_rocket_forces"], [],
         "army_experience = 35\n\t\t\tadd_tech_bonus = { name = UKR_exp_malyshev_oplot bonus = 0.75 uses = 2 category = armor }",
         "Malyshev T-84 Oplot Program", "Программа танка Т-84 «Оплот»", "Програма танка Т-84 «Оплот»"),
        ("UKR_exp_antonov_airlift", "GFX_goal_generic_air_fighter", -4, 3, 7, ["UKR_exp_malyshev_oplot"], [],
         "air_experience = 40\n\t\t\tadd_tech_bonus = { name = UKR_exp_antonov_airlift bonus = 0.75 uses = 2 category = air_equipment }",
         "Antonov Aerospace & Airlift", "Авиагигант «Антонов»", "Авіагігант «Антонов»"),
        ("UKR_exp_intermarium_pact", "GFX_goal_generic_alliance", -4, 4, 7, ["UKR_exp_antonov_airlift"], [],
         "add_opinion_modifier = { target = POL modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = LIT modifier = large_increase }\n\t\t\tadd_ideas = UKR_exp_nuclear_shield_idea",
         "Intermarium Deterrence Shield", "Щит Междуморья", "Оборонний щит Міжмор'я"),

        # Branch B: Euro-Atlantic & Market Reforms (dx = 0)
        ("UKR_exp_hryvnia_reform", "GFX_goal_support_democracy", 0, 1, 7, ["UKR_exp_crossroads"], ["UKR_exp_rocket_forces"],
         "add_stability = 0.08\n\t\t\tadd_political_power = 80",
         "Hryvnia Monetary Stabilization", "Денежная реформа и гривна", "Грошова реформа та гривня"),
        ("UKR_exp_pfp_drills", "GFX_goal_generic_military_deal", 0, 2, 7, ["UKR_exp_hryvnia_reform"], [],
         "army_experience = 35\n\t\t\tadd_opinion_modifier = { target = ENG modifier = medium_increase }\n\t\t\tadd_opinion_modifier = { target = GER modifier = medium_increase }",
         "Partnership for Peace Exercises", "Учения «Партнёрство ради мира»", "Навчання «Партнерство заради миру»"),
        ("UKR_exp_sevastopol_hub", "GFX_goal_generic_construct_naval_dockyard", 0, 3, 7, ["UKR_exp_pfp_drills"], [],
         "navy_experience = 35\n\t\t\tif = { limit = { controls_state = 1108 } 1108 = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } } }",
         "Sevastopol & Odesa Maritime Hub", "Морской узел Севастополя и Одессы", "Морський вузол Севастополя та Одеси"),
        ("UKR_exp_euro_association", "GFX_goal_generic_improve_relations", 0, 4, 7, ["UKR_exp_sevastopol_hub"], [],
         "add_ideas = UKR_exp_euro_reform_idea\n\t\t\tadd_political_power = 100",
         "European Association Path", "Курс на европейскую ассоциацию", "Курс на європейську асоціацію"),

        # Branch C: Industrial & Military Backbone (dx = 4, 6)
        ("UKR_exp_dnipro_steel", "GFX_goal_generic_construct_civ_factory", 4, 1, 7, ["UKR_exp_crossroads"], [],
         "random_owned_controlled_state = { limit = { is_core_of = UKR } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Dnipro–Donbas Industrial Revival", "Возрождение индустрии Днепра и Донбасса", "Відродження індустрії Дніпра й Донбасу"),
        ("UKR_exp_yuzhmash", "GFX_goal_generic_construct_mil_factory", 4, 2, 7, ["UKR_exp_dnipro_steel"], [],
         "random_owned_controlled_state = { limit = { is_core_of = UKR } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Yuzhmash Defense Complex", "Оборонный комплекс «Южмаш»", "Оборонний комплекс «Південмаш»"),
        ("UKR_exp_carpathian_energy", "GFX_goal_generic_oil_refinery", 4, 3, 7, ["UKR_exp_yuzhmash"], [],
         "if = { limit = { controls_state = 1374 } 1374 = { add_resource = { type = oil amount = 10 } } }\n\t\t\tadd_fuel = 50000",
         "Carpathian Energy Security", "Энергетическая безопасность Карпат", "Енергетична безпека Прикарпаття"),
        ("UKR_exp_professional_zsu", "GFX_goal_generic_allies_build_infantry", 4, 4, 7, ["UKR_exp_carpathian_energy"], [],
         "army_experience = 40\n\t\t\tadd_manpower = 60000",
         "Professionalize the Armed Forces", "Профессиональная армия Украины", "Професіоналізація Збройних Сил"),
        ("UKR_exp_border_forts", "GFX_goal_generic_fortify_city", 6, 1, 5, ["UKR_exp_crossroads"], [],
         "add_war_support = 0.05\n\t\t\tadd_command_power = 40",
         "Fortify the Sovereign Frontiers", "Укрепить суверенные границы", "Укріпити суверенні кордони"),
        ("UKR_exp_black_sea_aviation", "GFX_goal_generic_air_naval_bomber", 6, 2, 7, ["UKR_exp_border_forts"], [],
         "air_experience = 30\n\t\t\tnavy_experience = 25",
         "Black Sea Naval Aviation", "Морская авиация Чёрного моря", "Морська авіація Чорного моря"),
        ("UKR_exp_rail_corridors", "GFX_goal_generic_construct_infrastructure", 6, 3, 5, ["UKR_exp_black_sea_aviation"], [],
         "random_owned_controlled_state = { limit = { is_core_of = UKR } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }",
         "Kyiv–Lviv–Odesa Rail Corridors", "Транспортные коридоры Украины", "Залізничні коридори Київ–Львів–Одеса"),
        ("UKR_exp_cyber_research", "GFX_goal_generic_scientific_exchange", 6, 4, 7, ["UKR_exp_rail_corridors"], [],
         "add_research_slot = 1",
         "National Academy of Sciences", "Национальная академия наук", "Національна академія наук"),
        ("UKR_exp_ukraine_2000", "GFX_goal_generic_demand_territory", 0, 5, 7, ["UKR_exp_intermarium_pact", "UKR_exp_euro_association", "UKR_exp_professional_zsu"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08\n\t\t\tadd_war_support = 0.08",
         "Ukraine 2000: Pillar of Eastern Europe", "Украина 2000: опора Восточной Европы", "Україна 2000: опора Східної Європи"),
    ]),

    "YGwar_SOV_focus.txt": (28, [
        ("SOV_exp_fate_of_union", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 100",
         "Fate of the Superpower", "Судьба сверхдержавы", "Доля наддержави"),

        # Branch A: GKChP Hardline Survival (dx = -4)
        ("SOV_exp_gkchp_planning", "GFX_goal_support_communism", -4, 1, 7, ["SOV_exp_fate_of_union"], ["SOV_exp_new_union_treaty"],
         "add_ideas = SOV_exp_gkchp_mobilization_idea\n\t\t\tif = { limit = { has_power_balance = { id = SOV_union_bop } } add_power_balance_value = { id = SOV_union_bop value = -0.25 } }",
         "Emergency State Planning (GKChP)", "Чрезвычайное планирование ГКЧП", "Надзвичайне планування ГКЧП"),
        ("SOV_exp_kgb_counter", "GFX_goal_generic_forceful_treaty", -4, 2, 7, ["SOV_exp_gkchp_planning"], [],
         "add_stability = 0.08\n\t\t\tadd_political_power = 100",
         "KGB Counter-Subversion Directive", "Директива КГБ о стабильности", "Директива КДБ про контррозвідку"),
        ("SOV_exp_warsaw_revival", "GFX_goal_generic_alliance", -4, 3, 7, ["SOV_exp_kgb_counter"], [],
         "add_war_support = 0.12\n\t\t\tarmy_experience = 40",
         "Preserve the Eastern Security Shield", "Сохранить Восточный щит", "Зберегти Східний щит безпеки"),
        ("SOV_exp_second_cold_war", "GFX_goal_generic_secret_weapon", -4, 4, 7, ["SOV_exp_warsaw_revival"], [],
         "add_tech_bonus = { name = SOV_exp_second_cold_war bonus = 0.75 uses = 2 category = nuclear }\n\t\t\tadd_command_power = 60",
         "Second Cold War Readiness", "Готовность ко Второй холодной войне", "Готовність до Другої холодної війни"),

        # Branch B: Post-Soviet Rebuild & Energy Superpower (dx = 0)
        ("SOV_exp_new_union_treaty", "GFX_goal_support_democracy", 0, 1, 7, ["SOV_exp_fate_of_union"], ["SOV_exp_gkchp_planning"],
         "add_stability = 0.06\n\t\t\tif = { limit = { has_power_balance = { id = SOV_union_bop } } add_power_balance_value = { id = SOV_union_bop value = 0.25 } }",
         "Sovereign Confederation Framework", "Конфедеративный союзный договор", "Конфедеративний договір республік"),
        ("SOV_exp_energy_giant", "GFX_goal_generic_oil_refinery", 0, 2, 7, ["SOV_exp_new_union_treaty"], [],
         "add_ideas = SOV_exp_energy_giant_idea\n\t\t\tadd_fuel = 100000",
         "Siberian Oil & Gas Mega-Consortium", "Сибирский нефтегазовый консорциум", "Сибірський нафтогазовий консорціум"),
        ("SOV_exp_economic_stabilization", "GFX_goal_generic_construct_civ_factory", 0, 3, 7, ["SOV_exp_energy_giant"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }",
         "Post-Crisis Market Stabilization", "Посткризисная стабилизация экономики", "Посткризова стабілізація економіки"),
        ("SOV_exp_csto_framework", "GFX_goal_generic_improve_relations", 0, 4, 7, ["SOV_exp_economic_stabilization"], [],
         "add_political_power = 120\n\t\t\tarmy_experience = 35",
         "Collective Security Treaty Framework", "Система коллективной безопасности", "Договір колективної безпеки"),

        # Branch C: 1990s Armed Forces & VPK (dx = 4, 6)
        ("SOV_exp_uvz_t90", "GFX_goal_generic_army_tanks", 4, 1, 7, ["SOV_exp_fate_of_union"], [],
         "army_experience = 40\n\t\t\tadd_tech_bonus = { name = SOV_exp_uvz_t90 bonus = 0.75 uses = 2 category = armor }",
         "Uralvagonzavod T-90 Program", "Программа танка Т-90 на УВЗ", "Програма танка Т-90 на УВЗ"),
        ("SOV_exp_sukhoi_flanker", "GFX_goal_generic_air_fighter", 4, 2, 7, ["SOV_exp_uvz_t90"], [],
         "air_experience = 45\n\t\t\tadd_tech_bonus = { name = SOV_exp_sukhoi_flanker bonus = 0.75 uses = 2 category = air_equipment }",
         "Sukhoi Su-27/30 Fleet Upgrade", "Модернизация истребителей Су-27/30", "Модернізація винищувачів Су-27/30"),
        ("SOV_exp_vdv_rapid", "GFX_goal_generic_special_forces", 4, 3, 7, ["SOV_exp_sukhoi_flanker"], [],
         "army_experience = 35\n\t\t\tadd_manpower = 100000",
         "Reorganize Rapid-Reaction VDV", "Реорганизация сил быстрого реагирования ВДВ", "Реорганізація сил швидкого реагування ПДВ"),
        ("SOV_exp_s300_grid", "GFX_goal_generic_fortify_city", 4, 4, 7, ["SOV_exp_vdv_rapid"], [],
         "add_war_support = 0.06\n\t\t\tair_experience = 30",
         "Integrated S-300 Air Defense Grid", "Единая система ПВО С-300", "Інтегрована система ППО С-300"),
        ("SOV_exp_northern_fleet", "GFX_goal_generic_navy_battleship", 6, 1, 7, ["SOV_exp_fate_of_union"], [],
         "navy_experience = 45\n\t\t\tadd_tech_bonus = { name = SOV_exp_northern_fleet bonus = 0.75 uses = 2 category = naval_equipment }",
         "Northern Fleet Arctic Bastion", "Арктический бастион Северного флота", "Арктичний бастіон Північного флоту"),
        ("SOV_exp_kuzbass_metals", "GFX_goal_generic_construct_mil_factory", 6, 2, 7, ["SOV_exp_northern_fleet"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Urals & Kuzbass Defense Foundries", "Оборонная металлургия Урала и Кузбасса", "Оборонна металургія Уралу й Кузбасу"),
        ("SOV_exp_motor_rifle", "GFX_goal_generic_army_motorized", 6, 3, 7, ["SOV_exp_kuzbass_metals"], [],
         "army_experience = 30\n\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 10000 producer = SOV }",
         "Mechanized Motor-Rifle Reform", "Реформа мотострелковых корпусов", "Реформа мотострілецьких корпусів"),
        ("SOV_exp_space_telemetry", "GFX_goal_generic_scientific_exchange", 6, 4, 7, ["SOV_exp_motor_rifle"], [],
         "add_research_slot = 1",
         "GLONASS & Aerospace Command", "ГЛОНАСС и космическое командование", "ГЛОНАСС і космічне командування"),
        ("SOV_exp_eurasian_titan", "GFX_goal_generic_demand_territory", 0, 5, 7, ["SOV_exp_second_cold_war", "SOV_exp_csto_framework", "SOV_exp_s300_grid"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08\n\t\t\tadd_war_support = 0.08",
         "Eurasian Power of the New Millennium", "Евразийская держава нового тысячелетия", "Євразійська держава нового тисячоліття"),
    ]),

    "YGwar_GER_focus.txt": (28, [
        ("GER_exp_unified_destiny", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 100\n\t\t\tadd_stability = 0.05",
         "Germany in the New Europe", "Германия в новой Европе", "Німеччина у новій Європі"),

        ("GER_exp_aufbau_ost", "GFX_goal_generic_construct_civ_factory", -4, 1, 7, ["GER_exp_unified_destiny"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }",
         "Aufbau Ost Reconstruction Fund", "Программа восстановления Востока", "Фонд відбудови Східної Німеччини"),
        ("GER_exp_eastern_autobahn", "GFX_goal_generic_construct_infrastructure", -4, 2, 7, ["GER_exp_aufbau_ost"], [],
         "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }\n\t\t\tadd_stability = 0.04",
         "Trans-German Autobahn & Rail", "Единая сеть автобанов и железных дорог", "Єдина мережа автобанів і залізниць"),
        ("GER_exp_maastricht_engine", "GFX_goal_support_democracy", -4, 3, 7, ["GER_exp_eastern_autobahn"], [],
         "add_ideas = GER_exp_maastricht_engine_idea",
         "Engine of the Maastricht Union", "Локомотив Маастрихтского союза", "Локомотив Маастрихтського союзу"),
        ("GER_exp_eurocorps", "GFX_goal_generic_alliance", -4, 4, 7, ["GER_exp_maastricht_engine"], [],
         "add_opinion_modifier = { target = FRA modifier = large_increase }\n\t\t\tarmy_experience = 35",
         "Franco-German Eurocorps", "Франко-германский Еврокорпус", "Франко-німецький Єврокорпус"),

        ("GER_exp_balkan_diplomacy", "GFX_goal_generic_improve_relations", 0, 1, 7, ["GER_exp_unified_destiny"], [],
         "add_political_power = 90\n\t\t\tadd_opinion_modifier = { target = CRO modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = SVN modifier = large_increase }",
         "Adriatic Diplomatic Recognition", "Дипломатическое признание республик", "Дипломатичне визнання адріатичних республік"),
        ("GER_exp_central_eu_corridor", "GFX_goal_generic_trade", 0, 2, 7, ["GER_exp_balkan_diplomacy"], [],
         "add_opinion_modifier = { target = POL modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = CZE modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = HUN modifier = large_increase }",
         "Central European Economic Corridor", "Центральноевропейский экономический коридор", "Центральноєвропейський економічний коридор"),
        ("GER_exp_balkan_stability_pact", "GFX_goal_generic_national_unity", 0, 3, 7, ["GER_exp_central_eu_corridor"], [],
         "add_stability = 0.06\n\t\t\tadd_political_power = 100",
         "Stability Pact for Southeastern Europe", "Пакт стабильности для Балкан", "Пакт стабільності для Південно-Східної Європи"),
        ("GER_exp_diplomatic_primacy", "GFX_goal_generic_propaganda", 0, 4, 7, ["GER_exp_balkan_stability_pact"], [],
         "add_political_power = 150",
         "Berlin's European Primacy", "Дипломатическое лидерство Берлина", "Дипломатичне лідерство Берліна"),

        ("GER_exp_integrate_nva", "GFX_goal_generic_military_deal", 4, 1, 7, ["GER_exp_unified_destiny"], [],
         "army_experience = 35\n\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 8000 producer = GER }",
         "Integrate Former NVA Arsenals", "Интеграция арсеналов ННА ГДР", "Інтеграція арсеналів колишньої ННА"),
        ("GER_exp_leopard_2a5", "GFX_goal_generic_army_tanks", 4, 2, 7, ["GER_exp_integrate_nva"], [],
         "add_tech_bonus = { name = GER_exp_leopard_2a5 bonus = 0.75 uses = 2 category = armor }\n\t\t\tarmy_experience = 30",
         "Krauss-Maffei Leopard 2A5", "Модернизация танков Leopard 2A5", "Модернізація танків Leopard 2A5"),
        ("GER_exp_eurofighter", "GFX_goal_generic_air_fighter", 4, 3, 7, ["GER_exp_leopard_2a5"], [],
         "air_experience = 45\n\t\t\tadd_tech_bonus = { name = GER_exp_eurofighter bonus = 0.75 uses = 2 category = air_equipment }",
         "Tornado & Eurofighter Modernization", "Программа Tornado и Eurofighter", "Програма Tornado та Eurofighter"),
        ("GER_exp_bundeswehr_2000", "GFX_goal_generic_allies_build_infantry", 4, 4, 7, ["GER_exp_eurofighter"], [],
         "add_ideas = GER_exp_bundeswehr_2000_idea",
         "Bundeswehr 2000 Rapid Reaction", "Бундесвер 2000: силы реагирования", "Бундесвер 2000: сили швидкого реагування"),
        ("GER_exp_kiel_shipyards", "GFX_goal_generic_construct_naval_dockyard", 6, 1, 7, ["GER_exp_unified_destiny"], [],
         "navy_experience = 35\n\t\t\tadd_tech_bonus = { name = GER_exp_kiel_shipyards bonus = 0.75 uses = 2 category = naval_equipment }",
         "Kiel & Bremen Frigate Program", "Фрегаты верфей Киля и Бремена", "Фрегати верфей Кіля та Бремена"),
        ("GER_exp_rheinmetall", "GFX_goal_generic_construct_mil_factory", 6, 2, 7, ["GER_exp_kiel_shipyards"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Rheinmetall Precision Artillery", "Высокоточная артиллерия Rheinmetall", "Високоточна артилерія Rheinmetall"),
        ("GER_exp_ruhr_tech", "GFX_goal_generic_scientific_exchange", 6, 3, 7, ["GER_exp_rheinmetall"], [],
         "add_research_slot = 1",
         "Max Planck & Fraunhofer Innovation", "Научный прорыв Общества Макса Планка", "Науковий прорив Інституту Макса Планка"),
        ("GER_exp_air_defense", "GFX_goal_generic_fortify_city", 6, 4, 5, ["GER_exp_ruhr_tech"], [],
         "air_experience = 25\n\t\t\tadd_command_power = 40",
         "Patriot & Roland Air Shield", "Зенитный щит Patriot и Roland", "Зенітний щит Patriot і Roland"),
        ("GER_exp_heart_of_europe", "GFX_goal_generic_national_unity", 0, 5, 7, ["GER_exp_eurocorps", "GER_exp_diplomatic_primacy", "GER_exp_bundeswehr_2000"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08",
         "The Industrial Heart of Europe", "Индустриальное сердце Европы", "Індустріальне серце Європи"),
    ]),

    "YGwar_TUR_focus.txt": (28, [
        ("TUR_exp_anatolian_century", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 100",
         "The Anatolian Century", "Анатолийское столетие", "Анатолійське століття"),

        ("TUR_exp_baku_ceyhan", "GFX_goal_generic_oil_refinery", -4, 1, 7, ["TUR_exp_anatolian_century"], [],
         "add_fuel = 60000\n\t\t\tadd_opinion_modifier = { target = AZR modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = GEO modifier = medium_increase }",
         "Baku–Ceyhan Energy Corridor", "Энергокоридор Баку — Джейхан", "Енергокоридор Баку — Джейхан"),
        ("TUR_exp_turkic_summit", "GFX_goal_generic_improve_relations", -4, 2, 7, ["TUR_exp_baku_ceyhan"], [],
         "add_ideas = TUR_exp_turkic_bridge_idea",
         "Summit of the Turkic Republics", "Саммит тюркских республик", "Саміт тюркських республік"),
        ("TUR_exp_black_sea_coop", "GFX_goal_generic_navy_doctrines_tactics", -4, 3, 7, ["TUR_exp_turkic_summit"], [],
         "navy_experience = 35\n\t\t\tadd_opinion_modifier = { target = UKR modifier = medium_increase }\n\t\t\tadd_opinion_modifier = { target = ROM modifier = medium_increase }",
         "Black Sea Economic & Naval Pact", "Черноморское сотрудничество", "Чорноморське економічне та морське партнерство"),
        ("TUR_exp_eurasian_hub", "GFX_goal_generic_construct_civ_factory", -4, 4, 7, ["TUR_exp_black_sea_coop"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Istanbul Eurasian Trade Hub", "Евразийский торговый узел Стамбула", "Євразійський торговий вузол Стамбула"),

        ("TUR_exp_bosnia_solidarity", "GFX_goal_generic_military_deal", 0, 1, 7, ["TUR_exp_anatolian_century"], [],
         "add_political_power = 75\n\t\t\tadd_opinion_modifier = { target = BOS modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = ALB modifier = large_increase }",
         "Balkan Solidarity Initiative", "Инициатива балканской солидарности", "Ініціатива балканської солідарності"),
        ("TUR_exp_aegean_deterrence", "GFX_goal_generic_navy_cruiser", 0, 2, 7, ["TUR_exp_bosnia_solidarity"], [],
         "navy_experience = 40\n\t\t\tadd_war_support = 0.06",
         "Aegean Sea Naval Deterrence", "Морское сдерживание в Эгейском море", "Морське стримування в Егейському морі"),
        ("TUR_exp_straits_fortress", "GFX_goal_generic_fortify_city", 0, 3, 7, ["TUR_exp_aegean_deterrence"], [],
         "add_command_power = 45\n\t\t\tadd_war_support = 0.05",
         "Fortify the Turkish Straits", "Укрепление Черноморских проливов", "Укріплення Босфору та Дарданелл"),
        ("TUR_exp_southern_flank", "GFX_goal_generic_alliance", 0, 4, 7, ["TUR_exp_straits_fortress"], [],
         "army_experience = 35\n\t\t\tadd_political_power = 90",
         "Pillar of NATO's Southern Flank", "Опора южного фланга НАТО", "Опора південного флангу НАТО"),

        ("TUR_exp_gap_project", "GFX_goal_generic_construct_infrastructure", 4, 1, 7, ["TUR_exp_anatolian_century"], [],
         "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "GAP Southeastern Anatolia Project", "Проект Юго-Восточной Анатолии (GAP)", "Мегапроєкт Південно-Східної Анатолії (GAP)"),
        ("TUR_exp_aselsan", "GFX_goal_generic_scientific_exchange", 4, 2, 7, ["TUR_exp_gap_project"], [],
         "add_tech_bonus = { name = TUR_exp_aselsan bonus = 0.75 uses = 2 category = electronics }",
         "Aselsan Radar & Defense Electronics", "Электроника и радары Aselsan", "Електроніка та радари Aselsan"),
        ("TUR_exp_tai_f16", "GFX_goal_generic_air_fighter", 4, 3, 7, ["TUR_exp_aselsan"], [],
         "air_experience = 45\n\t\t\tadd_tech_bonus = { name = TUR_exp_tai_f16 bonus = 0.75 uses = 2 category = air_equipment }",
         "TAI F-16 Co-Production Line", "Лицензионная сборка F-16 на TAI", "Ліцензійне виробництво F-16 на TAI"),
        ("TUR_exp_defense_boom", "GFX_goal_generic_construct_mil_factory", 4, 4, 7, ["TUR_exp_tai_f16"], [],
         "add_ideas = TUR_exp_defense_boom_idea",
         "Self-Reliant Turkish Defense Industry", "Самостоятельный турецкий ВПК", "Самостійний турецький ВПК"),
        ("TUR_exp_commando_brigades", "GFX_goal_generic_special_forces", 6, 1, 7, ["TUR_exp_anatolian_century"], [],
         "army_experience = 40\n\t\t\tadd_manpower = 50000",
         "Mountain Commando Brigades", "Горные бригады коммандос", "Гірські бригади командос"),
        ("TUR_exp_mechanized_corps", "GFX_goal_generic_army_tanks", 6, 2, 7, ["TUR_exp_commando_brigades"], [],
         "add_tech_bonus = { name = TUR_exp_mechanized_corps bonus = 0.75 uses = 2 category = armor }",
         "Modernize Armored Cavalry Corps", "Модернизация бронетанковых корпусов", "Модернізація бронетанкових корпусів"),
        ("TUR_exp_anatolian_steel", "GFX_goal_generic_construct_mil_factory", 6, 3, 7, ["TUR_exp_mechanized_corps"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Karabük & İskenderun Arsenals", "Металлургия Карабюка и Искендеруна", "Арсенали Карабюка та Іскендеруна"),
        ("TUR_exp_ankara_academy", "GFX_goal_generic_scientific_exchange", 6, 4, 7, ["TUR_exp_anatolian_steel"], [],
         "add_research_slot = 1",
         "Ankara Defense Sciences Academy", "Академия оборонных наук Анкары", "Академія оборонних наук Анкари"),
        ("TUR_exp_crossroads_power", "GFX_goal_generic_demand_territory", 0, 5, 7, ["TUR_exp_eurasian_hub", "TUR_exp_southern_flank", "TUR_exp_defense_boom"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08",
         "Power at the Crossroads of Continents", "Держава на перекрёстке континентов", "Держава на перехресті континентів"),
    ]),

    "YGwar_IRQ_focus.txt": (28, [
        ("IRQ_exp_decade_of_defiance", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 100\n\t\t\tadd_war_support = 0.06",
         "Decade of Mesopotamian Defiance", "Десятилетие вызова Багдада", "Десятиліття виклику Багдада"),

        ("IRQ_exp_kuwait_integration", "GFX_goal_generic_demand_territory", -4, 1, 7, ["IRQ_exp_decade_of_defiance"], [],
         "add_war_support = 0.10\n\t\t\tadd_fuel = 80000",
         "The 19th Province Strategy", "Стратегия 19-й провинции", "Стратегія 19-ї провінції"),
        ("IRQ_exp_republican_guard", "GFX_goal_generic_army_tanks", -4, 2, 7, ["IRQ_exp_kuwait_integration"], [],
         "add_ideas = IRQ_exp_republican_guard_idea\n\t\t\tarmy_experience = 40",
         "Republican Guard Lion Divisions", "Дивизии Республиканской гвардии", "Дивізії Республіканської гвардії"),
        ("IRQ_exp_scud_deterrence", "GFX_goal_generic_secret_weapon", -4, 3, 7, ["IRQ_exp_republican_guard"], [],
         "add_tech_bonus = { name = IRQ_exp_scud_deterrence bonus = 0.75 uses = 2 category = rocketry }\n\t\t\tair_experience = 30",
         "Al-Hussein Missile Deterrence", "Ракетное сдерживание «Аль-Хусейн»", "Ракетне стримування «Аль-Хусейн»"),
        ("IRQ_exp_pan_arab_front", "GFX_goal_generic_alliance", -4, 4, 7, ["IRQ_exp_scud_deterrence"], [],
         "add_opinion_modifier = { target = JOR modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = YEM modifier = large_increase }\n\t\t\tadd_political_power = 100",
         "Pan-Arab Solidarity Front", "Панарабский фронт солидарности", "Панарабський фронт солідарності"),

        ("IRQ_exp_euphrates_grid", "GFX_goal_generic_construct_civ_factory", 0, 1, 7, ["IRQ_exp_decade_of_defiance"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Rebuild the Tigris–Euphrates Grid", "Восстановление энергосети Тигра и Евфрата", "Відновлення енергомережі Тигру й Євфрату"),
        ("IRQ_exp_sanctions_busting", "GFX_goal_generic_trade", 0, 2, 7, ["IRQ_exp_euphrates_grid"], [],
         "add_ideas = IRQ_exp_sanctions_survival_idea",
         "Sanctions-Busting Trade Corridors", "Обход международной блокады", "Торгові коридори в обхід санкцій"),
        ("IRQ_exp_domestic_arsenals", "GFX_goal_generic_construct_mil_factory", 0, 3, 7, ["IRQ_exp_sanctions_busting"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Domestic Munitions Workshops", "Собственные военные мастерские", "Власні військові майстерні"),
        ("IRQ_exp_internal_security", "GFX_goal_generic_political_pressure", 0, 4, 7, ["IRQ_exp_domestic_arsenals"], [],
         "add_stability = 0.10\n\t\t\tadd_political_power = 80",
         "Tribal Loyalty & Internal Order", "Лояльность племён и внутренний порядок", "Лояльність племен і внутрішній порядок"),

        ("IRQ_exp_lion_of_babylon", "GFX_goal_generic_army_tanks", 4, 1, 7, ["IRQ_exp_decade_of_defiance"], [],
         "add_tech_bonus = { name = IRQ_exp_lion_of_babylon bonus = 0.75 uses = 2 category = armor }",
         "T-72 Lion of Babylon Upgrades", "Модернизация Т-72 «Лев Вавилона»", "Модернізація Т-72 «Лев Вавилона»"),
        ("IRQ_exp_kari_air_defense", "GFX_goal_generic_fortify_city", 4, 2, 7, ["IRQ_exp_lion_of_babylon"], [],
         "air_experience = 35\n\t\t\tadd_command_power = 40",
         "KARI Integrated Air Defense", "Система ПВО KARI", "Інтегрована система ППО KARI"),
        ("IRQ_exp_basra_forts", "GFX_goal_generic_fortify_city", 4, 3, 7, ["IRQ_exp_kari_air_defense"], [],
         "army_experience = 35\n\t\t\tadd_war_support = 0.06",
         "Fortify the Basra & Umm Qasr Line", "Укрепрайон Басры и Умм-Касра", "Укріпрайон Басри та Умм-Касра"),
        ("IRQ_exp_desert_mobile", "GFX_goal_generic_army_motorized", 4, 4, 7, ["IRQ_exp_basra_forts"], [],
         "army_experience = 35\n\t\t\tadd_manpower = 60000",
         "Desert Mechanized Counter-Doctrine", "Пустынная мобильная доктрина", "Пустельна мобільна доктрина"),
        ("IRQ_exp_kirkuk_oil", "GFX_goal_generic_oil_refinery", 6, 1, 7, ["IRQ_exp_decade_of_defiance"], [],
         "add_fuel = 100000\n\t\t\tadd_political_power = 60",
         "Expand Kirkuk & Rumaila Output", "Расширение добычи Киркука и Румайлы", "Розширення видобутку Кіркука й Румайли"),
        ("IRQ_exp_shatt_navy", "GFX_goal_generic_navy_doctrines_tactics", 6, 2, 7, ["IRQ_exp_kirkuk_oil"], [],
         "navy_experience = 30\n\t\t\tadd_equipment_to_stockpile = { type = convoy amount = 25 producer = IRQ }",
         "Shatt al-Arab Coastal Patrols", "Оборона Шатт-эль-Араба", "Оборона берегів Шатт-ель-Арабу"),
        ("IRQ_exp_baghdad_tech", "GFX_goal_generic_scientific_exchange", 6, 3, 7, ["IRQ_exp_shatt_navy"], [],
         "add_research_slot = 1",
         "Baghdad Military Research Bureau", "Багдадское конструкторское бюро", "Багдадське військове наукове бюро"),
        ("IRQ_exp_ew_bunkers", "GFX_goal_generic_radar", 6, 4, 5, ["IRQ_exp_baghdad_tech"], [],
         "add_tech_bonus = { name = IRQ_exp_ew_bunkers bonus = 0.75 uses = 1 category = electronics }",
         "Hardened Command Bunkers", "Защищённые командные бункеры", "Захищені командні бункери"),
        ("IRQ_exp_mesopotamia_reborn", "GFX_goal_generic_demand_territory", 0, 5, 7, ["IRQ_exp_pan_arab_front", "IRQ_exp_internal_security", "IRQ_exp_desert_mobile"], [],
         "add_political_power = 150\n\t\t\tadd_war_support = 0.10",
         "Mesopotamia Unbowed", "Непокорённая Месопотамия", "Нескорена Месопотамія"),
    ]),

    "YGwar_SER_focus.txt": (20, [
        ("SER_exp_belgrade_crossroads", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 90",
         "Belgrade at the Crossroads", "Белград на распутье", "Белград на роздоріжжі"),

        ("SER_exp_serb_unity", "GFX_goal_generic_demand_territory", -4, 1, 7, ["SER_exp_belgrade_crossroads"], ["SER_exp_democratic_renewal"],
         "add_war_support = 0.10\n\t\t\tadd_opinion_modifier = { target = RSB modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = RSK modifier = large_increase }",
         "Coordinate Across the Drina", "Единство по обе стороны Дрины", "Координація по обидва береги Дрини"),
        ("SER_exp_territorial_reserves", "GFX_goal_generic_allies_build_infantry", -4, 2, 7, ["SER_exp_serb_unity"], [],
         "add_manpower = 65000\n\t\t\tarmy_experience = 30",
         "Mobilize Territorial Reserves", "Мобилизация резервов обороны", "Мобілізація резервів територіальної оборони"),
        ("SER_exp_kosovo_bastion", "GFX_goal_generic_fortify_city", -4, 3, 7, ["SER_exp_territorial_reserves"], [],
         "add_war_support = 0.08\n\t\t\tadd_command_power = 40",
         "Defend Kosovo & Southern Approaches", "Оборона Косово и южных рубежей", "Оборона Косова та південних рубежів"),
        ("SER_exp_fortress_serbia", "GFX_goal_generic_military_deal", -4, 4, 7, ["SER_exp_kosovo_bastion"], [],
         "add_ideas = SER_exp_fortress_serbia_idea\n\t\t\tadd_opinion_modifier = { target = SOV modifier = large_increase }",
         "Fortress Serbia & Eastern Solidarity", "Крепость Сербия и союз с Востоком", "Фортеця Сербія та східна солідарність"),

        ("SER_exp_democratic_renewal", "GFX_goal_support_democracy", 0, 1, 7, ["SER_exp_belgrade_crossroads"], ["SER_exp_serb_unity"],
         "add_stability = 0.08\n\t\t\tadd_popularity = { ideology = democratic popularity = 0.15 }",
         "Democratic Renewal & Sanctions Relief", "Демократическое обновление и снятие санкций", "Демократичне оновлення та зняття санкцій"),
        ("SER_exp_dinar_avramovic", "GFX_goal_generic_construct_civ_factory", 0, 2, 7, ["SER_exp_democratic_renewal"], [],
         "add_stability = 0.06\n\t\t\tadd_political_power = 90",
         "Avramović Dinar Stabilization", "Стабилизация динара Аврамовича", "Стабілізація динара Аврамовича"),
        ("SER_exp_danube_industry", "GFX_goal_generic_construct_infrastructure", 0, 3, 7, ["SER_exp_dinar_avramovic"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Rebuild the Danubian Corridor", "Возрождение Дунайского коридора", "Відродження Дунайського коридору"),
        ("SER_exp_european_belgrade", "GFX_goal_generic_improve_relations", 0, 4, 7, ["SER_exp_danube_industry"], [],
         "add_ideas = SER_exp_balkan_renewal_idea",
         "Balkan Regional Reconciliation", "Региональное примирение на Балканах", "Регіональне примирення на Балканах"),

        ("SER_exp_zastava_krusik", "GFX_goal_generic_construct_mil_factory", 4, 1, 7, ["SER_exp_belgrade_crossroads"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Zastava & Krušik War Production", "Заводы «Застава» и «Крушик»", "Заводи «Застава» та «Крушик»"),
        ("SER_exp_m84_upgrade", "GFX_goal_generic_army_tanks", 4, 2, 7, ["SER_exp_zastava_krusik"], [],
         "add_tech_bonus = { name = SER_exp_m84_upgrade bonus = 0.75 uses = 2 category = armor }\n\t\t\tarmy_experience = 30",
         "M-84AB Armored Modernization", "Модернизация танков М-84АБ", "Модернізація танків М-84АБ"),
        ("SER_exp_pvo_sam", "GFX_goal_generic_air_fighter", 4, 3, 7, ["SER_exp_m84_upgrade"], [],
         "air_experience = 35\n\t\t\tadd_tech_bonus = { name = SER_exp_pvo_sam bonus = 0.75 uses = 2 category = electronics }",
         "Integrated Neva & Kub Air Defense", "Мобильная ПВО «Нева» и «Куб»", "Мобільна ППО «Нева» та «Куб»"),
        ("SER_exp_63rd_parachute", "GFX_goal_generic_special_forces", 4, 4, 7, ["SER_exp_pvo_sam"], [],
         "army_experience = 40\n\t\t\tadd_war_support = 0.05",
         "63rd Parachute & 72nd Special Brigades", "63-я парашютная и 72-я спецбригада", "63-тя парашутна і 72-га спецбригада"),
        ("SER_exp_smederevo_steel", "GFX_goal_generic_construct_civ_factory", 6, 1, 5, ["SER_exp_belgrade_crossroads"], [],
         "capital_scope = { add_resource = { type = steel amount = 10 } }",
         "Smederevo Steelworks Recovery", "Восстановление завода в Смедерево", "Відновлення металургії Смедерево"),
        ("SER_exp_morava_corridor", "GFX_goal_generic_construct_infrastructure", 6, 2, 5, ["SER_exp_smederevo_steel"], [],
         "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }",
         "Morava Valley Logistics", "Логистика долины Моравы", "Логістика долини Морави"),
        ("SER_exp_vti_research", "GFX_goal_generic_scientific_exchange", 6, 3, 7, ["SER_exp_morava_corridor"], [],
         "add_research_slot = 1",
         "Belgrade Military Technical Institute", "Военно-технический институт Белграда", "Військово-технічний інститут Белграда"),
        ("SER_exp_artillery_corps", "GFX_goal_generic_army_artillery2", 6, 4, 5, ["SER_exp_vti_research"], [],
         "add_equipment_to_stockpile = { type = artillery_equipment amount = 180 producer = SER }",
         "NORA & Orkan Rocket Artillery", "Артиллерия NORA и «Оркан»", "Артилерія NORA та РСЗВ «Оркан»"),
        ("SER_exp_balkan_destiny", "GFX_goal_generic_national_unity", 0, 5, 7, ["SER_exp_fortress_serbia", "SER_exp_european_belgrade", "SER_exp_63rd_parachute"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08",
         "Serbia Enters the 21st Century", "Сербия на пороге XXI века", "Сербія на порозі XXI століття"),
    ]),

    "YGwar_CRO_focus.txt": (20, [
        ("CRO_exp_croatian_destiny", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 90",
         "Defense and Destiny of Croatia", "Оборона и судьба Хорватии", "Оборона та доля Хорватії"),

        ("CRO_exp_guards_brigades", "GFX_goal_generic_special_forces", -4, 1, 7, ["CRO_exp_croatian_destiny"], [],
         "add_ideas = CRO_exp_guards_brigades_idea\n\t\t\tarmy_experience = 40",
         "Form the Professional Guards Brigades", "Гвардейские бригады Хорватии", "Професійні гвардійські бригади"),
        ("CRO_exp_break_embargo", "GFX_goal_generic_military_deal", -4, 2, 7, ["CRO_exp_guards_brigades"], [],
         "add_equipment_to_stockpile = { type = infantry_equipment amount = 5000 producer = CRO }\n\t\t\tadd_equipment_to_stockpile = { type = artillery_equipment amount = 120 producer = CRO }",
         "Break the Arms Embargo", "Прорыв оружейного эмбарго", "Прорив збройного ембарго"),
        ("CRO_exp_operation_storm", "GFX_goal_generic_major_war", -4, 3, 7, ["CRO_exp_break_embargo"], [],
         "add_war_support = 0.12\n\t\t\tarmy_experience = 45",
         "Plan Operations Flash & Storm", "План операций «Молния» и «Буря»", "План операцій «Блискавка» та «Буря»"),
        ("CRO_exp_washington_accord", "GFX_goal_generic_alliance", -4, 4, 7, ["CRO_exp_operation_storm"], [],
         "add_opinion_modifier = { target = BOS modifier = large_increase }\n\t\t\tadd_stability = 0.08",
         "Washington Accord & Slavonia Return", "Вашингтонское соглашение и Славония", "Вашингтонська угода та повернення Славонії"),

        ("CRO_exp_dalmatian_ports", "GFX_goal_generic_construct_naval_dockyard", 0, 1, 7, ["CRO_exp_croatian_destiny"], [],
         "add_ideas = CRO_exp_adriatic_boom_idea",
         "Revitalize Split & Rijeka Shipyards", "Возрождение верфей Сплита и Риеки", "Відродження верфей Спліта й Рієки"),
        ("CRO_exp_zagreb_split_hwy", "GFX_goal_generic_construct_infrastructure", 0, 2, 7, ["CRO_exp_dalmatian_ports"], [],
         "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }\n\t\t\tadd_stability = 0.05",
         "Zagreb–Split Strategic Motorway", "Автомагистраль Загреб — Сплит", "Автомагістраль Загреб — Спліт"),
        ("CRO_exp_german_partnership", "GFX_goal_support_democracy", 0, 3, 7, ["CRO_exp_zagreb_split_hwy"], [],
         "add_opinion_modifier = { target = GER modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = AUS modifier = large_increase }\n\t\t\tadd_political_power = 90",
         "Central European & German Partnership", "Партнёрство с Германией и Австрией", "Партнерство з Німеччиною та Австрією"),
        ("CRO_exp_euroatlantic_road", "GFX_goal_generic_improve_relations", 0, 4, 7, ["CRO_exp_german_partnership"], [],
         "add_stability = 0.08\n\t\t\tadd_political_power = 100",
         "Road to Euro-Atlantic Integration", "Путь к евроатлантической интеграции", "Шлях до євроатлантичної інтеграції"),

        ("CRO_exp_djuro_djakovic", "GFX_goal_generic_army_tanks", 4, 1, 7, ["CRO_exp_croatian_destiny"], [],
         "add_tech_bonus = { name = CRO_exp_djuro_djakovic bonus = 0.75 uses = 2 category = armor }\n\t\t\trandom_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Đuro Đaković Armored Works", "Бронетанковый завод «Джуро Джакович»", "Бронетанковий завод «Джуро Джакович»"),
        ("CRO_exp_adriatic_flotilla", "GFX_goal_generic_navy_cruiser", 4, 2, 7, ["CRO_exp_djuro_djakovic"], [],
         "navy_experience = 40\n\t\t\tadd_tech_bonus = { name = CRO_exp_adriatic_flotilla bonus = 0.75 uses = 2 category = naval_equipment }",
         "Adriatic Missile Boat Flotilla", "Адриатическая ракетная флотилия", "Адріатична ракетна флотилія"),
        ("CRO_exp_hrz_migs", "GFX_goal_generic_air_fighter", 4, 3, 7, ["CRO_exp_adriatic_flotilla"], [],
         "air_experience = 40\n\t\t\tadd_tech_bonus = { name = CRO_exp_hrz_migs bonus = 0.75 uses = 2 category = air_equipment }",
         "Croatian Air Force Fighter Squadrons", "Истребительные эскадрильи ВВС Хорватии", "Винищувальні ескадрильї ПС Хорватії"),
        ("CRO_exp_velebit_defense", "GFX_goal_generic_fortify_city", 4, 4, 7, ["CRO_exp_hrz_migs"], [],
         "army_experience = 30\n\t\t\tadd_command_power = 40",
         "Velebit & Dalmatian Defense Line", "Линия обороны Велебита и Далмации", "Лінія оборони Велебіта та Далмації"),
        ("CRO_exp_ina_refineries", "GFX_goal_generic_oil_refinery", 6, 1, 5, ["CRO_exp_croatian_destiny"], [],
         "add_fuel = 50000\n\t\t\tcapital_scope = { add_resource = { type = oil amount = 8 } }",
         "INA Refinery & Pipeline Security", "Нефтепереработка INA", "Нафтопереробка та трубопроводи INA"),
        ("CRO_exp_industrial_zagreb", "GFX_goal_generic_construct_civ_factory", 6, 2, 7, ["CRO_exp_ina_refineries"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Zagreb & Slavonia Industrial Park", "Индустриальное развитие Загреба", "Індустріальний розвиток Загреба"),
        ("CRO_exp_zagreb_research", "GFX_goal_generic_scientific_exchange", 6, 3, 7, ["CRO_exp_industrial_zagreb"], [],
         "add_research_slot = 1",
         "Ruđer Bošković Defense Research", "Институт Руджера Бошковича", "Науковий інститут Руджера Бошковича"),
        ("CRO_exp_modern_artillery", "GFX_goal_generic_army_artillery2", 6, 4, 5, ["CRO_exp_zagreb_research"], [],
         "add_equipment_to_stockpile = { type = artillery_equipment amount = 150 producer = CRO }",
         "Precision Rocket & Howitzer Support", "Современная артиллерийская поддержка", "Сучасна артилерійська підтримка"),
        ("CRO_exp_adriatic_triumph", "GFX_goal_generic_national_unity", 0, 5, 7, ["CRO_exp_washington_accord", "CRO_exp_euroatlantic_road", "CRO_exp_velebit_defense"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.08",
         "Sovereign Guardian of the Adriatic", "Суверенный страж Адриатики", "Суверенний страж Адріатики"),
    ]),

    "YGwar_BOS_focus.txt": (20, [
        ("BOS_exp_bosnian_survival", "GFX_goal_generic_national_unity", 0, 0, 5, [], [],
         "add_political_power = 90\n\t\t\tadd_war_support = 0.08",
         "Survival and Future of Bosnia", "Выживание и будущее Боснии", "Виживання та майбутнє Боснії"),

        ("BOS_exp_sarajevo_tunnel", "GFX_goal_generic_fortify_city", -4, 1, 7, ["BOS_exp_bosnian_survival"], [],
         "add_ideas = BOS_exp_unbroken_bosnia_idea\n\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 4000 producer = BOS }",
         "The Sarajevo Tunnel of Hope", "Сараевский туннель надежды", "Сараєвський тунель надії"),
        ("BOS_exp_arbih_corps", "GFX_goal_generic_allies_build_infantry", -4, 2, 7, ["BOS_exp_sarajevo_tunnel"], [],
         "add_manpower = 55000\n\t\t\tarmy_experience = 40",
         "Organize the Seven ARBiH Corps", "Сформировать корпуса Армии БиГ", "Сформувати корпуси Армії БіГ"),
        ("BOS_exp_zenica_workshops", "GFX_goal_generic_construct_mil_factory", -4, 3, 7, ["BOS_exp_arbih_corps"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }",
         "Zenica & Tuzla Wartime Workshops", "Военные цеха Зеницы и Тузлы", "Воєнні цехи Зеніци та Тузли"),
        ("BOS_exp_federation_alliance", "GFX_goal_generic_alliance", -4, 4, 7, ["BOS_exp_zenica_workshops"], [],
         "add_opinion_modifier = { target = CRO modifier = large_increase }\n\t\t\tadd_opinion_modifier = { target = TUR modifier = large_increase }\n\t\t\tadd_war_support = 0.08",
         "Forge the Wartime Coalition", "Укрепить оборонную коалицию", "Зміцнити оборонну коаліцію"),

        ("BOS_exp_dayton_aid", "GFX_goal_support_democracy", 0, 1, 7, ["BOS_exp_bosnian_survival"], [],
         "add_ideas = BOS_exp_dayton_rebuild_idea",
         "International Reconstruction Aid", "Международная помощь восстановлению", "Міжнародна допомога відбудові"),
        ("BOS_exp_mostar_bridges", "GFX_goal_generic_construct_infrastructure", 0, 2, 7, ["BOS_exp_dayton_aid"], [],
         "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }\n\t\t\tadd_stability = 0.06",
         "Rebuild Mostar & Neretva Bridges", "Восстановление Мостара и мостов Неретвы", "Відбудова Мостара та мостів Неретви"),
        ("BOS_exp_industrial_heart", "GFX_goal_generic_construct_civ_factory", 0, 3, 7, ["BOS_exp_mostar_bridges"], [],
         "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }",
         "Restore Bosnia's Industrial Heart", "Восстановить индустриальное сердце Боснии", "Відновити індустріальне серце Боснії"),
        ("BOS_exp_constitutional_peace", "GFX_goal_generic_improve_relations", 0, 4, 7, ["BOS_exp_industrial_heart"], [],
         "add_stability = 0.10\n\t\t\tadd_political_power = 120",
         "Multi-Ethnic Constitutional Stability", "Конституционная стабильность", "Конституційна стабільність республіки"),

        ("BOS_exp_mountain_doctrine", "GFX_goal_generic_special_forces", 4, 1, 7, ["BOS_exp_bosnian_survival"], [],
         "army_experience = 40\n\t\t\tadd_tech_bonus = { name = BOS_exp_mountain_doctrine bonus = 0.75 uses = 2 category = mountaineers_tech }",
         "Dinaric Mountain Warfare Doctrine", "Доктрина горной войны в Динарах", "Доктрина гірської війни в Динарах"),
        ("BOS_exp_antitank_brigades", "GFX_goal_generic_army_artillery2", 4, 2, 7, ["BOS_exp_mountain_doctrine"], [],
         "add_tech_bonus = { name = BOS_exp_antitank_brigades bonus = 0.75 uses = 2 category = cat_anti_tank }\n\t\t\tadd_equipment_to_stockpile = { type = anti_tank_equipment amount = 150 producer = BOS }",
         "Anti-Tank Ambush Brigades", "Противотанковые бригады засад", "Протитанкові бригади засідок"),
        ("BOS_exp_mortar_production", "GFX_goal_generic_construct_mil_factory", 4, 3, 7, ["BOS_exp_antitank_brigades"], [],
         "add_equipment_to_stockpile = { type = artillery_equipment amount = 160 producer = BOS }\n\t\t\tarmy_experience = 25",
         "Domestic Mortar & Shell Foundries", "Производство миномётов и снарядов", "Виробництво мінометів і снарядів"),
        ("BOS_exp_central_ridges", "GFX_goal_generic_fortify_city", 4, 4, 7, ["BOS_exp_mortar_production"], [],
         "add_command_power = 45\n\t\t\tadd_war_support = 0.06",
         "Fortify the Central Bosnian Ridges", "Укрепить хребты Центральной Боснии", "Укріпити хребти Центральної Боснії"),
        ("BOS_exp_bauxite_steel", "GFX_goal_generic_construction2", 6, 1, 5, ["BOS_exp_bosnian_survival"], [],
         "capital_scope = { add_resource = { type = steel amount = 8 } add_resource = { type = aluminium amount = 8 } }",
         "Strategic Bauxite & Iron Extraction", "Добыча бокситов и железной руды", "Видобуток бокситів і залізної руди"),
        ("BOS_exp_sarajevo_university", "GFX_goal_generic_scientific_exchange", 6, 2, 7, ["BOS_exp_bauxite_steel"], [],
         "add_research_slot = 1",
         "Sarajevo Technical University", "Технический университет Сараева", "Технічний університет Сараєва"),
        ("BOS_exp_neum_corridor", "GFX_goal_generic_construct_naval_dockyard", 6, 3, 5, ["BOS_exp_sarajevo_university"], [],
         "navy_experience = 20\n\t\t\tadd_equipment_to_stockpile = { type = convoy amount = 15 producer = BOS }",
         "Develop the Neum Maritime Outlet", "Развитие морского выхода в Неуме", "Розвиток морського виходу в Неумі"),
        ("BOS_exp_unified_army", "GFX_goal_generic_army_doctrines", 6, 4, 7, ["BOS_exp_neum_corridor"], [],
         "army_experience = 35\n\t\t\tadd_stability = 0.05",
         "Unified Professional Armed Forces", "Единые профессиональные вооружённые силы", "Єдині професійні збройні сили"),
        ("BOS_exp_heart_of_balkans", "GFX_goal_generic_national_unity", 0, 5, 7, ["BOS_exp_federation_alliance", "BOS_exp_constitutional_peace", "BOS_exp_central_ridges"], [],
         "add_political_power = 150\n\t\t\tadd_stability = 0.10",
         "Sovereign Heart of the Balkans", "Суверенное сердце Балкан", "Суверенне серце Балкан"),
    ]),
}

IDEA_LOC = {
    "UKR_exp_nuclear_shield_idea": ("Sovereign Nuclear Deterrent", "Суверенный ядерный щит", "Суверенний ядерний щит"),
    "UKR_exp_euro_reform_idea": ("European Reform Momentum", "Импульс европейских реформ", "Імпульс європейських реформ"),
    "SOV_exp_gkchp_mobilization_idea": ("GKChP Emergency Economy", "Чрезвычайная экономика ГКЧП", "Надзвичайна економіка ГКЧП"),
    "SOV_exp_energy_giant_idea": ("Siberian Energy Giant", "Сибирский энергетический гигант", "Сибірський енергетичний гігант"),
    "GER_exp_maastricht_engine_idea": ("Engine of the European Union", "Локомотив Европейского союза", "Локомотив Європейського Союзу"),
    "GER_exp_bundeswehr_2000_idea": ("Bundeswehr 2000 Doctrine", "Доктрина «Бундесвер 2000»", "Доктрина «Бундесвер 2000»"),
    "TUR_exp_turkic_bridge_idea": ("Bridge to the Turkic World", "Мост в тюркский мир", "Міст до тюркського світу"),
    "TUR_exp_defense_boom_idea": ("Anatolian Defense Industry Boom", "Подъём турецкого ВПК", "Підйом турецького ВПК"),
    "IRQ_exp_republican_guard_idea": ("Elite Republican Guard", "Элитная Республиканская гвардия", "Елітна Республіканська гвардія"),
    "IRQ_exp_sanctions_survival_idea": ("Sanctions Resilience Network", "Сеть обхода санкций", "Мережа обходу санкцій"),
    "SER_exp_fortress_serbia_idea": ("Fortress Serbia Resolve", "Стойкость «Крепости Сербия»", "Стійкість «Фортеці Сербія»"),
    "SER_exp_balkan_renewal_idea": ("Belgrade Economic Renewal", "Экономическое обновление Белграда", "Економічне оновлення Белграда"),
    "CRO_exp_guards_brigades_idea": ("Croatian Guards Brigades", "Хорватские гвардейские бригады", "Хорватські гвардійські бригади"),
    "CRO_exp_adriatic_boom_idea": ("Adriatic Maritime Revival", "Адриатический морской подъём", "Адріатичне морське відродження"),
    "BOS_exp_unbroken_bosnia_idea": ("Unbroken Bosnian Defense", "Несломленная оборона Боснии", "Незламна оборона Боснії"),
    "BOS_exp_dayton_rebuild_idea": ("Dayton Reconstruction Boom", "Дейтонское восстановление", "Дейтонська відбудова"),
}


def render_focus_block(base_x, focuses):
    out = [START_MARK]
    for fid, icon, dx, y, cost, prereqs, mut, reward, _, _, _ in focuses:
        out.append("\tfocus = {")
        out.append(f"\t\tid = {fid}")
        out.append(f"\t\ticon = {icon}")
        out.append(f"\t\tx = {base_x + dx}")
        out.append(f"\t\ty = {y}")
        out.append(f"\t\tcost = {cost}")
        if prereqs:
            pr = " ".join(f"focus = {p}" for p in prereqs)
            out.append(f"\t\tprerequisite = {{ {pr} }}")
        if mut:
            mt = " ".join(f"focus = {m}" for m in mut)
            out.append(f"\t\tmutually_exclusive = {{ {mt} }}")
        out.append("\t\tai_will_do = { factor = 8 }")
        out.append("\t\tcompletion_reward = {")
        out.append(f"\t\t\t{reward}")
        out.append("\t\t}")
        out.append("\t}")
    out.append(END_MARK)
    return "\n".join(out) + "\n"


def main():
    # 1. Write new national spirits
    with open(os.path.join(IDEAS_DIR, "YGwar_1990s_expansion_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(EXPANSION_IDEAS_TXT)

    loc_en, loc_ru, loc_uk = ["l_english:\n"], ["l_russian:\n"], ["l_ukrainian:\n"]
    for k, (en, ru, uk) in IDEA_LOC.items():
        loc_en.append(f' {k}:0 "{en}"\n')
        loc_ru.append(f' {k}:0 "{ru}"\n')
        loc_uk.append(f' {k}:0 "{uk}"\n')

    total_added = 0
    for fn, (base_x, focuses) in TREE_EXPANSIONS.items():
        fp = os.path.join(FOCUS_DIR, fn)
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()

        # Idempotent cleanup of any prior expansion block
        txt = re.sub(
            r"\n?\t# --- YGWAR_FOCUS_EXPANSION_START ---.*?\t# --- YGWAR_FOCUS_EXPANSION_END ---\n?",
            "\n",
            txt,
            flags=re.S,
        )

        # Insert right before the final closing brace of focus_tree = { ... }
        last_brace = txt.rfind("}")
        assert last_brace != -1, f"No closing brace in {fn}"
        block = "\n" + render_focus_block(base_x, focuses)
        txt = txt[:last_brace].rstrip() + "\n" + block + "}\n"

        with open(fp, "w", encoding="utf-8") as f:
            f.write(txt)

        for fid, _, _, _, _, _, _, _, en, ru, uk in focuses:
            loc_en.append(f' {fid}:0 "{en}"\n')
            loc_en.append(f' {fid}_desc:0 "{en} — strategic 1990s policy initiative."\n')
            loc_ru.append(f' {fid}:0 "{ru}"\n')
            loc_ru.append(f' {fid}_desc:0 "{ru} — стратегическая программа 1990-х годов."\n')
            loc_uk.append(f' {fid}:0 "{uk}"\n')
            loc_uk.append(f' {fid}_desc:0 "{uk} — стратегічна програма 1990-х років."\n')
            total_added += 1

    for lang, lines in (("english", loc_en), ("russian", loc_ru), ("ukrainian", loc_uk)):
        lfp = os.path.join(MOD_DIR, "localisation", lang, f"YGwar_focus_expansions_l_{lang}.yml")
        with open(lfp, "w", encoding="utf-8-sig") as f:
            f.writelines(lines)

    print(f"Expanded {len(TREE_EXPANSIONS)} major focus trees with {total_added} new focuses + {len(IDEA_LOC)} new national spirits and full EN/RU/UK loc.")


if __name__ == "__main__":
    main()
