# -*- coding: utf-8 -*-
# YGwar: rewrite focus trees for CRO BOS SER MNT MAC VOJ KOS RSB RSK HRZ ALB (13 short, story-driven focuses each),
# + 22 national spirits, 22 events (namespace YGwarF), en/ru localisation. SVN is built by build_svn_focus.py.
import os,re
OUT=os.environ.get("OUT",".")
IC={"n":"GFX_goal_generic_national_unity","c":"GFX_goal_generic_construct_civilian","p":"GFX_goal_generic_political_pressure","m":"GFX_goal_generic_construct_military","w":"GFX_goal_generic_major_war"}
POS={"root":(0,0),"s1":(-3,1),"sA":(-4,2),"sB":(-2,2),"s3":(-3,3),"p1":(0,1),"p2":(0,2),"p3":(0,3),"p4":(0,4),"e1":(3,1),"e2":(3,2),"e3":(3,3),"cap":(0,5)}
COST={"root":2,"s1":3,"sA":2,"sB":2,"s3":3,"p1":2,"p2":2,"p3":3,"p4":3,"e1":3,"e2":2,"e3":3,"cap":4}
PRE={"root":[],"s1":[["root"]],"sA":[["s1"]],"sB":[["s1"]],"s3":[["sA","sB"]],"p1":[["root"]],"p2":[["p1"]],"p3":[["p2"],["s3"]],"p4":[["p3"]],"e1":[["root"]],"e2":[["e1"]],"e3":[["e2"]],"cap":[["p4"],["s3"],["e3"]]}
EXC={"sA":"sB","sB":"sA"}
ICON={"root":"n","s1":"m","sA":"m","sB":"p","s3":"w","p1":"n","p2":"p","p3":"p","p4":"n","e1":"c","e2":"c","e3":"c","cap":"w"}
ORDER=["root","s1","sA","sB","s3","p1","p2","p3","p4","e1","e2","e3","cap"]
# focus rows: slot: (slug, rewards, en_n, en_d, ru_n, ru_d). rewards tokens: S:x W:x P:n M:n CIV MIL INF I:idea E (event of this slot)
T={}
T["CRO"]=dict(
root=("mandate","S:0.05 P:50","A Mandate to Decide","A party that won on a promise: Croatia decides for itself. Now it must decide something.","Мандат решать","Партия победила с обещанием: Хорватия решает сама. Теперь надо что-нибудь решить."),
s1=("guard_formed","I:CRO_guard_spirit MIL E","The National Guard","Police units, volunteers and enthusiastic uncles with hunting rifles become one force, on paper.","Национальная гвардия","Полицейские части, добровольцы и энергичные дядьки с охотничьими ружьями становятся на бумаге единой силой."),
sA=("arms_abroad","M:3000 W:0.03 S:-0.02","Buy Arms Abroad","Quiet shipments through friendly ports. The paperwork is creative.","Закупить оружие за рубежом","Тихие поставки через дружественные порты. Документы оформлены творчески."),
sB=("home_workshops","MIL S:0.02","Convert Home Workshops","Slower than imports, but nobody can seize a factory in transit.","Переоборудовать мастерские","Медленнее импорта, зато завод в пути не перехватишь."),
s3=("slavonia_line","W:0.04 M:4000","Hold the Slavonian Line","A thin chain of villages and checkpoints becomes the east's defence.","Удержать славонскую линию","Тонкая цепь сёл и блокпостов становится обороной востока."),
p1=("may_referendum","S:0.06 P:30","The May Referendum","A clear majority votes for a sovereign Croatia. The only quarrel is what sovereign means.","Майский референдум","Явное большинство голосует за суверенную Хорватию. Спорят лишь о том, что значит суверенная."),
p2=("bonn_and_rome","P:50","Bonn and the Vatican","Two very different capitals, one hopeful letter each.","Бонн и Ватикан","Две очень разные столицы, по одному полному надежд письму."),
p3=("statehood_declaration","P:80 S:0.03 E","The Declaration of Statehood","Parliament votes. The flag goes up. The phones start ringing.","Декларация о государственности","Парламент голосует. Поднимается флаг. Начинают звонить телефоны."),
p4=("statehood_constitution","S:0.05 P:30","The Statehood Constitution","A basic law that names the nation, the language and the flag in its first articles.","Конституция государственности","Основной закон, называющий в первых статьях нацию, язык и флаг."),
e1=("coast_season","CIV S:0.02","Save the Tourist Season","Hotels need guests. Guests need to believe the coast is safe.","Спасти туристический сезон","Отелям нужны гости. Гостям нужно верить, что побережье безопасно."),
e2=("diaspora_bonds","I:CRO_diaspora_ties","Diaspora Bonds","Relatives abroad send money, trucks and very long phone calls.","Облигации диаспоры","Родственники за рубежом присылают деньги, грузовики и очень длинные телефонные звонки."),
e3=("shipyards","CIV INF","Keep the Shipyards Running","Orders dry up, wages do not. The state steps in.","Не остановить верфи","Заказы иссякают, а зарплаты нет. Государство вмешивается."),
cap=("state_that_stays","P:100 S:0.05 W:0.03","A State That Outlasts the Year","Not the loudest, not the largest. Only still there.","Государство, пережившее год","Не самое громкое, не самое большое. Просто всё ещё существующее."))
T["BOS"]=dict(
root=("three_party_cabinet","S:0.05 P:50","A Government of Three Parties","Three national parties and one very careful rotation of ministers.","Правительство трёх партий","Три национальные партии и очень осторожная ротация министров."),
s1=("defence_councils","I:BOS_defence_councils_spirit MIL E","Municipal Defence Councils","Local councils take charge of defence because nobody else can be everywhere.","Муниципальные советы обороны","Местные советы берут оборону на себя, потому что никто другой не успевает везде."),
sA=("mountain_depots","INF W:0.03","Stock the Mountain Depots","Hide supplies where the roads end.","Склады в горах","Спрятать запасы там, где кончаются дороги."),
sB=("civil_shelters","S:0.04 P:20","Organise Civil Shelters","Cellars, schools and basements become the first line of civil protection.","Организовать гражданские убежища","Подвалы, школы и погреба становятся первой линией гражданской защиты."),
s3=("valley_routes","W:0.04 M:4000","Defend the Valley Routes","Control the roads between towns and you control the country.","Защитить долинные маршруты","Контролируешь дороги между городами — контролируешь страну."),
p1=("collective_presidency","S:0.05 P:30","The Collective Presidency","Seven seats, one table, endless agendas.","Коллективное президентство","Семь кресел, один стол, бесконечная повестка."),
p2=("referendum_debate","P:40 S:0.02","The Referendum Debate","Ask the question honestly, even if the answer is complicated.","Дебаты о референдуме","Задать вопрос честно, даже если ответ непрост."),
p3=("independence_vote","P:70 S:0.03 E","The Independence Referendum","People queue at polling stations. The count is clear; the aftermath is not.","Референдум о независимости","Люди стоят в очередях на участках. Итог ясен, а последствия — нет."),
p4=("recognition","P:50 S:0.03","International Recognition","Capitals recognise the state; the state must survive their attention.","Международное признание","Столицы признают государство; государству нужно пережить их внимание."),
e1=("feed_the_valleys","CIV S:0.02","Feed the Valleys","Farms and mills keep towns fed when roads close.","Накормить долины","Фермы и мельницы кормят города, когда закрываются дороги."),
e2=("workshop_network","I:BOS_workshop_network_spirit","The Workshop Network","Small plants in many towns, each making something useful to someone.","Сеть мастерских","Небольшие заводы в разных городах, каждый делает что-то полезное для кого-то."),
e3=("rail_junctions","INF CIV","Keep the Railway Junctions","A few junctions decide whether the economy works.","Сохранить железнодорожные узлы","Несколько узлов решают, работает ли экономика."),
cap=("many_peoples","P:100 S:0.05 W:0.03","One State, Many Peoples","A promise easier to write than to keep.","Одно государство, много народов","Обещание, которое легче написать, чем сдержать."))
T["SER"]=dict(
root=("assembly_majority","S:0.05 P:50","The Assembly Majority","Elections confirm the course; now the course needs a direction.","Парламентское большинство","Выборы подтвердили курс; теперь курсу нужно направление."),
s1=("reserve_reform","I:SER_reserve_system MIL E","Reform the Reserve System","Registers, depots and reservists finally in the same spreadsheet.","Реформа системы резерва","Реестры, склады и резервисты наконец в одной таблице."),
sA=("heavy_conversion","MIL S:-0.01","Convert Heavy Industry","Steel mills discover a vocation.","Конверсия тяжёлой промышленности","Сталелитейные заводы обнаруживают призвание."),
sB=("civil_drills","S:0.03 M:2000","Civil Defence Drills","Neighbourhood drills and first-aid courses, run by people who love clipboards.","Учения гражданской обороны","Районные учения и курсы первой помощи, которыми руководят любители планшетов."),
s3=("river_crossings","W:0.03 M:4000","Secure the River Crossings","Bridges are a country's most expensive furniture.","Охрана речных переправ","Мосты — самая дорогая мебель страны."),
p1=("party_congress","S:0.04 P:40","The Party Congress","Old slogans, new vocabulary.","Партийный съезд","Старые лозунги, новый словарь."),
p2=("open_corridors","P:50","Open Diplomatic Corridors","Keep every door ajar, particularly those facing east.","Открыть дипломатические коридоры","Держать все двери приоткрытыми, особенно выходящие на восток."),
p3=("sanctions_answer","P:60 S:-0.01 E","Answer the Sanctions","Decide whether to be proud or practical. Both are expensive.","Ответ на санкции","Решить, быть ли гордым или практичным. И то и другое дорого."),
p4=("federal_charter","S:0.04 P:30","A New Federal Charter","A smaller federation with a longer preamble.","Новая федеративная хартия","Федерация поменьше с преамбулой подлиннее."),
e1=("danube_barges","INF S:0.01","The Danube Barge Fleet","Cheap cargo and slow rivers.","Дунайский баржевый флот","Дешёвый груз и неторопливые реки."),
e2=("import_substitution","I:SER_self_reliance","Substitute the Imports","If it cannot be bought, build it badly now and well later.","Импортозамещение","Если нельзя купить, сначала построим плохо, потом хорошо."),
e3=("rail_hub","CIV INF","Rebuild the Rail Hub","All lines lead to the capital, and the capital needs them to.","Перестроить железнодорожный узел","Все линии ведут в столицу, а столице нужно, чтобы они вели."),
cap=("heavy_responsibility","P:100 S:0.05 W:0.03","The Weight of the Largest Republic","The biggest republic holds the biggest set of problems.","Тяжесть крупнейшей республики","У крупнейшей республики самый большой набор проблем."))
T["MNT"]=dict(
root=("podgorica_cabinet","S:0.05 P:50","The Government in Podgorica","A small cabinet with a long coastline and a longer memory.","Правительство в Подгорице","Небольшой кабинет с длинным побережьем и ещё более длинной памятью."),
s1=("mountain_battalions","I:MNT_mountain_guard MIL E","The Mountain Battalions","Shepherds' sons who know every goat track.","Горные батальоны","Сыновья пастухов, знающие каждую козью тропу."),
sA=("coastal_batteries","MIL W:0.02","Coastal Batteries","Old guns, newly polished.","Береговые батареи","Старые орудия, заново начищенные."),
sB=("bay_patrols","S:0.03 M:1500","Patrol the Bay of Kotor","Boats, binoculars and neighbourly conversations.","Патрули Бококоторского залива","Лодки, бинокли и соседские разговоры."),
s3=("highland_routes","W:0.03 M:2500","Guard the Highland Routes","Two roads out of the mountains, one clear priority.","Охрана горных дорог","Две дороги из гор, один ясный приоритет."),
p1=("cabinet_balance","S:0.05 P:30","Balance the Cabinet","Every region wants a ministry. The budget wants fewer.","Сбалансировать кабинет","Каждый регион хочет министерство. Бюджет хочет меньше."),
p2=("union_or_state","P:40 S:0.02","Union or State?","A question asked in every café and answered differently in each.","Союз или государство?","Вопрос, который задают в каждом кафе и в каждом отвечают по-разному."),
p3=("sovereignty_vote","P:60 S:0.03 E","The Sovereignty Vote","Neighbours watch. So do the neighbours of neighbours.","Голосование за суверенитет","Соседи наблюдают. И соседи соседей тоже."),
p4=("montenegrin_charter","S:0.04 P:30","A Montenegrin Charter","A short document with a long argument behind it.","Черногорская хартия","Короткий документ с долгим спором за ним."),
e1=("port_of_bar","CIV S:0.02","Widen the Port of Bar","A harbour is only as good as the railway behind it.","Расширить порт Бар","Гавань хороша ровно настолько, насколько хороша железная дорога за ней."),
e2=("coast_corridor","I:MNT_coast_corridor_spirit","The Tourist Corridor","Hotels, a road and a promise of sun.","Туристический коридор","Отели, дорога и обещание солнца."),
e3=("aluminium","CIV INF","Keep the Aluminium Plant","The country's biggest employer needs power, ore and patience.","Сохранить алюминиевый завод","Крупнейшему работодателю страны нужны энергия, руда и терпение."),
cap=("small_and_steady","P:100 S:0.05 W:0.03","Small and Steady","The mountains have seen worse. The mountains stay.","Малая и стойкая","Горы видели и худшее. Горы остаются."))
T["MAC"]=dict(
root=("skopje_cabinet","S:0.05 P:50","The Government in Skopje","A cabinet that must keep three neighbours calm at the same time.","Правительство в Скопье","Кабинет, который должен одновременно успокаивать трёх соседей."),
s1=("quiet_border_guard","I:MAC_border_watch MIL E","The Quiet Border Guard","Walk the border in pairs and do not provoke anyone.","Тихая пограничная стража","Ходить вдоль границы парами и никого не провоцировать."),
sA=("negotiated_depots","S:0.03 P:25","Negotiate the Depots","Ask politely for what you will need later.","Договориться о складах","Вежливо попросить то, что понадобится позже."),
sB=("own_depots","MIL W:0.02","Build Our Own Depots","Politeness works better with a lock on the door.","Построить собственные склады","Вежливость работает лучше с замком на двери."),
s3=("valley_garrisons","W:0.03 M:2500","Garrison the Valleys","Small posts in the places where small posts matter.","Гарнизоны в долинах","Небольшие посты там, где небольшие посты важны."),
p1=("community_coalition","S:0.05 P:30","A Coalition of Communities","Several communities in one cabinet learn to share the biscuits.","Коалиция общин","Несколько общин в одном кабинете учатся делить печенье."),
p2=("friendly_capitals","P:50","Friendly Capitals","Collect polite letters like stamps.","Дружественные столицы","Собирать вежливые письма, как марки."),
p3=("september_vote","P:70 S:0.03 E","The September Referendum","Peace first, independence second, patience throughout.","Сентябрьский референдум","Сначала мир, потом независимость, терпение всё время."),
p4=("unity_constitution","S:0.05 P:30","The Constitution of Unity","Equal rights on paper, then in the street.","Конституция единства","Равные права на бумаге, а затем на улице."),
e1=("vardar_corridor","INF S:0.01","The Vardar Corridor","The country's spine is a road, a railway and a river.","Коридор Вардара","Хребет страны — дорога, железная дорога и река."),
e2=("tobacco_wine","I:MAC_valley_trade","Tobacco, Wine and Textiles","Everything a country can export without disturbing anyone.","Табак, вино и текстиль","Всё, что страна может экспортировать, никого не потревожив."),
e3=("lake_resorts","CIV S:0.02","The Lake Resorts","Calm water, calm politics, at least on the postcards.","Озёрные курорты","Спокойная вода, спокойная политика — по крайней мере на открытках."),
cap=("peace_by_patience","P:100 S:0.05 W:0.03","Independence Without a War","Rare, slightly boring and entirely worth it.","Независимость без войны","Редкое, слегка скучное и совершенно стоящее достижение."))
T["VOJ"]=dict(
root=("provincial_assembly","S:0.05 P:50","The Provincial Assembly","A province with a big plain, a bigger granary and the smallest margin for error.","Краевая скупщина","Край с большой равниной, ещё большей житницей и самым малым запасом на ошибку."),
s1=("home_guard_bureau","I:VOJ_home_guard MIL E","The Home Guard Bureau","Registers, uniforms and a bureau with a very good filing cabinet.","Бюро местной обороны","Реестры, форма и бюро с очень хорошим картотечным шкафом."),
sA=("danube_checkpoints","S:0.02 M:1500","Danube Checkpoints","Control the bridges, collect the paperwork.","Дунайские блокпосты","Контролировать мосты, собирать бумаги."),
sB=("village_patrols","S:0.04 P:20","Village Patrols","Neighbours patrol with neighbours. It works until it does not.","Сельские патрули","Соседи патрулируют вместе с соседями. Работает, пока не перестанет."),
s3=("plain_defence","W:0.03 M:3000","Defend the Open Plain","Flat land has no walls. Build some.","Оборона открытой равнины","У равнины нет стен. Построим их."),
p1=("autonomy_statute","S:0.05 P:30","The Autonomy Statute","A document describing what the province may do, and what it hopes to.","Статут автономии","Документ, описывающий, что край может, и на что надеется."),
p2=("five_languages","P:40 S:0.02","Five Official Languages","Every notice printed five times, every meeting five times longer.","Пять официальных языков","Каждое объявление печатается пять раз, каждое собрание длится в пять раз дольше."),
p3=("status_talks","P:60 S:0.03 E","Negotiate the Status","Belgrade, Zagreb and Budapest all want a say.","Переговоры о статусе","Белград, Загреб и Будапешт хотят высказаться."),
p4=("provincial_constitution","S:0.05 P:30","A Provincial Constitution","Rights for everyone, in a long list.","Конституция края","Права для всех, длинным списком."),
e1=("harvest_logistics","CIV S:0.02","Harvest Logistics","Silos, trucks and an unpredictable sky.","Логистика урожая","Силосы, грузовики и непредсказуемое небо."),
e2=("food_processing","I:VOJ_granary_economy","Food Processing Plants","Do not sell the wheat. Sell the bread.","Предприятия пищевой переработки","Не продавай пшеницу. Продавай хлеб."),
e3=("canal_network","INF CIV","The Canal Network","Water roads for heavy cargo.","Сеть каналов","Водные дороги для тяжёлых грузов."),
cap=("many_voices","P:100 S:0.05 W:0.03","A Province of Many Voices","Different peoples on one plain, learning to hear each other.","Край многих голосов","Разные народы на одной равнине учатся слышать друг друга."))
T["KOS"]=dict(
root=("shadow_assembly","S:0.05 P:50","The Shadow Assembly","A parliament without a building, a government without a ministry.","Теневой парламент","Парламент без здания, правительство без министерства."),
s1=("local_committees","I:KOS_local_committees_spirit MIL E","Local Committees","Neighbourhood committees take on the duties of an absent state.","Местные комитеты","Районные комитеты берут на себя обязанности отсутствующего государства."),
sA=("civic_defence","S:0.03 M:1500","Civic Defence Groups","Defence organised as watch, aid and organised calm.","Группы гражданской обороны","Оборона как наблюдение, помощь и организованное спокойствие."),
sB=("quiet_supplies","MIL W:0.02","Quiet Supplies","Stocks gathered where nobody looks.","Тихие запасы","Запасы, собранные там, куда никто не смотрит."),
s3=("mountain_villages","W:0.03 M:2500","Protect the Mountain Villages","The hills decide who can move and who cannot.","Защитить горные сёла","Холмы решают, кто может двигаться, а кто нет."),
p1=("home_schools","S:0.05 P:30","The Home School Network","Education moves into living rooms.","Сеть домашних школ","Образование переезжает в гостиные."),
p2=("friends_abroad","P:50","Friends Abroad","Letters, delegations and a tireless diaspora.","Друзья за рубежом","Письма, делегации и неутомимая диаспора."),
p3=("quiet_referendum","P:60 S:0.03 E","The Quiet Referendum","A vote held in homes, schools and small halls.","Тихий референдум","Голосование в домах, школах и небольших залах."),
p4=("kosovo_charter","S:0.05 P:30","A Charter for Kosovo","A basic law for a state that still lacks a building.","Хартия для Косова","Основной закон для государства, у которого всё ещё нет здания."),
e1=("mining_basin","CIV S:0.01","The Mining Basin","Coal, lead and the people who dig them.","Горнодобывающий бассейн","Уголь, свинец и люди, которые их добывают."),
e2=("family_remittances","I:KOS_family_funds","Family Remittances","Money from relatives abroad keeps the economy alive.","Денежные переводы семей","Деньги от родственников за границей поддерживают экономику."),
e3=("agri_cooperatives","CIV INF","Agricultural Cooperatives","Farmers who share tractors share more.","Сельскохозяйственные кооперативы","Фермеры, делящие тракторы, делят и многое другое."),
cap=("patience_and_voice","P:100 S:0.05 W:0.03","Patience and a Voice","A long road, travelled with deliberate calm.","Терпение и голос","Долгий путь, пройденный с намеренным спокойствием."))
T["RSB"]=dict(
root=("serb_assembly","S:0.05 P:50","The Serb Assembly","Delegates meet in their own assembly and discuss what autonomy means.","Сербская скупщина","Делегаты собираются в собственной скупщине и обсуждают, что такое автономия."),
s1=("territorial_police","I:RSB_local_security MIL E","A Territorial Police Force","Police, depots and local volunteers under one command, in theory.","Территориальная полиция","Полиция, склады и местные добровольцы под единым командованием — в теории."),
sA=("workshop_conversion","MIL S:-0.01","Convert the Workshops","Local plants switch to military orders.","Перепрофилировать мастерские","Местные заводы переходят на военные заказы."),
sB=("municipal_cooperation","S:0.04 P:20","Municipal Cooperation","Councils sign agreements on roads, power and bread.","Сотрудничество общин","Советы подписывают соглашения о дорогах, энергии и хлебе."),
s3=("supply_corridor","W:0.03 M:3500","Secure the Supply Corridor","One narrow route carries the whole economy.","Обеспечить коридор снабжения","Один узкий маршрут несёт на себе всю экономику."),
p1=("assembly_programme","S:0.05 P:30","The Assembly Programme","A programme every faction reads differently.","Программа скупщины","Программа, которую каждая фракция читает по-своему."),
p2=("legal_framework","P:40 S:0.02","Build a Legal Framework","Courts and registries before anything else.","Создать правовую основу","Сначала суды и реестры, потом всё остальное."),
p3=("proclaim_republic","P:60 S:0.02 E","Proclaim the Republic","A declaration read in a crowded hall.","Провозглашение республики","Декларация, зачитанная в переполненном зале."),
p4=("republic_constitution","S:0.05 P:30","The Republic's Constitution","A charter written under pressure, to be improved later.","Конституция республики","Хартия, написанная под давлением, чтобы позже её улучшить."),
e1=("bridge_repair","INF S:0.01","Repair the Bridges","Every river, every bridge, every budget line.","Починить мосты","Каждая река, каждый мост, каждая строка бюджета."),
e2=("mining_timber","I:RSB_resource_economy","Mining and Timber","Ore and wood still sell.","Горнодобыча и лесозаготовка","Руда и дерево всё ещё продаются."),
e3=("local_industry","CIV INF","Revive the Local Industry","Chimneys smoke again.","Возродить местную промышленность","Трубы снова дымят."),
cap=("state_that_works","P:100 S:0.05 W:0.03","A State That Works","Offices, stamps and a flag that must be seen to count.","Государство, которое работает","Кабинеты, печати и флаг, который нужно увидеть, чтобы он считался."))
T["RSK"]=dict(
root=("krajina_council","S:0.05 P:50","The Krajina Council","Local councils join into one and write a to-do list longer than the town.","Совет Краины","Местные советы объединяются в один и пишут список дел длиннее города."),
s1=("unified_command","I:RSK_militia_command MIL E","A Unified Command","Local militias agree on one chain of command, at least in the drawings.","Единое командование","Местные ополчения договариваются об одной цепочке командования — хотя бы на схемах."),
sA=("peacekeeper_talks","S:0.04 P:30","Talk to the Peacekeepers","Meetings with blue helmets and very good tea.","Переговоры с миротворцами","Встречи с голубыми касками и очень хорошим чаем."),
sB=("hold_the_lines","W:0.04 S:-0.02","Hold the Lines","Trenches, depots and extended supply.","Удерживать линии","Окопы, склады и растянутое снабжение."),
s3=("road_junctions","W:0.03 M:3000","Control the Road Junctions","Whoever holds the junctions holds the paperwork.","Контроль над перекрёстками дорог","Кто держит перекрёстки, тот держит документы."),
p1=("provincial_charter","S:0.05 P:30","The Provincial Charter","A short document and a very long argument.","Краевая хартия","Короткий документ и очень долгий спор."),
p2=("civil_offices","P:40 S:0.03","Open the Civil Offices","Registers, stamps and queues.","Открыть гражданские учреждения","Реестры, печати и очереди."),
p3=("unification_debate","P:60 S:0.02 E","The Unification Debate","Stay alone or join a bigger neighbour.","Дебаты об объединении","Остаться одним или присоединиться к большему соседу."),
p4=("krajina_constitution","S:0.05 P:30","The Krajina Constitution","A modest text for a modest territory.","Конституция Краины","Скромный текст для скромной территории."),
e1=("railway_repair","INF S:0.01","Repair the Railway","A single line keeps three towns in touch.","Починить железную дорогу","Одна линия держит три города на связи."),
e2=("farm_cooperatives","I:RSK_farm_economy","Farm Cooperatives","Fields, tractors and borrowed fuel.","Сельскохозяйственные кооперативы","Поля, тракторы и одолженное топливо."),
e3=("local_workshops","CIV INF","Local Workshops","Small plants making whatever the region needs.","Местные мастерские","Небольшие заводы делают всё, что нужно региону."),
cap=("territory_endures","P:100 S:0.05 W:0.03","A Territory That Endures","Stubborn, small and still on the map.","Территория, которая держится","Упрямая, маленькая и всё ещё на карте."))
T["HRZ"]=dict(
root=("herzegovinian_council","S:0.05 P:50","The Herzegovinian Council","Local leaders form a council and argue about how much to ask for.","Герцеговинский совет","Местные лидеры образуют совет и спорят, сколько просить."),
s1=("local_defence_staff","I:HRZ_local_defence MIL E","The Local Defence Staff","A small staff with a large map.","Штаб местной обороны","Небольшой штаб с большой картой."),
sA=("coordinate_zagreb","P:30 W:0.02","Coordinate with Zagreb","Phone calls, couriers and shared stockpiles.","Координация с Загребом","Телефонные звонки, курьеры и общие запасы."),
sB=("cooperate_sarajevo","S:0.04 P:25","Cooperate with Sarajevo","A harder road, but a shorter list of enemies.","Сотрудничество с Сараево","Дорога труднее, но список врагов короче."),
s3=("neretva_valley","W:0.03 M:2500","Defend the Neretva Valley","Rivers and railways need guarding.","Оборона долины Неретвы","Реки и железные дороги нужно охранять."),
p1=("community_programme","S:0.05 P:30","The Community Programme","A programme to protect local rights in uncertain times.","Программа общины","Программа защиты местных прав в неопределённое время."),
p2=("legal_authority","P:40 S:0.02","Define Legal Authority","Who signs what, and whose stamp is valid.","Определить правовую власть","Кто что подписывает и чья печать действительна."),
p3=("status_talks_hrz","P:60 S:0.02 E","Negotiate the Status","The community's place in the larger puzzle.","Переговоры о статусе","Место общины в большой мозаике."),
p4=("local_statute","S:0.05 P:30","A Local Statute","A modest document for a modest community.","Местный статут","Скромный документ для скромной общины."),
e1=("tobacco_wine_hrz","CIV S:0.02","Tobacco and Wine","Fields, vineyards and exports.","Табак и вино","Поля, виноградники и экспорт."),
e2=("cooperative_network","I:HRZ_cooperative_economy","A Cooperative Network","Small producers join forces.","Кооперативная сеть","Мелкие производители объединяют силы."),
e3=("reopen_workshops","CIV INF","Reopen the Workshops","Machines hum again.","Открыть мастерские","Станки снова гудят."),
cap=("community_that_lasts","P:100 S:0.05 W:0.03","A Community That Lasts","Small, regional and stubbornly there.","Община, которая выстоит","Небольшая, региональная и упрямо существующая."))
T["ALB"]=dict(
root=("reform_cabinet","S:0.05 P:50","The Reform Cabinet","A single-party state cautiously discovers the word pluralism.","Реформаторский кабинет","Однопартийное государство осторожно открывает слово плюрализм."),
s1=("army_modernisation","I:ALB_reformed_army MIL E","Modernise the Army","Bunkers are plentiful. Modern equipment is not.","Модернизация армии","Бункеров много. Современного снаряжения нет."),
sA=("bunker_reuse","INF W:0.02","Reuse the Bunkers","Hundreds of thousands of concrete mushrooms find a purpose.","Использовать бункеры","Сотни тысяч бетонных грибов находят применение."),
sB=("professional_core","M:2000 S:0.02","A Professional Core","A small trained force instead of a large untrained one.","Профессиональное ядро","Небольшая обученная сила вместо большой необученной."),
s3=("mountain_roads","W:0.03 M:3000","Secure the Mountain Roads","Few roads, high passes.","Охрана горных дорог","Мало дорог, высокие перевалы."),
p1=("political_opening","S:0.05 P:30","The Political Opening","Parties are allowed. Queues form immediately.","Политическое открытие","Партии разрешены. Очереди возникают немедленно."),
p2=("embassies_opened","P:50","Open the Embassies","The country learns that foreign diplomats have opinions about its weather.","Открыть посольства","Страна узнаёт, что у иностранных дипломатов есть мнение о её погоде."),
p3=("free_elections","P:60 S:0.03 E","The First Free Elections","Ballots, observers and a country counting aloud.","Первые свободные выборы","Бюллетени, наблюдатели и страна, считающая вслух."),
p4=("interim_constitution","S:0.05 P:30","The Interim Constitution","Rights first, details later.","Временная конституция","Сначала права, детали потом."),
e1=("durres_harbour","CIV S:0.02","Modernise Durrës","The main harbour gets its first new crane in decades.","Модернизация Дурреса","Главная гавань получает первый за десятилетия новый кран."),
e2=("chrome_copper","I:ALB_resource_trade","Chrome and Copper","The mountains are rich. The machines are old.","Хром и медь","Горы богаты. Машины стары."),
e3=("road_programme","INF CIV","The Road Programme","A road from the coast to the interior is a policy.","Дорожная программа","Дорога от побережья вглубь страны — это политика."),
cap=("open_country","P:100 S:0.05 W:0.03","An Open Country","Doors closed for a long time begin to creak.","Открытая страна","Двери, закрытые надолго, начинают скрипеть."))

