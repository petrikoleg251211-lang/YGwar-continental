#!/usr/bin/env python3
"""Build real historical 1990-1999 leaders, presidents, field marshals, corps generals,
admirals, and starting 1990 armies (OOBs) for the entire YGwar continental map.

Preserves all existing YGwar characters (YUG_YGwar_leader etc.) and existing OOBs
(YUG_OOB, HUN_OOB, ALB_OOB) while upgrading placeholder names to real historical
1990 figures and adding ~270 real historical presidents, field marshals, generals,
admirals, plus 42 continental 1990 OOBs placed strictly on verified owned provinces.
"""
import collections, json, pathlib, re, time
from config import REPO, PROC, REPORTS

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


# ---------------------------------------------------------------------------
# 1. Real 1990 replacements for the 12 "Interim Leader of ..." YGwar stubs
# ---------------------------------------------------------------------------
YGWAR_STUB_REPLACEMENTS = {
    "YUG_YGwar_leader": ("Janez Drnovšek", "Янез Дрновшек"),
    "SVN_YGwar_leader": ("Milan Kučan", "Милан Кучан"),
    "CRO_YGwar_leader": ("Franjo Tuđman", "Франьо Туджман"),
    "BOS_YGwar_leader": ("Alija Izetbegović", "Алия Изетбегович"),
    "SER_YGwar_leader": ("Slobodan Milošević", "Слободан Милошевич"),
    "MNT_YGwar_leader": ("Momir Bulatović", "Момир Булатович"),
    "MAC_YGwar_leader": ("Kiro Gligorov", "Киро Глигоров"),
    "VOJ_YGwar_leader": ("Jugoslav Kostić", "Югослав Костич"),
    "KOS_YGwar_leader": ("Ibrahim Rugova", "Ибрагим Ругова"),
    "RSB_YGwar_leader": ("Radovan Karadžić", "Радован Караджич"),
    "RSK_YGwar_leader": ("Milan Babić", "Милан Бабич"),
    "HRZ_YGwar_leader": ("Mate Boban", "Мате Бобан"),
}

# ---------------------------------------------------------------------------
# 2. Real 1990 Heads of State / Government for ALL 77 Continental Countries
# tag: (id_slug, Name_EN, Name_RU, ideology_subtype)
# ---------------------------------------------------------------------------
WORLD_PRESIDENTS = {
    # Soviet Union & SSRs (1990-1991 leaders)
    "SOV": ("mikhail_gorbachev", "Mikhail Gorbachev", "Михаил Горбачёв", "marxism"),
    "RUS": ("boris_yeltsin", "Boris Yeltsin", "Борис Ельцин", "liberalism"),
    "UKR": ("leonid_kravchuk", "Leonid Kravchuk", "Леонид Кравчук", "conservatism"),
    "BLR": ("stanislav_shushkevich", "Stanislav Shushkevich", "Станислав Шушкевич", "centrism"),
    "EST": ("arnold_ruutel", "Arnold Rüütel", "Арнольд Рюйтель", "conservatism"),
    "LAT": ("anatolijs_gorbunovs", "Anatolijs Gorbunovs", "Анатолий Горбунов", "conservatism"),
    "LIT": ("vytautas_landsbergis", "Vytautas Landsbergis", "Витаутас Ландсбергис", "conservatism"),
    "MOL": ("mircea_snegur", "Mircea Snegur", "Мирча Снегур", "conservatism"),
    "GEO": ("zviad_gamsakhurdia", "Zviad Gamsakhurdia", "Звиад Гамсахурдиа", "conservatism"),
    "ARM": ("levon_ter_petrosyan", "Levon Ter-Petrosyan", "Левон Тер-Петросян", "liberalism"),
    "AZR": ("ayaz_mutallibov", "Ayaz Mutallibov", "Аяз Муталибов", "oligarchism"),
    "KAZ": ("nursultan_nazarbayev", "Nursultan Nazarbayev", "Нурсултан Назарбаев", "despotism"),
    "TMS": ("saparmurat_niyazov", "Saparmurat Niyazov", "Сапармурат Ниязов", "despotism"),
    "UZB": ("islam_karimov", "Islam Karimov", "Ислам Каримов", "despotism"),
    "KYR": ("askar_akayev", "Askar Akayev", "Аскар Акаев", "centrism"),
    "TAJ": ("rakhmon_nabiyev", "Rakhmon Nabiyev", "Рахмон Набиев", "despotism"),
    # Europe (exact Jan 1, 1990 leaders)
    "GER": ("helmut_kohl", "Helmut Kohl", "Гельмут Коль", "conservatism"),
    "DDR": ("hans_modrow", "Hans Modrow", "Ханс Модров", "marxism"),
    "FRA": ("francois_mitterrand", "François Mitterrand", "Франсуа Миттеран", "socialism"),
    "ENG": ("margaret_thatcher", "Margaret Thatcher", "Маргарет Тэтчер", "conservatism"),
    "IRE": ("charles_haughey", "Charles Haughey", "Чарльз Хоги", "conservatism"),
    "ICE": ("steingrimur_hermannsson", "Steingrímur Hermannsson", "Стейнгримур Херманнссон", "liberalism"),
    "POR": ("anibal_cavaco_silva", "Aníbal Cavaco Silva", "Анибал Каваку Силва", "conservatism"),
    "SPR": ("felipe_gonzalez", "Felipe González", "Фелипе Гонсалес", "socialism"),
    "BEL": ("wilfried_martens", "Wilfried Martens", "Вильфрид Мартенс", "conservatism"),
    "HOL": ("ruud_lubbers", "Ruud Lubbers", "Рууд Любберс", "conservatism"),
    "LUX": ("jacques_santer", "Jacques Santer", "Жак Сантер", "conservatism"),
    "SWI": ("arnold_koller", "Arnold Koller", "Арнольд Коллер", "conservatism"),
    "AUS": ("franz_vranitzky", "Franz Vranitzky", "Франц Враницкий", "socialism"),
    "ITA": ("giulio_andreotti", "Giulio Andreotti", "Джулио Андреотти", "conservatism"),
    "MLT": ("eddie_fenech_adami", "Eddie Fenech Adami", "Эдди Фенек Адами", "conservatism"),
    "DEN": ("poul_schluter", "Poul Schlüter", "Поуль Шлютер", "conservatism"),
    "GRL": ("jonathan_motzfeldt", "Jonathan Motzfeldt", "Йонатан Мотсфельдт", "socialism"),
    "NOR": ("jan_p_syse", "Jan P. Syse", "Ян П. Сюсе", "conservatism"),
    "SWE": ("ingvar_carlsson", "Ingvar Carlsson", "Ингвар Карлссон", "socialism"),
    "FIN": ("mauno_koivisto", "Mauno Koivisto", "Мауно Койвисто", "socialism"),
    "POL": ("wojciech_jaruzelski", "Wojciech Jaruzelski", "Войцех Ярузельский", "centrism"),
    "CZE": ("vaclav_havel", "Václav Havel", "Вацлав Гавел", "liberalism"),
    "SLO": ("vladimir_meciar", "Vladimír Mečiar", "Владимир Мечьяр", "conservatism"),
    "ROM": ("ion_iliescu", "Ion Iliescu", "Ион Илиеску", "socialism"),
    "GRE": ("konstantinos_mitsotakis", "Konstantinos Mitsotakis", "Константинос Мицотакис", "conservatism"),
    # Western Asia / Middle East
    "TUR": ("turgut_ozal", "Turgut Özal", "Тургут Озал", "conservatism"),
    "CYP": ("george_vassiliou", "George Vassiliou", "Георгиос Василиу", "liberalism"),
    "NCY": ("rauf_denktas", "Rauf Denktaş", "Рауф Денкташ", "despotism"),
    "SYR": ("hafez_al_assad", "Hafez al-Assad", "Хафез аль-Асад", "despotism"),
    "LEB": ("elias_hrawi", "Elias Hrawi", "Ильяс Храуи", "centrism"),
    "ISR": ("yitzhak_shamir", "Yitzhak Shamir", "Ицхак Шамир", "conservatism"),
    "PAL": ("yasser_arafat", "Yasser Arafat", "Ясир Арафат", "despotism"),
    "JOR": ("king_hussein", "King Hussein", "Король Хусейн", "despotism"),
    "IRQ": ("saddam_hussein", "Saddam Hussein", "Саддам Хусейн", "fascism_ideology"),
    "PER": ("akbar_hashemi_rafsanjani", "Akbar Hashemi Rafsanjani", "Акбар Хашеми Рафсанджани", "oligarchism"),
    "SAU": ("king_fahd", "King Fahd", "Король Фахд", "despotism"),
    "KUW": ("jaber_al_ahmad", "Jaber al-Ahmad al-Sabah", "Джабер аль-Ахмед ас-Сабах", "despotism"),
    "BHR": ("isa_bin_salman", "Isa bin Salman al-Khalifa", "Иса ибн Салман аль-Халифа", "despotism"),
    "QAT": ("khalifa_bin_hamad", "Khalifa bin Hamad al-Thani", "Халифа бин Хамад аль-Тани", "despotism"),
    "UAE": ("zayed_bin_sultan", "Zayed bin Sultan al-Nahyan", "Заид ибн Султан аль-Нахайян", "despotism"),
    "OMA": ("qaboos_bin_said", "Qaboos bin Said", "Кабус бен Саид", "despotism"),
    "YEM": ("ali_abdullah_saleh", "Ali Abdullah Saleh", "Али Абдалла Салех", "despotism"),
    "AFG": ("mohammad_najibullah", "Mohammad Najibullah", "Мохаммад Наджибулла", "marxism"),
    "PAK": ("benazir_bhutto", "Benazir Bhutto", "Беназир Бхутто", "socialism"),
    "CHI": ("jiang_zemin", "Jiang Zemin", "Цзян Цзэминь", "marxism"),
    # Northern Africa & Sahel
    "MOR": ("king_hassan_ii", "King Hassan II", "Король Хасан II", "despotism"),
    "WES": ("mohamed_abdelaziz", "Mohamed Abdelaziz", "Мухаммед Абдельазиз", "despotism"),
    "ALG": ("chadli_bendjedid", "Chadli Bendjedid", "Шадли Бенджедид", "despotism"),
    "TUN": ("zine_el_abidine_ben_ali", "Zine El Abidine Ben Ali", "Зин эль-Абидин Бен Али", "despotism"),
    "LBA": ("muammar_gaddafi", "Muammar Gaddafi", "Муаммар Каддафи", "despotism"),
    "EGY": ("hosni_mubarak", "Hosni Mubarak", "Хосни Мубарак", "despotism"),
    "MRT": ("maaouya_ould_taya", "Maaouya Ould Sid'Ahmed Taya", "Маауйя ульд Сид'Ахмед Тайя", "despotism"),
    "MLI": ("moussa_traore", "Moussa Traoré", "Мусса Траоре", "despotism"),
    "NGR": ("ali_saibou", "Ali Saibou", "Али Саибу", "despotism"),
    "CHA": ("hissene_habre", "Hissène Habré", "Хиссен Хабре", "despotism"),
    "SUD": ("omar_al_bashir", "Omar al-Bashir", "Омар аль-Башир", "despotism"),
    "ETH": ("mengistu_haile_mariam", "Mengistu Haile Mariam", "Менгисту Хайле Мариам", "marxism"),
    "ERI": ("isaias_afwerki", "Isaias Afwerki", "Исайяс Афеворки", "despotism"),
    "DJI": ("hassan_gouled_aptidon", "Hassan Gouled Aptidon", "Хасан Гулед Аптидон", "despotism"),
    "SEN": ("abdou_diouf", "Abdou Diouf", "Абду Диуф", "socialism"),
    "SOM": ("siad_barre", "Siad Barre", "Сиад Барре", "despotism"),
    "NGA": ("ibrahim_babangida", "Ibrahim Babangida", "Ибрагим Бабангида", "despotism"),
}

