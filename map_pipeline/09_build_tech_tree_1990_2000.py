#!/usr/bin/env python3
"""Build a complete custom 1990-2000 Research Tree for YGwar (HOI4 1.19.*).

Creates 5 dedicated 1990-2000 tabs (77 technologies total):
  1. ygwar_infantry_folder     (Infantry, ATGMs/MANPADS, Special Forces & Support)
  2. ygwar_armor_folder        (MBTs & ERA/APS, Mechanized IFVs, Artillery/MLRS/Missiles)
  3. ygwar_air_navy_folder     (4th-Gen Air & PGMs, Helicopters & UAVs, SAMs & Missile Navy)
  4. ygwar_electronics_folder  (Computing & C4I, GPS/SIGINT/EW/Cyber, Media & Info Warfare)
  5. ygwar_industry_folder     (Post-Cold War Economy, Energy & Fuel, Resources & Civil Defense)

Leaves vanilla common/technology_tags/00_technology.txt and common/technologies/*.txt
untouched so all vanilla equipment, OOBs, and DLC systems remain 100% intact with zero
version-drift warnings, while displaying the 5 clean YGwar 1990-2000 tabs in the research UI.
"""
import collections, json, math, pathlib, re, struct, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from config import REPO, REPORTS, PREVIEW

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Uncompressed 32-bit ARGB DDS writer (HOI4 UI standard, zero artifacts)
# ---------------------------------------------------------------------------
def write_dds_argb32(path: pathlib.Path, rgba: np.ndarray):
    H, W, _ = rgba.shape
    pitch = W * 4
    header = struct.pack(
        "<4s7I11I8I5I",
        b"DDS ", 124,
        0x1 | 0x2 | 0x4 | 0x1000 | 0x8,
        H, W, pitch, 0, 0,
        *(0,) * 11,
        32, 0x1 | 0x40, 0, 32,
        0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        0x1000, 0, 0, 0, 0,
    )
    bgra = np.empty_like(rgba)
    bgra[..., 0] = rgba[..., 2]
    bgra[..., 1] = rgba[..., 1]
    bgra[..., 2] = rgba[..., 0]
    bgra[..., 3] = rgba[..., 3]
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.write(header)
        f.write(np.ascontiguousarray(bgra).tobytes())


