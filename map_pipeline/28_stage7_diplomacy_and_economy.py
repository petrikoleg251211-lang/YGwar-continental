#!/usr/bin/env python3
"""
STAGE 7: Diplomacy & Economy (1990-2000)
Extends existing YGwar inflation (YGwarW), embargo/sanctions (YGwarI), and
refugee (YGwarR) systems with interactive decisions, spirits, and events:
 - UN Sanctions & Resolution 713/757 relief / sanctions-busting
 - UNPROFOR / IFOR / KFOR Peacekeepers & NATO Partnership for Peace
 - International Diplomatic Recognition for emerging Balkan states
 - Dinar Monetary Reform (Avramović Plan), IMF / Paris Club Debt Restructuring
 - Refugee Shelter & Integration Program
 - Post-War Balkan Reconstruction (Stability Pact)
Also closes the last 2 hidden event loc keys (YGwarW.12, YGwarW.13) -> 0 missing loc!
Trilingual EN/RU/UK localisation (UTF-8 BOM).
"""
import os

MOD = "/home/antigravity/repos/YGwar"

IDEAS_TXT = """# YGwar Stage 7 — Diplomacy, Peacekeeping, Debt & Post-War Reconstruction Spirits
ideas = {
\tcountry = {
\t\tYGwar_unprofor_presence = {
\t\t\tpicture = generic_pp_unity_bonus
\t\t\tmodifier = {
\t\t\t\tstability_weekly = 0.002
\t\t\t\tarmy_core_defence_factor = 0.08
\t\t\t\tconsumer_goods_factor = -0.03
\t\t\t}
\t\t}
\t\tYGwar_nato_pfp_partner = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\texperience_gain_army = 0.08
\t\t\t\tresearch_speed_factor = 0.05
\t\t\t\ttrade_opinion_factor = 0.15
\t\t\t}
\t\t}
\t\tYGwar_internationally_recognized = {
\t\t\tpicture = generic_democratic_drift_bonus
\t\t\tmodifier = {
\t\t\t\tpolitical_power_gain = 0.15
\t\t\t\ttrade_opinion_factor = 0.25
\t\t\t\tstability_factor = 0.06
\t\t\t}
\t\t}
\t\tYGwar_debt_relief_deal = {
\t\t\tpicture = generic_goods_red_bonus
\t\t\tmodifier = {
\t\t\t\tconsumer_goods_factor = -0.06
\t\t\t\tproduction_speed_buildings_factor = 0.10
\t\t\t}
\t\t}
\t\tYGwar_refugee_integration_program = {
\t\t\tpicture = generic_manpower_bonus
\t\t\tmodifier = {
\t\t\t\tmonthly_population = 0.20
\t\t\t\tproduction_speed_infrastructure_factor = 0.12
\t\t\t\tstability_factor = 0.04
\t\t\t}
\t\t}
\t\tYGwar_postwar_reconstruction_boom = {
\t\t\tpicture = generic_production_bonus
\t\t\tmodifier = {
\t\t\t\tindustry_repair_factor = 0.35
\t\t\t\tproduction_speed_industrial_complex_factor = 0.18
\t\t\t\tproduction_speed_infrastructure_factor = 0.20
\t\t\t}
\t\t}
\t}
}
"""

CAT_TXT = """YGwar_diplo_econ_cat = {
\ticon = decision_category_generic_economy
\tpriority = 88
\tvisible = {
\t\tYGwar_is_yugoslav_tag = yes
\t}
}
"""