# ---------------------------------------------------------------------------
# 3. Historical Military Commanders (Field Marshals, Generals, Admirals)
# Tuple: (role, slug, Name_EN, Name_RU, skill, atk, def_, plan, logi, [traits])
# role in {'fm', 'gen', 'adm'}
# ---------------------------------------------------------------------------
BALKAN_COMMANDERS = {
    "YUG": [
        ("fm",  "veljko_kadijevic",    "Veljko Kadijević",    "Велько Кадиевич",     4, 3, 4, 4, 3, ["old_guard", "defensive_doctrine", "organisational_leader"]),
        ("fm",  "blagoje_adzic",       "Blagoje Adžić",       "Благое Аджич",        4, 4, 3, 3, 3, ["career_officer", "offensive_doctrine"]),
        ("gen", "zivota_panic",        "Života Panić",        "Живота Панич",        4, 4, 3, 4, 3, ["armor_officer", "thorough_planner"]),
        ("gen", "aleksandar_vasiljevic","Aleksandar Vasiljević","Александар Васильевич",3, 2, 3, 4, 3, ["politically_connected", "trickster"]),
        ("gen", "milutin_kukanjac",    "Milutin Kukanjac",    "Милутин Куканяц",     3, 3, 3, 2, 3, ["infantry_officer", "hill_fighter"]),
        ("gen", "pavle_strugar",       "Pavle Strugar",       "Павле Стругар",       3, 3, 2, 3, 2, ["career_officer", "trait_mountaineer"]),
        ("gen", "konrad_kolsek",       "Konrad Kolšek",       "Конрад Колшек",       3, 2, 3, 3, 3, ["trait_cautious", "infantry_officer"]),
        ("gen", "andrija_raseta",      "Andrija Rašeta",      "Андрия Рашета",       3, 3, 3, 3, 2, ["armor_officer", "career_officer"]),
        ("gen", "vladimir_trifunovic", "Vladimir Trifunović", "Владимир Трифунович", 2, 2, 3, 2, 3, ["trait_cautious"]),
        ("gen", "dragoljub_ojdanic",   "Dragoljub Ojdanić",   "Драголюб Ойданич",    3, 3, 4, 3, 3, ["infantry_officer", "hill_fighter"]),
        ("adm", "stane_brovet",        "Stane Brovet",        "Стане Бровет",        3, 2, 3, 3, 3, ["superior_tactician"]),
        ("adm", "mile_kandic",         "Mile Kandić",         "Миле Кандич",         3, 3, 3, 2, 3, ["fleet_protector"]),
        ("adm", "miodrag_jokic",       "Miodrag Jokić",       "Миодраг Йокич",       2, 3, 2, 2, 2, ["ironside"]),
    ],
    "SVN": [
        ("fm",  "janez_slapar",        "Janez Slapar",        "Янез Слапар",         4, 3, 4, 4, 3, ["defensive_doctrine", "trait_mountaineer"]),
        ("gen", "albin_gutman",        "Albin Gutman",        "Альбин Гутман",       3, 3, 4, 3, 3, ["infantry_officer", "hill_fighter"]),
        ("gen", "tone_krkovic",        "Tone Krkovič",        "Тоне Кркович",        3, 4, 3, 3, 2, ["commando", "trickster"]),
        ("gen", "mirko_munda",         "Mirko Munda",         "Мирко Мунда",         3, 3, 3, 2, 3, ["infantry_officer"]),
        ("gen", "iztok_podbregar",     "Iztok Podbregar",     "Изток Подбрегар",     3, 2, 3, 4, 3, ["career_officer"]),
    ],
    "CRO": [
        ("fm",  "janko_bobetko",       "Janko Bobetko",       "Янко Бобетко",        4, 4, 4, 4, 3, ["brilliant_strategist", "offensive_doctrine"]),
        ("fm",  "anton_tus",           "Anton Tus",           "Антон Тус",           4, 3, 4, 4, 4, ["organisational_leader", "defensive_doctrine"]),
        ("gen", "martin_spegelj",      "Martin Špegelj",      "Мартин Шпегель",      3, 3, 3, 4, 3, ["career_officer", "infantry_officer"]),
        ("gen", "ante_gotovina",       "Ante Gotovina",       "Анте Готовина",       4, 5, 3, 4, 3, ["commando", "panzer_leader", "trickster"]),
        ("gen", "petar_stipetic",      "Petar Stipetić",      "Петар Стипетич",      4, 4, 4, 4, 3, ["brilliant_strategist", "infantry_officer"]),
        ("gen", "mladen_markac",       "Mladen Markač",       "Младен Маркач",       3, 4, 3, 3, 2, ["commando", "trait_mountaineer"]),
        ("gen", "blago_zadro",         "Blago Zadro",         "Благо Задро",         3, 3, 5, 2, 2, ["urban_assault_specialist", "war_hero"]),
        ("gen", "rahim_ademi",         "Rahim Ademi",         "Рахим Адеми",         3, 4, 3, 3, 2, ["hill_fighter", "infantry_officer"]),
        ("gen", "mirko_norac",         "Mirko Norac",         "Мирко Норац",         2, 3, 2, 2, 2, ["trait_reckless"]),
        ("adm", "sveto_letica",        "Sveto Letica",        "Свето Летица",        3, 3, 4, 3, 3, ["fleet_protector", "blockade_runner"]),
    ],
    "BOS": [
        ("fm",  "sefer_halilovic",     "Sefer Halilović",     "Сефер Халилович",     4, 4, 3, 3, 3, ["offensive_doctrine", "hill_fighter"]),
        ("fm",  "rasim_delic",         "Rasim Delić",         "Расим Делич",         4, 3, 4, 4, 3, ["defensive_doctrine", "organisational_leader"]),
        ("gen", "atif_dudakovic",      "Atif Dudaković",      "Атиф Дудакович",      4, 4, 4, 4, 3, ["brilliant_strategist", "trickster", "hill_fighter"]),
        ("gen", "jovan_divjak",        "Jovan Divjak",        "Йован Дивяк",         4, 3, 5, 4, 3, ["urban_assault_specialist", "career_officer"]),
        ("gen", "stjepan_siber",       "Stjepan Šiber",       "Степан Шибер",        3, 2, 3, 3, 4, ["career_officer", "trait_cautious"]),
        ("gen", "mehmed_alagic",       "Mehmed Alagić",       "Мехмед Алагич",       3, 4, 3, 3, 2, ["trait_mountaineer", "infantry_officer"]),
        ("gen", "mustafa_hajrulahovic","Mustafa Hajrulahović","Мустафа Хайрулахович",3, 3, 4, 3, 2, ["urban_assault_specialist"]),
        ("gen", "izet_nanic",          "Izet Nanić",          "Изет Нанич",          3, 4, 3, 3, 2, ["commando", "hill_fighter"]),
        ("gen", "naser_oric",          "Naser Orić",          "Насер Орич",          3, 3, 4, 2, 2, ["trickster", "hill_fighter"]),
    ],
    "RSB": [
        ("fm",  "ratko_mladic",        "Ratko Mladić",        "Ратко Младич",        4, 5, 3, 4, 3, ["offensive_doctrine", "hill_fighter", "armor_officer"]),
        ("gen", "manojlo_milovanovic", "Manojlo Milovanović", "Манойло Милованович", 4, 3, 4, 4, 4, ["career_officer", "thorough_planner"]),
        ("gen", "momir_talic",         "Momir Talić",         "Момир Талич",         4, 4, 3, 4, 3, ["panzer_leader", "armor_officer"]),
        ("gen", "novica_simic",        "Novica Simić",        "Новица Симич",        3, 4, 3, 3, 3, ["armor_officer", "fast_planner"]),
        ("gen", "stanislav_galic",     "Stanislav Galić",     "Станислав Галич",     3, 3, 3, 3, 2, ["trait_mountaineer"]),
        ("gen", "radislav_krstic",     "Radislav Krstić",     "Радислав Крстич",     3, 3, 3, 2, 2, ["infantry_officer"]),
        ("gen", "milan_gvero",         "Milan Gvero",         "Милан Гверо",         2, 2, 2, 3, 3, ["politically_connected"]),
    ],
    "RSK": [
        ("fm",  "mile_mrksic",         "Mile Mrkšić",         "Миле Мркшич",         3, 3, 3, 3, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "milan_celeketić",     "Milan Čeleketić",     "Милан Челекетич",     3, 3, 3, 3, 2, ["armor_officer"]),
        ("gen", "mile_novakovic",      "Mile Novaković",      "Миле Новакович",      3, 3, 3, 2, 2, ["infantry_officer", "hill_fighter"]),
        ("gen", "borislav_djukic",     "Borislav Đukić",      "Борислав Джукич",     3, 3, 3, 3, 2, ["trait_engineer"]),
        ("gen", "dusan_loncar",        "Dušan Lončar",        "Душан Лончар",        2, 2, 3, 2, 2, ["infantry_officer"]),
    ],
    "HRZ": [
        ("fm",  "milivoj_petkovic",    "Milivoj Petković",    "Миливой Петкович",    3, 3, 3, 3, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "slobodan_praljak",    "Slobodan Praljak",    "Слободан Праляк",     3, 3, 3, 3, 2, ["trait_reckless", "hill_fighter"]),
        ("gen", "ante_roso",           "Ante Roso",           "Анте Росо",           3, 4, 3, 3, 2, ["commando"]),
        ("gen", "tihomir_blaskic",     "Tihomir Blaškić",     "Тихомир Блашкич",     3, 3, 3, 3, 2, ["infantry_officer", "hill_fighter"]),
    ],
    "SER": [
        ("fm",  "momcilo_perisic",     "Momčilo Perišić",     "Момчило Перишич",     4, 4, 4, 4, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "nebojsa_pavkovic",    "Nebojša Pavković",    "Небойша Павкович",    4, 4, 4, 3, 3, ["infantry_officer", "hill_fighter"]),
        ("gen", "vladimir_lazarevic",  "Vladimir Lazarević",  "Владимир Лазаревич",  4, 3, 5, 4, 3, ["trait_mountaineer", "career_officer"]),
        ("gen", "bozidar_delic",       "Božidar Delić",       "Божидар Делич",       3, 3, 4, 3, 2, ["infantry_officer", "trait_mountaineer"]),
        ("gen", "ljubisa_velickovic",  "Ljubiša Veličković",  "Любиша Величкович",   3, 3, 3, 3, 3, ["career_officer"]),
    ],
    "MNT": [
        ("gen", "jevrem_cokic",        "Jevrem Cokić",        "Еврем Цокич",         3, 3, 3, 3, 2, ["trait_mountaineer"]),
        ("gen", "radomir_damjanovic",  "Radomir Damjanović",  "Радомир Дамянович",   3, 2, 3, 3, 2, ["hill_fighter"]),
        ("adm", "milan_zec",           "Milan Zec",           "Милан Зец",           3, 3, 3, 3, 3, ["fleet_protector"]),
    ],
    "MAC": [
        ("fm",  "mitre_arsovski",      "Mitre Arsovski",      "Митре Арсовский",     3, 3, 4, 3, 3, ["defensive_doctrine", "trait_mountaineer"]),
        ("gen", "dragoljub_bocinov",   "Dragoljub Bocinov",   "Драголюб Боцинов",    3, 3, 3, 3, 3, ["career_officer"]),
        ("gen", "jovan_andrevski",     "Jovan Andrevski",     "Йован Андревский",    3, 2, 3, 3, 3, ["infantry_officer"]),
    ],
    "KOS": [
        ("fm",  "agim_ceku",           "Agim Çeku",           "Агим Чеку",           4, 4, 3, 4, 3, ["commando", "hill_fighter", "offensive_doctrine"]),
        ("gen", "sylejman_selimi",     "Sylejman Selimi",     "Сулейман Селими",     3, 3, 3, 3, 2, ["hill_fighter", "trickster"]),
        ("gen", "ramush_haradinaj",    "Ramush Haradinaj",    "Рамуш Харадинай",     3, 4, 3, 2, 2, ["commando", "trait_mountaineer"]),
        ("gen", "rrustem_mustafa",     "Rrustem Mustafa",     "Рустем Мустафа",      2, 3, 3, 2, 2, ["hill_fighter"]),
    ],
    "VOJ": [
        ("gen", "andrija_biorcevic",   "Andrija Biorčević",   "Андрия Биорчевич",    3, 3, 3, 3, 3, ["armor_officer", "career_officer"]),
        ("gen", "mladen_bratic",       "Mladen Bratić",       "Младен Братич",       3, 3, 2, 3, 2, ["armor_officer"]),
    ],
    "ALB": [
        ("fm",  "prokop_murra",        "Prokop Murra",        "Прокоп Мурра",        3, 2, 4, 3, 3, ["old_guard", "defensive_doctrine"]),
        ("gen", "kico_mustaqi",        "Kiço Mustaqi",        "Кичо Мустаки",        3, 3, 4, 3, 2, ["trait_mountaineer", "infantry_officer"]),
        ("gen", "ilia_vasho",          "Ilia Vasho",          "Илия Вашо",           3, 3, 3, 3, 3, ["career_officer"]),
        ("adm", "ndue_jaku",           "Ndue Jaku",           "Ндуэ Яку",            2, 2, 3, 2, 2, ["fleet_protector"]),
    ],
    "HUN": [
        ("fm",  "kalman_lorincz",      "Kálmán Lőrincz",      "Кальман Лёринц",      4, 3, 4, 4, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "laszlo_borsits",      "László Borsits",      "Ласло Боршитш",       3, 3, 3, 4, 3, ["thorough_planner", "infantry_officer"]),
        ("gen", "janos_deak",          "János Deák",          "Янош Деак",           3, 3, 3, 3, 3, ["armor_officer"]),
        ("gen", "ferenc_vegh",         "Ferenc Végh",         "Ференц Вег",          3, 3, 3, 3, 3, ["career_officer"]),
    ],
    "BUL": [
        ("fm",  "dobri_dzhurov",       "Dobri Dzhurov",       "Добри Джуров",        4, 3, 4, 4, 4, ["old_guard", "defensive_doctrine", "organisational_leader"]),
        ("gen", "hristo_dobrev",       "Hristo Dobrev",       "Христо Добрев",       4, 4, 3, 4, 3, ["armor_officer", "career_officer"]),
        ("gen", "radnyu_minchev",      "Radnyu Minchev",      "Радню Минчев",        3, 3, 4, 3, 3, ["infantry_officer", "hill_fighter"]),
        ("gen", "lyuben_petrov",       "Lyuben Petrov",       "Любен Петров",        3, 3, 3, 4, 3, ["career_officer"]),
        ("adm", "vasil_yanakiev",      "Vasil Yanakiev",      "Васил Янакиев",       3, 3, 3, 3, 3, ["superior_tactician"]),
    ],
}

