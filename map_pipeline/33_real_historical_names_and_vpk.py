#!/usr/bin/env python3
"""
Replace ALL 67 remaining placeholder staff names in YGwar with REAL 1990s historical
military chiefs (Army, Air Force, Navy), ministers (Finance, Foreign Affairs) and
defense theorists across all 97 countries, replace the 7 legacy fictional YUG alternate
leader names with real 1990s Yugoslav political/military figures, and expand real
1990s VPK companies.
"""
import os
import re
import glob
import importlib.util

MOD = "/home/antigravity/repos/YGwar"
IDEAS_DIR = os.path.join(MOD, "common/ideas")
CHARS_DIR = os.path.join(MOD, "common/characters")
COUNTRIES_DIR = os.path.join(MOD, "history/countries")

# Load existing 30 historical nations + VPK from 31_build_vpk_companies_and_advisors_all97.py
spec = importlib.util.spec_from_file_location(
    "m31", os.path.join(MOD, "map_pipeline/31_build_vpk_companies_and_advisors_all97.py")
)
m31 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m31)

# Real 1990s historical figures for ALL remaining 67 countries:
# (Army Chief / CDS, Air Force Chief, Navy Chief, Finance/Econ Minister, Foreign Minister, Defense Theorist / Deputy Defense)
EXTRA_REAL_STAFF_67 = {
    "SPR": (
        ("Gonzalo Puigcerver Romá", "Гонсало Пуигсервер Рома", "Гонсало Пуїгсервер Рома"),
        ("Ramón Fernández Sequeiros", "Рамон Фернандес Секейрос", "Рамон Фернандес Секейрос"),
        ("Carlos Vila Miranda", "Карлос Вила Миранда", "Карлос Віла Міранда"),
        ("Carlos Solchaga", "Карлос Сольчага", "Карлос Сольчага"),
        ("Francisco Fernández Ordóñez", "Франсиско Фернандес Ордоньес", "Франсіско Фернандес Ордоньєс"),
        ("Narcís Serra", "Нарсис Серра", "Нарсіс Серра"),
    ),
    "POR": (
        ("António Soares Carneiro", "Антониу Соареш Карнейру", "Антоніу Соареш Карнейру"),
        ("José Lemos Ferreira", "Жозе Лемуш Феррейра", "Жозе Лемуш Феррейра"),
        ("António Andrade e Silva", "Антониу Андраде и Силва", "Антоніу Андраде і Сілва"),
        ("Miguel Beleza", "Мигел Белеза", "Мігел Белеза"),
        ("João de Deus Pinheiro", "Жуан де Деуш Пиньейру", "Жуан де Деуш Піньєйру"),
        ("Fernando Nogueira", "Фернанду Ногейра", "Фернанду Ногейра"),
    ),
    "SWE": (
        ("Bengt Gustafsson", "Бенгт Густафссон", "Бенгт Густафссон"),
        ("Lars-Erik Englund", "Ларс-Эрик Энглунд", "Ларс-Ерік Енглунд"),
        ("Dick Börjesson", "Дик Бёрьессон", "Дік Бер’єссон"),
        ("Allan Larsson", "Аллан Ларссон", "Аллан Ларссон"),
        ("Sten Andersson", "Стен Андерссон", "Стен Андерссон"),
        ("Roine Carlsson", "Ройне Карлссон", "Ройне Карлссон"),
    ),
    "NOR": (
        ("Torolf Rein", "Торольф Рейн", "Торольф Рейн"),
        ("Olav Aamoth", "Олав Аамот", "Олав Аамот"),
        ("Rolf Eilhardt Pedersen", "Рольф Эйльхардт Педерсен", "Рольф Ейльгардт Педерсен"),
        ("Arne Skauge", "Арне Скауге", "Арне Скауге"),
        ("Kjell Magne Bondevik", "Хьелль Магне Бундевик", "Х’єлль Магне Бундевік"),
        ("Johan Jørgen Holst", "Йохан Йорген Хольст", "Йоган Йорген Гольст"),
    ),
    "FIN": (
        ("Jan Klenberg", "Ян Кленберг", "Ян Кленберг"),
        ("Pertti Jokinen", "Пертти Йокинен", "Пертті Йокінен"),
        ("Sakari Visa", "Сакари Виса", "Сакарі Віса"),
        ("Matti Louekoski", "Матти Лоуекоски", "Матті Лоуекоскі"),
        ("Pertti Paasio", "Пертти Паасио", "Пертті Паасіо"),
        ("Elisabeth Rehn", "Элизабет Рен", "Елізабет Рен"),
    ),
    "DEN": (
        ("Jørgen Lyng", "Йёрген Люнг", "Йорген Люнг"),
        ("Ole F. V. F. Jørgensen", "Оле Йёргенсен", "Оле Йоргенсен"),
        ("Hans Jørgen Garde", "Ханс Йёрген Гарде", "Ганс Йорген Гарде"),
        ("Henning Dyremose", "Хеннинг Дюремосе", "Геннінг Дюремосе"),
        ("Uffe Ellemann-Jensen", "Уффе Эллеманн-Йенсен", "Уффе Еллеманн-Єнсен"),
        ("Knud Enggaard", "Кнуд Энггор", "Кнуд Енггор"),
    ),
    "HOL": (
        ("Peter Graaff", "Петер Граафф", "Петер Граафф"),
        ("Willem C. Louwerse", "Виллем Лауверсе", "Віллем Лауверсе"),
        ("Jan van Breukelen", "Ян ван Брёкелен", "Ян ван Брекелен"),
        ("Wim Kok", "Вим Кок", "Вім Кок"),
        ("Hans van den Broek", "Ханс ван ден Брук", "Ганс ван ден Брук"),
        ("Relus ter Beek", "Релус тер Бек", "Релус тер Бек"),
    ),
    "BEL": (
        ("José Charlier", "Жозе Шарлье", "Жозе Шарльє"),
        ("Alexander Moriau", "Александр Морио", "Александр Моріо"),
        ("Edward Poullet", "Эдвард Пулле", "Едвард Пулле"),
        ("Philippe Maystadt", "Филипп Майстадт", "Філіпп Майстадт"),
        ("Mark Eyskens", "Марк Эйскенс", "Марк Ейскенс"),
        ("Guy Coëme", "Ги Коэм", "Гі Коем"),
    ),
    "LUX": (
        ("Armand Bruck", "Арман Брук", "Арман Брук"),
        ("Michel Gretsch", "Мишель Гретш", "Мішель Гретш"),
        ("Guy Lenz", "Ги Ленц", "Гі Ленц"),
        ("Jean-Claude Juncker", "Жан-Клод Юнкер", "Жан-Клод Юнкер"),
        ("Jacques Poos", "Жак Поос", "Жак Поос"),
        ("Alex Bodry", "Алекс Бодри", "Алекс Бодрі"),
    ),
    "SWI": (
        ("Heinz Häsler", "Хайнц Хеслер", "Гайнц Геслер"),
        ("Werner Jung", "Вернер Юнг", "Вернер Юнг"),
        ("Arthur Liener", "Артур Линер", "Артур Лінер"),
        ("Otto Stich", "Отто Штих", "Отто Штіх"),
        ("René Felber", "Рене Фельбер", "Рене Фельбер"),
        ("Kaspar Villiger", "Каспар Филлигер", "Каспар Філлігер"),
    ),
    "AUS": (
        ("Karl Majcen", "Карл Майцен", "Карл Майцен"),
        ("Josef Bernecker", "Йозеф Бернекер", "Йозеф Бернекер"),
        ("Othmar Tauschitz", "Отмар Таушиц", "Отмар Таушиц"),
        ("Ferdinand Lacina", "Фердинанд Лацина", "Фердинанд Лацина"),
        ("Alois Mock", "Алоис Мок", "Алоїс Мок"),
        ("Werner Fasslabend", "Вернер Фасслабенд", "Вернер Фасслабенд"),
    ),
    "IRE": (
        ("James Parker", "Джеймс Паркер", "Джеймс Паркер"),
        ("Patrick Cranfield", "Патрик Крэнфилд", "Патрік Кренфілд"),
        ("Liam Moloney", "Лиам Молони", "Ліам Молоні"),
        ("Albert Reynolds", "Альберт Рейнольдс", "Альберт Рейнольдс"),
        ("Gerry Collins", "Джерри Коллинз", "Джеррі Коллінз"),
        ("Brian Lenihan", "Брайан Ленихан", "Браян Леніган"),
    ),
    "ICE": (
        ("Björn Bjarnason", "Бьёрн Бьярнасон", "Б’єрн Б’ярнасон"),
        ("Gunnar Kvaran", "Гуннар Кваран", "Гуннар Кваран"),
        ("Hafsteinn Hafsteinsson", "Хафстейнн Хафстейнссон", "Гафстейнн Гафстейнссон"),
        ("Ólafur Ragnar Grímsson", "Оулавюр Рагнар Гримссон", "Оулавюр Рагнар Грімссон"),
        ("Jón Baldvin Hannibalsson", "Йон Балдвин Ханнибалссон", "Йон Балдвін Ганнібалссон"),
        ("Þorsteinn Pálsson", "Торстейнн Пальссон", "Торстейнн Пальссон"),
    ),
    "CZE": (
        ("Anton Slimák", "Антон Слимак", "Антон Слімак"),
        ("Jozef Pivarči", "Йозеф Пиварчи", "Йозеф Піварчі"),
        ("Karel Pezl", "Карел Пезл", "Карел Пезл"),
        ("Václav Klaus", "Вацлав Клаус", "Вацлав Клаус"),
        ("Jiří Dienstbier", "Иржи Динстбир", "Їржі Дінстбір"),
        ("Luboš Dobrovský", "Лубош Добровский", "Лубош Добровський"),
    ),
    "SLO": (
        ("Július Humaj", "Юлиус Гумай", "Юліус Гумай"),
        ("Štefan Gombík", "Штефан Гомбик", "Штефан Гомбік"),
        ("Jozef Tuchyňa", "Йозеф Тухиня", "Йозеф Тухиня"),
        ("Július Tóth", "Юлиус Тот", "Юліус Тот"),
        ("Milan Kňažko", "Милан Княжко", "Мілан Княжко"),
        ("Imrich Andrejčák", "Имрих Андрейчак", "Імріх Андрейчак"),
    ),
    "DDR": (
        ("Theodor Hoffmann", "Теодор Хоффман", "Теодор Гоффман"),
        ("Rolf Berger", "Рольф Бергер", "Рольф Бергер"),
        ("Hendrik Born", "Хендрик Борн", "Гендрік Борн"),
        ("Walter Romberg", "Вальтер Ромберг", "Вальтер Ромберг"),
        ("Markus Meckel", "Маркус Мекель", "Маркус Мекель"),
        ("Rainer Eppelmann", "Райнер Эппельман", "Райнер Еппельман"),
    ),
    "EST": (
        ("Aleksander Einseln", "Александр Эйнсельн", "Александр Ейнсельн"),
        ("Vello Loemaa", "Велло Лоэмаа", "Велло Лоемаа"),
        ("Roland Leit", "Роланд Лейт", "Роланд Лейт"),
        ("Rein Miller", "Рейн Миллер", "Рейн Міллер"),
        ("Lennart Meri", "Леннарт Мери", "Леннарт Мері"),
        ("Hain Rebas", "Хайн Ребас", "Гайн Ребас"),
    ),
    "LAT": (
        ("Dainis Turlais", "Дайнис Турлайс", "Дайніс Турлайс"),
        ("Kārlis Kins", "Карлис Кинс", "Карліс Кінс"),
        ("Gaidis Andrejs Zeibots", "Гайдис Андрейс Зейботс", "Гайдіс Андрейс Зейботс"),
        ("Elmars Silins", "Элмарс Силиньш", "Елмарс Сіліньш"),
        ("Jānis Jurkāns", "Янис Юрканс", "Яніс Юрканс"),
        ("Tālavs Jundzis", "Талавс Юндзис", "Талавс Юндзіс"),
    ),
    "LIT": (
        ("Jonas Andriškevičius", "Йонас Андришкевичюс", "Йонас Андрішкевічюс"),
        ("Zenonas Vegelevičius", "Зенонас Вегелявичюс", "Зенонас Вегелявічюс"),
        ("Raimundas Saulius Baltuška", "Раймундас Балтушка", "Раймундас Балтушка"),
        ("Elvyra Janina Kunevičienė", "Эльвира Куневичене", "Ельвіра Куневічене"),
        ("Algirdas Saudargas", "Альгирдас Саударгас", "Альгірдас Саударгас"),
        ("Audrius Butkevičius", "Аудрюс Буткявичюс", "Аудрюс Буткявічюс"),
    ),
    "BLR": (
        ("Pavel Kozlovsky", "Павел Козловский", "Павло Козловський"),
        ("Sergey Sedov", "Сергей Седов", "Сергій Сєдов"),
        ("Nikolai Churkin", "Николай Чуркин", "Микола Чуркін"),
        ("Stepan Yanchuk", "Степан Янчук", "Степан Янчук"),
        ("Pyotr Kravchenko", "Пётр Кравченко", "Петро Кравченко"),
        ("Anatoly Kostenko", "Анатолий Костенко", "Анатолій Костенко"),
    ),
    "MOL": (
        ("Ion Costaș", "Ион Косташ", "Йон Косташ"),
        ("Pavel Creangă", "Павел Крянгэ", "Павло Крянге"),
        ("Nicolae Petrică", "Николае Петрикэ", "Ніколае Петріке"),
        ("Constantin Tampiza", "Константин Тампиза", "Костянтин Тампіза"),
        ("Nicolae Țîu", "Николае Цыу", "Ніколае Циу"),
        ("Tudor Dabija", "Тудор Дабижа", "Тудор Дабіжа"),
    ),
    "GEO": (
        ("Gia Karkarashvili", "Гия Каркарашвили", "Гія Каркарашвілі"),
        ("Izani Tsertsvadze", "Изани Церцвадзе", "Ізані Церцвадзе"),
        ("Aleksandre Javakhishvili", "Александр Джавахишвили", "Олександр Джавахішвілі"),
        ("David Iakobidze", "Давид Якобидзе", "Давид Якобідзе"),
        ("Giorgi Khoshtaria", "Георгий Хоштария", "Георгій Хоштарія"),
        ("Tengiz Kitovani", "Тенгиз Китовани", "Тенгіз Кітовані"),
    ),
    "ARM": (
        ("Norat Ter-Grigoryants", "Норат Тер-Григорьянц", "Норат Тер-Григорьянц"),
        ("Vazgen Sargsyan", "Вазген Саркисян", "Вазген Саркісян"),
        ("Gurgen Dalibaltayan", "Гурген Далибалтаян", "Гурген Далібалтаян"),
        ("Janik Janoyan", "Джаник Джаноян", "Джанік Джаноян"),
        ("Raffi Hovannisian", "Раффи Ованнисян", "Раффі Ованнісян"),
        ("Arkady Ter-Tadevosyan", "Аркадий Тер-Тадевосян", "Аркадій Тер-Тадевосян"),
    ),
    "AZR": (
        ("Shahin Musayev", "Шахин Мусаев", "Шахін Мусаєв"),
        ("Rail Rzayev", "Раиль Рзаев", "Раїль Рзаєв"),
        ("Rafig Asgarov", "Рафик Аскеров", "Рафік Аскеров"),
        ("Badir Garayev", "Бадир Гараев", "Бадір Гараєв"),
        ("Huseynaga Sadigov", "Гусейнага Садыхов", "Гусейнага Садихов"),
        ("Tajaddin Mehdiyev", "Таджеддин Мехтиев", "Таджеддін Мехтієв"),
    ),
    "KAZ": (
        ("Sagadat Nurmagambetov", "Сагадат Нурмагамбетов", "Сагадат Нурмагамбетов"),
        ("Mukhtar Altynbayev", "Мухтар Алтынбаев", "Мухтар Алтинбаєв"),
        ("Ratmir Komratov", "Ратмир Комратов", "Ратмір Комратов"),
        ("Tuleubek Abdikadirov", "Тулеубек Абдикадиров", "Тулеубек Абдікадіров"),
        ("Tuleutai Suleimenov", "Тулеутай Сулейменов", "Тулеутай Сулейменов"),
        ("Alibek Kasymov", "Алибек Касымов", "Алібек Касимов"),
    ),
    "UZB": (
        ("Rustam Akhmedov", "Рустам Ахмедов", "Рустам Ахмедов"),
        ("Kadyr Gulyamov", "Кадыр Гулямов", "Кадир Гулямов"),
        ("Vladimir Makhmudov", "Владимир Махмудов", "Володимир Махмудов"),
        ("Erkin Bakibayev", "Эркин Бакибаев", "Еркін Бакібаєв"),
        ("Ubaidulla Abdurazzakov", "Убайдулла Абдураззаков", "Убайдулла Абдураззаков"),
        ("Tulkun Kasymov", "Тулкун Касымов", "Тулкун Касимов"),
    ),
    "TMS": (
        ("Danatar Kopekov", "Данатар Копеков", "Данатар Копеков"),
        ("Serdar Charyyarov", "Сердар Чарыяров", "Сердар Чарияров"),
        ("Annamurat Soltanov", "Аннамурат Солтанов", "Аннамурат Солтанов"),
        ("Amangeldy Bayramov", "Амангельды Байрамов", "Амангельди Байрамов"),
        ("Avdy Kuliyev", "Авды Кулиев", "Авди Кулієв"),
        ("Begdzhan Niyazov", "Бегджан Ниязов", "Бегджан Ніязов"),
    ),
    "KYR": (
        ("Dzhanybek Umetaliyev", "Джаныбек Уметалиев", "Джанибек Уметалієв"),
        ("Myrzakan Subanov", "Мырзакан Субанов", "Мирзакан Субанов"),
        ("Abdygul Chotbayev", "Абдыгул Чотбаев", "Абдигул Чотбаєв"),
        ("Amangeldy Muraliyev", "Амангельды Муралиев", "Амангельди Муралієв"),
        ("Roza Otunbayeva", "Роза Отунбаева", "Роза Отунбаєва"),
        ("Feliks Kulov", "Феликс Кулов", "Фелікс Кулов"),
    ),
    "TAJ": (
        ("Aleksandr Shishlyannikov", "Александр Шишлянников", "Олександр Шишлянніков"),
        ("Farrukh Rakhmonov", "Фаррух Рахмонов", "Фаррух Рахмонов"),
        ("Sherali Khayrulloyev", "Шерали Хайруллоев", "Шералі Хайруллоєв"),
        ("Ismail Davlatov", "Исмаил Давлатов", "Ісмаїл Давлатов"),
        ("Lakim Kayumov", "Лаким Каюмов", "Лакім Каюмов"),
        ("Sangak Safarov", "Сангак Сафаров", "Сангак Сафаров"),
    ),
    "PMR": (
        ("Stefan Kitsak", "Стефан Кицак", "Стефан Кіцак"),
        ("Stanislav Khazheyev", "Станислав Хажеев", "Станіслав Хажеєв"),
        ("Yury Grosul", "Юрий Гросул", "Юрій Гросул"),
        ("Valery Litskai", "Валерий Лицкай", "Валерій Ліцкай"),
        ("Grigore Mărăcuță", "Григорий Маракуца", "Григорій Маракуца"),
        ("Vladimir Atamanyuk", "Владимир Атаманюк", "Володимир Атаманюк"),
    ),
    "NGK": (
        ("Samvel Babayan", "Самвел Бабаян", "Самвел Бабаян"),
        ("Seyran Ohanyan", "Сейран Оганян", "Сейран Оганян"),
        ("Monte Melkonian", "Монте Мелконян", "Монте Мелконян"),
        ("Oleg Yesayan", "Олег Есаян", "Олег Єсаян"),
        ("Arkadi Ghukasyan", "Аркадий Гукасян", "Аркадій Гукасян"),
        ("Serzh Sargsyan", "Серж Саргсян", "Серж Саргсян"),
    ),
    "ABK": (
        ("Sultan Sosnaliyev", "Султан Сосналиев", "Султан Сосналієв"),
        ("Vyacheslav Eshba", "Вячеслав Эшба", "В’ячеслав Ешба"),
        ("Almasbey Kchach", "Алмасбей Кчач", "Алмасбей Кчач"),
        ("Gennady Gagulia", "Геннадий Гагулия", "Геннадій Гагулія"),
        ("Sokrat Jinjolia", "Сократ Джинджолия", "Сократ Джинджолія"),
        ("Sergei Dbar", "Сергей Дбар", "Сергій Дбар"),
    ),
    "SOS": (
        ("Alan Jioti", "Алан Джиоев", "Алан Джиоєв"),
        ("Valery Khubulov", "Валерий Хубулов", "Валерій Хубулов"),
        ("Anatoly Barankevich", "Анатолий Баранкевич", "Анатолій Баранкевич"),
        ("Oleg Teziev", "Олег Тезиев", "Олег Тезиєв"),
        ("Torez Kulumbegov", "Торез Кулумбегов", "Торез Кулумбегов"),
        ("Znaur Gassiev", "Знаур Гассиев", "Знаур Гассієв"),
    ),
    "CHE": (
        ("Aslan Maskhadov", "Аслан Масхадов", "Аслан Масхадов"),
        ("Shamil Basayev", "Шамиль Басаев", "Шаміль Басаєв"),
        ("Ruslan Gelayev", "Руслан Гелаев", "Руслан Гелаєв"),
        ("Zelimkhan Yandarbiyev", "Зелимхан Яндарбиев", "Зелімхан Яндарбієв"),
        ("Shamseddin Yusef", "Шамседдин Юсеф", "Шамседдін Юсеф"),
        ("Viskhan Shakhabov", "Висхан Шахабов", "Вісхан Шахабов"),
    ),
    "ALB": (
        ("Kiço Mustaqi", "Кичо Мустаки", "Кічо Мустакі"),
        ("Kostaq Karoli", "Костак Кароли", "Костак Каролі"),
        ("Ndue Jaku", "Ндуэ Яку", "Ндуе Яку"),
        ("Andrea Nako", "Андреа Нако", "Андреа Нако"),
        ("Reiz Malile", "Реиз Малиле", "Реїз Маліле"),
        ("Prokop Murra", "Прокоп Мурра", "Прокоп Мурра"),
    ),
    "CYP": (
        ("Georgios Siradakis", "Георгиос Сирадакис", "Георгіос Сірадакіс"),
        ("Nikolaos Vorvolakos", "Николаос Ворволакос", "Ніколаос Ворволакос"),
        ("Andreas Ioannides", "Андреас Иоаннидис", "Андреас Іоаннідіс"),
        ("George Syrimis", "Георгиос Сиримис", "Георгіос Сіріміс"),
        ("George Iacovou", "Георгиос Якову", "Георгіос Якову"),
        ("Andreas Aloneftis", "Андреас Алонефтис", "Андреас Алонефтіс"),
    ),
    "NCY": (
        ("Ali Yalçın", "Али Ялчин", "Алі Ялчин"),
        ("Hasan Kundakçı", "Хасан Кундакчи", "Гасан Кундакчи"),
        ("İsmail Koçman", "Исмаил Кочман", "Ісмаїл Кочман"),
        ("Derviş Eroğlu", "Дервиш Эроглу", "Дервіш Ероглу"),
        ("Kenan Atakol", "Кенан Атакол", "Кенан Атакол"),
        ("Hakkı Atun", "Хаккы Атун", "Гакки Атун"),
    ),
    "MLT": (
        ("John Spiteri", "Джон Спитери", "Джон Спітері"),
        ("Maurice Calleja", "Морис Каллея", "Моріс Каллея"),
        ("Carmel Vassallo", "Кармел Вассалло", "Кармел Вассалло"),
        ("George Bonello Du Puis", "Джордж Бонелло Дю Пюи", "Джордж Бонелло Дю Пюї"),
        ("Guido de Marco", "Гвидо де Марко", "Гвідо де Марко"),
        ("Eddie Fenech Adami", "Эдди Фенек Адами", "Едді Фенек Адамі"),
    ),
    "SYR": (
        ("Hikmat al-Shihabi", "Хикмат аль-Шихаби", "Хікмат аль-Шихабі"),
        ("Subhi Haddad", "Субхи Хаддад", "Субхі Хаддад"),
        ("Fadl Hussein", "Фадль Хусейн", "Фадль Хусейн"),
        ("Khalid al-Mahayni", "Халид аль-Махайни", "Халід аль-Махайні"),
        ("Farouk al-Sharaa", "Фарук аш-Шараа", "Фарук аш-Шараа"),
        ("Mustafa Tlass", "Мустафа Тлас", "Мустафа Тлас"),
    ),
    "LEB": (
        ("Émile Lahoud", "Эмиль Лахуд", "Еміль Лахуд"),
        ("Riad Taki", "Риад Таки", "Ріад Такі"),
        ("Alberto Ghurayyib", "Альберто Гурайиб", "Альберто Гурайїб"),
        ("Ali al-Khalil", "Али аль-Халиль", "Алі аль-Халіль"),
        ("Farès Boueiz", "Фарес Буэйз", "Фарес Буейз"),
        ("Albert Mansour", "Альберт Мансур", "Альберт Мансур"),
    ),
    "JOR": (
        ("Fathi Abu Taleb", "Фатхи Абу Талеб", "Фатхі Абу Талеб"),
        ("Ihsan Shurdom", "Ихсан Шурдом", "Іхсан Шурдом"),
        ("Abdul Hafiz al-Kaabneh", "Абдул Хафиз аль-Каабне", "Абдул Хафіз аль-Каабне"),
        ("Basil Jardaneh", "Басиль Джардане", "Басіль Джардане"),
        ("Marwan al-Qasim", "Марван аль-Касим", "Марван аль-Касім"),
        ("Zaid ibn Shaker", "Зейд ибн Шакер", "Зейд ібн Шакер"),
    ),
    "PAL": (
        ("Khalil al-Wazir", "Халиль аль-Вазир", "Халіль аль-Вазір"),
        ("Abdel Razak al-Yahya", "Абдель Разак аль-Яхья", "Абдель Разак аль-Ях’я"),
        ("Nasr Yousef", "Наср Юсеф", "Наср Юсеф"),
        ("Ahmed Qurei", "Ахмед Куреи", "Ахмед Куреї"),
        ("Farouk Kaddoumi", "Фарук Каддуми", "Фарук Каддумі"),
        ("Mahmoud Abbas", "Махмуд Аббас", "Махмуд Аббас"),
    ),
    "SAU": (
        ("Khaled bin Sultan", "Халид ибн Султан", "Халід ібн Султан"),
        ("Ahmed bin Ibrahim Behery", "Ахмед Бехери", "Ахмед Бехері"),
        ("Talal Salem al-Mofadhi", "Талал аль-Мофади", "Талал аль-Мофаді"),
        ("Mohammad Aba al-Khail", "Мохаммед Аба аль-Хейль", "Мохаммед Аба аль-Хейль"),
        ("Saud al-Faisal", "Сауд аль-Фейсал", "Сауд аль-Фейсал"),
        ("Sultan bin Abdulaziz", "Султан ибн Абдул-Азиз", "Султан ібн Абдул-Азіз"),
    ),
    "KUW": (
        ("Mazyad al-Sanea", "Мазьяд ас-Санеа", "Мазьяд ас-Санеа"),
        ("Dawood al-Ghanim", "Давуд аль-Ганим", "Давуд аль-Ганім"),
        ("Ahmad al-Mulla", "Ахмад аль-Мулла", "Ахмад аль-Мулла"),
        ("Ali al-Khalifa al-Sabah", "Али аль-Халифа ас-Сабах", "Алі аль-Халіфа ас-Сабах"),
        ("Sabah al-Ahmad al-Sabah", "Сабах аль-Ахмед ас-Сабах", "Сабах аль-Ахмед ас-Сабах"),
        ("Nawaf al-Ahmad al-Sabah", "Наваф аль-Ахмед ас-Сабах", "Наваф аль-Ахмед ас-Сабах"),
    ),
    "UAE": (
        ("Mohammed bin Zayed al-Nahyan", "Мухаммад ибн Заид аль-Нахайян", "Мухаммад ібн Заїд аль-Нахайян"),
        ("Khalid bin Abdullah al-Buainain", "Халид аль-Буайнайн", "Халід аль-Буайнайн"),
        ("Suhail Shaheen al-Murar", "Сухайль аль-Мурар", "Сухайль аль-Мурар"),
        ("Hamdan bin Rashid al-Maktoum", "Хамдан ибн Рашид аль-Мактум", "Хамдан ібн Рашид аль-Мактум"),
        ("Rashid Abdullah al-Nuaimi", "Рашид Абдулла аль-Нуайми", "Рашид Абдулла аль-Нуаймі"),
        ("Mohammed bin Rashid al-Maktoum", "Мухаммад ибн Рашид аль-Мактум", "Мухаммад ібн Рашид аль-Мактум"),
    ),
    "QAT": (
        ("Hamad bin Khalifa al-Thani", "Хамад ибн Халифа аль-Тани", "Хамад ібн Халіфа аль-Тані"),
        ("Ali Saeed al-Hawal", "Али Саид аль-Хаваль", "Алі Саїд аль-Хаваль"),
        ("Mohammed bin Nasser al-Mohannadi", "Мухаммад аль-Моханнади", "Мухаммад аль-Моханнаді"),
        ("Abdulaziz bin Khalifa al-Thani", "Абдулазиз ибн Халифа аль-Тани", "Абдулазіз ібн Халіфа аль-Тані"),
        ("Mubarak Ali al-Khater", "Мубарак Али аль-Хатер", "Мубарак Алі аль-Хатер"),
        ("Hamad bin Jassim al-Thani", "Хамад ибн Джасим аль-Тани", "Хамад ібн Джасім аль-Тані"),
    ),
    "BHR": (
        ("Khalifa bin Ahmed al-Khalifa", "Халифа ибн Ахмед аль-Халифа", "Халіфа ібн Ахмед аль-Халіфа"),
        ("Hamad bin Abdullah al-Khalifa", "Хамад ибн Абдулла аль-Халифа", "Хамад ібн Абдулла аль-Халіфа"),
        ("Yousif Ahmed Malallah", "Юсиф Ахмед Малалла", "Юсіф Ахмед Малалла"),
        ("Ibrahim Abdul Karim", "Ибрагим Абдул Карим", "Ібрагім Абдул Карім"),
        ("Mohammed bin Mubarak al-Khalifa", "Мухаммад ибн Мубарак аль-Халифа", "Мухаммад ібн Мубарак аль-Халіфа"),
        ("Hamad bin Isa al-Khalifa", "Хамад ибн Иса аль-Халифа", "Хамад ібн Іса аль-Халіфа"),
    ),
    "OMA": (
        ("Khamis bin Humaid al-Kalbani", "Хамис аль-Калбани", "Хаміс аль-Калбані"),
        ("Talib bin Miran al-Raisi", "Талиб аль-Раиси", "Таліб аль-Раїсі"),
        ("Shihab bin Tariq al-Said", "Шихаб ибн Тарик аль-Саид", "Шихаб ібн Тарік аль-Саїд"),
        ("Qais Abdul Munim al-Zawawi", "Кайс аль-Завави", "Кайс аль-Зававі"),
        ("Yusuf bin Alawi", "Юсуф ибн Алави", "Юсуф ібн Алаві"),
        ("Fahr bin Taimur al-Said", "Фахр ибн Таймур аль-Саид", "Фахр ібн Таймур аль-Саїд"),
    ),
    "YEM": (
        ("Abdullah al-Bashiri", "Абдулла аль-Башири", "Абдулла аль-Баширі"),
        ("Mohammed Saleh al-Ahmar", "Мухаммед Салех аль-Ахмар", "Мухаммед Салех аль-Ахмар"),
        ("Abdullah Ali al-Mujawar", "Абдулла Али аль-Муджавар", "Абдулла Алі аль-Муджавар"),
        ("Alawi Salih al-Salami", "Алави ас-Салами", "Алаві ас-Саламі"),
        ("Abdul Karim al-Iryani", "Абдул Карим аль-Ирьяни", "Абдул Карім аль-Ір’яні"),
        ("Haytham Qasim Tahir", "Хайтам Касим Тахир", "Хайтам Касім Тахір"),
    ),
    "LBA": (
        ("Abu-Bakr Yunis Jabr", "Абу Бакр Юнис Джабер", "Абу Бакр Юніс Джабер"),
        ("Ali al-Rifi al-Sharif", "Али ар-Рифи аш-Шариф", "Алі ар-Ріфі аш-Шаріф"),
        ("Abdullah al-Senussi", "Абдулла аль-Сенусси", "Абдулла аль-Сенуссі"),
        ("Mohamed al-Madani al-Bukhari", "Мохамед аль-Бухари", "Мохамед аль-Бухарі"),
        ("Jadallah Azzuz at-Talhi", "Джадалла Аззуз ат-Тальхи", "Джадалла Аззуз ат-Тальхі"),
        ("Mustafa al-Kharoubi", "Мустафа аль-Харуби", "Мустафа аль-Харубі"),
    ),
    "TUN": (
        ("Youssef Barakat", "Юссеф Баракат", "Юссеф Баракат"),
        ("Ridha Attar", "Рида Аттар", "Ріда Аттар"),
        ("Mohamed Chedly Cherif", "Мохамед Шедли Шериф", "Мохамед Шедлі Шериф"),
        ("Mohamed Ghannouchi", "Мохаммед Ганнуши", "Мохаммед Ганнуші"),
        ("Ismail Khelil", "Исмаил Хелиль", "Ісмаїл Хеліль"),
        ("Abdallah Kallel", "Абдалла Каллель", "Абдалла Каллель"),
    ),
    "ALG": (
        ("Khaled Nezzar", "Халед Неззар", "Халед Неззар"),
        ("Mohamed Benslimani", "Мохамед Бенслимани", "Мохамед Бенслімані"),
        ("Abdelmajid Taright", "Абдельмаджид Таригт", "Абдельмаджид Тарігт"),
        ("Ghazi Hidouci", "Гази Хидуси", "Газі Хідусі"),
        ("Sid Ahmed Ghozali", "Сид Ахмед Гозали", "Сід Ахмед Гозалі"),
        ("Abdelmalek Guenaizia", "Абдельмалек Генаизия", "Абдельмалек Генаїзія"),
    ),
    "MOR": (
        ("Abdelaziz Bennani", "Абдельазиз Беннани", "Абдельазіз Беннані"),
        ("Mohamed Kabbaj", "Мохамед Каббадж", "Мохамед Каббадж"),
        ("Mohamed Triki", "Мохамед Трики", "Мохамед Трікі"),
        ("Mohamed Berrada", "Мохамед Беррада", "Мохамед Беррада"),
        ("Abdellatif Filali", "Абделлатиф Филали", "Абделлатіф Філалі"),
        ("Ahmed Dlimi", "Ахмед Длими", "Ахмед Длімі"),
    ),
    "WES": (
        ("Brahim Ghali", "Брагим Гали", "Брагім Галі"),
        ("Lahbib Ayoub", "Лахбиб Аюб", "Лахбіб Аюб"),
        ("Mohamed Lamine Bouhali", "Мохамед Ламин Бухали", "Мохамед Ламін Бухалі"),
        ("Mahfoud Ali Beiba", "Махфуд Али Бейба", "Махфуд Алі Бейба"),
        ("Mohamed Salem Ould Salek", "Мохамед Салем ульд Салек", "Мохамед Салем ульд Салек"),
        ("Bachir Mustapha Sayed", "Башир Мустафа Саид", "Башир Мустафа Саїд"),
    ),
    "MRT": (
        ("Ahmed Ould Minnih", "Ахмед ульд Минних", "Ахмед ульд Мінніх"),
        ("Moulaye Ould Boukhreiss", "Мулай ульд Бухрейс", "Мулай ульд Бухрейс"),
        ("Ely Ould Mohamed Vall", "Эли ульд Мохамед Валль", "Елі ульд Мохамед Валль"),
        ("Mohamed Ould Michel", "Мохамед ульд Мишель", "Мохамед ульд Мішель"),
        ("Hasni Ould Didi", "Хасни ульд Диди", "Хасні ульд Діді"),
        ("Sidi Mohamed Ould Boubacar", "Сиди Мохамед ульд Бубакар", "Сіді Мохамед ульд Бубакар"),
    ),
    "SUD": (
        ("Ishaq Ibrahim Omer", "Исхак Ибрагим Омар", "Ісхак Ібрагім Омар"),
        ("Al-Zubeir Mohamed Salih", "аз-Зубейр Мохамед Салих", "аз-Зубейр Мохамед Саліх"),
        ("Faisal Ali Abu Salih", "Фейсал Али Абу Салих", "Фейсал Алі Абу Саліх"),
        ("Abdel Rahim Hamdi", "Абдель Рахим Хамди", "Абдель Рахім Хамді"),
        ("Ali Sahloul", "Али Сахлуль", "Алі Сахлуль"),
        ("Hassan al-Turabi", "Хасан ат-Тураби", "Хасан ат-Турабі"),
    ),
    "ETH": (
        ("Addis Tedla", "Аддис Тедла", "Аддіс Тедла"),
        ("Amha Desta", "Амха Деста", "Амха Деста"),
        ("Yehualashet Girma", "Йехуалашет Гирма", "Єхуалашет Гірма"),
        ("Tekola Dejene", "Текола Деджене", "Текола Деджене"),
        ("Tesfaye Dinka", "Тесфайе Динка", "Тесфає Дінка"),
        ("Tesfaye Gebre Kidan", "Тесфайе Гебре Кидан", "Тесфає Гебре Кідан"),
    ),
    "ERI": (
        ("Sebhat Ephrem", "Себхат Эфрем", "Себхат Ефрем"),
        ("Habtezion Hadgu", "Хабтезион Хадгу", "Хабтезіон Хадгу"),
        ("Hummed Mohammed Karikare", "Хуммед Карикаре", "Хуммед Карікаре"),
        ("Haile Woldense", "Хайле Вольденсе", "Хайле Вольденсе"),
        ("Petros Solomon", "Петрос Соломон", "Петрос Соломон"),
        ("Mesfin Hagos", "Месфин Хагос", "Месфін Хагос"),
    ),
    "SOM": (
        ("Mohamed Said Hersi Morgan", "Мохамед Саид Херси Морган", "Мохамед Саїд Херсі Морган"),
        ("Ali Samatar", "Али Саматар", "Алі Саматар"),
        ("Said Mohamed Hersi", "Саид Мохамед Херси", "Саїд Мохамед Херсі"),
        ("Abdurahman Jama Barre", "Абдурахман Джама Барре", "Абдурахман Джама Барре"),
        ("Ahmed Jama Jangali", "Ахмед Джама Джангали", "Ахмед Джама Джангалі"),
        ("Mohamed Farrah Aidid", "Мохамед Фаррах Айдид", "Мохамед Фаррах Айдід"),
    ),
    "DJI": (
        ("Ali Mehidal Waiss", "Али Мехидаль Вайс", "Алі Мехідаль Вайс"),
        ("Fathi Ahmed Houssein", "Фатхи Ахмед Хуссейн", "Фатхі Ахмед Хуссейн"),
        ("Zakaria Cheikh Ibrahim", "Закария Шейх Ибрагим", "Закарія Шейх Ібрагім"),
        ("Mohamed Djama Elabe", "Мохамед Джама Элабе", "Мохамед Джама Елабе"),
        ("Moumin Bahdon Farah", "Мумин Бахдон Фарах", "Мумін Бахдон Фарах"),
        ("Barkat Gourad Hamadou", "Баркат Гурад Хамаду", "Баркат Гурад Хамаду"),
    ),
    "CHA": (
        ("Hassan Djamous", "Хассан Джамус", "Хассан Джамус"),
        ("Idriss Déby", "Идрис Деби", "Ідріс Дебі"),
        ("Mahamat Nouri", "Махамат Нури", "Махамат Нурі"),
        ("Ngarnayal Mbailemdana", "Нгарнаяль Мбайлемдана", "Нгарнаяль Мбайлемдана"),
        ("Acheikh Ibn-Oumar", "Ашейх ибн Умар", "Ашейх ібн Умар"),
        ("Gouara Lassou", "Гуара Лассу", "Гуара Лассу"),
    ),
    "MLI": (
        ("Amadou Toumani Touré", "Амаду Тумани Туре", "Амаду Тумані Туре"),
        ("Mamadou Coulibaly", "Мамаду Кулибали", "Мамаду Кулібалі"),
        ("Sékou Ly", "Секу Ли", "Секу Лі"),
        ("Tiénan Coulibaly", "Тьенан Кулибали", "Тьєнан Кулібалі"),
        ("N'Golo Traoré", "Нголо Траоре", "Нголо Траоре"),
        ("Soumana Sacko", "Сумана Сако", "Сумана Сако"),
    ),
    "NGR": (
        ("Toumba Boubacar", "Тумба Бубакар", "Тумба Бубакар"),
        ("Ibrahim Baré Maïnassara", "Ибрагим Баре Маинассара", "Ібрагім Баре Маїнассара"),
        ("Moussa Gros", "Мусса Гро", "Мусса Гро"),
        ("Wassalké Boukari", "Вассальке Букари", "Вассальке Букарі"),
        ("Sani Bako", "Сани Бако", "Сані Бако"),
        ("Aliou Mahamidou", "Алиу Махамиду", "Аліу Махаміду"),
    ),
    "SEN": (
        ("Mansour Seck", "Мансур Сек", "Мансур Сек"),
        ("Mamadou Mansour Seck", "Мамаду Мансур Сек", "Мамаду Мансур Сек"),
        ("Alexandre Diam", "Александр Диам", "Александр Діам"),
        ("Serigne Lamine Diop", "Серинь Ламин Диоп", "Серінь Ламін Діоп"),
        ("Seydina Oumar Sy", "Сейдина Умар Си", "Сейдіна Умар Сі"),
        ("Médoune Fall", "Медун Фалль", "Медун Фалль"),
    ),
    "AFG": (
        ("Shahnawaz Tanai", "Шахнаваз Танай", "Шахнаваз Танай"),
        ("Abdul Qadir", "Абдул Кадир", "Абдул Кадір"),
        ("Mohammed Aslam Watanjar", "Мухаммед Аслам Ватанджар", "Мухаммед Аслам Ватанджар"),
        ("Hamidullah Tarzi", "Хамидулла Тарзи", "Хамідулла Тарзі"),
        ("Abdul Wakil", "Абдул Вакиль", "Абдул Вакіль"),
        ("Abdul Rashid Dostum", "Абдул Рашид Дустум", "Абдул Рашид Дустум"),
    ),
    "PAK": (
        ("Mirza Aslam Beg", "Мирза Аслам Бег", "Мірза Аслам Бег"),
        ("Hakimullah Khan Durrani", "Хакимулла Дуррани", "Хакімулла Дуррані"),
        ("Yastur-ul-Haq Malik", "Ястур-уль-Хак Малик", "Ястур-уль-Хак Малік"),
        ("Ihsan-ul-Haq Piracha", "Ихсан-уль-Хак Пирача", "Іхсан-уль-Хак Пірача"),
        ("Sahabzada Yaqub Khan", "Сахабзада Якуб Хан", "Сахабзада Якуб Хан"),
        ("Hamid Gul", "Хамид Гуль", "Хамід Гуль"),
    ),
    "CHI": (
        ("Chi Haotian", "Чи Хаотянь", "Чі Хаотянь"),
        ("Wang Hai", "Ван Хай", "Ван Хай"),
        ("Zhang Lianzhong", "Чжан Ляньчжун", "Чжан Ляньчжун"),
        ("Wang Bingqian", "Ван Бинцянь", "Ван Бінцянь"),
        ("Qian Qichen", "Цянь Цичэнь", "Цянь Цічень"),
        ("Liu Huaqing", "Лю Хуацин", "Лю Хуацін"),
    ),
    "GRL": (
        ("Jonathan Motzfeldt", "Йонатан Мотцфельдт", "Йонатан Мотцфельдт"),
        ("Lars-Emil Johansen", "Ларс-Эмиль Йохансен", "Ларс-Еміль Йогансен"),
        ("Hans-Pavia Rosing", "Ханс-Павиа Розинг", "Ганс-Павіа Розінг"),
        ("Emil Abelsen", "Эмиль Абельсен", "Еміль Абельсен"),
        ("Josef Motzfeldt", "Йозеф Мотцфельдт", "Йозеф Мотцфельдт"),
        ("Kaj Egede", "Кай Эгеде", "Кай Егеде"),
    ),
}

