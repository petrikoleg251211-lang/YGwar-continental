#!/usr/bin/env python3
# Generates the "International Pressure" package: events/YGwar_intl_events.txt,
# common/ideas/YGwar_intl_ideas.txt and en/ru localisation. Namespace YGwarI.
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAGS = ["YUG","SVN","CRO","BOS","SER","MNT","MAC","VOJ","KOS","RSB","RSK","HRZ"]
def gate(tag):
    return "tag = YUG" if tag == "YUG" else f"tag = {tag}\n\t\thas_country_flag = YGwar_{tag}_emerged"

CLAMP = "clamp_variable = { var = federation_cohesion min = 0 max = 100 }"
def coh(v): return f"add_to_variable = {{ federation_cohesion = {v} }} {CLAMP}"

IDEAS = {  # key: (picture, modifier, en name, en desc, ru name, ru desc)
 "YGwarI_embargo_strict": ("generic_production_bonus",
   "production_factory_max_efficiency_factor = -0.05 stability_factor = 0.03",
   "Observing the Arms Embargo", "Resolution 713 is respected on paper. Factories lose spare parts and foreign contracts, but diplomats are grateful.",
   "Соблюдение оружейного эмбарго", "Резолюция 713 соблюдается на бумаге. Заводы теряют запчасти и контракты, но дипломаты довольны."),
 "YGwarI_embargo_grey": ("generic_manpower_bonus",
   "production_factory_max_efficiency_factor = -0.02 political_power_factor = -0.1 army_attack_factor = 0.02",
   "Grey Arms Market", "Weapons arrive through intermediaries and old friends. It works, and every exposed shipment costs prestige.",
   "Серый рынок оружия", "Оружие идёт через посредников и старых друзей. Это работает, а каждая раскрытая поставка стоит престижа."),
 "YGwarI_recognized": ("generic_pp_unity_bonus",
   "political_power_factor = 0.08 stability_factor = 0.03",
   "Recognised State", "Foreign capitals have opened embassies. Credit, trade and legitimacy follow.",
   "Признанное государство", "Иностранные столицы открыли посольства. Следом идут кредиты, торговля и легитимность."),
 "YGwarI_un_seat": ("generic_pp_unity_bonus",
   "political_power_factor = 0.05 war_support_factor = 0.03",
   "A Seat at the United Nations", "The flag stands in front of the General Assembly. Neighbours now think twice before ignoring the state.",
   "Место в ООН", "Флаг стоит перед Генеральной Ассамблеей. Соседи теперь дважды подумают, прежде чем игнорировать это государство."),
 "YGwarI_sanctions_defiance": ("generic_manpower_bonus",
   "consumer_goods_factor = 0.06 war_support_factor = 0.05 stability_factor = -0.02",
   "Defiance Under Sanctions", "Shelves empty out and the nation closes ranks. Hardship feeds both resolve and resentment.",
   "Вызов санкциям", "Полки пустеют, нация сплачивается. Лишения питают и решимость, и недовольство."),
 "YGwarI_sanctions_relief": ("generic_production_bonus",
   "consumer_goods_factor = 0.03 political_power_factor = 0.04",
   "Seeking Sanctions Relief", "Quiet talks with Brussels and Moscow soften the worst effects of the embargo.",
   "Смягчение санкций", "Тихие переговоры с Брюсселем и Москвой смягчают худшие последствия эмбарго."),
 "YGwarI_ceasefire_line": ("generic_manpower_bonus",
   "army_defence_factor = 0.05 stability_factor = 0.02",
   "Blue Helmets on the Line", "UN troops sit between the armies. The front is frozen, and everyone uses the pause to dig in.",
   "Голубые каски на линии", "Войска ООН стоят между армиями. Фронт заморожен, и все используют паузу, чтобы укрепиться."),
 "YGwarI_airlift": ("generic_production_bonus",
   "stability_factor = 0.04 consumer_goods_factor = -0.02",
   "The Humanitarian Airlift", "Transports land under fire with food and medicine. The world is watching, and so is every gunner on the hills.",
   "Гуманитарный воздушный мост", "Транспорты садятся под огнём с едой и лекарствами. Мир наблюдает, как и каждый наводчик на холмах."),
}

EV = []  # dicts: id, tag, extra_trigger, mtth, pic, t,d,a,b (en), ru versions, effA, effB
def add(tag, key, date, mtth, pic, en, ru, effA, effB):
    EV.append(dict(tag=tag, key=key, date=date, mtth=mtth, pic=pic, en=en, ru=ru, a=effA, b=effB))

# --- A. UNSC 713 arms embargo, all twelve tags -------------------------------------------
for tag in TAGS:
    add(tag, "embargo", "1991.9.25", 3, "GFX_report_event_generic_factory",
        ("The Embargo of Resolution 713",
         "The Security Council has imposed a general arms embargo on all of Yugoslavia. It binds everyone on paper, but the arsenals are not equal, and everyone knows it.",
         "Observe the embargo and bank the goodwill", "Open the grey channels"),
        ("Эмбарго по резолюции 713",
         "Совет Безопасности ввёл всеобщее оружейное эмбарго на всю Югославию. На бумаге оно связывает всех, но арсеналы неравны, и все это знают.",
         "Соблюдать эмбарго и копить доверие", "Открыть серые каналы"),
        "add_political_power = 40\n\t\tadd_ideas = YGwarI_embargo_strict",
        "add_ideas = YGwarI_embargo_grey\n\t\tadd_stability = -0.01")

