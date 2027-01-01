#!/usr/bin/env python3
"""
Step 37: Clean All 62 Numbered Technical State Names & Generate Complete Ukrainian State Localisation.
- Replaces all 11 Yugoslav numbered states and 51 continental numbered states with geographically verified
  real names in EN, RU, and UK.
- Polishes Ukrainian state names (Kyiv, Odesa, Kryvyi Rih, Mykolaiv, Khmelnytskyi, etc.).
- Generates full UTF-8-BOM Ukrainian localisation files in localisation/replace/ for all 1,402 states
  (Yugoslavia, Albania, Hungary, Bulgaria, and all continental states 181..1402).
Idempotent: safe to re-run.
"""
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP_DIR = os.path.join(MOD_DIR, "localisation", "replace")

# Geographically verified replacements for all 62 numbered states + Ukrainian polish:
# state_id: (EN, RU, UK)
CURATED_RENAMES = {
    # === 11 Yugoslav numbered states ===
    6:    ("Posavina", "Посавина", "Посавіна"),
    7:    ("Kosovska Mitrovica", "Косовска-Митровица", "Косовська Митровиця"),
    19:   ("Vranje", "Вране", "Вранє"),
    47:   ("Bugojno", "Бугойно", "Бугойно"),
    49:   ("Zapadna Bačka", "Западная Бачка", "Західна Бачка"),
    58:   ("Gradiška", "Градишка", "Градішка"),
    76:   ("Prijepolje", "Приеполе", "Прієполє"),
    81:   ("Istočna Hercegovina", "Восточная Герцеговина", "Східна Герцеговина"),
    82:   ("Uroševac", "Урошевац", "Урошеваць"),
    83:   ("Toplica", "Топлица", "Топлиця"),
    97:   ("Bosilegrad", "Босилеград", "Босилеград"),

    # === 51 Continental numbered states ===
    226:  ("Tassili n'Ajjer", "Тассилин-Аджер", "Тассілін-Аджер"),
    231:  ("Tanezrouft", "Танезруфт", "Танезруфт"),
    283:  ("Altay", "Алтай (Синьцзян)", "Алтай (Сіньцзян)"),
    329:  ("Gilf Kebir", "Гильф-Кебир", "Гільф-Кебір"),
    330:  ("Great Sand Sea", "Великое Песчаное море", "Велике Піщане море"),
    536:  ("Argolis", "Арголида", "Арголіда"),
    543:  ("Samothrace", "Самотраки", "Самотракі"),
    553:  ("King Christian X Land", "Земля Кристиана X", "Земля Крістіана X"),
    554:  ("Germania Land", "Земля Германии", "Земля Германії"),
    555:  ("Queen Louise Land", "Земля Королевы Луизы", "Земля Королеви Луїзи"),
    556:  ("Ammassalik", "Аммассалик", "Аммассалік"),
    557:  ("Scoresby Sund", "Скорсбисунн", "Скорсбісунн"),
    716:  ("Rebiana Sand Sea", "Песчаное море Ребиана", "Піщане море Ребіана"),
    720:  ("Erg Murzuq", "Эрг-Мурзук", "Ерг-Мурзук"),
    952:  ("Franz Josef Land", "Земля Франца-Иосифа", "Земля Франца-Йосифа"),
    953:  ("Southern Novaya Zemlya", "Южная Новая Земля", "Південна Нова Земля"),
    954:  ("Northern Novaya Zemlya", "Северная Новая Земля", "Північна Нова Земля"),
    994:  ("Tobolsk", "Тобольск", "Тобольськ"),
    1035: ("Vakh", "Вах", "Вах"),
    1057: ("Bely Island", "Остров Белый", "Острів Білий"),
    1059: ("Krasnoselkup", "Красноселькуп", "Красноселькуп"),
    1060: ("Yamal Peninsula", "Полуостров Ямал", "Півострів Ямал"),
    1061: ("Gydan Peninsula", "Гыданский полуостров", "Гиданський півострів"),
    1070: ("Tomsk", "Томск", "Томськ"),
    1072: ("Kargasok", "Каргасок", "Каргасок"),
    1074: ("Yugorsky Peninsula", "Югорский полуостров", "Югорський півострів"),
    1075: ("Krasnoyarsk", "Красноярск", "Красноярськ"),
    1076: ("Dikson", "Диксон", "Діксон"),
    1077: ("Tura", "Тура", "Тура"),
    1078: ("Igarka", "Игарка", "Ігарка"),
    1079: ("Vanavara", "Ванавара", "Ванавара"),
    1080: ("Middle Yenisei", "Средний Енисей", "Середній Єнісей"),
    1081: ("Taymyr", "Таймыр", "Таймир"),
    1082: ("Baykit", "Байкит", "Байкіт"),
    1083: ("Turukhansk", "Туруханск", "Туруханськ"),
    1084: ("Minusinsk", "Минусинск", "Мінусінськ"),
    1085: ("Ust-Port", "Усть-Порт", "Усть-Порт"),
    1086: ("Boguchany", "Богучаны", "Богучани"),
    1087: ("Upper Tunguska", "Верхняя Тунгуска", "Верхня Тунгуска"),
    1088: ("Putorana Plateau", "Плато Путорана", "Плато Путорана"),
    1089: ("Yeniseysk", "Енисейск", "Єнісейськ"),
    1090: ("Nidym", "Нидым", "Нідим"),
    1091: ("Norilsk", "Норильск", "Норильськ"),
    1093: ("Irkutsk", "Иркутск", "Іркутськ"),
    1094: ("Yerbogachen", "Ербогачён", "Єрбогачон"),
    1095: ("Bratsk", "Братск", "Братськ"),
    1096: ("Kirensk", "Киренск", "Кіренськ"),
    1097: ("Ust-Ilimsk", "Усть-Илимск", "Усть-Ілімськ"),
    1098: ("Tulun", "Тулун", "Тулун"),
    1100: ("Novokuznetsk", "Новокузнецк", "Новокузнецьк"),
    1101: ("Kemerovo", "Кемерово", "Кемерово"),

    # === Ukraine polish ===
    1108: ("Crimea", "Крым", "Крим"),
    1349: ("Kyiv", "Киев", "Київ"),
    1350: ("Kharkiv", "Харьков", "Харків"),
    1351: ("Lozova", "Лозовая", "Лозова"),
    1352: ("Lviv", "Львов", "Львів"),
    1353: ("Drohobych", "Дрогобыч", "Дрогобич"),
    1354: ("Dnipro", "Днепр", "Дніпро"),
    1355: ("Kryvyi Rih", "Кривой Рог", "Кривий Ріг"),
    1356: ("Donetsk", "Донецк", "Донецьк"),
    1357: ("Mariupol", "Мариуполь", "Маріуполь"),
    1358: ("Zaporizhzhia", "Запорожье", "Запоріжжя"),
    1359: ("Melitopol", "Мелитополь", "Мелітополь"),
    1360: ("Mykolaiv", "Николаев", "Миколаїв"),
    1361: ("Luhansk", "Луганск", "Луганськ"),
    1362: ("Kreminna", "Кременная", "Кремінна"),
    1363: ("Vinnytsia", "Винница", "Вінниця"),
    1364: ("Ladyzhyn", "Ладыжин", "Ладижин"),
    1365: ("Chernihiv", "Чернигов", "Чернігів"),
    1366: ("Poltava", "Полтава", "Полтава"),
    1367: ("Lubny", "Лубны", "Лубни"),
    1368: ("Khmelnytskyi", "Хмельницкий", "Хмельницький"),
    1369: ("Cherkasy", "Черкассы", "Черкаси"),
    1370: ("Chernivtsi", "Черновцы", "Чернівці"),
    1371: ("Zhytomyr", "Житомир", "Житомир"),
    1372: ("Sumy", "Сумы", "Суми"),
    1373: ("Rivne", "Ровно", "Рівне"),
    1374: ("Ivano-Frankivsk", "Ивано-Франковск", "Івано-Франківськ"),
    1375: ("Ternopil", "Тернополь", "Тернопіль"),
    1376: ("Kirovohrad", "Кировоград", "Кіровоград"),
    1377: ("Volyn", "Волынь", "Волинь"),
    1378: ("Bila Tserkva", "Белая Церковь", "Біла Церква"),
    1379: ("Borodianka", "Бородянка", "Бородянка"),
    1380: ("Transcarpathia", "Закарпатье", "Закарпаття"),
    1381: ("Odesa", "Одесса", "Одеса"),
    1382: ("Izmail", "Измаил", "Ізмаїл"),
    1383: ("Podilsk", "Подольск", "Подільськ"),
    1384: ("Kherson", "Херсон", "Херсон"),
}

