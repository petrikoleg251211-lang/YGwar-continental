#!/usr/bin/env python3
"""
Mega-Pack Part B: 1990s Global Crisis, Arms Market, Balkan Intervention &
Wartime Mobilization Decisions available across continental and Balkan states.
"""
import os

MOD_DIR = "/home/antigravity/repos/YGwar"
DEC_DIR = os.path.join(MOD_DIR, "common", "decisions")
CAT_DIR = os.path.join(DEC_DIR, "categories")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

CAT_TXT = """YGwar_1990s_operations_cat = {
\ticon = decision_category_military_operation
\tpriority = 85
\tvisible = {
\t\talways = yes
\t}
}

YGwar_1990s_balkan_diplomacy_cat = {
\ticon = decision_category_generic_foreign_policy
\tpriority = 80
\tvisible = {
\t\tNOT = {
\t\t\tOR = {
\t\t\t\ttag = YUG
\t\t\t\ttag = SER
\t\t\t\ttag = CRO
\t\t\t\ttag = BOS
\t\t\t\ttag = SVN
\t\t\t\ttag = RSB
\t\t\t\ttag = RSK
\t\t\t\ttag = HRZ
\t\t\t\ttag = MNT
\t\t\t\ttag = MAC
\t\t\t\ttag = KOS
\t\t\t\ttag = VOJ
\t\t\t}
\t\t}
\t\tOR = {
\t\t\tcountry_exists = YUG
\t\t\tcountry_exists = SER
\t\t\tcountry_exists = CRO
\t\t\tcountry_exists = BOS
\t\t}
\t}
}
"""