# --- B. Badinter commission for the federation --------------------------------------------
add("YUG", "badinter", "1991.11.29", 5, "GFX_report_event_unrest_in_city",
    ("The Badinter Opinion",
     "The EC arbitration commission has declared that the federation is in a process of dissolution. In Belgrade the opinion is called a foreign verdict; in the republics it is read as permission.",
     "Contest the opinion in every forum", "Accept it and negotiate the terms"),
    ("Заключение Бадинтера",
     "Арбитражная комиссия ЕС заявила, что федерация находится в процессе распада. В Белграде заключение называют иностранным приговором, в республиках читают его как разрешение.",
     "Оспаривать заключение на всех площадках", "Принять его и вести переговоры об условиях"),
    "add_political_power = 30\n\t\t" + coh(2),
    "add_stability = 0.02\n\t\t" + coh(-4))

# --- C. Recognition by Germany and the EC -------------------------------------------------
for tag, name_en, name_ru in (("SVN","Slovenia","Словении"),("CRO","Croatia","Хорватии")):
    add(tag, "recog", "1991.12.15", 4, "GFX_report_event_unrest_in_city",
        ("Bonn Moves First",
         f"Germany is ready to recognise {name_en} before the rest of the Community. Some partners warn that it will make a negotiated settlement harder; the government in {name_en} sees no reason to wait.",
         "Welcome recognition at once", "Ask for guarantees for minorities first"),
        (f"Бонн идёт первым",
         f"Германия готова признать {name_ru} раньше остальных стран Сообщества. Некоторые партнёры предупреждают, что это затруднит мирное урегулирование, но правительство не видит причин ждать.",
         "Немедленно приветствовать признание", "Сначала потребовать гарантий для меньшинств"),
        "add_political_power = 75\n\t\tadd_stability = 0.04\n\t\tadd_ideas = YGwarI_recognized",
        "add_political_power = 40\n\t\tadd_stability = 0.02\n\t\tadd_war_support = -0.02")
add("BOS", "recog", "1992.4.6", 4, "GFX_report_event_unrest_in_city",
    ("The Referendum and the Recognition",
     "After the referendum on independence, the European Community and the United States recognise Bosnia and Herzegovina. The same week, barricades go up in the capital.",
     "Take the recognition and appeal for protection", "Take the recognition and mobilise quietly"),
    ("Референдум и признание",
     "После референдума о независимости Европейское сообщество и США признают Боснию и Герцеговину. В ту же неделю в столице вырастают баррикады.",
     "Принять признание и просить защиты", "Принять признание и тихо мобилизоваться"),
    "add_political_power = 60\n\t\tadd_stability = 0.03\n\t\tadd_ideas = YGwarI_recognized",
    "add_political_power = 25\n\t\tadd_war_support = 0.05\n\t\tadd_ideas = YGwarI_recognized")

# --- D. Vance plan ceasefire ---------------------------------------------------------------
for tag, en_t, ru_t in (("CRO","Zagreb","Загреб"),("RSK","Knin","Книн"),("SER","Belgrade","Белград")):
    add(tag, "vance", "1992.1.2", 4, "GFX_report_event_unrest_in_city",
        ("The Vance Plan",
         f"A ceasefire signed under UN auspices would freeze the front lines and bring peacekeepers into the contested districts. {en_t} is split between those who want the pause and those who want the ground.",
         "Accept the ceasefire and the peacekeepers", "Stall and keep the initiative"),
        ("План Венса",
         f"Прекращение огня под эгидой ООН заморозит линии фронта и приведёт миротворцев в спорные районы. {ru_t} разделён между теми, кто хочет паузы, и теми, кто хочет земли.",
         "Принять перемирие и миротворцев", "Тянуть время и сохранять инициативу"),
        "add_political_power = 50\n\t\tadd_stability = 0.03\n\t\tadd_ideas = YGwarI_ceasefire_line",
        "add_war_support = 0.05\n\t\tadd_stability = -0.03")

# --- E. UN membership -----------------------------------------------------------------------
for tag, en_n, ru_n in (("SVN","Slovenia","Словения"),("CRO","Croatia","Хорватия"),("BOS","Bosnia and Herzegovina","Босния и Герцеговина")):
    add(tag, "un", "1992.5.22", 3, "GFX_report_event_unrest_in_city",
        ("A Seat in New York",
         f"The General Assembly admits {en_n} to the United Nations. The flag goes up on the East River, and the diplomats suddenly have something to defend.",
         "Make the most of the seat", "Use it to demand arms and protection"),
        (f"Место в Нью-Йорке",
         f"Генеральная Ассамблея принимает в ООН новое государство: {ru_n}. Флаг поднимают на Ист-Ривер, и у дипломатов появляется, что защищать.",
         "Использовать место по максимуму", "Требовать оружия и защиты"),
        "add_political_power = 50\n\t\tadd_ideas = YGwarI_un_seat",
        "add_political_power = 25\n\t\tadd_war_support = 0.04\n\t\tadd_ideas = YGwarI_un_seat")