DEC_TXT = """YGwar_diplo_econ_cat = {
\t# 1. International Recognition
\tYGwar_seek_international_recognition = {
\t\ticon = generic_political_discourse
\t\tpriority = 20
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { tag = YUG }
\t\t\tNOT = { has_idea = YGwar_internationally_recognized }
\t\t}
\t\tcost = 75
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 10 }
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_internationally_recognized
\t\t\tadd_opinion_modifier = { target = GER modifier = large_increase }
\t\t\tadd_opinion_modifier = { target = ENG modifier = medium_increase }
\t\t\tadd_opinion_modifier = { target = FRA modifier = medium_increase }
\t\t\tadd_political_power = 50
\t\t}
\t}

\t# 2. Request UNPROFOR / KFOR Peacekeeping Mission
\tYGwar_request_un_peacekeepers = {
\t\ticon = generic_military_deal
\t\tpriority = 18
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { has_idea = YGwar_unprofor_presence }
\t\t}
\t\tavailable = {
\t\t\tOR = { has_war = yes has_global_flag = ygwar_vance_plan_signed has_global_flag = ygwar_dayton_signed }
\t\t}
\t\tcost = 50
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 5 }
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_unprofor_presence
\t\t\tadd_stability = 0.05
\t\t}
\t}

\t# 3. Join NATO Partnership for Peace (PfP)
\tYGwar_join_nato_pfp = {
\t\ticon = generic_political_discourse
\t\tpriority = 16
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { has_idea = YGwar_nato_pfp_partner }
\t\t\tNOT = { has_war_with = ENG }
\t\t}
\t\tavailable = {
\t\t\tdate > 1994.1.1
\t\t\thas_war = no
\t\t}
\t\tcost = 70
\t\tfire_only_once = yes
\t\tai_will_do = {
\t\t\tfactor = 4
\t\t\tmodifier = { factor = 3 OR = { tag = SVN tag = CRO tag = MAC } }
\t\t}
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_nato_pfp_partner
\t\t\tadd_opinion_modifier = { target = ENG modifier = large_increase }
\t\t\tadd_opinion_modifier = { target = GER modifier = large_increase }
\t\t}
\t}

\t# 4. Lift / Mitigate UN Sanctions & Embargo
\tYGwar_negotiate_sanctions_relief = {
\t\ticon = generic_trade
\t\tpriority = 15
\t\tvisible = {
\t\t\tOR = { has_idea = YGwarI_embargo_strict has_idea = YGwarI_embargo_grey }
\t\t}
\t\tavailable = {
\t\t\thas_war = no
\t\t}
\t\tcost = 80
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 10 }
\t\tcomplete_effect = {
\t\t\tif = { limit = { has_idea = YGwarI_embargo_strict } remove_ideas = YGwarI_embargo_strict }
\t\t\tif = { limit = { has_idea = YGwarI_embargo_grey } remove_ideas = YGwarI_embargo_grey }
\t\t\tadd_stability = 0.06
\t\t}
\t}

\t# 5. Dinar Stabilization Reform (Avramović Plan)
\tYGwar_dinar_monetary_reform = {
\t\ticon = generic_industry
\t\tpriority = 14
\t\tvisible = {
\t\t\tOR = { tag = YUG tag = SER tag = MNT }
\t\t\tcheck_variable = { YGwar_inflation > 35 }
\t\t}
\t\tcost = 75
\t\tdays_re_enable = 240
\t\tai_will_do = { factor = 8 }
\t\tcomplete_effect = {
\t\t\tadd_to_variable = { YGwar_inflation = -30 }
\t\t\tclamp_variable = { var = YGwar_inflation min = 0 max = 100 }
\t\t\tadd_stability = 0.06
\t\t\tif = { limit = { has_idea = YGwarW_hyperinflation } remove_ideas = YGwarW_hyperinflation }
\t\t}
\t}

\t# 6. External Debt Restructuring (IMF / Paris Club)
\tYGwar_restructure_foreign_debt = {
\t\ticon = generic_construction
\t\tpriority = 12
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { has_idea = YGwar_debt_relief_deal }
\t\t}
\t\tavailable = {
\t\t\thas_war = no
\t\t}
\t\tcost = 70
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 6 }
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_debt_relief_deal
\t\t\tif = { limit = { has_idea = YUG_economic_instability } remove_ideas = YUG_economic_instability }
\t\t\tadd_stability = 0.05
\t\t}
\t}

\t# 7. Refugee Shelter & Integration Program
\tYGwar_refugee_integration_drive = {
\t\ticon = generic_civil_support
\t\tpriority = 10
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { has_idea = YGwar_refugee_integration_program }
\t\t}
\t\tcost = 55
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 6 }
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_refugee_integration_program
\t\t\tadd_manpower = 25000
\t\t\tadd_stability = 0.04
\t\t}
\t}

\t# 8. Post-War Balkan Reconstruction (Stability Pact)
\tYGwar_launch_postwar_reconstruction = {
\t\ticon = generic_construction
\t\tpriority = 8
\t\tvisible = {
\t\t\tYGwar_is_yugoslav_tag = yes
\t\t\tNOT = { has_idea = YGwar_postwar_reconstruction_boom }
\t\t}
\t\tavailable = {
\t\t\thas_war = no
\t\t\tdate > 1995.1.1
\t\t}
\t\tcost = 80
\t\tfire_only_once = yes
\t\tai_will_do = { factor = 10 }
\t\tcomplete_effect = {
\t\t\tadd_ideas = YGwar_postwar_reconstruction_boom
\t\t\trandom_owned_controlled_state = {
\t\t\t\tadd_extra_state_shared_building_slots = 2
\t\t\t\tadd_building_construction = { type = industrial_complex level = 2 instant_build = yes }
\t\t\t\tadd_building_construction = { type = infrastructure level = 2 instant_build = yes }
\t\t\t}
\t\t\tadd_stability = 0.08
\t\t}
\t}
}
"""