# Exact Ukrainian exonyms for well-known continental regions/capitals (EN -> UK)
UK_EXONYMS = {
    "Berlin": "Берлін",
    "Brandenburg": "Бранденбург",
    "Bavaria": "Баварія",
    "Bayern": "Баварія",
    "Saxony": "Саксонія",
    "Sachsen": "Саксонія",
    "Hessen": "Гессен",
    "Hamburg": "Гамбург",
    "Bremen": "Бремен",
    "Saarland": "Саар",
    "Thüringen": "Тюрингія",
    "Schleswig-Holstein": "Шлезвіг-Гольштейн",
    "Mecklenburg-Vorpommern": "Мекленбург-Передня Померанія",
    "Niedersachsen": "Нижня Саксонія",
    "Nordrhein-Westfalen": "Північний Рейн-Вестфалія",
    "Rheinland-Pfalz": "Рейнланд-Пфальц",
    "Baden-Württemberg": "Баден-Вюртемберг",
    "Vienna": "Відень",
    "Wien": "Відень",
    "Lower Austria": "Нижня Австрія",
    "Upper Austria": "Верхня Австрія",
    "Styria": "Штирія",
    "Tyrol": "Тіроль",
    "Salzburg": "Зальцбург",
    "Carinthia": "Каринтія",
    "Paris": "Париж",
    "London": "Лондон",
    "Rome": "Рим",
    "Roma": "Рим",
    "Milan": "Мілан",
    "Milano": "Мілан",
    "Naples": "Неаполь",
    "Napoli": "Неаполь",
    "Turin": "Турин",
    "Torino": "Турин",
    "Venice": "Венеція",
    "Venezia": "Венеція",
    "Florence": "Флоренція",
    "Firenze": "Флоренція",
    "Sicily": "Сицилія",
    "Sardinia": "Сардинія",
    "Madrid": "Мадрид",
    "Barcelona": "Барселона",
    "Seville": "Севілья",
    "Sevilla": "Севілья",
    "Valencia": "Валенсія",
    "Lisbon": "Лісабон",
    "Lisboa": "Лісабон",
    "Porto": "Порту",
    "Warsaw": "Варшава",
    "Warszawa": "Варшава",
    "Kraków": "Краків",
    "Gdańsk": "Гданськ",
    "Wrocław": "Вроцлав",
    "Poznań": "Познань",
    "Szczecin": "Щецин",
    "Łódź": "Лодзь",
    "Prague": "Прага",
    "Praha": "Прага",
    "Bratislava": "Братислава",
    "Bratislavský": "Братислава",
    "Košický": "Кошице",
    "Bucharest": "Бухарест",
    "Bucuresti": "Бухарест",
    "Constanta": "Констанца",
    "Cluj": "Клуж",
    "Timis": "Тіміш",
    "Brasov": "Брашов",
    "Iasi": "Ясси",
    "Athens": "Афіни",
    "Attica": "Аттика",
    "Crete": "Крит",
    "Rhodes": "Родос",
    "Chios": "Хіос",
    "Thessaloniki": "Салоніки",
    "Istanbul": "Стамбул",
    "Ankara": "Анкара",
    "Izmir": "Ізмір",
    "İzmir": "Ізмір",
    "Antalya": "Анталія",
    "Bursa": "Бурса",
    "Adana": "Адана",
    "Hatay": "Хатай",
    "Nicosia": "Нікосія",
    "Northern Cyprus": "Північний Кіпр",
    "Moscow": "Москва",
    "Moskva": "Москва",
    "Moscow City": "Москва",
    "Saint Petersburg": "Санкт-Петербург",
    "Leningrad": "Ленінградська область",
    "Kaliningrad": "Калінінград",
    "Minsk": "Мінськ",
    "Brest": "Брест",
    "Gomel": "Гомель",
    "Grodno": "Гродно",
    "Mogilev": "Могильов",
    "Vitebsk": "Вітебськ",
    "Chisinau": "Кишинів",
    "Bender": "Бендери (Придністров'я)",
    "Balti": "Бєльці",
    "Comrat": "Комрат",
    "Abkhazia": "Абхазія",
    "Shida Kartli": "Шида-Картлі (Південна Осетія)",
    "Tbilisi": "Тбілісі",
    "Ajaria": "Аджарія",
    "Chechnya": "Чечня",
    "North Ossetia": "Північна Осетія",
    "Dagestan": "Дагестан",
    "Baku": "Баку",
    "Ganja": "Гянджа (Карабах)",
    "Naxcivan": "Нахічевань",
    "Yerevan": "Єреван",
    "Syunik": "Сюнік",
    "Lori": "Лорі",
    "Vilnius": "Вільнюс",
    "Kaunas": "Каунас",
    "Klaipeda": "Клайпеда",
    "Riga": "Рига",
    "Tallinn": "Таллінн",
    "Cairo": "Каїр",
    "Al Qahirah": "Каїр",
    "Alexandria": "Александрія",
    "Al Iskandariyah": "Александрія",
    "Baghdad": "Багдад",
    "Basra": "Басра",
    "Al Basrah": "Басра",
    "Kirkuk": "Кіркук",
    "Al Ahmadi": "Ель-Ахмаді",
    "Al Jahrah": "Ель-Джахра",
    "Tehran": "Тегеран",
    "Esfahan": "Ісфаган",
    "Khuzestan": "Хузестан",
    "Damascus": "Дамаск",
    "Aleppo": "Алеппо",
    "Beirut": "Бейрут",
    "Amman": "Амман",
    "West Bank": "Західний берег",
    "HaDarom": "Південний округ (Ізраїль)",
    "HaMerkaz": "Центральний округ (Ізраїль)",
    "HaZafon": "Північний округ (Галілея)",
    "Riyadh": "Ер-Ріяд",
    "Ar Riyad": "Ер-Ріяд",
    "Tripoli": "Триполі",
    "Benghazi": "Бенгазі",
    "Algiers": "Алжир",
    "Oran": "Оран",
    "Constantine": "Константіна",
    "Tunis": "Туніс",
    "Rabat": "Рабат",
    "Casablanca": "Касабланка",
    "Western Sahara": "Західна Сахара",
    "Svalbard": "Шпіцберген",
    "Lapland": "Лапландія",
    "Finnmark": "Фіннмарк",
    "Stockholm": "Стокгольм",
    "Oslo": "Осло",
    "Helsinki": "Гельсінкі",
    "Copenhagen": "Копенгаген",
    "Reykjavík": "Рейк'явік",
    "Dublin": "Дублін",
    "Luxembourg": "Люксембург",
    "Malta": "Мальта",
    "Brussels": "Брюссель",
    "Amsterdam": "Амстердам",
    "Zürich": "Цюрих",
    "Geneva": "Женева",
    "Bern": "Берн",
}


