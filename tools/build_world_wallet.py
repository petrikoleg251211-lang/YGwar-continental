#!/usr/bin/env python3
# Generates "World News + Dinar Inflation" package. Namespaces YGwarN (news) and YGwarW (inflation).
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLAMP = "clamp_variable = { var = YGwar_inflation min = 0 max = 100 }"
def infl(v): return f"add_to_variable = {{ YGwar_inflation = {v} }} {CLAMP}"

# ------------------------------------------------------------------ news ticker
NEWS = [
 ("1990.1.21","Walkout at the Congress","Delegates from Slovenia leave the party congress in Belgrade after proposals for a looser federation are voted down. Croatian delegates hesitate, then follow. The one organisation that held every republic together stops functioning as one body.",
  "Исход с съезда","Делегаты из Словении покидают съезд партии в Белграде после того, как предложения о более свободной федерации отклонены. Хорватские делегаты колеблются, потом следуют за ними. Единственная организация, державшая вместе все республики, перестаёт действовать как единое целое."),
 ("1990.4.21","The First Free Ballots","Multi-party elections are held in Slovenia and Croatia, and the old party loses. Nationalist and reformist coalitions take over republic governments, and the federal centre has no say in who they are.",
  "Первые свободные выборы","В Словении и Хорватии проходят многопартийные выборы, и старая партия их проигрывает. Республиканские правительства переходят к националистическим и реформистским коалициям, а у федерального центра нет голоса в этом выборе."),
 ("1990.8.1","Iraq Takes Kuwait","Iraqi armour crosses into Kuwait and the emirate is gone in two days. Oil markets panic, and the United Nations begins to build an embargo that will matter to every state with trade routes to the Gulf.",
  "Ирак берёт Кувейт","Иракские танки входят в Кувейт, и за два дня эмирата не остаётся. Рынки нефти паникуют, а ООН начинает выстраивать эмбарго, которое коснётся каждого государства с торговыми путями в Залив."),
 ("1990.10.2","One Germany","Germany is reunited at midnight. In Bonn and Berlin the mood is jubilant; in Belgrade, Zagreb and Ljubljana the question is whether Europe's next border change will be as peaceful as this one.",
  "Единая Германия","Германия объединяется в полночь. В Бонне и Берлине царит ликование, а в Белграде, Загребе и Любляне спрашивают, будет ли следующее изменение границ в Европе таким же мирным."),
 ("1991.1.16","Desert Storm","A coalition air campaign begins against Iraq. Satellite pictures of the strikes fill the evening news and, for the first time, a war is watched live by half the world.",
  "Буря в пустыне","Против Ирака начинается воздушная кампания коалиции. Спутниковые кадры ударов заполняют вечерние новости, и впервые войну в прямом эфире смотрит половина мира."),
 ("1991.3.8","Tanks on Belgrade's Streets","Opposition demonstrators clash with police in the capital, and armoured vehicles are sent to separate them. Two people die. The army has shown it is willing to deploy inside the country, and the republics notice.",
  "Танки на улицах Белграда","Демонстранты оппозиции сталкиваются с полицией в столице, и для их разделения вызывают бронетехнику. Погибают два человека. Армия показала, что готова действовать внутри страны, и республики это замечают."),
 ("1991.6.24","Two Flags Go Up","Slovenia and Croatia declare independence within hours of each other. Federal units begin to move toward border posts. Europe urges restraint and recognises neither state."  ,
  "Взлетают два флага","Словения и Хорватия провозглашают независимость с разницей в несколько часов. Федеральные части выдвигаются к пограничным постам. Европа призывает к сдержанности и не признаёт ни одно из государств."),
 ("1991.8.18","Coup in Moscow","A committee of hardliners announces that the Soviet president is ill and that it has taken charge. Within three days the attempt collapses in front of crowds around the Russian parliament, and the union loses its last chance to hold together.",
  "Путч в Москве","Комитет сторонников жёсткой линии объявляет, что президент СССР болен и что власть перешла к нему. Через три дня попытка рушится перед толпами у здания российского парламента, и у Союза не остаётся последнего шанса сохраниться."),
 ("1991.9.7","Macedonia Says Yes","A referendum in Macedonia approves a sovereign state, with the option of joining a union of sovereign republics if one is ever agreed. Nobody in Skopje asks for the army to leave. Nobody in Belgrade expects it to be asked.",
  "Македония говорит да","Референдум в Македонии одобряет суверенное государство с возможностью вступить в союз суверенных республик, если такой когда-нибудь будет согласован. В Скопье никто не требует вывода армии. В Белграде никто не ждёт, что это потребуют."),
 ("1991.11.17","Vukovar Falls","After three months of siege, the town of Vukovar is taken by the federal army and its allies. Much of the town lies in ruins and most of its population has fled or been displaced. Images of the destruction harden opinion across Europe.",
  "Вуковар пал","После трёх месяцев осады город Вуковар занят федеральной армией и её союзниками. Значительная часть города лежит в руинах, а большинство жителей бежало или было выселено. Кадры разрушений ужесточают позиции по всей Европе."),
 ("1991.12.25","The Red Flag Comes Down","The Soviet president resigns and the flag over the Kremlin is replaced. The union that stood behind the non-aligned bloc for four decades is gone, and with it the delicate balance that helped Yugoslavia hold its place between East and West.",
  "Красный флаг спущен","Президент СССР уходит в отставку, и флаг над Кремлём заменяют. Союз, четыре десятилетия стоявший за движением неприсоединения, прекращает существование, а вместе с ним исчезает хрупкий баланс, помогавший Югославии удерживать место между Востоком и Западом."),
 ("1992.2.6","Maastricht","The twelve members of the European Community sign a treaty for a single currency and a political union. For the republics, the lesson is clear: a place in Europe now means a seat at a table that has just got more exclusive.",
  "Маастрихт","Двенадцать членов Европейского сообщества подписывают договор о единой валюте и политическом союзе. Для республик урок ясен: место в Европе теперь значит место за столом, который стал ещё более закрытым."),
 ("1992.4.5","Sarajevo Under Fire","Gunfire breaks up a peace demonstration in front of the parliament. Barricades appear across the city and the surrounding hills fill with artillery. What begins as a standoff turns into a siege.",
  "Сараево под огнём","Выстрелы разгоняют мирную демонстрацию перед парламентом. По всему городу появляются баррикады, а окружающие холмы заполняются артиллерией. То, что начиналось как противостояние, превращается в осаду."),
 ("1992.4.26","A Smaller Yugoslavia","Serbia and Montenegro proclaim a new federal state and claim to be the legal continuation of the old one. Most capitals refuse to accept the claim, and the question of who inherits the old seat, treaties and debts becomes a matter for lawyers and diplomats.",
  "Меньшая Югославия","Сербия и Черногория провозглашают новое федеративное государство и объявляют его правопреемником прежнего. Большинство столиц отказывается принять это заявление, и вопрос о том, кто наследует прежнее место, договоры и долги, переходит к юристам и дипломатам."),
 ("1992.7.24","The Barcelona Games","The summer Olympics open, and for the first time the new states march under their own flags. Athletes from Serbia and Montenegro compete as independent participants under UN sanctions. Sport has become one more place where the breakup shows.",
  "Игры в Барселоне","Открываются летние Олимпийские игры, и впервые новые государства выходят под собственными флагами. Спортсмены из Сербии и Черногории выступают как независимые участники из-за санкций ООН. Спорт стал ещё одним местом, где виден распад."),
]