# --- F. Sanctions on the rump federation -------------------------------------------------
for tag, ru_t in (("SER","Сербия"),("MNT","Черногория")):
    en_t = {"SER":"Serbia","MNT":"Montenegro"}[tag]
    add(tag, "sanctions", "1992.5.30", 3, "GFX_report_event_generic_factory",
        ("Sanctions Fall",
         f"The Security Council votes for a trade, fuel and financial embargo against the remaining federation. {en_t} will feel it in the shops before it feels it at the front.",
         "Defy the embargo and rally the nation", "Seek relief through quiet diplomacy"),
        ("Санкции введены",
         f"Совет Безопасности голосует за торговое, топливное и финансовое эмбарго против оставшейся федерации. Первой его почувствует не армия, а торговля: {ru_t} узнает об этом в магазинах.",
         "Бросить вызов эмбарго и сплотить нацию", "Искать смягчения тихой дипломатией"),
        "add_ideas = YGwarI_sanctions_defiance",
        "add_political_power = 30\n\t\tadd_ideas = YGwarI_sanctions_relief")

# --- G. Sarajevo airlift ----------------------------------------------------------------------
add("BOS", "airlift", "1992.7.2", 6, "GFX_report_event_generic_factory",
    ("The Airport Opens",
     "Under a UN arrangement, transport aircraft begin landing at the airport with food and medicine. Every landing is a negotiation, and every negotiation is hostage to the guns around it.",
     "Protect the corridor at any cost", "Use the pause to rebuild the defences"),
    ("Аэропорт открыт",
     "По договорённости с ООН транспортные самолёты начинают садиться в аэропорту с едой и лекарствами. Каждая посадка — это переговоры, а каждые переговоры зависят от орудий вокруг.",
     "Защищать коридор любой ценой", "Использовать паузу, чтобы восстановить оборону"),
    "add_political_power = 30\n\t\tadd_ideas = YGwarI_airlift",
    "add_war_support = 0.04\n\t\tadd_stability = 0.02")

def main():
    out = ["# YGwar - International Pressure package (GENERATED by tools/build_intl_pressure.py). Namespace YGwarI.",
           "# Each event is tag-specific and gated by date; recognition/UN/sanctions events also need the tag's _emerged flag.",
           "add_namespace = YGwarI", ""]
    en = ["l_english:"]; ru = ["l_russian:"]
    n = 0
    for e in EV:
        n += 1
        eid = f"YGwarI.{n}"
        flag = f"YGwarI_{e['tag']}_{e['key']}_done"
        out.append(f"""country_event = {{
\tid = {eid}
\ttitle = {eid}.t
\tdesc = {eid}.d
\tpicture = {e['pic']}
\tfire_only_once = yes
\ttrigger = {{
\t\t{gate(e['tag'])}
\t\tdate > {e['date']}
\t\tNOT = {{ has_country_flag = {flag} }}
\t}}
\tmean_time_to_happen = {{ days = {e['mtth']} }}
\timmediate = {{
\t\tset_country_flag = {flag}
\t}}
\toption = {{
\t\tname = {eid}.a
\t\t{e['a']}
\t}}
\toption = {{
\t\tname = {eid}.b
\t\t{e['b']}
\t}}
}}
""")
        for lst, tx in ((en, e['en']), (ru, e['ru'])):
            lst += [f' {eid}.t:0 "{tx[0]}"', f' {eid}.d:0 "{tx[1]}"', f' {eid}.a:0 "{tx[2]}"', f' {eid}.b:0 "{tx[3]}"']
    ideas = ["# YGwar - International Pressure national spirits (GENERATED by tools/build_intl_pressure.py).", "ideas = {", "\tcountry = {"]
    for k, (pic, mod, ten, tde, rn, rd) in IDEAS.items():
        ideas.append(f"\t\t{k} = {{\n\t\t\tpicture = {pic}\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {mod} }}\n\t\t}}")
        en += [f' {k}:0 "{ten}"', f' {k}_desc:0 "{tde}"']
        ru += [f' {k}:0 "{rn}"', f' {k}_desc:0 "{rd}"']
    ideas += ["\t}", "}", ""]
    def w(path, text, bom=False):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding=("utf-8-sig" if bom else "utf-8"), newline="\n") as f: f.write(text)
    w(os.path.join(ROOT, "events/YGwar_intl_events.txt"), "\n".join(out))
    w(os.path.join(ROOT, "common/ideas/YGwar_intl_ideas.txt"), "\n".join(ideas))
    w(os.path.join(ROOT, "localisation/english/YGwar_intl_l_english.yml"), "\n".join(en) + "\n", True)
    w(os.path.join(ROOT, "localisation/russian/YGwar_intl_l_russian.yml"), "\n".join(ru) + "\n", True)
    print(n, "events,", len(IDEAS), "ideas")
main()
