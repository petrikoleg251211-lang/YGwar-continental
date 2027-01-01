#!/usr/bin/env python3
"""
Module 3: Upgraded 1990 Continental Bookmark (7 majors + 6 Balkan neighbors)
and complete 1990-1999 National Focus Trees for Bulgaria (BUL), Romania (ROM),
and Greece (GRE), complete with custom national spirits and EN/RU localisation.
"""
import os

MOD_DIR = "/home/antigravity/repos/YGwar"
BOOKMARKS_DIR = os.path.join(MOD_DIR, "common", "bookmarks")
FOCUS_DIR = os.path.join(MOD_DIR, "common", "national_focus")
IDEAS_DIR = os.path.join(MOD_DIR, "common", "ideas")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

BOOKMARK_TXT = """bookmarks = {
\tbookmark = {
\t\tname = "YGWAR_BOOKMARK_1990_NAME"
\t\tdesc = "YGWAR_BOOKMARK_1990_DESC"
\t\tdate = 1990.1.1.12
\t\tpicture = "GFX_select_date_1936"
\t\tdefault_country = "YUG"
\t\tdefault = yes

\t\t"YUG" = {
\t\t\thistory = "YGWAR_BOOKMARK_YUG_DESC"
\t\t\tideology = neutrality
\t\t\tideas = { }
\t\t}
\t\t"SOV" = {
\t\t\thistory = "YGWAR_BOOKMARK_SOV_DESC"
\t\t\tideology = communism
\t\t\tideas = { }
\t\t}
\t\t"GER" = {
\t\t\thistory = "YGWAR_BOOKMARK_GER_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"FRA" = {
\t\t\thistory = "YGWAR_BOOKMARK_FRA_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"ENG" = {
\t\t\thistory = "YGWAR_BOOKMARK_ENG_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"TUR" = {
\t\t\thistory = "YGWAR_BOOKMARK_TUR_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"IRQ" = {
\t\t\thistory = "YGWAR_BOOKMARK_IRQ_DESC"
\t\t\tideology = fascism
\t\t\tideas = { }
\t\t}

\t\t"BUL" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_BUL_DESC"
\t\t\tideology = communism
\t\t\tideas = { }
\t\t}
\t\t"ROM" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_ROM_DESC"
\t\t\tideology = neutrality
\t\t\tideas = { }
\t\t}
\t\t"GRE" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_GRE_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"HUN" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_HUN_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}
\t\t"ALB" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_ALB_DESC"
\t\t\tideology = communism
\t\t\tideas = { }
\t\t}
\t\t"ITA" = {
\t\t\tminor = yes
\t\t\thistory = "YGWAR_BOOKMARK_ITA_DESC"
\t\t\tideology = democratic
\t\t\tideas = { }
\t\t}

\t\teffect = {
\t\t\trandomize_weather = 22345
\t\t}
\t}
}
"""

IDEAS_TXT = """ideas = {
\tcountry = {
\t\t# Bulgaria
\t\tBUL_democratic_reform_spirit = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tstability_factor = 0.08
\t\t\t\tdemocratic_drift = 0.05
\t\t\t}
\t\t}
\t\tBUL_socialist_continuity_spirit = {
\t\t\tpicture = generic_communism_drift_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.08
\t\t\t\tindustrial_capacity_factory = 0.08
\t\t\t\tcommunism_drift = 0.05
\t\t\t}
\t\t}
\t\tBUL_national_revival_spirit = {
\t\t\tpicture = generic_manpower_bonus
\t\t\tmodifier = {
\t\t\t\tjustify_war_goal_time = -0.35
\t\t\t\twar_support_factor = 0.12
\t\t\t\tarmy_attack_factor = 0.06
\t\t\t}
\t\t}
\t\tBUL_modernized_army_90s = {
\t\t\tpicture = generic_infantry_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\ttraining_time_army_factor = -0.10
\t\t\t\tarmy_defence_factor = 0.05
\t\t\t}
\t\t}
\t\tBUL_danube_trade_spirit = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t\tproduction_speed_infrastructure_factor = 0.15
\t\t\t}
\t\t}

\t\t# Romania
\t\tROM_post_revolution_stability = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.10
\t\t\t\tpolitical_power_gain = 0.12
\t\t\t}
\t\t}
\t\tROM_euro_atlantic_course = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tresearch_speed_factor = 0.06
\t\t\t\tdemocratic_drift = 0.05
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t}
\t\t}
\t\tROM_greater_romania_spirit = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tjustify_war_goal_time = -0.30
\t\t\t\tconscription = 0.015
\t\t\t}
\t\t}
\t\tROM_modern_armed_forces_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tarmy_armor_attack_factor = 0.08
\t\t\t\tmax_planning = 0.10
\t\t\t}
\t\t}
\t\tROM_danube_industrial_revival = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.10
\t\t\t\tlocal_resources_factor = 0.10
\t\t\t}
\t\t}

\t\t# Greece
\t\tGRE_nato_mediterranean_spirit = {
\t\t\tpicture = generic_navy_bonus
\t\t\tmodifier = {
\t\t\t\tnaval_coordination = 0.10
\t\t\t\tair_superiority_efficiency = 0.08
\t\t\t\tdemocratic_drift = 0.04
\t\t\t}
\t\t}
\t\tGRE_orthodox_solidarity_spirit = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tsend_volunteer_size = 3
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\twar_support_factor = 0.08
\t\t\t}
\t\t}
\t\tGRE_aegean_fortress_spirit = {
\t\t\tpicture = generic_fortify_the_borders
\t\t\tmodifier = {
\t\t\t\tarmy_core_defence_factor = 0.12
\t\t\t\tcoastal_bunker_effectiveness_factor = 0.15
\t\t\t\tair_intercept_efficiency = 0.10
\t\t\t}
\t\t}
\t\tGRE_hellenic_modern_military = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tair_ace_generation_chance_factor = 0.15
\t\t\t\tnaval_hit_chance = 0.08
\t\t\t}
\t\t}
\t\tGRE_maritime_economy_boom = {
\t\t\tpicture = generic_coastal_defense_ships
\t\t\tmodifier = {
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t\tindustrial_capacity_dockyard = 0.15
\t\t\t\ttrade_opinion_factor = 0.15
\t\t\t}
\t\t}
\t}
}
"""

def build_focus_file(tree_id, tag, focuses):
    lines = [
        f"# YGwar - {tag} 1990-1999 National Focus Tree",
        "focus_tree = {",
        f"\tid = {tree_id}",
        "\tcountry = {",
        "\t\tfactor = 0",
        f"\t\tmodifier = {{ add = 100 tag = {tag} }}",
        "\t}",
        "\tdefault = no",
        "",
    ]
    for f in focuses:
        lines.append("\tfocus = {")
        lines.append(f"\t\tid = {f['id']}")
        lines.append(f"\t\ticon = {f['icon']}")
        lines.append(f"\t\tx = {f['x']}")
        lines.append(f"\t\ty = {f['y']}")
        lines.append(f"\t\tcost = {f.get('cost', 7)}")
        for pre in f.get("prereqs", []):
            if isinstance(pre, (list, tuple)):
                inner = " ".join(f"focus = {p}" for p in pre)
                lines.append(f"\t\tprerequisite = {{ {inner} }}")
            else:
                lines.append(f"\t\tprerequisite = {{ focus = {pre} }}")
        if f.get("mut_excl"):
            inner = " ".join(f"focus = {m}" for m in f["mut_excl"])
            lines.append(f"\t\tmutually_exclusive = {{ {inner} }}")
        if f.get("available"):
            lines.append(f"\t\tavailable = {{ {f['available']} }}")
        lines.append(f"\t\tai_will_do = {{ factor = {f.get('ai', 10)} }}")
        lines.append("\t\tcompletion_reward = {")
        for rline in f["reward"]:
            lines.append(f"\t\t\t{rline}")
        lines.append("\t\t}")
        lines.append("\t}")
        lines.append("")
    lines.append("}")
    return "\n".join(lines) + "\n"

