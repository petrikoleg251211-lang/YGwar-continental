# -*- coding: utf-8 -*-
# Generates events/YGwar_republic_events.txt + en/ru localisation (namespace YGwarR).
# Each non-YUG tag gets a 2-event historical chain. Event 1 fires after the tag emerges (or by date for ALB);
# event 2 fires some weeks after event 1 was resolved.
import os
OUT = os.environ.get("OUT", ".")

# effects are plain strings of valid country-scope effects
S = lambda v: f"add_stability = {v}"
W = lambda v: f"add_war_support = {v}"
P = lambda v: f"add_political_power = {v}"
M = lambda v: f"add_manpower = {v}"

# tag: (start_trigger, [ (en_t, en_d, ru_t, ru_d, (en_a, ru_a, [eff]), (en_b, ru_b, [eff])) x2 ])
D = {
"SVN": ("has_country_flag = YGwar_SVN_emerged", [
 ("The Ten-Day Lesson","Territorial Defence units have blockaded barracks and border posts, and the federal army has not delivered the swift result Belgrade expected. Brussels is offering to mediate.",
  "Урок десяти дней","Отряды территориальной обороны блокировали казармы и пограничные пункты, а федеральная армия не принесла быстрого результата, которого ждали в Белграде. Брюссель предлагает посредничество.",
  ("Accept the Brioni moratorium","Принять Бриони-мораторий",[S(0.03),P(25)]),
  ("Keep the roadblocks up","Оставить блокпосты",[W(0.05),S(-0.02)])),
 ("Opening the Western Door","Vienna and Bonn are receptive, but every capital wants proof that Slovenia is a stable state before it extends recognition.",
  "Открытая западная дверь","Вена и Бонн настроены благожелательно, но каждая столица хочет убедиться, что Словения — стабильное государство, прежде чем признать её.",
  ("Send envoys across Europe","Разослать посланников по Европе",[P(60)]),
  ("Show stability at home first","Сначала показать стабильность дома",[S(0.04)]))]),
"CRO": ("has_country_flag = YGwar_CRO_emerged", [
 ("Plitvice and Borovo Selo","Armed incidents in Serb-populated districts have left dead on both sides. Zagreb must decide whether this is a police matter or the start of a war.",
  "Плитвице и Борово-Село","Вооружённые инциденты в сербских районах унесли жизни с обеих сторон. Загребу предстоит решить, полицейская ли это проблема или начало войны.",
  ("Reinforce the police","Усилить полицию",[S(-0.02),W(0.04)]),
  ("Seek talks with local leaders","Искать переговоры с местными лидерами",[S(0.03),P(-20)])),
 ("The Guard Expands","Volunteers are filling the new National Guard faster than it can be armed. Weapons are scarce and the border is long.",
  "Рост Национальной гвардии","Добровольцы заполняют новую Национальную гвардию быстрее, чем её удаётся вооружить. Оружия мало, а граница длинная.",
  ("Call up every volunteer","Призвать всех добровольцев",[M(8000),S(-0.03)]),
  ("Train a smaller core force","Обучить небольшое ядро сил",[W(0.03),S(0.02)]))]),
"BOS": ("has_country_flag = YGwar_BOS_emerged", [
 ("The Referendum Question","Independence is on the table, and the Serb representatives have walked out of the assembly. A referendum would settle the legal question and inflame the political one.",
  "Вопрос референдума","Независимость стоит на повестке, а сербские представители покинули собрание. Референдум решит юридический вопрос, но обострит политический.",
  ("Hold the referendum","Провести референдум",[P(40),S(-0.04)]),
  ("Pursue a negotiated compromise","Добиваться компромисса переговорами",[S(0.03),P(-30)])),
 ("Sarajevo Under Pressure","Barricades are going up and the hills around the capital are filling with armed men. The government has to choose between defence and calm.",
  "Сараево под давлением","В столице растут баррикады, а холмы вокруг заполняются вооружёнными людьми. Правительству нужно выбрать между обороной и спокойствием.",
  ("Organize the defence of the city","Организовать оборону города",[W(0.05),M(6000)]),
  ("Prioritize civilian safety","Приоритет безопасности гражданских",[S(0.04),W(-0.02)]))]),
"SER": ("has_country_flag = YGwar_SER_emerged", [
 ("Calls for Mobilisation","Volunteer units are forming faster than the ministry can register them, and the streets are full of slogans. The cabinet wonders who really controls them.",
  "Призывы к мобилизации","Добровольческие отряды формируются быстрее, чем министерство успевает их регистрировать, а улицы полны лозунгов. Кабинет задаётся вопросом, кто ими на самом деле управляет.",
  ("Bring volunteers under army command","Подчинить добровольцев армии",[M(7000),S(-0.02)]),
  ("Let them operate independently","Позволить им действовать самостоятельно",[W(0.04),S(-0.04)])),
 ("Sanctions on the Horizon","Foreign ministries are talking about an embargo. Factories already feel the shortage of parts and credit.",
  "Санкции на горизонте","Внешнеполитические ведомства говорят об эмбарго. Заводы уже ощущают нехватку запчастей и кредитов.",
  ("Open quiet channels abroad","Открыть тихие каналы за рубежом",[P(40),S(0.01)]),
  ("Rally the public behind self-reliance","Сплотить общество вокруг самообеспечения",[W(0.04),S(-0.02)]))]),
"MNT": ("has_country_flag = YGwar_MNT_emerged", [
 ("The Montenegrin Question","Podgorica is split between those who want a close federation with Serbia and those who want a state of its own.",
  "Черногорский вопрос","Подгорица разделена между теми, кто хочет тесной федерации с Сербией, и теми, кто хочет собственного государства.",
  ("Favour a close union","Поддержать тесный союз",[W(0.03),S(-0.02)]),
  ("Assert Montenegrin sovereignty","Отстаивать суверенитет Черногории",[S(0.03),P(-20)])),
 ("Guarding the Adriatic","Fishing ports and the bay of Kotor are exposed, and the old naval garrisons are not under local control.",
  "Охрана Адриатики","Рыбацкие порты и Бококоторский залив уязвимы, а старые военно-морские гарнизоны не подчиняются местной власти.",
  ("Take over the coastal garrisons","Принять под контроль береговые гарнизоны",[M(3000),W(0.03)]),
  ("Negotiate shared control","Договориться о совместном контроле",[S(0.03)]))]),
"MAC": ("has_country_flag = YGwar_MAC_emerged", [
 ("The September Referendum","Skopje wants independence without a war. The vote must be held quietly and in good order, with the army watching from its barracks.",
  "Сентябрьский референдум","Скопье хочет независимости без войны. Голосование должно пройти спокойно и организованно, пока армия наблюдает из казарм.",
  ("Hold the vote promptly","Провести голосование незамедлительно",[P(40),S(0.02)]),
  ("Delay for wider consultation","Отложить ради более широких консультаций",[S(0.03),P(-15)])),
 ("The Last Garrison","Federal units still hold the barracks and depots. A negotiated departure would keep the peace, but the stockpiles would leave with them.",
  "Последний гарнизон","Федеральные части всё ещё занимают казармы и склады. Договорный уход сохранит мир, но запасы уйдут вместе с ними.",
  ("Negotiate a peaceful departure","Договориться о мирном уходе",[S(0.04),W(-0.02)]),
  ("Demand the equipment stay","Потребовать оставить технику",[M(2500),S(-0.03)]))]),
"VOJ": ("has_country_flag = YGwar_VOJ_emerged", [
 ("Autonomy Restored?","Novi Sad has won back the right to run its own affairs, at least on paper. The question is how much of it can survive contact with the capitals around it.",
  "Автономия восстановлена?","Нови-Сад вернул право управлять собственными делами, по крайней мере на бумаге. Вопрос в том, сколько из этого переживёт столкновение со столицами вокруг.",
  ("Press for full self-government","Добиваться полного самоуправления",[P(35),S(-0.02)]),
  ("Settle for practical powers","Довольствоваться практическими полномочиями",[S(0.03)])),
 ("A Province of Many Peoples","Hungarians, Serbs, Croats, Slovaks and Rusyns live side by side, and refugees are beginning to arrive.",
  "Край многих народов","Венгры, сербы, хорваты, словаки и русины живут бок о бок, а беженцы уже начинают прибывать.",
  ("Guarantee minority rights","Гарантировать права меньшинств",[S(0.04),P(-20)]),
  ("Prioritize security","Приоритет безопасности",[W(0.03),S(-0.03)]))]),
"KOS": ("has_country_flag = YGwar_KOS_emerged", [
 ("Parallel Institutions","Schools, clinics and a shadow assembly are operating beside the official state. They are the backbone of a quiet independence movement.",
  "Параллельные институты","Школы, клиники и теневой парламент работают рядом с официальным государством. Это становой хребет тихого движения за независимость.",
  ("Expand the shadow institutions","Расширить теневые институты",[P(40),S(-0.02)]),
  ("Avoid provoking the authorities","Не провоцировать власти",[S(0.03)])),
 ("The Policy of Quiet Resistance","Leaders insist that patience will win more than weapons, but younger voices are losing faith in it.",
  "Политика тихого сопротивления","Лидеры настаивают, что терпение даст больше, чем оружие, но молодёжь теряет в него веру.",
  ("Hold to non-violence","Придерживаться ненасилия",[S(0.04),W(-0.03)]),
  ("Prepare for self-defence","Готовиться к самообороне",[W(0.05),M(3000),S(-0.04)]))]),
"RSB": ("has_country_flag = YGwar_RSB_emerged", [
 ("The Assembly of the Serb People","Serb delegates have formed an assembly of their own. Their demands are for autonomy and, quietly, much more.",
  "Собрание сербского народа","Сербские депутаты сформировали собственное собрание. Они требуют автономии и, негромко, значительно большего.",
  ("Proclaim a state of its own","Провозгласить собственное государство",[P(40),S(-0.03)]),
  ("Keep options open for now","Пока оставить варианты открытыми",[S(0.03)])),
 ("The Corridor Question","Supply routes link the western and eastern halves of the territory through one narrow passage.",
  "Вопрос коридора","Маршруты снабжения соединяют западную и восточную части территории через один узкий проход.",
  ("Secure the corridor","Обеспечить коридор",[M(5000),W(0.04)]),
  ("Fortify the main towns instead","Вместо этого укрепить основные города",[S(0.03),W(0.02)]))]),
"RSK": ("has_country_flag = YGwar_RSK_emerged", [
 ("Krajina Proclaimed","From Knin the local councils have declared a Serb Krajina. Roadblocks and local militias are its first institutions.",
  "Провозглашение Краины","Из Книна местные советы объявили Сербскую Краину. Блокпосты и местные ополчения — её первые институты.",
  ("Consolidate the militias","Консолидировать ополчения",[M(5000),S(-0.03)]),
  ("Build civil administration first","Сначала построить гражданскую администрацию",[S(0.04),P(-15)])),
 ("Blue Helmets at the Line","A UN plan proposes peacekeepers between the front lines. It would freeze the situation, for better or worse.",
  "Голубые каски у линии фронта","План ООН предусматривает миротворцев между линиями фронта. Это заморозит ситуацию — к добру или к худу.",
  ("Accept the peacekeepers","Принять миротворцев",[S(0.04),W(-0.03)]),
  ("Resist the plan","Сопротивляться плану",[W(0.05),S(-0.04)]))]),
"HRZ": ("has_country_flag = YGwar_HRZ_emerged", [
 ("Herceg-Bosna Declared","Local Croat leaders have proclaimed their own community in western Herzegovina, responding to the same fear of being left without a say.",
  "Провозглашение Герцег-Босны","Местные хорватские лидеры провозгласили собственное сообщество в западной Герцеговине, откликаясь на тот же страх остаться без голоса.",
  ("Declare full autonomy","Объявить полную автономию",[P(35),S(-0.03)]),
  ("Remain loosely within Bosnia","Остаться в составе Боснии на свободных условиях",[S(0.03)])),
 ("Between Two Fronts","Allies are close on one side and neighbours on the other. Whatever choice the leadership makes will be remembered.",
  "Между двумя фронтами","С одной стороны — союзники, с другой — соседи. Какой бы выбор ни сделало руководство, его запомнят.",
  ("Coordinate closely with Zagreb","Тесно координироваться с Загребом",[W(0.04),M(3000)]),
  ("Cooperate with Sarajevo","Сотрудничать с Сараево",[S(0.04),P(20)]))]),
"ALB": ("date > 1990.6.1", [
 ("The Embassy Exodus","Thousands of people have crowded into foreign embassies in Tirana, demanding to leave. The old regime cannot ignore it.",
  "Исход через посольства","Тысячи людей заполнили иностранные посольства в Тиране, требуя разрешения уехать. Старый режим не может это игнорировать.",
  ("Allow them to leave","Разрешить им выезд",[S(0.03),P(20)]),
  ("Hold the line","Держать оборону",[S(-0.04),W(0.02)])),
 ("The First Free Elections","The opposition is allowed to organise and contest a vote. Whoever wins will define the country's course.",
  "Первые свободные выборы","Оппозиции разрешено организоваться и участвовать в голосовании. Кто бы ни победил, он определит курс страны.",
  ("Open the vote fully","Провести выборы открыто",[S(0.05),P(30)]),
  ("Keep control of the process","Сохранить контроль над процессом",[S(-0.03),P(40)]))]),
}