def ru_to_uk_adapt(text):
    """Adapt Russian geographical strings (Yugoslavia/Albania/Hungary/Bulgaria) into clean Ukrainian."""
    # Exact overrides for common Russian geographic terms
    replacements = [
        ("Софийская область", "Софійська область"),
        ("София-град", "Софія-град"),
        ("Юго-Восточный", "Південно-Східний"),
        ("Юго-Западный", "Південно-Західний"),
        ("Северо-Восточный", "Північно-Східний"),
        ("Северо-Западный", "Північно-Західний"),
        ("Восточная ", "Східна "),
        ("Восточный ", "Східний "),
        ("Западная ", "Західна "),
        ("Западный ", "Західний "),
        ("Северная ", "Північна "),
        ("Северный ", "Північний "),
        ("Южная ", "Південна "),
        ("Южный ", "Південний "),
        ("Центральная ", "Центральна "),
        ("Центральный ", "Центральний "),
        ("Нижняя ", "Нижня "),
        ("Верхняя ", "Верхня "),
        ("Средняя ", "Середня "),
        ("Средний ", "Середній "),
        ("Далматинская ", "Далматинська "),
        ("область", "область"),
        ("округ", "округ"),
        ("край", "край"),
        ("г.", "м."),
        ("Белград", "Белград"),
        ("Загреб", "Загреб"),
        ("Сараево", "Сараєво"),
        ("Любляна", "Любляна"),
        ("Скопье", "Скоп'є"),
        ("Подгорица", "Подгориця"),
        ("Приштина", "Приштина"),
        ("Нови-Сад", "Новий Сад"),
        ("Сплит", "Спліт"),
        ("Риека", "Рієка"),
        ("Дубровник", "Дубровник"),
        ("Осиек", "Осієк"),
        ("Мостар", "Мостар"),
        ("Баня-Лука", "Баня-Лука"),
        ("Тузла", "Тузла"),
        ("Зеница", "Зеніца"),
        ("Ниш", "Ніш"),
        ("Крагуевац", "Крагуєваць"),
        ("Суботица", "Суботиця"),
        ("Тирана", "Тирана"),
        ("Эльбасан", "Ельбасан"),
        ("Влёра", "Вльора"),
        ("Дуррес", "Дуррес"),
        ("Шкодер", "Шкодер"),
        ("Будапешт", "Будапешт"),
        ("Дебрецен", "Дебрецен"),
        ("Сегед", "Сегед"),
        ("Мишкольц", "Мішкольц"),
        ("Дьёр", "Дьйор"),
        ("София", "Софія"),
        ("Пловдив", "Пловдив"),
        ("Варна", "Варна"),
        ("Бургас", "Бургас"),
        ("Кырджали", "Кирджалі"),
    ]
    out = text
    for a, b in replacements:
        out = out.replace(a, b)

    # Phonetic RU -> UK character rules
    out = re.sub(r"([бвгґдзклмнпрстфхчшж])ье", r"\1'є", out)
    out = re.sub(r"([бвгґдзклмнпрстфхчшж])ья", r"\1'я", out)
    out = re.sub(r"([бвгґдзклмнпрстфхчшж])ью", r"\1'ю", out)
    out = out.replace("ия", "ія").replace("Ия", "Ія")
    out = out.replace("ие", "іє").replace("Ие", "Іє")
    out = out.replace("ий", "ій")
    out = out.replace("ый", "ий").replace("ая", "а").replace("ое", "е")
    out = out.replace("э", "е").replace("Э", "Е")
    out = out.replace("ё", "ьо").replace("Ё", "Йо")
    out = out.replace("ъ", "'")
    out = out.replace("ы", "и").replace("Ы", "И")
    # Convert Russian 'и' to Ukrainian 'і' carefully except after ж/ч/ш/щ or before й
    out = re.sub(r"(?<![жчшщЖЧШЩ])и(?![й])", "і", out)
    out = re.sub(r"^И", "І", out)
    out = re.sub(r"([ -])И", r"\1І", out)
    out = out.replace("цк", "цьк").replace("ск", "ськ")
    return out


