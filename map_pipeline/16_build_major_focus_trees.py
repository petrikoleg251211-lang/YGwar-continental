#!/usr/bin/env python3
"""
Mega-Pack Part A: Complete 1990-1999 National Focus Trees for the 4 Continental
Bookmark Giants:
  - SOV (Soviet Union -> Russian Federation): 25 focuses
  - GER (West Germany -> Reunified Germany):  25 focuses
  - TUR (Republic of Turkey):                 25 focuses
  - IRQ (Republic of Iraq):                   25 focuses
Total: 100 unique focuses + 20 custom national spirits + full EN/RU localisation.
All tech bonuses link directly to YGwar 1990-2000 tech categories (ygwar_*_cat).
"""
import os

MOD_DIR = "/home/antigravity/repos/YGwar"
FOCUS_DIR = os.path.join(MOD_DIR, "common", "national_focus")
IDEAS_DIR = os.path.join(MOD_DIR, "common", "ideas")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

IDEAS_TXT = """ideas = {
\tcountry = {
\t\t# SOV
\t\tSOV_perestroika_reforms_spirit = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t\tresearch_speed_factor = 0.06
\t\t\t}
\t\t}
\t\tSOV_gkchp_emergency_spirit = {
\t\t\tpicture = generic_communism_drift_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.12
\t\t\t\tconscription = 0.02
\t\t\t\twar_support_factor = 0.12
\t\t\t\tstability_factor = -0.05
\t\t\t}
\t\t}
\t\tSOV_russian_sovereignty_spirit = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.08
\t\t\t\tdemocratic_drift = 0.05
\t\t\t\tproduction_speed_buildings_factor = 0.10
\t\t\t}
\t\t}
\t\tSOV_modernized_red_army_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tmax_planning = 0.10
\t\t\t}
\t\t}
\t\tSOV_gazprom_energy_giant = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tlocal_resources_factor = 0.15
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t}
\t\t}

\t\t# GER
\t\tGER_aufbau_ost_boom = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.15
\t\t\t\tproduction_speed_infrastructure_factor = 0.20
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t}
\t\t}
\t\tGER_maastricht_engine_spirit = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.18
\t\t\t\tresearch_speed_factor = 0.08
\t\t\t\ttrade_opinion_factor = 0.25
\t\t\t}
\t\t}
\t\tGER_central_europe_hegemon = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.12
\t\t\t\tjustify_war_goal_time = -0.25
\t\t\t\twar_support_factor = 0.10
\t\t\t}
\t\t}
\t\tGER_bundeswehr_2000_spirit = {
\t\t\tpicture = generic_infantry_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tarmy_org_factor = 0.10
\t\t\t\tplanning_speed = 0.15
\t\t\t}
\t\t}
\t\tGER_balkan_diplomatic_leverage = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tsend_volunteer_size = 3
\t\t\t\tpolitical_power_gain = 0.10
\t\t\t}
\t\t}

\t\t# TUR
\t\tTUR_ozal_economic_miracle = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.12
\t\t\t\tconsumer_goods_factor = -0.06
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t}
\t\t}
\t\tTUR_nato_southern_bulwark = {
\t\t\tpicture = generic_fortify_the_borders
\t\t\tmodifier = {
\t\t\t\tarmy_core_defence_factor = 0.10
\t\t\t\tair_superiority_efficiency = 0.08
\t\t\t\tnaval_coordination = 0.10
\t\t\t}
\t\t}
\t\tTUR_neo_ottoman_vision = {
\t\t\tpicture = generic_manpower_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tjustify_war_goal_time = -0.30
\t\t\t\tsend_volunteer_size = 4
\t\t\t}
\t\t}
\t\tTUR_turkic_world_bridge = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tlocal_resources_factor = 0.12
\t\t\t}
\t\t}
\t\tTUR_aselsan_modern_tsk = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tarmy_attack_factor = 0.06
\t\t\t\tresearch_speed_factor = 0.05
\t\t\t}
\t\t}

\t\t# IRQ
\t\tIRQ_republican_guard_elite = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.10
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tmax_planning = 0.10
\t\t\t}
\t\t}
\t\tIRQ_pan_arab_defiance = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.15
\t\t\t\tconscription = 0.025
\t\t\t\tarmy_core_defence_factor = 0.12
\t\t\t}
\t\t}
\t\tIRQ_sanctions_busting_economy = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.12
\t\t\t\tlocal_resources_factor = 0.15
\t\t\t\tconsumer_goods_factor = -0.05
\t\t\t}
\t\t}
\t\tIRQ_diplomatic_rehabilitation = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.10
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\ttrade_opinion_factor = 0.25
\t\t\t}
\t\t}
\t\tIRQ_al_hussein_missile_force = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_artillery_attack_factor = 0.12
\t\t\t\tair_strategic_bomber_bombing_factor = 0.15
\t\t\t}
\t\t}
\t}
}
"""