# ideas: tag: [(name,pic,mod,en_n,en_d,ru_n,ru_d)]
Id={
"CRO":[("CRO_guard_spirit","generic_manpower_bonus","army_defence_factor = 0.05 war_support_factor = 0.03","The National Guard","Volunteers in uniform, mostly the right size.","Национальная гвардия","Добровольцы в форме, по большей части подходящего размера."),("CRO_diaspora_ties","generic_pp_unity_bonus","political_power_factor = 0.05 production_speed_buildings_factor = 0.05","Diaspora Ties","Family abroad is a national resource.","Связи с диаспорой","Семья за рубежом — национальный ресурс.")],
"BOS":[("BOS_defence_councils_spirit","generic_manpower_bonus","army_defence_factor = 0.05 conscription_factor = 0.03","Defence Councils","Every town has its own plan.","Советы обороны","В каждом городе свой план."),("BOS_workshop_network_spirit","generic_production_bonus","industrial_capacity_factory = 0.05 stability_factor = 0.02","The Workshop Network","Many small plants, one working economy.","Сеть мастерских","Много мелких заводов, одна работающая экономика.")],
"SER":[("SER_reserve_system","generic_manpower_bonus","conscription_factor = 0.05 army_defence_factor = 0.03","The Reserve System","A register that is finally accurate.","Система резерва","Реестр, который наконец точен."),("SER_self_reliance","generic_production_bonus","industrial_capacity_factory = 0.05 consumer_goods_factor = -0.02","Self-Reliance","If it cannot be bought, it gets built.","Самообеспечение","Если нельзя купить, значит построим.")],
"MNT":[("MNT_mountain_guard","generic_manpower_bonus","army_defence_factor = 0.05 stability_factor = 0.02","The Mountain Guard","Sure-footed and stubborn.","Горная стража","Уверенная на ногах и упрямая."),("MNT_coast_corridor_spirit","generic_production_bonus","production_speed_buildings_factor = 0.08 political_power_factor = 0.03","The Coast Corridor","A road, a hotel and a harbour.","Прибрежный коридор","Дорога, отель и гавань.")],
"MAC":[("MAC_border_watch","generic_manpower_bonus","army_defence_factor = 0.04 stability_factor = 0.03","Border Watch","Quiet, steady and deliberately dull.","Охрана границы","Тихая, ровная и намеренно скучная."),("MAC_valley_trade","generic_production_bonus","industrial_capacity_factory = 0.05 political_power_factor = 0.03","The Valley Trade","Tobacco, wine and trucks.","Торговля долины","Табак, вино и грузовики.")],
"VOJ":[("VOJ_home_guard","generic_manpower_bonus","conscription_factor = 0.04 stability_factor = 0.03","The Home Guard","Neighbours who know the plain by heart.","Местная оборона","Соседи, знающие равнину наизусть."),("VOJ_granary_economy","generic_production_bonus","industrial_capacity_factory = 0.04 stability_factor = 0.03","The Granary Economy","Fields feed factories.","Экономика житницы","Поля кормят заводы.")],
"KOS":[("KOS_local_committees_spirit","generic_pp_unity_bonus","stability_factor = 0.05 war_support_factor = 0.02","Local Committees","A state made of neighbours.","Местные комитеты","Государство из соседей."),("KOS_family_funds","generic_production_bonus","political_power_factor = 0.05 production_speed_buildings_factor = 0.04","Family Funds","Money from far away holds up a home economy.","Семейные средства","Деньги издалека поддерживают местную экономику.")],
"RSB":[("RSB_local_security","generic_manpower_bonus","army_defence_factor = 0.04 conscription_factor = 0.04","Local Security","A territorial force with a long to-do list.","Местная безопасность","Территориальные силы с длинным списком дел."),("RSB_resource_economy","generic_production_bonus","industrial_capacity_factory = 0.05 production_speed_buildings_factor = 0.03","The Resource Economy","Ore and wood still sell.","Экономика ресурсов","Руда и дерево всё ещё продаются.")],
"RSK":[("RSK_militia_command","generic_manpower_bonus","army_defence_factor = 0.05 war_support_factor = 0.03","Unified Command","One chain of command, more or less.","Единое командование","Одна цепочка командования, более или менее."),("RSK_farm_economy","generic_production_bonus","stability_factor = 0.04 production_speed_buildings_factor = 0.04","The Farm Economy","Fields, tractors and borrowed fuel.","Фермерская экономика","Поля, тракторы и одолженное топливо.")],
"HRZ":[("HRZ_local_defence","generic_manpower_bonus","army_defence_factor = 0.04 conscription_factor = 0.04","Local Defence","A small staff with a large map.","Местная оборона","Небольшой штаб с большой картой."),("HRZ_cooperative_economy","generic_production_bonus","industrial_capacity_factory = 0.05 stability_factor = 0.03","The Cooperative Economy","Small producers pulling in one direction.","Кооперативная экономика","Мелкие производители тянут в одну сторону.")],
"ALB":[("ALB_reformed_army","generic_manpower_bonus","army_defence_factor = 0.05 conscription_factor = 0.04","The Reformed Army","Bunkers plus a plan.","Реформированная армия","Бункеры плюс план."),("ALB_resource_trade","generic_production_bonus","industrial_capacity_factory = 0.05 political_power_factor = 0.04","The Resource Trade","Chrome and copper, now with customers.","Торговля ресурсами","Хром и медь, теперь с покупателями.")],
}
# events: tag: [(en_t,en_d,ru_t,ru_d,(en_a,ru_a,effs),(en_b,ru_b,effs))x2]
Ev={
"CRO":[("Volunteers at the Armoury","More volunteers arrive than there are rifles. Some bring their own.","Добровольцы у арсенала","Добровольцев приходит больше, чем винтовок. Некоторые приносят свои.",("Register everyone","Записать всех",["add_manpower = 3000","add_stability = -0.01"]),("Train a smaller core","Обучить небольшое ядро",["add_war_support = 0.02","add_stability = 0.02"])),
 ("The Phones Start Ringing","Capitals call, each with a different question.","Начинают звонить телефоны","Столицы звонят, у каждой свой вопрос.",("Answer every call","Ответить на каждый звонок",["add_political_power = 40"]),("Wait for the quiet ones","Ждать тех, кто звонит тише",["add_stability = 0.03"]))],
"BOS":[("A Council at Midnight","A municipal council meets in a school gym to decide who guards which road.","Совет в полночь","Муниципальный совет собирается в школьном спортзале, чтобы решить, кто какую дорогу охраняет.",("Share the duties","Разделить обязанности",["add_stability = 0.03","add_political_power = 15"]),("Appoint one commander","Назначить одного командира",["add_war_support = 0.03","add_stability = -0.01"])),
 ("Queues at the Polls","Voters queue early and in good order, which unsettles some observers more than shouting would.","Очереди на участках","Избиратели стоят рано и в порядке, что смущает наблюдателей больше, чем крики.",("Praise the turnout","Отметить явку",["add_political_power = 30","add_stability = 0.02"]),("Call for calm","Призвать к спокойствию",["add_stability = 0.03"]))],
"SER":[("The Missing Spreadsheet","Three ministries keep three different registers of reservists. All claim theirs is correct.","Пропавшая таблица","Три министерства ведут три разных реестра резервистов. Все утверждают, что их реестр верен.",("Merge the registers","Объединить реестры",["add_manpower = 3000"]),("Keep them separate","Оставить раздельными",["add_stability = 0.02"])),
 ("Letters from Abroad","Foreign ministries send polite warnings with an unmistakable subtext.","Письма из-за рубежа","Иностранные министерства присылают вежливые предупреждения с недвусмысленным подтекстом.",("Reply carefully","Ответить осторожно",["add_political_power = 30","add_stability = 0.01"]),("Reject the tone","Отвергнуть тон",["add_war_support = 0.03","add_stability = -0.02"]))],
"MNT":[("Shepherds in Uniform","A battalion forms with a surprising number of dogs.","Пастухи в форме","Формируется батальон с удивительным количеством собак.",("Keep the dogs","Оставить собак",["add_stability = 0.03","add_war_support = 0.01"]),("Reassign the dogs","Перераспределить собак",["add_manpower = 1000","add_stability = 0.01"])),
 ("The Vote in the Mountains","Remote villages vote last and turn out first.","Голосование в горах","Дальние сёла голосуют последними и приходят первыми.",("Celebrate the turnout","Отметить явку",["add_stability = 0.03","add_political_power = 20"]),("Make a formal statement","Сделать официальное заявление",["add_political_power = 30"]))],
"MAC":[("A Quiet Night on the Border","Nothing happens at the border, repeatedly. The guards enjoy it.","Тихая ночь на границе","На границе ничего не происходит, раз за разом. Охране это нравится.",("Keep it that way","Сохранить так",["add_stability = 0.03"]),("Add a second patrol","Добавить второй патруль",["add_manpower = 1500","add_war_support = 0.02"])),
 ("Observers at the Polls","Foreign observers find the vote orderly, which is the best review a referendum can ask for.","Наблюдатели на участках","Иностранные наблюдатели считают голосование упорядоченным — лучший отзыв, о котором может мечтать референдум.",("Publicise the report","Опубликовать отчёт",["add_political_power = 40","add_stability = 0.02"]),("Stay modest","Остаться скромными",["add_stability = 0.03"]))],
"VOJ":[("The Filing Cabinet","The bureau's filing cabinet is the most secure object in the province.","Картотечный шкаф","Картотечный шкаф бюро — самый защищённый объект края.",("Expand the bureau","Расширить бюро",["add_manpower = 2000"]),("Trust the cabinet","Довериться шкафу",["add_stability = 0.02"])),
 ("Five Translations","The status draft is ready in five languages and has a typo in all of them.","Пять переводов","Проект статуса готов на пяти языках и содержит опечатку в каждом.",("Publish anyway","Опубликовать как есть",["add_political_power = 30"]),("Reprint everything","Перепечатать всё",["add_stability = 0.03","add_political_power = -15"]))],
"KOS":[("The Living Room Parliament","A session of the shadow assembly meets in a living room, with tea and a lot of coats.","Парламент в гостиной","Сессия теневого парламента проходит в гостиной с чаем и множеством пальто.",("Hold more sessions","Проводить больше сессий",["add_political_power = 35","add_stability = -0.01"]),("Keep sessions rare","Проводить сессии реже",["add_stability = 0.03"])),
 ("Ballots in a Shoebox","Ballots arrive in cardboard boxes and are counted by candlelight.","Бюллетени в коробке из-под обуви","Бюллетени приходят в картонных коробках и считаются при свечах.",("Publish the result","Опубликовать результат",["add_political_power = 40","add_stability = -0.01"]),("Count again quietly","Пересчитать тихо",["add_stability = 0.03"]))],
"RSB":[("A Pile of Forms","The territorial police receive uniforms, badges and eleven different forms.","Куча бланков","Территориальная полиция получает форму, значки и одиннадцать разных бланков.",("Standardise the forms","Унифицировать бланки",["add_stability = 0.03"]),("Use the old ones","Оставить старые",["add_manpower = 1500"])),
 ("Words in a Crowded Hall","The declaration is read twice because nobody could hear it the first time.","Слова в переполненном зале","Декларацию зачитывают дважды, потому что с первого раза никто не расслышал.",("Read it a third time","Прочесть в третий раз",["add_political_power = 30"]),("Print it","Напечатать",["add_stability = 0.02","add_political_power = 15"]))],
"RSK":[("Lines on the Map","Commanders disagree about where the map lines run, mostly because the map is old.","Линии на карте","Командиры спорят, где проходят линии на карте, в основном потому, что карта старая.",("Draw new lines","Нарисовать новые линии",["add_political_power = 20","add_stability = 0.02"]),("Keep the old ones","Оставить старые",["add_war_support = 0.02"])),
 ("The Unification Question","Councils argue about size, language and who sits at the head of the table.","Вопрос объединения","Советы спорят о размере, языке и о том, кто сядет во главе стола.",("Seek a larger framework","Искать более широкие рамки",["add_political_power = 40","add_stability = -0.01"]),("Stay independent","Остаться независимыми",["add_stability = 0.03","add_war_support = 0.02"]))],
"HRZ":[("A Small Staff","The staff has more maps than people and more ideas than maps.","Небольшой штаб","В штабе больше карт, чем людей, и больше идей, чем карт.",("Hire more staff","Нанять больше людей",["add_manpower = 1500"]),("Simplify the plans","Упростить планы",["add_stability = 0.03"])),
 ("Whose Stamp?","Two offices use two different stamps for the same permit.","Чья печать?","Два учреждения используют две разные печати для одного разрешения.",("Keep one stamp","Оставить одну печать",["add_stability = 0.03"]),("Keep both","Оставить обе",["add_political_power = 20"]))],
"ALB":[("A Walk Among the Bunkers","Officers inspect a bunker line and count concrete mushrooms.","Прогулка среди бункеров","Офицеры осматривают линию бункеров и считают бетонные грибы.",("Repurpose them","Использовать иначе",["add_stability = 0.02","add_manpower = 1000"]),("Preserve them","Сохранить их",["add_war_support = 0.02"])),
 ("Observers in Tirana","Observers watch the count with notebooks and cautious optimism.","Наблюдатели в Тиране","Наблюдатели следят за подсчётом с блокнотами и осторожным оптимизмом.",("Welcome them","Приветствовать их",["add_political_power = 40","add_stability = 0.03"]),("Limit their access","Ограничить доступ",["add_stability = -0.02","add_political_power = 20"]))],
}
esc=lambda s:s.replace('"','\\"')
def rew(tokens,evid):
    out=[]
    for tk in tokens.split():
        if tk.startswith("S:"): out.append(f"add_stability = {tk[2:]}")
        elif tk.startswith("W:"): out.append(f"add_war_support = {tk[2:]}")
        elif tk.startswith("P:"): out.append(f"add_political_power = {tk[2:]}")
        elif tk.startswith("M:"): out.append(f"add_manpower = {tk[2:]}")
        elif tk=="CIV": out.append("YGwar_build_civ = yes")
        elif tk=="MIL": out.append("YGwar_build_mil = yes")
        elif tk=="INF": out.append("YGwar_build_infra = yes")
        elif tk.startswith("I:"): out.append(f"add_ideas = {tk[2:]}")
        elif tk=="E": out.append(f"country_event = {{ id = {evid} days = 2 }}")
        else: raise SystemExit("bad token "+tk)
    return out