def latin_to_uk(name):
    """Clean, readable Ukrainian transliteration for continental geographic names not in UK_EXONYMS."""
    if name in UK_EXONYMS:
        return UK_EXONYMS[name]
    # If already Cyrillic, adapt directly
    if re.search(r"[А-Яа-яЁёІіЇїЄє]", name):
        return ru_to_uk_adapt(name)

    s = name
    # Multi-letter digraphs (case-sensitive pairs)
    digraphs = [
        ("Shch", "Щ"), ("shch", "щ"),
        ("Tsch", "Ч"), ("tsch", "ч"),
        ("Sch", "Ш"), ("sch", "ш"),
        ("Ch", "Ч"), ("ch", "ч"),
        ("Sh", "Ш"), ("sh", "ш"),
        ("Zh", "Ж"), ("zh", "ж"),
        ("Kh", "Х"), ("kh", "х"),
        ("Ph", "Ф"), ("ph", "ф"),
        ("Th", "Т"), ("th", "т"),
        ("Ts", "Ц"), ("ts", "ц"),
        ("Dz", "Дз"), ("dz", "дз"),
        ("Dj", "Дж"), ("dj", "дж"),
        ("Ya", "Я"), ("ya", "я"),
        ("Yu", "Ю"), ("yu", "ю"),
        ("Ye", "Є"), ("ye", "є"),
        ("Yo", "Йо"), ("yo", "йо"),
        ("Qu", "Кв"), ("qu", "кв"),
        ("Ck", "К"), ("ck", "к"),
        ("Sz", "Ш"), ("sz", "ш"),
        ("Cz", "Ч"), ("cz", "ч"),
        ("Rz", "Ж"), ("rz", "ж"),
        ("Ł", "Л"), ("ł", "л"),
        ("Đ", "Дж"), ("đ", "дж"),
        ("Č", "Ч"), ("č", "ч"),
        ("Ć", "Ч"), ("ć", "ч"),
        ("Š", "Ш"), ("š", "ш"),
        ("Ž", "Ж"), ("ž", "ж"),
        ("Ş", "Ш"), ("ş", "ш"),
        ("Ș", "Ш"), ("ș", "ш"),
        ("Ţ", "Ц"), ("ţ", "ц"),
        ("Ț", "Ц"), ("ț", "ц"),
        ("Ç", "Ч"), ("ç", "ч"),
        ("Ğ", "Г"), ("ğ", "г"),
        ("İ", "І"), ("ı", "и"),
        ("Ö", "Е"), ("ö", "е"),
        ("Ü", "Ю"), ("ü", "ю"),
        ("Ä", "Е"), ("ä", "е"),
        ("Å", "О"), ("å", "о"),
        ("Ø", "Е"), ("ø", "е"),
        ("Æ", "Е"), ("æ", "е"),
        ("Ñ", "Нь"), ("ñ", "нь"),
        ("Á", "А"), ("á", "а"), ("À", "А"), ("à", "а"), ("Â", "А"), ("â", "а"), ("Ã", "А"), ("ã", "а"), ("Ă", "А"), ("ă", "а"),
        ("É", "Е"), ("é", "е"), ("È", "Е"), ("è", "е"), ("Ê", "Е"), ("ê", "е"), ("Ë", "Е"), ("ë", "е"),
        ("Í", "І"), ("í", "і"), ("Ì", "І"), ("ì", "і"), ("Î", "І"), ("î", "і"), ("Ï", "Ї"), ("ï", "ї"),
        ("Ó", "О"), ("ó", "о"), ("Ò", "О"), ("ò", "о"), ("Ô", "О"), ("ô", "о"), ("Õ", "О"), ("õ", "о"),
        ("Ú", "У"), ("ú", "у"), ("Ù", "У"), ("ù", "у"), ("Û", "У"), ("û", "у"),
        ("Ý", "І"), ("ý", "і"),
        ("Ð", "Д"), ("ð", "д"), ("Þ", "Т"), ("þ", "т"), ("ß", "сс"),
        ("Ń", "Нь"), ("ń", "нь"), ("Ś", "Сь"), ("ś", "сь"), ("Ź", "Зь"), ("ź", "зь"), ("Ż", "Ж"), ("ż", "ж"),
    ]
    for a, b in digraphs:
        s = s.replace(a, b)

    singles = {
        "A": "А", "a": "а", "B": "Б", "b": "б", "C": "К", "c": "к",
        "D": "Д", "d": "д", "E": "Е", "e": "е", "F": "Ф", "f": "ф",
        "G": "Г", "g": "г", "H": "Г", "h": "г", "I": "І", "i": "і",
        "J": "Й", "j": "й", "K": "К", "k": "к", "L": "Л", "l": "л",
        "M": "М", "m": "м", "N": "Н", "n": "н", "O": "О", "o": "о",
        "P": "П", "p": "п", "Q": "К", "q": "к", "R": "Р", "r": "р",
        "S": "С", "s": "с", "T": "Т", "t": "т", "U": "У", "u": "у",
        "V": "В", "v": "в", "W": "В", "w": "в", "X": "Кс", "x": "кс",
        "Y": "И", "y": "и", "Z": "З", "z": "з",
    }
    return "".join(singles.get(ch, ch) for ch in s)


