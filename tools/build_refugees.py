#!/usr/bin/env python3
"""YGwar - refugees & displacement pack (additions only). Run from mod root.
Writes events/YGwar_refugee_events.txt, common/ideas/YGwar_refugee_ideas.txt,
common/decisions/YGwar_refugee_decisions.txt, localisation/english|russian/YGwar_refugee_l_*.yml. Namespace YGwarK."""
import os
BOM = "\ufeff"
def q(s): return s.replace('"', "'")
def write(p, t, bom=False):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write((BOM if bom else "") + t)

IDEAS = {
 "YGwarK_refugee_burden": ("Refugee Burden", "Бремя беженцев",
  "Thousands of families need beds, food and papers faster than the state can supply them.",
  "Тысячам семей нужны кровати, еда и документы быстрее, чем государство успевает их дать.",
  "generic_manpower_bonus", "stability_factor = -0.03 conscription_factor = 0.03 production_factory_max_efficiency_factor = -0.02"),
 "YGwarK_refugee_labour": ("Displaced Workforce", "Перемещённая рабочая сила",
  "Newcomers fill empty workshops and fields, for low pay and long hours.",
  "Новоприбывшие заполняют пустые мастерские и поля за низкую плату и долгие часы.",
  "generic_production_bonus", "production_factory_max_efficiency_factor = 0.03 stability_factor = -0.01 political_power_factor = -0.03"),
 "YGwarK_aid_convoys": ("Aid Convoys", "Гуманитарные конвои",
  "White trucks arrive with flour and blankets, and with them observers who write everything down.",
  "Белые грузовики привозят муку и одеяла, а вместе с ними наблюдателей, которые всё записывают.",
  "generic_pp_unity_bonus", "stability_factor = 0.04 political_power_factor = 0.05"),
 "YGwarK_parallel_institutions": ("Parallel Institutions", "Параллельные институты",
  "Schools, clinics and a shadow administration run beside the official ones.",
  "Школы, клиники и теневая администрация действуют рядом с официальными.",
  "generic_pp_unity_bonus", "war_support_factor = 0.05 stability_factor = 0.02 political_power_factor = -0.05"),
 "YGwarK_brain_drain": ("Brain Drain", "Утечка мозгов",
  "Engineers, doctors and students leave with one suitcase each and rarely come back.",
  "Инженеры, врачи и студенты уезжают с одним чемоданом и редко возвращаются.",
  "generic_production_bonus", "production_factory_max_efficiency_factor = -0.04 experience_gain_army_factor = -0.05"),
 "YGwarK_cold_winter": ("Winter Without Fuel", "Зима без топлива",
  "Queues for heating oil and bread are longer than anyone remembers.",
  "Очереди за мазутом и хлебом длиннее, чем помнит кто-либо.",
  "generic_manpower_bonus", "stability_factor = -0.04 war_support_factor = -0.03 conscription_factor = 0.02"),
}
# (n, date, tags, en t, ru t, en d, ru d, options[(en, ru, tag, effect)])
def O(en, ru, tags, eff):
    return [(en, ru, list(tags), eff)]