en=["l_english:"]; ru=["l_russian:"]
evs=["# YGwar - republic focus events (GENERATED by tools/build_all_focus.py). Namespace YGwarF.","add_namespace = YGwarF",""]
ide=["# YGwar - national spirits for rewritten republic focus trees (GENERATED by tools/build_all_focus.py).","ideas = {","\tcountry = {"]
evn=0; total=0
os.makedirs(f"{OUT}/common/national_focus",exist_ok=True)
for tag,rows in T.items():
    t=["# YGwar - %s focus tree (GENERATED by tools/build_all_focus.py)."%tag,"focus_tree = {",f"\tid = {tag}_focus_tree","\tcountry = {","\t\tfactor = 0",f"\t\tmodifier = {{ add = 100 tag = {tag} }}","\t}",""]
    ids={s:f"{tag}_{rows[s][0]}" for s in ORDER}
    evid={"s1":f"YGwarF.{evn+1}","p3":f"YGwarF.{evn+2}"}
    for s in ORDER:
        slug,tok,en_n,en_d,ru_n,ru_d=rows[s]
        x,y=POS[s]; L=[f"\tfocus = {{\n\t\tid = {ids[s]}\n\t\ticon = {IC[ICON[s]]}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = {COST[s]}"]
        for g in PRE[s]: L.append("\t\tprerequisite = { "+" ".join(f"focus = {ids[p]}" for p in g)+" }")
        if s in EXC: L.append(f"\t\tmutually_exclusive = {{ focus = {ids[EXC[s]]} }}")
        L.append("\t\tai_will_do = { factor = 10 }\n\t\tcompletion_reward = {\n\t\t\t"+"\n\t\t\t".join(rew(tok,evid.get(s,"")))+"\n\t\t}\n\t}\n")
        t.append("\n".join(L)); total+=1
        en+=[f' {ids[s]}:0 "{esc(en_n)}"',f' {ids[s]}_desc:0 "{esc(en_d)}"']; ru+=[f' {ids[s]}:0 "{esc(ru_n)}"',f' {ids[s]}_desc:0 "{esc(ru_d)}"']
    t.append("}")
    open(f"{OUT}/common/national_focus/YGwar_{tag}_focus.txt","w",encoding="utf-8",newline="\n").write("\n".join(t)+"\n")
    for k,pic,mod,en_n,en_d,ru_n,ru_d in Id[tag]:
        ide.append(f"\t\t{k} = {{\n\t\t\tpicture = {pic}\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {mod} }}\n\t\t}}")
        en+=[f' {k}:0 "{esc(en_n)}"',f' {k}_desc:0 "{esc(en_d)}"']; ru+=[f' {k}:0 "{esc(ru_n)}"',f' {k}_desc:0 "{esc(ru_d)}"']
    for et,ed,rt,rd,a,b in Ev[tag]:
        evn+=1; eid=f"YGwarF.{evn}"
        def opt(ch,o): return f"\toption = {{\n\t\tname = {eid}.{ch}\n\t\t"+"\n\t\t".join(o[2])+"\n\t}\n"
        evs.append(f"country_event = {{\n\tid = {eid}\n\ttitle = {eid}.t\n\tdesc = {eid}.d\n\tpicture = GFX_report_event_unrest_in_city\n\tis_triggered_only = yes\n{opt('a',a)}{opt('b',b)}}}\n")
        en+=[f' {eid}.t:0 "{esc(et)}"',f' {eid}.d:0 "{esc(ed)}"',f' {eid}.a:0 "{esc(a[0])}"',f' {eid}.b:0 "{esc(b[0])}"']
        ru+=[f' {eid}.t:0 "{esc(rt)}"',f' {eid}.d:0 "{esc(rd)}"',f' {eid}.a:0 "{esc(a[1])}"',f' {eid}.b:0 "{esc(b[1])}"']
ide+=["\t}","}"]
open(f"{OUT}/common/ideas/YGwar_republic_ideas_v2.txt","w",encoding="utf-8",newline="\n").write("\n".join(ide)+"\n")
open(f"{OUT}/events/YGwar_republic_focus_events.txt","w",encoding="utf-8",newline="\n").write("\n".join(evs)+"\n")
for lang,L,fn in (("english",en,"YGwar_republic_focus_l_english.yml"),("russian",ru,"YGwar_republic_focus_l_russian.yml")):
    open(f"{OUT}/localisation/{lang}/{fn}","w",encoding="utf-8-sig",newline="\n").write("\n".join(L)+"\n")
# old generated file: drop the 11 old trees (file contains nothing else useful) -> remove file
p=f"{OUT}/common/national_focus/YGwar_republic_focus.txt"
if os.path.exists(p): os.remove(p); print("old YGwar_republic_focus.txt removed")
print("focuses:",total,"events:",evn)