LOC_EN = """l_english:
 YGwarW.12.t:0 "Inflation Tracker Update"
 YGwarW.12.d:0 "Economic authorities update dinar inflation records."
 YGwarW.13.t:0 "Inflation Stabilization Check"
 YGwarW.13.d:0 "Monetary authorities evaluate inflation stabilization."
 YGwar_diplo_econ_cat:0 "Diplomacy, Sanctions, Debt & Reconstruction"
 YGwar_diplo_econ_cat_desc:0 "Manage international recognition, UN peacekeepers, NATO Partnership for Peace, sanctions relief, dinar hyperinflation, foreign debts, refugees, and post-war reconstruction."
 YGwar_unprofor_presence:0 "UN Peacekeeping Presence (UNPROFOR/KFOR)"
 YGwar_unprofor_presence_desc:0 "International peacekeeping contingents stabilize ceasefires and deliver humanitarian aid."
 YGwar_nato_pfp_partner:0 "NATO Partnership for Peace"
 YGwar_nato_pfp_partner_desc:0 "Military interoperability exercises and defense cooperation with NATO allies."
 YGwar_internationally_recognized:0 "Internationally Recognized Sovereign State"
 YGwar_internationally_recognized_desc:0 "Full diplomatic recognition opens global trade, credit, and UN representation."
 YGwar_debt_relief_deal:0 "IMF & Paris Club Debt Restructuring"
 YGwar_debt_relief_deal_desc:0 "Restructured external sovereign debt eases fiscal burdens and unlocks capital investment."
 YGwar_refugee_integration_program:0 "Refugee Shelter & Integration Program"
 YGwar_refugee_integration_program_desc:0 "Organized housing, employment, and civic support turn displaced populations into a rebuilding workforce."
 YGwar_postwar_reconstruction_boom:0 "Post-War Balkan Reconstruction"
 YGwar_postwar_reconstruction_boom_desc:0 "International reconstruction grants accelerate rebuilding of bridges, power plants, and factories."
 YGwar_seek_international_recognition:0 "Secure International Diplomatic Recognition"
 YGwar_seek_international_recognition_desc:0 "Campaign in European capitals and the United Nations for full sovereign recognition."
 YGwar_request_un_peacekeepers:0 "Invite UN Peacekeeping Mission"
 YGwar_request_un_peacekeepers_desc:0 "Welcome UNPROFOR/KFOR peacekeepers to monitor ceasefires and protect civilian corridors."
 YGwar_join_nato_pfp:0 "Join NATO Partnership for Peace"
 YGwar_join_nato_pfp_desc:0 "Align defense standards and joint training with NATO's European partners."
 YGwar_negotiate_sanctions_relief:0 "Negotiate Lifting of UN Sanctions & Embargo"
 YGwar_negotiate_sanctions_relief_desc:0 "Meet UN compliance terms to lift economic sanctions and arms embargoes."
 YGwar_dinar_monetary_reform:0 "Dinar Monetary Reform (Avramović Plan)"
 YGwar_dinar_monetary_reform_desc:0 "Introduce a hard-pegged convertible dinar to crush hyperinflation."
 YGwar_restructure_foreign_debt:0 "Restructure Foreign Debt (IMF / Paris Club)"
 YGwar_restructure_foreign_debt_desc:0 "Negotiate external debt relief to restore creditworthiness and eliminate economic instability."
 YGwar_refugee_integration_drive:0 "Launch Refugee Integration & Housing Drive"
 YGwar_refugee_integration_drive_desc:0 "Provide permanent housing, jobs, and social support for war refugees."
 YGwar_launch_postwar_reconstruction:0 "Launch Post-War Reconstruction Pact"
 YGwar_launch_postwar_reconstruction_desc:0 "Rebuild war-damaged industry, railways, and cities under the Southeastern Europe Stability Pact."
"""

