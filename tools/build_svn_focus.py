# -*- coding: utf-8 -*-
# Slovenia pilot: new 15-focus tree (short, story-driven), 3 ideas, 3 events, en/ru loc.
# Also removes the old generated SVN tree from common/national_focus/YGwar_republic_focus.txt (idempotent).
import os,re
OUT=os.environ.get("OUT",".")
IC={"n":"GFX_goal_generic_national_unity","c":"GFX_goal_generic_construct_civilian","p":"GFX_goal_generic_political_pressure","m":"GFX_goal_generic_construct_military","a":"GFX_goal_generic_army_doctrines","w":"GFX_goal_generic_major_war","t":"GFX_goal_generic_demand_territory"}
# id, icon, x, y, cost, prereq(list of lists: each inner list = one OR-group line), excl, reward lines, en name, en desc, ru name, ru desc
F=[
("demos_coalition","n",0,0,2,[],[],["add_stability = 0.05","add_political_power = 50"],
 "The DEMOS Coalition","Six parties that agree on one thing: the republic must have its own say. Make the coalition govern, not just win.",
 "Коалиция ДЕМОС","Шесть партий, согласных в одном: у республики должен быть собственный голос. Пусть коалиция управляет, а не только побеждает."),
("msns_plan","m",-3,1,3,[["demos_coalition"]],[],["add_ideas = SVN_msns_network","YGwar_build_mil = yes","country_event = { id = YGwarS.1 days = 2 }"],
 "Maneuver Structure of National Protection","Territorial Defence depots are quietly reorganised into a network the federal command cannot see.",
 "Манёвренная структура народной защиты","Склады территориальной обороны тихо перестраиваются в сеть, которую федеральное командование не видит."),
("blockade","m",-4,2,2,[["msns_plan"]],["safe_passage"],["add_war_support = 0.05","add_stability = -0.02","country_event = { id = YGwarS.2 days = 2 }"],
 "Blockade the Barracks","Surround the federal garrisons with roadblocks and trucks. No shots, only a very large traffic jam.",
 "Блокада казарм","Окружить федеральные гарнизоны блокпостами и грузовиками. Ни одного выстрела, только очень большая пробка."),
("safe_passage","p",-2,2,2,[["msns_plan"]],["blockade"],["add_stability = 0.04","add_political_power = 40"],
 "Safe Passage for the Garrisons","Offer the garrisons a way out before anyone has to find out how a siege works.",
 "Безопасный проход для гарнизонов","Предложить гарнизонам выход раньше, чем кому-то придётся узнать, как устроена осада."),
("brioni","p",-3,3,2,[["blockade","safe_passage"]],[],["add_political_power = 60","add_stability = 0.02"],
 "The Brioni Moratorium","Accept a pause in exchange for the time to finish the job.",
 "Бриони-мораторий","Согласиться на паузу в обмен на время, чтобы довести дело до конца."),
("last_soldier","w",-3,4,3,[["brioni"]],[],["add_manpower = 6000","YGwar_build_mil = yes","add_war_support = 0.03"],
 "The Last Soldier Leaves","The final federal unit boards its ship at the port. The ceremony is very short.",
 "Последний солдат уходит","Последняя федеральная часть поднимается на корабль в порту. Церемония очень короткая."),
("plebiscite","n",0,1,2,[["demos_coalition"]],[],["add_stability = 0.08","add_political_power = 30"],
 "The December Plebiscite","Nine voters in ten say yes. Nobody can claim to have misunderstood the question.",
 "Декабрьский плебисцит","Девять из десяти избирателей отвечают «да». Никто не сможет сказать, что не понял вопрос."),
("envoys","p",0,2,2,[["plebiscite"]],[],["add_political_power = 40"],
 "Envoys to Vienna and Bonn","A small delegation with a very large folder of statistics.",
 "Посланники в Вену и Бонн","Небольшая делегация с очень толстой папкой статистики."),
("recognition","p",0,3,3,[["envoys"],["brioni"]],[],["add_political_power = 80","add_stability = 0.03","country_event = { id = YGwarS.3 days = 2 }"],
 "The Recognition Drive","One capital at a time. The first is the hardest; the rest only look like they follow.",
 "Кампания признания","Столица за столицей. Первая даётся тяжелее всего, остальные лишь кажутся последователями."),
("constitution","n",0,4,3,[["recognition"]],[],["add_stability = 0.05","add_political_power = 30"],
 "The Christmas Constitution","Adopt a constitution in time for the holidays. It is shorter than most people expected.",
 "Рождественская конституция","Принять конституцию к праздникам. Она короче, чем многие ожидали."),
("koper_port","c",3,1,3,[["demos_coalition"]],[],["YGwar_build_civ = yes","add_stability = 0.02"],
 "The Port of Koper","Widen the quays and extend the railway so goods can leave without crossing a federal border.",
 "Порт Копер","Расширить причалы и продлить железную дорогу, чтобы грузы уходили без пересечения федеральной границы."),
("alpe_adria","p",2,2,2,[["koper_port"]],[],["add_ideas = SVN_alpe_adria_ties"],
 "Alpe-Adria Working Community","Regional ties with Austrian, Italian and Hungarian neighbours that no capital has to approve.",
 "Рабочее сообщество Альпы—Адриатика","Региональные связи с австрийскими, итальянскими и венгерскими соседями, которые не требуют одобрения ни одной столицы."),
("appliance_exports","c",4,2,2,[["koper_port"]],[],["YGwar_build_civ = yes","YGwar_build_infra = yes"],
 "Appliance Makers Go West","Washing machines and ovens find new customers across the border.",
 "Производители техники идут на запад","Стиральные машины и плиты находят новых покупателей за границей."),
("tolar","c",3,3,3,[["alpe_adria","appliance_exports"]],[],["add_ideas = SVN_tolar_economy","add_stability = 0.03"],
 "A Currency of Our Own","Print the banknotes in secret, then change the currency over a weekend.",
 "Собственная валюта","Тайно отпечатать банкноты, а потом сменить валюту за выходные."),
("small_state","w",0,5,4,[["constitution"],["last_soldier"],["tolar"]],[],["add_political_power = 100","add_stability = 0.05","add_war_support = 0.03"],
 "A Small State with a Big Voice","Be small and be heard anyway.",
 "Маленькое государство с большим голосом","Быть маленьким и всё равно быть услышанным."),
]
ICON={"demos_coalition":"n","msns_plan":"m","blockade":"m","safe_passage":"p","brioni":"p","last_soldier":"w","plebiscite":"n","envoys":"p","recognition":"p","constitution":"n","koper_port":"c","alpe_adria":"p","appliance_exports":"c","tolar":"c","small_state":"w"}
esc=lambda s:s.replace('"','\\"')
t=["# YGwar - Slovenia focus tree (pilot, GENERATED by tools/build_svn_focus.py). Replaces the old generated SVN tree.","focus_tree = {","\tid = SVN_focus_tree","\tcountry = {","\t\tfactor = 0","\t\tmodifier = { add = 100 tag = SVN }","\t}",""]
en=["l_english:"]; ru=["l_russian:"]
for fid,ic,x,y,cost,pre,ex,rew,en_n,en_d,ru_n,ru_d in F:
    L=[f"\tfocus = {{\n\t\tid = SVN_{fid}\n\t\ticon = {IC[ic]}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = {cost}"]
    for g in pre: L.append("\t\tprerequisite = { "+" ".join(f"focus = SVN_{p}" for p in g)+" }")
    if ex: L.append("\t\tmutually_exclusive = { "+" ".join(f"focus = SVN_{p}" for p in ex)+" }")
    L.append("\t\tai_will_do = { factor = 10 }\n\t\tcompletion_reward = {\n\t\t\t"+"\n\t\t\t".join(rew)+"\n\t\t}\n\t}\n")
    t.append("\n".join(L))
    en+= [f' SVN_{fid}:0 "{esc(en_n)}"',f' SVN_{fid}_desc:0 "{esc(en_d)}"']
    ru+= [f' SVN_{fid}:0 "{esc(ru_n)}"',f' SVN_{fid}_desc:0 "{esc(ru_d)}"']