BUL_FOCUSES = [
    # Political Tree (x=0..6, y=0..4)
    dict(id="BUL_post_zhivkov_transition", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 120", "add_stability = 0.05"],
         en=("Post-Zhivkov Transition", "Following the November 1989 palace coup, Bulgaria stands at a constitutional crossroads."),
         ru=("Постживковский переход", "После ноябрьского переворота 1989 года Болгария стоит на конституционном перепутье.")),
    dict(id="BUL_democratic_roundtable", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["BUL_post_zhivkov_transition"], mut_excl=["BUL_socialist_continuity", "BUL_national_revival_front"],
         reward=["add_ideas = BUL_democratic_reform_spirit", "set_politics = { ruling_party = democratic elections_allowed = yes }", "add_popularity = { ideology = democratic popularity = 0.25 }"],
         en=("The Democratic Roundtable", "Convene multi-party negotiations to establish a parliamentary republic and open ties to the West."),
         ru=("Демократический круглый стол", "Провести многопартийные переговоры для создания парламентской республики и сближения с Западом.")),
    dict(id="BUL_socialist_continuity", icon="GFX_goal_support_communism", x=3, y=1, cost=7,
         prereqs=["BUL_post_zhivkov_transition"], mut_excl=["BUL_democratic_roundtable", "BUL_national_revival_front"],
         reward=["add_ideas = BUL_socialist_continuity_spirit", "add_popularity = { ideology = communism popularity = 0.15 }", "add_stability = 0.05"],
         en=("Reformed Socialist Continuity", "Transform the Communist Party into a disciplined social-state movement preserving public industry."),
         ru=("Преемственность обновлённого социализма", "Преобразовать компартию в дисциплинированное движение, сохраняющее государственную промышленность.")),
    dict(id="BUL_national_revival_front", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["BUL_post_zhivkov_transition"], mut_excl=["BUL_democratic_roundtable", "BUL_socialist_continuity"],
         reward=["add_ideas = BUL_national_revival_spirit", "set_politics = { ruling_party = neutrality elections_allowed = no }", "add_war_support = 0.12"],
         en=("Bulgarian National Revival", "Reject foreign tutelage and assert Bulgarian national interests across the Balkans."),
         ru=("Болгарское национальное возрождение", "Отвергнуть внешнее давление и жёстко отстаивать интересы Болгарии на Балканах.")),
    dict(id="BUL_partnership_for_peace", icon="GFX_goal_generic_alliance", x=1, y=2, cost=7,
         prereqs=["BUL_democratic_roundtable"],
         reward=["add_political_power = 75", "if = { limit = { is_in_faction_with = SOV } leave_faction = yes }", "add_opinion_modifier = { target = ENG modifier = large_increase }", "add_opinion_modifier = { target = GER modifier = large_increase }"],
         en=("Euro-Atlantic Partnership", "Leave Eastern Bloc security structures and align Sofia with NATO's Partnership for Peace."),
         ru=("Евроатлантическое партнёрство", "Выйти из структур Восточного блока и наладить сотрудничество с программой НАТО «Партнёрство ради мира».")),
    dict(id="BUL_eastern_security_ties", icon="GFX_goal_generic_soviet_construction", x=3, y=2, cost=7,
         prereqs=["BUL_socialist_continuity"],
         reward=["add_opinion_modifier = { target = SOV modifier = large_increase }", "add_political_power = 80", "army_experience = 25"],
         en=("Eastern Security Cooperation", "Maintain strategic defense and energy ties with Moscow and Belgrade."),
         ru=("Восточное сотрудничество в безопасности", "Сохранить стратегические оборонные и энергетические связи с Москвой и Белградом.")),
    dict(id="BUL_assert_macedonian_heritage", icon="GFX_goal_generic_demand_territory", x=5, y=2, cost=7,
         prereqs=["BUL_national_revival_front"],
         reward=["add_war_support = 0.10", "army_experience = 30", "if = { limit = { country_exists = MAC } create_wargoal = { type = annex_everything target = MAC } }"],
         en=("Assert Macedonian Heritage", "Challenge post-Yugoslav borders in Vardar Macedonia through diplomacy or force."),
         ru=("Защита македонского наследия", "Оспорить постюгославские границы в Вардарской Македонии дипломатией или силой.")),
    dict(id="BUL_balkan_diplomatic_anchor", icon="GFX_goal_generic_major_alliance", x=2, y=3, cost=8,
         prereqs=[["BUL_partnership_for_peace", "BUL_eastern_security_ties"]],
         reward=["add_stability = 0.10", "add_political_power = 120", "add_research_slot = 1"],
         en=("Balkan Diplomatic Anchor", "Establish Sofia as a stable mediator and institutional hub in Southeastern Europe."),
         ru=("Балканский дипломатический якорь", "Утвердить Софию как стабильного посредника и институциональный центр Юго-Восточной Европы.")),

    # Yugoslav Crisis Branch (x=7..9, y=0..3)
    dict(id="BUL_monitor_yugoslav_collapse", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["army_experience = 15", "add_political_power = 60"],
         en=("Monitor the Yugoslav Crisis", "Deploy intelligence and border observers along the western frontier as Yugoslavia fractures."),
         ru=("Мониторинг югославского кризиса", "Развернуть разведку и пограничных наблюдателей вдоль западной границы.")),
    dict(id="BUL_recognize_macedonia", icon="GFX_goal_generic_improve_relations", x=7, y=1, cost=6,
         prereqs=["BUL_monitor_yugoslav_collapse"], mut_excl=["BUL_western_border_fortress"],
         reward=["add_political_power = 80", "if = { limit = { country_exists = MAC } give_guarantee = MAC }", "add_stability = 0.04"],
         en=("First to Recognize Macedonia", "Historically recognize Macedonian independence first to prevent conflict spilling eastward."),
         ru=("Первыми признать Македонию", "Исторически первыми признать независимость Македонии, не допуская расширения войны на восток.")),
    dict(id="BUL_western_border_fortress", icon="GFX_goal_generic_fortify_city", x=9, y=1, cost=6,
         prereqs=["BUL_monitor_yugoslav_collapse"], mut_excl=["BUL_recognize_macedonia"],
         reward=["add_war_support = 0.08", "army_experience = 20", "add_manpower = 25000"],
         en=("Fortify the Western Frontier", "Reinforce mountain passes facing Serbia and Macedonia against spillover clashes."),
         ru=("Укрепить западную границу", "Усилить горные перевалы на границе с Сербией и Македонией на случай пограничных столкновений.")),
    dict(id="BUL_danube_sanctions_regime", icon="GFX_goal_generic_trade", x=8, y=2, cost=6,
         prereqs=[["BUL_recognize_macedonia", "BUL_western_border_fortress"]],
         reward=["add_political_power = 75", "add_stability = 0.05", "add_tech_bonus = { name = bul_elec_bonus bonus = 0.5 uses = 1 category = ygwar_elec_cat }"],
         en=("Danube Border Control", "Coordinate customs, river patrols, and radar monitoring along the Danube corridor."),
         ru=("Контроль дунайской границы", "Скоординировать таможенный контроль, речные патрули и радиолокацию вдоль Дуная.")),

    # Economy Tree (x=11..15, y=0..3)
    dict(id="BUL_economic_restructuring", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = bul_ind_bonus bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Economic Restructuring", "Begin transitioning Bulgaria's planned economy toward modern industrial competitiveness."),
         ru=("Экономическая перестройка", "Начать переход плановой экономики Болгарии к современной промышленной конкурентоспособности.")),
    dict(id="BUL_burgas_neftochim_upgrade", icon="GFX_goal_generic_oil_refinery", x=11, y=1, cost=7,
         prereqs=["BUL_economic_restructuring"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = BUL } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Expand Burgas Neftochim", "Modernize the Black Sea petrochemical complex at Burgas for fuel self-sufficiency."),
         ru=("Модернизация НПЗ «Нефтохим» в Бургасе", "Обновить нефтехимический комплекс в Бургасе для топливной независимости.")),
    dict(id="BUL_kremikovtsi_steelworks", icon="GFX_goal_generic_construct_civilian", x=13, y=1, cost=7,
         prereqs=["BUL_economic_restructuring"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = BUL } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }"],
         en=("Retool Kremikovtsi & Arsenal", "Upgrade Sofia metallurgy and Kazanlak defense manufacturing lines."),
         ru=("Переоснащение «Кремиковцев» и «Арсенала»", "Модернизировать металлургию Софии и оборонные заводы в Казанлыке.")),
    dict(id="BUL_kozloduy_energy_grid", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["BUL_economic_restructuring"],
         reward=["add_ideas = BUL_danube_trade_spirit", "random_owned_controlled_state = { limit = { is_core_of = BUL } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("Kozloduy Energy & Danube Grid", "Secure nuclear power output and modernize national rail and highway arteries."),
         ru=("Энергосистема Козлодуй и дунайский коридор", "Обеспечить стабильную работу АЭС и обновить железные и автомобильные дороги.")),
    dict(id="BUL_balkan_industrial_hub", icon="GFX_goal_generic_production2", x=13, y=2, cost=8,
         prereqs=["BUL_burgas_neftochim_upgrade", "BUL_kremikovtsi_steelworks", "BUL_kozloduy_energy_grid"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = BUL } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 1 instant_build = yes } add_building_construction = { type = arms_factory level = 1 instant_build = yes } }", "add_stability = 0.05"],
         en=("Southeastern Industrial Hub", "Consolidate Bulgaria's industrial recovery with integrated civilian and defense plants."),
         ru=("Промышленный узел Юго-Востока", "Закрепить промышленное восстановление Болгарии за счёт новых заводов.")),

    # Military Tree (x=17..21, y=0..3)
    dict(id="BUL_army_reorganization", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = bul_inf_bonus bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Reorganize the Bulgarian Army", "Transition from Warsaw Pact conscript formations to flexible 1990s mechanized brigades."),
         ru=("Реорганизация Болгарской армии", "Перейти от массовой структуры ОВД к мобильным механизированным бригадам 1990-х.")),
    dict(id="BUL_t72_armor_modernization", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["BUL_army_reorganization"],
         reward=["add_tech_bonus = { name = bul_arm_bonus bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 20"],
         en=("T-72M2 & BMP-23 Modernization", "Upgrade domestic armored vehicles with improved fire control and reactive armor."),
         ru=("Модернизация Т-72М2 и БМП-23", "Оснастить бронетехнику новой системой управления огнём и динамической защитой.")),
    dict(id="BUL_air_defense_shield", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["BUL_army_reorganization"],
         reward=["air_experience = 30", "add_tech_bonus = { name = bul_air_bonus bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("MiG-29 & S-300 Air Shield", "Integrate newly delivered MiG-29 squadrons with S-300 surface-to-air defense batteries."),
         ru=("Воздушный щит МиГ-29 и С-300", "Интегрировать эскадрильи МиГ-29 с зенитными комплексами С-300.")),
    dict(id="BUL_black_sea_flotilla", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["BUL_army_reorganization"],
         reward=["navy_experience = 30", "add_tech_bonus = { name = bul_nav_bonus bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Varna & Burgas Naval Defense", "Modernize anti-ship missile corvettes and coastal defense batteries on the Black Sea."),
         ru=("Морская оборона Варны и Бургаса", "Обновить ракетные корветы и береговые комплексы на Чёрном море.")),
    dict(id="BUL_electronic_warfare_command", icon="GFX_goal_generic_radar", x=18, y=2, cost=7,
         prereqs=["BUL_t72_armor_modernization", "BUL_air_defense_shield"],
         reward=["add_tech_bonus = { name = bul_ew_bonus bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_ideas = BUL_modernized_army_90s"],
         en=("Electronic Warfare & C4I Command", "Deploy modern radar jamming, encrypted radio nets, and joint staff command."),
         ru=("Командование РЭБ и связи", "Внедрить современные средства РЭБ, шифрованную связь и объединённый штаб.")),
    dict(id="BUL_special_forces_doctrine", icon="GFX_goal_generic_special_forces", x=20, y=2, cost=7,
         prereqs=["BUL_air_defense_shield", "BUL_black_sea_flotilla"],
         reward=["army_experience = 30", "add_manpower = 15000", "add_war_support = 0.05"],
         en=("68th Special Forces Brigade", "Expand airborne and mountain reconnaissance units trained for Balkan terrain."),
         ru=("68-я бригада специального назначения", "Расширить воздушно-десантные и горно-разведывательные части для балканского ТВД.")),
    dict(id="BUL_force_2000_doctrine", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["BUL_electronic_warfare_command", "BUL_special_forces_doctrine"],
         reward=["army_experience = 40", "air_experience = 25", "add_political_power = 75"],
         en=("Bulgarian Force 2000", "Complete the decade-long transformation into a professional rapid-reaction defense force."),
         ru=("План «Болгарская армия 2000»", "Завершить трансформацию в профессиональные силы быстрого реагирования.")),
]

