#!/usr/bin/env python3
"""
Final Bookmark Completion Pack:
Complete 1990-1999 National Focus Trees for the last 4 bookmark nations:
  - ENG (United Kingdom — NATO European Lead): 23 focuses
  - FRA (France — Mediterranean & UNPROFOR):   23 focuses
  - ITA (Italy — Adriatic Frontline & Aviano): 23 focuses
  - HUN (Hungary — Visegrád & Vojvodina):      23 focuses
Result: 100% of all 13 countries in the 1990 Bookmark (7 majors + 6 Balkan
neighbors) have unique custom 1990-1999 National Focus Trees!
"""
import os

MOD_DIR = "/home/antigravity/repos/YGwar"
FOCUS_DIR = os.path.join(MOD_DIR, "common", "national_focus")
IDEAS_DIR = os.path.join(MOD_DIR, "common", "ideas")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

IDEAS_TXT = """ideas = {
\tcountry = {
\t\t# ENG
\t\tENG_nato_command_pillar = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tplanning_speed = 0.12
\t\t\t\tnaval_coordination = 0.10
\t\t\t}
\t\t}
\t\tENG_global_britain_assertive = {
\t\t\tpicture = generic_navy_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.10
\t\t\t\tsend_volunteer_size = 4
\t\t\t\tnaval_hit_chance = 0.08
\t\t\t}
\t\t}
\t\tENG_north_sea_city_boom = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tconsumer_goods_factor = -0.06
\t\t\t\tlocal_resources_factor = 0.12
\t\t\t}
\t\t}
\t\tENG_professional_expeditionary_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.10
\t\t\t\tarmy_armor_attack_factor = 0.08
\t\t\t\tspecial_forces_attack_factor = 0.10
\t\t\t}
\t\t}

\t\t# FRA
\t\tFRA_european_defense_pillar = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tresearch_speed_factor = 0.07
\t\t\t\tarmy_org_factor = 0.06
\t\t\t}
\t\t}
\t\tFRA_gaullist_autonomy_spirit = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.10
\t\t\t\twar_support_factor = 0.10
\t\t\t\tsend_volunteer_size = 4
\t\t\t}
\t\t}
\t\tFRA_tgv_nuclear_economy = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.12
\t\t\t\tproduction_speed_infrastructure_factor = 0.15
\t\t\t}
\t\t}
\t\tFRA_force_action_rapide_90s = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_attack_factor = 0.08
\t\t\t\tair_superiority_efficiency = 0.10
\t\t\t\tplanning_speed = 0.12
\t\t\t}
\t\t}

\t\t# ITA
\t\tITA_second_republic_renewal = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.10
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t}
\t\t}
\t\tITA_adriatic_frontline_shield = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tair_intercept_efficiency = 0.12
\t\t\t\tnaval_coordination = 0.10
\t\t\t\tproduction_speed_air_base_factor = 0.20
\t\t\t}
\t\t}
\t\tITA_mare_nostrum_assertive = {
\t\t\tpicture = generic_manpower_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tjustify_war_goal_time = -0.25
\t\t\t\tindustrial_capacity_dockyard = 0.15
\t\t\t}
\t\t}
\t\tITA_modern_forze_armate_90s = {
\t\t\tpicture = generic_infantry_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tarmy_armor_attack_factor = 0.08
\t\t\t\tnaval_hit_chance = 0.08
\t\t\t}
\t\t}

\t\t# HUN
\t\tHUN_visegrad_euro_course = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tresearch_speed_factor = 0.06
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t\tdemocratic_drift = 0.05
\t\t\t}
\t\t}
\t\tHUN_carpathian_national_awakening = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tjustify_war_goal_time = -0.30
\t\t\t\tconscription = 0.015
\t\t\t}
\t\t}
\t\tHUN_danube_industrial_modernization = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.12
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t}
\t\t}
\t\tHUN_modern_honvedseg_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tarmy_defence_factor = 0.08
\t\t\t\tmax_planning = 0.10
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
        lines.append(f"\t\tai_will_do = {{ factor = {f.get('ai', 10)} }}")
        lines.append("\t\tcompletion_reward = {")
        for rline in f["reward"]:
            lines.append(f"\t\t\t{rline}")
        lines.append("\t\t}")
        lines.append("\t}")
        lines.append("")
    lines.append("}")
    return "\n".join(lines) + "\n"

ENG_FOCUSES = [
    # Political
    dict(id="ENG_post_cold_war_strategy", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.05"],
         en=("Options for Change Review", "As the Iron Curtain lifts, Downing Street defines Britain's role leading NATO into the 1990s."),
         ru=("Стратегический обзор 1990 года", "После падения железного занавеса Лондон определяет роль Британии во главе европейского НАТО.")),
    dict(id="ENG_atlantic_nato_leadership", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["ENG_post_cold_war_strategy"], mut_excl=["ENG_sovereign_global_britain"],
         reward=["add_ideas = ENG_nato_command_pillar", "add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = FRA modifier = large_increase }"],
         en=("Anchor NATO's European Pillar", "Reinforce Allied Rapid Reaction Corps command and European crisis coordination."),
         ru=("Укрепить европейский столп НАТО", "Усилить командование Корпуса быстрого реагирования и координацию союзников.")),
    dict(id="ENG_sovereign_global_britain", icon="GFX_goal_generic_navy_doctrines_tactics", x=5, y=1, cost=7,
         prereqs=["ENG_post_cold_war_strategy"], mut_excl=["ENG_atlantic_nato_leadership"],
         reward=["add_ideas = ENG_global_britain_assertive", "add_war_support = 0.10", "navy_experience = 30"],
         en=("Global Expeditionary Britain", "Maintain unmatched blue-water naval reach from the North Sea to the Persian Gulf."),
         ru=("Глобальная экспедиционная Британия", "Сохранить ведущую морскую мощь от Северного моря до Персидского залива.")),
    dict(id="ENG_maastricht_opt_out", icon="GFX_goal_generic_positive_trade_relations", x=1, y=2, cost=7,
         prereqs=["ENG_atlantic_nato_leadership"],
         reward=["add_political_power = 100", "add_stability = 0.06"],
         en=("Single Market & Pragmatic Europe", "Secure Britain's commercial influence across Europe while safeguarding parliamentary sovereignty."),
         ru=("Единый рынок и прагматизм", "Укрепить торговое влияние в Европе при сохранении суверенитета парламента.")),
    dict(id="ENG_nato_eastward_outreach", icon="GFX_goal_generic_alliance", x=3, y=2, cost=7,
         prereqs=[["ENG_atlantic_nato_leadership", "ENG_sovereign_global_britain"]],
         reward=["add_opinion_modifier = { target = POL modifier = large_increase }", "add_opinion_modifier = { target = CZE modifier = large_increase }", "add_opinion_modifier = { target = HUN modifier = large_increase }", "add_political_power = 80"],
         en=("Partnership for Peace Outreach", "Bring newly democratic Central European states into NATO training and standards."),
         ru=("Программа «Партнёрство ради мира»", "Привлечь страны Центральной Европы к стандартам и учениям НАТО.")),
    dict(id="ENG_east_of_suez_bases", icon="GFX_goal_generic_position_armies", x=5, y=2, cost=7,
         prereqs=["ENG_sovereign_global_britain"],
         reward=["add_opinion_modifier = { target = CYP modifier = large_increase }", "add_opinion_modifier = { target = OMA modifier = large_increase }", "air_experience = 30"],
         en=("Akrotiri & Gulf Staging Bases", "Upgrade Cyprus and Gulf airfields for rapid Middle East and Balkan projection."),
         ru=("Базы на Кипре и в Заливе", "Модернизировать аэродромы на Кипре и в Персидском заливе.")),
    dict(id="ENG_millennium_britannia", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["ENG_nato_eastward_outreach", ["ENG_maastricht_opt_out", "ENG_east_of_suez_bases"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Britain at the Millennium", "Enter 2000 as Europe's premier expeditionary, diplomatic, and intelligence power."),
         ru=("Британия на пороге тысячелетия", "Войти в 2000 год в статусе ведущей экспедиционной и дипломатической державы.")),

    # Gulf & Balkans
    dict(id="ENG_operation_granby_planning", icon="GFX_goal_generic_army_tanks", x=8, y=0, cost=5,
         reward=["army_experience = 30", "air_experience = 25"],
         en=("Operation Granby Readiness", "Prepare the 1st Armoured Division and RAF Tornado squadrons for Persian Gulf deployment."),
         ru=("Готовность к операции «Грэнби»", "Подготовить 1-ю бронетанковую дивизию и эскадрильи Tornado к переброске в Залив.")),
    dict(id="ENG_unprofor_bosnia_command", icon="GFX_goal_generic_military_deal", x=7, y=1, cost=6,
         prereqs=["ENG_operation_granby_planning"],
         reward=["army_experience = 25", "add_political_power = 75", "if = { limit = { country_exists = BOS } add_opinion_modifier = { target = BOS modifier = medium_increase } }"],
         en=("Operation Grapple in Bosnia", "Deploy Warrior armored infantry and British commanders to central Bosnia peacekeeping routes."),
         ru=("Операция «Грэппл» в Боснии", "Развернуть механизированные части и британское командование в Боснии.")),
    dict(id="ENG_allied_force_doctrine", icon="GFX_goal_generic_air_doctrine", x=9, y=1, cost=6,
         prereqs=["ENG_operation_granby_planning"],
         reward=["air_experience = 35", "add_war_support = 0.06"],
         en=("Allied Force Air Doctrine", "Coordinate precision air campaigns and Adriatic carrier support for Balkan crises."),
         ru=("Воздушная доктрина «Союзная сила»", "Отработать высокоточные воздушные операции и поддержку авианосцев в Адриатике.")),
    dict(id="ENG_gchq_balkan_sigint", icon="GFX_goal_generic_radar", x=8, y=2, cost=6,
         prereqs=["ENG_unprofor_bosnia_command", "ENG_allied_force_doctrine"],
         reward=["add_tech_bonus = { name = eng_el_sig bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_political_power = 60"],
         en=("GCHQ Signals Dominance", "Expand satellite interception and real-time intelligence fusion across Europe and MENA."),
         ru=("Радиоразведка GCHQ", "Расширить спутниковый перехват и обмен разведданными в Европе и на Ближнем Востоке.")),

    # Economy
    dict(id="ENG_north_sea_energy_boom", icon="GFX_goal_generic_oil_refinery", x=13, y=0, cost=6,
         reward=["add_ideas = ENG_north_sea_city_boom", "add_tech_bonus = { name = eng_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("North Sea Oil & City Finance", "Harness Scottish North Sea hydrocarbon revenues and London's financial capital."),
         ru=("Нефть Северного моря и Сити", "Направить доходы от нефти Северного моря и Лондонского Сити на модернизацию.")),
    dict(id="ENG_bae_aerospace_expansion", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["ENG_north_sea_energy_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ENG } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("BAe & Rolls-Royce Defense", "Scale up British aerospace, jet engines, and armored vehicle plants."),
         ru=("Оборонные гиганты BAe и Rolls-Royce", "Расширить выпуск авиатехники, двигателей и бронемашин.")),
    dict(id="ENG_channel_tunnel_corridor", icon="GFX_goal_generic_construct_infrastructure", x=13, y=1, cost=7,
         prereqs=["ENG_north_sea_energy_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ENG } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = ENG } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Complete the Channel Tunnel", "Open the historic rail link connecting Britain directly to continental Europe."),
         ru=("Открытие Евротоннеля", "Завершить историческую железнодорожную магистраль под Ла-Маншем.")),
    dict(id="ENG_clyde_barrow_shipyards", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["ENG_north_sea_energy_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ENG is_coastal = yes } add_extra_state_shared_building_slots = 3 add_building_construction = { type = dockyard level = 3 instant_build = yes } }"],
         en=("Clyde & Barrow Naval Yards", "Modernize Type 23 frigate and Vanguard/Astute submarine shipyards."),
         ru=("Верфи Клайда и Барроу", "Модернизировать судоверфи для фрегатов Type 23 и атомных субмарин.")),
    dict(id="ENG_cambridge_computing_cluster", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["ENG_bae_aerospace_expansion", "ENG_channel_tunnel_corridor", "ENG_clyde_barrow_shipyards"],
         reward=["add_tech_bonus = { name = eng_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Silicon Fen & Defense R&D", "Pioneer ARM processors, digital battlefield networks, and stealth avionics."),
         ru=("Технологический кластер Кембриджа", "Развивать микропроцессоры, цифровые сети боя и авионику.")),

    # Military
    dict(id="ENG_british_army_90s", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = eng_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Professional All-Volunteer Force", "Perfect high-readiness mechanized and airborne brigades with upgraded SA80 optics."),
         ru=("Профессиональная армия 1990-х", "Довести мобильные и десантные бригады до высших стандартов боеготовности.")),
    dict(id="ENG_challenger_2_as90", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["ENG_british_army_90s"],
         reward=["add_tech_bonus = { name = eng_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("Challenger 2 & AS-90 Program", "Introduce Dorchester-armored Challenger 2 tanks and rapid-fire AS-90 howitzers."),
         ru=("Программа Challenger 2 и AS-90", "Ввести в строй танки Challenger 2 с бронёй Dorchester и гаубицы AS-90.")),
    dict(id="ENG_raf_tornado_typhoon", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["ENG_british_army_90s"],
         reward=["air_experience = 40", "add_tech_bonus = { name = eng_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("RAF Tornado GR4 & Eurofighter", "Field precision laser-guided strike aircraft and next-generation air superiority fighters."),
         ru=("ВВС: Tornado GR4 и Eurofighter", "Оснастить авиацию высокоточным оружием и истребителями нового поколения.")),
    dict(id="ENG_royal_navy_type23", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["ENG_british_army_90s"],
         reward=["navy_experience = 40", "add_tech_bonus = { name = eng_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Type 23 & Invincible Carrier Group", "Upgrade Sea Harrier carriers, Duke-class anti-sub frigates, and Trafalgar subs."),
         ru=("Авианосцы Invincible и фрегаты Type 23", "Обновить авианосные группы, противолодочные фрегаты и субмарины Trafalgar.")),
    dict(id="ENG_sas_royal_marines_elite", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["ENG_challenger_2_as90", "ENG_raf_tornado_typhoon"],
         reward=["add_ideas = ENG_professional_expeditionary_90s", "add_manpower = 25000"],
         en=("SAS & 3 Commando Brigade", "Expand world-renowned special reconnaissance and amphibious rapid-strike units."),
         ru=("SAS и 3-я бригада коммандос", "Усилить подразделения спецразведки SAS и морских десантников.")),
    dict(id="ENG_joint_rapid_reaction_2000", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["ENG_raf_tornado_typhoon", "ENG_royal_navy_type23"],
         reward=["army_experience = 40", "air_experience = 40", "navy_experience = 40"],
         en=("Joint Rapid Reaction Force", "Integrate Royal Navy, RAF, and British Army into seamless expeditionary strike groups."),
         ru=("Объединённые силы быстрого реагирования", "Интегрировать флот, ВВС и армию в единые экспедиционные ударные группы.")),
]

FRA_FOCUSES = [
    # Political
    dict(id="FRA_mitterrand_europe_1990", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.05"],
         en=("Mitterrand's Post-Cold War Vision", "Balance German reunification with deeper European political union and French strategic grandeur."),
         ru=("Европейское видение Миттерана", "Уравновесить объединение Германии углублением Евросоюза и стратегическим влиянием Франции.")),
    dict(id="FRA_eurocorps_maastricht", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["FRA_mitterrand_europe_1990"], mut_excl=["FRA_gaullist_strategic_autonomy"],
         reward=["add_ideas = FRA_european_defense_pillar", "add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = ITA modifier = large_increase }"],
         en=("Maastricht & the Eurocorps", "Forge a Franco-German defense corps and unified European foreign policy."),
         ru=("Маастрихт и Еврокорпус", "Создать франко-германский оборонный корпус и единую европейскую политику.")),
    dict(id="FRA_gaullist_strategic_autonomy", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["FRA_mitterrand_europe_1990"], mut_excl=["FRA_eurocorps_maastricht"],
         reward=["add_ideas = FRA_gaullist_autonomy_spirit", "add_war_support = 0.10", "army_experience = 30"],
         en=("Gaullist Strategic Autonomy", "Reassert independent French diplomacy, nuclear deterrence, and Mediterranean leadership."),
         ru=("Голлистская стратегическая автономия", "Подтвердить независимую дипломатию, ядерное сдерживание и лидерство в Средиземноморье.")),
    dict(id="FRA_paris_charter_diplomacy", icon="GFX_goal_generic_improve_relations", x=1, y=2, cost=7,
         prereqs=["FRA_eurocorps_maastricht"],
         reward=["add_political_power = 100", "add_stability = 0.06"],
         en=("Charter of Paris Leadership", "Position Paris as the diplomatic arbiter of post-Cold War Europe."),
         ru=("Лидерство Парижской хартии", "Утвердить Париж главным дипломатическим арбитром Европы.")),
    dict(id="FRA_mediterranean_maghreb_ties", icon="GFX_goal_generic_positive_trade_relations", x=3, y=2, cost=7,
         prereqs=[["FRA_eurocorps_maastricht", "FRA_gaullist_strategic_autonomy"]],
         reward=["add_opinion_modifier = { target = MOR modifier = large_increase }", "add_opinion_modifier = { target = TUN modifier = large_increase }", "add_opinion_modifier = { target = ALG modifier = medium_increase }", "add_political_power = 80"],
         en=("Mediterranean & Maghreb Partnership", "Stabilize North African trade and security ties across the western Mediterranean."),
         ru=("Средиземноморское партнёрство", "Укрепить торговые и оборонные связи со странами Магриба.")),
    dict(id="FRA_force_de_frappe_update", icon="GFX_goal_generic_secret_weapon", x=5, y=2, cost=7,
         prereqs=["FRA_gaullist_strategic_autonomy"],
         reward=["air_experience = 30", "navy_experience = 30", "add_war_support = 0.06"],
         en=("Modernize Force de Frappe", "Upgrade Triomphant-class ballistic submarines and Mirage 2000N strike deterrence."),
         ru=("Модернизация Force de Frappe", "Обновить атомные субмарины класса Triomphant и ударные Mirage 2000N.")),
    dict(id="FRA_grandeur_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["FRA_mediterranean_maghreb_ties", ["FRA_paris_charter_diplomacy", "FRA_force_de_frappe_update"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("La République at 2000", "Combine European economic power with sovereign French military excellence."),
         ru=("Французская Республика 2000 года", "Соединить европейскую экономическую мощь с суверенной военной школой Франции.")),

    # Balkans & Gulf
    dict(id="FRA_operation_daguet_gulf", icon="GFX_goal_generic_army_tanks", x=8, y=0, cost=5,
         reward=["army_experience = 30", "air_experience = 25"],
         en=("Opération Daguet", "Prepare the 6th Light Armoured Division and Foreign Legion regiments for desert warfare."),
         ru=("Операция «Даге»", "Подготовить 6-ю лёгкую бронетанковую дивизию и Иностранный легион к войне в пустыне.")),
    dict(id="FRA_sarajevo_airlift_unprofor", icon="GFX_goal_generic_military_deal", x=7, y=1, cost=6,
         prereqs=["FRA_operation_daguet_gulf"],
         reward=["add_political_power = 80", "army_experience = 25", "if = { limit = { country_exists = BOS } add_opinion_modifier = { target = BOS modifier = medium_increase } }"],
         en=("Sarajevo Airport & UNPROFOR", "Lead international humanitarian airlifts and French blue-helmet deployments in Bosnia."),
         ru=("Сараевский воздушный мост", "Возглавить гуманитарный воздушный мост и контингент UNPROFOR в Боснии.")),
    dict(id="FRA_mount_igman_rapid_force", icon="GFX_goal_generic_army_artillery2", x=9, y=1, cost=6,
         prereqs=["FRA_operation_daguet_gulf"],
         reward=["army_experience = 35", "add_war_support = 0.06"],
         en=("Rapid Reaction Force on Mt. Igman", "Deploy heavy artillery and Mirage strike aircraft to break sieges decisively."),
         ru=("Силы быстрого реагирования на Игмане", "Развернуть тяжёлую артиллерию и авиацию для прорыва осады Сараево.")),
    dict(id="FRA_helios_recon_satellite", icon="GFX_goal_generic_radar", x=8, y=2, cost=6,
         prereqs=["FRA_sarajevo_airlift_unprofor", "FRA_mount_igman_rapid_force"],
         reward=["add_tech_bonus = { name = fra_el_sat bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Helios-1A Optical Satellite", "Launch Europe's first sovereign military reconnaissance satellite over the Balkans and Gulf."),
         ru=("Спутник разведки «Гелиос-1А»", "Запустить первый европейский военный спутник оптической разведки.")),

    # Economy
    dict(id="FRA_tgv_nuclear_grid", icon="GFX_goal_generic_construct_infrastructure", x=13, y=0, cost=6,
         reward=["add_ideas = FRA_tgv_nuclear_economy", "add_tech_bonus = { name = fra_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("TGV & Nuclear Energy Grid", "Expand high-speed rail corridors and cheap nuclear power powering French industry."),
         ru=("Сеть TGV и атомная энергетика", "Расширить скоростные магистрали и дешёвую атомную генерацию.")),
    dict(id="FRA_dassault_giat_complex", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["FRA_tgv_nuclear_grid"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = FRA } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Dassault, GIAT & Aerospatiale", "Scale up sovereign French fighter, missile, and tank production lines."),
         ru=("Концерны Dassault и GIAT", "Нарастить выпуск французских истребителей, ракет и танков.")),
    dict(id="FRA_lyon_toulouse_aerospace", icon="GFX_goal_generic_construct_civ_factory", x=13, y=1, cost=7,
         prereqs=["FRA_tgv_nuclear_grid"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = FRA } add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }"],
         en=("Toulouse Airbus & Lyon Tech", "Expand European civil aerospace and petrochemical hubs."),
         ru=("Авиапром Тулузы и технопарки Лиона", "Расширить авиастроение Airbus и высокотехнологичную индустрию.")),
    dict(id="FRA_toulon_brest_arsenals", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["FRA_tgv_nuclear_grid"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = FRA is_coastal = yes } add_extra_state_shared_building_slots = 3 add_building_construction = { type = dockyard level = 3 instant_build = yes } }"],
         en=("Toulon & Brest Naval Arsenals", "Modernize DCNS shipyards for stealth La Fayette frigates and nuclear carriers."),
         ru=("Арсеналы Тулона и Бреста", "Обновить верфи DCNS для малозаметных фрегатов La Fayette и авианосцев.")),
    dict(id="FRA_thomson_csf_electronics", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["FRA_dassault_giat_complex", "FRA_lyon_toulouse_aerospace", "FRA_toulon_brest_arsenals"],
         reward=["add_tech_bonus = { name = fra_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Thomson-CSF Radars & Avionics", "Develop advanced phased-array radars, Exocet guidance, and digital fire control."),
         ru=("Радары и авионика Thomson-CSF", "Разработать передовые РЛС, наведение ракет Exocet и цифровое управление огнём.")),

    # Military
    dict(id="FRA_professionalize_armee", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = fra_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Professionalize l'Armée de Terre", "Transition from conscription to an agile, high-tech expeditionary professional army."),
         ru=("Профессионализация армии", "Перейти от призыва к высокотехнологичной профессиональной экспедиционной армии.")),
    dict(id="FRA_amx56_leclerc_corps", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["FRA_professionalize_armee"],
         reward=["add_tech_bonus = { name = fra_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("AMX-56 Leclerc & AuF1 Corps", "Introduce autoloaded Leclerc main battle tanks and rapid-fire self-propelled artillery."),
         ru=("Танки Leclerc и САУ AuF1", "Принять на вооружение танки AMX-56 Leclerc с автоматом заряжания и САУ AuF1.")),
    dict(id="FRA_mirage_2000_rafale", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["FRA_professionalize_armee"],
         reward=["air_experience = 40", "add_tech_bonus = { name = fra_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Mirage 2000-5 & Dassault Rafale", "Field MICA-armed Mirage 2000 interceptors and accelerate the omnirole Rafale."),
         ru=("Mirage 2000-5 и Dassault Rafale", "Оснастить ВВС истребителями Mirage 2000-5 и ускорить программу Rafale.")),
    dict(id="FRA_charles_de_gaulle_fleet", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["FRA_professionalize_armee"],
         reward=["navy_experience = 40", "add_tech_bonus = { name = fra_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Charles de Gaulle & La Fayette", "Commission Europe's first nuclear-powered carrier alongside stealth missile frigates."),
         ru=("«Шарль де Голль» и фрегаты La Fayette", "Построить первый европейский атомный авианосец и малозаметные фрегаты.")),
    dict(id="FRA_foreign_legion_far", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["FRA_amx56_leclerc_corps", "FRA_mirage_2000_rafale"],
         reward=["add_ideas = FRA_force_action_rapide_90s", "add_manpower = 30000"],
         en=("Légion Étrangère & Force d'Action Rapide", "Expand elite paratroopers and armored cavalry ready to intervene within 48 hours."),
         ru=("Иностранный легион и Силы быстрого действия", "Усилить элитных десантников и лёгкую бронекавалерию немедленного реагирования.")),
    dict(id="FRA_combined_arms_2000", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["FRA_mirage_2000_rafale", "FRA_charles_de_gaulle_fleet"],
         reward=["army_experience = 40", "air_experience = 40", "navy_experience = 40"],
         en=("French Expeditionary Doctrine 2000", "Unify carrier airpower, satellite recon, and armored maneuver across Europe and Africa."),
         ru=("Экспедиционная доктрина 2000", "Объединить палубную авиацию, спутниковую разведку и бронетанковый манёвр.")),
]

ITA_FOCUSES = [
    # Political
    dict(id="ITA_crossroads_first_republic", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 140", "add_stability = 0.05"],
         en=("Twilight of the First Republic", "Confront political stagnation and redefine Italy's frontline role across the Adriatic Sea."),
         ru=("Закат Первой Республики", "Преодолеть политический кризис и определить роль Италии на Адриатике.")),
    dict(id="ITA_second_republic_reforms", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["ITA_crossroads_first_republic"], mut_excl=["ITA_mare_nostrum_revival"],
         reward=["add_ideas = ITA_second_republic_renewal", "add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = FRA modifier = large_increase }"],
         en=("Renew the Republic & Join Euro", "Clean up political institutions and anchor Italy inside the European Union and NATO."),
         ru=("Обновление Республики и еврозона", "Реформировать государственные институты и закрепить Италию в ядре ЕС и НАТО.")),
    dict(id="ITA_mare_nostrum_revival", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["ITA_crossroads_first_republic"], mut_excl=["ITA_second_republic_reforms"],
         reward=["add_ideas = ITA_mare_nostrum_assertive", "add_war_support = 0.12", "navy_experience = 30"],
         en=("Assert Adriatic Primacy", "Pursue an assertive Italian policy across the Adriatic, Istria, and Central Mediterranean."),
         ru=("Адриатическое первенство", "Проводить решительную политику в Адриатике, Истрии и Центральном Средиземноморье.")),
    dict(id="ITA_central_european_initiative", icon="GFX_goal_generic_improve_relations", x=1, y=2, cost=7,
         prereqs=["ITA_second_republic_reforms"],
         reward=["add_opinion_modifier = { target = AUS modifier = large_increase }", "add_opinion_modifier = { target = HUN modifier = large_increase }", "add_opinion_modifier = { target = SVN modifier = large_increase }", "add_political_power = 80"],
         en=("Central European Initiative", "Build diplomatic and economic bridges linking Venice and Trieste to Ljubljana, Vienna, and Budapest."),
         ru=("Центральноевропейская инициатива", "Наладить экономические мосты между Триестом, Любляной, Веной и Будапештом.")),
    dict(id="ITA_adriatic_coast_guard_wall", icon="GFX_goal_generic_fortify_city", x=3, y=2, cost=7,
         prereqs=[["ITA_second_republic_reforms", "ITA_mare_nostrum_revival"]],
         reward=["add_ideas = ITA_adriatic_frontline_shield", "air_experience = 25", "navy_experience = 25"],
         en=("Adriatic Air & Sea Shield", "Turn Aviano, Gioia del Colle, and Brindisi into NATO's premier Balkan staging complex."),
         ru=("Воздушный и морской щит Адриатики", "Превратить Авиано и Бриндизи в главный плацдарм НАТО на Балканах.")),
    dict(id="ITA_operazione_alba_albania", icon="GFX_goal_generic_amphibious_assault", x=5, y=2, cost=7,
         prereqs=["ITA_mare_nostrum_revival"],
         reward=["army_experience = 30", "add_war_support = 0.08", "if = { limit = { country_exists = ALB } give_guarantee = ALB }"],
         en=("Operazione Alba Across Otranto", "Prepare Italian marine and airborne forces to project stability into Albania."),
         ru=("Операция «Альба» в Албании", "Подготовить десант и морскую пехоту для стабилизации обстановки в Албании.")),
    dict(id="ITA_mediterranean_anchor_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["ITA_adriatic_coast_guard_wall", ["ITA_central_european_initiative", "ITA_operazione_alba_albania"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Mediterranean Bridge of 2000", "Establish Rome as the vital pivot between Europe, the Balkans, and North Africa."),
         ru=("Средиземноморский мост 2000", "Утвердить Рим в качестве ключевого узла между Европой, Балканами и Африкой.")),

    # Balkan Frontline
    dict(id="ITA_aviano_deny_flight_hub", icon="GFX_goal_generic_air_doctrine", x=8, y=0, cost=5,
         reward=["air_experience = 35", "random_owned_controlled_state = { limit = { is_core_of = ITA } add_building_construction = { type = air_base level = 3 instant_build = yes } }"],
         en=("Expand Aviano & Adriatic Airbases", "Upgrade northern and southern Italian airfields for high-tempo NATO Balkan air patrols."),
         ru=("Расширение авиабаз Авиано и Бриндизи", "Модернизировать аэродромы для интенсивных вылетов над Балканами.")),
    dict(id="ITA_brioni_mediation_accord", icon="GFX_goal_generic_positive_trade_relations", x=7, y=1, cost=6,
         prereqs=["ITA_aviano_deny_flight_hub"],
         reward=["add_political_power = 90", "add_stability = 0.05"],
         en=("Trieste & Brioni Diplomacy", "Engage Slovenia and Croatia diplomatically to safeguard Adriatic trade and minorities."),
         ru=("Дипломатия Триеста и Бриони", "Наладить диалог со Словенией и Хорватией ради безопасности Адриатики.")),
    dict(id="ITA_operation_sharp_guard", icon="GFX_goal_generic_navy_cruiser", x=9, y=1, cost=6,
         prereqs=["ITA_aviano_deny_flight_hub"],
         reward=["navy_experience = 35", "add_war_support = 0.05"],
         en=("Operation Sharp Guard Blockade", "Lead NATO naval interdiction patrols monitoring the Strait of Otranto."),
         ru=("Морская блокада «Шарп Гард»", "Возглавить патрулирование пролива Отранто и Адриатического моря.")),
    dict(id="ITA_libya_energy_diplomacy", icon="GFX_goal_generic_oil_refinery", x=8, y=2, cost=6,
         prereqs=["ITA_brioni_mediation_accord", "ITA_operation_sharp_guard"],
         reward=["add_opinion_modifier = { target = LBA modifier = medium_increase }", "add_opinion_modifier = { target = ALG modifier = medium_increase }", "add_political_power = 60"],
         en=("ENI Trans-Mediterranean Pipelines", "Secure natural gas and crude oil flows from North Africa into Sicily and mainland Italy."),
         ru=("Трубопроводы ENI через Средиземное море", "Обеспечить поставки газа и нефти из Северной Африки в Италию.")),

    # Economy
    dict(id="ITA_northern_industrial_triangle", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = ita_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Milan-Turin-Genoa Revitalization", "Modernize Italy's world-leading machinery, robotics, and export manufacturing belt."),
         ru=("Обновление северного треугольника", "Модернизировать машиностроение и экспортные производства Милана, Турина и Генуи.")),
    dict(id="ITA_finmeccanica_oto_melara", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["ITA_northern_industrial_triangle"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ITA } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Finmeccanica, OTO Melara & Iveco", "Scale up armored vehicle, naval gun, helicopter, and radar production."),
         ru=("Finmeccanica, OTO Melara и Iveco", "Нарастить выпуск бронетехники, морской артиллерии, вертолётов и РЛС.")),
    dict(id="ITA_high_speed_autostrada", icon="GFX_goal_generic_construct_infrastructure", x=13, y=1, cost=7,
         prereqs=["ITA_northern_industrial_triangle"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ITA } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = ITA } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Peninsular Logistics & Rail", "Modernize freight rail from the Alpine passes down to Taranto and Naples."),
         ru=("Логистика и магистрали полуострова", "Обновить железные дороги от альпийских перевалов до Таранто и Неаполя.")),
    dict(id="ITA_fincantieri_shipyards", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["ITA_northern_industrial_triangle"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ITA is_coastal = yes } add_extra_state_shared_building_slots = 3 add_building_construction = { type = dockyard level = 3 instant_build = yes } }"],
         en=("Fincantieri Naval Expansion", "Expand Genoa, Trieste, and Taranto shipyards for destroyers and amphibious docks."),
         ru=("Расширение верфей Fincantieri", "Усилить верфи Генуи, Триеста и Таранто для эсминцев и десантных кораблей.")),
    dict(id="ITA_alenia_avionics_research", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["ITA_finmeccanica_oto_melara", "ITA_high_speed_autostrada", "ITA_fincantieri_shipyards"],
         reward=["add_tech_bonus = { name = ita_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Alenia Radar & Avionics", "Advance Italian air-defense radars, satellite links, and electronic countermeasures."),
         ru=("Радары и авионика Alenia", "Развить системы ПВО, спутниковую связь и комплексы РЭБ.")),

    # Military
    dict(id="ITA_new_defense_model_90s", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = ita_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Nuovo Modello di Difesa", "Reorganize the Italian Army into rapid-projection Bersaglieri and Alpini brigades."),
         ru=("Новая модель обороны", "Преобразовать армию в мобильные бригады берсальеров и альпийских стрелков.")),
    dict(id="ITA_c1_ariete_centauro", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["ITA_new_defense_model_90s"],
         reward=["add_tech_bonus = { name = ita_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("C1 Ariete & B1 Centauro", "Field Italy's indigenous main battle tank alongside wheeled 105mm tank destroyers."),
         ru=("Танк C1 Ariete и БМ Centauro", "Принять на вооружение отечественный танк Ariete и колёсные истребители танков Centauro.")),
    dict(id="ITA_aeronautica_tornado_amx", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["ITA_new_defense_model_90s"],
         reward=["air_experience = 40", "add_tech_bonus = { name = ita_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Tornado IDS, AMX & Eurofighter", "Modernize strike wings and prepare Italy's entry into the Eurofighter era."),
         ru=("Tornado IDS, AMX и Eurofighter", "Модернизировать ударную авиацию и подготовить переход на Eurofighter.")),
    dict(id="ITA_marina_garibaldi_durand", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["ITA_new_defense_model_90s"],
         reward=["navy_experience = 40", "add_tech_bonus = { name = ita_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Garibaldi Harriers & Durand Destroyers", "Equip carrier Giuseppe Garibaldi with AV-8B Harriers and AAW missile destroyers."),
         ru=("Авианосец «Гарибальди» и эсминцы", "Оснастить авианосец самолётами Harrier и новейшими ракетными эсминцами.")),
    dict(id="ITA_folgore_san_marco_elite", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["ITA_c1_ariete_centauro", "ITA_aeronautica_tornado_amx"],
         reward=["add_ideas = ITA_modern_forze_armate_90s", "add_manpower = 25000"],
         en=("Folgore & San Marco Marines", "Train elite airborne and amphibious regiments for Balkan and Mediterranean crises."),
         ru=("Бригада «Фольгоре» и морпехи «Сан-Марко»", "Подготовить элитных парашютистов и морскую пехоту.")),
    dict(id="ITA_joint_adriatic_doctrine", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["ITA_aeronautica_tornado_amx", "ITA_marina_garibaldi_durand"],
         reward=["army_experience = 35", "air_experience = 35", "navy_experience = 35"],
         en=("Joint Mediterranean Doctrine", "Coordinate naval aviation, amphibious infantry, and armored maneuvers seamlessly."),
         ru=("Объединённая средиземноморская доктрина", "Отладить взаимодействие флота, авиации и сухопутных сил.")),
]

HUN_FOCUSES = [
    # Political
    dict(id="HUN_free_elections_1990", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 130", "add_stability = 0.06"],
         en=("The 1990 Free Elections", "Completing its peaceful transition from communism, Hungary opens a new chapter in Central Europe."),
         ru=("Свободные выборы 1990 года", "Завершая мирный переход от коммунизма, Венгрия открывает новую главу в Центральной Европе.")),
    dict(id="HUN_visegrad_euro_atlantic", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["HUN_free_elections_1990"], mut_excl=["HUN_carpathian_national_course"],
         reward=["add_ideas = HUN_visegrad_euro_course", "if = { limit = { is_in_faction_with = SOV } leave_faction = yes }", "add_opinion_modifier = { target = POL modifier = large_increase }", "add_opinion_modifier = { target = CZE modifier = large_increase }"],
         en=("Found the Visegrád Group", "Unite with Poland and Czechoslovakia to accelerate NATO and European integration."),
         ru=("Основать Вишеградскую группу", "Объединиться с Польшей и Чехословакией на пути в НАТО и Евросоюз.")),
    dict(id="HUN_carpathian_national_course", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["HUN_free_elections_1990"], mut_excl=["HUN_visegrad_euro_atlantic"],
         reward=["add_ideas = HUN_carpathian_national_awakening", "add_war_support = 0.12", "add_political_power = 90"],
         en=("Carpathian Basin Awakening", "Make the protection of Hungarian communities across neighboring borders Budapest's top priority."),
         ru=("Пробуждение Карпатского бассейна", "Сделать защиту венгерских общин за рубежом главным приоритетом Будапешта.")),
    dict(id="HUN_nato_taszar_partnership", icon="GFX_goal_generic_alliance", x=1, y=2, cost=7,
         prereqs=["HUN_visegrad_euro_atlantic"],
         reward=["add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = ENG modifier = large_increase }", "air_experience = 25", "random_owned_controlled_state = { limit = { is_core_of = HUN } add_building_construction = { type = air_base level = 2 instant_build = yes } }"],
         en=("Taszár Airbase & NATO Accession", "Open southern Hungarian airfields to NATO peacekeeping logistics and secure alliance entry."),
         ru=("Авиабаза Тасар и вступление в НАТО", "Открыть авиабазу Тасар для логистики НАТО и ускорить вступление в альянс.")),
    dict(id="HUN_danube_diplomatic_bridge", icon="GFX_goal_generic_improve_relations", x=3, y=2, cost=7,
         prereqs=[["HUN_visegrad_euro_atlantic", "HUN_carpathian_national_course"]],
         reward=["add_opinion_modifier = { target = AUS modifier = large_increase }", "add_political_power = 90", "add_stability = 0.05"],
         en=("Vienna-Budapest Corridor", "Deepen historic trade, banking, and security cooperation with Austria."),
         ru=("Коридор Вена—Будапешт", "Углубить торговое и оборонное сотрудничество с Австрией.")),
    dict(id="HUN_assert_vojvodina_protection", icon="GFX_goal_generic_demand_territory", x=5, y=2, cost=7,
         prereqs=["HUN_carpathian_national_course"],
         reward=["army_experience = 30", "add_war_support = 0.08", "if = { limit = { country_exists = VOJ } create_wargoal = { type = annex_everything target = VOJ } }"],
         en=("Guard the Vojvodina Hungarians", "Prepare decisive diplomatic or military action if conflict engulfs northern Vojvodina."),
         ru=("Защита венгров Воеводины", "Подготовить дипломатические или военные меры на случай угрозы венграм Воеводины.")),
    dict(id="HUN_central_europe_pillar", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["HUN_danube_diplomatic_bridge", ["HUN_nato_taszar_partnership", "HUN_assert_vojvodina_protection"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Anchor of the Pannonian Plain", "Secure Hungary's prosperity and geopolitical weight entering the 21st century."),
         ru=("Опора Паннонской равнины", "Закрепить процветание и стратегическую роль Венгрии к XXI веку.")),

    # Yugoslav Crisis Border
    dict(id="HUN_southern_border_alert", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["army_experience = 20", "add_political_power = 65"],
         en=("Southern Border Watch", "Deploy radar and border guards along the Drava and Tisza as Yugoslavia destabilizes."),
         ru=("Наблюдение за южной границей", "Усилить пограничный и радиолокационный контроль вдоль Дравы и Тисы.")),
    dict(id="HUN_kalashnikov_croatia_shipment", icon="GFX_goal_generic_military_deal", x=7, y=1, cost=6,
         prereqs=["HUN_southern_border_alert"], mut_excl=["HUN_strict_border_neutrality"],
         reward=["add_opinion_modifier = { target = CRO modifier = large_increase }", "if = { limit = { country_exists = CRO } CRO = { add_equipment_to_stockpile = { type = infantry_equipment amount = 3000 producer = HUN } } }", "add_political_power = 60"],
         en=("Covert Arms to Croatia", "Historically ship surplus Hungarian rifles across the Drava to bolster Zagreb's defense."),
         ru=("Тайные поставки оружия Хорватии", "Исторически направить излишки венгерских автоматов через Драву в Хорватию.")),
    dict(id="HUN_strict_border_neutrality", icon="GFX_goal_generic_fortify_city", x=9, y=1, cost=6,
         prereqs=["HUN_southern_border_alert"], mut_excl=["HUN_kalashnikov_croatia_shipment"],
         reward=["add_stability = 0.06", "add_political_power = 80", "army_experience = 15"],
         en=("Armed Border Neutrality", "Prevent border violations and shelter refugees flowing north from Slavonia and Bosnia."),
         ru=("Вооружённый нейтралитет на границе", "Пресечь нарушения границы и организовать приём беженцев из Славонии и Боснии.")),
    dict(id="HUN_baranya_airspace_defense", icon="GFX_goal_generic_radar", x=8, y=2, cost=6,
         prereqs=[["HUN_kalashnikov_croatia_shipment", "HUN_strict_border_neutrality"]],
         reward=["air_experience = 30", "add_tech_bonus = { name = hun_el_air bonus = 0.5 uses = 2 category = ygwar_elec_cat }"],
         en=("Baranya Airspace Shield", "Tighten air-defense interceptor alert after Yugoslav airspace incursions near Pécs."),
         ru=("Воздушный щит Бараньи", "Усилить дежурство ПВО и перехватчиков на южном направлении близ Печа.")),

    # Economy
    dict(id="HUN_market_transition_boom", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_ideas = HUN_danube_industrial_modernization", "add_tech_bonus = { name = hun_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("Goulash Capitalism to Open Market", "Attract Western manufacturing capital into Budapest, Győr, and Székesfehérvár."),
         ru=("Переход к открытому рынку", "Привлечь промышленные инвестиции в Будапешт, Дьёр и Секешфехервар.")),
    dict(id="HUN_gyor_automotive_industry", icon="GFX_goal_generic_production2", x=11, y=1, cost=7,
         prereqs=["HUN_market_transition_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = HUN } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Győr Automotive & Machinery Hub", "Turn Western Hungary into Central Europe's premier engine and vehicle manufacturing cluster."),
         ru=("Машиностроительный узел Дьёра", "Превратить Западную Венгрию в ведущий центр машиностроения региона.")),
    dict(id="HUN_feg_raba_defense_plants", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["HUN_market_transition_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = HUN } add_extra_state_shared_building_slots = 2 add_building_construction = { type = arms_factory level = 2 instant_build = yes } }"],
         en=("FÉG & Rába Defense Works", "Modernize Hungarian small-arms factories and heavy military truck production."),
         ru=("Оборонзаводы FÉG и Rába", "Модернизировать выпуск стрелкового оружия и армейских тягачей.")),
    dict(id="HUN_m1_danube_logistics", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["HUN_market_transition_boom"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = HUN } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "add_stability = 0.04"],
         en=("M1 Motorway & Danube Rail", "Upgrade transport corridors linking Vienna, Budapest, and the southern border."),
         ru=("Автомагистраль M1 и дунайские пути", "Обновить транспортные артерии между Веной, Будапештом и южной границей.")),
    dict(id="HUN_budapest_telecom_tech", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["HUN_gyor_automotive_industry", "HUN_feg_raba_defense_plants", "HUN_m1_danube_logistics"],
         reward=["add_tech_bonus = { name = hun_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_political_power = 60"],
         en=("Budapest Electronics & Telecoms", "Invest in digital switches, defense software, and NATO-grade command networks."),
         ru=("Электроника и связь Будапешта", "Инвестировать в цифровую связь и современные системы управления.")),

    # Military (Magyar Honvédség)
    dict(id="HUN_honvedseg_reform_90s", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = hun_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Reform the Magyar Honvédség", "Shed Soviet operational doctrine and reorganize around mobile national defense brigades."),
         ru=("Реформа Венгерских сил обороны", "Отойти от советской доктрины и перейти к мобильным бригадам национальной обороны.")),
    dict(id="HUN_t72_btr80_modernization", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["HUN_honvedseg_reform_90s"],
         reward=["add_tech_bonus = { name = hun_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("T-72M1 & BTR-80 Debt Swap", "Acquire modern BTR-80 armored carriers and upgrade T-72 battalions."),
         ru=("Парк Т-72М1 и БТР-80", "Пополнить армию современными БТР-80 и модернизировать танковые батальоны.")),
    dict(id="HUN_kecskemet_mig29_squadron", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["HUN_honvedseg_reform_90s"],
         reward=["air_experience = 40", "add_tech_bonus = { name = hun_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Kecskemét MiG-29 Fulcrums", "Commission 28 MiG-29 interceptors to replace aging MiG-21 squadrons."),
         ru=("Эскадрильи МиГ-29 в Кечкемете", "Принять на вооружение 28 истребителей МиГ-29 на смену устаревшим МиГ-21.")),
    dict(id="HUN_mistral_air_defense", icon="GFX_goal_generic_radar", x=21, y=1, cost=7,
         prereqs=["HUN_honvedseg_reform_90s"],
         reward=["add_tech_bonus = { name = hun_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 20"],
         en=("Mistral SAMs & NATO IFF", "Equip air-defense regiments with Western short-range missiles and NATO transponders."),
         ru=("ЗРК Mistral и система «свой-чужой»", "Оснастить части ПВО западными комплексами и ответчиками стандарта НАТО.")),
    dict(id="HUN_szolnok_special_forces", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["HUN_t72_btr80_modernization", "HUN_kecskemet_mig29_squadron"],
         reward=["add_ideas = HUN_modern_honvedseg_90s", "add_manpower = 15000"],
         en=("Szolnok Airborne & Recon", "Expand elite paratrooper and long-range reconnaissance battalions."),
         ru=("Десантники и разведка Сольнока", "Усилить парашютно-десантные и разведывательные батальоны.")),
    dict(id="HUN_nato_standard_2000", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["HUN_kecskemet_mig29_squadron", "HUN_mistral_air_defense"],
         reward=["army_experience = 40", "air_experience = 30", "add_political_power = 75"],
         en=("Honvédség 2000 Interoperability", "Complete full NATO military integration and rapid-defense readiness."),
         ru=("Совместимость «Гонвед 2000»", "Завершить переход армии на стандарты НАТО и высокую боеготовность.")),
]

IDEAS_LOC_EN = {
    "ENG_nato_command_pillar": ("NATO European Command Pillar", "British staff leadership sharpens alliance operational planning and naval coordination."),
    "ENG_global_britain_assertive": ("Global Expeditionary Reach", "Blue-water naval mastery and expeditionary flexibility project power overseas."),
    "ENG_north_sea_city_boom": ("North Sea & City Prosperity", "Hydrocarbon output and London financial strength sustain economic growth."),
    "ENG_professional_expeditionary_90s": ("All-Volunteer Expeditionary Corps", "Elite British armored and commando units excel in high-intensity operations."),
    "FRA_european_defense_pillar": ("European Defense Pillar", "Franco-German cooperation boosts research, diplomacy, and joint readiness."),
    "FRA_gaullist_autonomy_spirit": ("Gaullist Strategic Autonomy", "Sovereign defense manufacturing and bold foreign policy empower France."),
    "FRA_tgv_nuclear_economy": ("TGV & Nuclear Energy Grid", "Modern high-speed logistics and reliable power accelerate construction."),
    "FRA_force_action_rapide_90s": ("Force d'Action Rapide", "Elite mobile divisions and modern fighters deliver rapid theater intervention."),
    "ITA_second_republic_renewal": ("Second Republic Renewal", "Institutional modernization restores domestic stability and diplomatic clout."),
    "ITA_adriatic_frontline_shield": ("Adriatic Air & Sea Shield", "Upgraded Italian airbases and naval patrols secure the Adriatic frontline."),
    "ITA_mare_nostrum_assertive": ("Adriatic Maritime Primacy", "Expanded shipyards and assertive naval posture project Italian power."),
    "ITA_modern_forze_armate_90s": ("Modernized Forze Armate", "Ariete armor, marine regiments, and naval aviation sharpen joint combat capability."),
    "HUN_visegrad_euro_course": ("Visegrád Euro-Atlantic Course", "Regional integration accelerates technological modernization and Western trade."),
    "HUN_carpathian_national_awakening": ("Carpathian Basin Awakening", "Heightened national resolve boosts mobilization and foreign policy initiative."),
    "HUN_danube_industrial_modernization": ("Danube Industrial Boom", "Foreign capital and market reforms rapidly expand Hungarian manufacturing."),
    "HUN_modern_honvedseg_90s": ("Modernized Magyar Honvédség", "NATO-compatible brigades and MiG-29 air cover fortify the Pannonian Plain."),
}

IDEAS_LOC_RU = {
    "ENG_nato_command_pillar": ("Командный оплот НАТО", "Британский штаб повышает скорость планирования и координацию флота."),
    "ENG_global_britain_assertive": ("Глобальная экспедиционная мощь", "Океанский флот и мобильные силы позволяют действовать на любом ТВД."),
    "ENG_north_sea_city_boom": ("Нефть Северного моря и Сити", "Добыча углеводородов и финансовая мощь Лондона укрепляют экономику."),
    "ENG_professional_expeditionary_90s": ("Экспедиционный корпус 1990-х", "Профессиональные бронетанковые и десантные части элитного уровня."),
    "FRA_european_defense_pillar": ("Европейская оборонная опора", "Франко-германское сотрудничество ускоряет науку и боеготовность."),
    "FRA_gaullist_autonomy_spirit": ("Голлистская автономия", "Суверенный ВПК и решительная дипломатия усиливают позиции Франции."),
    "FRA_tgv_nuclear_economy": ("Экономика TGV и атомной энергии", "Скоростные магистрали и надёжная энергетика ускоряют строительство."),
    "FRA_force_action_rapide_90s": ("Силы быстрого действия", "Мобильные части и современная авиация обеспечивают стремительное развёртывание."),
    "ITA_second_republic_renewal": ("Обновление Второй Республики", "Реформа институтов укрепляет стабильность и политическое влияние."),
    "ITA_adriatic_frontline_shield": ("Адриатический щит", "Обновлённые авиабазы и морские патрули прикрывают Адриатику."),
    "ITA_mare_nostrum_assertive": ("Морское первенство в Адриатике", "Развитые верфи и активная политика усиливают флот Италии."),
    "ITA_modern_forze_armate_90s": ("Модернизированные ВС Италии", "Танки Ariete, морпехи и палубная авиация повышают боевую мощь."),
    "HUN_visegrad_euro_course": ("Вишеградский евроатлантический курс", "Интеграция ускоряет исследования и торговлю с Западом."),
    "HUN_carpathian_national_awakening": ("Пробуждение Карпатского бассейна", "Национальный подъём ускоряет мобилизацию и активную внешнюю политику."),
    "HUN_danube_industrial_modernization": ("Дунайский промышленный бум", "Рыночные реформы и инвестиции ускоряют рост промышленности."),
    "HUN_modern_honvedseg_90s": ("Модернизированный Гонвед", "Бригады стандарта НАТО и истребители МиГ-29 защищают страну."),
}

def main():
    os.makedirs(IDEAS_DIR, exist_ok=True)
    with open(os.path.join(IDEAS_DIR, "YGwar_final_bookmark_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)

    os.makedirs(FOCUS_DIR, exist_ok=True)
    trees = [
        ("YGwar_ENG_focus.txt", "ENG_focus_tree", "ENG", ENG_FOCUSES),
        ("YGwar_FRA_focus.txt", "FRA_focus_tree", "FRA", FRA_FOCUSES),
        ("YGwar_ITA_focus.txt", "ITA_focus_tree", "ITA", ITA_FOCUSES),
        ("YGwar_HUN_focus.txt", "HUN_focus_tree", "HUN", HUN_FOCUSES),
    ]
    en_lines = ["l_english:"]
    ru_lines = ["l_russian:"]
    total = 0
    for fname, tid, tag, flist in trees:
        with open(os.path.join(FOCUS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(build_focus_file(tid, tag, flist))
        total += len(flist)
        for fo in flist:
            fid = fo["id"]
            en_lines.append(f' {fid}:0 "{fo["en"][0]}"')
            en_lines.append(f' {fid}_desc:0 "{fo["en"][1]}"')
            ru_lines.append(f' {fid}:0 "{fo["ru"][0]}"')
            ru_lines.append(f' {fid}_desc:0 "{fo["ru"][1]}"')

    for k, (t, d) in IDEAS_LOC_EN.items():
        en_lines.append(f' {k}:0 "{t}"')
        en_lines.append(f' {k}_desc:0 "{d}"')
    for k, (t, d) in IDEAS_LOC_RU.items():
        ru_lines.append(f' {k}:0 "{t}"')
        ru_lines.append(f' {k}_desc:0 "{d}"')

    with open(os.path.join(LOC_EN, "YGwar_final_bookmark_focus_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_RU, "YGwar_final_bookmark_focus_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")

    print(f"Generated final 4 Bookmark focus trees (ENG, FRA, ITA, HUN): {total} focuses + {len(IDEAS_LOC_EN)} national spirits + EN/RU localisation.")

if __name__ == "__main__":
    main()