DEC_TXT = """YGwar_1990s_operations_cat = {
\tYGwar_buy_surplus_small_arms = {
\t\ticon = generic_prepare_civil_war
\t\tcost = 40
\t\tdays_re_enable = 120
\t\tai_will_do = { factor = 2 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = {
\t\t\t\ttype = infantry_equipment
\t\t\t\tamount = 2500
\t\t\t\tproducer = ROOT
\t\t\t}
\t\t}
\t}

\tYGwar_buy_surplus_artillery = {
\t\ticon = generic_industry
\t\tcost = 55
\t\tdays_re_enable = 150
\t\tai_will_do = { factor = 1 }
\t\tcomplete_effect = {
\t\t\tadd_equipment_to_stockpile = {
\t\t\t\ttype = artillery_equipment
\t\t\t\tamount = 120
\t\t\t\tproducer = ROOT
\t\t\t}
\t\t\tadd_equipment_to_stockpile = {
\t\t\t\ttype = support_equipment
\t\t\t\tamount = 150
\t\t\t\tproducer = ROOT
\t\t\t}
\t\t}
\t}

\tYGwar_modernize_reserve_corps = {
\t\ticon = generic_army_support
\t\tcost = 60
\t\tdays_remove = 60
\t\tdays_re_enable = 240
\t\tai_will_do = { factor = 2 }
\t\tmodifier = {
\t\t\ttraining_time_army_factor = -0.15
\t\t\texperience_gain_army = 0.15
\t\t}
\t\tremove_effect = {
\t\t\tarmy_experience = 25
\t\t\tadd_manpower = 15000
\t\t}
\t}

\tYGwar_emergency_wartime_mobilization = {
\t\ticon = generic_nationalism
\t\tavailable = {
\t\t\thas_war = yes
\t\t}
\t\tvisible = {
\t\t\thas_war = yes
\t\t}
\t\tcost = 50
\t\tdays_remove = 90
\t\tdays_re_enable = 365
\t\tai_will_do = { factor = 10 }
\t\tmodifier = {
\t\t\tindustrial_capacity_factory = 0.12
\t\t\tmobilization_speed = 0.25
\t\t}
\t\tcomplete_effect = {
\t\t\tadd_war_support = 0.06
\t\t\tadd_manpower = 30000
\t\t}
\t}

\tYGwar_defense_conversion_drive = {
\t\ticon = generic_construction
\t\tavailable = {
\t\t\thas_war = no
\t\t}
\t\tcost = 75
\t\tdays_remove = 90
\t\tdays_re_enable = 360
\t\tai_will_do = { factor = 1 }
\t\tmodifier = {
\t\t\tproduction_speed_industrial_complex_factor = 0.15
\t\t\tproduction_speed_infrastructure_factor = 0.20
\t\t}
\t\tremove_effect = {
\t\t\tadd_stability = 0.03
\t\t}
\t}

\tYGwar_joint_air_defense_drills = {
\t\ticon = generic_air
\t\tcost = 45
\t\tdays_remove = 45
\t\tdays_re_enable = 210
\t\tai_will_do = { factor = 1 }
\t\tmodifier = {
\t\t\texperience_gain_air = 0.18
\t\t}
\t\tremove_effect = {
\t\t\tair_experience = 25
\t\t}
\t}
}

YGwar_1990s_balkan_diplomacy_cat = {
\tYGwar_send_aid_to_belgrade = {
\t\ticon = generic_military_deal
\t\tvisible = {
\t\t\tOR = {
\t\t\t\tcountry_exists = YUG
\t\t\t\tcountry_exists = SER
\t\t\t}
\t\t}
\t\tavailable = {
\t\t\tNOT = { has_war_with = YUG }
\t\t\tNOT = { has_war_with = SER }
\t\t}
\t\tcost = 50
\t\tdays_re_enable = 180
\t\tai_will_do = {
\t\t\tfactor = 0
\t\t\tmodifier = { add = 5 OR = { tag = SOV tag = RUS tag = GRE tag = ROM } }
\t\t}
\t\tcomplete_effect = {
\t\t\tif = {
\t\t\t\tlimit = { country_exists = SER }
\t\t\t\tSER = {
\t\t\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = ROOT }
\t\t\t\t\tadd_opinion_modifier = { target = ROOT modifier = medium_increase }
\t\t\t\t}
\t\t\t}
\t\t\telse_if = {
\t\t\t\tlimit = { country_exists = YUG }
\t\t\t\tYUG = {
\t\t\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = ROOT }
\t\t\t\t\tadd_opinion_modifier = { target = ROOT modifier = medium_increase }
\t\t\t\t}
\t\t\t}
\t\t\tadd_war_support = 0.03
\t\t}
\t}

\tYGwar_send_aid_to_zagreb = {
\t\ticon = generic_military_deal
\t\tvisible = {
\t\t\tcountry_exists = CRO
\t\t}
\t\tavailable = {
\t\t\tNOT = { has_war_with = CRO }
\t\t}
\t\tcost = 50
\t\tdays_re_enable = 180
\t\tai_will_do = {
\t\t\tfactor = 0
\t\t\tmodifier = { add = 5 OR = { tag = GER tag = AUS tag = HUN tag = ITA } }
\t\t}
\t\tcomplete_effect = {
\t\t\tCRO = {
\t\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = ROOT }
\t\t\t\tadd_opinion_modifier = { target = ROOT modifier = medium_increase }
\t\t\t}
\t\t\tadd_political_power = 20
\t\t}
\t}

\tYGwar_send_aid_to_sarajevo = {
\t\ticon = generic_military_deal
\t\tvisible = {
\t\t\tcountry_exists = BOS
\t\t}
\t\tavailable = {
\t\t\tNOT = { has_war_with = BOS }
\t\t}
\t\tcost = 50
\t\tdays_re_enable = 180
\t\tai_will_do = {
\t\t\tfactor = 0
\t\t\tmodifier = { add = 5 OR = { tag = TUR tag = PER tag = SAU tag = EGY } }
\t\t}
\t\tcomplete_effect = {
\t\t\tBOS = {
\t\t\t\tadd_equipment_to_stockpile = { type = infantry_equipment amount = 2000 producer = ROOT }
\t\t\t\tadd_opinion_modifier = { target = ROOT modifier = medium_increase }
\t\t\t}
\t\t\tadd_political_power = 20
\t\t}
\t}

\tYGwar_enforce_un_arms_embargo = {
\t\ticon = generic_political_discourse
\t\tcost = 35
\t\tdays_remove = 120
\t\tdays_re_enable = 300
\t\tai_will_do = { factor = 1 }
\t\tmodifier = {
\t\t\tpolitical_power_gain = 0.10
\t\t\tstability_weekly = 0.002
\t\t}
\t\tcomplete_effect = {
\t\t\tadd_stability = 0.03
\t\t}
\t}
}
"""

LOC_EN_YML = """l_english:
 YGwar_1990s_operations_cat:0 "1990s Military & Economic Operations"
 YGwar_1990s_operations_cat_desc:0 "Following the end of the Cold War, vast arsenals of surplus Warsaw Pact and NATO hardware flooded international markets. Use these operations to procure equipment, mobilize reserves, or restructure your economy."
 YGwar_1990s_balkan_diplomacy_cat:0 "Balkan Crisis Diplomacy"
 YGwar_1990s_balkan_diplomacy_cat_desc:0 "As Yugoslavia fractures into war, neighboring and major powers can enforce the UN arms embargo or covertly supply arms to Belgrade, Zagreb, or Sarajevo."
 YGwar_buy_surplus_small_arms:0 "Procure Surplus 1990s Small Arms"
 YGwar_buy_surplus_small_arms_desc:0 "Purchase surplus rifles, machine guns, and ammunition from post-Cold War arsenals."
 YGwar_buy_surplus_artillery:0 "Procure Surplus Artillery & Support Gear"
 YGwar_buy_surplus_artillery_desc:0 "Acquire howitzers, mortars, and tactical radios on the international arms market."
 YGwar_modernize_reserve_corps:0 "Modernize Reserve Corps"
 YGwar_modernize_reserve_corps_desc:0 "Conduct intensive combined-arms refresher drills for reserve divisions."
 YGwar_emergency_wartime_mobilization:0 "Emergency Wartime Mobilization"
 YGwar_emergency_wartime_mobilization_desc:0 "Activate emergency defense production and call up territorial reserve cohorts."
 YGwar_defense_conversion_drive:0 "Peacetime Defense Conversion"
 YGwar_defense_conversion_drive_desc:0 "Reallocate military-industrial capacity toward civilian infrastructure and industrial expansion."
 YGwar_joint_air_defense_drills:0 "Joint Air Defense & Radar Drills"
 YGwar_joint_air_defense_drills_desc:0 "Run large-scale interceptor scramble and SAM radar readiness exercises."
 YGwar_send_aid_to_belgrade:0 "Send Arms & Supplies to Belgrade"
 YGwar_send_aid_to_belgrade_desc:0 "Dispatch military hardware and fuel convoys to support Yugoslav/Serbian forces."
 YGwar_send_aid_to_zagreb:0 "Send Arms & Supplies to Zagreb"
 YGwar_send_aid_to_zagreb_desc:0 "Deliver weapons and logistical support to bolster Croatian defense forces."
 YGwar_send_aid_to_sarajevo:0 "Send Arms & Supplies to Sarajevo"
 YGwar_send_aid_to_sarajevo_desc:0 "Channel equipment and humanitarian convoys to aid Bosnian forces."
 YGwar_enforce_un_arms_embargo:0 "Enforce UN Resolution 713 Embargo"
 YGwar_enforce_un_arms_embargo_desc:0 "Commit customs inspectors and naval patrols to uphold the UN Balkan arms embargo."
"""