EVENTS = [
 (1, "1991.8.20", ["CRO", "SER", "VOJ", "YUG"], "Columns on the Roads", "Колонны на дорогах",
  "Families from the fighting zones walk or ride tractors toward the nearest big town. Local councils set up schools and sports halls as shelters, with no plan for what comes next.",
  "Семьи из зон боёв идут пешком или едут на тракторах к ближайшему крупному городу. Местные советы открывают школы и спортзалы под убежища, не имея плана на потом.",
  O("Open every hall and school", "Открыть все залы и школы", ["CRO", "SER", "VOJ"], "add_ideas = YGwarK_refugee_burden add_political_power = 20")
  + O("Send them to private homes", "Расселить по частным домам", ["CRO", "SER", "VOJ"], "add_ideas = YGwarK_refugee_labour add_stability = -0.01")
  + [("Treat it as a local matter", "Считать это местным делом", "YUG", "add_political_power = 15 add_stability = -0.02")]),
 (2, "1992.4.10", ["BOS", "CRO", "SER", "MNT", "MAC", "HRZ", "RSB"], "The Bosnian Exodus", "Боснийский исход",
  "Within days of the shelling, hundreds of thousands leave their towns. Neighbouring republics decide at border posts how many to admit, and under what conditions.",
  "В считаные дни после обстрелов сотни тысяч покидают свои города. Соседние республики решают на пограничных постах, скольких впускать и на каких условиях.",
  O("Keep the border open", "Держать границу открытой", ["CRO", "SER", "MNT", "MAC"], "add_ideas = YGwarK_refugee_burden add_political_power = 25")
  + O("Admit them under quota", "Принимать по квоте", ["CRO", "SER", "MNT", "MAC"], "add_stability = 0.01 add_political_power = -10")
  + O("Organise evacuation convoys", "Организовать эвакуационные колонны", ["BOS", "HRZ", "RSB"], "add_ideas = YGwarK_aid_convoys add_political_power = -20")),
 (3, "1992.6.5", ["BOS", "CRO", "SER"], "White Trucks at the Checkpoint", "Белые грузовики на блокпосте",
  "An aid convoy waits at the checkpoint while three different officers argue over its papers. Whoever lets it pass will be written about in every foreign newspaper.",
  "Гуманитарный конвой ждёт на блокпосте, пока три офицера спорят о его бумагах. Тот, кто его пропустит, попадёт во все иностранные газеты.",
  O("Let the convoy through", "Пропустить конвой", ["BOS", "CRO", "SER"], "add_ideas = YGwarK_aid_convoys add_political_power = 15")
  + O("Take a share for the army", "Взять долю для армии", ["BOS", "CRO", "SER"], "add_manpower = 1500 add_stability = -0.02 add_political_power = -15")),
 (4, "1991.12.15", ["KOS", "SER"], "School in a Private House", "Школа в частном доме",
  "Teachers dismissed from state schools hold classes in living rooms and basements. Doctors run clinics from apartments. A second society grows quietly beside the first.",
  "Учителя, уволенные из государственных школ, ведут занятия в гостиных и подвалах. Врачи принимают в квартирах. Рядом с первым обществом тихо растёт второе.",
  [("Fund the shadow system", "Финансировать теневую систему", "KOS", "add_ideas = YGwarK_parallel_institutions add_political_power = -25"),
   ("Tolerate it and watch", "Терпеть и наблюдать", "SER", "add_political_power = 10 add_stability = -0.01"),
   ("Close the houses by force", "Закрыть дома силой", "SER", "add_stability = -0.03 add_war_support = 0.02")]),
 (5, "1992.7.1", ["SER", "YUG", "CRO", "BOS", "SVN"], "Visas and One Suitcase", "Визы и один чемодан",
  "Embassy queues wind around the block. Programmers, doctors and young architects leave for countries where a salary still buys something. Nobody counts them, but every ministry feels the missing names.",
  "Очереди у посольств огибают квартал. Программисты, врачи и молодые архитекторы уезжают в страны, где зарплата ещё что-то покупает. Никто их не считает, но каждое министерство чувствует пропавшие имена.",
  O("Offer incentives to stay", "Предложить стимулы остаться", ["SER", "YUG", "CRO", "BOS"], "add_political_power = -35 add_stability = 0.01")
  + O("Let them go", "Пусть уезжают", ["SER", "YUG", "CRO", "BOS", "SVN"], "add_ideas = YGwarK_brain_drain")),
 (6, "1992.9.1", ["SER", "MNT", "BOS", "MAC"], "The Winter Queue", "Зимняя очередь",
  "Heating oil is rationed, bread comes on certain days only, and in the cities people burn furniture. The state asks everyone to be patient, and winter has barely begun.",
  "Мазут нормируют, хлеб выдают только по определённым дням, а в городах жгут мебель. Государство просит всех потерпеть, а зима едва началась.",
  O("Ration and ask for patience", "Ввести нормы и просить терпения", ["SER", "MNT", "BOS", "MAC"], "add_ideas = YGwarK_cold_winter add_political_power = 15")
  + O("Divert army fuel to cities", "Передать армейское топливо городам", ["SER", "MNT", "BOS", "MAC"], "add_stability = 0.03 add_war_support = -0.02")),
]
DECISIONS = [
 ("YGwarK_dec_reception_CRO", "CRO", "Reception Centres", "Центры приёма", "Set up registered reception centres so aid and records go through one office.", "Создать зарегистрированные центры приёма, чтобы помощь и учёт шли через один офис.", 45, "add_stability = 0.02 add_political_power = 10"),
 ("YGwarK_dec_reception_SER", "SER", "Refugee Registry", "Реестр беженцев", "Build a registry of newcomers, their skills and their needs.", "Составить реестр новоприбывших, их навыков и потребностей.", 45, "add_manpower = 2000 add_political_power = 10"),
 ("YGwarK_dec_reception_BOS", "BOS", "Evacuation Corridors", "Эвакуационные коридоры", "Agree on routes and times for evacuation convoys with every local commander.", "Согласовать маршруты и время эвакуационных колонн с каждым местным командиром.", 50, "add_ideas = YGwarK_aid_convoys add_stability = 0.01"),
]