def patch_loc_file(fp, lang_idx):
    """Apply CURATED_RENAMES to an existing EN (0) or RU (1) loc file."""
    with open(fp, "r", encoding="utf-8-sig") as f:
        lines = f.readlines()

    out = []
    changed = 0
    for line in lines:
        m = re.match(r'^(\s*STATE_(\d+):0\s*)"([^"]*)"(.*\n?)$', line)
        if m:
            sid = int(m.group(2))
            if sid in CURATED_RENAMES:
                new_val = CURATED_RENAMES[sid][lang_idx]
                if new_val != m.group(3):
                    changed += 1
                out.append(f'{m.group(1)}"{new_val}"{m.group(4)}')
                continue
        out.append(line)

    with open(fp, "w", encoding="utf-8-sig") as f:
        f.writelines(out)
    return changed


def build_uk_from_ru(ru_fp, uk_fp):
    """Create a Ukrainian replace loc file from a Russian Balkan loc file (preserving VPs & using CURATED_RENAMES)."""
    with open(ru_fp, "r", encoding="utf-8-sig") as f:
        lines = f.readlines()

    out = ["l_ukrainian:\n"]
    count = 0
    for line in lines[1:]:
        m = re.match(r'^(\s*([A-Za-z0-9_]+):0\s*)"([^"]*)"', line)
        if not m:
            continue
        key = m.group(2)
        val = m.group(3)
        ms = re.match(r"^STATE_(\d+)$", key)
        if ms and int(ms.group(1)) in CURATED_RENAMES:
            uk_val = CURATED_RENAMES[int(ms.group(1))][2]
        else:
            uk_val = ru_to_uk_adapt(val)
        out.append(f' {key}:0 "{uk_val}"\n')
        count += 1

    with open(uk_fp, "w", encoding="utf-8-sig") as f:
        f.writelines(out)
    return count