# ------------------------------------------------------------------ inflation ideas
IDEAS = {
 "YGwarW_inflation_rising": ("generic_production_bonus", "consumer_goods_factor = 0.04 stability_factor = -0.02",
   "Rising Prices","Wages buy a little less each month. Nobody is panicking yet, but every household has started counting.",
   "Растущие цены","Зарплата с каждым месяцем покупает чуть меньше. Паники ещё нет, но каждая семья уже начала считать."),
 "YGwarW_inflation_severe": ("generic_production_bonus", "consumer_goods_factor = 0.08 stability_factor = -0.05 political_power_factor = -0.05 production_factory_max_efficiency_factor = -0.05",
   "Severe Inflation","Prices are changed twice a day. Savings are worthless, workers are paid in kind where they can be, and queues form outside every shop.",
   "Сильная инфляция","Цены меняют дважды в день. Сбережения обесценились, где возможно, рабочим платят натурой, а у каждого магазина стоят очереди."),
 "YGwarW_hyperinflation": ("generic_manpower_bonus", "consumer_goods_factor = 0.15 stability_factor = -0.1 political_power_factor = -0.1 war_support_factor = -0.08 production_factory_max_efficiency_factor = -0.1",
   "Hyperinflation","The currency is worth less than the paper it is printed on. Barter and foreign cash replace the dinar, and the state has lost control of its own economy.",
   "Гиперинфляция","Деньги стоят меньше бумаги, на которой напечатаны. Бартер и иностранная валюта вытесняют динар, а государство потеряло контроль над собственной экономикой."),
}
TIERS = [("YGwarW_inflation_rising", 30, 59), ("YGwarW_inflation_severe", 60, 84), ("YGwarW_hyperinflation", 85, 100)]

