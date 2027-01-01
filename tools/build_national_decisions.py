# -*- coding: utf-8 -*-
# Generates common/decisions/YGwar_national_decisions.txt (+ category) and en/ru localisation.
import os
OUT=os.environ.get("OUT",".")
S=lambda v:f"add_stability = {v}"; W=lambda v:f"add_war_support = {v}"; M=lambda v:f"add_manpower = {v}"
CIV="YGwar_build_civ = yes"; MIL="YGwar_build_mil = yes"; INF="YGwar_build_infra = yes"
IC={"civ":"decision_generic_construct_civilian","mil":"decision_generic_military_pressure","pol":"decision_generic_political_pressure"}
# tag: [(key, icon, cost, en_name, en_desc, ru_name, ru_desc, [effects])]
D={
"SVN":[("territorial_network","mil",50,"Territorial Defence Network","Link the local defence depots into one coordinated network.","Сеть территориальной обороны","Связать местные склады обороны в единую скоординированную сеть.",[MIL,W(0.03)]),
 ("alpine_crossings","civ",45,"Alpine Border Crossings","Upgrade roads and checkpoints on the northern passes.","Альпийские пограничные переходы","Модернизировать дороги и пункты на северных перевалах.",[INF,S(0.01)]),
 ("koper_trade","civ",60,"Develop the Port of Koper","Expand the harbour and its rail link to open trade to the west.","Развитие порта Копер","Расширить гавань и железнодорожное сообщение, открыв торговлю на запад.",[CIV,S(0.02)])],
"CRO":[("zagreb_arsenal","mil",55,"Zagreb Guard Arsenal","Convert workshops to equip the new National Guard.","Арсенал гвардии в Загребе","Перевести мастерские на снаряжение новой Национальной гвардии.",[MIL,M(4000)]),
 ("adriatic_plan","mil",50,"Adriatic Defence Plan","Plan the defence of the coast and island approaches.","План обороны Адриатики","Спланировать оборону побережья и подходов к островам.",[INF,W(0.03)]),
 ("diaspora_funds","pol",40,"Diaspora Fundraising","Appeal to communities abroad for funds and supplies.","Сбор средств диаспоры","Обратиться к общинам за рубежом за средствами и поставками.",[CIV,S(0.02)])],
"BOS":[("mountain_redoubts","mil",50,"Mountain Redoubts","Prepare fallback positions in the valleys and hills.","Горные оборонительные позиции","Подготовить запасные позиции в долинах и на холмах.",[INF,W(0.03)]),
 ("civil_protection","pol",45,"Civil Protection Programme","Organize shelters, first aid and local coordination.","Программа гражданской защиты","Организовать убежища, первую помощь и местную координацию.",[S(0.03)]),
 ("local_councils","pol",40,"Municipal Coordination","Link the municipal councils into a single working network.","Координация общин","Связать муниципальные советы в единую рабочую сеть.",[S(0.02),M(3000)])],
"SER":[("industrial_mobilisation","mil",60,"Industrial Mobilisation","Redirect heavy industry toward military orders.","Промышленная мобилизация","Перенаправить тяжёлую промышленность на военные заказы.",[MIL,W(0.02)]),
 ("danube_logistics","civ",50,"Danube Logistics","Improve river ports and barge capacity on the Danube.","Дунайская логистика","Улучшить речные порты и баржевые мощности на Дунае.",[INF,CIV]),
 ("reserve_registry","pol",40,"Reserve Registry","Compile a full roll of trained reservists.","Реестр резервистов","Составить полный список обученных резервистов.",[M(5000),S(-0.01)])],
"MNT":[("bar_port","civ",55,"Modernise the Port of Bar","Rebuild quays and rail connections to the harbour.","Модернизация порта Бар","Перестроить причалы и железнодорожные связи с гаванью.",[CIV,S(0.02)]),
 ("mountain_police","mil",40,"Mountain Police Units","Train local police for work in the highlands.","Горные полицейские отряды","Обучить местную полицию для службы в горах.",[M(2500),S(0.02)]),
 ("tourism_revival","civ",45,"Coastal Tourism Revival","Restore hotels and coastal roads.","Возрождение прибрежного туризма","Восстановить отели и прибрежные дороги.",[CIV,S(0.02)])],
"MAC":[("vardar_roads","civ",45,"Vardar Valley Roads","Upgrade the main north-south corridor.","Дороги долины Вардара","Модернизировать главный коридор север—юг.",[INF,S(0.01)]),
 ("border_watch","mil",40,"Border Watch Programme","Organize patrols and observation posts along the frontier.","Программа охраны границы","Организовать патрули и наблюдательные посты вдоль границы.",[W(0.03),M(2000)]),
 ("civic_unity","pol",40,"Civic Unity Programme","Promote shared institutions across communities.","Программа гражданского единства","Содействовать созданию общих институтов для всех общин.",[S(0.03)])],
"VOJ":[("danube_granary","civ",50,"Danube Granary Programme","Modernise storage and transport of the plain's harvest.","Программа дунайской житницы","Модернизировать хранение и перевозку урожая равнины.",[CIV,S(0.02)]),
 ("assembly_reform","pol",40,"Provincial Assembly Reform","Streamline the provincial assembly and its committees.","Реформа краевой скупщины","Упорядочить краевую скупщину и её комитеты.",[S(0.03)]),
 ("home_guard","mil",45,"Home Guard Bureau","Set up a bureau to register and train local volunteers.","Бюро местной обороны","Создать бюро для учёта и подготовки местных добровольцев.",[M(3000),W(0.02)])],
"KOS":[("mining_recovery","civ",50,"Mining Basin Recovery","Restore equipment and staffing in the mining basin.","Восстановление горного бассейна","Восстановить оборудование и кадры в горнодобывающем бассейне.",[CIV,S(0.01)]),
 ("community_schools","pol",40,"Community Schools Network","Support schools and clinics run by local communities.","Сеть общинных школ","Поддержать школы и клиники, организованные местными общинами.",[S(0.03)]),
 ("local_defence_committees","mil",45,"Local Defence Committees","Coordinate neighbourhood committees for self-defence.","Комитеты местной обороны","Координировать районные комитеты самообороны.",[M(3000),W(0.02)])],
"RSB":[("posavina_route","civ",55,"Posavina Supply Route","Improve the roads that connect both halves of the territory.","Маршрут снабжения Посавины","Улучшить дороги, связывающие обе части территории.",[INF,W(0.02)]),
 ("banja_luka_workshops","mil",55,"Banja Luka Workshops","Convert local plants to produce military equipment.","Мастерские Баня-Луки","Перевести местные заводы на выпуск военной техники.",[MIL,S(-0.01)]),
 ("civil_administration","pol",40,"Civil Administration Drive","Staff municipal offices and set up regular services.","Кампания гражданской администрации","Укомплектовать муниципальные офисы и наладить обычные службы.",[S(0.03)])],
"RSK":[("knin_crossroads","civ",50,"Knin Crossroads Works","Repair rail and road connections around the town.","Работы на перекрёстке Книна","Восстановить железнодорожные и дорожные связи вокруг города.",[INF,S(0.01)]),
 ("militia_training","mil",45,"Local Militia Training","Organize regular training for the local militias.","Обучение местных ополчений","Организовать регулярную подготовку местных ополчений.",[M(3500),W(0.02)]),
 ("provincial_offices","pol",40,"Provincial Government Offices","Set up regular offices for administration and services.","Органы краевого управления","Создать постоянные органы управления и служб.",[S(0.03)])],
"HRZ":[("mostar_workshops","mil",50,"Mostar Workshops","Convert local workshops to supply the local forces.","Мастерские Мостара","Перевести местные мастерские на снабжение местных сил.",[MIL,W(0.02)]),
 ("herzegovina_cooperative","civ",45,"Herzegovinian Cooperative","Pool local producers into a cooperative network.","Герцеговинская кооперация","Объединить местных производителей в кооперативную сеть.",[CIV,S(0.02)]),
 ("council_reform","pol",40,"Local Council Reform","Clarify the powers of the local councils.","Реформа местных советов","Уточнить полномочия местных советов.",[S(0.03)])],
"ALB":[("durres_port","civ",55,"Port of Durrës Programme","Rebuild quays and warehouses in the main harbour.","Программа порта Дуррес","Перестроить причалы и склады в главной гавани.",[CIV,S(0.02)]),
 ("road_network","civ",50,"Road Network Programme","Repair and extend roads between the coast and the interior.","Программа дорожной сети","Отремонтировать и продлить дороги между побережьем и глубинкой.",[INF,S(0.01)]),
 ("reserve_plan","mil",45,"Reserve Mobilisation Plan","Prepare a registry of reservists and local depots.","План мобилизации резерва","Подготовить реестр резервистов и местных складов.",[M(3500),W(0.02)])],
}
esc=lambda s:s.replace('"','\\"')
out=["# YGwar - per-republic national decisions (GENERATED by tools/build_national_decisions.py). One-shot, 3 per tag.","YGwar_national_category = {",""]
en=["l_english:"," YGwar_national_category:0 \"National Projects\""," YGwar_national_category_desc:0 \"One-time programmes for the republic's government.\""]
ru=["l_russian:"," YGwar_national_category:0 \"Национальные проекты\""," YGwar_national_category_desc:0 \"Разовые программы правительства республики.\""]
n=0
for tag,items in D.items():
    for key,ic,cost,en_n,en_d,ru_n,ru_d,eff in items:
        did=f"YGwarN_{tag}_{key}"; flag=f"YGwarN_{tag}_{key}_done"; n+=1
        out.append(f"\t{did} = {{\n\t\ticon = {IC[ic]}\n\t\tpriority = {10-n%3}\n\t\tallowed = {{ always = yes }}\n\t\tvisible = {{\n\t\t\ttag = {tag}\n\t\t\tNOT = {{ has_country_flag = {flag} }}\n\t\t}}\n\t\tcost = {cost}\n\t\tcomplete_effect = {{\n\t\t\tset_country_flag = {flag}\n\t\t\t"+"\n\t\t\t".join(eff)+"\n\t\t}\n\t\tai_will_do = { factor = 1 }\n\t}\n")
        for L,(a,b) in ((en,(en_n,en_d)),(ru,(ru_n,ru_d))):
            L.append(f' {did}:0 "{esc(a)}"'); L.append(f' {did}_desc:0 "{esc(b)}"')
out.append("}")
os.makedirs(f"{OUT}/common/decisions",exist_ok=True)
open(f"{OUT}/common/decisions/YGwar_national_decisions.txt","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
for lang,L,fn in (("english",en,"YGwar_national_decisions_l_english.yml"),("russian",ru,"YGwar_national_decisions_l_russian.yml")):
    open(f"{OUT}/localisation/{lang}/{fn}","w",encoding="utf-8-sig",newline="\n").write("\n".join(L)+"\n")
print("decisions:",n)