CONTINENTAL_COMMANDERS = {
    "SOV": [
        ("fm",  "dmitry_yazov",        "Dmitry Yazov",        "Дмитрий Язов",        4, 3, 4, 4, 4, ["old_guard", "defensive_doctrine", "organisational_leader"]),
        ("fm",  "mikhail_moiseyev",    "Mikhail Moiseyev",    "Михаил Моисеев",      4, 4, 4, 4, 3, ["career_officer", "thorough_planner"]),
        ("gen", "pavel_grachev",       "Pavel Grachev",       "Павел Грачёв",        4, 4, 3, 3, 3, ["commando", "war_hero"]),
        ("gen", "boris_gromov",        "Boris Gromov",        "Борис Громов",        4, 4, 4, 4, 4, ["brilliant_strategist", "hill_fighter", "logistics_wizard"]),
        ("gen", "alexander_lebed",     "Alexander Lebed",     "Александр Лебедь",    4, 5, 4, 3, 3, ["commando", "infantry_officer", "war_hero"]),
        ("gen", "valentin_varennikov", "Valentin Varennikov", "Валентин Варенников", 4, 4, 4, 4, 3, ["old_guard", "armor_officer"]),
        ("gen", "viktor_dubynin",      "Viktor Dubynin",      "Виктор Дубынин",      4, 4, 3, 4, 3, ["panzer_leader", "career_officer"]),
        ("gen", "viktor_samsonov",     "Viktor Samsonov",     "Виктор Самсонов",     3, 3, 4, 4, 3, ["career_officer", "thorough_planner"]),
        ("adm", "vladimir_chernavin",  "Vladimir Chernavin",  "Владимир Чернавин",   4, 4, 4, 4, 4, ["seawolf", "superior_tactician"]),
        ("adm", "felix_gromov",        "Felix Gromov",        "Феликс Громов",       4, 3, 4, 4, 3, ["ironside", "fleet_protector"]),
    ],
    "RUS": [
        ("fm",  "pavel_grachev_rus",   "Pavel Grachev",       "Павел Грачёв",        4, 4, 3, 3, 3, ["commando", "offensive_doctrine"]),
        ("gen", "boris_gromov_rus",    "Boris Gromov",        "Борис Громов",        4, 4, 4, 4, 4, ["brilliant_strategist", "hill_fighter"]),
        ("gen", "alexander_lebed_rus", "Alexander Lebed",     "Александр Лебедь",    4, 5, 4, 3, 3, ["commando", "war_hero"]),
        ("adm", "igor_kasatonov",      "Igor Kasatonov",      "Игорь Касатонов",     4, 3, 4, 4, 3, ["fleet_protector", "superior_tactician"]),
    ],
    "UKR": [
        ("fm",  "kostiantyn_morozov",  "Kostiantyn Morozov",  "Константин Морозов",  4, 3, 4, 4, 4, ["organisational_leader", "defensive_doctrine"]),
        ("gen", "anatoliy_lopata",     "Anatoliy Lopata",     "Анатолий Лопата",     4, 4, 4, 4, 3, ["career_officer", "thorough_planner"]),
        ("gen", "ivan_bizhan",         "Ivan Bizhan",         "Иван Бижан",          3, 3, 4, 3, 3, ["armor_officer"]),
        ("adm", "borys_kozhyn",        "Borys Kozhyn",        "Борис Кожин",         3, 3, 4, 3, 3, ["fleet_protector"]),
    ],
    "GER": [
        ("fm",  "dieter_wellershoff",  "Dieter Wellershoff",  "Дитер Веллерсхофф",   4, 3, 4, 5, 4, ["organisational_leader", "defensive_doctrine"]),
        ("fm",  "klaus_naumann",       "Klaus Naumann",       "Клаус Науманн",       5, 4, 4, 5, 4, ["brilliant_strategist", "thorough_planner"]),
        ("gen", "henning_von_ondarza", "Henning von Ondarza", "Хеннинг фон Ондарца", 4, 4, 4, 4, 3, ["panzer_leader", "armor_officer"]),
        ("gen", "helge_hansen",        "Helge Hansen",        "Хельге Хансен",       4, 4, 4, 4, 3, ["armor_officer", "fast_planner"]),
        ("adm", "hans_joachim_mann",   "Hans-Joachim Mann",   "Ханс-Йоахим Манн",    4, 3, 4, 4, 3, ["superior_tactician"]),
    ],
    "DDR": [
        ("fm",  "theodor_hoffmann",    "Theodor Hoffmann",    "Теодор Хоффманн",     4, 3, 4, 4, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "manfred_gratz",       "Manfred Grätz",       "Манфред Грец",        4, 4, 4, 4, 3, ["armor_officer", "thorough_planner"]),
        ("gen", "horst_stechbarth",    "Horst Stechbarth",    "Хорст Штехбарт",      4, 4, 3, 4, 3, ["panzer_leader", "old_guard"]),
        ("adm", "hendrik_born",        "Hendrik Born",        "Хендрик Борн",        3, 3, 3, 3, 3, ["fleet_protector"]),
    ],
    "FRA": [
        ("fm",  "maurice_schmitt",     "Maurice Schmitt",     "Морис Шмитт",         4, 4, 4, 4, 4, ["career_officer", "organisational_leader"]),
        ("fm",  "jacques_lanxade",     "Jacques Lanxade",     "Жак Ланксад",         4, 3, 4, 5, 4, ["thorough_planner", "defensive_doctrine"]),
        ("gen", "michel_roquejeoffre", "Michel Roquejeoffre", "Мишель Рокжеофр",     4, 4, 3, 4, 4, ["desert_fox", "fast_planner"]),
        ("gen", "philippe_morillon",   "Philippe Morillon",   "Филипп Морийон",      4, 3, 4, 4, 3, ["hill_fighter", "career_officer"]),
        ("gen", "bernard_janvier",     "Bernard Janvier",     "Бернар Жанвье",       4, 4, 3, 4, 3, ["commando", "armor_officer"]),
        ("adm", "alain_coatanea",      "Alain Coatanea",      "Ален Коатанеа",       4, 4, 4, 4, 3, ["superior_tactician", "ironside"]),
    ],
    "ENG": [
        ("fm",  "richard_vincent",     "Richard Vincent",     "Ричард Винсент",      4, 3, 4, 5, 4, ["organisational_leader", "thorough_planner"]),
        ("fm",  "john_chapple",        "John Chapple",        "Джон Чаппл",          4, 4, 4, 4, 3, ["career_officer", "defensive_doctrine"]),
        ("gen", "peter_de_la_billiere","Peter de la Billière","Питер де ла Бильер",  5, 5, 4, 4, 4, ["commando", "desert_fox", "brilliant_strategist"]),
        ("gen", "michael_rose",        "Michael Rose",        "Майкл Роуз",          4, 4, 4, 4, 3, ["commando", "hill_fighter"]),
        ("gen", "rupert_smith",        "Rupert Smith",        "Руперт Смит",         4, 4, 4, 5, 4, ["armor_officer", "brilliant_strategist"]),
        ("gen", "mike_jackson",        "Mike Jackson",        "Майк Джексон",        4, 4, 4, 4, 3, ["commando", "infantry_officer"]),
        ("adm", "julian_oswald",       "Julian Oswald",       "Джулиан Освальд",     4, 4, 4, 4, 4, ["superior_tactician", "fleet_protector"]),
    ],
    "ITA": [
        ("fm",  "domenico_corcione",   "Domenico Corcione",   "Доменико Корчоне",    4, 3, 4, 4, 4, ["trait_engineer", "organisational_leader"]),
        ("gen", "goffredo_canino",     "Goffredo Canino",     "Гоффредо Канино",     3, 3, 3, 4, 3, ["career_officer"]),
        ("gen", "bruno_loi",           "Bruno Loi",           "Бруно Лои",           4, 4, 3, 3, 3, ["commando", "urban_assault_specialist"]),
        ("gen", "fabio_mini",          "Fabio Mini",          "Фабио Мини",          3, 3, 4, 4, 3, ["hill_fighter", "thorough_planner"]),
        ("adm", "guido_venturoni",     "Guido Venturoni",     "Гвидо Вентурони",     4, 4, 4, 4, 3, ["superior_tactician", "fleet_protector"]),
    ],
    "GRE": [
        ("fm",  "ioannis_verivakis",   "Ioannis Verivakis",   "Иоаннис Веривакис",   4, 3, 4, 4, 3, ["defensive_doctrine", "hill_fighter"]),
        ("gen", "dimitrios_skarvelis", "Dimitrios Skarvelis", "Димитриос Скарвелис", 3, 3, 4, 3, 3, ["infantry_officer", "trait_mountaineer"]),
        ("gen", "christos_lymberis",   "Christos Lymberis",   "Христос Лимберис",    3, 3, 3, 4, 3, ["career_officer"]),
        ("adm", "evangelos_lagaras",   "Evangelos Lagaras",   "Эвангелос Лагарас",   4, 4, 4, 3, 3, ["superior_tactician", "blockade_runner"]),
    ],
    "ROM": [
        ("fm",  "victor_stanculescu",  "Victor Stănculescu",  "Виктор Стэнкулеску",  4, 3, 4, 4, 4, ["organisational_leader", "politically_connected"]),
        ("gen", "nicolae_militaru",    "Nicolae Militaru",    "Николае Милитару",    3, 3, 3, 3, 3, ["old_guard"]),
        ("gen", "dumitru_cioflina",    "Dumitru Cioflină",    "Думитру Чофлинэ",     3, 3, 4, 4, 3, ["career_officer", "hill_fighter"]),
        ("adm", "gheorghe_anghelescu", "Gheorghe Anghelescu", "Георге Ангелеску",    3, 3, 3, 3, 3, ["fleet_protector"]),
    ],
    "TUR": [
        ("fm",  "necip_torumtay",      "Necip Torumtay",      "Неджип Торумтай",     4, 4, 4, 4, 4, ["career_officer", "defensive_doctrine"]),
        ("fm",  "dogan_gures",         "Doğan Güreş",         "Доган Гюреш",         4, 4, 4, 4, 3, ["armor_officer", "offensive_doctrine"]),
        ("gen", "ismail_hakki_karadayi","İsmail Hakkı Karadayı","Исмаил Хаккы Карадайы",4, 4, 4, 4, 3, ["hill_fighter", "thorough_planner"]),
        ("gen", "cevik_bir",           "Çevik Bir",           "Чевик Бир",           4, 4, 3, 4, 3, ["armor_officer", "fast_planner"]),
        ("adm", "orhan_karabulut",     "Orhan Karabulut",     "Орхан Карабулут",     4, 4, 3, 4, 3, ["superior_tactician", "ironside"]),
    ],
    "POL": [
        ("fm",  "florian_siwicki",     "Florian Siwicki",     "Флориан Сивицкий",    4, 3, 4, 4, 4, ["old_guard", "defensive_doctrine"]),
        ("gen", "jozef_uzycki",        "Józef Użycki",        "Юзеф Ужицкий",        3, 3, 4, 4, 3, ["career_officer", "thorough_planner"]),
        ("gen", "tadeusz_wilecki",     "Tadeusz Wilecki",     "Тадеуш Вилецкий",     4, 4, 3, 4, 3, ["armor_officer", "panzer_leader"]),
        ("adm", "romuald_waga",        "Romuald Waga",        "Ромуальд Вага",       3, 3, 3, 3, 3, ["fleet_protector"]),
    ],
    "CZE": [
        ("fm",  "miroslav_vacek",      "Miroslav Vacek",      "Мирослав Вацек",      4, 3, 4, 4, 3, ["armor_officer", "defensive_doctrine"]),
        ("gen", "anton_slimak",        "Anton Slimák",        "Антон Слимак",        3, 3, 4, 3, 3, ["career_officer"]),
        ("gen", "karel_pezl",          "Karel Pezl",          "Карел Пезл",          4, 3, 4, 4, 4, ["thorough_planner"]),
    ],
    "AUS": [
        ("fm",  "othmar_tauschitz",    "Othmar Tauschitz",    "Отмар Таушиц",        3, 3, 4, 4, 3, ["defensive_doctrine", "trait_mountaineer"]),
        ("gen", "karl_majcen",         "Karl Majcen",         "Карл Майцен",         3, 3, 4, 3, 3, ["trait_mountaineer", "infantry_officer"]),
    ],
    "SWI": [
        ("fm",  "heinz_hasler",        "Heinz Häsler",        "Хайнц Хеслер",        4, 2, 5, 4, 4, ["defensive_doctrine", "trait_mountaineer"]),
        ("gen", "arthur_liener",       "Arthur Liener",       "Артур Линер",         3, 2, 4, 4, 3, ["trait_mountaineer", "trait_cautious"]),
    ],
    "SPR": [
        ("fm",  "gonzalo_puigcerver",  "Gonzalo Puigcerver",  "Гонсало Пуигсервер",  4, 3, 4, 4, 3, ["career_officer", "organisational_leader"]),
        ("gen", "jose_rodrigo",        "José Rodrigo",        "Хосе Родриго",        3, 3, 3, 4, 3, ["infantry_officer"]),
        ("adm", "carlos_vila_miranda", "Carlos Vila Miranda", "Карлос Вила Миранда", 3, 3, 3, 3, 3, ["superior_tactician"]),
    ],
    "POR": [
        ("gen", "soares_carneiro",     "Soares Carneiro",     "Соареш Карнейру",     3, 3, 3, 3, 3, ["career_officer"]),
        ("adm", "antonio_andrade_silva","António Andrade e Silva","Антониу Андраде-и-Силва",3, 3, 3, 3, 3, ["fleet_protector"]),
    ],
    "BEL": [
        ("gen", "jose_charlier",       "José Charlier",       "Жозе Шарлье",         3, 3, 3, 4, 3, ["career_officer", "armor_officer"]),
    ],
    "HOL": [
        ("gen", "peter_graaff",        "Peter Graaff",        "Петер Граафф",        3, 3, 4, 4, 3, ["career_officer"]),
        ("gen", "arie_van_der_vlis",   "Arie van der Vlis",   "Ари ван дер Влис",    3, 3, 4, 3, 3, ["infantry_officer"]),
        ("adm", "hendrik_van_foreest", "Hendrik van Foreest", "Хендрик ван Форест",  4, 3, 4, 4, 3, ["superior_tactician"]),
    ],
    "DEN": [
        ("gen", "jorgen_lyng",         "Jørgen Lyng",         "Йёрген Люнг",         3, 3, 4, 3, 3, ["career_officer"]),
    ],
    "NOR": [
        ("adm", "torolf_rein",         "Torolf Rein",         "Торольф Рейн",        4, 3, 4, 4, 3, ["fleet_protector", "superior_tactician"]),
        ("gen", "arne_solli",          "Arne Solli",          "Арне Солли",          3, 3, 4, 3, 3, ["trait_mountaineer", "infantry_officer"]),
    ],
    "SWE": [
        ("fm",  "bengt_gustafsson",    "Bengt Gustafsson",    "Бенгт Густафссон",    4, 3, 4, 4, 4, ["defensive_doctrine", "organisational_leader"]),
        ("gen", "ake_sagren",          "Åke Sagrén",          "Оке Сагрен",          3, 3, 4, 3, 3, ["infantry_officer"]),
        ("adm", "dick_borjesson",      "Dick Börjesson",      "Дик Бёрьессон",       3, 3, 4, 3, 3, ["seawolf"]),
    ],
    "FIN": [
        ("adm", "jan_klenberg",        "Jan Klenberg",        "Ян Кленберг",         4, 3, 4, 4, 4, ["fleet_protector"]),
        ("gen", "gustav_hagglund",     "Gustav Hägglund",     "Густав Хягглунд",     4, 3, 5, 4, 3, ["infantry_officer", "defensive_doctrine"]),
    ],
    "IRE": [
        ("gen", "james_parker",        "James Parker",        "Джеймс Паркер",       3, 2, 3, 3, 3, ["infantry_officer"]),
    ],
    # Middle East & North Africa
    "IRQ": [
        ("fm",  "izzat_ibrahim_al_douri","Izzat Ibrahim al-Douri","Иззат Ибрагим ад-Дури",3, 3, 3, 3, 3, ["politically_connected", "old_guard"]),
        ("gen", "nizar_al_khazraji",   "Nizar al-Khazraji",   "Низар аль-Хазраджи",  4, 4, 4, 4, 3, ["desert_fox", "career_officer"]),
        ("gen", "hussein_rashid",      "Hussein Rashid",      "Хусейн Рашид",        4, 4, 4, 4, 3, ["armor_officer", "desert_fox"]),
        ("gen", "maher_abd_al_rashid", "Maher Abd al-Rashid", "Махер Абд ар-Рашид",  4, 5, 3, 3, 3, ["panzer_leader", "war_hero"]),
        ("gen", "sultan_hashim_ahmad", "Sultan Hashim Ahmad", "Султан Хашим Ахмад",  4, 4, 4, 4, 3, ["infantry_officer", "desert_fox"]),
        ("gen", "iyad_futayyih_al_rawi","Iyad Futayyih al-Rawi","Ияд Футайих ар-Рави",3, 4, 3, 3, 3, ["armor_officer", "war_hero"]),
    ],
    "PER": [
        ("fm",  "ali_shahbazi",        "Ali Shahbazi",        "Али Шахбази",         4, 3, 4, 4, 4, ["career_officer", "defensive_doctrine"]),
        ("gen", "mohsen_rezaee",       "Mohsen Rezaee",       "Мохсен Резаи",        4, 4, 4, 3, 3, ["infantry_officer", "war_hero"]),
        ("gen", "yahya_rahim_safavi",  "Yahya Rahim Safavi",  "Яхья Рахим Сафави",   4, 4, 4, 3, 3, ["hill_fighter", "infantry_officer"]),
        ("gen", "ali_sayyad_shirazi",  "Ali Sayyad Shirazi",  "Али Сайяд Ширази",    4, 4, 4, 4, 3, ["brilliant_strategist", "trait_mountaineer"]),
        ("adm", "ali_shamkhani",       "Ali Shamkhani",       "Али Шамхани",         3, 3, 3, 4, 3, ["blockade_runner", "seawolf"]),
    ],
    "SYR": [
        ("fm",  "mustafa_tlass",       "Mustafa Tlass",       "Мустафа Тлас",        3, 3, 3, 3, 3, ["politically_connected", "old_guard"]),
        ("gen", "hikmat_al_shihabi",   "Hikmat al-Shihabi",   "Хикмат аш-Шихаби",    4, 3, 4, 4, 3, ["career_officer", "thorough_planner"]),
        ("gen", "ali_aslan",           "Ali Aslan",           "Али Аслан",           4, 4, 4, 3, 3, ["armor_officer", "desert_fox"]),
    ],
    "ISR": [
        ("fm",  "dan_shomron",         "Dan Shomron",         "Дан Шомрон",          5, 5, 4, 5, 4, ["commando", "brilliant_strategist", "offensive_doctrine"]),
        ("fm",  "ehud_barak",          "Ehud Barak",          "Эхуд Барак",          5, 5, 4, 5, 4, ["commando", "brilliant_strategist", "fast_planner"]),
        ("gen", "amnon_lipkin_shahak", "Amnon Lipkin-Shahak", "Амнон Липкин-Шахак",  4, 4, 4, 4, 4, ["commando", "desert_fox"]),
        ("gen", "yitzhak_mordechai",   "Yitzhak Mordechai",   "Ицхак Мордехай",      4, 4, 4, 3, 3, ["infantry_officer", "desert_fox"]),
        ("adm", "micha_ram",           "Micha Ram",           "Миха Рам",            4, 4, 4, 4, 3, ["superior_tactician", "blockade_runner"]),
    ],
    "EGY": [
        ("fm",  "youssef_sabri_abu_taleb","Youssef Sabri Abu Taleb","Юсеф Сабри Абу Талеб",4, 3, 4, 4, 4, ["career_officer", "defensive_doctrine"]),
        ("fm",  "mohamed_hussein_tantawi","Mohamed Hussein Tantawi","Мохаммед Хусейн Тантави",4, 4, 4, 4, 4, ["desert_fox", "organisational_leader"]),
        ("gen", "salah_halabi",        "Salah Halabi",        "Салах Халаби",        4, 4, 4, 4, 3, ["desert_fox", "armor_officer"]),
        ("adm", "ahmed_ali_fadel",     "Ahmed Ali Fadel",     "Ахмед Али Фадель",    3, 3, 4, 3, 3, ["fleet_protector"]),
    ],
    "SAU": [
        ("fm",  "khalid_bin_sultan",   "Khalid bin Sultan",   "Халид ибн Султан",    4, 3, 4, 4, 4, ["desert_fox", "organisational_leader"]),
        ("gen", "mohammed_al_hammad",  "Mohammed al-Hammad",  "Мохаммед аль-Хаммад", 3, 3, 3, 4, 3, ["desert_fox"]),
    ],
    "JOR": [
        ("fm",  "zaid_ibn_shaker",     "Zaid ibn Shaker",     "Зейд ибн Шакер",      4, 4, 4, 4, 3, ["armor_officer", "desert_fox"]),
        ("gen", "fathi_abu_taleb",     "Fathi Abu Taleb",     "Фатхи Абу Талеб",     3, 3, 4, 3, 3, ["career_officer"]),
    ],
    "LBA": [
        ("fm",  "abu_bakr_yunis_jabr", "Abu-Bakr Yunis Jabr", "Абу-Бакр Юнис Джабер",3, 3, 3, 3, 3, ["desert_fox", "politically_connected"]),
        ("gen", "mustafa_al_kharoubi", "Mustafa al-Kharoubi", "Мустафа аль-Харруби", 3, 3, 3, 3, 2, ["desert_fox"]),
    ],
    "ALG": [
        ("fm",  "khaled_nezzar",       "Khaled Nezzar",       "Халед Неззар",        4, 4, 4, 4, 3, ["desert_fox", "career_officer"]),
        ("gen", "mohamed_lamari",      "Mohamed Lamari",      "Мохаммед Ламари",     4, 4, 3, 4, 3, ["commando", "hill_fighter"]),
    ],
    "MOR": [
        ("gen", "abdelaziz_bennani",   "Abdelaziz Bennani",   "Абдельазиз Беннани",  4, 3, 4, 4, 3, ["desert_fox", "career_officer"]),
        ("gen", "hosni_benslimane",    "Hosni Benslimane",    "Хосни Бенслиман",     3, 3, 3, 3, 3, ["career_officer"]),
    ],
    "TUN": [
        ("gen", "youssef_barakat",     "Youssef Barakat",     "Юсеф Баракат",        3, 3, 3, 3, 3, ["career_officer"]),
    ],
    "YEM": [
        ("gen", "ali_mohsen_al_ahmar", "Ali Mohsen al-Ahmar", "Али Мохсен аль-Ахмар",3, 4, 3, 3, 2, ["desert_fox", "hill_fighter"]),
    ],
    "PAK": [
        ("fm",  "mirza_aslam_beg",     "Mirza Aslam Beg",     "Мирза Аслам Бег",     4, 4, 4, 4, 3, ["career_officer", "organisational_leader"]),
        ("gen", "asif_nawaz",          "Asif Nawaz",          "Асиф Наваз",          4, 4, 4, 4, 3, ["infantry_officer", "hill_fighter"]),
    ],
    "AFG": [
        ("gen", "shahnawaz_tanai",     "Shahnawaz Tanai",     "Шахнаваз Танай",      3, 4, 3, 3, 2, ["commando", "hill_fighter"]),
        ("gen", "mohammad_aslam_watanjar","Mohammad Aslam Watanjar","Мохаммад Аслам Ватанджар",3, 3, 3, 3, 3, ["armor_officer"]),
    ],
    "ETH": [
        ("gen", "merid_negussie",      "Merid Negussie",      "Мерид Негуссие",      3, 3, 3, 3, 3, ["hill_fighter"]),
    ],
    "SUD": [
        ("gen", "al_zubair_mohammed_salih","Al-Zubair Mohammed Salih","Аз-Зубайр Мохаммед Салих",3, 3, 3, 3, 2, ["desert_fox"]),
    ],
}

