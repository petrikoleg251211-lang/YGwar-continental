#!/usr/bin/env python3
"""YGwar - JNA disintegration content pack (additions only, no map/state changes).
Run from the mod root:  python tools/build_jna.py
Writes: events/YGwar_jna_events.txt, common/ideas/YGwar_jna_ideas.txt,
        common/decisions/YGwar_jna_decisions.txt,
        localisation/english|russian/YGwar_jna_l_*.yml
Namespace: YGwarJ
"""
import os

BOM = "\ufeff"

def var(name, val):
    return (f"add_to_variable = {{ {name} = {val} }} "
            f"clamp_variable = {{ var = {name} min = 0 max = 100 }}")

def coh(v): return var("federation_cohesion", v)
def loy(v): return var("militia_loyalty", v)

# ---------------------------------------------------------------- spirits
# id: (en name, ru name, en desc, ru desc, picture, modifier)
IDEAS = {
 "YGwarJ_td_disarmed": (
  "Depots Handed Over", "Склады сданы",
  "The republic's Territorial Defence weapons now sit in federal barracks.",
  "Оружие территориальной обороны республики лежит в федеральных казармах.",
  "generic_manpower_bonus",
  "stability_factor = 0.03 army_defence_factor = -0.05"),
 "YGwarJ_hidden_arsenals": (
  "Hidden Arsenals", "Тайные арсеналы",
  "Part of the Territorial Defence stock never reached the federal depots.",
  "Часть вооружения территориальной обороны так и не попала на федеральные склады.",
  "generic_production_bonus",
  "army_defence_factor = 0.06 conscription_factor = 0.03 stability_factor = -0.03"),
 "YGwarJ_jna_hollowed": (
  "Hollowed-Out Command", "Опустевший командный состав",
  "Purges and resignations have thinned the federal officer corps.",
  "Чистки и отставки обескровили федеральный офицерский корпус.",
  "generic_pp_unity_bonus",
  "army_org_factor = -0.05 experience_gain_army_factor = -0.1 political_power_factor = 0.05"),
 "YGwarJ_jna_loyal_core": (
  "Officers Close Ranks", "Офицеры смыкают ряды",
  "The remaining command is united and answers to one capital.",
  "Оставшееся командование едино и подчиняется одной столице.",
  "generic_pp_unity_bonus",
  "army_org_factor = 0.04 army_attack_factor = 0.04 stability_factor = -0.02"),
 "YGwarJ_conscript_boycott": (
  "Conscript Boycott", "Бойкот призыва",
  "Young men are told not to report to federal barracks and to serve at home instead.",
  "Молодым людям велено не являться в федеральные казармы и служить дома.",
  "generic_manpower_bonus",
  "conscription_factor = 0.05 stability_factor = -0.02"),
 "YGwarJ_black_market_arms": (
  "Black-Market Arms Pipeline", "Канал чёрного рынка оружия",
  "Crates of rifles and anti-tank weapons arrive despite the embargo.",
  "Ящики с винтовками и противотанковым оружием поступают вопреки эмбарго.",
  "generic_production_bonus",
  "army_attack_factor = 0.03 production_factory_max_efficiency_factor = -0.03 political_power_factor = -0.05"),
 "YGwarJ_negotiated_exit": (
  "Negotiated Barracks Exit", "Договорный вывод из казарм",
  "The federal army left on paper terms, and the republic kept its calm.",
  "Федеральная армия ушла по бумажным условиям, и республика сохранила спокойствие.",
  "generic_pp_unity_bonus",
  "stability_factor = 0.05 war_support_factor = -0.02"),
 "YGwarJ_vj_inheritance": (
  "Army of the Rump State", "Армия остаточного государства",
  "Most of the federal equipment and a unified command passed to the new army.",
  "Большая часть федеральной техники и единое командование перешли к новой армии.",
  "generic_manpower_bonus",
  "army_attack_factor = 0.05 army_defence_factor = 0.03 political_power_factor = -0.05"),
 "YGwarJ_vrs_inheritance": (
  "Left-Behind Garrisons", "Оставленные гарнизоны",
  "Garrisons and depots left in the republic were taken over by local commanders.",
  "Гарнизоны и склады, оставшиеся в республике, перешли к местным командирам.",
  "generic_production_bonus",
  "army_attack_factor = 0.05 conscription_factor = 0.04 stability_factor = -0.04"),
}