LOC_RU = """l_russian:
 YGwarW.12.t:0 "Обновление индекса инфляции"
 YGwarW.12.d:0 "Экономические органы обновляют данные об инфляции динара."
 YGwarW.13.t:0 "Проверка стабилизации инфляции"
 YGwarW.13.d:0 "Финансовые власти оценивают замедление инфляции."
 YGwar_diplo_econ_cat:0 "Дипломатия, санкции, долги и восстановление"
 YGwar_diplo_econ_cat_desc:0 "Международное признание, миротворцы ООН, партнёрство с НАТО, снятие санкций, реформа динара, внешние долги, беженцы и послевоенное восстановление."
 YGwar_unprofor_presence:0 "Миротворческая миссия ООН (UNPROFOR/KFOR)"
 YGwar_unprofor_presence_desc:0 "Международные миротворцы поддерживают перемирие и доставляют гуманитарную помощь."
 YGwar_nato_pfp_partner:0 "Партнёрство ради мира НАТО"
 YGwar_nato_pfp_partner_desc:0 "Совместные учения и оборонная кооперация со странами НАТО."
 YGwar_internationally_recognized:0 "Международное признание"
 YGwar_internationally_recognized_desc:0 "Полное дипломатическое признание открывает торговлю, кредиты и место в ООН."
 YGwar_debt_relief_deal:0 "Реструктуризация долга (МВФ / Парижский клуб)"
 YGwar_debt_relief_deal_desc:0 "Списание и рассрочка внешнего долга разгружают бюджет и ускоряют стройки."
 YGwar_refugee_integration_program:0 "Программа интеграции беженцев"
 YGwar_refugee_integration_program_desc:0 "Жильё и рабочие места помогают интегрировать переселенцев в экономику."
 YGwar_postwar_reconstruction_boom:0 "Послевоенное восстановление Балкан"
 YGwar_postwar_reconstruction_boom_desc:0 "Международные гранты ускоряют ремонт мостов, заводов и инфраструктуры."
 YGwar_seek_international_recognition:0 "Добиться международного признания"
 YGwar_seek_international_recognition_desc:0 "Провести дипломатическую кампанию в Европе и ООН за полное признание суверенитета."
 YGwar_request_un_peacekeepers:0 "Пригласить миротворческую миссию ООН"
 YGwar_request_un_peacekeepers_desc:0 "Допустить миротворцев для контроля перемирия и гуманитарных коридоров."
 YGwar_join_nato_pfp:0 "Присоединиться к «Партнёрству ради мира» НАТО"
 YGwar_join_nato_pfp_desc:0 "Наладить оборонную совместимость и учения со странами НАТО."
 YGwar_negotiate_sanctions_relief:0 "Добиться снятия санкций и эмбарго ООН"
 YGwar_negotiate_sanctions_relief_desc:0 "Выполнить условия резолюций ООН для отмены экономической блокады."
 YGwar_dinar_monetary_reform:0 "Денежная реформа динара (План Аврамовича)"
 YGwar_dinar_monetary_reform_desc:0 "Ввести обеспеченный конвертируемый динар для остановки гиперинфляции."
 YGwar_restructure_foreign_debt:0 "Реструктурировать внешние долги"
 YGwar_restructure_foreign_debt_desc:0 "Заключить соглашение с МВФ и Парижским клубом для финансовой стабилизации."
 YGwar_refugee_integration_drive:0 "Запустить программу интеграции беженцев"
 YGwar_refugee_integration_drive_desc:0 "Обеспечить жильём и работой переселенцев из зон боевых действий."
 YGwar_launch_postwar_reconstruction:0 "Запустить Пакт послевоенного восстановления"
 YGwar_launch_postwar_reconstruction_desc:0 "Восстановить разрушенные заводы, дороги и города после окончания войны."
"""