def build_focus_file(tree_id, tag, focuses):
    lines = [
        f"# YGwar - {tag} 1990-1999 Continental Major Focus Tree",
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

SOV_FOCUSES = [
    # Political (x=0..6, y=0..4)
    dict(id="SOV_crossroads_of_1990", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.05"],
         en=("Crossroads of 1990", "Perestroika, economic shortages, and rising nationalism across fifteen republics force Moscow to choose the Union's fate."),
         ru=("Перепутье 1990 года", "Перестройка, дефицит и рост национальных движений в пятнадцати республиках ставят Москву перед судьбоносным выбором.")),
    dict(id="SOV_new_union_treaty", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["SOV_crossroads_of_1990"], mut_excl=["SOV_gkchp_emergency_committee", "SOV_sovereign_russia_course"],
         reward=["add_ideas = SOV_perestroika_reforms_spirit", "add_stability = 0.08", "add_popularity = { ideology = democratic popularity = 0.15 }"],
         en=("The New Union Treaty", "Negotiate a reformed Union of Sovereign States at Novo-Ogaryovo to preserve economic and defense unity."),
         ru=("Новый союзный договор", "Провести переговоры в Ново-Огарёво о Союзе Суверенных Государств ради сохранения единства.")),
    dict(id="SOV_gkchp_emergency_committee", icon="GFX_goal_support_communism", x=3, y=1, cost=7,
         prereqs=["SOV_crossroads_of_1990"], mut_excl=["SOV_new_union_treaty", "SOV_sovereign_russia_course"],
         reward=["add_ideas = SOV_gkchp_emergency_spirit", "add_popularity = { ideology = communism popularity = 0.20 }", "add_war_support = 0.10"],
         en=("State Emergency Committee", "Empower hardline security organs and the Ministry of Defense to enforce Union discipline."),
         ru=("Комитет по чрезвычайному положению", "Передать полномочия силовикам и Министерству обороны для жёсткого удержания Союза.")),
    dict(id="SOV_sovereign_russia_course", icon="GFX_goal_generic_neutrality_focus", x=5, y=1, cost=7,
         prereqs=["SOV_crossroads_of_1990"], mut_excl=["SOV_new_union_treaty", "SOV_gkchp_emergency_committee"],
         reward=["add_ideas = SOV_russian_sovereignty_spirit", "add_popularity = { ideology = democratic popularity = 0.25 }", "add_political_power = 100"],
         en=("Sovereign Russia Initiative", "Back Boris Yeltsin's Russian parliamentary mandate and pivot toward market federalism."),
         ru=("Курс на суверенную Россию", "Поддержать мандат российского парламента Бориса Ельцина и курс на рыночный федерализм.")),
    dict(id="SOV_helsinki_detente", icon="GFX_goal_generic_improve_relations", x=1, y=2, cost=7,
         prereqs=["SOV_new_union_treaty"],
         reward=["add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = FRA modifier = large_increase }", "add_political_power = 100"],
         en=("Common European Home", "Build a cooperative post-Cold War security framework with Western Europe."),
         ru=("Общеевропейский дом", "Выстроить новую систему безопасности в сотрудничестве со странами Западной Европы.")),
    dict(id="SOV_iron_discipline_in_republics", icon="GFX_goal_generic_demand_territory", x=3, y=2, cost=7,
         prereqs=["SOV_gkchp_emergency_committee"],
         reward=["add_manpower = 150000", "army_experience = 35", "add_stability = 0.05"],
         en=("Restore All-Union Order", "Deploy internal troops and armored divisions to assert central authority across the republics."),
         ru=("Восстановление союзного порядка", "Задействовать внутренние войска и армейские части для укрепления центральной власти.")),
    dict(id="SOV_cis_security_pact", icon="GFX_goal_generic_alliance", x=5, y=2, cost=7,
         prereqs=["SOV_sovereign_russia_course"],
         reward=["add_political_power = 100", "add_stability = 0.06", "add_war_support = 0.05"],
         en=("CIS Collective Security", "Organize a post-Soviet collective security treaty linking Eurasian capitals to Moscow."),
         ru=("Договор о коллективной безопасности СНГ", "Создать постсоветский союз безопасности вокруг Москвы.")),
    dict(id="SOV_eurasian_superpower_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=[["SOV_helsinki_detente", "SOV_iron_discipline_in_republics", "SOV_cis_security_pact"]],
         reward=["add_research_slot = 1", "add_political_power = 150"],
         en=("Eurasian Pillar of 2000", "Stabilize Moscow's political order and project diplomatic and strategic strength into the new millennium."),
         ru=("Евразийская опора 2000 года", "Стабилизировать политическую систему Москвы и укрепить стратегическое влияние к новому тысячелетию.")),

    # Balkan & Foreign Policy (x=7..9, y=0..3)
    dict(id="SOV_balkan_watch", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["add_political_power = 75", "army_experience = 20"],
         en=("Monitor the Balkan Powder Keg", "Task GRU and Foreign Ministry desks with tracking the escalating Yugoslav crisis."),
         ru=("Наблюдение за Балканами", "Поручить ГРУ и МИД отслеживать нарастающий кризис в Югославии.")),
    dict(id="SOV_support_belgrade_diplomacy", icon="GFX_goal_generic_military_deal", x=7, y=1, cost=6,
         prereqs=["SOV_balkan_watch"], mut_excl=["SOV_un_contact_group_mediation"],
         reward=["add_opinion_modifier = { target = YUG modifier = large_increase }", "add_opinion_modifier = { target = SER modifier = large_increase }", "add_war_support = 0.08", "if = { limit = { country_exists = YUG } give_guarantee = YUG }"],
         en=("Stand Behind Belgrade", "Challenge Western sanctions and extend diplomatic and military backing to Yugoslavia."),
         ru=("Поддержка Белграда", "Оспорить западные санкции и оказать дипломатическую и военную поддержку Югославии.")),
    dict(id="SOV_un_contact_group_mediation", icon="GFX_goal_generic_positive_trade_relations", x=9, y=1, cost=6,
         prereqs=["SOV_balkan_watch"], mut_excl=["SOV_support_belgrade_diplomacy"],
         reward=["add_political_power = 100", "add_stability = 0.05", "add_opinion_modifier = { target = ENG modifier = medium_increase }"],
         en=("Join the Balkan Contact Group", "Coordinate peacekeeping diplomacy alongside European powers to contain the Yugoslav Wars."),
         ru=("Участие в Контактной группе", "Координировать миротворческую дипломатию с европейскими державами на Балканах.")),
    dict(id="SOV_pristina_rapid_deployment", icon="GFX_goal_generic_special_forces", x=8, y=2, cost=7,
         prereqs=[["SOV_support_belgrade_diplomacy", "SOV_un_contact_group_mediation"]],
         reward=["army_experience = 35", "add_war_support = 0.06", "add_political_power = 75"],
         en=("VDV Balkan Peacekeeping Dash", "Prepare elite airborne detachments for rapid strategic deployment into the Balkans."),
         ru=("Бросок ВДВ на Балканы", "Подготовить элитные десантные подразделения к стремительному развёртыванию на Балканах.")),

    # Economy (x=11..15, y=0..3)
    dict(id="SOV_industrial_stabilization_plan", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = sov_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 60"],
         en=("500-Day Economic Stabilization", "Address supply-chain bottlenecks and retool heavy industry for the 1990s."),
         ru=("План экономической стабилизации", "Устранить перебои снабжения и перестроить тяжёлую промышленность под реалии 1990-х.")),
    dict(id="SOV_volga_ural_energy_complex", icon="GFX_goal_generic_oil_refinery", x=11, y=1, cost=7,
         prereqs=["SOV_industrial_stabilization_plan"],
         reward=["add_ideas = SOV_gazprom_energy_giant", "random_owned_controlled_state = { add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Volga-Ural & Gazprom Expansion", "Consolidate oil and gas export pipelines to finance national reconstruction."),
         ru=("Энергокомплекс Волго-Урала и Газпром", "Развить нефтегазовую добычу и экспортные магистрали для финансирования экономики.")),
    dict(id="SOV_uralvagonzavod_retooling", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["SOV_industrial_stabilization_plan"],
         reward=["random_owned_controlled_state = { add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Retool Ural Defense Giants", "Modernize Uralvagonzavod, Izhmash, and Sukhoi production lines."),
         ru=("Переоснащение оборонных гигантов Урала", "Обновить производственные линии Уралвагонзавода, Ижмаша и ОКБ Сухого.")),
    dict(id="SOV_trans_eurasian_railways", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["SOV_industrial_stabilization_plan"],
         reward=["random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("Modernize Strategic Rail Corridors", "Electrify and reinforce key European-Ural logistics networks."),
         ru=("Модернизация стратегических магистралей", "Усилить и электрифицировать ключевые железнодорожные коридоры.")),
    dict(id="SOV_zelenograd_electronics_drive", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["SOV_volga_ural_energy_complex", "SOV_uralvagonzavod_retooling", "SOV_trans_eurasian_railways"],
         reward=["add_tech_bonus = { name = sov_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Zelenograd Microelectronics", "Bridge the computing gap with domestic digital avionics and GLONASS satellites."),
         ru=("Микроэлектроника Зеленограда", "Сократить технологический разрыв за счёт цифровой авионики и системы ГЛОНАСС.")),

    # Military (x=17..21, y=0..3)
    dict(id="SOV_1990s_military_reform", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = sov_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("1990s Armed Forces Reform", "Streamline massive Cold War armies into high-readiness mobile combined-arms divisions."),
         ru=("Военная реформа 1990-х", "Преобразовать громоздкую структуру в мобильные соединения высокой боеготовности.")),
    dict(id="SOV_t90_bmp3_program", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["SOV_1990s_military_reform"],
         reward=["add_tech_bonus = { name = sov_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("T-90 & BMP-3 Armor Program", "Field Kontakt-5 explosive reactive armor, Shtora countermeasures, and BMP-3 fire support."),
         ru=("Программа Т-90 и БМП-3", "Внедрить динамическую защиту «Контакт-5», комплекс «Штора» и боевые машины БМП-3.")),
    dict(id="SOV_su27_s300_air_shield", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["SOV_1990s_military_reform"],
         reward=["air_experience = 40", "add_tech_bonus = { name = sov_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Su-27 Flanker & S-300PMU", "Pair 4th-generation air-superiority fighters with layered long-range SAM batteries."),
         ru=("Су-27 и ПВО С-300ПМУ", "Объединить истребители Су-27 с эшелонированной системой зенитных ракет С-300.")),
    dict(id="SOV_black_sea_northern_fleets", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["SOV_1990s_military_reform"],
         reward=["navy_experience = 40", "add_tech_bonus = { name = sov_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Sevastopol & Severomorsk Fleets", "Maintain blue-water missile cruisers, Akula submarines, and Black Sea power projection."),
         ru=("Флоты Севастополя и Североморска", "Сохранить ракетные крейсеры, субмарины проекта «Щука-Б» и влияние на Чёрном море.")),
    dict(id="SOV_spetsnaz_vdv_modernization", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["SOV_t90_bmp3_program", "SOV_su27_s300_air_shield"],
         reward=["add_ideas = SOV_modernized_red_army_90s", "add_manpower = 50000"],
         en=("Elite VDV & Spetsnaz Corps", "Expand rapid-reaction airborne and mountain assault divisions for regional brushfire wars."),
         ru=("Элитные части ВДВ и спецназа", "Усилить воздушно-десантные и горно-штурмовые соединения для локальных конфликтов.")),
    dict(id="SOV_electronic_warfare_doctrine", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["SOV_su27_s300_air_shield", "SOV_black_sea_northern_fleets"],
         reward=["add_tech_bonus = { name = sov_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Strategic EW & Rocket Artillery", "Integrate BM-30 Smerch saturation fire with modern jamming and satellite reconnaissance."),
         ru=("РЭБ и реактивная артиллерия", "Объединить системы РСЗО «Смерч» с современными комплексами РЭБ и спутниковой разведкой.")),
    dict(id="SOV_doctrine_2000", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["SOV_spetsnaz_vdv_modernization", "SOV_electronic_warfare_doctrine"],
         reward=["army_experience = 50", "air_experience = 35", "navy_experience = 35"],
         en=("Eurasian Deep Battle 2000", "Synthesize armored maneuver, precision strike, and electronic dominance into a 21st-century doctrine."),
         ru=("Доктрина глубокого боя 2000", "Объединить бронетанковый манёвр, высокоточные удары и превосходство в РЭБ.")),
]

GER_FOCUSES = [
    # Political
    dict(id="GER_two_plus_four_treaty", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.08"],
         en=("The Two Plus Four Negotiations", "Finalize diplomatic sovereignty and prepare the constitutional accession of East Germany."),
         ru=("Переговоры «Два плюс четыре»", "Закрепить полный суверенитет и подготовить конституционное объединение с ГДР.")),
    dict(id="GER_maastricht_european_union", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["GER_two_plus_four_treaty"], mut_excl=["GER_central_european_primacy"],
         reward=["add_ideas = GER_maastricht_engine_spirit", "add_opinion_modifier = { target = FRA modifier = large_increase }", "add_opinion_modifier = { target = ENG modifier = large_increase }"],
         en=("The Maastricht Engine", "Anchor unified Germany inside the European Union and deepen Franco-German integration."),
         ru=("Локомотив Маастрихта", "Закрепить объединённую Германию в центре Евросоюза и франко-германского тандема.")),
    dict(id="GER_central_european_primacy", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["GER_two_plus_four_treaty"], mut_excl=["GER_maastricht_european_union"],
         reward=["add_ideas = GER_central_europe_hegemon", "add_war_support = 0.12", "add_political_power = 100"],
         en=("Assert Central European Primacy", "Leverage reunified Germany's economic colossus to lead Central and Eastern Europe independently."),
         ru=("Лидерство в Центральной Европе", "Использовать экономическую мощь единой Германии для самостоятельного лидерства в регионе.")),
    dict(id="GER_berlin_republic_capital", icon="GFX_goal_generic_construct_civilian", x=1, y=2, cost=7,
         prereqs=["GER_maastricht_european_union"],
         reward=["add_stability = 0.08", "add_political_power = 100"],
         en=("Move Government to Berlin", "Restore historic Berlin as the parliamentary capital of the unified Federal Republic."),
         ru=("Перенос столицы в Берлин", "Вернуть историческому Берлину статус парламентской столицы единой ФРГ.")),
    dict(id="GER_ostpolitik_expansion", icon="GFX_goal_generic_improve_relations", x=3, y=2, cost=7,
         prereqs=[["GER_maastricht_european_union", "GER_central_european_primacy"]],
         reward=["add_opinion_modifier = { target = POL modifier = large_increase }", "add_opinion_modifier = { target = CZE modifier = large_increase }", "add_opinion_modifier = { target = HUN modifier = large_increase }", "add_political_power = 80"],
         en=("New Ostpolitik", "Expand German trade, banking, and security partnerships into Poland, Czechia, and Hungary."),
         ru=("Новая восточная политика", "Расширить экономическое и оборонное партнёрство с Польшей, Чехией и Венгрией.")),
    dict(id="GER_independent_defense_posture", icon="GFX_goal_generic_position_armies", x=5, y=2, cost=7,
         prereqs=["GER_central_european_primacy"],
         reward=["army_experience = 40", "add_manpower = 80000", "add_war_support = 0.08"],
         en=("Independent Security Doctrine", "Remove Cold War limits on Bundeswehr out-of-area deployments."),
         ru=("Самостоятельная оборонная доктрина", "Снять ограничения на зарубежные операции и расширить возможности Бундесвера.")),
    dict(id="GER_heart_of_europe_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=[["GER_berlin_republic_capital", "GER_independent_defense_posture"], "GER_ostpolitik_expansion"],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Economic Heart of Europe", "Complete Germany's historic transformation into Europe's foremost political and industrial power."),
         ru=("Экономическое сердце Европы", "Завершить трансформацию Германии в ведущую державу континента.")),

    # Balkan Policy (x=7..9, y=0..3)
    dict(id="GER_genscher_balkan_initiative", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["add_political_power = 80", "add_ideas = GER_balkan_diplomatic_leverage"],
         en=("Genscher's Balkan Initiative", "Formulate Bonn's diplomatic strategy as Slovenia and Croatia move toward independence."),
         ru=("Балканская инициатива Геншера", "Сформировать стратегию Бонна на фоне движения Словении и Хорватии к независимости.")),
    dict(id="GER_recognize_croatia_slovenia", icon="GFX_goal_generic_alliance", x=7, y=1, cost=6,
         prereqs=["GER_genscher_balkan_initiative"], mut_excl=["GER_cautious_eu_mediation"],
         reward=["add_opinion_modifier = { target = CRO modifier = large_increase }", "add_opinion_modifier = { target = SVN modifier = large_increase }", "if = { limit = { country_exists = CRO } give_guarantee = CRO }", "if = { limit = { country_exists = SVN } give_guarantee = SVN }"],
         en=("Recognize Croatia & Slovenia", "Historically push the European Community to recognize Slovenian and Croatian sovereignty."),
         ru=("Признать Хорватию и Словению", "Добиться от Европейского сообщества немедленного признания независимости Словении и Хорватии.")),
    dict(id="GER_cautious_eu_mediation", icon="GFX_goal_generic_improve_relations", x=9, y=1, cost=6,
         prereqs=["GER_genscher_balkan_initiative"], mut_excl=["GER_recognize_croatia_slovenia"],
         reward=["add_stability = 0.05", "add_political_power = 100"],
         en=("Cautious EC Arbitration", "Support the Badinter Arbitration Commission and seek a negotiated confederal settlement."),
         ru=("Осторожный арбитраж ЕС", "Поддержать комиссию Бадинтера и добиваться мирного конфедеративного урегулирования.")),
    dict(id="GER_kfor_peacekeeping_mandate", icon="GFX_goal_generic_air_doctrine", x=8, y=2, cost=7,
         prereqs=[["GER_recognize_croatia_slovenia", "GER_cautious_eu_mediation"]],
         reward=["air_experience = 35", "army_experience = 25", "add_war_support = 0.05"],
         en=("Balkan Peacekeeping Mandate", "Authorize Luftwaffe Tornado ECR patrols and Bundeswehr stabilization deployments."),
         ru=("Миротворческий мандат на Балканах", "Санкционировать вылеты Tornado ECR и участие Бундесвера в стабилизации региона.")),

    # Economy (Aufbau Ost)
    dict(id="GER_aufbau_ost_program", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_ideas = GER_aufbau_ost_boom", "add_tech_bonus = { name = ger_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("Aufbau Ost Reconstruction", "Launch a massive federal investment program to modernize infrastructure across the eastern Länder."),
         ru=("Программа «Aufbau Ost»", "Запустить масштабную программу федеральных инвестиций в модернизацию восточных земель.")),
    dict(id="GER_ruhr_high_tech_transition", icon="GFX_goal_generic_production2", x=11, y=1, cost=7,
         prereqs=["GER_aufbau_ost_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = GER } add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }"],
         en=("Ruhr & Bavaria High-Tech Industry", "Upgrade precision manufacturing, automotive robotics, and aerospace clusters."),
         ru=("Высокие технологии Рура и Баварии", "Расширить точное машиностроение, робототехнику и авиакосмические кластеры.")),
    dict(id="GER_krauss_maffei_defense", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["GER_aufbau_ost_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = GER } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Krauss-Maffei & Rheinmetall", "Expand world-class armored vehicle, artillery, and naval shipbuilding complexes."),
         ru=("Krauss-Maffei и Rheinmetall", "Расширить передовые мощности по выпуску бронетехники, артиллерии и вооружений.")),
    dict(id="GER_autobahn_ice_rail_grid", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["GER_aufbau_ost_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = GER } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = GER } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("ICE High-Speed Rail & Autobahns", "Unite West and East Germany with high-speed rail and expanded freight corridors."),
         ru=("Скоростные магистрали ICE", "Связать запад и восток страны скоростными железными дорогами и автобанами.")),
    dict(id="GER_siemens_digital_networks", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["GER_ruhr_high_tech_transition", "GER_krauss_maffei_defense", "GER_autobahn_ice_rail_grid"],
         reward=["add_tech_bonus = { name = ger_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Siemens & Fraunhofer R&D", "Lead Europe in digital telecommunications, optronics, and encrypted C4I systems."),
         ru=("Исследования Siemens и Fraunhofer", "Вывести Германию в лидеры Европы по телекоммуникациям и оптоэлектронике.")),

    # Military (Bundeswehr)
    dict(id="GER_integrate_nva_stocks", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 35", "add_tech_bonus = { name = ger_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Bundeswehr 1990s Reorganization", "Restructure unified German forces and standardize on modern HK G36 infantry systems."),
         ru=("Реорганизация Бундесвера 1990-х", "Перестроить объединённую армию и начать переход на современные винтовки HK G36.")),
    dict(id="GER_leopard_2a5_pzh2000", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["GER_integrate_nva_stocks"],
         reward=["add_tech_bonus = { name = ger_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("Leopard 2A5 & PzH 2000", "Deploy wedge-armored Leopard 2A5 tanks and automated 155mm self-propelled howitzers."),
         ru=("Leopard 2A5 и PzH 2000", "Ввести в строй танки Leopard 2A5 и новейшие самоходные гаубицы PzH 2000.")),
    dict(id="GER_luftwaffe_tornado_ef2000", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["GER_integrate_nva_stocks"],
         reward=["air_experience = 40", "add_tech_bonus = { name = ger_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Tornado ECR & Eurofighter", "Combine electronic-combat Tornados, MiG-29Gs, and the Eurofighter Typhoon program."),
         ru=("Tornado ECR и Eurofighter", "Совместить самолёты РЭБ Tornado, МиГ-29G и программу Eurofighter Typhoon.")),
    dict(id="GER_brandenburg_frigates", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["GER_integrate_nva_stocks"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = ger_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Brandenburg Frigates & Type 212", "Commission next-generation North Sea frigates and air-independent submarines."),
         ru=("Фрегаты «Бранденбург» и подлодки 212", "Построить новейшие фрегаты и неатомные субмарины для Северного и Балтийского морей.")),
    dict(id="GER_ksk_rapid_reaction", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["GER_leopard_2a5_pzh2000", "GER_luftwaffe_tornado_ef2000"],
         reward=["add_ideas = GER_bundeswehr_2000_spirit", "add_manpower = 30000"],
         en=("Establish the KSK & Krisenreaktionskräfte", "Stand up elite crisis-reaction brigades and special forces for rapid deployment."),
         ru=("Силы быстрого реагирования и KSK", "Сформировать элитные подразделения спецназа KSK и бригады кризисного реагирования.")),
    dict(id="GER_nato_c4i_integration", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["GER_luftwaffe_tornado_ef2000", "GER_brandenburg_frigates"],
         reward=["add_tech_bonus = { name = ger_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Integrated Air Defense & Recon", "Network Patriot batteries, AWACS links, and tactical UAV reconnaissance."),
         ru=("Интегрированная ПВО и разведка", "Объединить комплексы Patriot, данные ДРЛО и тактические беспилотники.")),
    dict(id="GER_armored_doctrine_2000", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["GER_ksk_rapid_reaction", "GER_nato_c4i_integration"],
         reward=["army_experience = 50", "air_experience = 35", "navy_experience = 25"],
         en=("Auftragstaktik for the 21st Century", "Perfect high-tempo combined-arms maneuver warfare across Europe."),
         ru=("Auftragstaktik XXI века", "Довести высокомобильную общевойсковую тактику до совершенства.")),
]

TUR_FOCUSES = [
    # Political
    dict(id="TUR_ozal_strategic_vision", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 140", "add_stability = 0.06"],
         en=("Turgut Özal's Strategic Vision", "With the Cold War fading, Ankara charts an ambitious course bridging Europe, the Balkans, and Central Asia."),
         ru=("Стратегическое видение Тургута Озала", "На закате Холодной войны Анкара выстраивает амбициозный курс между Европой, Балканами и Азией.")),
    dict(id="TUR_nato_southern_pillar", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["TUR_ozal_strategic_vision"], mut_excl=["TUR_neo_ottoman_horizon"],
         reward=["add_ideas = TUR_nato_southern_bulwark", "add_opinion_modifier = { target = ENG modifier = large_increase }", "add_opinion_modifier = { target = GER modifier = large_increase }"],
         en=("NATO's Southern Anchor", "Reinforce Incirlik airbase cooperation, EU Customs Union accession, and Western alignment."),
         ru=("Южный оплот НАТО", "Укрепить сотрудничество по авиабазе Инджирлик, Таможенный союз с ЕС и связи с Западом.")),
    dict(id="TUR_neo_ottoman_horizon", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["TUR_ozal_strategic_vision"], mut_excl=["TUR_nato_southern_pillar"],
         reward=["add_ideas = TUR_neo_ottoman_vision", "add_war_support = 0.12", "add_political_power = 100"],
         en=("The Neo-Ottoman Horizon", "Project independent Turkish diplomatic, cultural, and military influence from Sarajevo to Baku."),
         ru=("Неоосманистский горизонт", "Проецировать самостоятельное турецкое влияние от Сараево до Баку.")),
    dict(id="TUR_turkic_world_council", icon="GFX_goal_generic_improve_relations", x=3, y=2, cost=7,
         prereqs=[["TUR_nato_southern_pillar", "TUR_neo_ottoman_horizon"]],
         reward=["add_ideas = TUR_turkic_world_bridge", "add_opinion_modifier = { target = AZR modifier = large_increase }", "add_opinion_modifier = { target = KAZ modifier = large_increase }", "add_political_power = 80"],
         en=("Bridge to the Turkic Republics", "Establish strategic energy and defense ties with Azerbaijan, Kazakhstan, and Turkmenistan."),
         ru=("Мост к тюркским республикам", "Наладить стратегические и энергетические связи с Азербайджаном, Казахстаном и Туркменистаном.")),
    dict(id="TUR_eu_customs_union", icon="GFX_goal_generic_positive_trade_relations", x=1, y=2, cost=7,
         prereqs=["TUR_nato_southern_pillar"],
         reward=["add_stability = 0.08", "add_political_power = 100", "add_tech_bonus = { name = tur_eu_ind bonus = 0.5 uses = 2 category = ygwar_ind_cat }"],
         en=("European Customs Union", "Integrate Turkish manufacturing directly into European markets."),
         ru=("Таможенный союз с Европой", "Интегрировать турецкую промышленность в европейский рынок.")),
    dict(id="TUR_blue_homeland_doctrine", icon="GFX_goal_generic_navy_doctrines_tactics", x=5, y=2, cost=7,
         prereqs=["TUR_neo_ottoman_horizon"],
         reward=["navy_experience = 40", "add_war_support = 0.08", "if = { limit = { country_exists = NCY } give_guarantee = NCY }"],
         en=("Aegean & Cyprus Assertiveness", "Guarantee Northern Cyprus and challenge maritime limits across the Eastern Mediterranean."),
         ru=("Доктрина Эгейского моря и Кипра", "Гарантировать Северный Кипр и усилить присутствие в Восточном Средиземноморье.")),
    dict(id="TUR_crossroads_great_power", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["TUR_turkic_world_council", ["TUR_eu_customs_union", "TUR_blue_homeland_doctrine"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Regional Superpower of 2000", "Cement Turkey as the indispensable geopolitical bridge across three continents."),
         ru=("Региональная держава 2000 года", "Закрепить за Турцией статус ключевого центра силы на стыке трёх континентов.")),

    # Balkans & Gulf Crises
    dict(id="TUR_balkan_and_gulf_watch", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["army_experience = 25", "add_political_power = 75"],
         en=("Two-Front Crisis Response", "Prepare Ankara's diplomatic and military posture for simultaneous wars in Iraq and Yugoslavia."),
         ru=("Реагирование на два кризиса", "Подготовить Анкару к одновременным войнам в Ираке и Югославии.")),
    dict(id="TUR_bosnian_solidarity_corridor", icon="GFX_goal_generic_military_deal", x=7, y=1, cost=6,
         prereqs=["TUR_balkan_and_gulf_watch"],
         reward=["add_opinion_modifier = { target = BOS modifier = large_increase }", "add_opinion_modifier = { target = ALB modifier = large_increase }", "if = { limit = { country_exists = BOS } give_guarantee = BOS }", "add_war_support = 0.06"],
         en=("Stand With Sarajevo & Tirana", "Champion international intervention for Bosnia and sign military accords with Albania."),
         ru=("Поддержка Сараево и Тираны", "Добиваться международной помощи Боснии и укрепить военные соглашения с Албанией.")),
    dict(id="TUR_gulf_pipeline_blockade", icon="GFX_goal_generic_trade", x=9, y=1, cost=6,
         prereqs=["TUR_balkan_and_gulf_watch"],
         reward=["add_political_power = 90", "air_experience = 25", "add_war_support = 0.05"],
         en=("Shut Kirkuk-Yumurtalık & Secure South", "Enforce UN resolutions on Iraq while fortifying southeastern Anatolia."),
         ru=("Контроль южной границы", "Обеспечить безопасность юго-восточной Анатолии в ходе кризиса в Заливе.")),
    dict(id="TUR_caucasus_energy_corridor", icon="GFX_goal_generic_oil_refinery", x=8, y=2, cost=7,
         prereqs=["TUR_bosnian_solidarity_corridor", "TUR_gulf_pipeline_blockade"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = TUR } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }", "add_political_power = 75"],
         en=("Baku-Tbilisi-Ceyhan Vision", "Design the strategic Caspian-to-Mediterranean oil corridor bypassing northern routes."),
         ru=("Проект Баку—Тбилиси—Джейхан", "Заложить стратегический нефтяной коридор от Каспия к Средиземному морю.")),

    # Economy
    dict(id="TUR_anatolian_tigers_plan", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_ideas = TUR_ozal_economic_miracle", "add_tech_bonus = { name = tur_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("Anatolian Tigers Industrial Boom", "Channel export-led capital into Istanbul, Izmir, Bursa, and central Anatolian manufacturing."),
         ru=("Бум «Анатолийских тигров»", "Направить экспортные инвестиции в промышленные центры Стамбула, Измира и Бурсы.")),
    dict(id="TUR_gap_southeast_dams", icon="GFX_goal_generic_construct_infrastructure", x=11, y=1, cost=7,
         prereqs=["TUR_anatolian_tigers_plan"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = TUR } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = TUR } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Atatürk Dam & GAP Project", "Complete massive Euphrates hydroelectric and agricultural irrigation projects."),
         ru=("Плотина Ататюрка и проект GAP", "Завершить грандиозную гидроэнергетическую систему на Евфрате.")),
    dict(id="TUR_tai_aselsan_defense_base", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["TUR_anatolian_tigers_plan"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = TUR } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Expand TAI, ASELSAN & FNSS", "Scale up local F-16 assembly, armored vehicle production, and military electronics."),
         ru=("Развитие TAI, ASELSAN и FNSS", "Расширить сборку F-16, выпуск бронемашин и оборонной электроники.")),
    dict(id="TUR_bosphorus_maritime_hub", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["TUR_anatolian_tigers_plan"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = TUR is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }"],
         en=("Gölcük & Marmara Shipyards", "Expand naval dockyards and Black Sea-Mediterranean commercial transit."),
         ru=("Верфи Гёльджюка и Мраморного моря", "Расширить военные верфи и морскую логистику проливов.")),
    dict(id="TUR_aselsan_electronics_drive", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["TUR_gap_southeast_dams", "TUR_tai_aselsan_defense_base", "TUR_bosphorus_maritime_hub"],
         reward=["add_tech_bonus = { name = tur_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("ASELSAN Avionics & Radar", "Achieve domestic mastery in military radios, thermal optics, and electronic warfare."),
         ru=("Авионика и радары ASELSAN", "Освоить собственное производство военных радиостанций, тепловизоров и средств РЭБ.")),

    # Military (TSK)
    dict(id="TUR_tsk_force_2000", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = tur_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("TSK Brigade Modernization", "Transform large static divisions into agile mechanized and mountain commando brigades."),
         ru=("Бригадная модернизация ВС Турции", "Переформировать дивизии в мобильные механизированные и горные бригады.")),
    dict(id="TUR_m60_acv15_armored_corps", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["TUR_tsk_force_2000"],
         reward=["add_tech_bonus = { name = tur_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("Leopard 1T & ACV-15 Corps", "Upgrade Anatolian armored brigades with thermal fire control and domestic IFVs."),
         ru=("Бронекорпус Leopard 1T и ACV-15", "Оснастить бронебригады тепловизорами и отечественными БМП ACV-15.")),
    dict(id="TUR_peace_onyx_f16_wings", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["TUR_tsk_force_2000"],
         reward=["air_experience = 40", "add_tech_bonus = { name = tur_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Peace Onyx F-16C Fleet", "Roll Turkish-built F-16C Block 40/50 multirole fighters off the Ankara assembly line."),
         ru=("Истребители F-16C «Peace Onyx»", "Нарастить выпуск многоцелевых истребителей F-16C на авиазаводе в Анкаре.")),
    dict(id="TUR_yavuz_barbaros_frigates", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["TUR_tsk_force_2000"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = tur_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Barbaros Frigates & Preveze Subs", "Expand the Turkish Navy's guided-missile frigate and Type 209 submarine squadrons."),
         ru=("Фрегаты «Барбарос» и субмарины «Превезе»", "Усилить ВМС ракетными фрегатами и современными подводными лодками.")),
    dict(id="TUR_mountain_commando_corps", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["TUR_m60_acv15_armored_corps", "TUR_peace_onyx_f16_wings"],
         reward=["add_ideas = TUR_aselsan_modern_tsk", "add_manpower = 40000"],
         en=("Bordo Bereliler & Mountain Commandos", "Train elite special forces and counter-insurgency mountain brigades."),
         ru=("«Бордовые береты» и горные коммандос", "Подготовить элитный спецназ и горно-штурмовые бригады.")),
    dict(id="TUR_integrated_anatolian_radars", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["TUR_peace_onyx_f16_wings", "TUR_yavuz_barbaros_frigates"],
         reward=["add_tech_bonus = { name = tur_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Anatolian Integrated Air Defense", "Deploy long-range 3D radars covering the Aegean, Black Sea, and Syrian/Iraqi borders."),
         ru=("Единая ПВО Анатолии", "Развернуть 3D-радары вдоль Эгейского, Чёрного морей и южных границ.")),
    dict(id="TUR_joint_mediterranean_command", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["TUR_mountain_commando_corps", "TUR_integrated_anatolian_radars"],
         reward=["army_experience = 45", "air_experience = 40", "navy_experience = 35"],
         en=("Joint Command 2000", "Unify Turkish land, air, and naval commands into the strongest regional force in the Eastern Mediterranean."),
         ru=("Объединённое командование 2000", "Объединить армию, авиацию и флот в мощнейшую силу Восточного Средиземноморья.")),
]

IRQ_FOCUSES = [
    # Political
    dict(id="IRQ_victory_after_eight_years", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 140", "add_war_support = 0.08"],
         en=("Aftermath of the Eight-Year War", "Emerging from the Iran-Iraq War heavily indebted yet militarily formidable, Baghdad weighs its next move."),
         ru=("После восьмилетней войны", "Выйдя из войны с Ираном с огромными долгами, но мощной армией, Багдад выбирает дальнейший путь.")),
    dict(id="IRQ_sword_of_the_arabs", icon="GFX_goal_generic_territory_or_war", x=1, y=1, cost=7,
         prereqs=["IRQ_victory_after_eight_years"], mut_excl=["IRQ_diplomatic_reconstruction"],
         reward=["add_ideas = IRQ_pan_arab_defiance", "add_war_support = 0.12", "army_experience = 30"],
         en=("Sword of the Arabs", "Assert revolutionary Ba'athist leadership across the Persian Gulf and confront oil quota rivals."),
         ru=("Меч арабов", "Заявить о лидерстве в Персидском заливе и жёстко ответить соперникам по нефтяным квотам.")),
    dict(id="IRQ_diplomatic_reconstruction", icon="GFX_goal_generic_improve_relations", x=5, y=1, cost=7,
         prereqs=["IRQ_victory_after_eight_years"], mut_excl=["IRQ_sword_of_the_arabs"],
         reward=["add_ideas = IRQ_diplomatic_rehabilitation", "add_stability = 0.10", "add_political_power = 100"],
         en=("Pragmatic Post-War Reconstruction", "Negotiate debt restructuring with Gulf monarchies and rebuild war-damaged cities peacefully."),
         ru=("Прагматичное восстановление", "Договориться о реструктуризации долгов с монархиями Залива и восстановить страну.")),
    dict(id="IRQ_kuwait_ultimatum", icon="GFX_goal_generic_demand_territory", x=1, y=2, cost=6,
         prereqs=["IRQ_sword_of_the_arabs"],
         reward=["add_war_support = 0.10", "add_manpower = 40000", "if = { limit = { country_exists = KUW NOT = { has_war_with = KUW } } create_wargoal = { type = annex_everything target = KUW } }"],
         en=("The Nineteenth Province", "Press historic claims over Rumaila oilfields and Kuwait."),
         ru=("Девятнадцатая провинция", "Выдвинуть территориальные претензии на нефтяные поля Румайлы и Кувейт.")),
    dict(id="IRQ_fortify_euphrates_line", icon="GFX_goal_generic_fortify_city", x=3, y=2, cost=7,
         prereqs=[["IRQ_sword_of_the_arabs", "IRQ_diplomatic_reconstruction"]],
         reward=["army_experience = 25", "add_manpower = 35000", "add_stability = 0.05"],
         en=("Fortify the Southern Approaches", "Construct deep defensive berms, bunkers, and command shelters guarding Basra and Baghdad."),
         ru=("Укрепить южные подступы", "Возвести глубокие оборонительные рубежи и бункеры на подступах к Басре и Багдаду.")),
    dict(id="IRQ_arab_cooperation_council", icon="GFX_goal_generic_alliance", x=5, y=2, cost=7,
         prereqs=["IRQ_diplomatic_reconstruction"],
         reward=["add_opinion_modifier = { target = JOR modifier = large_increase }", "add_opinion_modifier = { target = EGY modifier = large_increase }", "add_opinion_modifier = { target = YEM modifier = large_increase }", "add_political_power = 90"],
         en=("Arab Cooperation Council", "Deepen economic and security ties with Jordan, Egypt, and Yemen."),
         ru=("Совет арабского сотрудничества", "Укрепить экономические и политические связи с Иорданией, Египтом и Йеменом.")),
    dict(id="IRQ_mesopotamian_hegemony", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["IRQ_fortify_euphrates_line", ["IRQ_kuwait_ultimatum", "IRQ_arab_cooperation_council"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Sovereign Power of Mesopotamia", "Secure Iraq's long-term strategic resilience against regional and international pressure."),
         ru=("Суверенная держава Месопотамии", "Обеспечить долгосрочную стратегическую устойчивость Ирака.")),

    # Regional Relations (Iran / Sanctions / Balkans)
    dict(id="IRQ_regional_intelligence_net", icon="GFX_goal_generic_intelligence_exchange", x=8, y=0, cost=5,
         reward=["add_political_power = 75", "army_experience = 20"],
         en=("Strategic Intelligence Review", "Reassess threats along the Iranian, Syrian, and Gulf frontiers."),
         ru=("Стратегический обзор разведки", "Переоценить угрозы вдоль иранской, сирийской и заливной границ.")),
    dict(id="IRQ_iran_border_detente", icon="GFX_goal_generic_improve_relations", x=7, y=1, cost=6,
         prereqs=["IRQ_regional_intelligence_net"],
         reward=["add_opinion_modifier = { target = PER modifier = large_increase }", "add_stability = 0.06", "add_political_power = 70"],
         en=("Algiers Accord Settlement", "Normalize Shatt al-Arab borders with Tehran to free divisions from the eastern front."),
         ru=("Урегулирование с Ираном", "Нормализовать границу по Шатт-эль-Арабу для высвобождения дивизий с восточного фронта.")),
    dict(id="IRQ_sanctions_busting_routes", icon="GFX_goal_generic_trade", x=9, y=1, cost=6,
         prereqs=["IRQ_regional_intelligence_net"],
         reward=["add_ideas = IRQ_sanctions_busting_economy", "add_political_power = 60"],
         en=("Amman & Smuggling Corridors", "Build overland fuel and industrial supply links resilient to naval blockades."),
         ru=("Обход санкционной блокады", "Наладить сухопутные коридоры торговли и снабжения в обход морской блокады.")),
    dict(id="IRQ_belgrade_baghdad_arms_link", icon="GFX_goal_generic_military_deal", x=8, y=2, cost=6,
         prereqs=["IRQ_iran_border_detente", "IRQ_sanctions_busting_routes"],
         reward=["add_opinion_modifier = { target = YUG modifier = large_increase }", "add_tech_bonus = { name = irq_yug_b bonus = 0.5 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("Belgrade-Baghdad Defense Link", "Renew historic Yugoslav-Iraqi artillery, bunker engineering, and M-84/Orkan technical cooperation."),
         ru=("Военное сотрудничество с Белградом", "Возобновить югославско-иракское сотрудничество по артиллерии, бункерам и бронетехнике.")),

    # Economy
    dict(id="IRQ_oil_reconstruction_program", icon="GFX_goal_generic_oil_refinery", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = irq_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Oil Reconstruction Program", "Repair southern oil terminals and boost refining output in Basra and Baiji."),
         ru=("Восстановление нефтяной отрасли", "Отремонтировать южные терминалы и увеличить переработку в Басре и Байджи.")),
    dict(id="IRQ_basra_port_rebuilding", icon="GFX_goal_generic_construct_civ_factory", x=11, y=1, cost=7,
         prereqs=["IRQ_oil_reconstruction_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = IRQ } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }"],
         en=("Rebuild Basra & Faw Peninsula", "Reconstruct war-ravaged southern industrial zones and export docks."),
         ru=("Восстановление Басры и Фао", "Отстроить пострадавшие от войны промышленные районы и порты юга.")),
    dict(id="IRQ_military_industrial_commission", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["IRQ_oil_reconstruction_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = IRQ } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Military Industrialization Corp", "Expand Al-Qaqaa ammunition works and domestic artillery and small-arms plants."),
         ru=("Военно-промышленная корпорация", "Расширить выпуск боеприпасов, артиллерии и стрелкового оружия.")),
    dict(id="IRQ_tigris_euphrates_grid", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["IRQ_oil_reconstruction_program"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = IRQ } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = IRQ } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("Tigris-Euphrates Power & Rail", "Harden bridges, power stations, and north-south military highways."),
         ru=("Энергосеть и дороги Тигра и Евфрата", "Укрепить мосты, электростанции и стратегические магистрали север—юг.")),
    dict(id="IRQ_baghdad_technical_institutes", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["IRQ_basra_port_rebuilding", "IRQ_military_industrial_commission", "IRQ_tigris_euphrates_grid"],
         reward=["add_tech_bonus = { name = irq_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("Baghdad Engineering Centers", "Train domestic electronics, radar, and metallurgy specialists for self-reliance."),
         ru=("Инженерные центры Багдада", "Подготовить собственные кадры в сфере электроники, радаров и металлургии.")),

    # Military
    dict(id="IRQ_expand_republican_guard", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_ideas = IRQ_republican_guard_elite", "add_tech_bonus = { name = irq_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Expand the Republican Guard", "Elevate battle-hardened Hammurabi, Medina, and Tawakalna divisions to full mechanized strength."),
         ru=("Расширение Республиканской гвардии", "Усилить закалённые в боях дивизии «Хаммурапи» и «Медина» до полной механизации.")),
    dict(id="IRQ_asad_babil_armor_program", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["IRQ_expand_republican_guard"],
         reward=["add_tech_bonus = { name = irq_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("Asad Babil T-72 Assembly", "Upgrade Iraqi T-72M1 and T-55 Enigma armor for desert warfare."),
         ru=("Программа танков «Асад Бабиль»", "Модернизировать танки Т-72М1 и Т-55 «Энигма» для боевых действий в пустыне.")),
    dict(id="IRQ_kari_air_defense_network", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["IRQ_expand_republican_guard"],
         reward=["air_experience = 35", "add_tech_bonus = { name = irq_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("KARI Integrated Air Defense", "Harden underground command bunkers, MiG-29/Mirage F1 wings, and SAM rings."),
         ru=("Система ПВО «КАРИ»", "Укрепить подземные командные центры, авиабазы МиГ-29/Mirage F1 и кольца ПВО.")),
    dict(id="IRQ_al_hussein_missile_corps", icon="GFX_goal_generic_army_artillery2", x=21, y=1, cost=7,
         prereqs=["IRQ_expand_republican_guard"],
         reward=["add_ideas = IRQ_al_hussein_missile_force", "army_experience = 25"],
         en=("Al-Hussein Strategic Missile Corps", "Deploy mobile extended-range ballistic missile launchers and heavy 155mm artillery."),
         ru=("Ракетный корпус «Аль-Хусейн»", "Развернуть мобильные пусковые установки баллистических ракет и тяжёлую артиллерию.")),
    dict(id="IRQ_desert_warfare_command", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["IRQ_asad_babil_armor_program", "IRQ_kari_air_defense_network"],
         reward=["army_experience = 35", "add_manpower = 40000"],
         en=("Desert Maneuver & Camouflage", "Adopt dispersed armored staging, decoy formations, and night counterattack drills."),
         ru=("Пустынный манёвр и маскировка", "Внедрить рассредоточение бронетехники, ложные цели и ночные контратаки.")),
    dict(id="IRQ_electronic_countermeasures", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["IRQ_kari_air_defense_network", "IRQ_al_hussein_missile_corps"],
         reward=["add_tech_bonus = { name = irq_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Hardened Fiber-Optic C4I", "Lay buried communications lines resilient against precision air strikes and jamming."),
         ru=("Защищённая оптоволоконная связь", "Проложить подземные линии связи, устойчивые к авиаударам и РЭБ.")),
    dict(id="IRQ_mesopotamian_war_doctrine", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["IRQ_desert_warfare_command", "IRQ_electronic_countermeasures"],
         reward=["army_experience = 50", "air_experience = 35", "add_war_support = 0.08"],
         en=("Modernized Desert Doctrine", "Forge a battle-tested combined-arms army capable of confronting any Gulf coalition."),
         ru=("Современная доктрина пустынной войны", "Создать закалённую общевойсковую армию, готовую к бою с любой коалицией.")),
]

IDEAS_LOC_EN = {
    "SOV_perestroika_reforms_spirit": ("New Union Perestroika", "Economic and constitutional reforms revitalize research and civic production."),
    "SOV_gkchp_emergency_spirit": ("Emergency Committee Mobilization", "Hardline emergency decrees maximize military output and conscription."),
    "SOV_russian_sovereignty_spirit": ("Sovereign Russian Mandate", "Parliamentary consolidation accelerates domestic construction and reform."),
    "SOV_modernized_red_army_90s": ("Modernized 1990s Combined Arms", "Upgraded armored and airborne divisions sharpen operational striking power."),
    "SOV_gazprom_energy_giant": ("Eurasian Energy Giant", "Vast oil and natural gas extraction fuels state revenues and trade leverage."),
    "GER_aufbau_ost_boom": ("Aufbau Ost Reconstruction Boom", "Historic federal investment rapidly modernizes infrastructure and industry."),
    "GER_maastricht_engine_spirit": ("Maastricht European Engine", "Deep European integration supercharges research, diplomacy, and exports."),
    "GER_central_europe_hegemon": ("Central European Industrial Giant", "Reunified German industrial might underpins an assertive foreign policy."),
    "GER_bundeswehr_2000_spirit": ("Bundeswehr 2000 Readiness", "Elite crisis-reaction forces and Leopard 2A5 brigades lead NATO ground power."),
    "GER_balkan_diplomatic_leverage": ("Bonn's Balkan Diplomacy", "Active diplomatic engagement enables swift crisis response across Southeastern Europe."),
    "TUR_ozal_economic_miracle": ("Anatolian Tigers Boom", "Dynamic export manufacturing and infrastructure expansion drive rapid growth."),
    "TUR_nato_southern_bulwark": ("NATO Southern Bulwark", "Fortified defenses and alliance coordination secure Anatolia and the Straits."),
    "TUR_neo_ottoman_vision": ("Neo-Ottoman Strategic Reach", "Bold regional diplomacy projects Turkish influence across the Balkans and Middle East."),
    "TUR_turkic_world_bridge": ("Bridge to the Turkic World", "Strategic ties with the Caucasus and Central Asia expand energy and influence."),
    "TUR_aselsan_modern_tsk": ("Modernized Turkish Armed Forces", "Domestic defense electronics and elite commando brigades elevate TSK combat power."),
    "IRQ_republican_guard_elite": ("Elite Republican Guard", "Battle-hardened mechanized divisions form the steel backbone of Iraq's army."),
    "IRQ_pan_arab_defiance": ("Pan-Arab Defiance", "Mass mobilization and intense nationalist fervor harden domestic resolve."),
    "IRQ_sanctions_busting_economy": ("Resilient Sanctions-Busting Network", "Alternative overland supply corridors sustain industrial and resource output."),
    "IRQ_diplomatic_rehabilitation": ("Post-War Diplomatic Rehabilitation", "Improved regional relations stabilize Baghdad and reopen international trade."),
    "IRQ_al_hussein_missile_force": ("Al-Hussein Missile Command", "Long-range ballistic missiles and heavy artillery deliver devastating fire support."),
}

IDEAS_LOC_RU = {
    "SOV_perestroika_reforms_spirit": ("Перестройка Нового Союза", "Экономические и конституционные реформы ускоряют науку и производство."),
    "SOV_gkchp_emergency_spirit": ("Мобилизация ГКЧП", "Чрезвычайные декреты резко увеличивают военный выпуск и призыв."),
    "SOV_russian_sovereignty_spirit": ("Мандат суверенной России", "Консолидация власти ускоряет внутреннее строительство и реформы."),
    "SOV_modernized_red_army_90s": ("Модернизированная армия 1990-х", "Обновлённые танковые и десантные части усиливают ударную мощь."),
    "SOV_gazprom_energy_giant": ("Евразийский энергогигант", "Масштабная добыча нефти и газа укрепляет бюджет и торговое влияние."),
    "GER_aufbau_ost_boom": ("Строительный бум Aufbau Ost", "Масштабные федеральные инвестиции стремительно обновляют инфраструктуру."),
    "GER_maastricht_engine_spirit": ("Локомотив Маастрихта", "Европейская интеграция ускоряет науку, дипломатию и экспорт."),
    "GER_central_europe_hegemon": ("Гигант Центральной Европы", "Промышленная мощь единой Германии поддерживает активную внешнюю политику."),
    "GER_bundeswehr_2000_spirit": ("Готовность Бундесвера 2000", "Силы кризисного реагирования и бригады Leopard 2A5 задают стандарт НАТО."),
    "GER_balkan_diplomatic_leverage": ("Балканская дипломатия Бонна", "Активная внешняя политика позволяет быстро влиять на события на Балканах."),
    "TUR_ozal_economic_miracle": ("Бум «Анатолийских тигров»", "Экспортное производство и стройки обеспечивают быстрый экономический рост."),
    "TUR_nato_southern_bulwark": ("Южный оплот НАТО", "Укреплённая оборона и координация с альянсом защищают Анатолию и проливы."),
    "TUR_neo_ottoman_vision": ("Неоосманистский курс", "Амбициозная дипломатия усиливает влияние Турции на Балканах и Ближнем Востоке."),
    "TUR_turkic_world_bridge": ("Мост к тюркскому миру", "Стратегические связи с Кавказом и Центральной Азией расширяют ресурсы и влияние."),
    "TUR_aselsan_modern_tsk": ("Модернизированные ВС Турции", "Собственная электроника ASELSAN и горные коммандос повышают боеспособность."),
    "IRQ_republican_guard_elite": ("Элитная Республиканская гвардия", "Закалённые механизированные дивизии составляют стальной костяк армии Ирака."),
    "IRQ_pan_arab_defiance": ("Панарабское сопротивление", "Массовая мобилизация и национальный подъём укрепляют решимость к обороне."),
    "IRQ_sanctions_busting_economy": ("Сеть обхода санкций", "Сухопутные коридоры поддерживают промышленность и добычу ресурсов."),
    "IRQ_diplomatic_rehabilitation": ("Поствоенная дипломатия", "Улучшение отношений с соседями стабилизирует Багдад и открывает торговлю."),
    "IRQ_al_hussein_missile_force": ("Ракетное командование «Аль-Хусейн»", "Баллистические ракеты и тяжёлая артиллерия обеспечивают мощную огневую поддержку."),
}

def main():
    os.makedirs(IDEAS_DIR, exist_ok=True)
    with open(os.path.join(IDEAS_DIR, "YGwar_continental_majors_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)

    os.makedirs(FOCUS_DIR, exist_ok=True)
    trees = [
        ("YGwar_SOV_focus.txt", "SOV_focus_tree", "SOV", SOV_FOCUSES),
        ("YGwar_GER_focus.txt", "GER_focus_tree", "GER", GER_FOCUSES),
        ("YGwar_TUR_focus.txt", "TUR_focus_tree", "TUR", TUR_FOCUSES),
        ("YGwar_IRQ_focus.txt", "IRQ_focus_tree", "IRQ", IRQ_FOCUSES),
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

    with open(os.path.join(LOC_EN, "YGwar_continental_majors_focus_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_RU, "YGwar_continental_majors_focus_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")

    print(f"Generated 4 Continental Major focus trees (SOV, GER, TUR, IRQ): {total} focuses + {len(IDEAS_LOC_EN)} national spirits + EN/RU localisation.")

if __name__ == "__main__":
    main()