# ------------------------------------------------------------------ decisions
DEC = [
 ("YGwarW_price_controls", "decision_generic_political_pressure", "visible_rule", "check_variable = { YGwar_inflation > 14 }", 40, 45,
  infl(-7) + "\n\t\t\tadd_stability = -0.01",
  "Price Controls","Freeze the prices of bread, fuel and rent by decree. Inflation slows, but shelves empty faster and shopkeepers are not pleased.",
  "Контроль над ценами","Заморозить цены на хлеб, топливо и аренду указом. Инфляция замедляется, но полки пустеют быстрее, а торговцы недовольны."),
 ("YGwarW_austerity", "decision_generic_political_pressure", "visible_rule", "check_variable = { YGwar_inflation > 24 }", 60, 90,
  infl(-10) + "\n\t\t\tadd_stability = -0.03",
  "Austerity Package","Cut subsidies and public spending, hold wages down and close the printing press. It works, and the workers remember who did it.",
  "Пакет жёсткой экономии","Сократить субсидии и бюджетные расходы, заморозить зарплаты и остановить печатный станок. Это работает, а рабочие запомнят, кто это сделал."),
 ("YGwarW_print_money", "decision_generic_military_pressure", "visible_rule", "check_variable = { YGwar_inflation < 95 }", 0, 60,
  infl(10) + "\n\t\t\tadd_war_support = 0.02\n\t\t\tadd_stability = 0.02",
  "Print Money for Wages","Pay wages and pensions on time by running the press. Everyone is happy this month, and prices explain the rest next month.",
  "Напечатать деньги на зарплаты","Выплатить зарплаты и пенсии вовремя, запустив печатный станок. В этом месяце все довольны, а остальное объяснят цены в следующем."),
 ("YGwarW_currency_reform", "decision_generic_political_pressure", "reform", "check_variable = { YGwar_inflation > 39 }\n\t\t\tNOT = { has_country_flag = YGwarW_reform_done }", 150, 0,
  "set_variable = { YGwar_inflation = 12 }\n\t\t\tset_country_flag = YGwarW_reform_done\n\t\t\tadd_stability = 0.05\n\t\t\tadd_political_power = 25",
  "Currency Reform","Replace the dinar with a new currency pegged to the German mark. Painful, drastic and, if it holds, the only thing that really ends the spiral. Can be done once.",
  "Денежная реформа","Заменить динар новой валютой, привязанной к немецкой марке. Болезненно, радикально и, если выдержит, единственное, что действительно остановит спираль. Можно провести один раз."),
]