# ---------------------------------------------------------------------------
# 4. Historically scaled 1990 starting armies (OOBs) for continental nations
# tag: (infantry_divs, motorized_divs, mountain_divs, army_prefix)
# ---------------------------------------------------------------------------
ARMY_PLAN_1990 = {
    # Balkan ring (BUL didn't have an OOB yet; YUG/HUN/ALB already have theirs!)
    "BUL": (10, 4, 2, "Bulgarian"),
    "ROM": (12, 4, 2, "Romanian"),
    "GRE": (10, 3, 3, "Hellenic"),
    "TUR": (18, 6, 4, "Turkish"),
    "ITA": (12, 6, 4, "Italian"),
    "AUS": (5,  2, 3, "Austrian"),
    "SWI": (4,  1, 5, "Swiss"),
    # European majors & Warsaw Pact / NATO
    "SOV": (55, 32, 8, "Soviet"),
    "GER": (14, 10, 2, "Bundeswehr"),
    "DDR": (8,  6,  0, "NVA"),
    "FRA": (12, 8,  2, "French"),
    "ENG": (10, 6,  0, "British"),
    "POL": (12, 6,  1, "Polish"),
    "CZE": (9,  5,  1, "Czechoslovak"),
    "SPR": (9,  4,  2, "Spanish"),
    "POR": (4,  1,  0, "Portuguese"),
    "BEL": (4,  2,  0, "Belgian"),
    "HOL": (4,  3,  0, "Dutch"),
    "DEN": (3,  1,  0, "Danish"),
    "NOR": (3,  1,  2, "Norwegian"),
    "SWE": (6,  2,  2, "Swedish"),
    "FIN": (6,  2,  1, "Finnish"),
    "IRE": (2,  0,  0, "Irish"),
    # Western Asia / Middle East
    "IRQ": (22, 10, 2, "Iraqi"),
    "PER": (18, 6,  4, "Iranian"),
    "SYR": (12, 6,  1, "Syrian"),
    "ISR": (8,  6,  0, "IDF"),
    "JOR": (5,  3,  0, "Jordanian"),
    "SAU": (6,  4,  0, "Saudi"),
    "KUW": (2,  1,  0, "Kuwaiti"),
    "YEM": (5,  1,  2, "Yemeni"),
    "OMA": (3,  1,  0, "Omani"),
    "AFG": (6,  2,  3, "Afghan"),
    "PAK": (10, 4,  2, "Pakistani"),
    # North Africa & Sahel
    "EGY": (16, 8,  0, "Egyptian"),
    "LBA": (6,  4,  0, "Libyan"),
    "ALG": (10, 4,  1, "Algerian"),
    "MOR": (8,  2,  2, "Moroccan"),
    "TUN": (3,  1,  0, "Tunisian"),
    "SUD": (6,  1,  0, "Sudanese"),
    "ETH": (8,  2,  2, "Ethiopian"),
    "NGA": (4,  1,  0, "Nigerian"),
}