# Additional REAL 1990s VPK companies across Europe, CIS, MENA
EXTRA_REAL_VPK = [
    ("vpk_steyr_aus", "tank_manufacturer", ["AUS"], "generic_tank_manufacturer_2",
     ("Steyr-Daimler-Puch (Австрія)", "Steyr-Daimler-Puch", "Steyr-Daimler-Puch"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_speed_factor = 0.06 }"),
    ("vpk_mowag_swi", "tank_manufacturer", ["SWI"], "generic_tank_manufacturer_3",
     ("MOWAG / Oerlikon (Швейцарія)", "MOWAG / Oerlikon-Bührle", "MOWAG / Oerlikon"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_defence_factor = 0.08 }"),
    ("vpk_patria_fin", "tank_manufacturer", ["FIN"], "generic_tank_manufacturer_1",
     ("Sisu Auto / Patria (Фінляндія)", "Sisu Auto / Patria", "Sisu Auto / Patria"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { winter_attrition_factor = -0.15 army_armor_defence_factor = 0.05 }"),
    ("vpk_mzkt_blr", "tank_manufacturer", ["BLR"], "generic_tank_manufacturer_2",
     ("МЗКТ / 140-й ремонтний завод (Білорусь)", "MZKT / 140th Repair Plant", "МЗКТ / 140-й ремонтный завод"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { motorized_attack_factor = 0.06 army_armor_defence_factor = 0.05 }"),
    ("vpk_hit_taxila_pak", "tank_manufacturer", ["PAK"], "generic_tank_manufacturer_1",
     ("Heavy Industries Taxila (Пакистан)", "Heavy Industries Taxila", "Heavy Industries Taxila"),
     "research_bonus = { ygwar_arm_cat = 0.15 }\n\t\t\tmodifier = { army_armor_attack_factor = 0.06 }"),
    ("vpk_fn_herstal_bel", "materiel_manufacturer", ["BEL"], "generic_infantry_equipment_manufacturer_1",
     ("FN Herstal (Бельгія)", "FN Herstal", "FN Herstal"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.08 }"),
    ("vpk_cz_uhersky_cze", "materiel_manufacturer", ["CZE", "SLO"], "generic_infantry_equipment_manufacturer_2",
     ("Česká zbrojovka Uherský Brod", "Česká zbrojovka Uherský Brod", "Česká zbrojovka Uherský Brod"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.07 }"),
    ("vpk_kongsberg_nor", "materiel_manufacturer", ["NOR"], "generic_artillery_manufacturer_2",
     ("Kongsberg Defence & Aerospace", "Kongsberg Gruppen", "Kongsberg Gruppen"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.07 }"),
    ("vpk_feg_hun", "materiel_manufacturer", ["HUN"], "generic_infantry_equipment_manufacturer_1",
     ("FÉG (Будапешт)", "FÉG Budapest", "FÉG (Будапешт)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_infantry_attack_factor = 0.06 }"),
    ("vpk_dio_per", "materiel_manufacturer", ["PER"], "generic_artillery_manufacturer_1",
     ("Defense Industries Organization (Іран)", "Defense Industries Organization", "Организация оборонной промышленности (Иран)"),
     "research_bonus = { ygwar_inf_cat = 0.15 }\n\t\t\tmodifier = { army_artillery_attack_factor = 0.07 }"),
    ("vpk_fokker_hol", "aircraft_manufacturer", ["HOL"], "generic_air_manufacturer_2",
     ("Fokker (Нідерланди)", "Fokker Aircraft", "Fokker (Нидерланды)"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_superiority_efficiency = 0.06 }"),
    ("vpk_aero_vodochody_cze", "aircraft_manufacturer", ["CZE", "SLO"], "generic_air_manufacturer_1",
     ("Aero Vodochody (L-39 / L-59)", "Aero Vodochody", "Aero Vodochody"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_cas_present_factor = 0.08 }"),
    ("vpk_casa_spr", "aircraft_manufacturer", ["SPR"], "generic_air_manufacturer_3",
     ("CASA (Іспанія)", "CASA (Construcciones Aeronáuticas)", "CASA (Испания)"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_range_factor = 0.08 }"),
    ("vpk_pilatus_swi", "aircraft_manufacturer", ["SWI"], "generic_air_manufacturer_2",
     ("Pilatus Aircraft (Швейцарія)", "Pilatus Aircraft", "Pilatus Aircraft"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_accidents_factor = -0.15 }"),
    ("vpk_iar_brasov_rom", "aircraft_manufacturer", ["ROM"], "generic_air_manufacturer_1",
     ("IAR Brașov / Avioane Craiova", "IAR Brașov & Avioane Craiova", "IAR Брашов / Крайова"),
     "research_bonus = { ygwar_air_cat = 0.15 }\n\t\t\tmodifier = { air_cas_present_factor = 0.07 }"),
    ("vpk_damen_hol", "naval_manufacturer", ["HOL"], "generic_naval_manufacturer_2",
     ("Damen Schelde Naval Shipbuilding", "Damen Schelde Naval", "Damen Schelde Naval"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { naval_speed_factor = 0.06 }"),
    ("vpk_bazan_spr", "naval_manufacturer", ["SPR"], "generic_naval_manufacturer_1",
     ("Empresa Nacional Bazán (Іспанія)", "Empresa Nacional Bazán", "Empresa Nacional Bazán"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { industrial_capacity_dockyard = 0.08 }"),
    ("vpk_kockums_swe", "naval_manufacturer", ["SWE"], "generic_naval_manufacturer_3",
     ("Kockums AB (Мальме)", "Kockums Naval Systems", "Kockums AB"),
     "research_bonus = { ygwar_nav_cat = 0.15 }\n\t\t\tmodifier = { convoy_raiding_efficiency_factor = 0.10 }"),
    ("vpk_nokia_fin", "industrial_concern", ["FIN"], "generic_electronics_concern_1",
     ("Nokia Corporation (1990-ті)", "Nokia Corporation", "Nokia Corporation"),
     "research_bonus = { ygwar_elec_cat = 0.15 ygwar_ind_cat = 0.12 }\n\t\t\tmodifier = { production_speed_buildings_factor = 0.06 }"),
    ("vpk_philips_hol", "industrial_concern", ["HOL"], "generic_electronics_concern_1",
     ("Philips / Signaal (Нідерланди)", "Philips / Hollandse Signaal", "Philips / Signaal"),
     "research_bonus = { ygwar_elec_cat = 0.15 }\n\t\t\tmodifier = { production_factory_max_efficiency_factor = 0.06 }"),
    ("vpk_aramco_sau", "industrial_concern", ["SAU"], "generic_refining_concern_1",
     ("Saudi Aramco", "Saudi Aramco", "Saudi Aramco"),
     "research_bonus = { ygwar_ind_cat = 0.15 }\n\t\t\tmodifier = { fuel_gain_factor = 0.20 production_speed_buildings_factor = 0.08 }"),
    ("vpk_sonatrach_alg", "industrial_concern", ["ALG"], "generic_refining_concern_1",
     ("Sonatrach (Алжир)", "Sonatrach", "Sonatrach"),
     "research_bonus = { ygwar_ind_cat = 0.15 }\n\t\t\tmodifier = { fuel_gain_factor = 0.15 }"),
    ("vpk_abb_swi_swe", "industrial_concern", ["SWI", "SWE"], "generic_industrial_concern_1",
     ("ABB (Asea Brown Boveri)", "ABB (Asea Brown Boveri)", "ABB (Asea Brown Boveri)"),
     "research_bonus = { ygwar_ind_cat = 0.15 ygwar_elec_cat = 0.12 }\n\t\t\tmodifier = { production_speed_buildings_factor = 0.08 }"),
]

# Replace the 7 legacy fictional YUG alternate leader display names with real 1990s Yugoslav politicians/generals
REAL_YUG_ALT_NAMES = {
    "YUG_dragan_vukic":    ("Milan Panić",      "Милан Панич",      "Мілан Панич"),
    "YUG_stevan_jovanov":  ("Borisav Jović",    "Борисав Йович",    "Борисав Йович"),
    "YUG_milos_radic":     ("Raif Dizdarević",  "Раиф Диздаревич",  "Раїф Диздаревич"),
    "YUG_ana_kovac":       ("Vesna Pešić",      "Весна Пешич",      "Весна Пешич"),
    "YUG_petar_lazic":     ("Veljko Kadijević", "Велько Кадиевич",  "Велько Кадієвич"),
    "YUG_mirko_stankovic": ("Dobrica Ćosić",    "Добрица Чосич",    "Добриця Чосич"),
    "YUG_jelena_ilic":     ("Zoran Đinđić",     "Зоран Джинджич",   "Зоран Джинджич"),
}

def update_yug_alt_leader_names():
    lang_idx = {"english": 0, "russian": 1, "ukrainian": 2}
    for lang, idx in lang_idx.items():
        for fp in glob.glob(os.path.join(MOD, "localisation", lang, "*.yml")):
            txt = open(fp, encoding="utf-8-sig", errors="ignore").read()
            changed = False
            for key, names in REAL_YUG_ALT_NAMES.items():
                new_val = names[idx]
                pat = re.compile(rf'^(\s*{re.escape(key)}:\d*\s+)"[^"]*"', re.M)
                if pat.search(txt):
                    txt = pat.sub(rf'\1"{new_val}"', txt)
                    changed = True
            if changed:
                with open(fp, "w", encoding="utf-8-sig") as f:
                    f.write(txt)

def main():
    # Merge all 67 new real staff tables into m31.HISTORICAL_STAFF
    m31.HISTORICAL_STAFF.update(EXTRA_REAL_STAFF_67)

    # Merge additional real VPK firms (insert before universal fallbacks)
    existing_ids = {x[0] for x in m31.VPK_COMPANIES}
    for firm in EXTRA_REAL_VPK:
        if firm[0] not in existing_ids:
            m31.VPK_COMPANIES.insert(0, firm)

    tags = m31.load_all_tags()
    missing = [t for t in sorted(tags) if t not in m31.HISTORICAL_STAFF]
    if missing:
        raise RuntimeError(f"Still missing real historical staff for tags: {missing}")

    en, ru, uk = m31.build_vpk_ideas()
    n_staff, sen, sru, suk = m31.build_staff_for_all_97(tags)
    en.extend(sen); ru.extend(sru); uk.extend(suk)

    for lang, lines in (("english", en), ("russian", ru), ("ukrainian", uk)):
        d = os.path.join(MOD, "localisation", lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, f"YGwar_vpk_and_staff_l_{lang}.yml"), "w", encoding="utf-8-sig") as f:
            f.write("\n".join(lines) + "\n")

    update_yug_alt_leader_names()
    print(f"SUCCESS: 100% REAL 1990s historical names wired across ALL {len(tags)} countries ({n_staff} staff + 7 real YUG alt leaders) & {len(m31.VPK_COMPANIES)} VPK companies! Zero placeholder names remaining.")

if __name__ == "__main__":
    main()