# ---------------------------------------------------------------- events
# (n, date, [tags], en title, ru title, en desc, ru desc, options)
# option: (en, ru, tag or None, effect)
EVENTS = [
 (1, "1990.5.16", ["YUG", "SVN", "CRO"],
  "The Weapons Are Collected", "Оружие изымают",
  "Federal officers arrive at the depots of the republican Territorial Defence and load the rifles, mortars and ammunition onto trucks. The order is official and the paperwork is flawless. The republics read it as the first step of disarmament.",
  "Федеральные офицеры приезжают на склады территориальной обороны республик и грузят винтовки, миномёты и боеприпасы в грузовики. Приказ официальный, документы безупречны. Республики читают его как первый шаг разоружения.",
  [("Complete the collection", "Завершить изъятие", "YUG",
    "add_political_power = 25 " + loy(4) + " " + coh(-3)),
   ("Hand over the keys", "Передать ключи", "SVN",
    "add_ideas = YGwarJ_td_disarmed add_political_power = 20"),
   ("Hand over the keys", "Передать ключи", "CRO",
    "add_ideas = YGwarJ_td_disarmed add_political_power = 20"),
   ("Quietly keep part of the stock", "Тихо оставить часть запаса", "SVN",
    "add_ideas = YGwarJ_hidden_arsenals set_country_flag = YGwarJ_arms_hidden"),
   ("Quietly keep part of the stock", "Тихо оставить часть запаса", "CRO",
    "add_ideas = YGwarJ_hidden_arsenals set_country_flag = YGwarJ_arms_hidden")]),

 (2, "1990.12.20", ["YUG", "SER", "MNT", "SVN", "CRO"],
  "The Officer Corps Chooses", "Офицерский корпус выбирает",
  "Generals who once swore one oath now count how many of their colleagues are from which republic. Some quietly request transfers home, others demand loyalty tests. The army that was meant to be above nations is becoming an arena for them.",
  "Генералы, когда-то принёсшие одну присягу, считают, сколько их коллег из какой республики. Одни тихо просят перевода домой, другие требуют проверок на лояльность. Армия, которая должна была стоять над нациями, превращается в арену для них.",
  [("Purge the doubtful", "Вычистить сомнительных", "YUG",
    "add_ideas = YGwarJ_jna_hollowed " + loy(6) + " " + coh(-4)),
   ("Offer amnesty and promotions", "Предложить амнистию и повышения", "YUG",
    "add_political_power = -30 " + coh(3)),
   ("Officers close ranks around Belgrade", "Офицеры смыкаются вокруг Белграда", "SER",
    "add_ideas = YGwarJ_jna_loyal_core"),
   ("Officers close ranks around Belgrade", "Офицеры смыкаются вокруг Белграда", "MNT",
    "add_ideas = YGwarJ_jna_loyal_core"),
   ("Our officers resign and come home", "Наши офицеры уходят в отставку и возвращаются домой", "SVN",
    "add_manpower = 2000 add_war_support = 0.03"),
   ("Our officers resign and come home", "Наши офицеры уходят в отставку и возвращаются домой", "CRO",
    "add_manpower = 2000 add_war_support = 0.03")]),

 (3, "1991.2.10", ["YUG", "SVN", "CRO", "BOS", "MAC"],
  "Conscripts Stay Home", "Призывники остаются дома",
  "Call-up papers go out and fewer young men answer than the generals expected. In some towns families and local officials say openly that sons should serve in a republican force or not at all.",
  "Повестки разосланы, и откликается меньше молодых людей, чем ожидали генералы. В некоторых городах семьи и местные чиновники прямо говорят, что сыновья должны служить в республиканских силах или не служить вовсе.",
  [("Court-martial the refusers", "Отдать отказников под трибунал", "YUG",
    loy(5) + " " + coh(-5) + " add_stability = -0.02"),
   ("Quietly accept the shortfall", "Тихо принять нехватку", "YUG",
    coh(-2) + " add_political_power = 10"),
   ("Support the boycott", "Поддержать бойкот", "SVN",
    "add_ideas = YGwarJ_conscript_boycott"),
   ("Support the boycott", "Поддержать бойкот", "CRO",
    "add_ideas = YGwarJ_conscript_boycott"),
   ("Support the boycott", "Поддержать бойкот", "BOS",
    "add_ideas = YGwarJ_conscript_boycott"),
   ("Ask conscripts to comply", "Попросить призывников подчиниться", "MAC",
    "add_stability = 0.02 add_political_power = 15"),
   ("Ask conscripts to comply", "Попросить призывников подчиниться", "BOS",
    "add_stability = 0.02 add_political_power = 15")]),

 (4, "1991.9.15", ["CRO", "BOS", "SVN"],
  "Crates from Abroad", "Ящики из-за границы",
  "Trucks cross the border at night with crates marked as agricultural machinery. Inside are rifles, rocket launchers and ammunition that the arms embargo says should not exist. The dealers want cash, and nobody asks who signed the papers.",
  "Грузовики ночью пересекают границу с ящиками, помеченными как сельхозтехника. Внутри винтовки, ракетные установки и боеприпасы, которых по условиям оружейного эмбарго не должно быть. Торговцы хотят наличных, и никто не спрашивает, кто подписал бумаги.",
  [("Open the pipeline", "Открыть канал", "CRO",
    "add_ideas = YGwarJ_black_market_arms add_political_power = -25"),
   ("Open the pipeline", "Открыть канал", "BOS",
    "add_ideas = YGwarJ_black_market_arms add_political_power = -25"),
   ("Refuse the offers", "Отказаться от предложений", "CRO",
    "add_stability = 0.03 add_political_power = 15"),
   ("Refuse the offers", "Отказаться от предложений", "BOS",
    "add_stability = 0.03 add_political_power = 15"),
   ("Buy only what we need", "Купить только необходимое", "SVN",
    "add_war_support = 0.02 add_manpower = 1000")]),

 (5, "1991.10.26", ["YUG", "SVN"],
  "The Last Barracks Empty", "Опустевшие казармы",
  "The last federal soldiers leave Slovenia by sea from Koper. The barracks gates stand open, and inside there is little left to take. In Belgrade the departure is described as redeployment. In Ljubljana nobody uses that word.",
  "Последние федеральные солдаты покидают Словению морем из Копера. Ворота казарм открыты, а внутри осталось мало что брать. В Белграде этот уход называют передислокацией. В Любляне это слово никто не употребляет.",
  [("Redeployment, not defeat", "Передислокация, а не поражение", "YUG",
    "add_stability = -0.01 " + coh(-4)),
   ("Take over the empty garrisons", "Занять опустевшие гарнизоны", "SVN",
    "add_political_power = 40 add_war_support = 0.03")]),

 (6, "1992.3.26", ["YUG", "MAC"],
  "Skopje Negotiates the Exit", "Скопье договаривается об уходе",
  "The federal army agrees to leave Macedonia without a fight, taking its heavy weapons and leaving the barracks as they stand. It is the quietest separation in the whole federation, and many in Skopje understand how lucky they are.",
  "Федеральная армия соглашается уйти из Македонии без боя, забирая тяжёлое вооружение и оставляя казармы в том виде, как они есть. Это самое тихое расставание во всей федерации, и многие в Скопье понимают, как им повезло.",
  [("Accept the terms", "Принять условия", "MAC",
    "add_ideas = YGwarJ_negotiated_exit add_political_power = 30"),
   ("Withdraw with the heavy weapons", "Уйти с тяжёлым вооружением", "YUG",
    "add_political_power = 15 " + coh(-3))]),

 (7, "1992.5.20", ["YUG", "SER", "MNT", "RSB"],
  "One Army, Two Flags", "Одна армия, два флага",
  "The old federal army formally ceases to exist. Its officers and stocks are split between the new Yugoslav Army in Belgrade and the forces of the Serb republic in Bosnia, which inherit the garrisons that were already on its territory. On paper the line is clean. On the ground it is not.",
  "Прежняя федеральная армия официально прекращает существование. Её офицеры и запасы делятся между новой Югославской армией в Белграде и силами сербской республики в Боснии, которые наследуют уже стоявшие на её территории гарнизоны. На бумаге линия чистая, на земле нет.",
  [("Transfer command to the new army", "Передать командование новой армии", "SER",
    "add_ideas = YGwarJ_vj_inheritance"),
   ("Transfer command to the new army", "Передать командование новой армии", "MNT",
    "add_ideas = YGwarJ_vj_inheritance"),
   ("Transfer command to the new army", "Передать командование новой армии", "YUG",
    "add_ideas = YGwarJ_vj_inheritance " + loy(-5) + " " + coh(-5)),
   ("Take the garrisons that were left", "Принять оставленные гарнизоны", "RSB",
    "add_ideas = YGwarJ_vrs_inheritance add_manpower = 3000")]),
]