def format_character_block(char_id, role, skill, atk, def_, plan, logi, traits, ideology=None):
    if role == "leader":
        return (
            f"\t{char_id} = {{\n"
            f"\t\tname = {char_id}\n"
            f"\t\tcountry_leader = {{\n"
            f"\t\t\tideology = {ideology}\n"
            f"\t\t\texpire = \"2100.1.1.1\"\n"
            f"\t\t\tid = -1\n"
            f"\t\t}}\n"
            f"\t}}"
        )
    tr_str = " ".join(traits)
    if role == "fm":
        return (
            f"\t{char_id} = {{\n"
            f"\t\tname = {char_id}\n"
            f"\t\tfield_marshal = {{\n"
            f"\t\t\ttraits = {{ {tr_str} }}\n"
            f"\t\t\tskill = {skill}\n"
            f"\t\t\tattack_skill = {atk}\n"
            f"\t\t\tdefense_skill = {def_}\n"
            f"\t\t\tplanning_skill = {plan}\n"
            f"\t\t\tlogistics_skill = {logi}\n"
            f"\t\t}}\n"
            f"\t}}"
        )
    if role == "gen":
        return (
            f"\t{char_id} = {{\n"
            f"\t\tname = {char_id}\n"
            f"\t\tcorps_commander = {{\n"
            f"\t\t\ttraits = {{ {tr_str} }}\n"
            f"\t\t\tskill = {skill}\n"
            f"\t\t\tattack_skill = {atk}\n"
            f"\t\t\tdefense_skill = {def_}\n"
            f"\t\t\tplanning_skill = {plan}\n"
            f"\t\t\tlogistics_skill = {logi}\n"
            f"\t\t}}\n"
            f"\t}}"
        )
    # navy_leader
    return (
        f"\t{char_id} = {{\n"
        f"\t\tname = {char_id}\n"
        f"\t\tnavy_leader = {{\n"
        f"\t\t\ttraits = {{ {tr_str} }}\n"
        f"\t\t\tskill = {skill}\n"
        f"\t\t\tattack_skill = {atk}\n"
        f"\t\t\tdefense_skill = {def_}\n"
        f"\t\t\tmaneuvering_skill = {plan}\n"
        f"\t\t\tcoordination_skill = {logi}\n"
        f"\t\t}}\n"
        f"\t}}"
    )