LOC_RU_YML = """l_russian:
 YGwar_1990s_operations_cat:0 "Военные и экономические операции 1990-х"
 YGwar_1990s_operations_cat_desc:0 "После окончания Холодной войны рынки наводнили огромные запасы вооружений ОВД и НАТО. Используйте эти решения для закупок техники, мобилизации и перестройки экономики."
 YGwar_1990s_balkan_diplomacy_cat:0 "Балканская кризисная дипломатия"
 YGwar_1990s_balkan_diplomacy_cat_desc:0 "На фоне распада Югославии державы могут соблюдать эмбарго ООН или направлять военную помощь Белграду, Загребу либо Сараево."
 YGwar_buy_surplus_small_arms:0 "Закупить излишки стрелкового оружия"
 YGwar_buy_surplus_small_arms_desc:0 "Приобрести автоматы, пулемёты и боеприпасы с постсоветских и европейских складов."
 YGwar_buy_surplus_artillery:0 "Закупить артиллерию и снаряжение"
 YGwar_buy_surplus_artillery_desc:0 "Приобрести гаубицы, миномёты и средства связи на мировом рынке вооружений."
 YGwar_modernize_reserve_corps:0 "Модернизировать резервный корпус"
 YGwar_modernize_reserve_corps_desc:0 "Провести интенсивные общевойсковые учения для частей резерва."
 YGwar_emergency_wartime_mobilization:0 "Экстренная военная мобилизация"
 YGwar_emergency_wartime_mobilization_desc:0 "Активировать военное производство и призвать территориальные резервы."
 YGwar_defense_conversion_drive:0 "Конверсия оборонного комплекса"
 YGwar_defense_conversion_drive_desc:0 "Перенаправить ресурсы на гражданское строительство и развитие инфраструктуры."
 YGwar_joint_air_defense_drills:0 "Учения ПВО и радиолокации"
 YGwar_joint_air_defense_drills_desc:0 "Провести масштабные учения истребителей-перехватчиков и расчётов ЗРК."
 YGwar_send_aid_to_belgrade:0 "Отправить помощь Белграду"
 YGwar_send_aid_to_belgrade_desc:0 "Направить вооружение и снабжение в поддержку югославских/сербских сил."
 YGwar_send_aid_to_zagreb:0 "Отправить помощь Загребу"
 YGwar_send_aid_to_zagreb_desc:0 "Передать оружие и снаряжение силам обороны Хорватии."
 YGwar_send_aid_to_sarajevo:0 "Отправить помощь Сараево"
 YGwar_send_aid_to_sarajevo_desc:0 "Направить военные грузы и конвои в поддержку Боснии."
 YGwar_enforce_un_arms_embargo:0 "Поддержать эмбарго ООН (Резолюция 713)"
 YGwar_enforce_un_arms_embargo_desc:0 "Направить инспекторов и патрули для контроля оружейного эмбарго на Балканах."
"""

def main():
    os.makedirs(CAT_DIR, exist_ok=True)
    with open(os.path.join(CAT_DIR, "YGwar_1990s_global_cat.txt"), "w", encoding="utf-8") as f:
        f.write(CAT_TXT)
    with open(os.path.join(DEC_DIR, "YGwar_1990s_global_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(DEC_TXT)
    with open(os.path.join(LOC_EN, "YGwar_1990s_decisions_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write(LOC_EN_YML)
    with open(os.path.join(LOC_RU, "YGwar_1990s_decisions_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write(LOC_RU_YML)
    print("Generated 2 global 1990s decision categories (10 interactive decisions) + EN/RU localisation.")

if __name__ == "__main__":
    main()