TAGS = [("YUG","1990.12.1",""),("SER","1991.6.1","has_country_flag = YGwar_SER_emerged"),("MNT","1991.6.1","has_country_flag = YGwar_MNT_emerged")]

def main():
    ev = ["# YGwar - World News + Dinar Inflation (GENERATED by tools/build_world_wallet.py). Namespaces YGwarN, YGwarW.",
          "add_namespace = YGwarN", "add_namespace = YGwarW", ""]
    en = ["l_english:"]; ru = ["l_russian:"]
    # news
    for i, (d, te, de, tr, dr) in enumerate(NEWS, 1):
        eid = f"YGwarN.{i}"
        ev.append(f"""news_event = {{
\tid = {eid}
\ttitle = {eid}.t
\tdesc = {eid}.d
\tpicture = GFX_report_event_unrest_in_city
\tmajor = yes
\tfire_only_once = yes
\ttrigger = {{
\t\tOR = {{ tag = YUG tag = SER }}
\t\tdate > {d}
\t}}
\tmean_time_to_happen = {{ days = 1 }}
\toption = {{
\t\tname = {eid}.a
\t}}
}}
""")
        en += [f' {eid}.t:0 "{te}"', f' {eid}.d:0 "{de}"', f' {eid}.a:0 "Read on"']
        ru += [f' {eid}.t:0 "{tr}"', f' {eid}.d:0 "{dr}"', f' {eid}.a:0 "Читать дальше"']
    # starters
    sid = 10
    for tag, date, extra in TAGS:
        sid += 1
        gate = f"tag = {tag}" + (f"\n\t\t{extra}" if extra else "")
        ev.append(f"""country_event = {{
\tid = YGwarW.{sid}
\thidden = yes
\tfire_only_once = yes
\ttrigger = {{
\t\t{gate}
\t\tdate > {date}
\t\tNOT = {{ has_country_flag = YGwarW_started }}
\t}}
\tmean_time_to_happen = {{ days = 2 }}
\timmediate = {{
\t\tset_country_flag = YGwarW_started
\t\tset_variable = {{ YGwar_inflation = 5 }}
\t\tcountry_event = {{ id = YGwarW.1 days = 30 }}
\t}}
}}
""")
    # monthly loop
    tier_fx = []
    for idea, lo, hi in TIERS:
        tier_fx.append(f"""\t\tif = {{
\t\t\tlimit = {{
\t\t\t\tcheck_variable = {{ YGwar_inflation > {lo-1} }}
\t\t\t\tcheck_variable = {{ YGwar_inflation < {hi+1} }}
\t\t\t\tNOT = {{ has_idea = {idea} }}
\t\t\t}}
\t\t\tadd_ideas = {idea}
\t\t}}
\t\tif = {{
\t\t\tlimit = {{
\t\t\t\thas_idea = {idea}
\t\t\t\tOR = {{
\t\t\t\t\tcheck_variable = {{ YGwar_inflation < {lo} }}
\t\t\t\t\tcheck_variable = {{ YGwar_inflation > {hi} }}
\t\t\t\t}}
\t\t\t}}
\t\t\tremove_ideas = {idea}
\t\t}}""")
    ev.append(f"""# Monthly inflation tick. Re-schedules itself; a country that stops existing ends the loop.
country_event = {{
\tid = YGwarW.1
\thidden = yes
\tis_triggered_only = yes
\timmediate = {{
\t\t{infl(2)}
\t\tif = {{
\t\t\tlimit = {{
\t\t\t\tOR = {{
\t\t\t\t\thas_country_flag = YGwarI_SER_sanctions_done
\t\t\t\t\thas_country_flag = YGwarI_MNT_sanctions_done
\t\t\t\t}}
\t\t\t}}
\t\t\t{infl(4)}
\t\t}}
\t\tif = {{
\t\t\tlimit = {{ has_war = yes }}
\t\t\t{infl(2)}
\t\t}}
\t\tif = {{
\t\t\tlimit = {{ has_completed_focus = YUG_fight_inflation }}
\t\t\t{infl(-1)}
\t\t}}
\t\tif = {{
\t\t\tlimit = {{ has_country_flag = YGwarW_reform_done }}
\t\t\t{infl(-1)}
\t\t}}
{chr(10).join(tier_fx)}
\t\tif = {{
\t\t\tlimit = {{
\t\t\t\tcheck_variable = {{ YGwar_inflation > 59 }}
\t\t\t\tNOT = {{ has_country_flag = YGwarW_severe_seen }}
\t\t\t}}
\t\t\tset_country_flag = YGwarW_severe_seen
\t\t\tcountry_event = {{ id = YGwarW.2 }}
\t\t}}
\t\tif = {{
\t\t\tlimit = {{
\t\t\t\tcheck_variable = {{ YGwar_inflation > 84 }}
\t\t\t\tNOT = {{ has_country_flag = YGwarW_hyper_seen }}
\t\t\t}}
\t\t\tset_country_flag = YGwarW_hyper_seen
\t\t\tcountry_event = {{ id = YGwarW.3 }}
\t\t}}
\t\tcountry_event = {{ id = YGwarW.1 days = 30 }}
\t}}
}}

country_event = {{
\tid = YGwarW.2
\ttitle = YGwarW.2.t
\tdesc = YGwarW.2.d
\tpicture = GFX_report_event_generic_factory
\tis_triggered_only = yes
\toption = {{
\t\tname = YGwarW.2.a
\t\t{infl(-6)}
\t\tadd_stability = 0.01
\t}}
\toption = {{
\t\tname = YGwarW.2.b
\t\t{infl(8)}
\t\tadd_political_power = 60
\t\tadd_stability = 0.02
\t}}
}}

country_event = {{
\tid = YGwarW.3
\ttitle = YGwarW.3.t
\tdesc = YGwarW.3.d
\tpicture = GFX_report_event_unrest_in_city
\tis_triggered_only = yes
\toption = {{
\t\tname = YGwarW.3.a
\t\tset_variable = {{ YGwar_inflation = 30 }}
\t\tset_country_flag = YGwarW_reform_done
\t\tadd_stability = 0.04
\t\tadd_political_power = -50
\t}}
\toption = {{
\t\tname = YGwarW.3.b
\t\t{infl(5)}
\t\tadd_war_support = -0.03
\t}}
}}
""")
    en += [' YGwarW.2.t:0 "Shelves Run Empty"', ' YGwarW.2.d:0 "Prices have outrun wages for months, and now the shops have simply stopped restocking. Queues start at dawn. The finance ministry offers two ways forward and neither is popular."',
           ' YGwarW.2.a:0 "Freeze prices by decree"', ' YGwarW.2.b:0 "Print money to pay wages"',
           ' YGwarW.3.t:0 "Worth Less Than Lunch"', ' YGwarW.3.d:0 "A monthly salary now buys a day of food. Foreign currency changes hands in every street, and the central bank is printing notes faster than it can number them. The government has to choose between a drastic reform and waiting for the system to collapse on its own."',
           ' YGwarW.3.a:0 "Declare an emergency currency reform"', ' YGwarW.3.b:0 "Ride it out"']
    ru += [' YGwarW.2.t:0 "Пустеют полки"', ' YGwarW.2.d:0 "Цены уже много месяцев обгоняют зарплаты, а теперь магазины просто перестали пополнять запасы. Очереди начинаются на рассвете. Министерство финансов предлагает два пути, и ни один из них не популярен."',
           ' YGwarW.2.a:0 "Заморозить цены указом"', ' YGwarW.2.b:0 "Напечатать деньги на зарплаты"',
           ' YGwarW.3.t:0 "Дешевле обеда"', ' YGwarW.3.d:0 "Месячная зарплата теперь покупает еды на один день. Иностранная валюта переходит из рук в руки на каждой улице, а центральный банк печатает банкноты быстрее, чем успевает их нумеровать. Правительству придётся выбирать между радикальной реформой и ожиданием, пока система рухнет сама."',
           ' YGwarW.3.a:0 "Объявить срочную денежную реформу"', ' YGwarW.3.b:0 "Переждать"']
    en.append(' YGwar_inflation:0 "Inflation level"'); ru.append(' YGwar_inflation:0 "Уровень инфляции"')
    # ideas
    ideas = ["# YGwar - inflation tiers (GENERATED by tools/build_world_wallet.py).", "ideas = {", "\tcountry = {"]
    for k, (pic, mod, ten, tde, rn, rd) in IDEAS.items():
        ideas.append(f"\t\t{k} = {{\n\t\t\tpicture = {pic}\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {mod} }}\n\t\t}}")
        en += [f' {k}:0 "{ten}"', f' {k}_desc:0 "{tde}"']; ru += [f' {k}:0 "{rn}"', f' {k}_desc:0 "{rd}"']
    ideas += ["\t}", "}", ""]
    # category + decisions
    cat = """YGwar_economy_category = {
\ticon = decision_category_generic
\tpriority = 70
\tallowed = { always = yes }
\tvisible = { has_country_flag = YGwarW_started }
}
"""
    en += [' YGwar_economy_category:0 "The Dinar and the Budget"', ' YGwar_economy_category_desc:0 "Inflation is tracked on a scale of 0 to 100. It creeps up every month, faster under sanctions and war, and each stage costs the economy more."']
    ru += [' YGwar_economy_category:0 "Динар и бюджет"', ' YGwar_economy_category_desc:0 "Инфляция измеряется по шкале от 0 до 100. Она растёт каждый месяц, быстрее при санкциях и войне, и каждая стадия дороже обходится экономике."']
    dec = ["YGwar_economy_category = {", ""]
    for key, icon, kind, avail, cost, cd, eff, ten, tde, rn, rd in DEC:
        costline = f"\t\tcost = {cost}\n" if cost else ""
        cdline = f"\t\tdays_re_enable = {cd}\n" if cd else ""
        dec.append(f"""\t{key} = {{
\t\ticon = {icon}
\t\tpriority = 5
\t\tallowed = {{ always = yes }}
\t\tvisible = {{ has_country_flag = YGwarW_started }}
\t\tavailable = {{
\t\t\t{avail}
\t\t}}
{costline}{cdline}\t\tcomplete_effect = {{
\t\t\t{eff}
\t\t}}
\t}}
""")
        en += [f' {key}:0 "{ten}"', f' {key}_desc:0 "{tde}"']; ru += [f' {key}:0 "{rn}"', f' {key}_desc:0 "{rd}"']
    dec.append("}")
    def w(path, text, bom=False):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=("utf-8-sig" if bom else "utf-8"), newline="\n") as f: f.write(text)
    w(os.path.join(ROOT, "events/YGwar_world_events.txt"), "\n".join(ev))
    w(os.path.join(ROOT, "common/ideas/YGwar_inflation_ideas.txt"), "\n".join(ideas))
    w(os.path.join(ROOT, "common/decisions/categories/YGwar_economy_categories.txt"), cat)
    w(os.path.join(ROOT, "common/decisions/YGwar_economy_decisions.txt"), "\n".join(dec) + "\n")
    w(os.path.join(ROOT, "localisation/english/YGwar_world_l_english.yml"), "\n".join(en) + "\n", True)
    w(os.path.join(ROOT, "localisation/russian/YGwar_world_l_russian.yml"), "\n".join(ru) + "\n", True)
    print(len(NEWS), "news,", len(DEC), "decisions,", len(IDEAS), "ideas")
main()