def load_country_provinces():
    """Read live history/states/*.txt to get verified owned provinces (prioritizing VP cities) per country."""
    owned_vps = collections.defaultdict(list)    # tag -> list of (vp_val, prov_id)
    owned_provs = collections.defaultdict(list)  # tag -> list of prov_id
    for sp in sorted((REPO / "history" / "states").glob("*.txt")):
        txt = sp.read_text(encoding="utf-8", errors="ignore")
        mo = re.search(r"owner\s*=\s*([A-Z]{3})", txt)
        mpr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if not mo or not mpr:
            continue
        owner = mo.group(1)
        ps = [int(x) for x in re.findall(r"\d+", mpr.group(1))]
        owned_provs[owner].extend(ps)
        for mvp in re.finditer(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", txt):
            owned_vps[owner].append((int(mvp.group(2)), int(mvp.group(1))))
    for tag in owned_vps:
        owned_vps[tag].sort(reverse=True)
    return owned_vps, owned_provs


def write_oob(tag, n_inf, n_mot, n_mtn, prefix, vps, all_ps):
    # Pick spread of deployment provinces: top VPs first, then remaining owned provinces
    deploy_pool = []
    seen = set()
    for _, p in vps:
        if p not in seen:
            deploy_pool.append(p)
            seen.add(p)
    for p in all_ps:
        if len(deploy_pool) >= (n_inf + n_mot + n_mtn) * 2:
            break
        if p not in seen:
            deploy_pool.append(p)
            seen.add(p)
    if not deploy_pool:
        return 0

    lines = [
        f"# {tag}_1990 — Historical 1990 Order of Battle for YGwar Continental Map",
        "",
        "division_template = {",
        f'\tname = "{prefix} Infantry Division"',
        "\tregiments = {",
        "\t\tinfantry = { x = 0 y = 0 }",
        "\t\tinfantry = { x = 0 y = 1 }",
        "\t\tinfantry = { x = 0 y = 2 }",
        "\t\tinfantry = { x = 1 y = 0 }",
        "\t\tinfantry = { x = 1 y = 1 }",
        "\t\tinfantry = { x = 1 y = 2 }",
        "\t\tinfantry = { x = 2 y = 0 }",
        "\t\tinfantry = { x = 2 y = 1 }",
        "\t\tartillery_brigade = { x = 2 y = 2 }",
        "\t}",
        "\tsupport = {",
        "\t\tengineer = { x = 0 y = 0 }",
        "\t\trecon = { x = 0 y = 1 }",
        "\t}",
        "}",
        "",
        "division_template = {",
        f'\tname = "{prefix} Motorized Division"',
        "\tregiments = {",
        "\t\tmotorized = { x = 0 y = 0 }",
        "\t\tmotorized = { x = 0 y = 1 }",
        "\t\tmotorized = { x = 0 y = 2 }",
        "\t\tmotorized = { x = 1 y = 0 }",
        "\t\tmotorized = { x = 1 y = 1 }",
        "\t\tmotorized = { x = 1 y = 2 }",
        "\t}",
        "\tsupport = {",
        "\t\tengineer = { x = 0 y = 0 }",
        "\t\trecon = { x = 0 y = 1 }",
        "\t\tartillery = { x = 0 y = 2 }",
        "\t}",
        "}",
        "",
        "division_template = {",
        f'\tname = "{prefix} Mountain Brigade"',
        "\tregiments = {",
        "\t\tmountaineers = { x = 0 y = 0 }",
        "\t\tmountaineers = { x = 0 y = 1 }",
        "\t\tmountaineers = { x = 0 y = 2 }",
        "\t\tmountaineers = { x = 1 y = 0 }",
        "\t\tmountaineers = { x = 1 y = 1 }",
        "\t\tmountaineers = { x = 1 y = 2 }",
        "\t}",
        "\tsupport = {",
        "\t\tengineer = { x = 0 y = 0 }",
        "\t\trecon = { x = 0 y = 1 }",
        "\t}",
        "}",
        "",
        "units = {",
    ]

    idx = 0
    total_divs = 0
    for count, tmpl, label, exp in (
        (n_inf, f"{prefix} Infantry Division", "Infantry Division", 0.30),
        (n_mot, f"{prefix} Motorized Division", "Motorized Division", 0.35),
        (n_mtn, f"{prefix} Mountain Brigade", "Mountain Brigade", 0.40),
    ):
        for i in range(1, count + 1):
            loc = deploy_pool[idx % len(deploy_pool)]
            idx += 1
            total_divs += 1
            lines.extend([
                "\tdivision = {",
                f'\t\tname = "{i}. {prefix} {label}"',
                f"\t\tlocation = {loc}",
                f'\t\tdivision_template = "{tmpl}"',
                f"\t\tstart_experience_factor = {exp:.2f}",
                "\t\tstart_equipment_factor = 0.90",
                "\t}",
            ])
    lines.append("}")
    out_p = REPO / "history" / "units" / f"{tag}_1990.txt"
    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return total_divs


def main():
    log("Building historical 1990-1999 characters (presidents, marshals, generals, admirals)...")
    loc_en = ["l_english:"]
    loc_ru = ["l_russian:"]
    recruits = collections.defaultdict(list)  # tag -> [char_id]

    # 1. Balkan military commanders
    balkan_blocks = ["characters = {"]
    n_balkan_cmd = 0
    for tag, cmds in sorted(BALKAN_COMMANDERS.items()):
        for role, slug, en_n, ru_n, sk, atk, df, pl, lg, tr in cmds:
            cid = f"{tag}_{slug}"
            # Strip accents from char_id for strict Paradox identifier safety
            cid = re.sub(r"[^A-Za-z0-9_]", "", cid)
            balkan_blocks.append(format_character_block(cid, role, sk, atk, df, pl, lg, tr))
            recruits[tag].append(cid)
            loc_en.append(f' {cid}:0 "{en_n}"')
            loc_ru.append(f' {cid}:0 "{ru_n}"')
            n_balkan_cmd += 1
    balkan_blocks.append("}")
    (REPO / "common" / "characters" / "YGwar_balkan_commanders.txt").write_text(
        "\n".join(balkan_blocks) + "\n", encoding="utf-8"
    )

    # 2. Continental heads of state + military commanders
    world_blocks = ["characters = {"]
    n_pres = 0
    n_world_cmd = 0
    for tag, (slug, en_n, ru_n, subtype) in sorted(WORLD_PRESIDENTS.items()):
        cid = re.sub(r"[^A-Za-z0-9_]", "", f"{tag}_{slug}")
        world_blocks.append(format_character_block(cid, "leader", 0, 0, 0, 0, 0, [], ideology=subtype))
        recruits[tag].append(cid)
        loc_en.append(f' {cid}:0 "{en_n}"')
        loc_ru.append(f' {cid}:0 "{ru_n}"')
        n_pres += 1

    for tag, cmds in sorted(CONTINENTAL_COMMANDERS.items()):
        for role, slug, en_n, ru_n, sk, atk, df, pl, lg, tr in cmds:
            cid = re.sub(r"[^A-Za-z0-9_]", "", f"{tag}_{slug}")
            world_blocks.append(format_character_block(cid, role, sk, atk, df, pl, lg, tr))
            recruits[tag].append(cid)
            loc_en.append(f' {cid}:0 "{en_n}"')
            loc_ru.append(f' {cid}:0 "{ru_n}"')
            n_world_cmd += 1
    world_blocks.append("}")
    (REPO / "common" / "characters" / "YGwar_continental_leaders.txt").write_text(
        "\n".join(world_blocks) + "\n", encoding="utf-8"
    )

    # 3. Localisation (new characters + replace 12 "Interim Leader" YGwar stubs!)
    (REPO / "localisation" / "english" / "YGwar_characters_l_english.yml").write_text(
        "\n".join(loc_en) + "\n", encoding="utf-8-sig"
    )
    (REPO / "localisation" / "russian" / "YGwar_characters_l_russian.yml").write_text(
        "\n".join(loc_ru) + "\n", encoding="utf-8-sig"
    )
    rep_en = ["l_english:"] + [f' {k}:0 "{v[0]}"' for k, v in YGWAR_STUB_REPLACEMENTS.items()]
    rep_ru = ["l_russian:"] + [f' {k}:0 "{v[1]}"' for k, v in YGWAR_STUB_REPLACEMENTS.items()]
    (REPO / "localisation" / "replace" / "YGwar_leaders_replace_l_english.yml").write_text(
        "\n".join(rep_en) + "\n", encoding="utf-8-sig"
    )
    (REPO / "localisation" / "replace" / "YGwar_leaders_replace_l_russian.yml").write_text(
        "\n".join(rep_ru) + "\n", encoding="utf-8-sig"
    )

    # 4. Generate 1990 starting OOBs strictly on verified owned provinces
    log("Generating 1990 starting armies (OOBs) on verified owned provinces...")
    owned_vps, owned_provs = load_country_provinces()
    oob_created = {}
    total_divs = 0
    for tag, (n_inf, n_mot, n_mtn, prefix) in sorted(ARMY_PLAN_1990.items()):
        if not owned_provs[tag]:
            continue
        nd = write_oob(tag, n_inf, n_mot, n_mtn, prefix, owned_vps[tag], owned_provs[tag])
        oob_created[tag] = nd
        total_divs += nd

    # 5. Wire recruit_character, starting technologies, and oob into history/countries/*.txt (idempotent!)
    log("Wiring characters, 1990 military tech, and OOBs into history/countries/*.txt...")
    STD_TECH_BLOCK = (
        "\nset_technology = {\n"
        "\tinfantry_weapons = 1\n"
        "\tinfantry_weapons1 = 1\n"
        "\ttech_support = 1\n"
        "\ttech_engineers = 1\n"
        "\ttech_recon = 1\n"
        "\tgw_artillery = 1\n"
        "\tmotorised_infantry = 1\n"
        "\ttech_mountaineers = 1\n"
        "}\n"
    )
    updated_countries = 0
    for cp in sorted((REPO / "history" / "countries").glob("*.txt")):
        m = re.match(r"^([A-Z]{3})\s*-", cp.name)
        if not m:
            continue
        tag = m.group(1)
        txt = cp.read_text(encoding="utf-8", errors="ignore")
        orig = txt

        # Remove previous auto-generated block if re-running so updates stay clean & idempotent
        marker = "# --- YGWAR_CONTINENTAL_ROSTER_START ---"
        if marker in txt:
            txt = txt[:txt.index(marker)].rstrip() + "\n"

        add_lines = ["", marker]
        # Add starting 1990 tech if the file doesn't already have set_technology
        if "set_technology" not in txt:
            add_lines.append(STD_TECH_BLOCK.strip())
        elif tag == "BUL" and "motorised_infantry" not in txt:
            add_lines.append("set_technology = { motorised_infantry = 1 tech_mountaineers = 1 gw_artillery = 1 }")

        # Recruit all new characters for this tag (skip any already recruited above marker)
        for cid in recruits.get(tag, []):
            if f"recruit_character = {cid}" not in txt:
                add_lines.append(f"recruit_character = {cid}")

        # Attach OOB if we created one for this country (and it doesn't already define one)
        if tag in oob_created and not re.search(r"^\s*oob\s*=", txt, re.M):
            add_lines.append(f'oob = "{tag}_1990"')

        if len(add_lines) > 2:
            txt = txt.rstrip() + "\n" + "\n".join(add_lines) + "\n"
            cp.write_text(txt, encoding="utf-8")
            updated_countries += 1

    # 6. Cross-validate every single recruit_character and OOB province ownership!
    log("Cross-validating characters, ideologies, and OOB province ownership...")
    defined_chars = set()
    for chf in (REPO / "common" / "characters").glob("*.txt"):
        for cm in re.finditer(r"^\s{1,4}([A-Za-z0-9_]+)\s*=\s*\{", chf.read_text(encoding="utf-8", errors="ignore"), re.M):
            if cm.group(1) != "characters":
                defined_chars.add(cm.group(1))

    missing_recruits = []
    missing_oobs = []
    wrong_owner_locs = []
    for cp in sorted((REPO / "history" / "countries").glob("*.txt")):
        m = re.match(r"^([A-Z]{3})\s*-", cp.name)
        if not m:
            continue
        tag = m.group(1)
        txt = cp.read_text(encoding="utf-8", errors="ignore")
        for rm in re.finditer(r"recruit_character\s*=\s*([A-Za-z0-9_]+)", txt):
            if rm.group(1) not in defined_chars:
                missing_recruits.append((tag, rm.group(1)))
        for om in re.finditer(r'^\s*oob\s*=\s*"([^"]+)"', txt, re.M):
            oob_f = REPO / "history" / "units" / f"{om.group(1)}.txt"
            if not oob_f.exists():
                missing_oobs.append((tag, om.group(1)))
            else:
                pset = set(owned_provs[tag])
                for lm in re.finditer(r"\blocation\s*=\s*(\d+)", oob_f.read_text(encoding="utf-8", errors="ignore")):
                    p = int(lm.group(1))
                    if p not in pset:
                        wrong_owner_locs.append((tag, om.group(1), p))

    assert not missing_recruits, f"Missing characters: {missing_recruits}"
    assert not missing_oobs, f"Missing OOB files: {missing_oobs}"
    assert not wrong_owner_locs, f"OOB divisions placed outside owned territory: {wrong_owner_locs[:10]}"

    summary = {
        "ygwar_stub_leaders_upgraded": len(YGWAR_STUB_REPLACEMENTS),
        "world_presidents_added": n_pres,
        "balkan_military_commanders": n_balkan_cmd,
        "continental_military_commanders": n_world_cmd,
        "total_new_characters": n_pres + n_balkan_cmd + n_world_cmd,
        "countries_updated": updated_countries,
        "new_1990_oobs": len(oob_created),
        "total_new_divisions": total_divs,
        "validation_errors": 0,
    }
    (REPORTS / "leaders_and_armies_summary.json").write_text(json.dumps(summary, indent=2))
    log(f"DONE: {summary}")


if __name__ == "__main__":
    main()