def build_uk_continental(en_fp, uk_fp):
    """Create YGwar_continental_states_l_ukrainian.yml from English continental states."""
    with open(en_fp, "r", encoding="utf-8-sig") as f:
        lines = f.readlines()

    out = ["l_ukrainian:\n"]
    count = 0
    for line in lines[1:]:
        m = re.match(r'^(\s*STATE_(\d+):0\s*)"([^"]*)"', line)
        if not m:
            continue
        sid = int(m.group(2))
        en_val = m.group(3)
        if sid in CURATED_RENAMES:
            uk_val = CURATED_RENAMES[sid][2]
        else:
            uk_val = latin_to_uk(en_val)
        out.append(f' STATE_{sid}:0 "{uk_val}"\n')
        count += 1

    with open(uk_fp, "w", encoding="utf-8-sig") as f:
        f.writelines(out)
    return count


def main():
    c1 = patch_loc_file(os.path.join(REP_DIR, "YGwar_state_names_l_english.yml"), 0)
    c2 = patch_loc_file(os.path.join(REP_DIR, "YGwar_state_names_l_russian.yml"), 1)
    c3 = patch_loc_file(os.path.join(REP_DIR, "YGwar_continental_states_l_english.yml"), 0)
    c4 = patch_loc_file(os.path.join(REP_DIR, "YGwar_continental_states_l_russian.yml"), 1)
    print(f"Patched curated/numbered state names: EN_yug={c1}, RU_yug={c2}, EN_cont={c3}, RU_cont={c4}")

    u1 = build_uk_from_ru(
        os.path.join(REP_DIR, "YGwar_state_names_l_russian.yml"),
        os.path.join(REP_DIR, "YGwar_state_names_l_ukrainian.yml"),
    )
    u2 = build_uk_from_ru(
        os.path.join(REP_DIR, "YGwar_albania_names_l_russian.yml"),
        os.path.join(REP_DIR, "YGwar_albania_names_l_ukrainian.yml"),
    )
    u3 = build_uk_from_ru(
        os.path.join(REP_DIR, "YGwar_hungary_names_l_russian.yml"),
        os.path.join(REP_DIR, "YGwar_hungary_names_l_ukrainian.yml"),
    )
    u4 = build_uk_from_ru(
        os.path.join(REP_DIR, "YGwar_bulgaria_names_l_russian.yml"),
        os.path.join(REP_DIR, "YGwar_bulgaria_names_l_ukrainian.yml"),
    )
    u5 = build_uk_continental(
        os.path.join(REP_DIR, "YGwar_continental_states_l_english.yml"),
        os.path.join(REP_DIR, "YGwar_continental_states_l_ukrainian.yml"),
    )
    print(f"Generated Ukrainian state localisation: YUG={u1}, ALB={u2}, HUN={u3}, BUL={u4}, CONT={u5} entries.")


if __name__ == "__main__":
    main()