def esc(s): return s.replace('"','\\"')
events=["# YGwar - republic event chains (GENERATED by tools/build_republic_events.py). Namespace YGwarR.","add_namespace = YGwarR",""]
en=["l_english:"]; ru=["l_russian:"]
n=0
for tag,(start,evs) in D.items():
    for i,(et,ed,rt,rd,a,b) in enumerate(evs):
        n+=1; eid=f"YGwarR.{n}"
        if i==0:
            trig=f"tag = {tag}\n\t\t{start}\n\t\tNOT = {{ has_country_flag = YGwarR_{tag}_1_done }}"
            mtth=25
        else:
            trig=f"tag = {tag}\n\t\thas_country_flag = YGwarR_{tag}_1_done\n\t\tNOT = {{ has_country_flag = YGwarR_{tag}_2_done }}"
            mtth=45
        imm=f"set_country_flag = YGwarR_{tag}_{i+1}_done"
        def opt(ch,t,effs):
            return f"\toption = {{\n\t\tname = {eid}.{ch}\n\t\t"+"\n\t\t".join(effs+[f"set_country_flag = YGwarR_{tag}_{i+1}_{ch}"])+"\n\t}\n"
        events.append(f"country_event = {{\n\tid = {eid}\n\ttitle = {eid}.t\n\tdesc = {eid}.d\n\tpicture = GFX_report_event_unrest_in_city\n\tfire_only_once = yes\n\ttrigger = {{\n\t\t{trig}\n\t}}\n\tmean_time_to_happen = {{ days = {mtth} }}\n\timmediate = {{\n\t\t{imm}\n\t}}\n{opt('a',a[0],a[2])}{opt('b',b[0],b[2])}}}\n")
        for L,(t,d,oa,ob) in ((en,(et,ed,a[0],b[0])),(ru,(rt,rd,a[1],b[1]))):
            L.append(f' {eid}.t:0 "{esc(t)}"'); L.append(f' {eid}.d:0 "{esc(d)}"')
            L.append(f' {eid}.a:0 "{esc(oa)}"'); L.append(f' {eid}.b:0 "{esc(ob)}"')
os.makedirs(f"{OUT}/events",exist_ok=True)
open(f"{OUT}/events/YGwar_republic_events.txt","w",encoding="utf-8",newline="\n").write("\n".join(events))
for lang,L,fn in (("english",en,"YGwar_republic_events_l_english.yml"),("russian",ru,"YGwar_republic_events_l_russian.yml")):
    os.makedirs(f"{OUT}/localisation/{lang}",exist_ok=True)
    open(f"{OUT}/localisation/{lang}/{fn}","w",encoding="utf-8-sig",newline="\n").write("\n".join(L)+"\n")
print("events:",n)