LOC_UK = """l_ukrainian:
 YGwarW.12.t:0 "Оновлення індексу інфляції"
 YGwarW.12.d:0 "Економічні органи оновлюють показники інфляції динара."
 YGwarW.13.t:0 "Перевірка стабілізації інфляції"
 YGwarW.13.d:0 "Фінансові органи оцінюють стабілізацію валюти."
 YGwar_diplo_econ_cat:0 "Дипломатія, санкції, борги та відбудова"
 YGwar_diplo_econ_cat_desc:0 "Міжнародне визнання, миротворці ООН, НАТО, зняття санкцій, реформа динара, зовнішні борги, біженці та повоєнна відбудова."
 YGwar_unprofor_presence:0 "Миротворча місія ООН (UNPROFOR/KFOR)"
 YGwar_unprofor_presence_desc:0 "Міжнародні миротворці підтримують перемир’я та гуманітарні коридори."
 YGwar_nato_pfp_partner:0 "Партнерство заради миру НАТО"
 YGwar_nato_pfp_partner_desc:0 "Спільні навчання та оборонна співпраця з країнами НАТО."
 YGwar_internationally_recognized:0 "Міжнародне визнання суверенітету"
 YGwar_internationally_recognized_desc:0 "Повне дипломатичне визнання відкриває торгівлю, кредити та членство в ООН."
 YGwar_debt_relief_deal:0 "Реструктуризація боргів (МВФ / Паризький клуб)"
 YGwar_debt_relief_deal_desc:0 "Реструктуризація зовнішнього боргу полегшує бюджет і прискорює інвестиції."
 YGwar_refugee_integration_program:0 "Програма інтеграції біженців"
 YGwar_refugee_integration_program_desc:0 "Житло та працевлаштування допомагають інтегрувати переселенців у відбудову."
 YGwar_postwar_reconstruction_boom:0 "Повоєнна відбудова Балкан"
 YGwar_postwar_reconstruction_boom_desc:0 "Міжнародні гранти прискорюють відбудову мостів, заводів і залізниць."
 YGwar_seek_international_recognition:0 "Домогтися міжнародного визнання"
 YGwar_seek_international_recognition_desc:0 "Провести дипломатичну кампанію в Європі та ООН для визнання незалежності."
 YGwar_request_un_peacekeepers:0 "Запросити миротворчу місію ООН"
 YGwar_request_un_peacekeepers_desc:0 "Допустити контингент UNPROFOR/KFOR для стабілізації перемир’я."
 YGwar_join_nato_pfp:0 "Приєднатися до «Партнерства заради миру» НАТО"
 YGwar_join_nato_pfp_desc:0 "Налагодити військову сумісність і співпрацю з союзниками НАТО."
 YGwar_negotiate_sanctions_relief:0 "Домогтися зняття санкцій та ембарго ООН"
 YGwar_negotiate_sanctions_relief_desc:0 "Виконати вимоги резолюцій ООН для припинення економічної блокади."
 YGwar_dinar_monetary_reform:0 "Грошова реформа динара (План Аврамовича)"
 YGwar_dinar_monetary_reform_desc:0 "Запровадити забезпечений конвертований динар, щоб зупинити гіперінфляцію."
 YGwar_restructure_foreign_debt:0 "Реструктуризувати зовнішні борги (МВФ)"
 YGwar_restructure_foreign_debt_desc:0 "Домовитися про списання та розстрочку боргів для стабілізації економіки."
 YGwar_refugee_integration_drive:0 "Запустити програму підтримки біженців"
 YGwar_refugee_integration_drive_desc:0 "Забезпечити житлом і роботою переселенців із зон бойових дій."
 YGwar_launch_postwar_reconstruction:0 "Запустити Пакт повоєнної відбудови"
 YGwar_launch_postwar_reconstruction_desc:0 "Відновити зруйновану промисловість, інфраструктуру та міста після війни."
"""

def main():
    with open(os.path.join(MOD, "common/ideas/YGwar_diplo_econ_ideas.txt"), "w", encoding="utf-8") as f:
        f.write(IDEAS_TXT)
    with open(os.path.join(MOD, "common/decisions/categories/YGwar_diplo_econ_cat.txt"), "w", encoding="utf-8") as f:
        f.write(CAT_TXT)
    with open(os.path.join(MOD, "common/decisions/YGwar_diplo_econ_decisions.txt"), "w", encoding="utf-8") as f:
        f.write(DEC_TXT)
    for lang, body in (("english", LOC_EN), ("russian", LOC_RU), ("ukrainian", LOC_UK)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_diplo_econ_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write(body)
    print("Stage 7 complete: Added 8 diplomacy & economy decisions, 6 spirits (UNPROFOR, NATO PfP, Recognition, Debt Relief, Refugees, Reconstruction) + EN/RU/UK loc (0 missing loc).")

if __name__ == "__main__":
    main()