t.append("}")
open(f"{OUT}/common/national_focus/YGwar_SVN_focus.txt","w",encoding="utf-8",newline="\n").write("\n".join(t)+"\n")

# ideas
I=[("SVN_msns_network","generic_manpower_bonus","army_defence_factor = 0.05 conscription_factor = 0.05","Maneuver Structure","Hidden depots and a trained reserve in every municipality.","Манёвренная структура","Скрытые склады и обученный резерв в каждой общине."),
   ("SVN_alpe_adria_ties","generic_production_bonus","production_speed_buildings_factor = 0.08 political_power_factor = 0.05","Alpe-Adria Ties","Regional partners across three borders.","Связи Альпы—Адриатика","Региональные партнёры по три стороны границы."),
   ("SVN_tolar_economy","generic_pp_unity_bonus","stability_factor = 0.05 consumer_goods_factor = -0.03","The Tolar Economy","A currency that belongs to the state that prints it.","Экономика толара","Валюта, принадлежащая государству, которое её печатает.")]
ide=["# YGwar - Slovenia national spirits (GENERATED by tools/build_svn_focus.py).","ideas = {","\tcountry = {"]
for k,pic,mod,en_n,en_d,ru_n,ru_d in I:
    ide.append(f"\t\t{k} = {{\n\t\t\tpicture = {pic}\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {mod} }}\n\t\t}}")
    en+=[f' {k}:0 "{esc(en_n)}"',f' {k}_desc:0 "{esc(en_d)}"']; ru+=[f' {k}:0 "{esc(ru_n)}"',f' {k}_desc:0 "{esc(ru_d)}"']