ROM_FOCUSES = [
    # Political Tree
    dict(id="ROM_aftermath_of_december_89", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 120", "add_stability = 0.06"],
         en=("Aftermath of December '89", "In the wake of the Romanian Revolution, the National Salvation Front must stabilize the state."),
         ru=("Итоги декабря 1989 года", "После Румынской революции Фронт национального спасения должен стабилизировать государство.")),
    dict(id="ROM_fsn_stabilization", icon="GFX_goal_generic_neutrality_focus", x=1, y=1, cost=7,
         prereqs=["ROM_aftermath_of_december_89"], mut_excl=["ROM_western_integration_course", "ROM_greater_romania_revival"],
         reward=["add_ideas = ROM_post_revolution_stability", "add_stability = 0.08", "add_political_power = 75"],
         en=("Consolidate the FSN State", "Chart a cautious, gradual transition under Ion Iliescu prioritizing domestic order."),
         ru=("Укрепление курса ФНС", "Провести осторожный переход под руководством Иона Илиеску с приоритетом внутреннего порядка.")),
    dict(id="ROM_western_integration_course", icon="GFX_goal_support_democracy", x=3, y=1, cost=7,
         prereqs=["ROM_aftermath_of_december_89"], mut_excl=["ROM_fsn_stabilization", "ROM_greater_romania_revival"],
         reward=["add_ideas = ROM_euro_atlantic_course", "set_politics = { ruling_party = democratic elections_allowed = yes }", "add_popularity = { ideology = democratic popularity = 0.25 }"],
         en=("Euro-Atlantic Integration", "Accelerate constitutional democratization and petition for NATO and EU membership."),
         ru=("Евроатлантическая интеграция", "Ускорить демократические реформы и подать курс на вступление в НАТО и ЕС.")),
    dict(id="ROM_greater_romania_revival", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["ROM_aftermath_of_december_89"], mut_excl=["ROM_fsn_stabilization", "ROM_western_integration_course"],
         reward=["add_ideas = ROM_greater_romania_spirit", "add_war_support = 0.12", "add_popularity = { ideology = fascism popularity = 0.15 }"],
         en=("Revive Greater Romania", "Rally nationalist sentiment around reunification with Bessarabia and regional leadership."),
         ru=("Возрождение Великой Румынии", "Объединить страну вокруг идеи воссоединения с Бессарабией и регионального лидерства.")),
    dict(id="ROM_snagov_consensus", icon="GFX_goal_generic_alliance", x=2, y=2, cost=7,
         prereqs=[["ROM_fsn_stabilization", "ROM_western_integration_course"]],
         reward=["if = { limit = { is_in_faction_with = SOV } leave_faction = yes }", "add_stability = 0.08", "add_opinion_modifier = { target = FRA modifier = large_increase }", "add_opinion_modifier = { target = GER modifier = large_increase }"],
         en=("The Snagov Consensus", "Unite all parliamentary parties behind European integration and modern diplomacy."),
         ru=("Снаговский консенсус", "Объединить парламентские партии вокруг европейского курса и новой внешней политики.")),
    dict(id="ROM_union_with_moldova", icon="GFX_goal_generic_demand_territory", x=5, y=2, cost=8,
         prereqs=["ROM_greater_romania_revival"],
         reward=["add_political_power = 80", "add_war_support = 0.10", "if = { limit = { country_exists = MOL } create_wargoal = { type = annex_everything target = MOL } }"],
         en=("Cross the Prut", "Demand rapid political unification with Moldova upon the fracturing of Soviet authority."),
         ru=("Через Прут", "Потребовать скорейшего политического объединения с Молдовой на фоне распада СССР.")),
    dict(id="ROM_carpathian_diplomatic_power", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=[["ROM_snagov_consensus", "ROM_union_with_moldova"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Anchor of the Lower Danube", "Establish Bucharest as the indispensable strategic power between the Black Sea and Balkans."),
         ru=("Опора Нижнего Дуная", "Утвердить Бухарест в качестве ключевой державы между Чёрным морем и Балканами.")),

    # Regional Flashpoints (Moldova & Yugoslavia)
    dict(id="ROM_bridge_of_flowers", icon="GFX_goal_generic_improve_relations", x=8, y=0, cost=5,
         reward=["add_political_power = 75", "add_stability = 0.04"],
         en=("Bridge of Flowers", "Open cultural and civic crossings across the Prut River with Moldova."),
         ru=("Мост цветов", "Открыть культурные и гражданские переходы через реку Прут в Молдову.")),
    dict(id="ROM_transnistria_contingency", icon="GFX_goal_generic_position_armies", x=7, y=1, cost=6,
         prereqs=["ROM_bridge_of_flowers"],
         reward=["army_experience = 25", "if = { limit = { country_exists = MOL } give_guarantee = MOL }", "add_war_support = 0.05"],
         en=("Dniestr Contingency Planning", "Prepare military advisors and logistics in case fighting erupts in Transnistria."),
         ru=("План действий в Приднестровье", "Подготовить военных советников и логистику на случай боёв на Днестре.")),
    dict(id="ROM_iron_gates_danube_control", icon="GFX_goal_generic_fortify_city", x=9, y=1, cost=6,
         prereqs=["ROM_bridge_of_flowers"],
         reward=["add_political_power = 60", "add_war_support = 0.05", "army_experience = 20"],
         en=("Iron Gates & Banat Watch", "Secure the Danube hydroelectric dams and enforce monitoring on the Yugoslav border."),
         ru=("Стража Железных Ворот и Баната", "Взять под охрану дунайские ГЭС и усилить контроль на границе с Югославией.")),
    dict(id="ROM_balkan_diplomatic_mediator", icon="GFX_goal_generic_intelligence_exchange", x=8, y=2, cost=6,
         prereqs=["ROM_transnistria_contingency", "ROM_iron_gates_danube_control"],
         reward=["add_political_power = 100", "add_stability = 0.05"],
         en=("Regional Peacekeeping Initiative", "Offer Romanian transit corridors and diplomatic channels during the Yugoslav Wars."),
         ru=("Региональная миротворческая инициатива", "Предоставить дипломатическую площадку и транзитные коридоры в годы югославского кризиса.")),

    # Economy Tree
    dict(id="ROM_industrial_modernization", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = rom_ind_bonus bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Industrial Transition Program", "Overhaul Ceaușescu-era heavy industry for open-market efficiency."),
         ru=("Программа промышленного перехода", "Перестроить тяжёлую индустрию времён Чаушеску под современные требования.")),
    dict(id="ROM_ploiesti_refinery_upgrade", icon="GFX_goal_generic_oil_refinery", x=11, y=1, cost=7,
         prereqs=["ROM_industrial_modernization"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ROM } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Modernize Ploiești Refineries", "Upgrade Prahova oil extraction and petrochemical refining complexes."),
         ru=("Модернизация НПЗ Плоешти", "Обновить нефтедобычу и нефтеперерабатывающие комплексы в Прахове.")),
    dict(id="ROM_galati_steel_retooling", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["ROM_industrial_modernization"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ROM } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }"],
         en=("Galați Steel & Cugir Arsenal", "Retool domestic steelworks and small-arms manufacturing plants."),
         ru=("Сталь Галаца и заводы Куджира", "Переоснастить металлургические комбинаты и оружейные производства.")),
    dict(id="ROM_constanta_port_expansion", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["ROM_industrial_modernization"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ROM is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }", "add_ideas = ROM_danube_industrial_revival"],
         en=("Expand Port of Constanța", "Turn Constanța and the Danube-Black Sea Canal into a premier maritime gateway."),
         ru=("Расширение порта Констанца", "Превратить Констанцу и канал Дунай—Чёрное море в главный морской хаб региона.")),
    dict(id="ROM_carpathian_infrastructure", icon="GFX_goal_generic_construct_infrastructure", x=12, y=2, cost=7,
         prereqs=["ROM_ploiesti_refinery_upgrade", "ROM_galati_steel_retooling"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ROM } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "add_stability = 0.04"],
         en=("Trans-Carpathian Logistics", "Modernize railway passes linking Wallachia, Transylvania, and Moldavia."),
         ru=("Транскарпатская логистика", "Модернизировать железнодорожные магистрали между Валахией, Трансильванией и Молдовой.")),
    dict(id="ROM_romanian_tech_parks", icon="GFX_goal_generic_scientific_exchange", x=14, y=2, cost=7,
         prereqs=["ROM_galati_steel_retooling", "ROM_constanta_port_expansion"],
         reward=["add_tech_bonus = { name = rom_elec_bonus bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_political_power = 60"],
         en=("Bucharest & Cluj Electronics", "Invest in telecommunications, digital computing, and defense electronics."),
         ru=("Электроника Бухареста и Клужа", "Инвестировать в телекоммуникации, вычислительную технику и оборонную электронику.")),

    # Military Tree
    dict(id="ROM_reorganize_armed_forces", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = rom_inf_bonus bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Reorganize the Romanian Army", "Depoliticize the officer corps and adopt modern NATO-compatible brigade structures."),
         ru=("Реорганизация Румынской армии", "Деполитизировать офицерский корпус и перейти к современным бригадным структурам.")),
    dict(id="ROM_tr85_bizonul_program", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["ROM_reorganize_armed_forces"],
         reward=["add_tech_bonus = { name = rom_arm_bonus bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("TR-85M1 Bizonul Program", "Upgrade domestic TR-85 main battle tanks with Western thermal sights and fire control."),
         ru=("Программа танка TR-85M1 «Бизонул»", "Модернизировать танки TR-85 новыми тепловизорами и системой управления огнём.")),
    dict(id="ROM_mig21_lancer_upgrade", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["ROM_reorganize_armed_forces"],
         reward=["air_experience = 35", "add_tech_bonus = { name = rom_air_bonus bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("MiG-21 LanceR & IAR-99", "Partner with foreign avionics firms to upgrade MiG-21 interceptors with modern glass cockpits."),
         ru=("Модернизация МиГ-21 LanceR и IAR-99", "Оснастить истребители МиГ-21 современной авионикой и высокоточным вооружением.")),
    dict(id="ROM_black_sea_coastal_defense", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["ROM_reorganize_armed_forces"],
         reward=["navy_experience = 30", "add_tech_bonus = { name = rom_nav_bonus bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Black Sea Frigate Fleet", "Upgrade the Mărășești frigate and expand Danube river monitor squadrons."),
         ru=("Черноморский флот фрегатов", "Модернизировать фрегат «Мэрэшешти» и усилить Дунайскую флотилию.")),
    dict(id="ROM_mountain_hunters_corps", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["ROM_tr85_bizonul_program", "ROM_mig21_lancer_upgrade"],
         reward=["add_ideas = ROM_modern_armed_forces_90s", "add_manpower = 20000"],
         en=("Vânători de Munte Elite", "Modernize Romania's legendary Carpathian mountain hunter brigades."),
         ru=("Элита горных стрелков", "Модернизировать легендарные карпатские бригады горных стрелков (Vânători de Munte).")),
    dict(id="ROM_modern_c4i_network", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["ROM_mig21_lancer_upgrade", "ROM_black_sea_coastal_defense"],
         reward=["add_tech_bonus = { name = rom_c4i_bonus bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("ASOC Air Sovereignty Network", "Deploy integrated 3D long-range radars across the Carpathians and Black Sea coast."),
         ru=("Радиолокационная сеть ASOC", "Развернуть единую систему 3D-радаров в Карпатах и на побережье Чёрного моря.")),
    dict(id="ROM_nato_interoperability", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["ROM_mountain_hunters_corps", "ROM_modern_c4i_network"],
         reward=["army_experience = 40", "air_experience = 25", "navy_experience = 20"],
         en=("Joint Force Interoperability", "Bring Romanian combined-arms divisions up to full late-1990s European standards."),
         ru=("Совместимость объединённых сил", "Довести румынские общевойсковые соединения до стандартов конца 1990-х годов.")),
]

GRE_FOCUSES = [
    # Political Tree
    dict(id="GRE_mitsotakis_cabinet", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 120", "add_stability = 0.05"],
         en=("The Athens Strategic Review", "Set Greece's diplomatic and defense priorities for the turbulent post-Cold War Balkans."),
         ru=("Стратегический обзор Афин", "Определить дипломатические и оборонные приоритеты Греции на Балканах после Холодной войны.")),
    dict(id="GRE_nato_mediterranean_pillar", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["GRE_mitsotakis_cabinet"], mut_excl=["GRE_orthodox_balkan_axis", "GRE_hellenic_national_deterrence"],
         reward=["add_ideas = GRE_nato_mediterranean_spirit", "add_opinion_modifier = { target = ENG modifier = large_increase }", "add_opinion_modifier = { target = FRA modifier = large_increase }"],
         en=("NATO Mediterranean Pillar", "Deepen alliance integration, EU convergence, and joint naval exercises in the Eastern Mediterranean."),
         ru=("Средиземноморская опора НАТО", "Углубить интеграцию с НАТО, сближение с ЕС и совместные учения в Восточном Средиземноморье.")),
    dict(id="GRE_orthodox_balkan_axis", icon="GFX_goal_generic_improve_relations", x=3, y=1, cost=7,
         prereqs=["GRE_mitsotakis_cabinet"], mut_excl=["GRE_nato_mediterranean_pillar", "GRE_hellenic_national_deterrence"],
         reward=["add_ideas = GRE_orthodox_solidarity_spirit", "add_opinion_modifier = { target = YUG modifier = large_increase }", "add_opinion_modifier = { target = SER modifier = large_increase }", "add_political_power = 75"],
         en=("Orthodox Balkan Solidarity", "Forge close diplomatic and logistical ties with Belgrade and Moscow while restraining NATO escalation."),
         ru=("Православная балканская солидарность", "Укрепить дипломатические и логистические связи с Белградом и Москвой, сдерживая эскалацию НАТО.")),
    dict(id="GRE_hellenic_national_deterrence", icon="GFX_goal_generic_fortify_city", x=5, y=1, cost=7,
         prereqs=["GRE_mitsotakis_cabinet"], mut_excl=["GRE_nato_mediterranean_pillar", "GRE_orthodox_balkan_axis"],
         reward=["add_ideas = GRE_aegean_fortress_spirit", "add_war_support = 0.12", "add_manpower = 20000"],
         en=("Hellenic Total Deterrence", "Prioritize absolute military readiness across Thrace, the Aegean islands, and Cyprus."),
         ru=("Всеобщее эллинское сдерживание", "Сделать ставку на полную боеготовность во Фракии, на островах Эгейского моря и Кипре.")),
    dict(id="GRE_eu_maastricht_convergence", icon="GFX_goal_generic_positive_trade_relations", x=1, y=2, cost=7,
         prereqs=["GRE_nato_mediterranean_pillar"],
         reward=["add_stability = 0.08", "add_political_power = 100", "add_tech_bonus = { name = gre_ind_eu bonus = 0.5 uses = 2 category = ygwar_ind_cat }"],
         en=("Maastricht Economic Convergence", "Leverage European structural investments to modernize Greek infrastructure and finance."),
         ru=("Маастрихтская интеграция", "Использовать европейские фонды для модернизации инфраструктуры и финансов Греции.")),
    dict(id="GRE_balkan_volunteer_support", icon="GFX_goal_generic_military_deal", x=3, y=2, cost=7,
         prereqs=["GRE_orthodox_balkan_axis"],
         reward=["army_experience = 25", "add_political_power = 75", "add_war_support = 0.06"],
         en=("Thessaloniki Humanitarian Corridor", "Establish supply routes and diplomatic backing for allied Balkan factions."),
         ru=("Салоникский коридор поддержки", "Наладить каналы снабжения и дипломатической поддержки союзных сил на Балканах.")),
    dict(id="GRE_cyprus_joint_defense", icon="GFX_goal_generic_defence", x=5, y=2, cost=7,
         prereqs=["GRE_hellenic_national_deterrence"],
         reward=["if = { limit = { country_exists = CYP } give_guarantee = CYP }", "air_experience = 25", "navy_experience = 25"],
         en=("Unified Defense Dogma with Cyprus", "Extend Hellenic air and naval umbrella directly to the Republic of Cyprus."),
         ru=("Единая оборонная доктрина с Кипром", "Распространить воздушный и морской зонтик Греции на Республику Кипр.")),
    dict(id="GRE_eastern_med_leadership", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=[["GRE_eu_maastricht_convergence", "GRE_balkan_volunteer_support", "GRE_cyprus_joint_defense"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Eastern Mediterranean Leadership", "Cement Athens as a prosperous maritime and diplomatic power entering the 21st century."),
         ru=("Лидерство в Восточном Средиземноморье", "Закрепить статус Афин как ведущей морской и дипломатической державы региона.")),

    # Macedonia & Aegean Flashpoints
    dict(id="GRE_macedonia_naming_dispute", icon="GFX_goal_generic_propaganda", x=8, y=0, cost=5,
         reward=["add_political_power = 80", "add_war_support = 0.06"],
         en=("The Macedonian Naming Dispute", "Mobilize diplomatic pressure over the constitutional name and symbols of Skopje."),
         ru=("Спор о названии Македонии", "Задействовать дипломатическое давление в вопросе названия и символики Скопье.")),
    dict(id="GRE_thessaloniki_trade_embargo", icon="GFX_goal_generic_trade", x=7, y=1, cost=6,
         prereqs=["GRE_macedonia_naming_dispute"], mut_excl=["GRE_interim_accord_diplomacy"],
         reward=["add_war_support = 0.08", "add_political_power = 60"],
         en=("Close the Port of Thessaloniki", "Impose an economic embargo on Skopje to force concessions on sovereignty symbols."),
         ru=("Блокада порта Салоники", "Ввести торговое эмбарго против Скопье для достижения политических уступок.")),
    dict(id="GRE_interim_accord_diplomacy", icon="GFX_goal_generic_improve_relations", x=9, y=1, cost=6,
         prereqs=["GRE_macedonia_naming_dispute"], mut_excl=["GRE_thessaloniki_trade_embargo"],
         reward=["add_stability = 0.06", "add_political_power = 90"],
         en=("The Interim Accord", "Normalize northern border trade through UN-brokered diplomacy."),
         ru=("Временное соглашение", "Нормализовать приграничную торговлю при посредничестве ООН.")),
    dict(id="GRE_aegean_airspace_patrols", icon="GFX_goal_generic_air_doctrine", x=8, y=2, cost=6,
         prereqs=[["GRE_thessaloniki_trade_embargo", "GRE_interim_accord_diplomacy"]],
         reward=["air_experience = 35", "add_war_support = 0.05"],
         en=("Aegean Scramble Readiness", "Maintain 24/7 interceptor quick-reaction alerts across Aegean airbases."),
         ru=("Готовность перехватчиков в Эгейском море", "Поддерживать круглосуточное дежурство истребителей на эгейских авиабазах.")),

    # Economy Tree
    dict(id="GRE_athens_economic_modernization", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = gre_ind_bonus bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Modernize the Hellenic Economy", "Invest in maritime logistics, telecommunications, and industrial competitiveness."),
         ru=("Модернизация экономики Греции", "Инвестировать в морскую логистику, связь и конкурентоспособность промышленности.")),
    dict(id="GRE_piraeus_shipping_boom", icon="GFX_goal_generic_construct_naval_dockyard", x=11, y=1, cost=7,
         prereqs=["GRE_athens_economic_modernization"],
         reward=["add_ideas = GRE_maritime_economy_boom", "random_owned_controlled_state = { limit = { is_core_of = GRE is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }"],
         en=("Piraeus Maritime Expansion", "Expand Greece's world-leading merchant fleet and Elefsis/Skaramangas shipyards."),
         ru=("Расширение морского узла Пирей", "Укрепить торговый флот Греции и судоверфи Элефсиса и Скарамангаса.")),
    dict(id="GRE_defense_industry_elbo", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["GRE_athens_economic_modernization"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = GRE } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }"],
         en=("Expand ELVO & Hellenic Aerospace", "Scale up armored vehicle assembly in Thessaloniki and aerospace maintenance in Tanagra."),
         ru=("Расширение ELVO и авиапрома", "Увеличить выпуск бронетехники в Салониках и авиаобслуживание в Танагре.")),
    dict(id="GRE_egnatia_highway_project", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["GRE_athens_economic_modernization"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = GRE } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = GRE } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Egnatia Odos & Northern Corridor", "Construct a modern strategic highway linking Igoumenitsa, Thessaloniki, and Thrace."),
         ru=("Магистраль Эгнатия Одос", "Построить современную стратегическую трассу от Ионического моря до Фракии.")),
    dict(id="GRE_boeotia_metallurgy", icon="GFX_goal_generic_production2", x=13, y=2, cost=7,
         prereqs=["GRE_piraeus_shipping_boom", "GRE_defense_industry_elbo", "GRE_egnatia_highway_project"],
         reward=["add_tech_bonus = { name = gre_elec_bonus bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Aluminium & High-Tech Exports", "Expand Parnassus aluminium smelting and Aegean telecommunications cables."),
         ru=("Алюминий и высокотехнологичный экспорт", "Расширить выплавку алюминия в Беотии и модернизировать сети связи.")),

    # Military Tree
    dict(id="GRE_hellenic_army_modernization", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = gre_inf_bonus bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Hellenic Armed Forces Reform", "Modernize Evros border corps and rapid-deployment island defense brigades."),
         ru=("Реформа Вооружённых сил Греции", "Модернизировать корпус на реке Эврос и мобильные бригады обороны островов.")),
    dict(id="GRE_leopard_m60_armored_corps", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["GRE_hellenic_army_modernization"],
         reward=["add_tech_bonus = { name = gre_arm_bonus bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("Leopard 1A5 & Leonidas-2 Corps", "Field upgraded NATO battle tanks alongside domestically built Leonidas APCs."),
         ru=("Бронетанковый корпус Leopard 1A5 и Leonidas-2", "Ввести в строй модернизированные танки НАТО и отечественные БТР Leonidas.")),
    dict(id="GRE_f16_mirage_air_superiority", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["GRE_hellenic_army_modernization"],
         reward=["air_experience = 35", "add_tech_bonus = { name = gre_air_bonus bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("F-16C & Mirage 2000 Wings", "Equip the Hellenic Air Force with 4th-generation multirole fighters and Exocet missiles."),
         ru=("Авиакрылья F-16C и Mirage 2000", "Оснастить ВВС Греции многоцелевыми истребителями 4-го поколения и ракетами Exocet.")),
    dict(id="GRE_hydra_class_frigates", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["GRE_hellenic_army_modernization"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = gre_nav_bonus bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Hydra-Class MEKO Frigates", "Commission German-designed MEKO 200HN frigates built locally at Skaramangas."),
         ru=("Фрегаты типа «Идра» (MEKO 200HN)", "Построить на греческих верфях современные фрегаты проекта MEKO 200HN.")),
    dict(id="GRE_amphibious_raider_brigades", icon="GFX_goal_generic_amphibious_assault", x=18, y=2, cost=7,
         prereqs=["GRE_leopard_m60_armored_corps", "GRE_f16_mirage_air_superiority"],
         reward=["add_ideas = GRE_hellenic_modern_military", "add_manpower = 15000"],
         en=("32nd Marines & Island Raiders", "Train amphibious assault and special forces units for Aegean archipelago defense."),
         ru=("32-я бригада морской пехоты", "Подготовить силы морских десантников и спецназа для обороны архипелага.")),
    dict(id="GRE_aegean_radar_network", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["GRE_f16_mirage_air_superiority", "GRE_hydra_class_frigates"],
         reward=["add_tech_bonus = { name = gre_radar_bonus bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "navy_experience = 25"],
         en=("Integrated Aegean Radar & SAMs", "Link island radar stations, AWACS, and Patriot/S-300 air defenses."),
         ru=("Единая сеть радаров и ПВО Эгеиды", "Объединить островные РЛС, самолёты ДРЛО и зенитные комплексы.")),
    dict(id="GRE_force_2000_aegean", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["GRE_amphibious_raider_brigades", "GRE_aegean_radar_network"],
         reward=["army_experience = 35", "air_experience = 35", "navy_experience = 35"],
         en=("Joint Aegean Command", "Achieve seamless air-sea-land combined-arms superiority across the Eastern Mediterranean."),
         ru=("Объединённое Эгейское командование", "Достичь слаженного взаимодействия армии, флота и авиации в Восточном Средиземноморье.")),
]

BOOKMARK_LOC_EN = """l_english:
 YGWAR_BOOKMARK_1990_NAME:0 "1990: Powder Keg of Europe"
 YGWAR_BOOKMARK_1990_DESC:0 "January 1, 1990. The Berlin Wall has fallen, the Warsaw Pact is crumbling, and the Socialist Federal Republic of Yugoslavia stands on the brink of catastrophic breakup. Across Europe, Western Asia, and Northern Africa, the post-Cold War world is being forged in fire."
 YGWAR_BOOKMARK_YUG_DESC:0 "Ten years after Tito's death, hyperinflation and rising nationalism in Ljubljana, Zagreb, and Belgrade threaten to tear the Yugoslav Federation apart. Can you hold the federation together—or lead one of its republics to independence?"
 YGWAR_BOOKMARK_SOV_DESC:0 "Mikhail Gorbachev's perestroika faces economic collapse and nationalist movements from the Baltics to the Caucasus. The world's largest superpower stands at its final crossroads."
 YGWAR_BOOKMARK_GER_DESC:0 "With the Berlin Wall breached, West Germany prepares for historic reunification with the GDR while anchoring NATO and European integration."
 YGWAR_BOOKMARK_FRA_DESC:0 "President François Mitterrand seeks to preserve European stability, project French military influence in the Mediterranean, and shape the post-Cold War balance of power."
 YGWAR_BOOKMARK_ENG_DESC:0 "Leading NATO's European pillar, the United Kingdom balances the approaching Gulf Crisis, the dissolution of the Eastern Bloc, and growing turmoil in the Balkans."
 YGWAR_BOOKMARK_TUR_DESC:0 "Bridging the Balkans, the Caucasus, and the Middle East, Turkey faces surging crises on every border—from Iraq and Cyprus to Bosnia and the Aegean."
 YGWAR_BOOKMARK_IRQ_DESC:0 "Emerging from the brutal eight-year war with Iran with the largest army in the Arab world, Saddam Hussein's Iraq eyes Kuwait's oil fields and regional hegemony."
 YGWAR_BOOKMARK_BUL_DESC:0 "Following the ouster of Todor Zhivkov, Bulgaria navigates democratic transition, economic shock, and the looming Macedonian Question on its western border."
 YGWAR_BOOKMARK_ROM_DESC:0 "Weeks after the violent December 1989 revolution, Romania must rebuild its state, look eastward across the Prut to Moldova, and secure the Danube frontier."
 YGWAR_BOOKMARK_GRE_DESC:0 "A NATO member with deep historical ties across the Balkans, Greece confronts the Macedonian naming dispute, Aegean tensions, and the coming Yugoslav Wars."
 YGWAR_BOOKMARK_HUN_DESC:0 "Spearheading Central Europe's democratic transition, Hungary watches the Yugoslav crisis nervously with large Hungarian communities across Vojvodina."
 YGWAR_BOOKMARK_ALB_DESC:0 "Europe's last hardline communist fortress begins to crack as Ramiz Alia faces mounting unrest at home and escalating tensions in neighboring Kosovo."
 YGWAR_BOOKMARK_ITA_DESC:0 "Just across the Adriatic Sea from the Yugoslav powder keg, Italy serves as NATO's frontline air and naval staging ground for the 1990s."
"""

BOOKMARK_LOC_RU = """l_russian:
 YGWAR_BOOKMARK_1990_NAME:0 "1990: Пороховая бочка Европы"
 YGWAR_BOOKMARK_1990_DESC:0 "1 января 1990 года. Берлинская стена пала, Варшавский договор трещит по швам, а Социалистическая Федеративная Республика Югославия стоит на пороге кровавого распада. В Европе, Западной Азии и Северной Африке в огне рождается новый мир."
 YGWAR_BOOKMARK_YUG_DESC:0 "Спустя десять лет после смерти Тито гиперинфляция и рост национализма в Любляне, Загребе и Белграде грозят разорвать федерацию. Сможете ли вы сохранить Югославию или привести одну из республик к независимости?"
 YGWAR_BOOKMARK_SOV_DESC:0 "Перестройка Михаила Горбачёва сталкивается с экономическим кризисом и национальными движениями от Балтии до Кавказа. Крупнейшая сверхдержава стоит на последнем перепутье."
 YGWAR_BOOKMARK_GER_DESC:0 "После падения Берлинской стены ФРГ готовится к историческому объединению с ГДР, оставаясь опорой НАТО и европейской интеграции."
 YGWAR_BOOKMARK_FRA_DESC:0 "Президент Франсуа Миттеран стремится удержать стабильность в Европе, укрепить позиции Франции в Средиземноморье и определить баланс сил после Холодной войны."
 YGWAR_BOOKMARK_ENG_DESC:0 "Возглавляя европейскую опору НАТО, Великобритания готовится к кризису в Персидском заливе, распаду Восточного блока и нарастающей буре на Балканах."
 YGWAR_BOOKMARK_TUR_DESC:0 "Расположенная между Балканами, Кавказом и Ближним Востоком, Турция сталкивается с кризисами по всему периметру границ — от Ирака до Боснии и Эгейского моря."
 YGWAR_BOOKMARK_IRQ_DESC:0 "Выйдя из восьмилетней войны с Ираном с крупнейшей армией арабского мира, Ирак Саддама Хусейна обращает взор на нефтяные поля Кувейта."
 YGWAR_BOOKMARK_BUL_DESC:0 "После отстранения Тодора Живкова Болгария проходит через демократический переход, экономические реформы и обострение македонского вопроса."
 YGWAR_BOOKMARK_ROM_DESC:0 "Спустя недели после декабрьской революции 1989 года Румыния восстанавливает государство, следит за Молдовой за Прутом и укрепляет границу на Дунае."
 YGWAR_BOOKMARK_GRE_DESC:0 "Член НАТО с глубокими историческими связями на Балканах, Греция сталкивается со спором о названии Македонии, напряжённостью в Эгейском море и войнами в Югославии."
 YGWAR_BOOKMARK_HUN_DESC:0 "Возглавляя демократические перемены в Центральной Европе, Венгрия с тревогой следит за кризисом в Югославии и судьбой венгров Воеводины."
 YGWAR_BOOKMARK_ALB_DESC:0 "Последняя цитадель жёсткого коммунизма в Европе даёт трещину: Рамиз Алия сталкивается с волнениями внутри страны и напряжённостью в соседнем Косово."
 YGWAR_BOOKMARK_ITA_DESC:0 "Расположенная прямо через Адриатику от югославской пороховой бочки, Италия становится главным воздушным и морским плацдармом НАТО в 1990-х."
"""

IDEAS_LOC_EN = {
    "BUL_democratic_reform_spirit": ("Democratic Roundtable", "Multi-party reforms strengthen civic legitimacy and Western alignment."),
    "BUL_socialist_continuity_spirit": ("Reformed Socialist Industry", "State-directed enterprises sustain industrial output during transition."),
    "BUL_national_revival_spirit": ("Bulgarian National Revival", "Patriotic mobilization fuels assertive Balkan foreign policy."),
    "BUL_modernized_army_90s": ("Modernized Bulgarian Army", "1990s brigade reform and electronic warfare doctrine improve combat readiness."),
    "BUL_danube_trade_spirit": ("Danube Energy & Transit Grid", "Reliable power and modernized transit boost economic efficiency."),
    "ROM_post_revolution_stability": ("Post-Revolution Consolidation", "Restored administrative order stabilizes the Romanian republic."),
    "ROM_euro_atlantic_course": ("Euro-Atlantic Integration", "Western trade and research cooperation accelerate modernization."),
    "ROM_greater_romania_spirit": ("Spirit of Greater Romania", "National fervor drives mobilization and territorial ambitions."),
    "ROM_modern_armed_forces_90s": ("Modernized Romanian Armed Forces", "Upgraded armored divisions and elite mountain brigades strengthen defense."),
    "ROM_danube_industrial_revival": ("Lower Danube Industrial Revival", "Constanța port and Ploiești energy complexes power economic growth."),
    "GRE_nato_mediterranean_spirit": ("NATO Mediterranean Pillar", "Joint alliance air-sea exercises sharpen Hellenic operational coordination."),
    "GRE_orthodox_solidarity_spirit": ("Orthodox Balkan Solidarity", "Deep historical bonds enable active diplomatic and volunteer support."),
    "GRE_aegean_fortress_spirit": ("Aegean Deterrence Fortress", "Fortified island chains and air interception shield Hellenic territory."),
    "GRE_hellenic_modern_military": ("Modernized Hellenic Military", "Fourth-generation fighters, MEKO frigates, and marine raiders dominate the Aegean."),
    "GRE_maritime_economy_boom": ("Piraeus Maritime Boom", "Global shipping revenues and dockyard expansion fuel the Greek economy."),
}

IDEAS_LOC_RU = {
    "BUL_democratic_reform_spirit": ("Демократический круглый стол", "Многопартийные реформы укрепляют легитимность и сближение с Западом."),
    "BUL_socialist_continuity_spirit": ("Обновлённая госиндустрия", "Государственные предприятия поддерживают промышленный выпуск в переходный период."),
    "BUL_national_revival_spirit": ("Болгарское национальное возрождение", "Патриотическая мобилизация усиливает активную политику на Балканах."),
    "BUL_modernized_army_90s": ("Модернизированная армия Болгарии", "Бригадная реформа 1990-х и средства РЭБ повышают боеспособность."),
    "BUL_danube_trade_spirit": ("Дунайская энерготранзитная сеть", "Надёжная энергетика и дороги повышают эффективность экономики."),
    "ROM_post_revolution_stability": ("Постреволюционная консолидация", "Восстановление государственного порядка стабилизирует Румынию."),
    "ROM_euro_atlantic_course": ("Евроатлантический курс", "Западная торговля и научное сотрудничество ускоряют модернизацию."),
    "ROM_greater_romania_spirit": ("Дух Великой Румынии", "Национальный подъём ускоряет мобилизацию и внешнеполитические амбиции."),
    "ROM_modern_armed_forces_90s": ("Модернизированные ВС Румынии", "Обновлённые бронетанковые части и горные стрелки усиливают оборону."),
    "ROM_danube_industrial_revival": ("Промышленный подъём Нижнего Дуная", "Порт Констанца и комплексы Плоешти ускоряют рост экономики."),
    "GRE_nato_mediterranean_spirit": ("Средиземноморская опора НАТО", "Совместные учения альянса повышают слаженность флота и авиации."),
    "GRE_orthodox_solidarity_spirit": ("Православная солидарность", "Исторические связи позволяют оказывать дипломатическую и добровольческую поддержку."),
    "GRE_aegean_fortress_spirit": ("Эгейская крепость сдерживания", "Укреплённые острова и перехватчики защищают территорию Греции."),
    "GRE_hellenic_modern_military": ("Модернизированные ВС Греции", "Истребители 4-го поколения, фрегаты MEKO и морская пехота господствуют в Эгеиде."),
    "GRE_maritime_economy_boom": ("Морской бум Пирея", "Доходы торгового флота и верфей укрепляют экономику Греции."),
}

def main():
    os.makedirs(BOOKMARKS_DIR, exist_ok=True)
    with open(os.path.join(BOOKMARKS_DIR, "YGwar_1990.txt"), "w", encoding="utf-8") as f:
        f.write(BOOKMARK_TXT)

    os.makedirs(IDEAS_DIR, exist_ok=True)
    with open(os.path.join(IDEAS_DIR, "YGwar_balkan_neighbors_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)

    os.makedirs(FOCUS_DIR, exist_ok=True)
    trees = [
        ("YGwar_BUL_focus.txt", "BUL_focus_tree", "BUL", BUL_FOCUSES),
        ("YGwar_ROM_focus.txt", "ROM_focus_tree", "ROM", ROM_FOCUSES),
        ("YGwar_GRE_focus.txt", "GRE_focus_tree", "GRE", GRE_FOCUSES),
    ]
    en_lines = ["l_english:"]
    ru_lines = ["l_russian:"]
    total_focuses = 0

    for fname, tid, tag, flist in trees:
        content = build_focus_file(tid, tag, flist)
        with open(os.path.join(FOCUS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)
        total_focuses += len(flist)
        for fo in flist:
            fid = fo["id"]
            en_t, en_d = fo["en"]
            ru_t, ru_d = fo["ru"]
            en_lines.append(f' {fid}:0 "{en_t}"')
            en_lines.append(f' {fid}_desc:0 "{en_d}"')
            ru_lines.append(f' {fid}:0 "{ru_t}"')
            ru_lines.append(f' {fid}_desc:0 "{ru_d}"')

    for k, (t, d) in IDEAS_LOC_EN.items():
        en_lines.append(f' {k}:0 "{t}"')
        en_lines.append(f' {k}_desc:0 "{d}"')
    for k, (t, d) in IDEAS_LOC_RU.items():
        ru_lines.append(f' {k}:0 "{t}"')
        ru_lines.append(f' {k}_desc:0 "{d}"')

    with open(os.path.join(LOC_EN, "YGwar_bookmark_1990_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write(BOOKMARK_LOC_EN)
    with open(os.path.join(LOC_RU, "YGwar_bookmark_1990_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write(BOOKMARK_LOC_RU)
    with open(os.path.join(LOC_EN, "YGwar_balkan_neighbors_focus_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_RU, "YGwar_balkan_neighbors_focus_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")

    print(f"Updated YGwar_1990 bookmark (7 majors + 6 Balkan neighbors) and wrote 3 focus trees ({total_focuses} focuses, {len(IDEAS_LOC_EN)} national spirits).")

if __name__ == "__main__":
    main()