def build():
    ev = ["# YGwar - refugees & displacement events (GENERATED by tools/build_refugees.py). Namespace YGwarK.", "add_namespace = YGwarK", ""]
    for n, date, tags, _a, _b, _c, _d, opts in EVENTS:
        ev += ["country_event = {", f"\tid = YGwarK.{n}", f"\ttitle = YGwarK.{n}.t", f"\tdesc = YGwarK.{n}.d",
               "\tpicture = GFX_report_event_unrest_in_city", "\tfire_only_once = yes", "\ttrigger = {",
               "\t\tOR = { " + " ".join(f"tag = {t}" for t in tags) + " }", f"\t\tdate > {date}", "\t}",
               "\tmean_time_to_happen = { days = 2 }"]
        for i, (_e, _r, tag, eff) in enumerate(opts):
            ev += ["\toption = {", f"\t\tname = YGwarK.{n}.{'abcdefghij'[i]}", "\t\ttrigger = { " + (" ".join(f"tag = {x}" for x in tag) if isinstance(tag, list) else f"tag = {tag}") + " }" if False else "\t\ttrigger = { " + ("OR = { " + " ".join(f"tag = {x}" for x in tag) + " }" if isinstance(tag, list) else f"tag = {tag}") + " }",
                   f"\t\t{eff}", "\t\tai_chance = { factor = 1 }", "\t}"]
        ev += ["}", ""]
    write("events/YGwar_refugee_events.txt", "\n".join(ev))
    ide = ["# YGwar - refugee pack national spirits (GENERATED by tools/build_refugees.py).", "ideas = {", "\tcountry = {"]
    for k, (_e, _r, _ed, _rd, pic, mod) in IDEAS.items():
        ide += [f"\t\t{k} = {{", f"\t\t\tpicture = {pic}", "\t\t\tallowed = { always = no }", "\t\t\tremoval_cost = -1", f"\t\t\tmodifier = {{ {mod} }}", "\t\t}"]
    write("common/ideas/YGwar_refugee_ideas.txt", "\n".join(ide + ["\t}", "}", ""]))
    dec = ["# YGwar - refugee pack decisions (GENERATED by tools/build_refugees.py). Category: YGwar_national_category.", "YGwar_national_category = {", ""]
    for k, tag, _e, _r, _ed, _rd, cost, eff in DECISIONS:
        dec += [f"\t{k} = {{", "\t\ticon = decision_generic_construct_civilian", "\t\tpriority = 4", "\t\tallowed = { always = yes }",
                f"\t\tvisible = {{ tag = {tag} NOT = {{ has_country_flag = {k}_done }} }}", f"\t\tcost = {cost}",
                f"\t\tcomplete_effect = {{ set_country_flag = {k}_done {eff} }}", "\t\tai_will_do = { factor = 1 }", "\t}", ""]
    write("common/decisions/YGwar_refugee_decisions.txt", "\n".join(dec + ["}", ""]))
    en, ru = ["l_english:"], ["l_russian:"]
    for n, _d, _t, et, rt, ed, rd, opts in EVENTS:
        en += [f' YGwarK.{n}.t:0 "{q(et)}"', f' YGwarK.{n}.d:0 "{q(ed)}"']
        ru += [f' YGwarK.{n}.t:0 "{q(rt)}"', f' YGwarK.{n}.d:0 "{q(rd)}"']
        for i, (oe, orr, _t2, _x) in enumerate(opts):
            L = "abcdefghij"[i]
            en.append(f' YGwarK.{n}.{L}:0 "{q(oe)}"'); ru.append(f' YGwarK.{n}.{L}:0 "{q(orr)}"')
    for k, (e, r, ed, rd, _p, _m) in IDEAS.items():
        en += [f' {k}:0 "{q(e)}"', f' {k}_desc:0 "{q(ed)}"']; ru += [f' {k}:0 "{q(r)}"', f' {k}_desc:0 "{q(rd)}"']
    for k, _t, e, r, ed, rd, _c, _x in DECISIONS:
        en += [f' {k}:0 "{q(e)}"', f' {k}_desc:0 "{q(ed)}"']; ru += [f' {k}:0 "{q(r)}"', f' {k}_desc:0 "{q(rd)}"']
    write("localisation/english/YGwar_refugee_l_english.yml", "\n".join(en) + "\n", True)
    write("localisation/russian/YGwar_refugee_l_russian.yml", "\n".join(ru) + "\n", True)
    print("refugee pack:", len(EVENTS), "events,", len(IDEAS), "spirits,", len(DECISIONS), "decisions")
if __name__ == "__main__": build()