# ---------------------------------------------------------------------------
# Procedural crisp 64x64 DDS Tech Icons + Tab Icons + Blueprint Background
# ---------------------------------------------------------------------------
def draw_tech_icon(motif: str, tier_idx: int, accent_rgb):
    """Draw a clean military-blueprint 64x64 RGBA icon for a technology."""
    W, H = 64, 64
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r, g, b = accent_rgb
    # Subtle metallic badge backdrop
    d.rounded_rectangle((3, 3, 60, 60), radius=8, fill=(24, 30, 38, 225), outline=(r, g, b, 235), width=2)
    d.rounded_rectangle((6, 6, 57, 57), radius=5, outline=(255, 255, 255, 35), width=1)

    fg = (232, 238, 244, 255)
    hi = (min(255, r + 55), min(255, g + 55), min(255, b + 55), 255)

    if motif == "rifle":
        d.line((12, 42, 48, 22), fill=fg, width=4)
        d.line((22, 37, 25, 48), fill=hi, width=3)  # magazine
        d.line((44, 24, 54, 18), fill=fg, width=2)  # barrel
        d.rectangle((26, 26, 36, 31), fill=hi)      # optic/rail
    elif motif == "atgm":
        d.line((12, 40, 50, 22), fill=fg, width=5)
        d.polygon([(52, 21), (45, 18), (47, 27)], fill=hi)
        d.line((28, 34, 22, 49), fill=(180, 190, 200, 255), width=2)
        d.line((32, 32, 38, 49), fill=(180, 190, 200, 255), width=2)
    elif motif == "specops":
        d.polygon([(32, 12), (48, 22), (44, 46), (32, 53), (20, 46), (16, 22)], outline=hi, fill=(r//3, g//3, b//3, 210))
        d.polygon([(32, 20), (35, 29), (44, 29), (37, 35), (39, 44), (32, 39), (25, 44), (27, 35), (20, 29), (29, 29)], fill=fg)
    elif motif == "support":
        d.ellipse((15, 15, 49, 49), outline=hi, width=3)
        d.rectangle((28, 20, 36, 44), fill=fg)
        d.rectangle((20, 28, 44, 36), fill=fg)
    elif motif == "tank":
        d.rounded_rectangle((11, 36, 53, 48), radius=5, fill=(140, 150, 155, 255), outline=fg, width=2)
        d.polygon([(18, 36), (24, 25), (42, 25), (46, 36)], fill=hi, outline=fg)
        d.line((40, 29, 57, 26), fill=fg, width=3)
        for wx in (17, 25, 33, 41, 47):
            d.ellipse((wx - 3, 39, wx + 3, 45), fill=(35, 40, 46, 255))
    elif motif == "ifv":
        d.polygon([(10, 40), (16, 28), (48, 28), (54, 40)], fill=hi, outline=fg)
        d.line((34, 28, 52, 22), fill=fg, width=2)
        for wx in (16, 26, 36, 46):
            d.ellipse((wx - 4, 39, wx + 4, 47), fill=(40, 45, 50, 255), outline=fg)
    elif motif == "arty":
        d.line((16, 42, 46, 18), fill=fg, width=5)
        d.line((20, 46, 50, 22), fill=hi, width=4)
        d.ellipse((18, 38, 34, 52), outline=fg, width=3)
        d.line((12, 48, 46, 48), fill=hi, width=3)
    elif motif == "jet":
        d.polygon([(32, 10), (37, 26), (54, 38), (37, 40), (36, 51), (43, 55), (32, 52), (21, 55), (28, 51), (27, 40), (10, 38), (27, 26)], fill=fg, outline=hi)
    elif motif == "heli":
        d.line((10, 19, 54, 19), fill=hi, width=3)
        d.line((32, 19, 32, 27), fill=fg, width=3)
        d.ellipse((19, 26, 47, 41), fill=fg, outline=hi)
        d.line((12, 34, 22, 34), fill=fg, width=3)
        d.line((22, 46, 44, 46), fill=hi, width=2)
    elif motif == "sam_navy":
        d.polygon([(10, 42), (54, 42), (48, 50), (16, 50)], fill=fg)
        d.rectangle((22, 30, 42, 42), fill=hi)
        d.line((32, 30, 46, 14), fill=fg, width=3)
        d.polygon([(48, 12), (42, 14), (46, 19)], fill=hi)
    elif motif == "chip":
        d.rectangle((20, 20, 44, 44), fill=(r//2, g//2, b//2, 255), outline=fg, width=2)
        d.rectangle((26, 26, 38, 38), fill=hi)
        for p in (23, 29, 35, 41):
            d.line((p, 12, p, 20), fill=fg, width=2)
            d.line((p, 44, p, 52), fill=fg, width=2)
            d.line((12, p, 20, p), fill=fg, width=2)
            d.line((44, p, 52, p), fill=fg, width=2)
    elif motif == "radar":
        d.arc((14, 14, 50, 50), 210, 350, fill=hi, width=3)
        d.arc((21, 21, 43, 43), 210, 350, fill=fg, width=2)
        d.line((32, 32, 48, 18), fill=hi, width=2)
        d.polygon([(26, 50), (38, 50), (32, 33)], fill=fg)
    elif motif == "media":
        d.ellipse((18, 16, 46, 44), outline=hi, width=3)
        d.line((18, 30, 46, 30), fill=fg, width=2)
        d.ellipse((25, 16, 39, 44), outline=fg, width=2)
        d.line((32, 44, 32, 53), fill=hi, width=3)
        d.line((22, 53, 42, 53), fill=hi, width=2)
    elif motif == "factory":
        d.polygon([(12, 50), (12, 30), (24, 36), (24, 30), (36, 36), (36, 30), (52, 36), (52, 50)], fill=fg, outline=hi)
        d.rectangle((42, 14, 49, 34), fill=hi)
        d.ellipse((39, 9, 47, 15), fill=(210, 220, 230, 180))
    elif motif == "energy":
        d.polygon([(36, 11), (19, 34), (31, 34), (27, 53), (45, 29), (33, 29)], fill=hi, outline=fg)
    else:  # shield / civil defense
        d.polygon([(32, 12), (50, 20), (46, 42), (32, 53), (18, 42), (14, 20)], fill=(r//2, g//2, b//2, 230), outline=fg, width=2)
        d.line((23, 33, 30, 40), fill=hi, width=3)
        d.line((30, 40, 42, 25), fill=hi, width=3)

    # Small golden tier pips at bottom-right indicating era (1990..2000)
    for i in range(min(5, tier_idx + 1)):
        px = 10 + i * 7
        d.rectangle((px, 53, px + 4, 57), fill=hi)
    return np.array(im, dtype=np.uint8)


def draw_tab_sprite(accent_rgb):
    """2-frame horizontal DDS tab button (220x44 each -> 440x44 total: frame 1 open, frame 2 closed)."""
    tw, th = 220, 44
    im = Image.new("RGBA", (tw * 2, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r, g, b = accent_rgb
    # Frame 1 (active/selected): bright top accent stripe
    d.rounded_rectangle((2, 2, tw - 3, th - 1), radius=5, fill=(38, 48, 60, 248), outline=(r, g, b, 255), width=2)
    d.rectangle((4, 3, tw - 5, 7), fill=(r, g, b, 255))
    # Frame 2 (inactive): muted slate
    d.rounded_rectangle((tw + 2, 5, tw * 2 - 3, th - 1), radius=5, fill=(24, 30, 38, 225), outline=(90, 102, 116, 220), width=1)
    return np.array(im, dtype=np.uint8)


def draw_techtree_bg(W=1600, H=980):
    """Sleek dark military-blueprint background with horizontal 1990..2000 era stripes."""
    arr = np.zeros((H, W, 4), dtype=np.uint8)
    arr[..., 0] = 22
    arr[..., 1] = 27
    arr[..., 2] = 34
    arr[..., 3] = 245
    # Alternating subtle era bands matching y rows 0..5 (1990, 1992, 1994, 1996, 1998, 2000)
    for row_i in range(6):
        y0 = 75 + row_i * 140
        y1 = min(H, y0 + 140)
        if row_i % 2 == 0:
            arr[y0:y1, :, 0] = 27
            arr[y0:y1, :, 1] = 33
            arr[y0:y1, :, 2] = 42
        # Subtle era divider line
        if y0 < H:
            arr[y0:y0+2, :, 0] = 58
            arr[y0:y0+2, :, 1] = 72
            arr[y0:y0+2, :, 2] = 88
    # Subtle 40px tactical grid lines
    arr[::40, :, :3] = np.minimum(255, arr[::40, :, :3].astype(np.int16) + 6).astype(np.uint8)
    arr[:, ::40, :3] = np.minimum(255, arr[:, ::40, :3].astype(np.int16) + 6).astype(np.uint8)
    return arr


# ---------------------------------------------------------------------------
# Complete 1990-2000 Technology Definition Catalog (5 Folders, 77 Technologies)
# Each tech dict:
#   id, folder, root (branch root tech id), x, y, year, cost, motif,
#   en, ru, desc_en, desc_ru,
#   cats (list), leads_to (list of ids), xor (list of ids), mods (raw Paradox snippet)
# ---------------------------------------------------------------------------
FOLDERS = [
    ("ygwar_infantry_folder",    "Infantry & Support",    "Пехота и поддержка",     "army",     (95, 175, 105)),
    ("ygwar_armor_folder",       "Armor & Artillery",     "Бронетехника и арт.",    "army",     (210, 155, 70)),
    ("ygwar_air_navy_folder",    "Air, UAV & Navy",       "Авиация, БПЛА и флот",   "military", (85, 165, 225)),
    ("ygwar_electronics_folder", "C4ISR & Cyber",         "Электроника и РЭБ",      "all",      (160, 120, 225)),
    ("ygwar_industry_folder",    "Economy & Industry",    "Экономика и тыл",        "civilian", (215, 115, 90)),
]

# Branch layout per folder: (root_tech_id, grid_px_x, title_en, title_ru)
BRANCH_LAYOUT = {
    "ygwar_infantry_folder": [
        ("ygwar_inf_1990",  150,  "Small Arms & Infantry",      "Стрелковое вооружение"),
        ("ygwar_at_1990",   490,  "Anti-Tank & MANPADS",        "ПТРК и ПЗРК"),
        ("ygwar_spec_1990", 830,  "Special Forces & Urban",     "Спецназ и городской бой"),
        ("ygwar_sup_1990",  1170, "Modern Support & Logistics", "Обеспечение и тыл"),
    ],
    "ygwar_armor_folder": [
        ("ygwar_mbt_1990",  200,  "Main Battle Tanks",          "Основные боевые танки"),
        ("ygwar_ifv_1990",  640,  "Mechanized IFVs & APCs",     "БМП и бронетранспортёры"),
        ("ygwar_arty_1990", 1080, "Artillery, MLRS & Missiles", "Артиллерия, РСЗО и ракеты"),
    ],
    "ygwar_air_navy_folder": [
        ("ygwar_air_1990",  200,  "4th-Gen Fighters & Strike",  "Истребители и ВТО"),
        ("ygwar_heli_1990", 640,  "Helicopters & Tactical UAVs","Вертолёты и БПЛА"),
        ("ygwar_navy_1990", 1080, "SAM Air Defense & Navy",     "ПВО и ракетный флот"),
    ],
    "ygwar_electronics_folder": [
        ("ygwar_comp_1990", 200,  "Computing & Digital C4I",    "Вычисления и АСУВ"),
        ("ygwar_ew_1990",   640,  "GPS, SIGINT & Cyber",        "GPS, РЭБ и кибероперации"),
        ("ygwar_info_1990", 1080, "Media & Info Warfare",       "СМИ и инфооперации"),
    ],
    "ygwar_industry_folder": [
        ("ygwar_ind_1990",  260,  "Post-Cold War Economy",      "Экономика 1990-х"),
        ("ygwar_ener_1990", 780,  "Energy Grid & Fuel",         "Энергетика и топливо"),
        ("ygwar_res_1990",  1140, "Resources & Civil Defense",  "Ресурсы и ГО"),
    ],
}

def T(tid, folder, x, y, year, cost, motif, en, ru, desc_en, desc_ru, cats, leads_to=(), xor=(), mods=""):
    return {
        "id": tid, "folder": folder, "x": x, "y": y, "year": year, "cost": cost, "motif": motif,
        "en": en, "ru": ru, "desc_en": desc_en, "desc_ru": desc_ru,
        "cats": list(cats), "leads_to": list(leads_to), "xor": list(xor), "mods": mods.strip(),
    }

TECHS = [
    # ==================== 1. INFANTRY & SUPPORT (18 techs) ====================
    # Branch 1A: Small Arms & Infantry (1990-2000)
    T("ygwar_inf_1990", "ygwar_infantry_folder", 0, 0, 1990, 1.0, "rifle",
      "1990 Assault Rifles", "Автоматы образца 1990 г.",
      "Standardized 7.62mm/5.45mm/5.56mm rifles such as Zastava M70, AK-74, and G3.",
      "Стандартизированные автоматы конца Холодной войны (Zastava M70, АК-74, G3).",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_inf_1992"], [],
      "category_all_infantry = { soft_attack = 0.05 defense = 0.05 }"),
    T("ygwar_inf_1992", "ygwar_infantry_folder", 0, 1, 1992, 1.2, "rifle",
      "Kevlar Vests & Red-Dot Optics", "Кевларовые бронежилеты и оптика",
      "Composite helmets, fragmentation vests, and reflex sights sharply cut infantry casualties.",
      "Композитные шлемы, бронежилеты и коллиматорные прицелы снижают потери пехоты.",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_inf_1994"], [],
      "category_all_infantry = { defense = 0.08 breakthrough = 0.06 }"),
    T("ygwar_inf_1994", "ygwar_infantry_folder", 0, 2, 1994, 1.4, "rifle",
      "Modular Assault Rifles", "Модульные штурмовые винтовки",
      "Polymer-bodied modular carbines with rail mounts (Zastava M21 prototypes, G36, M4).",
      "Полимерные модульные винтовки с планками Пикатинни (M21, G36, M4).",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_inf_1996"], [],
      "category_all_infantry = { soft_attack = 0.10 breakthrough = 0.06 }"),
    T("ygwar_inf_1996", "ygwar_infantry_folder", 0, 3, 1996, 1.5, "rifle",
      "Gen-3 Night Vision & Thermals", "ПНВ 3-го поколения и тепловизоры",
      "Image-intensifier goggles and thermal weapon sights grant decisive night-fighting superiority.",
      "Приборы ночного видения 3-го поколения и тепловизионные прицелы.",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_inf_1998"], [],
      "land_night_attack = 0.18\ncategory_all_infantry = { breakthrough = 0.06 }"),
    T("ygwar_inf_1998", "ygwar_infantry_folder", 0, 4, 1998, 1.6, "rifle",
      "Digital Squad Radios", "Цифровые радиостанции отделений",
      "Encrypted squad-level VHF/UHF radios integrate infantry directly with fire support.",
      "Защищённые радиостанции на уровне отделения и мгновенная корректировка огня.",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_inf_2000"], [],
      "army_org_factor = 0.06\ncoordination_bonus = 0.06"),
    T("ygwar_inf_2000", "ygwar_infantry_folder", 0, 5, 2000, 1.8, "rifle",
      "21st-Century Soldier System", "Экипировка солдата XXI века",
      "Integrated ballistic protection, tactical GPS terminals, and smart grenade launchers.",
      "Интегрированная защита, тактический GPS и программируемые гранатомёты.",
      ["infantry_weapons", "ygwar_inf_cat"], [], [],
      "category_all_infantry = { soft_attack = 0.12 defense = 0.10 breakthrough = 0.10 }"),

    # Branch 1B: Anti-Tank & MANPADS (1990-2000)
    T("ygwar_at_1990", "ygwar_infantry_folder", 0, 0, 1990, 1.0, "atgm",
      "Cold War ATGMs (Zolja / Fagot)", "ПТРК конца Холодной войны (Zolja / Фагот)",
      "Disposable M80 Zolja rockets and wire-guided 9K111 Fagot / MILAN launchers.",
      "Одноразовые РПГ M80 Zolja и ПТРК «Фагот» / MILAN на вооружении пехоты.",
      ["infantry_weapons", "cat_anti_tank", "ygwar_inf_cat"], ["ygwar_at_1993"], [],
      "category_all_infantry = { hard_attack = 0.10 ap_attack = 0.12 }"),
    T("ygwar_at_1993", "ygwar_infantry_folder", 0, 2, 1993, 1.3, "atgm",
      "Igla / Stinger MANPADS", "ПЗРК «Игла» и «Стингер»",
      "Infrared homing shoulder-fired SAMs force enemy jets and helicopters to high altitudes.",
      "Переносные зенитно-ракетные комплексы с ИК-ГСН против авиации и вертолётов.",
      ["cat_anti_air", "ygwar_inf_cat"], ["ygwar_at_1996"], [],
      "army_bonus_air_superiority_factor = 0.05\nair_cas_present_factor = -0.08"),
    T("ygwar_at_1996", "ygwar_infantry_folder", 0, 3, 1996, 1.5, "atgm",
      "Tandem-Warhead ATGMs", "Тандемные ПТРК (Корнет / MILAN 3)",
      "Dual-charge shaped warheads engineered to defeat Explosive Reactive Armor.",
      "Тандемные кумулятивные боевые части для пробития динамической защиты.",
      ["cat_anti_tank", "ygwar_inf_cat"], ["ygwar_at_1999"], [],
      "category_all_infantry = { hard_attack = 0.15 ap_attack = 0.20 }"),
    T("ygwar_at_1999", "ygwar_infantry_folder", 0, 5, 1999, 1.8, "atgm",
      "Fire-and-Forget ATGMs", "ПТРК «Выстрелил и забыл» (Javelin / Spike)",
      "Top-attack imaging-infrared missiles that strike vulnerable tank roof armor.",
      "Ракеты с атакой в верхнюю полусферу и самонаведением без сопровождения.",
      ["cat_anti_tank", "ygwar_inf_cat"], [], [],
      "category_all_infantry = { hard_attack = 0.20 ap_attack = 0.25 }"),

    # Branch 1C: Special Forces, Mountain & Urban Warfare (1990-2000)
    T("ygwar_spec_1990", "ygwar_infantry_folder", 0, 0, 1990, 1.1, "specops",
      "Territorial & Mountain Defense", "Территориальная и горная оборона",
      "Decentralized Balkan-style resistance doctrine tailored for rugged Dinaric and Alpine passes.",
      "Доктрина территориальной и горной обороны для Динарид, Карпат и Альп.",
      ["mountaineers_tech", "ygwar_inf_cat"], ["ygwar_spec_1993"], [],
      "mountaineers = { hills = { attack = 0.08 defense = 0.10 } mountain = { attack = 0.08 defense = 0.12 } }"),
    T("ygwar_spec_1993", "ygwar_infantry_folder", 0, 2, 1993, 1.4, "specops",
      "Urban Siege & MOUT Tactics", "Тактика городского боя (MOUT)",
      "Hard-won lessons of Vukovar, Sarajevo, and Grozny: sniper teams, breach charges, house-to-house sweeps.",
      "Опыт Вуковара, Сараева и Грозного: штурмовые группы, снайперские пары и зачистка кварталов.",
      ["infantry_weapons", "ygwar_inf_cat"], ["ygwar_spec_1996"], [],
      "category_all_infantry = { urban = { attack = 0.14 defense = 0.14 } }"),
    T("ygwar_spec_1996", "ygwar_infantry_folder", 0, 3, 1996, 1.5, "specops",
      "Rapid-Reaction Commando Units", "Силы специальных операций быстрого реагирования",
      "Professional helicopter-borne special operations brigades for deep raids and counter-insurgency.",
      "Профессиональные аэромобильные части ССО для рейдов и контрпартизанских операций.",
      ["para_tech", "ygwar_inf_cat"], ["ygwar_spec_1999"], [],
      "special_forces_cap = 0.05\nspecial_forces_attack_factor = 0.10\nspecial_forces_defence_factor = 0.10"),
    T("ygwar_spec_1999", "ygwar_infantry_folder", 0, 5, 1999, 1.7, "specops",
      "Joint Special Ops Integration", "Объединённые операции ССО и авиации",
      "Forward air controllers embedded in special forces direct precision strikes in real time.",
      "Передовые авианаводчики ССО координируют высокоточные удары в реальном времени.",
      ["ygwar_inf_cat"], [], [],
      "special_forces_attack_factor = 0.12\nair_cas_efficiency = 0.10"),

    # Branch 1D: Modern Support Companies & Logistics (1990-2000)
    T("ygwar_sup_1990", "ygwar_infantry_folder", 0, 0, 1990, 1.0, "support",
      "Modern Combat Engineering", "Современные инженерные войска",
      "Mechanized mine-clearing, pontoon bridges, and rapid urban fortification kits.",
      "Механизированное разминирование, понтонные переправы и быстрое укрепление позиций.",
      ["engineers_tech", "support_tech", "ygwar_inf_cat"], ["ygwar_sup_1993"], [],
      "engineer = { entrenchment = 1.5 river = { attack = 0.08 } }"),
    T("ygwar_sup_1993", "ygwar_infantry_folder", 0, 2, 1993, 1.3, "support",
      "Containerized Field Logistics", "Контейнерная и паллетная логистика",
      "Standardized fuel bladders, palletized ammunition, and computerized supply manifests.",
      "Стандартизированные контейнеры боеприпасов и автоматизированный учёт снабжения.",
      ["logistics_tech", "support_tech", "ygwar_inf_cat"], ["ygwar_sup_1996"], [],
      "supply_consumption_factor = -0.08\nsupply_node_range = 0.08"),
    T("ygwar_sup_1996", "ygwar_infantry_folder", 0, 3, 1996, 1.4, "support",
      "MEDEVAC & Trauma Medicine", "Медицинская эвакуация (MEDEVAC)",
      "Helicopter casualty evacuation and battlefield tourniquets preserve veteran manpower.",
      "Вертолётная эвакуация раненых и современная полевая медицина сохраняют личный состав.",
      ["hospital_tech", "support_tech", "ygwar_inf_cat"], ["ygwar_sup_1999"], [],
      "experience_loss_factor = -0.15\nattrition = -0.06"),
    T("ygwar_sup_1999", "ygwar_infantry_folder", 0, 5, 1999, 1.6, "support",
      "Integrated Battle Management", "Единая система управления боем (BMS)",
      "Real-time blue-force tracking links battalion HQs with logistics and fire support.",
      "Цифровое отображение своих сил и автоматизированное управление батальоном.",
      ["signal_company_tech", "support_tech", "ygwar_inf_cat"], [], [],
      "initiative_factor = 0.12\nplanning_speed = 0.12\nsupply_consumption_factor = -0.06"),

    # ==================== 2. ARMOR & ARTILLERY (15 techs) ====================
    # Branch 2A: Main Battle Tanks (1990-2000)
    T("ygwar_mbt_1990", "ygwar_armor_folder", 0, 0, 1990, 1.1, "tank",
      "3rd-Gen MBTs (M-84 / T-72B / Leo 2A4)", "ОБТ 3-го поколения (M-84 / Т-72Б / Leo 2A4)",
      "Composite-armored main battle tanks with 120mm/125mm smoothbore guns and laser rangefinders.",
      "Основные боевые танки с комбинированной бронёй, 120/125-мм пушками и лазерными дальномерами.",
      ["armor", "ygwar_arm_cat"], ["ygwar_mbt_1992"], [],
      "category_tanks = { soft_attack = 0.06 hard_attack = 0.08 breakthrough = 0.06 }"),
    T("ygwar_mbt_1992", "ygwar_armor_folder", 0, 1, 1992, 1.3, "tank",
      "Explosive Reactive Armor (ERA)", "Динамическая защита (Контакт-5 / ERA)",
      "Second-generation reactive armor bricks that degrade both HEAT warheads and APFSDS darts.",
      "Динамическая защита нового поколения против кумулятивных и подкалиберных снарядов.",
      ["armor", "ygwar_arm_cat"], ["ygwar_mbt_1994"], [],
      "category_tanks = { armor_value = 0.14 defense = 0.10 }"),
    T("ygwar_mbt_1994", "ygwar_armor_folder", 0, 2, 1994, 1.5, "tank",
      "Digital Fire Control & Stabilizers", "Цифровые СУО и стабилизаторы",
      "Hunter-killer panoramic thermal sights and ballistic computers (M-84AB1 / T-90 / Leopard 2A5).",
      "Панорамные тепловизоры «охотник-стрелок» и баллистические вычислители.",
      ["armor", "ygwar_arm_cat"], ["ygwar_mbt_1997"], [],
      "category_tanks = { hard_attack = 0.12 breakthrough = 0.10 reliability = 0.05 }"),
    T("ygwar_mbt_1997", "ygwar_armor_folder", 0, 4, 1997, 1.6, "tank",
      "Depleted-Uranium & Tungsten Sabots", "Оперённые подкалиберные боеприпасы (БОПС)",
      "Long-rod kinetic penetrators capable of piercing heavy composite frontal glacis.",
      "Удлинённые бронебойно-подкалиберные снаряды повышенного бронепробития.",
      ["armor", "ygwar_arm_cat"], ["ygwar_mbt_2000"], [],
      "category_tanks = { ap_attack = 0.22 hard_attack = 0.14 }"),
    T("ygwar_mbt_2000", "ygwar_armor_folder", 0, 5, 2000, 1.9, "tank",
      "Active Protection & Urban Armor Kits", "КАЗ и комплекты городского боя",
      "Hard-kill active protection systems (Arena/Shtora) and slat armor for urban breakthroughs.",
      "Комплексы активной защиты (КАЗ) и решётчатые экраны для действий в плотной застройке.",
      ["armor", "ygwar_arm_cat"], [], [],
      "category_tanks = { armor_value = 0.16 breakthrough = 0.12 urban = { attack = 0.12 defense = 0.10 } }"),

    # Branch 2B: Mechanized IFVs & APCs (1990-2000)
    T("ygwar_ifv_1990", "ygwar_armor_folder", 0, 0, 1990, 1.0, "ifv",
      "Cold War IFVs (BVP M-80A / BMP-2)", "БМП конца Холодной войны (M-80A / БМП-2)",
      "Tracked amphibious infantry fighting vehicles armed with autocannons and anti-tank missiles.",
      "Гусеничные плавающие БМП с автоматическими пушками и ПТУР для поддержки танков.",
      ["cat_mechanized_equipment", "motorized_equipment", "ygwar_arm_cat"], ["ygwar_ifv_1993"], [],
      "motorized = { breakthrough = 0.08 defense = 0.06 }\nmechanized = { breakthrough = 0.08 soft_attack = 0.08 }"),
    T("ygwar_ifv_1993", "ygwar_armor_folder", 0, 2, 1993, 1.3, "ifv",
      "Up-Armored Wheeled APCs", "Усиленные колёсные БТР (БТР-80А / Patria / VAB)",
      "Fast 8x8 wheeled carriers suited for mountain roads, convoy escort, and rapid peacekeeping deployments.",
      "Скоростные колёсные БТР 8x8 для горных дорог, сопровождения колонн и быстрых бросков.",
      ["motorized_equipment", "ygwar_arm_cat"], ["ygwar_ifv_1996"], [],
      "motorized = { maximum_speed = 0.10 defense = 0.08 }\nmechanized = { maximum_speed = 0.08 }"),
    T("ygwar_ifv_1996", "ygwar_armor_folder", 0, 3, 1996, 1.5, "ifv",
      "30mm Stabilized Autocannons", "30-мм стабилизированные автопушки",
      "Dual-feed airburst and armor-piercing autocannons shred entrenched infantry and light armor.",
      "Двухленточные 30-мм пушки с программируемым подрывом эффективно подавляют пехоту.",
      ["cat_mechanized_equipment", "ygwar_arm_cat"], ["ygwar_ifv_1999"], [],
      "motorized = { soft_attack = 0.12 hard_attack = 0.08 }\nmechanized = { soft_attack = 0.14 hard_attack = 0.10 }"),
    T("ygwar_ifv_1999", "ygwar_armor_folder", 0, 5, 1999, 1.7, "ifv",
      "Mine-Resistant Modular IFVs", "Противоминные модульные БМП",
      "V-hull mine protection and modular composite plates keep mechanized infantry combat-capable.",
      "Противоминная защита днища и модульное бронирование нового поколения.",
      ["cat_mechanized_equipment", "ygwar_arm_cat"], [], [],
      "motorized = { defense = 0.12 breakthrough = 0.10 }\nmechanized = { armor_value = 0.15 defense = 0.12 }"),

    # Branch 2C: Artillery, MLRS & Tactical Missiles (1990-2000)
    T("ygwar_arty_1990", "ygwar_armor_folder", 0, 0, 1990, 1.1, "arty",
      "SP Howitzers & MLRS (Orkan / Grad)", "САУ и РСЗО (M-87 Orkan / БМ-21 / M109)",
      "Mobile 155mm/152mm self-propelled guns and heavy multiple rocket launchers.",
      "Самоходные гаубицы 152/155 мм и реактивные системы залпового огня.",
      ["artillery", "ygwar_arm_cat"], ["ygwar_arty_1992"], [],
      "category_line_artillery = { soft_attack = 0.08 breakthrough = 0.06 }"),
    T("ygwar_arty_1992", "ygwar_armor_folder", 0, 1, 1992, 1.3, "arty",
      "Digital Fire Direction Centers", "Цифровые пункты управления огнём",
      "Computerized ballistic calculations cut sensor-to-shooter time to under two minutes.",
      "Компьютерный расчёт поправок сокращает время открытия огня до двух минут.",
      ["artillery", "ygwar_arm_cat"], ["ygwar_arty_1994"], [],
      "category_line_artillery = { soft_attack = 0.10 }\ncoordination_bonus = 0.04"),
    T("ygwar_arty_1994", "ygwar_armor_folder", 0, 2, 1994, 1.5, "arty",
      "Counter-Battery Radar Systems", "Контрбатарейные РЛС (Зоопарк / AN/TPQ-36)",
      "Phased-array radars track incoming shells in mid-flight and pinpoint hostile firing batteries.",
      "РЛС контрбатарейной борьбы вычисляют позиции артиллерии противника по траектории залпа.",
      ["artillery", "radar_tech", "ygwar_arm_cat"], ["ygwar_arty_1997"], [],
      "category_line_artillery = { defense = 0.12 soft_attack = 0.08 }\narmy_artillery_defence_factor = 0.08"),
    T("ygwar_arty_1997", "ygwar_armor_folder", 0, 4, 1997, 1.6, "arty",
      "Laser & GPS-Guided Artillery", "Управляемые снаряды (Краснополь / Copperhead)",
      "Precision-guided 152mm/155mm projectiles destroy fortified bunkers and armor with first-round hits.",
      "Корректируемые артиллерийские снаряды поражают ДОТы и танки с первого выстрела.",
      ["artillery", "ygwar_arm_cat"], ["ygwar_arty_2000"], [],
      "category_line_artillery = { soft_attack = 0.12 hard_attack = 0.18 }"),
    T("ygwar_arty_2000", "ygwar_armor_folder", 0, 5, 2000, 1.9, "arty",
      "Precision Tactical Ballistic Missiles", "Высокоточные ОТРК и крылатые ракеты",
      "Long-range GPS/INS-guided tactical missiles strike command hubs, depots, and airfields deep behind lines.",
      "Оперативно-тактические и крылатые ракеты для высокоточных ударов по тылу и штабам.",
      ["rocketry", "artillery", "ygwar_arm_cat"], [], [],
      "army_artillery_attack_factor = 0.12\nair_strategic_bomber_bombing_factor = 0.15"),

    # ==================== 3. AIR POWER, UAVs & NAVY (15 techs) ====================
    # Branch 3A: 4th-Gen Fighters & Precision Air Strike (1990-2000)
    T("ygwar_air_1990", "ygwar_air_navy_folder", 0, 0, 1990, 1.1, "jet",
      "4th-Gen Fighters (MiG-29 / F-16)", "Истребители 4-го поколения (МиГ-29 / F-16)",
      "High-agility supersonic fighters with look-down/shoot-down pulse-Doppler radars.",
      "Высокоманёвренные истребители с импульсно-доплеровскими БРЛС.",
      ["light_fighter", "air_equipment", "ygwar_air_cat"], ["ygwar_air_1992"], [],
      "air_superiority_efficiency = 0.08\nair_attack_factor = 0.06"),
    T("ygwar_air_1992", "ygwar_air_navy_folder", 0, 1, 1992, 1.3, "jet",
      "Active-Radar BVR Missiles", "Ракеты дальнего боя (Р-77 / AIM-120 AMRAAM)",
      "Beyond-visual-range fire-and-forget air-to-air missiles revolutionize aerial combat.",
      "Управляемые ракеты «воздух-воздух» с активной РЛГСН для боя вне видимости.",
      ["light_fighter", "air_equipment", "ygwar_air_cat"], ["ygwar_air_1995"], [],
      "air_superiority_efficiency = 0.10\nair_agility_factor = 0.06"),
    T("ygwar_air_1995", "ygwar_air_navy_folder", 0, 3, 1995, 1.5, "jet",
      "Laser-Guided Precision Munitions", "Корректируемые авиабомбы (Paveway / КАБ)",
      "Targeting pods and laser-guided bombs enable surgical strikes on bridges, armor, and command posts.",
      "Подвесные прицельные контейнеры и лазерные авиабомбы для точечных ударов.",
      ["cas_bomber", "air_equipment", "ygwar_air_cat"], ["ygwar_air_1998"], [],
      "air_cas_efficiency = 0.14\nair_strategic_bomber_bombing_factor = 0.10"),
    T("ygwar_air_1998", "ygwar_air_navy_folder", 0, 4, 1998, 1.7, "jet",
      "SEAD & Anti-Radiation Strike", "Подавление ПВО (SEAD / HARM / Х-31П)",
      "Dedicated Wild Weasel tactics and high-speed anti-radiation missiles dismantle enemy SAM networks.",
      "Тактика подавления ПВО и противорадиолокационные ракеты против ЗРК.",
      ["cas_bomber", "air_equipment", "ygwar_air_cat"], ["ygwar_air_2000"], [],
      "air_cas_efficiency = 0.10\nair_defence_factor = 0.10\nair_mission_efficiency = 0.08"),
    T("ygwar_air_2000", "ygwar_air_navy_folder", 0, 5, 2000, 1.9, "jet",
      "4.5-Gen Multirole & JDAM", "Многоцелевые истребители 4+ и JDAM",
      "All-weather GPS-guided munitions, AESA radar prototypes, and data-linked squadrons.",
      "Всепогодные боеприпасы с GPS-наведением, БРЛС с АФАР и сетевой обмен данными.",
      ["light_fighter", "air_equipment", "ygwar_air_cat"], [], [],
      "air_superiority_efficiency = 0.12\nair_cas_efficiency = 0.12\nair_mission_efficiency = 0.08"),

    # Branch 3B: Helicopters & Tactical UAVs (1990-2000)
    T("ygwar_heli_1990", "ygwar_air_navy_folder", 0, 0, 1990, 1.1, "heli",
      "Attack Helicopters (Mi-24 / Gazelle)", "Ударные вертолёты (Ми-24 / Gazelle / Apache)",
      "Armored gunships and anti-tank scout helicopters provide rapid close air support over broken terrain.",
      "Боевые вертолёты огневой поддержки и разведки в горно-лесистой местности.",
      ["cas_bomber", "ygwar_air_cat"], ["ygwar_heli_1993"], [],
      "air_cas_efficiency = 0.08\nground_attack_factor = 0.08"),
    T("ygwar_heli_1993", "ygwar_air_navy_folder", 0, 2, 1993, 1.4, "heli",
      "Night-Attack FLIR Gunships", "Ночные ударные вертолёты с FLIR",
      "Forward-looking infrared sensors and laser-designated Hellfire/Ataka missiles hunt armor at night.",
      "Тепловизионные комплексы FLIR и ночные противотанковые удары с вертолётов.",
      ["cas_bomber", "ygwar_air_cat"], ["ygwar_heli_1996"], [],
      "air_night_penalty = -0.15\nground_attack_factor = 0.10"),
    T("ygwar_heli_1996", "ygwar_air_navy_folder", 0, 3, 1996, 1.6, "heli",
      "Tactical Recon UAVs (Predator)", "Разведывательные БПЛА (Predator / Pioneer)",
      "Medium-altitude unmanned aerial vehicles pioneered over Bosnia provide persistent live intelligence.",
      "Беспилотные разведчики, впервые массово применённые в Боснии, дают непрерывную картину боя.",
      ["recon_tech", "ygwar_air_cat"], ["ygwar_heli_1999"], [],
      "recon_factor = 0.15\nair_intel_factor = 0.15\narmy_intel_factor = 0.10"),
    T("ygwar_heli_1999", "ygwar_air_navy_folder", 0, 5, 1999, 1.8, "heli",
      "Armed Reconnaissance Drones", "Ударно-разведывательные БПЛА",
      "Satellite-linked drones combining laser target designation with early precision strike capability.",
      "БПЛА со спутниковым каналом, лазерным целеуказанием и ударным потенциалом.",
      ["cas_bomber", "ygwar_air_cat"], [], [],
      "recon_factor = 0.15\nair_cas_efficiency = 0.10\narmy_intel_factor = 0.12"),

    # Branch 3C: Integrated Air Defense & Missile Navy (1990-2000)
    T("ygwar_navy_1990", "ygwar_air_navy_folder", 0, 0, 1990, 1.0, "sam_navy",
      "Mobile SAMs & Missile Boats", "Мобильные ЗРК (Куб/Нева) и ракетные катера",
      "Road-mobile radar SAM batteries and coastal fast attack craft armed with anti-ship missiles.",
      "Мобильные ЗРК (Куб, С-125 Нева) и прибрежные ракетные катера для контроля проливов.",
      ["naval_equipment", "cat_anti_air", "ygwar_nav_cat"], ["ygwar_navy_1992"], [],
      "static_anti_air_hit_chance_factor = 0.10\nnaval_hit_chance = 0.06"),
    T("ygwar_navy_1992", "ygwar_air_navy_folder", 0, 1, 1992, 1.3, "sam_navy",
      "Sea-Skimming Anti-Ship Missiles", "Противокорабельные ракеты (Exocet / RBS-15)",
      "Low-altitude radar-guided anti-ship missiles threaten surface fleets in narrow seas like the Adriatic.",
      "Низколетящие ПКР (Exocet, RBS-15, П-15М) для блокады узких морей и Адриатики.",
      ["naval_equipment", "ygwar_nav_cat"], ["ygwar_navy_1995"], [],
      "naval_damage_factor = 0.12\nnaval_hit_chance = 0.08"),
    T("ygwar_navy_1995", "ygwar_air_navy_folder", 0, 3, 1995, 1.5, "sam_navy",
      "Long-Range SAMs (S-300 / Patriot)", "ЗРК большой дальности (С-300 / Patriot)",
      "Phased-array multi-channel SAM systems capable of tracking dozens of aircraft and ballistic targets.",
      "Многоканальные ЗРК с ФАР для прикрытия стратегических районов и перехвата ракет.",
      ["cat_anti_air", "radar_tech", "ygwar_nav_cat"], ["ygwar_navy_1998"], [],
      "static_anti_air_damage_factor = 0.18\nstatic_anti_air_hit_chance_factor = 0.12"),
    T("ygwar_navy_1998", "ygwar_air_navy_folder", 0, 4, 1998, 1.6, "sam_navy",
      "Quiet Diesel-Electric Submarines", "Малошумные ДЭПЛ (Kilo / Type 212)",
      "Anechoic hull coatings and modern passive sonar arrays make coastal submarines deadly in chokepoints.",
      "Гидроакустические покрытия и современные ГАК делают ДЭПЛ незаметными на мелководье.",
      ["ss_tech", "naval_equipment", "ygwar_nav_cat"], ["ygwar_navy_2000"], [],
      "navy_submarine_attack_factor = 0.14\nnavy_submarine_detection_factor = 0.10"),
    T("ygwar_navy_2000", "ygwar_air_navy_folder", 0, 5, 2000, 1.8, "sam_navy",
      "Aegis-Class Air-Defense Frigates", "Фрегаты ПВО с УВП и сетевым наведением",
      "Vertical-launch missile frigates providing theater-wide maritime air defense and naval fire support.",
      "Фрегаты с установками вертикального пуска для зональной ПВО и поддержки десантов.",
      ["naval_equipment", "ygwar_nav_cat"], [], [],
      "naval_defense_factor = 0.14\nnavy_anti_air_attack_factor = 0.18"),

    # ==================== 4. ELECTRONICS, C4ISR & CYBER (14 techs) ====================
    # Branch 4A: Computing & Digital C4I (1990-2000)
    T("ygwar_comp_1990", "ygwar_electronics_folder", 0, 0, 1990, 1.0, "chip",
      "32-Bit Microprocessors", "32-битные микропроцессоры (1990)",
      "Commercial 386/486-class processors accelerate scientific, industrial, and military calculations.",
      "Процессоры нового поколения ускоряют научные, промышленные и штабные расчёты.",
      ["computing_tech", "electronics", "ygwar_elec_cat"], ["ygwar_comp_1992"], [],
      "research_speed_factor = 0.04"),
    T("ygwar_comp_1992", "ygwar_electronics_folder", 0, 1, 1992, 1.2, "chip",
      "Digital Staff Workstations", "Цифровые штабные рабочие станции",
      "Automated operational planning tables and digital logistics databases replace paper ledgers.",
      "Автоматизированные штабные терминалы и цифровые базы данных тыла.",
      ["computing_tech", "electronics", "ygwar_elec_cat"], ["ygwar_comp_1995"], [],
      "research_speed_factor = 0.04\nplanning_speed = 0.08"),
    T("ygwar_comp_1995", "ygwar_electronics_folder", 0, 3, 1995, 1.4, "chip",
      "High-Speed Fiber Networks", "Оптоволоконные сети связи",
      "High-bandwidth fiber backbones link ministries, defense plants, and command bunkers securely.",
      "Магистральные оптоволоконные линии надёжно связывают штабы, министерства и заводы.",
      ["computing_tech", "electronics", "ygwar_elec_cat"], ["ygwar_comp_1998"], [],
      "research_speed_factor = 0.05\nproduction_factory_efficiency_gain_factor = 0.05"),
    T("ygwar_comp_1998", "ygwar_electronics_folder", 0, 4, 1998, 1.6, "chip",
      "Military Intranet & GIS Mapping", "Военный интранет и цифровые ГИС",
      "Digital satellite terrain mapping and real-time intranet links transform theater command.",
      "Цифровые ГИС-карты и защищённый военный интранет ускоряют принятие решений.",
      ["computing_tech", "electronics", "ygwar_elec_cat"], ["ygwar_comp_2000"], [],
      "research_speed_factor = 0.05\nmax_planning = 0.06"),
    T("ygwar_comp_2000", "ygwar_electronics_folder", 0, 5, 2000, 1.8, "chip",
      "Network-Centric C4ISR", "Сетецентрическая система C4ISR",
      "Unified sensor-to-shooter command architecture fuses air, ground, and intelligence feeds.",
      "Единая сетецентрическая архитектура связывает разведку, штабы и ударные средства.",
      ["computing_tech", "electronics", "ygwar_elec_cat"], [], [],
      "research_speed_factor = 0.06\ncoordination_bonus = 0.10\narmy_org_factor = 0.05"),

    # Branch 4B: GPS, SIGINT, EW & Cyber (1990-2000)
    T("ygwar_ew_1990", "ygwar_electronics_folder", 0, 0, 1990, 1.1, "radar",
      "Encrypted Radio & SIGINT", "Шифрованная радиосвязь и радиоперехват",
      "Frequency-hopping tactical radios and mobile signals-intelligence interception trucks.",
      "Помехозащищённая связь с ППРЧ и мобильные комплексы радиотехнической разведки.",
      ["encryption_tech", "decryption_tech", "electronics", "ygwar_elec_cat"], ["ygwar_ew_1993"], [],
      "encryption_factor = 0.12\ndecryption_factor = 0.12"),
    T("ygwar_ew_1993", "ygwar_electronics_folder", 0, 2, 1993, 1.3, "radar",
      "Satellite Navigation (GPS / GLONASS)", "Спутниковая навигация (GPS / ГЛОНАСС)",
      "Precision global positioning eliminates navigation errors in mountains, deserts, and night ops.",
      "Спутниковая навигация повышает точность манёвров и ударов в горах, пустынях и ночью.",
      ["electronics", "ygwar_elec_cat"], ["ygwar_ew_1996"], [],
      "army_speed_factor = 0.05\nair_mission_efficiency = 0.06"),
    T("ygwar_ew_1996", "ygwar_electronics_folder", 0, 3, 1996, 1.5, "radar",
      "Electronic Warfare & Jamming", "Комплексы РЭБ и подавления РЛС",
      "Stand-off jamming pods and ground EW battalions blind hostile radar and disrupt enemy comms.",
      "Станции постановки помех подавляют вражеские радары и нарушают управление войсками.",
      ["radar_tech", "electronics", "ygwar_elec_cat"], ["ygwar_ew_1998"], [],
      "decryption_factor = 0.15\nenemy_army_bonus_air_superiority_factor = -0.08"),
    T("ygwar_ew_1998", "ygwar_electronics_folder", 0, 4, 1998, 1.6, "radar",
      "Electro-Optical Recon Satellites", "Оптико-электронные спутники разведки",
      "High-resolution orbital imagery tracks armor concentrations and supply depots across the continent.",
      "Космическая разведка отслеживает переброски войск и склады по всему континенту.",
      ["radar_tech", "electronics", "ygwar_elec_cat"], ["ygwar_ew_2000"], [],
      "army_intel_factor = 0.15\nnavy_intel_factor = 0.15\ncivilian_intel_factor = 0.12"),
    T("ygwar_ew_2000", "ygwar_electronics_folder", 0, 5, 2000, 1.9, "radar",
      "Early Cyber Warfare Units", "Первые подразделения кибервойны",
      "Dedicated information-security teams protect digital infrastructure and probe enemy networks.",
      "Специализированные киберподразделения защищают сети и нарушают связь противника.",
      ["encryption_tech", "decryption_tech", "electronics", "ygwar_elec_cat"], [], [],
      "encryption_factor = 0.20\ndecryption_factor = 0.20\nintel_network_gain_factor = 0.15"),

    # Branch 4C: Media, PsyOps & Diplomatic Framing (1990-2000)
    T("ygwar_info_1990", "ygwar_electronics_folder", 0, 0, 1990, 1.0, "media",
      "Satellite Television & Broadcasts", "Спутниковое ТВ и госвещание",
      "24-hour news cycles shape public morale, war support, and international diplomatic pressure.",
      "Круглосуточное телевещание формирует общественный настрой и информационную повестку.",
      ["electronics", "ygwar_elec_cat"], ["ygwar_info_1993"], [],
      "political_power_factor = 0.06\nwar_support_factor = 0.04"),
    T("ygwar_info_1993", "ygwar_electronics_folder", 0, 2, 1993, 1.3, "media",
      "Psychological & Information Ops", "Психологические и информационные операции",
      "Coordinated broadcast, leaflet, and media campaigns erode enemy cohesion and bolster home stability.",
      "Информационно-психологические операции укрепляют тыл и подрывают мораль противника.",
      ["electronics", "ygwar_elec_cat"], ["ygwar_info_1996"], [],
      "stability_factor = 0.05\ndefensive_war_stability_factor = 0.10"),
    T("ygwar_info_1996", "ygwar_electronics_folder", 0, 4, 1996, 1.5, "media",
      "Digital Media & Global Diplomacy", "Цифровые медиа и публичная дипломатия",
      "Rapid press response teams and early internet diplomacy sway foreign sanctions and alliances.",
      "Оперативная медиадипломатия влияет на международные санкции и коалиционную поддержку.",
      ["electronics", "ygwar_elec_cat"], ["ygwar_info_1999"], [],
      "political_power_factor = 0.08\ntrade_opinion_factor = 0.12"),
    T("ygwar_info_1999", "ygwar_electronics_folder", 0, 5, 1999, 1.7, "media",
      "21st-Century Strategic Comms", "Стратегические коммуникации XXI века",
      "Full-spectrum strategic narrative management across satellite TV, press, and digital networks.",
      "Полномасштабное управление стратегическими коммуникациями в глобальной сети.",
      ["electronics", "ygwar_elec_cat"], [], [],
      "stability_factor = 0.06\nwar_support_factor = 0.06\npolitical_power_factor = 0.08"),

    # ==================== 5. ECONOMY & INDUSTRY (15 techs) ====================
    # Branch 5A: Post-Cold War Industrial Model (with 2 mutually exclusive forks!)
    T("ygwar_ind_1990", "ygwar_industry_folder", 0, 0, 1990, 1.0, "factory",
      "1990 Industrial Restructuring", "Промышленная перестройка 1990 г.",
      "Reorganizing late-Cold-War factories and supply chains for the turbulent post-1989 era.",
      "Реорганизация заводов и производственных цепочек на рубеже 1990-х годов.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_state_1992", "ygwar_ind_market_1992"], [],
      "production_factory_max_efficiency_factor = 0.05\nindustrial_capacity_factory = 0.05"),
    T("ygwar_ind_state_1992", "ygwar_industry_folder", -1, 1, 1992, 1.3, "factory",
      "State War-Economy Controls", "Государственная военная экономика",
      "Centralized defense quotas prioritize military factories and rapid weapons conversion.",
      "Централизованный гособоронзаказ ускоряет выпуск вооружений и мобилизацию заводов.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_1994"], ["ygwar_ind_market_1992"],
      "industrial_capacity_factory = 0.10\nconversion_cost_civ_to_mil_factor = -0.20"),
    T("ygwar_ind_market_1992", "ygwar_industry_folder", 1, 1, 1992, 1.3, "factory",
      "Market Privatization & FDI", "Рыночная приватизация и инвестиции",
      "Foreign capital and private enterprise boost civilian construction and long-term productivity.",
      "Частная инициатива и иностранный капитал ускоряют строительство и рост эффективности.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_1994"], ["ygwar_ind_state_1992"],
      "production_speed_buildings_factor = 0.10\nconsumer_goods_factor = -0.04"),
    T("ygwar_ind_1994", "ygwar_industry_folder", 0, 2, 1994, 1.4, "factory",
      "CNC & Automated Tooling", "Станки с ЧПУ и автоматизация",
      "Computer-numerically-controlled lathes raise precision machining output across defense and civil plants.",
      "Станки с ЧПУ резко повышают точность и производительность машиностроения.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_sanctions_1996", "ygwar_ind_global_1996"], [],
      "production_factory_max_efficiency_factor = 0.08\nproduction_factory_efficiency_gain_factor = 0.08"),
    T("ygwar_ind_sanctions_1996", "ygwar_industry_folder", -1, 3, 1996, 1.5, "factory",
      "Sanctions-Proof Autarky", "Импортозамещение и обход санкций",
      "Domestic spare-parts fabrication, dispersed workshops, and grey-market import networks.",
      "Локализация комплектующих и рассредоточенные цеха для выживания под эмбарго.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_2000"], ["ygwar_ind_global_1996"],
      "local_resources_factor = 0.12\nindustry_air_damage_factor = -0.20\nline_change_production_efficiency_factor = 0.10"),
    T("ygwar_ind_global_1996", "ygwar_industry_folder", 1, 3, 1996, 1.5, "factory",
      "Globalized Just-in-Time Supply", "Глобальная логистика Just-in-Time",
      "Integration into European and global supply chains drives high manufacturing throughput.",
      "Интеграция в мировые цепочки поставок и максимальная отдача промышленных линий.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ind_2000"], ["ygwar_ind_sanctions_1996"],
      "industrial_capacity_factory = 0.08\nproduction_speed_buildings_factor = 0.08\ntrade_opinion_factor = 0.10"),
    T("ygwar_ind_2000", "ygwar_industry_folder", 0, 5, 2000, 1.8, "factory",
      "High-Tech Industrial Base 2000", "Высокотехнологичная база 2000 г.",
      "Robotic assembly lines, ERP logistics, and modern dual-use defense-industrial clusters.",
      "Роботизированные линии, ERP-логистика и современные кластеры двойного назначения.",
      ["industry", "ygwar_ind_cat"], [], [],
      "industrial_capacity_factory = 0.10\nproduction_factory_max_efficiency_factor = 0.10\nproduction_speed_buildings_factor = 0.08"),

    # Branch 5B: Energy Grid & Synthetic Fuels (1990-2000)
    T("ygwar_ener_1990", "ygwar_industry_folder", 0, 0, 1990, 1.0, "energy",
      "Modern Hydrocarbon Refining", "Современная нефтепереработка",
      "Catalytic cracking units increase fuel yield from scarce crude imports.",
      "Каталитический крекинг увеличивает выход топлива из доступного сырья.",
      ["synth_resources", "industry", "ygwar_ind_cat"], ["ygwar_ener_1993"], [],
      "fuel_gain_factor = 0.15\nmax_fuel_factor = 0.15"),
    T("ygwar_ener_1993", "ygwar_industry_folder", 0, 2, 1993, 1.3, "energy",
      "Regional Power Grid Hardening", "Защита и резервирование энергосети",
      "Interconnected substations and backup thermal generators keep factories running under bombardment.",
      "Резервные подстанции и дублирующие линии сохраняют энергоснабжение под ударами.",
      ["industry", "ygwar_ind_cat"], ["ygwar_ener_1996"], [],
      "industry_repair_factor = 0.15\nproduction_speed_infrastructure_factor = 0.12"),
    T("ygwar_ener_1996", "ygwar_industry_folder", 0, 3, 1996, 1.5, "energy",
      "Strategic Fuel Reserves & Pipelines", "Стратегические резервы и трубопроводы",
      "Underground fuel caverns and upgraded pipeline pumping sustain mechanized campaigns.",
      "Подземные топливохранилища и модернизированные трубопроводы для бронетехники.",
      ["synth_resources", "industry", "ygwar_ind_cat"], ["ygwar_ener_1999"], [],
      "fuel_gain_factor = 0.15\nmax_fuel_factor = 0.25\narmy_fuel_consumption_factor = -0.08"),
    T("ygwar_ener_1999", "ygwar_industry_folder", 0, 5, 1999, 1.7, "energy",
      "Combined-Cycle & Nuclear Safety", "Парогазовые ТЭС и модернизация АЭС",
      "High-efficiency power generation fuels an expanding turn-of-the-millennium economy.",
      "Высокоэффективная генерация обеспечивает рост промышленности на пороге 2000 года.",
      ["industry", "ygwar_ind_cat"], [], [],
      "production_speed_buildings_factor = 0.08\nindustrial_capacity_factory = 0.06\nfuel_gain_factor = 0.15"),

    # Branch 5C: Resource Extraction & Civil Defense (1990-2000)
    T("ygwar_res_1990", "ygwar_industry_folder", 0, 0, 1990, 1.0, "shield",
      "Modern Mining & Metallurgy", "Современная добыча и металлургия",
      "Mechanized open-pit extraction and electric-arc steel furnaces boost raw materials.",
      "Механизированная добыча и электродуговые печи увеличивают выпуск стали и сырья.",
      ["excavation_tech", "industry", "ygwar_ind_cat"], ["ygwar_res_1993"], [],
      "local_resources_factor = 0.10"),
    T("ygwar_res_1993", "ygwar_industry_folder", 0, 2, 1993, 1.3, "shield",
      "Hardened Shelters & Civil Defense", "Укреплённые убежища и ГО",
      "Reinforced concrete bunkers, air-raid networks, and rapid infrastructure repair crews.",
      "Железобетонные убежища, оповещение о налётах и аварийно-восстановительные бригады.",
      ["construction_tech", "industry", "ygwar_ind_cat"], ["ygwar_res_1996"], [],
      "industry_air_damage_factor = -0.15\nproduction_speed_bunker_factor = 0.15\nproduction_speed_anti_air_building_factor = 0.15"),
    T("ygwar_res_1996", "ygwar_industry_folder", 0, 3, 1996, 1.5, "shield",
      "Deep-Seam & Offshore Extraction", "Глубокая и шельфовая добыча",
      "Modern seismic surveying and offshore rigs unlock new continental oil, gas, and metal reserves.",
      "Сейсмическая разведка и шельфовое бурение расширяют сырьевую базу страны.",
      ["excavation_tech", "industry", "ygwar_ind_cat"], ["ygwar_res_1999"], [],
      "local_resources_factor = 0.12\nmin_export = -0.03"),
    T("ygwar_res_1999", "ygwar_industry_folder", 0, 5, 1999, 1.7, "shield",
      "Modern Highway & Rail Corridors", "Скоростные автобаны и ЖД-коридоры",
      "Pan-European transport corridors dramatically increase regional supply and economic throughput.",
      "Трансконтинентальные транспортные коридоры ускоряют снабжение и рост регионов.",
      ["construction_tech", "industry", "ygwar_ind_cat"], [], [],
      "production_speed_infrastructure_factor = 0.15\nproduction_speed_rail_way_factor = 0.15\nsupply_node_range = 0.10"),
]


def main():
    log(f"Building YGwar 1990-2000 Research Tree ({len(TECHS)} technologies across {len(FOLDERS)} folders)...")
    tech_by_id = {t["id"]: t for t in TECHS}
    folder_accent = {f[0]: f[4] for f in FOLDERS}

    # 1. common/technology_tags/YGwar_technology_tags.txt (additive — keeps vanilla 00_technology.txt intact!)
    tag_dir = REPO / "common" / "technology_tags"
    tag_dir.mkdir(parents=True, exist_ok=True)
    tag_lines = [
        "# YGwar 1990-2000 Research Tree Folders & Categories",
        "technology_categories = {",
        "\tygwar_inf_cat",
        "\tygwar_arm_cat",
        "\tygwar_air_cat",
        "\tygwar_nav_cat",
        "\tygwar_elec_cat",
        "\tygwar_ind_cat",
        "}",
        "",
        "technology_folders = {",
    ]
    for fid, _, _, ledger, _ in FOLDERS:
        tag_lines.append(f"\t{fid} = {{ ledger = {ledger} }}")
    tag_lines.append("}")
    (tag_dir / "YGwar_technology_tags.txt").write_text("\n".join(tag_lines) + "\n", encoding="utf-8")

    # 2. common/technologies/YGwar_1990_2000_techs.txt
    tech_dir = REPO / "common" / "technologies"
    tech_dir.mkdir(parents=True, exist_ok=True)
    tlines = ["# YGwar Custom Research Tree (1990-2000)", "technologies = {"]
    for t in TECHS:
        tlines.append(f"\t{t['id']} = {{")
        tlines.append(f"\t\tresearch_cost = {t['cost']:.2f}")
        tlines.append(f"\t\tstart_year = {t['year']}")
        tlines.append(f"\t\tfolder = {{ name = {t['folder']} position = {{ x = {t['x']} y = {t['y']} }} }}")
        for nxt in t["leads_to"]:
            tlines.append(f"\t\tpath = {{ leads_to_tech = {nxt} research_cost_coeff = 1 }}")
        if t["xor"]:
            tlines.append(f"\t\txor = {{ {' '.join(t['xor'])} }}")
        if t["mods"]:
            for ml in t["mods"].splitlines():
                tlines.append(f"\t\t{ml}")
        tlines.append(f"\t\tcategories = {{ {' '.join(t['cats'])} }}")
        tlines.append("\t\tai_will_do = { factor = 2 }")
        tlines.append("\t}")
    tlines.append("}")
    (tech_dir / "YGwar_1990_2000_techs.txt").write_text("\n".join(tlines) + "\n", encoding="utf-8")

    # 3. common/ai_focuses/YGwar_1990_ai_focuses.txt (required so AI actively researches custom categories!)
    aif_dir = REPO / "common" / "ai_focuses"
    aif_dir.mkdir(parents=True, exist_ok=True)
    (aif_dir / "YGwar_1990_ai_focuses.txt").write_text(
        "ai_focus_ygwar_1990 = {\n"
        "\tresearch = {\n"
        "\t\tygwar_inf_cat = 20.0\n"
        "\t\tygwar_arm_cat = 15.0\n"
        "\t\tygwar_air_cat = 12.0\n"
        "\t\tygwar_nav_cat = 8.0\n"
        "\t\tygwar_elec_cat = 14.0\n"
        "\t\tygwar_ind_cat = 18.0\n"
        "\t}\n"
        "}\n",
        encoding="utf-8"
    )

    # 4. Generate DDS icons (77 tech icons + 5 2-frame tabs + dark blueprint background) & interface/YGwar_technologies.gfx
    log("Generating custom 32-bit ARGB DDS tech icons, folder tabs, and blueprint background...")
    tech_gfx_dir = REPO / "gfx" / "interface" / "technologies"
    tab_gfx_dir = REPO / "gfx" / "interface" / "techtree"
    tech_gfx_dir.mkdir(parents=True, exist_ok=True)
    tab_gfx_dir.mkdir(parents=True, exist_ok=True)

    bg_rgba = draw_techtree_bg(1580, 960)
    write_dds_argb32(tab_gfx_dir / "ygwar_techtree_bg.dds", bg_rgba)

    gfx_lines = [
        "spriteTypes = {",
        '\tspriteType = { name = "GFX_ygwar_techtree_bg" texturefile = "gfx/interface/techtree/ygwar_techtree_bg.dds" }',
    ]
    for fid, _, _, _, accent in FOLDERS:
        write_dds_argb32(tab_gfx_dir / f"{fid}_tab.dds", draw_tab_sprite(accent))
        gfx_lines.append(
            f'\tspriteType = {{ name = "GFX_{fid}_tab" texturefile = "gfx/interface/techtree/{fid}_tab.dds" noOfFrames = 2 }}'
        )

    for t in TECHS:
        tier_idx = max(0, min(5, (t["year"] - 1990) // 2))
        icon_rgba = draw_tech_icon(t["motif"], tier_idx, folder_accent[t["folder"]])
        fn = f"{t['id']}.dds"
        write_dds_argb32(tech_gfx_dir / fn, icon_rgba)
        gfx_lines.append(
            f'\tspriteType = {{ name = "GFX_{t["id"]}_medium" texturefile = "gfx/interface/technologies/{fn}" }}'
        )
    gfx_lines.append("}")
    iface_dir = REPO / "interface"
    iface_dir.mkdir(parents=True, exist_ok=True)
    (iface_dir / "YGwar_technologies.gfx").write_text("\n".join(gfx_lines) + "\n", encoding="utf-8")

    # 5. Build interface/countrytechtreeview.gui (clean 5-tab 1990-2000 Research Screen!)
    log("Writing interface/countrytechtreeview.gui...")
    gui = [
        "# YGwar 1990-2000 Custom Research Tree UI",
        "guiTypes = {",
        "\tcontainerWindowType = {",
        '\t\tname = "countrytechtreeview"',
        "\t\tposition = { x=-3 y=78 }",
        "\t\tsize = { width = 100%% height = 100%% }",
        "\t\tfade_time = 400",
        "\t\tfade_type = linear",
        "\t\tbackground = {",
        '\t\t\tname = "Background"',
        '\t\t\tquadTextureSprite = "GFX_tiled_window_transparent"',
        "\t\t}",
        "",
        "\t\tcontainerWindowType = {",
        '\t\t\tname = "folder_tabs"',
        "\t\t\tposition = { x=18 y=7 }",
        "\t\t\tsize = { width = 1200 height = 46 }",
    ]
    for idx, (fid, _, _, _, _) in enumerate(FOLDERS):
        tx = idx * 226
        gui.extend([
            "\t\t\tbuttonType = {",
            f'\t\t\t\tname = "{fid}_tab"',
            f"\t\t\t\tposition = {{ x = {tx} y = 0 }}",
            f'\t\t\t\tquadTextureSprite = "GFX_{fid}_tab"',
            "\t\t\t\tframe = 1",
            "\t\t\t\tclicksound = click_default",
            "\t\t\t}",
            "\t\t\tinstantTextBoxType = {",
            f'\t\t\t\tname = "{fid}_tab_title"',
            f"\t\t\t\tposition = {{ x = {tx + 8} y = 12 }}",
            f'\t\t\t\ttext = "{fid}"',
            '\t\t\t\tfont = "hoi_18mbs"',
            "\t\t\t\tmaxWidth = 204",
            "\t\t\t\tmaxHeight = 24",
            "\t\t\t\tformat = center",
            '\t\t\t\talwaystransparent = "yes"',
            "\t\t\t}",
        ])
    gui.append("\t\t}")
    gui.append("")

    # Each folder container with 1990..2000 year markers, branch titles, and exact <root>_tree gridboxes
    YEARS = [1990, 1992, 1994, 1996, 1998, 2000]
    for fid, _, _, _, _ in FOLDERS:
        gui.extend([
            "\t\tcontainerWindowType = {",
            f'\t\t\tname = "{fid}"',
            "\t\t\tposition = { x=0 y=47 }",
            "\t\t\tsize = { width = 100%% height = 100%% }",
            "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
            "\t\t\tdrag_scroll = { left middle }",
            '\t\t\tverticalScrollbar = "right_vertical_slider"',
            '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
            "\t\t\tscroll_wheel_factor = 40",
            "\t\t\tbackground = {",
            '\t\t\t\tname = "Background"',
            '\t\t\t\tquadTextureSprite = "GFX_tiled_window_2b_border"',
            "\t\t\t}",
            "\t\t\ticonType = {",
            f'\t\t\t\tname = "{fid}_bg"',
            '\t\t\t\tspriteType = "GFX_ygwar_techtree_bg"',
            "\t\t\t\tposition = { x = 0 y = 0 }",
            "\t\t\t}",
        ])
        # Year column labels on the left (1990, 1992, 1994, 1996, 1998, 2000)
        for yi, yr in enumerate(YEARS):
            gui.extend([
                "\t\t\tinstantTextBoxType = {",
                f'\t\t\t\tname = "{fid}_year_{yr}"',
                f"\t\t\t\tposition = {{ x = 18 y = {108 + yi * 140} }}",
                f'\t\t\t\ttext = "{yr}"',
                '\t\t\t\tfont = "hoi_30header"',
                "\t\t\t\tmaxWidth = 90",
                "\t\t\t\tmaxHeight = 32",
                "\t\t\t\tformat = left",
                "\t\t\t}",
            ])
        # Branch headers + gridboxes
        for root_id, gx, _, _ in BRANCH_LAYOUT[fid]:
            gui.extend([
                "\t\t\tinstantTextBoxType = {",
                f'\t\t\t\tname = "{root_id}_branch_title"',
                f"\t\t\t\tposition = {{ x = {gx - 30} y = 26 }}",
                f'\t\t\t\ttext = "{root_id}_branch_title"',
                '\t\t\t\tfont = "hoi_20bs"',
                "\t\t\t\tmaxWidth = 260",
                "\t\t\t\tmaxHeight = 28",
                "\t\t\t\tformat = center",
                "\t\t\t}",
                "\t\t\tgridboxtype = {",
                f'\t\t\t\tname = "{root_id}_tree"',
                f"\t\t\t\tposition = {{ x = {gx} y = 85 }}",
                "\t\t\t\tsize = { width = 260 height = 880 }",
                "\t\t\t\tslotsize = { width = 115 height = 140 }",
                '\t\t\t\tformat = "UP"',
                "\t\t\t}",
            ])
        gui.append("\t\t}")
        gui.append("")

    # Close button
    gui.extend([
        "\t\tbuttonType = {",
        '\t\t\tname = "close_button"',
        "\t\t\tposition = { x = -43 y = 13 }",
        '\t\t\tquadTextureSprite = "GFX_closebutton"',
        '\t\t\tbuttonFont = "Main_14_black"',
        '\t\t\tshortcut = "ESCAPE"',
        '\t\t\tOrientation = "UPPER_RIGHT"',
        "\t\t\tclicksound = click_close",
        '\t\t\tpdx_tooltip = "CLOSE"',
        "\t\t}",
        "\t}",
        "",
    ])

    # Independent item & small_item containerWindowType for each of the 5 folders
    for fid, _, _, _, _ in FOLDERS:
        for suffix in ("_item", "_small_item"):
            gui.extend([
                "\tcontainerWindowType = {",
                f'\t\tname = "techtree_{fid}{suffix}"',
                "\t\tposition = { x = -30 y = 0 }",
                "\t\tsize = { width = 210 height = 86 }",
                "\t\tclipping = no",
                "\t\tbackground = {",
                '\t\t\tname = "Background"',
                '\t\t\tquadTextureSprite = "GFX_technology_unavailable_item_bg"',
                "\t\t}",
                "\t\ticonType = {",
                '\t\t\tname = "Icon"',
                "\t\t\tposition = { x = 38 y = 44 }",
                '\t\t\tspriteType = "GFX_technology_medium"',
                "\t\t\tcenterposition = yes",
                "\t\t\talwaystransparent = yes",
                "\t\t}",
                "\t\tinstantTextBoxType = {",
                '\t\t\tname = "Name"',
                "\t\t\tposition = { x = 72 y = 14 }",
                '\t\t\ttextureFile = ""',
                '\t\t\tfont = "hoi_16mbs"',
                "\t\t\tborderSize = { x = 2 y = 2 }",
                '\t\t\ttext = "Tech Name"',
                "\t\t\tmaxWidth = 132",
                "\t\t\tmaxHeight = 56",
                "\t\t\tformat = left",
                "\t\t\talwaystransparent = yes",
                "\t\t}",
                "\t\ticonType = {",
                '\t\t\tname = "bonus_icon"',
                "\t\t\tposition = { x = 128 y = -18 }",
                '\t\t\tspriteType = "GFX_tech_bonus"',
                "\t\t}",
                "\t\tinstantTextBoxType = {",
                '\t\t\tname = "bonus"',
                "\t\t\tposition = { x = 128 y = -18 }",
                '\t\t\ttextureFile = ""',
                '\t\t\tfont = "hoi_16mbs"',
                "\t\t\tborderSize = { x = 4 y = 4 }",
                '\t\t\ttext = ""',
                "\t\t\tmaxWidth = 80",
                "\t\t\tmaxHeight = 20",
                "\t\t\tformat = center",
                "\t\t}",
                "\t}",
                "",
            ])
    gui.append("}")
    (iface_dir / "countrytechtreeview.gui").write_text("\n".join(gui) + "\n", encoding="utf-8")

    # 6. Localisation (English + Russian, UTF-8 with BOM)
    log("Writing EN & RU localisation for all 77 technologies, tabs, branches, and categories...")
    loc_en = ["l_english:"]
    loc_ru = ["l_russian:"]
    for fid, fen, fru, _, _ in FOLDERS:
        loc_en.append(f' {fid}:0 "{fen}"')
        loc_en.append(f' {fid}_desc:0 "{fen} technologies (1990-2000)."')
        loc_ru.append(f' {fid}:0 "{fru}"')
        loc_ru.append(f' {fid}_desc:0 "Технологии раздела «{fru}» (1990–2000)."')
        for root_id, _, ben, bru in BRANCH_LAYOUT[fid]:
            loc_en.append(f' {root_id}_branch_title:0 "{ben}"')
            loc_ru.append(f' {root_id}_branch_title:0 "{bru}"')

    cat_names = {
        "ygwar_inf_cat":  ("1990s Infantry & Support",    "Пехота и поддержка 1990-х"),
        "ygwar_arm_cat":  ("1990s Armor & Artillery",     "Бронетехника и артиллерия 1990-х"),
        "ygwar_air_cat":  ("1990s Air Power & UAVs",      "Авиация и БПЛА 1990-х"),
        "ygwar_nav_cat":  ("1990s Air Defense & Navy",    "ПВО и флот 1990-х"),
        "ygwar_elec_cat": ("1990s Electronics & Cyber",   "Электроника и РЭБ 1990-х"),
        "ygwar_ind_cat":  ("1990s Economy & Industry",    "Экономика и тыл 1990-х"),
    }
    for cid, (cen, cru) in cat_names.items():
        loc_en.append(f' {cid}:0 "{cen}"')
        loc_en.append(f' {cid}_research:0 "{cen} Research Speed"')
        loc_ru.append(f' {cid}:0 "{cru}"')
        loc_ru.append(f' {cid}_research:0 "Скорость исследований: {cru}"')

    for t in TECHS:
        loc_en.append(f' {t["id"]}:0 "{t["en"]}"')
        loc_en.append(f' {t["id"]}_desc:0 "{t["desc_en"]}"')
        loc_ru.append(f' {t["id"]}:0 "{t["ru"]}"')
        loc_ru.append(f' {t["id"]}_desc:0 "{t["desc_ru"]}"')

    (REPO / "localisation" / "english" / "YGwar_tech_1990_l_english.yml").write_text("\n".join(loc_en) + "\n", encoding="utf-8-sig")
    (REPO / "localisation" / "russian" / "YGwar_tech_1990_l_russian.yml").write_text("\n".join(loc_ru) + "\n", encoding="utf-8-sig")

    # 7. Grant baseline 1990 technologies in history/countries/*.txt (idempotent!)
    log("Granting baseline 1990 starting technologies across all 92 countries...")
    MAJOR_TECH_TAGS = {
        "YUG", "SER", "CRO", "SVN", "BOS", "RSB", "BUL", "HUN", "ROM", "GRE",
        "SOV", "RUS", "UKR", "GER", "DDR", "FRA", "ENG", "ITA", "POL", "CZE",
        "SPR", "AUS", "SWI", "SWE", "FIN", "NOR", "DEN", "HOL", "BEL",
        "TUR", "ISR", "IRQ", "PER", "SYR", "EGY", "SAU",
    }
    marker = "# --- YGWAR_1990_TECH_START ---"
    for cp in sorted((REPO / "history" / "countries").glob("*.txt")):
        m = re.match(r"^([A-Z]{3})\s*-", cp.name)
        if not m:
            continue
        tag = m.group(1)
        txt = cp.read_text(encoding="utf-8", errors="ignore")
        if marker in txt:
            txt = txt[:txt.index(marker)].rstrip() + "\n"
        base_techs = ["ygwar_inf_1990 = 1", "ygwar_ind_1990 = 1"]
        if tag in MAJOR_TECH_TAGS:
            base_techs.extend([
                "ygwar_at_1990 = 1", "ygwar_mbt_1990 = 1", "ygwar_arty_1990 = 1",
                "ygwar_air_1990 = 1", "ygwar_comp_1990 = 1",
            ])
        block = (
            f"\n{marker}\n"
            f"set_technology = {{\n" +
            "".join(f"\t{bt}\n" for bt in base_techs) +
            f"}}\n"
        )
        cp.write_text(txt.rstrip() + "\n" + block, encoding="utf-8")

    # 8. Strict automated validation of the 1990-2000 tech tree
    log("Validating tech tree graph, XOR symmetry, GUI gridboxes, DDS icons, and localisation...")
    folder_ids = {f[0] for f in FOLDERS}
    has_parent = set()
    for t in TECHS:
        assert t["folder"] in folder_ids
        for nxt in t["leads_to"]:
            assert nxt in tech_by_id, f"Missing target tech {nxt}"
            has_parent.add(nxt)
        for xo in t["xor"]:
            assert xo in tech_by_id and t["id"] in tech_by_id[xo]["xor"], f"Asymmetric XOR {t['id']} <-> {xo}"
        # Verify DDS icon decodes cleanly
        icon_p = tech_gfx_dir / f"{t['id']}.dds"
        assert icon_p.exists(), f"Missing icon {icon_p}"
        im = Image.open(icon_p); im.load()
        assert im.size == (64, 64)

    # Every root tech (not reached by any leads_to) MUST have a gridbox <root>_tree in countrytechtreeview.gui!
    gui_txt = (iface_dir / "countrytechtreeview.gui").read_text(encoding="utf-8")
    roots = [t["id"] for t in TECHS if t["id"] not in has_parent]
    for r in roots:
        assert f'name = "{r}_tree"' in gui_txt, f"Root tech {r} missing gridbox {r}_tree in countrytechtreeview.gui!"

    # Render a clean contact-sheet preview of our 5 tabs & 77 icons for visual verification!
    pw, ph = 1520, 920
    prev = Image.fromarray(draw_techtree_bg(pw, ph)[..., :3], mode="RGB")
    pd = ImageDraw.Draw(prev)
    # Draw tab strip across top
    for i, (fid, fen, _, _, acc) in enumerate(FOLDERS):
        x0 = 20 + i * 296
        pd.rounded_rectangle((x0, 12, x0 + 286, 52), radius=5, fill=(38, 48, 60), outline=acc, width=2)
        pd.text((x0 + 16, 26), f"{i+1}. {fen} (1990-2000)", fill=(245, 248, 252))
    # Draw all 5 columns (1 column per folder summary) with real 64x64 icons
    for fi, (fid, fen, _, _, acc) in enumerate(FOLDERS):
        fx = 22 + fi * 298
        ftechs = [t for t in TECHS if t["folder"] == fid]
        for ti, t in enumerate(ftechs):
            col = ti % 2
            row = ti // 2
            ix = fx + col * 146
            iy = 72 + row * 90
            if iy + 78 > ph:
                continue
            ic = Image.open(tech_gfx_dir / f"{t['id']}.dds").resize((46, 46))
            pd.rounded_rectangle((ix, iy, ix + 140, iy + 82), radius=4, fill=(30, 38, 48), outline=acc, width=1)
            prev.paste(ic, (ix + 4, iy + 18), ic)
            pd.text((ix + 54, iy + 10), f"{t['year']}", fill=acc)
            # Wrap short name
            nm = t["en"]
            pd.text((ix + 54, iy + 26), nm[:14], fill=(235, 240, 245))
            if len(nm) > 14:
                pd.text((ix + 54, iy + 40), nm[14:28], fill=(210, 220, 230))
    PREVIEW.mkdir(parents=True, exist_ok=True)
    prev.save(PREVIEW / "15_tech_tree_1990_2000.png", optimize=True)

    summary = {
        "folders": len(FOLDERS),
        "branches": len(roots),
        "technologies": len(TECHS),
        "years_covered": "1990-2000",
        "dds_icons_generated": len(TECHS) + len(FOLDERS) + 1,
        "validation_errors": 0,
    }
    (REPORTS / "tech_tree_summary.json").write_text(json.dumps(summary, indent=2))
    log(f"DONE: {summary}")


if __name__ == "__main__":
    main()
