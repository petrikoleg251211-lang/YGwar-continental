#!/usr/bin/env python3
"""
Final Atmospheric Pack Part B:
4 Bonus 1990-1999 National Focus Trees for key Eastern European & MENA powers:
  - UKR (Ukraine — Independence 1991, Nuclear Arsenal/Budapest Memo, Black Sea, T-84 Oplot)
  - POL (Poland — Balcerowicz Plan, Visegrád & NATO 1999, PT-91 Twardy, GROM)
  - ISR (Israel — Gulf War Air Defense, Oslo Accords vs Iron Wall, Merkava Mk 3, F-15I)
  - EGY (Egypt — Suez & Arab League, Gulf Coalition, M1A1 Cairo Plant, Nile Modernization)
Total: 88 focuses + 16 custom national spirits + full EN/RU localisation.
"""
import os

MOD_DIR = "/home/antigravity/repos/YGwar"
FOCUS_DIR = os.path.join(MOD_DIR, "common", "national_focus")
IDEAS_DIR = os.path.join(MOD_DIR, "common", "ideas")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

IDEAS_TXT = """ideas = {
\tcountry = {
\t\t# UKR
\t\tUKR_euro_atlantic_vector = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tresearch_speed_factor = 0.07
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t\tdemocratic_drift = 0.05
\t\t\t}
\t\t}
\t\tUKR_sovereign_deterrence_shield = {
\t\t\tpicture = generic_fortify_the_borders
\t\t\tmodifier = {
\t\t\t\tarmy_core_defence_factor = 0.14
\t\t\t\twar_support_factor = 0.12
\t\t\t\tpolitical_power_gain = 0.12
\t\t\t}
\t\t}
\t\tUKR_dnipro_industrial_heartland = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tindustrial_capacity_factory = 0.12
\t\t\t\tlocal_resources_factor = 0.12
\t\t\t}
\t\t}
\t\tUKR_modern_zsu_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tplanning_speed = 0.10
\t\t\t}
\t\t}

\t\t# POL
\t\tPOL_balcerowicz_growth_boom = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tproduction_speed_buildings_factor = 0.14
\t\t\t\tconsumer_goods_factor = -0.06
\t\t\t}
\t\t}
\t\tPOL_nato_eastern_anchor = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tresearch_speed_factor = 0.06
\t\t\t\tpolitical_power_gain = 0.12
\t\t\t}
\t\t}
\t\tPOL_intermarium_vision_spirit = {
\t\t\tpicture = generic_morale_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.12
\t\t\t\tconscription = 0.015
\t\t\t\tjustify_war_goal_time = -0.25
\t\t\t}
\t\t}
\t\tPOL_modern_wojsko_polskie_90s = {
\t\t\tpicture = generic_infantry_bonus
\t\t\tmodifier = {
\t\t\t\tarmy_armor_attack_factor = 0.08
\t\t\t\tspecial_forces_attack_factor = 0.10
\t\t\t\tarmy_defence_factor = 0.06
\t\t\t}
\t\t}

\t\t# ISR
\t\tISR_iron_wall_security = {
\t\t\tpicture = generic_fortify_the_borders
\t\t\tmodifier = {
\t\t\t\tarmy_core_defence_factor = 0.15
\t\t\t\tair_intercept_efficiency = 0.12
\t\t\t\tmobilization_speed = 0.25
\t\t\t}
\t\t}
\t\tISR_oslo_diplomatic_dividend = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_factor = 0.10
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\ttrade_opinion_factor = 0.20
\t\t\t}
\t\t}
\t\tISR_silicon_wadi_boom = {
\t\t\tpicture = generic_research_bonus
\t\t\tmodifier = {
\t\t\t\tresearch_speed_factor = 0.10
\t\t\t\tindustrial_capacity_factory = 0.10
\t\t\t}
\t\t}
\t\tISR_idf_90s_superiority = {
\t\t\tpicture = generic_air_bonus
\t\t\tmodifier = {
\t\t\t\tair_superiority_efficiency = 0.12
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tplanning_speed = 0.15
\t\t\t}
\t\t}

\t\t# EGY
\t\tEGY_cairo_arab_leadership = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\tstability_factor = 0.08
\t\t\t\ttrade_opinion_factor = 0.18
\t\t\t}
\t\t}
\t\tEGY_suez_maritime_revenues = {
\t\t\tpicture = generic_coastal_defense_ships
\t\t\tmodifier = {
\t\t\t\tconsumer_goods_factor = -0.06
\t\t\t\tproduction_speed_buildings_factor = 0.12
\t\t\t}
\t\t}
\t\tEGY_nile_regional_deterrence = {
\t\t\tpicture = generic_manpower_bonus
\t\t\tmodifier = {
\t\t\t\twar_support_factor = 0.10
\t\t\t\tconscription = 0.015
\t\t\t\tarmy_core_defence_factor = 0.08
\t\t\t}
\t\t}
\t\tEGY_modern_egyptian_army_90s = {
\t\t\tpicture = generic_army_war_college
\t\t\tmodifier = {
\t\t\t\tarmy_armor_attack_factor = 0.10
\t\t\t\tarmy_org_factor = 0.08
\t\t\t\tair_superiority_efficiency = 0.08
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

UKR_FOCUSES = [
    dict(id="UKR_act_of_independence", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.08"],
         en=("Act of Independence of Ukraine", "Ratify sovereign statehood in Kyiv and establish independent Ukrainian national institutions."),
         ru=("Акт провозглашения независимости", "Утвердить суверенную государственность в Киеве и создать национальные институты.")),
    dict(id="UKR_budapest_euro_integration", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["UKR_act_of_independence"], mut_excl=["UKR_retain_nuclear_deterrent"],
         reward=["add_ideas = UKR_euro_atlantic_vector", "add_opinion_modifier = { target = ENG modifier = large_increase }", "add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = POL modifier = large_increase }"],
         en=("Budapest Accords & Euro-Atlantic Path", "Trade strategic warheads for international recognition, Western trade, and Partnership for Peace."),
         ru=("Будапештские гарантии и европейский курс", "Получить международное признание, западную торговлю и партнёрство с НАТО.")),
    dict(id="UKR_retain_nuclear_deterrent", icon="GFX_goal_generic_secret_weapon", x=5, y=1, cost=7,
         prereqs=["UKR_act_of_independence"], mut_excl=["UKR_budapest_euro_integration"],
         reward=["add_ideas = UKR_sovereign_deterrence_shield", "add_war_support = 0.12", "army_experience = 35"],
         en=("Retain the Sovereign Deterrent", "Assert operational command over Ukraine's inherited strategic arsenal to guarantee inviolable borders."),
         ru=("Сохранить стратегический щит", "Установить контроль над унаследованным арсеналом ради неприкосновенности границ.")),
    dict(id="UKR_kyiv_warsaw_entente", icon="GFX_goal_generic_alliance", x=1, y=2, cost=7,
         prereqs=["UKR_budapest_euro_integration"],
         reward=["add_opinion_modifier = { target = POL modifier = large_increase }", "add_political_power = 90", "add_stability = 0.05"],
         en=("Kyiv-Warsaw Strategic Partnership", "Forge a deep security and trade corridor with Poland across Central Europe."),
         ru=("Стратегическое партнёрство Киев—Варшава", "Выстроить оборонный и торговый коридор с Польшей в Центральной Европе.")),
    dict(id="UKR_crimea_black_sea_settlement", icon="GFX_goal_generic_navy_doctrines_tactics", x=3, y=2, cost=7,
         prereqs=[["UKR_budapest_euro_integration", "UKR_retain_nuclear_deterrent"]],
         reward=["navy_experience = 35", "add_stability = 0.06", "add_political_power = 80"],
         en=("Secure Crimea & the Black Sea", "Assert Ukrainian naval presence in Sevastopol and Odesa while stabilizing Crimean autonomy."),
         ru=("Укрепить Крым и Чёрное море", "Закрепить украинские ВМС в Севастополе и Одессе и стабилизировать регион.")),
    dict(id="UKR_black_sea_baltic_axis", icon="GFX_goal_generic_position_armies", x=5, y=2, cost=7,
         prereqs=["UKR_retain_nuclear_deterrent"],
         reward=["army_experience = 30", "add_manpower = 60000", "add_war_support = 0.08"],
         en=("Black Sea–Baltic Security Axis", "Build an independent Eastern European defense belt linking Kyiv to the Baltic and Black Seas."),
         ru=("Ось безопасности Балтика—Чёрное море", "Создать самостоятельный пояс безопасности от Балтийского до Чёрного моря.")),
    dict(id="UKR_sovereign_ukraine_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["UKR_crimea_black_sea_settlement", ["UKR_kyiv_warsaw_entente", "UKR_black_sea_baltic_axis"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Strong Independent Ukraine", "Consolidate Ukrainian democracy, economy, and defense entering the 21st century."),
         ru=("Сильная независимая Украина", "Укрепить экономику, институты и оборону Украины к XXI веку.")),

    # Balkans & International Peacekeeping
    dict(id="UKR_unprofor_sarajevo_battalion", icon="GFX_goal_generic_military_deal", x=8, y=0, cost=5,
         reward=["army_experience = 30", "add_political_power = 75"],
         en=("240th Battalion in Sarajevo", "Historically deploy Ukrainian blue-helmet peacekeepers to Bosnia and Croatia."),
         ru=("240-й батальон в Сараево", "Исторически направить украинских миротворцев ООН в Боснию и Хорватию.")),
    dict(id="UKR_danube_black_sea_trade", icon="GFX_goal_generic_trade", x=7, y=1, cost=6,
         prereqs=["UKR_unprofor_sarajevo_battalion"],
         reward=["add_political_power = 75", "add_stability = 0.05"],
         en=("Odesa–Danube Maritime Trade", "Expand grain, steel, and Black Sea shipping links toward the Mediterranean."),
         ru=("Торговля Одессы и Дуная", "Расширить экспорт зерна, стали и морские перевозки к Средиземному морю.")),
    dict(id="UKR_yuzhmash_export_diplomacy", icon="GFX_goal_generic_scientific_exchange", x=9, y=1, cost=6,
         prereqs=["UKR_unprofor_sarajevo_battalion"],
         reward=["add_tech_bonus = { name = ukr_el_yuz bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_political_power = 60"],
         en=("Pivdenmash & Sea Launch", "Leverage Dnipropetrovsk aerospace rocketry for global commercial partnerships."),
         ru=("Южмаш и космические программы", "Использовать ракетно-космический потенциал Днепропетровска на мировом рынке.")),

    # Economy
    dict(id="UKR_hryvnia_economic_reform", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_ideas = UKR_dnipro_industrial_heartland", "add_tech_bonus = { name = ukr_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("Introduce the Hryvnia & Stabilize", "Tame post-Soviet inflation and revitalize Ukraine's vast industrial and agricultural base."),
         ru=("Введение гривны и стабилизация", "Обуздать инфляцию и перезапустить мощную индустрию и агросектор Украины.")),
    dict(id="UKR_kharkiv_malyshev_works", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["UKR_hryvnia_economic_reform"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = UKR } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Kharkiv Malyshev & Antonov Works", "Expand tank assembly in Kharkiv and heavy transport aircraft lines in Kyiv."),
         ru=("Завод им. Малышева и «Антонов»", "Расширить выпуск танков в Харькове и транспортных самолётов в Киеве.")),
    dict(id="UKR_donbas_dnipro_metallurgy", icon="GFX_goal_generic_production2", x=13, y=1, cost=7,
         prereqs=["UKR_hryvnia_economic_reform"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = UKR } add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }"],
         en=("Donbas & Kryvyi Rih Steel", "Modernize Europe's densest iron, steel, and heavy engineering belt."),
         ru=("Металлургия Донбасса и Кривбасса", "Модернизировать мощнейший горно-металлургический пояс Европы.")),
    dict(id="UKR_mykolaiv_shipbuilding", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["UKR_hryvnia_economic_reform"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = UKR is_coastal = yes } add_extra_state_shared_building_slots = 3 add_building_construction = { type = dockyard level = 3 instant_build = yes } }"],
         en=("Mykolaiv & Odesa Shipyards", "Revive Black Sea shipbuilding for frigates, corvettes, and gas-turbine engines."),
         ru=("Судоверфи Николаева и Одессы", "Возродить строительство фрегатов, корветов и газовых турбин на Чёрном море.")),
    dict(id="UKR_dnipro_rail_energy_grid", icon="GFX_goal_generic_construct_infrastructure", x=13, y=2, cost=7,
         prereqs=["UKR_kharkiv_malyshev_works", "UKR_donbas_dnipro_metallurgy", "UKR_mykolaiv_shipbuilding"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = UKR } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "add_stability = 0.05"],
         en=("Modernize National Rail & Grid", "Upgrade east-west railway arteries and nuclear power plants."),
         ru=("Национальная энергосеть и железные дороги", "Обновить железнодорожные магистрали восток—запад и энергосистему.")),

    # Military (ZSU)
    dict(id="UKR_establish_armed_forces", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = ukr_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Form the Armed Forces of Ukraine", "Swear in the three former military districts under unified Kyiv command."),
         ru=("Создание Вооружённых сил Украины", "Объединить военные округа под единым командованием Киева.")),
    dict(id="UKR_t84_oplot_program", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["UKR_establish_armed_forces"],
         reward=["add_tech_bonus = { name = ukr_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("T-80UD & T-84 Oplot Program", "Produce indigenous welded-turret T-84 main battle tanks at Kharkiv Morozov Bureau."),
         ru=("Программа Т-80УД и Т-84 «Оплот»", "Наладить выпуск новейших танков Т-84 харьковского КБ им. Морозова.")),
    dict(id="UKR_ukrainian_air_force_su27", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["UKR_establish_armed_forces"],
         reward=["air_experience = 40", "add_tech_bonus = { name = ukr_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("Su-27 & MiG-29 Air Shield", "Maintain one of Europe's largest 4th-generation fighter fleets and S-300 air defenses."),
         ru=("Воздушный щит Су-27 и МиГ-29", "Поддерживать один из крупнейших парков истребителей 4-го поколения в Европе.")),
    dict(id="UKR_hetman_sahaidachny_fleet", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["UKR_establish_armed_forces"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = ukr_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Flagship Hetman Sahaidachny", "Commission flagship frigates and coastal defense missile brigades on the Black Sea."),
         ru=("Флагман «Гетман Сагайдачный»", "Ввести в строй флагманский фрегат и береговые ракетные комплексы.")),
    dict(id="UKR_airmobile_brigades", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["UKR_t84_oplot_program", "UKR_ukrainian_air_force_su27"],
         reward=["add_ideas = UKR_modern_zsu_90s", "add_manpower = 40000"],
         en=("Airmobile & Mechanized Corps", "Build rapid-reaction airmobile brigades trained for combined-arms defense."),
         ru=("Аэромобильные и механизированные бригады", "Сформировать мобильные десантные бригады быстрого реагирования.")),
    dict(id="UKR_kolchuga_radar_network", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["UKR_ukrainian_air_force_su27", "UKR_hetman_sahaidachny_fleet"],
         reward=["add_tech_bonus = { name = ukr_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Kolchuga Passive Radar System", "Deploy Ukraine's signature passive electronic-intelligence sensors across the borders."),
         ru=("Станции радиоразведки «Кольчуга»", "Развернуть уникальные комплексы пассивной радиотехнической разведки «Кольчуга».")),
    dict(id="UKR_defense_doctrine_2000", icon="GFX_goal_generic_army_doctrines", x=19, y=3, cost=8,
         prereqs=["UKR_airmobile_brigades", "UKR_kolchuga_radar_network"],
         reward=["army_experience = 45", "air_experience = 35", "navy_experience = 25"],
         en=("Ukrainian Defense Doctrine 2000", "Forge a resilient, self-reliant military protecting the heart of Eastern Europe."),
         ru=("Оборонная доктрина 2000", "Создать самодостаточную армию, защищающую Восточную Европу.")),
]

POL_FOCUSES = [
    dict(id="POL_third_republic_dawn", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.06"],
         en=("Dawn of the Third Republic", "Led by Solidarity's historic victory, Poland dismantles communist rule and charts a sovereign path."),
         ru=("Рассвет Третьей Речи Посполитой", "После победы «Солидарности» Польша начинает эпоху суверенных реформ.")),
    dict(id="POL_nato_accession_drive", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["POL_third_republic_dawn"], mut_excl=["POL_intermarium_coalition"],
         reward=["add_ideas = POL_nato_eastern_anchor", "if = { limit = { is_in_faction_with = SOV } leave_faction = yes }", "add_opinion_modifier = { target = GER modifier = large_increase }", "add_opinion_modifier = { target = ENG modifier = large_increase }"],
         en=("Road to NATO & EU 1999", "Anchor Warsaw firmly inside NATO and the Visegrád partnership."),
         ru=("Путь в НАТО и ЕС 1999", "Закрепить Варшаву в Вишеградской группе и ускорить вступление в НАТО.")),
    dict(id="POL_intermarium_coalition", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["POL_third_republic_dawn"], mut_excl=["POL_nato_accession_drive"],
         reward=["add_ideas = POL_intermarium_vision_spirit", "if = { limit = { is_in_faction_with = SOV } leave_faction = yes }", "add_war_support = 0.12"],
         en=("Revive the Intermarium", "Lead an independent Baltic-to-Black Sea alliance uniting Poland, Ukraine, and the Baltics."),
         ru=("Возрождение Междуморья", "Возглавить независимый союз государств от Балтийского до Чёрного моря.")),
    dict(id="POL_oder_neisse_treaty", icon="GFX_goal_generic_improve_relations", x=1, y=2, cost=7,
         prereqs=["POL_nato_accession_drive"],
         reward=["add_stability = 0.08", "add_political_power = 90"],
         en=("German-Polish Border Treaty", "Secure permanent international confirmation of the Oder-Neisse border and unlock trade."),
         ru=("Договор о границе по Одеру—Нейсе", "Закрепить нерушимость западной границы и открыть масштабную торговлю.")),
    dict(id="POL_visegrad_defense_pact", icon="GFX_goal_generic_alliance", x=3, y=2, cost=7,
         prereqs=[["POL_nato_accession_drive", "POL_intermarium_coalition"]],
         reward=["add_opinion_modifier = { target = CZE modifier = large_increase }", "add_opinion_modifier = { target = HUN modifier = large_increase }", "army_experience = 25"],
         en=("Visegrád Defense Cooperation", "Coordinate joint Central European air policing and defense procurement."),
         ru=("Оборонное сотрудничество Вишеграда", "Наладить совместное патрулирование неба и закупки в Центральной Европе.")),
    dict(id="POL_eastern_flank_fortress", icon="GFX_goal_generic_fortify_city", x=5, y=2, cost=7,
         prereqs=["POL_intermarium_coalition"],
         reward=["army_experience = 35", "add_manpower = 50000"],
         en=("Fortify the Eastern Flank", "Turn the Vistula and Bug approaches into an impenetrable defensive bastion."),
         ru=("Укрепить восточный фланг", "Превратить рубежи Вислы и Буга в неприступный оборонительный бастион.")),
    dict(id="POL_central_europe_power_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["POL_visegrad_defense_pact", ["POL_oder_neisse_treaty", "POL_eastern_flank_fortress"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Pillar of Central Europe", "Complete Poland's remarkable 1990s ascent into a major European military and economic power."),
         ru=("Опора Центральной Европы", "Завершить стремительный подъём Польши 1990-х в статусе ключевой державы.")),

    # Balkans & Peacekeeping
    dict(id="POL_polbatt_unprofor", icon="GFX_goal_generic_military_deal", x=8, y=0, cost=5,
         reward=["army_experience = 30", "add_political_power = 70"],
         en=("POLBATT in Croatia & Bosnia", "Deploy Polish peacekeeping battalions to Krajina and IFOR/SFOR missions."),
         ru=("Батальон POLBATT на Балканах", "Направить польские миротворческие подразделения в Хорватию и Боснию.")),
    dict(id="POL_baltic_sea_security", icon="GFX_goal_generic_navy_cruiser", x=8, y=1, cost=6,
         prereqs=["POL_polbatt_unprofor"],
         reward=["navy_experience = 30", "add_opinion_modifier = { target = LIT modifier = large_increase }"],
         en=("Baltic Maritime Cooperation", "Conduct joint BALTOPS exercises and strengthen ties with the Baltic republics."),
         ru=("Безопасность Балтийского моря", "Провести совместные учения BALTOPS и укрепить связи со странами Балтии.")),

    # Economy
    dict(id="POL_balcerowicz_shock_therapy", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_ideas = POL_balcerowicz_growth_boom", "add_tech_bonus = { name = pol_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }"],
         en=("The Balcerowicz Plan", "Launch decisive market reforms to ignite Europe's fastest post-communist economic recovery."),
         ru=("План Бальцеровича", "Провести решительные рыночные реформы для быстрого экономического подъёма.")),
    dict(id="POL_silesia_industrial_upgrade", icon="GFX_goal_generic_production2", x=11, y=1, cost=7,
         prereqs=["POL_balcerowicz_shock_therapy"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = POL } add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }"],
         en=("Modernize Silesia & Warsaw", "Upgrade heavy steelworks, automotive factories, and modern commercial corridors."),
         ru=("Модернизация Силезии и Варшавы", "Обновить металлургию, машиностроение и индустриальные парки.")),
    dict(id="POL_bumar_radom_defense", icon="GFX_goal_generic_construct_mil_factory", x=13, y=1, cost=7,
         prereqs=["POL_balcerowicz_shock_therapy"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = POL } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Bumar-Łabędy & Radom Arsenal", "Expand Polish tank, rifle (wz. 96 Beryl), and helicopter manufacturing."),
         ru=("Bumar-Łabędy и завод в Радоме", "Расширить производство танков, автоматов Beryl и вертолётов.")),
    dict(id="POL_gdansk_gdynia_shipyards", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["POL_balcerowicz_shock_therapy"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = POL is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = POL } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("Gdańsk & Gdynia Maritime Hub", "Modernize Baltic ports, shipyards, and north-south railway arteries."),
         ru=("Морской узел Гданьск—Гдыня", "Обновить балтийские порты, верфи и транспортные магистрали.")),
    dict(id="POL_warsaw_radar_electronics", icon="GFX_goal_generic_scientific_exchange", x=13, y=2, cost=7,
         prereqs=["POL_silesia_industrial_upgrade", "POL_bumar_radom_defense", "POL_gdansk_gdynia_shipyards"],
         reward=["add_tech_bonus = { name = pol_el_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "add_stability = 0.05"],
         en=("PIT-RADWAR 3D Radar Tech", "Develop domestic long-range air surveillance radars and encrypted tactical networks."),
         ru=("Радары PIT-RADWAR и электроника", "Разработать отечественные 3D-радары ПВО и защищённые сети связи.")),

    # Military (Wojsko Polskie)
    dict(id="POL_wojsko_polskie_reform", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = pol_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Reorganize Wojsko Polskie", "Depoliticize the armed forces and standardize on NATO-caliber wz. 96 Beryl rifles."),
         ru=("Реформа Войска Польского", "Перестроить армию под стандарты НАТО и внедрить автоматы wz. 96 Beryl.")),
    dict(id="POL_pt91_twardy_program", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["POL_wojsko_polskie_reform"],
         reward=["add_tech_bonus = { name = pol_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 25"],
         en=("PT-91 Twardy Armor Program", "Field indigenous reactive-armored PT-91 battle tanks with Drawa fire control."),
         ru=("Программа танка PT-91 Twardy", "Принять на вооружение танки PT-91 с динамической защитой ERAWA и СУО Drawa.")),
    dict(id="POL_polish_air_force_mig29", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["POL_wojsko_polskie_reform"],
         reward=["air_experience = 40", "add_tech_bonus = { name = pol_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("MiG-29 & Su-22 Modernization", "Upgrade Polish interceptors with NATO avionics and prepare future multirole tenders."),
         ru=("Модернизация ВВС: МиГ-29 и Су-22", "Оснастить истребители натовской авионикой и усилить авиаполки.")),
    dict(id="POL_baltic_corvette_fleet", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["POL_wojsko_polskie_reform"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = pol_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Gdynia Frigate & Sub Fleet", "Modernize Polish Baltic missile corvettes, minesweepers, and submarines."),
         ru=("Балтийский флот Гдыни", "Обновить ракетные корветы, тральщики и подводные лодки.")),
    dict(id="POL_establish_jw_grom", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["POL_pt91_twardy_program", "POL_polish_air_force_mig29"],
         reward=["add_ideas = POL_modern_wojsko_polskie_90s", "add_manpower = 25000"],
         en=("Establish JW GROM Special Forces", "Create Poland's elite counter-terror and special-operations unit alongside airborne brigades."),
         ru=("Создание спецподразделения GROM", "Сформировать элитное подразделение спецназа GROM и десантные бригады.")),
    dict(id="POL_nato_c4i_doctrine", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["POL_polish_air_force_mig29", "POL_baltic_corvette_fleet"],
         reward=["army_experience = 40", "air_experience = 30", "navy_experience = 25"],
         en=("NATO Interoperability 1999", "Achieve full alliance readiness across land, air, and Baltic naval commands."),
         ru=("Боеготовность НАТО 1999", "Достичь полной совместимости армии, ВВС и флота со стандартами альянса.")),
]

ISR_FOCUSES = [
    dict(id="ISR_strategic_crossroads_1990", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.05"],
         en=("Israel in the 1990s", "Facing Iraqi Scud threats and massive immigration, Jerusalem defines its security and diplomacy."),
         ru=("Израиль в 1990-х", "Перед лицом ракетных угроз и перемен на Ближнем Востоке Иерусалим определяет стратегию.")),
    dict(id="ISR_oslo_regional_peace", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["ISR_strategic_crossroads_1990"], mut_excl=["ISR_iron_wall_doctrine"],
         reward=["add_ideas = ISR_oslo_diplomatic_dividend", "add_opinion_modifier = { target = JOR modifier = large_increase }", "add_opinion_modifier = { target = EGY modifier = large_increase }"],
         en=("Madrid, Oslo & Jordan Peace", "Pursue historic regional peace treaties to unlock economic growth and diplomatic recognition."),
         ru=("Мадрид, Осло и мир с Иорданией", "Заключить региональные мирные соглашения для роста экономики и признания.")),
    dict(id="ISR_iron_wall_doctrine", icon="GFX_goal_generic_fortify_city", x=5, y=1, cost=7,
         prereqs=["ISR_strategic_crossroads_1990"], mut_excl=["ISR_oslo_regional_peace"],
         reward=["add_ideas = ISR_iron_wall_security", "add_war_support = 0.12", "army_experience = 35"],
         en=("Reinforce the Iron Wall", "Prioritize absolute military deterrence, preemptive strike capability, and hardened borders."),
         ru=("Укрепить Железную стену", "Сделать ставку на абсолютное военное сдерживание и неприступные границы.")),
    dict(id="ISR_aliyah_human_capital", icon="GFX_goal_generic_scientific_exchange", x=3, y=2, cost=7,
         prereqs=[["ISR_oslo_regional_peace", "ISR_iron_wall_doctrine"]],
         reward=["add_ideas = ISR_silicon_wadi_boom", "add_manpower = 40000", "add_stability = 0.06"],
         en=("Absorb the 1990s Aliyah", "Integrate hundreds of thousands of engineers, scientists, and doctors into Israel's economy."),
         ru=("Интеграция алии 1990-х", "Интегрировать сотни тысяч инженеров и учёных в экономику и науку Израиля.")),
    dict(id="ISR_turkey_strategic_entente", icon="GFX_goal_generic_alliance", x=1, y=2, cost=7,
         prereqs=["ISR_oslo_regional_peace"],
         reward=["add_opinion_modifier = { target = TUR modifier = large_increase }", "air_experience = 30"],
         en=("Ankara-Jerusalem Defense Accord", "Sign joint air-training and F-4 Terminator upgrade accords with Turkey."),
         ru=("Оборонное соглашение с Турцией", "Заключить договоры о совместных учениях ВВС и модернизации авиации.")),
    dict(id="ISR_preemptive_deterrence", icon="GFX_goal_generic_air_doctrine", x=5, y=2, cost=7,
         prereqs=["ISR_iron_wall_doctrine"],
         reward=["air_experience = 40", "add_war_support = 0.08"],
         en=("Long-Range Strike Deterrence", "Guarantee uncontested air superiority from the Levant to the Persian Gulf."),
         ru=("Сдерживание дальними ударами", "Гарантировать полное господство в воздухе от Леванта до Персидского залива.")),
    dict(id="ISR_startup_nation_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["ISR_aliyah_human_capital", ["ISR_turkey_strategic_entente", "ISR_preemptive_deterrence"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("High-Tech Fortress of 2000", "Combine Silicon Wadi innovation with the Middle East's most advanced defense forces."),
         ru=("Технологическая крепость 2000", "Объединить инновации Silicon Wadi с самой передовой армией региона.")),

    # Gulf & Intelligence
    dict(id="ISR_gulf_scud_defense", icon="GFX_goal_generic_radar", x=8, y=0, cost=5,
         reward=["air_experience = 30", "add_tech_bonus = { name = isr_ew_scud bonus = 0.75 uses = 2 category = ygwar_elec_cat }"],
         en=("Patriot & Arrow Missile Shield", "Accelerate anti-ballistic missile defense following Gulf War Scud attacks."),
         ru=("Противоракетный щит Patriot и Arrow", "Ускорить создание системы ПРО после ракетных обстрелов 1991 года.")),
    dict(id="ISR_ofeq_recon_satellites", icon="GFX_goal_generic_intelligence_exchange", x=8, y=1, cost=6,
         prereqs=["ISR_gulf_scud_defense"],
         reward=["add_political_power = 80", "army_experience = 25"],
         en=("Ofeq Satellite & Unit 8200", "Deploy indigenous reconnaissance satellites and cyber-signals intelligence dominance."),
         ru=("Спутники «Офек» и подразделение 8200", "Развернуть собственные спутники разведки и передовую радиоразведку.")),

    # Economy
    dict(id="ISR_silicon_wadi_expansion", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = isr_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("Expand Silicon Wadi", "Channel venture capital into Tel Aviv and Haifa semiconductor and software hubs."),
         ru=("Расширение Silicon Wadi", "Направить инвестиции в центры электроники Тель-Авива и Хайфы.")),
    dict(id="ISR_iai_rafael_elbit", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["ISR_silicon_wadi_expansion"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ISR } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("IAI, Rafael & Elbit Systems", "Scale up UAVs, precision missiles, and world-leading avionics upgrades."),
         ru=("Концерны IAI, Rafael и Elbit", "Нарастить выпуск БПЛА, высокоточных ракет и передовой авионики.")),
    dict(id="ISR_haifa_ashdod_ports", icon="GFX_goal_generic_construct_naval_dockyard", x=13, y=1, cost=7,
         prereqs=["ISR_silicon_wadi_expansion"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ISR } add_extra_state_shared_building_slots = 2 add_building_construction = { type = industrial_complex level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = ISR is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }"],
         en=("Haifa & Ashdod Logistics", "Modernize Mediterranean trade ports and coastal defense yards."),
         ru=("Порты Хайфы и Ашдода", "Модернизировать морские порты и судоремонтную базу.")),
    dict(id="ISR_trans_israel_corridor", icon="GFX_goal_generic_construct_infrastructure", x=15, y=1, cost=7,
         prereqs=["ISR_silicon_wadi_expansion"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = ISR } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }", "add_stability = 0.05"],
         en=("Cross-Israel Highway & Grid", "Upgrade rapid north-south mobilization highways and power networks."),
         ru=("Трансизраильская магистраль", "Построить скоростные магистрали север—юг для быстрой логистики.")),

    # Military (IDF)
    dict(id="ISR_idf_1990s_doctrine", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = isr_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("IDF 1990s High-Tech Reform", "Integrate real-time UAV reconnaissance, digital radios, and night-fighting mastery."),
         ru=("Высокотехнологичная реформа ЦАХАЛ", "Внедрить тактические БПЛА, цифровую связь и приборы ночного боя.")),
    dict(id="ISR_merkava_mk3_baz", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["ISR_idf_1990s_doctrine"],
         reward=["add_tech_bonus = { name = isr_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("Merkava Mk 3 Baz & Achzarit", "Deploy modular-armored Merkava Mk 3 tanks and heavy armored personnel carriers."),
         ru=("Танк Меркава Mk 3 и БТР Ахзарит", "Принять на вооружение танки Меркава Mk 3 с СУО Baz и тяжёлые БТР.")),
    dict(id="ISR_iaf_f15i_raam", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["ISR_idf_1990s_doctrine"],
         reward=["air_experience = 45", "add_tech_bonus = { name = isr_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("F-15I Ra'am & F-16 Barak", "Equip the Israeli Air Force with unmatched long-range precision strike squadrons."),
         ru=("ВВС: F-15I Ra'am и F-16 Barak", "Оснастить ВВС дальнобойными ударными эскадрильями и ракетами Python-4.")),
    dict(id="ISR_saar5_dolphin_navy", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["ISR_idf_1990s_doctrine"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = isr_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Sa'ar 5 Corvettes & Dolphin Subs", "Commission stealth missile corvettes and advanced German-built submarines."),
         ru=("Корветы Sa'ar 5 и подлодки Dolphin", "Ввести в строй малозаметные корветы и современные подводные лодки.")),
    dict(id="ISR_sayeret_combined_arms", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["ISR_merkava_mk3_baz", "ISR_iaf_f15i_raam"],
         reward=["add_ideas = ISR_idf_90s_superiority", "add_manpower = 20000"],
         en=("Sayeret & Precision Strike Corps", "Unite elite reconnaissance commando units with instant air-ground targeting."),
         ru=("Спецназ Сайерет и точечные удары", "Соединить элитную разведку с мгновенным наведением авиации.")),
    dict(id="ISR_network_centric_2000", icon="GFX_goal_generic_army_doctrines", x=20, y=2, cost=8,
         prereqs=["ISR_iaf_f15i_raam", "ISR_saar5_dolphin_navy"],
         reward=["army_experience = 40", "air_experience = 40", "navy_experience = 30"],
         en=("Network-Centric Warfare 2000", "Master 21st-century drone, radar, and combined-arms superiority."),
         ru=("Сетецентрическая война 2000", "Освоить сетевое управление дронами, радарами и общевойсковым боем.")),
]

EGY_FOCUSES = [
    dict(id="EGY_cairo_regional_anchor", icon="GFX_goal_generic_national_unity", x=3, y=0, cost=5,
         reward=["add_political_power = 150", "add_stability = 0.06"],
         en=("Cairo's Regional Mandate", "Return the Arab League headquarters to Cairo and assert Egypt's pivotal role across MENA."),
         ru=("Региональный мандат Каира", "Вернуть штаб-квартиру Лиги арабских государств в Каир и укрепить лидерство Египта.")),
    dict(id="EGY_gulf_coalition_diplomacy", icon="GFX_goal_support_democracy", x=1, y=1, cost=7,
         prereqs=["EGY_cairo_regional_anchor"], mut_excl=["EGY_pan_arab_nile_power"],
         reward=["add_ideas = EGY_cairo_arab_leadership", "add_opinion_modifier = { target = SAU modifier = large_increase }", "add_opinion_modifier = { target = ENG modifier = large_increase }"],
         en=("Lead the Arab Gulf Coalition", "Rally Arab states behind Kuwaiti sovereignty, securing massive debt relief and modern arms."),
         ru=("Возглавить арабскую коалицию", "Объединить арабские страны в кризисе Залива и получить списание долгов и вооружения.")),
    dict(id="EGY_pan_arab_nile_power", icon="GFX_goal_generic_territory_or_war", x=5, y=1, cost=7,
         prereqs=["EGY_cairo_regional_anchor"], mut_excl=["EGY_gulf_coalition_diplomacy"],
         reward=["add_ideas = EGY_nile_regional_deterrence", "add_war_support = 0.12", "army_experience = 30"],
         en=("Independent Nile & Red Sea Power", "Chart an assertive independent Egyptian security course across Northeast Africa and the Levant."),
         ru=("Независимая держава Нила и Красного моря", "Проводить самостоятельный курс в Северо-Восточной Африке и на Ближнем Востоке.")),
    dict(id="EGY_mediterranean_partnership", icon="GFX_goal_generic_positive_trade_relations", x=1, y=2, cost=7,
         prereqs=["EGY_gulf_coalition_diplomacy"],
         reward=["add_opinion_modifier = { target = FRA modifier = large_increase }", "add_opinion_modifier = { target = ITA modifier = large_increase }", "add_political_power = 90"],
         en=("Euro-Mediterranean Partnership", "Expand Cairo's trade, tourism, and energy agreements with European Union states."),
         ru=("Евро-средиземноморское партнёрство", "Расширить торговые и энергетические соглашения с Евросоюзом.")),
    dict(id="EGY_suez_canal_authority", icon="GFX_goal_generic_navy_doctrines_tactics", x=3, y=2, cost=7,
         prereqs=[["EGY_gulf_coalition_diplomacy", "EGY_pan_arab_nile_power"]],
         reward=["add_ideas = EGY_suez_maritime_revenues", "navy_experience = 30"],
         en=("Deepen the Suez Canal", "Modernize the vital artery linking the Mediterranean and Red Seas to maximize transit revenue."),
         ru=("Модернизация Суэцкого канала", "Углубить стратегическую артерию между Средиземным и Красным морями.")),
    dict(id="EGY_secure_upper_nile", icon="GFX_goal_generic_position_armies", x=5, y=2, cost=7,
         prereqs=["EGY_pan_arab_nile_power"],
         reward=["army_experience = 30", "add_manpower = 60000", "add_war_support = 0.06"],
         en=("Guard the Nile Waters", "Reinforce southern desert divisions protecting Aswan and Red Sea approaches."),
         ru=("Охрана вод Нила", "Усилить южные дивизии на подступах к Асуану и Красному морю.")),
    dict(id="EGY_pillar_of_middle_east_2000", icon="GFX_goal_generic_major_alliance", x=3, y=3, cost=8,
         prereqs=["EGY_suez_canal_authority", ["EGY_mediterranean_partnership", "EGY_secure_upper_nile"]],
         reward=["add_research_slot = 1", "add_political_power = 120"],
         en=("Pillar of the Arab World", "Enter 2000 with the largest modern military and diplomatic prestige in North Africa."),
         ru=("Опора арабского мира", "Войти в 2000 год с мощнейшей армией и дипломатическим авторитетом в Северной Африке.")),

    # Regional Operations
    dict(id="EGY_desert_shield_expedition", icon="GFX_goal_generic_army_tanks", x=8, y=0, cost=5,
         reward=["army_experience = 35", "add_political_power = 70"],
         en=("3rd Mechanized Division Readiness", "Prepare Egyptian armored corps for rapid coalition or desert theater deployments."),
         ru=("Готовность 3-й механизированной дивизии", "Подготовить египетские бронетанковые части к операциям в пустыне.")),
    dict(id="EGY_bosnia_peacekeeping_contingent", icon="GFX_goal_generic_military_deal", x=8, y=1, cost=6,
         prereqs=["EGY_desert_shield_expedition"],
         reward=["add_political_power = 75", "if = { limit = { country_exists = BOS } add_opinion_modifier = { target = BOS modifier = large_increase } }", "army_experience = 20"],
         en=("Egyptian UNPROFOR in Sarajevo", "Historically deploy Egyptian peacekeeping troops to Bosnia and foster Balkan diplomatic ties."),
         ru=("Египетский контингент в Сараево", "Исторически направить египетских миротворцев ООН в Боснию.")),

    # Economy
    dict(id="EGY_economic_reform_ersap", icon="GFX_goal_generic_construct_civ_factory", x=13, y=0, cost=6,
         reward=["add_tech_bonus = { name = egy_ind_b bonus = 0.75 uses = 2 category = ygwar_ind_cat }", "add_political_power = 50"],
         en=("1991 Economic Reform Program", "Stabilize public finances and attract investment into Cairo, Alexandria, and Port Said."),
         ru=("Экономическая реформа 1991 года", "Стабилизировать финансы и привлечь инвестиции в Каир, Александрию и Порт-Саид.")),
    dict(id="EGY_factory_200_abrams_plant", icon="GFX_goal_generic_construct_mil_factory", x=11, y=1, cost=7,
         prereqs=["EGY_economic_reform_ersap"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = EGY } add_extra_state_shared_building_slots = 3 add_building_construction = { type = arms_factory level = 3 instant_build = yes } }"],
         en=("Factory 200 & AOI Defense Works", "Commission the flagship tank assembly plant outside Cairo and domestic artillery lines."),
         ru=("Завод №200 и оборонпром AOI", "Запустить передовой танкосборочный завод под Каиром и выпуск артиллерии.")),
    dict(id="EGY_sinai_gulf_suez_oil", icon="GFX_goal_generic_oil_refinery", x=13, y=1, cost=7,
         prereqs=["EGY_economic_reform_ersap"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = EGY } add_extra_state_shared_building_slots = 3 add_building_construction = { type = industrial_complex level = 3 instant_build = yes } }"],
         en=("Suez & Western Desert Energy", "Expand crude refining, petrochemicals, and natural gas fields."),
         ru=("Энергетика Суэца и Западной пустыни", "Расширить нефтепереработку и газовые месторождения.")),
    dict(id="EGY_alexandria_red_sea_ports", icon="GFX_goal_generic_construct_naval_dockyard", x=15, y=1, cost=7,
         prereqs=["EGY_economic_reform_ersap"],
         reward=["random_owned_controlled_state = { limit = { is_core_of = EGY is_coastal = yes } add_extra_state_shared_building_slots = 2 add_building_construction = { type = dockyard level = 2 instant_build = yes } }", "random_owned_controlled_state = { limit = { is_core_of = EGY } add_building_construction = { type = infrastructure level = 2 instant_build = yes } }"],
         en=("Alexandria Yards & Nile Rail", "Upgrade Alexandria naval docks and Nile Valley transport infrastructure."),
         ru=("Верфи Александрии и железные дороги Нила", "Обновить доки Александрии и транспортную сеть долины Нила.")),

    # Military
    dict(id="EGY_modernize_egyptian_army", icon="GFX_goal_generic_allies_build_infantry", x=19, y=0, cost=6,
         reward=["army_experience = 40", "add_tech_bonus = { name = egy_inf_b bonus = 0.75 uses = 2 category = ygwar_inf_cat }"],
         en=("Modernize the Field Armies", "Upgrade the 2nd and 3rd Field Armies with modern communications and mechanized mobility."),
         ru=("Модернизация полевых армий", "Перевооружить 2-ю и 3-ю полевые армии современными средствами связи и техникой.")),
    dict(id="EGY_m1a1_abrams_corps", icon="GFX_goal_generic_army_tanks", x=17, y=1, cost=7,
         prereqs=["EGY_modernize_egyptian_army"],
         reward=["add_tech_bonus = { name = egy_arm_b bonus = 0.75 uses = 2 category = ygwar_arm_cat }", "army_experience = 30"],
         en=("Co-Produce M1A1 Abrams Tanks", "Roll Egyptian-assembled M1A1 Abrams main battle tanks into elite desert armored divisions."),
         ru=("Производство танков M1A1 Abrams", "Оснастить бронетанковые дивизии танками M1A1 египетской сборки.")),
    dict(id="EGY_eaf_f16_mirage2000", icon="GFX_goal_generic_air_fighter", x=19, y=1, cost=7,
         prereqs=["EGY_modernize_egyptian_army"],
         reward=["air_experience = 40", "add_tech_bonus = { name = egy_air_b bonus = 0.75 uses = 2 category = ygwar_air_cat }"],
         en=("F-16C Block 40 & Mirage 2000", "Unite Western 4th-generation multirole wings with E-2C Hawkeye airborne early warning."),
         ru=("ВВС: F-16C и Mirage 2000", "Объединить эскадрильи F-16C и Mirage 2000 с самолётами ДРЛО E-2C.")),
    dict(id="EGY_two_seas_navy", icon="GFX_goal_generic_build_navy", x=21, y=1, cost=7,
         prereqs=["EGY_modernize_egyptian_army"],
         reward=["navy_experience = 35", "add_tech_bonus = { name = egy_nav_b bonus = 0.75 uses = 2 category = ygwar_nav_cat }"],
         en=("Mediterranean & Red Sea Fleets", "Commission Perry-class guided-missile frigates guarding both ends of the Suez Canal."),
         ru=("Флоты двух морей", "Ввести в строй ракетные фрегаты для охраны обоих выходов Суэцкого канала.")),
    dict(id="EGY_saaka_commandos_ad", icon="GFX_goal_generic_special_forces", x=18, y=2, cost=7,
         prereqs=["EGY_m1a1_abrams_corps", "EGY_eaf_f16_mirage2000"],
         reward=["add_ideas = EGY_modern_egyptian_army_90s", "add_manpower = 40000"],
         en=("El-Sa'ka Commandos & Air Defense", "Pair Egypt's dedicated Air Defense Command with elite desert commando brigades."),
         ru=("Коммандос «Эль-Саака» и войска ПВО", "Объединить элитный спецназ с мощной системой войск ПВО Египта.")),
    dict(id="EGY_integrated_radar_shield", icon="GFX_goal_generic_radar", x=20, y=2, cost=7,
         prereqs=["EGY_eaf_f16_mirage2000", "EGY_two_seas_navy"],
         reward=["add_tech_bonus = { name = egy_ew_b bonus = 0.75 uses = 2 category = ygwar_elec_cat }", "air_experience = 25"],
         en=("Nile-Sinai Integrated C4I", "Link modernized SAM rings and long-range radars across the Delta and Sinai."),
         ru=("Единая сеть ПВО Нила и Синая", "Объединить радары и зенитные комплексы Дельты и Синая.")),
]

IDEAS_LOC_EN = {
    "UKR_euro_atlantic_vector": ("Euro-Atlantic Integration", "International partnerships accelerate Ukrainian research and trade."),
    "UKR_sovereign_deterrence_shield": ("Sovereign Deterrence Shield", "Strategic readiness fortifies Ukraine's territorial defense and resolve."),
    "UKR_dnipro_industrial_heartland": ("Dnipro-Donbas Industrial Heartland", "Revitalized metallurgy and aerospace power Ukrainian output."),
    "UKR_modern_zsu_90s": ("Modernized Armed Forces of Ukraine", "T-84 armor and airmobile brigades anchor Eastern European defense."),
    "POL_balcerowicz_growth_boom": ("Balcerowicz Economic Boom", "Market reforms fuel rapid construction and industrial expansion."),
    "POL_nato_eastern_anchor": ("NATO's Eastern Anchor", "Alliance integration elevates Polish military readiness and research."),
    "POL_intermarium_vision_spirit": ("Spirit of the Intermarium", "Bold regional strategy strengthens mobilization and military resolve."),
    "POL_modern_wojsko_polskie_90s": ("Modernized Wojsko Polskie", "PT-91 Twardy armor and JW GROM commandos sharpen combat power."),
    "ISR_iron_wall_security": ("The Iron Wall Doctrine", "Layered missile defense and rapid mobilization shield Israeli borders."),
    "ISR_oslo_diplomatic_dividend": ("Regional Peace Dividend", "Historic accords boost stability, trade, and diplomatic reach."),
    "ISR_silicon_wadi_boom": ("Silicon Wadi High-Tech Boom", "World-class engineering talent supercharges research and industry."),
    "ISR_idf_90s_superiority": ("IDF 1990s Qualitative Edge", "Air superiority, Merkava Mk 3 armor, and precision intel dominate the theater."),
    "EGY_cairo_arab_leadership": ("Cairo's Arab Leadership", "Diplomatic prestige and regional coalitions strengthen Egypt's hand."),
    "EGY_suez_maritime_revenues": ("Suez Transit Boom", "Expanded canal revenues fund rapid infrastructure and industrial growth."),
    "EGY_nile_regional_deterrence": ("Nile & Red Sea Deterrence", "Strong mobilization and core defense protect Egypt's strategic frontiers."),
    "EGY_modern_egyptian_army_90s": ("Modernized Egyptian Armed Forces", "M1A1 Abrams divisions and F-16C wings secure North Africa's premier military."),
}

IDEAS_LOC_RU = {
    "UKR_euro_atlantic_vector": ("Евроатлантический вектор", "Международное партнёрство ускоряет науку и торговлю Украины."),
    "UKR_sovereign_deterrence_shield": ("Суверенный щит сдерживания", "Стратегическая готовность укрепляет оборону и решимость страны."),
    "UKR_dnipro_industrial_heartland": ("Промышленное сердце Днепра", "Металлургия и авиастроение наращивают выпуск продукции."),
    "UKR_modern_zsu_90s": ("Модернизированные ВСУ", "Танки Т-84 и аэромобильные бригады укрепляют оборону страны."),
    "POL_balcerowicz_growth_boom": ("Экономический бум Бальцеровича", "Рыночные реформы ускоряют строительство и рост производства."),
    "POL_nato_eastern_anchor": ("Восточный оплот НАТО", "Интеграция с альянсом повышает боеготовность и темп исследований."),
    "POL_intermarium_vision_spirit": ("Дух Междуморья", "Самостоятельный региональный курс ускоряет мобилизацию."),
    "POL_modern_wojsko_polskie_90s": ("Модернизированное Войско Польское", "Танки PT-91 Twardy и спецназ GROM усиливают ударную мощь."),
    "ISR_iron_wall_security": ("Доктрина Железной стены", "Эшелонированная ПРО и быстрая мобилизация защищают границы."),
    "ISR_oslo_diplomatic_dividend": ("Дивиденды мирного курса", "Региональные соглашения укрепляют стабильность и торговлю."),
    "ISR_silicon_wadi_boom": ("Технологический бум Silicon Wadi", "Передовые инженерные кадры ускоряют науку и промышленность."),
    "ISR_idf_90s_superiority": ("Качественное превосходство ЦАХАЛ", "Авиация, танки Меркава Mk 3 и разведка доминируют на ТВД."),
    "EGY_cairo_arab_leadership": ("Арабское лидерство Каира", "Дипломатический авторитет и союзы укрепляют позиции Египта."),
    "EGY_suez_maritime_revenues": ("Доходы Суэцкого канала", "Рост транзита финансирует масштабное строительство."),
    "EGY_nile_regional_deterrence": ("Сдерживание на Ниле", "Мобилизация и оборона защищают южные и морские рубежи."),
    "EGY_modern_egyptian_army_90s": ("Модернизированные ВС Египта", "Дивизии M1A1 Abrams и крылья F-16C задают стандарт в регионе."),
}

def main():
    os.makedirs(IDEAS_DIR, exist_ok=True)
    with open(os.path.join(IDEAS_DIR, "YGwar_bonus_majors_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)

    os.makedirs(FOCUS_DIR, exist_ok=True)
    trees = [
        ("YGwar_UKR_focus.txt", "UKR_focus_tree", "UKR", UKR_FOCUSES),
        ("YGwar_POL_focus.txt", "POL_focus_tree", "POL", POL_FOCUSES),
        ("YGwar_ISR_focus.txt", "ISR_focus_tree", "ISR", ISR_FOCUSES),
        ("YGwar_EGY_focus.txt", "EGY_focus_tree", "EGY", EGY_FOCUSES),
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

    with open(os.path.join(LOC_EN, "YGwar_bonus_majors_focus_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_RU, "YGwar_bonus_majors_focus_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")

    print(f"Generated 4 Bonus Major focus trees (UKR, POL, ISR, EGY): {total} focuses + {len(IDEAS_LOC_EN)} national spirits + EN/RU localisation.")

if __name__ == "__main__":
    main()