# ---------------------------------------------------------------- decisions (YUG only)
# (id, en name, ru name, en desc, ru desc, cost, days, complete_effect, extra visible)
DECISIONS = [
 ("YGwarJ_dec_military_districts", "Reorganise Military Districts", "Реорганизовать военные округа",
  "Redraw the army's districts so that no republic holds all its commands in one hand.",
  "Перекроить военные округа так, чтобы ни одна республика не держала все командования в одних руках.",
  60, "add_political_power = 10 " + loy(3) + " " + coh(-2) + " add_stability = 0.01"),
 ("YGwarJ_dec_veterans_appeal", "Veterans' Appeal", "Обращение к ветеранам",
  "Ask the veterans of the partisan war to speak for a united army.",
  "Попросить ветеранов партизанской войны выступить за единую армию.",
  50, coh(4) + " add_war_support = 0.02"),
 ("YGwarJ_dec_depot_inventory", "Federal Depot Inventory", "Опись федеральных складов",
  "Count what the army actually holds in each republic, before someone else does.",
  "Пересчитать, что армия реально держит в каждой республике, пока этого не сделал кто-то другой.",
  40, "add_manpower = 1500 add_political_power = 10 " + loy(2)),
]

# ---------------------------------------------------------------- writers
def write(path, text, bom=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write((BOM if bom else "") + text)

def build_events():
    out = ["# YGwar - JNA disintegration events (GENERATED by tools/build_jna.py). Namespace YGwarJ.",
           "add_namespace = YGwarJ", ""]
    for n, date, tags, *_rest in EVENTS:
        opts = _rest[4]
        trig_tags = " ".join(f"tag = {t}" for t in tags)
        out.append("country_event = {")
        out.append(f"\tid = YGwarJ.{n}")
        out.append(f"\ttitle = YGwarJ.{n}.t")
        out.append(f"\tdesc = YGwarJ.{n}.d")
        out.append("\tpicture = GFX_report_event_unrest_in_city")
        out.append("\tfire_only_once = yes")
        out.append("\ttrigger = {")
        out.append(f"\t\tOR = {{ {trig_tags} }}")
        out.append(f"\t\tdate > {date}")
        out.append("\t}")
        out.append("\tmean_time_to_happen = { days = 2 }")
        for i, (_en, _ru, tag, eff) in enumerate(opts):
            letter = "abcdefghij"[i]
            out.append("\toption = {")
            out.append(f"\t\tname = YGwarJ.{n}.{letter}")
            if tag:
                out.append(f"\t\ttrigger = {{ tag = {tag} }}")
            out.append(f"\t\t{eff}")
            out.append("\t\tai_chance = { factor = 1 }")
            out.append("\t}")
        out.append("}")
        out.append("")
    write("events/YGwar_jna_events.txt", "\n".join(out))

def build_ideas():
    out = ["# YGwar - JNA disintegration national spirits (GENERATED by tools/build_jna.py).",
           "ideas = {", "\tcountry = {"]
    for k, (_e, _r, _ed, _rd, pic, mod) in IDEAS.items():
        out += [f"\t\t{k} = {{",
                f"\t\t\tpicture = {pic}",
                "\t\t\tallowed = { always = no }",
                "\t\t\tremoval_cost = -1",
                f"\t\t\tmodifier = {{ {mod} }}",
                "\t\t}"]
    out += ["\t}", "}", ""]
    write("common/ideas/YGwar_jna_ideas.txt", "\n".join(out))

def build_decisions():
    out = ["# YGwar - JNA decisions for YUG (GENERATED by tools/build_jna.py). Category: YGwar_militia_category.",
           "YGwar_militia_category = {", ""]
    for i, (k, _e, _r, _ed, _rd, cost, eff) in enumerate(DECISIONS):
        out += [f"\t{k} = {{",
                "\t\ticon = decision_generic_military_pressure",
                f"\t\tpriority = {5 - i}",
                "\t\tallowed = { always = yes }",
                f"\t\tvisible = {{ tag = YUG NOT = {{ has_country_flag = {k}_done }} }}",
                f"\t\tcost = {cost}",
                "\t\tcomplete_effect = {",
                f"\t\t\tset_country_flag = {k}_done",
                f"\t\t\t{eff}",
                "\t\t}",
                "\t\tai_will_do = { factor = 1 }",
                "\t}", ""]
    out += ["}", ""]
    write("common/decisions/YGwar_jna_decisions.txt", "\n".join(out))

def q(s): return s.replace('"', "'")

def build_loc():
    en = ["l_english:"]
    ru = ["l_russian:"]
    for n, _d, _t, et, rt, ed, rd, opts in EVENTS:
        en.append(f' YGwarJ.{n}.t:0 "{q(et)}"')
        en.append(f' YGwarJ.{n}.d:0 "{q(ed)}"')
        ru.append(f' YGwarJ.{n}.t:0 "{q(rt)}"')
        ru.append(f' YGwarJ.{n}.d:0 "{q(rd)}"')
        for i, (oe, orr, _tag, _eff) in enumerate(opts):
            letter = "abcdefghij"[i]
            en.append(f' YGwarJ.{n}.{letter}:0 "{q(oe)}"')
            ru.append(f' YGwarJ.{n}.{letter}:0 "{q(orr)}"')
    for k, (e, r, ed, rd, _p, _m) in IDEAS.items():
        en += [f' {k}:0 "{q(e)}"', f' {k}_desc:0 "{q(ed)}"']
        ru += [f' {k}:0 "{q(r)}"', f' {k}_desc:0 "{q(rd)}"']
    for k, e, r, ed, rd, _c, _eff in DECISIONS:
        en += [f' {k}:0 "{q(e)}"', f' {k}_desc:0 "{q(ed)}"']
        ru += [f' {k}:0 "{q(r)}"', f' {k}_desc:0 "{q(rd)}"']
    write("localisation/english/YGwar_jna_l_english.yml", "\n".join(en) + "\n", bom=True)
    write("localisation/russian/YGwar_jna_l_russian.yml", "\n".join(ru) + "\n", bom=True)

if __name__ == "__main__":
    build_events(); build_ideas(); build_decisions(); build_loc()
    print("JNA pack written:", len(EVENTS), "events,", len(IDEAS), "spirits,", len(DECISIONS), "decisions")