ide+=["\t}","}"]
open(f"{OUT}/common/ideas/YGwar_SVN_ideas.txt","w",encoding="utf-8",newline="\n").write("\n".join(ide)+"\n")

# events
E=[("A Truck at the Checkpoint","Federal customs officers stop a truck. The crates are marked as agricultural machinery, but they clink in a suspicious way.","Грузовик на блокпосту","Федеральные таможенники останавливают грузовик. Ящики помечены как сельхозтехника, но звякают подозрительно.",
    ("Insist it is civil-defence gear","Настаивать, что это снаряжение гражданской обороны",["add_political_power = 20","add_war_support = 0.02"]),("Return part of the cargo","Вернуть часть груза",["add_stability = 0.03"])),
   ("The Barracks Standoff","A garrison commander asks the roadblock crew for coffee instead of surrender. Neither side knows what happens next.","Противостояние у казарм","Командир гарнизона просит у охраны блокпоста кофе вместо сдачи. Ни одна из сторон не знает, что будет дальше.",
    ("Hold firm, no shots","Стоять твёрдо, без выстрелов",["add_war_support = 0.03","add_political_power = 30"]),("Open a back channel to the commander","Открыть тайный канал связи с командиром",["add_stability = 0.03","add_political_power = 15"])),
   ("A Call from Bonn","A foreign ministry offers to speak up for the republic, on one condition: a calm timetable.","Звонок из Бонна","Министерство иностранных дел предлагает выступить в поддержку республики при одном условии: спокойный график.",
    ("Agree to a ceasefire timetable","Согласиться на график прекращения огня",["add_political_power = 40","add_stability = 0.02"]),("Insist on recognition first","Потребовать сначала признания",["add_war_support = 0.03","add_political_power = 20"]))]
ev=["# YGwar - Slovenia focus events (GENERATED by tools/build_svn_focus.py).","add_namespace = YGwarS",""]
for i,(et,ed,rt,rd,a,b) in enumerate(E,1):
    eid=f"YGwarS.{i}"
    def opt(ch,o): return f"\toption = {{\n\t\tname = {eid}.{ch}\n\t\t"+"\n\t\t".join(o[2])+"\n\t}\n"
    ev.append(f"country_event = {{\n\tid = {eid}\n\ttitle = {eid}.t\n\tdesc = {eid}.d\n\tpicture = GFX_report_event_unrest_in_city\n\tis_triggered_only = yes\n{opt('a',a)}{opt('b',b)}}}\n")
    en+=[f' {eid}.t:0 "{esc(et)}"',f' {eid}.d:0 "{esc(ed)}"',f' {eid}.a:0 "{esc(a[0])}"',f' {eid}.b:0 "{esc(b[0])}"']
    ru+=[f' {eid}.t:0 "{esc(rt)}"',f' {eid}.d:0 "{esc(rd)}"',f' {eid}.a:0 "{esc(a[1])}"',f' {eid}.b:0 "{esc(b[1])}"']
open(f"{OUT}/events/YGwar_SVN_events.txt","w",encoding="utf-8",newline="\n").write("\n".join(ev)+"\n")
for lang,L,fn in (("english",en,"YGwar_SVN_focus_l_english.yml"),("russian",ru,"YGwar_SVN_focus_l_russian.yml")):
    open(f"{OUT}/localisation/{lang}/{fn}","w",encoding="utf-8-sig",newline="\n").write("\n".join(L)+"\n")

# remove old SVN tree from the generated republic file (idempotent)
p=f"{OUT}/common/national_focus/YGwar_republic_focus.txt"
s=open(p,encoding="utf-8",newline="").read()
m=re.search(r"focus_tree = \{\s*id = SVN_focus_tree.*?(?=focus_tree = \{\s*id = CRO_focus_tree)",s,re.S)
if m:
    s=s[:m.start()]+s[m.end():]
    open(p,"w",encoding="utf-8",newline="").write(s); print("old SVN tree removed")
print("SVN focuses:",len(F))
