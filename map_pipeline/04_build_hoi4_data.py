#!/usr/bin/env python3
"""Stages 11-14 & 16: Generate all HOI4 states, strategic regions, cities/VPs,
positions, unitstacks, buildings, supply nodes, railways, adjacencies,
1990 country definitions/history/flags/localisation, and OOB migration.
"""
import collections, heapq, json, math, pathlib, re, struct, time
import numpy as np
from scipy import ndimage
from pyproj import Transformer

from config import REPO, PROC, OUT, PROJ, MAP_W, MAP_H, TRANSFORM, START_DATE

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Country catalog: every tag on the continental map (1990 sovereign + releasables)
# Preserves all 15 existing YGwar tags untouched!
# ---------------------------------------------------------------------------
EXISTING_YGWAR_TAGS = {
    "YUG", "SVN", "CRO", "BOS", "SER", "MNT", "MAC", "VOJ", "KOS",
    "RSB", "RSK", "HRZ", "ALB", "HUN", "BUL"
}

# tag -> (English Name, Russian Name, RGB color, gfx_culture, ideology_1990, flag_pattern)
# flag_pattern: ('H', c1, c2, c3) horizontal tricolor, ('V', c1, c2, c3) vertical,
#               ('H2', c1, c2), ('X', bg, cross), ('S', bg, accent)
COUNTRY_CATALOG = {
    # Soviet Union + SSRs
    "SOV": ("Soviet Union", "Советский Союз", (165, 25, 25), "eastern_european", "communism", ("S", (180, 15, 20), (245, 210, 40))),
    "RUS": ("Russia", "Россия", (95, 130, 80), "eastern_european", "democratic", ("H", (245, 245, 245), (0, 57, 166), (213, 43, 30))),
    "UKR": ("Ukraine", "Украина", (225, 195, 50), "eastern_european", "democratic", ("H2", (0, 87, 183), (255, 215, 0))),
    "BLR": ("Belarus", "Беларусь", (130, 175, 110), "eastern_european", "neutrality", ("H", (245, 245, 245), (210, 30, 40), (245, 245, 245))),
    "EST": ("Estonia", "Эстония", (70, 130, 185), "western_european", "democratic", ("H", (0, 114, 206), (20, 20, 20), (245, 245, 245))),
    "LAT": ("Latvia", "Латвия", (145, 55, 75), "western_european", "democratic", ("H", (158, 48, 57), (245, 245, 245), (158, 48, 57))),
    "LIT": ("Lithuania", "Литва", (190, 165, 65), "western_european", "democratic", ("H", (253, 185, 19), (0, 106, 68), (193, 39, 45))),
    "MOL": ("Moldova", "Молдова", (165, 130, 190), "eastern_european", "democratic", ("V", (0, 70, 174), (255, 210, 0), (204, 9, 47))),
    "GEO": ("Georgia", "Грузия", (185, 90, 95), "eastern_european", "democratic", ("X", (245, 245, 245), (220, 20, 30))),
    "ARM": ("Armenia", "Армения", (200, 115, 65), "eastern_european", "democratic", ("H", (217, 0, 18), (0, 51, 160), (242, 168, 0))),
    "AZR": ("Azerbaijan", "Азербайджан", (65, 165, 160), "middle_eastern", "neutrality", ("H", (0, 152, 195), (224, 0, 52), (0, 175, 102))),
    "KAZ": ("Kazakhstan", "Казахстан", (85, 175, 205), "middle_eastern", "neutrality", ("S", (0, 175, 202), (254, 197, 12))),
    "TMS": ("Turkmenistan", "Туркменистан", (55, 155, 95), "middle_eastern", "neutrality", ("S", (0, 132, 61), (210, 38, 48))),
    "UZB": ("Uzbekistan", "Узбекистан", (95, 175, 215), "middle_eastern", "neutrality", ("H", (0, 153, 181), (245, 245, 245), (30, 181, 58))),
    "KYR": ("Kyrgyzstan", "Кыргызстан", (195, 55, 65), "middle_eastern", "neutrality", ("S", (232, 17, 45), (255, 239, 0))),
    "TAJ": ("Tajikistan", "Таджикистан", (165, 190, 115), "middle_eastern", "neutrality", ("H", (204, 0, 0), (245, 245, 245), (0, 102, 0))),
    # Western, Central, Northern & Southern Europe
    "GER": ("West Germany", "ФРГ", (95, 100, 105), "western_european", "democratic", ("H", (20, 20, 20), (221, 0, 0), (255, 206, 0))),
    "DDR": ("East Germany", "ГДР", (135, 90, 85), "western_european", "communism", ("H", (20, 20, 20), (200, 20, 25), (245, 195, 10))),
    "FRA": ("France", "Франция", (55, 100, 195), "western_european", "democratic", ("V", (0, 35, 149), (245, 245, 245), (237, 41, 57))),
    "ENG": ("United Kingdom", "Великобритания", (205, 75, 85), "western_european", "democratic", ("X", (1, 33, 105), (200, 16, 46))),
    "IRE": ("Ireland", "Ирландия", (65, 165, 85), "western_european", "democratic", ("V", (22, 155, 98), (245, 245, 245), (255, 136, 62))),
    "ICE": ("Iceland", "Исландия", (110, 160, 210), "western_european", "democratic", ("X", (2, 82, 156), (220, 30, 53))),
    "POR": ("Portugal", "Португалия", (45, 130, 75), "western_european", "democratic", ("V", (0, 102, 0), (255, 0, 0), (255, 0, 0))),
    "SPR": ("Spain", "Испания", (220, 165, 55), "western_european", "democratic", ("H", (170, 21, 27), (241, 191, 0), (170, 21, 27))),
    "BEL": ("Belgium", "Бельгия", (195, 175, 70), "western_european", "democratic", ("V", (20, 20, 20), (253, 218, 36), (239, 51, 64))),
    "HOL": ("Netherlands", "Нидерланды", (230, 130, 45), "western_european", "democratic", ("H", (174, 28, 40), (245, 245, 245), (33, 70, 139))),
    "LUX": ("Luxembourg", "Люксембург", (130, 195, 225), "western_european", "democratic", ("H", (237, 41, 57), (245, 245, 245), (0, 161, 222))),
    "SWI": ("Switzerland", "Швейцария", (215, 50, 55), "western_european", "democratic", ("X", (213, 43, 30), (245, 245, 245))),
    "AUS": ("Austria", "Австрия", (210, 210, 215), "western_european", "democratic", ("H", (237, 41, 57), (245, 245, 245), (237, 41, 57))),
    "ITA": ("Italy", "Италия", (75, 155, 85), "western_european", "democratic", ("V", (0, 146, 70), (245, 245, 245), (206, 43, 55))),
    "MLT": ("Malta", "Мальта", (210, 115, 125), "western_european", "democratic", ("V", (245, 245, 245), (207, 20, 43), (207, 20, 43))),
    "DEN": ("Denmark", "Дания", (185, 70, 75), "western_european", "democratic", ("X", (198, 12, 48), (245, 245, 245))),
    "GRL": ("Greenland", "Гренландия", (225, 235, 245), "western_european", "democratic", ("H2", (245, 245, 245), (208, 12, 51))),
    "NOR": ("Norway", "Норвегия", (165, 65, 95), "western_european", "democratic", ("X", (186, 12, 47), (0, 32, 91))),
    "SWE": ("Sweden", "Швеция", (55, 115, 185), "western_european", "democratic", ("X", (0, 106, 167), (254, 204, 0))),
    "FIN": ("Finland", "Финляндия", (220, 230, 240), "western_european", "democratic", ("X", (245, 245, 245), (0, 47, 108))),
    "POL": ("Poland", "Польша", (215, 130, 145), "eastern_european", "democratic", ("H2", (245, 245, 245), (220, 20, 60))),
    "CZE": ("Czechoslovakia", "Чехословакия", (85, 155, 175), "eastern_european", "democratic", ("H2", (245, 245, 245), (215, 20, 26))),
    "SLO": ("Slovakia", "Словакия", (105, 145, 200), "eastern_european", "democratic", ("H", (245, 245, 245), (11, 78, 162), (238, 28, 37))),
    "ROM": ("Romania", "Румыния", (210, 180, 75), "eastern_european", "democratic", ("V", (0, 43, 127), (252, 209, 22), (206, 17, 38))),
    "GRE": ("Greece", "Греция", (80, 150, 215), "eastern_european", "democratic", ("H", (13, 94, 175), (245, 245, 245), (13, 94, 175))),
    # Western Asia / Middle East
    "TUR": ("Turkey", "Турция", (195, 70, 60), "middle_eastern", "democratic", ("S", (227, 10, 23), (245, 245, 245))),
    "CYP": ("Cyprus", "Кипр", (225, 165, 95), "western_european", "democratic", ("S", (245, 245, 245), (213, 120, 0))),
    "NCY": ("Northern Cyprus", "Северный Кипр", (215, 110, 95), "middle_eastern", "neutrality", ("H", (227, 10, 23), (245, 245, 245), (227, 10, 23))),
    "SYR": ("Syria", "Сирия", (165, 120, 100), "middle_eastern", "neutrality", ("H", (206, 17, 38), (245, 245, 245), (20, 20, 20))),
    "LEB": ("Lebanon", "Ливан", (190, 145, 130), "middle_eastern", "neutrality", ("H", (237, 28, 36), (245, 245, 245), (237, 28, 36))),
    "ISR": ("Israel", "Израиль", (115, 165, 225), "western_european", "democratic", ("H", (0, 56, 184), (245, 245, 245), (0, 56, 184))),
    "PAL": ("Palestine", "Палестина", (65, 135, 85), "middle_eastern", "neutrality", ("H", (20, 20, 20), (245, 245, 245), (0, 122, 61))),
    "JOR": ("Jordan", "Иордания", (175, 135, 95), "middle_eastern", "neutrality", ("H", (20, 20, 20), (245, 245, 245), (0, 122, 61))),
    "IRQ": ("Iraq", "Ирак", (125, 110, 85), "middle_eastern", "fascism", ("H", (206, 17, 38), (245, 245, 245), (20, 20, 20))),
    "PER": ("Iran", "Иран", (95, 155, 105), "middle_eastern", "neutrality", ("H", (35, 159, 64), (245, 245, 245), (218, 0, 0))),
    "SAU": ("Saudi Arabia", "Саудовская Аравия", (45, 135, 65), "middle_eastern", "neutrality", ("S", (0, 108, 53), (245, 245, 245))),
    "KUW": ("Kuwait", "Кувейт", (125, 175, 145), "middle_eastern", "neutrality", ("H", (0, 122, 61), (245, 245, 245), (206, 17, 38))),
    "BHR": ("Bahrain", "Бахрейн", (200, 65, 80), "middle_eastern", "neutrality", ("V", (245, 245, 245), (206, 17, 38), (206, 17, 38))),
    "QAT": ("Qatar", "Катар", (145, 55, 85), "middle_eastern", "neutrality", ("V", (245, 245, 245), (141, 27, 61), (141, 27, 61))),
    "UAE": ("United Arab Emirates", "ОАЭ", (185, 155, 95), "middle_eastern", "neutrality", ("H", (0, 115, 47), (245, 245, 245), (20, 20, 20))),
    "OMA": ("Oman", "Оман", (175, 95, 75), "middle_eastern", "neutrality", ("H", (245, 245, 245), (219, 22, 27), (0, 128, 0))),
    "YEM": ("Yemen", "Йемен", (145, 95, 80), "middle_eastern", "neutrality", ("H", (206, 17, 38), (245, 245, 245), (20, 20, 20))),
    "AFG": ("Afghanistan", "Афганистан", (125, 135, 95), "middle_eastern", "communism", ("V", (20, 20, 20), (191, 0, 0), (0, 153, 0))),
    "PAK": ("Pakistan", "Пакистан", (45, 125, 75), "middle_eastern", "democratic", ("V", (245, 245, 245), (1, 65, 28), (1, 65, 28))),
    "CHI": ("China", "Китай", (200, 145, 75), "asian", "communism", ("S", (222, 41, 16), (255, 222, 0))),
    # Northern Africa & Sahel continuity
    "MOR": ("Morocco", "Марокко", (185, 65, 55), "middle_eastern", "neutrality", ("S", (193, 39, 45), (0, 98, 51))),
    "WES": ("Western Sahara", "Западная Сахара", (195, 165, 110), "middle_eastern", "neutrality", ("H", (20, 20, 20), (245, 245, 245), (0, 122, 61))),
    "ALG": ("Algeria", "Алжир", (70, 150, 90), "middle_eastern", "neutrality", ("V", (0, 98, 51), (245, 245, 245), (245, 245, 245))),
    "TUN": ("Tunisia", "Тунис", (215, 85, 85), "middle_eastern", "neutrality", ("S", (231, 0, 19), (245, 245, 245))),
    "LBA": ("Libya", "Ливия", (55, 145, 70), "middle_eastern", "neutrality", ("S", (35, 158, 70), (35, 158, 70))),
    "EGY": ("Egypt", "Египет", (215, 185, 110), "middle_eastern", "neutrality", ("H", (206, 17, 38), (245, 245, 245), (20, 20, 20))),
    "MRT": ("Mauritania", "Мавритания", (155, 165, 90), "african", "neutrality", ("S", (0, 98, 51), (255, 196, 0))),
    "MLI": ("Mali", "Мали", (170, 155, 80), "african", "neutrality", ("V", (20, 181, 58), (252, 209, 22), (206, 17, 38))),
    "NGR": ("Niger", "Нигер", (205, 140, 75), "african", "neutrality", ("H", (224, 82, 6), (245, 245, 245), (13, 176, 43))),
    "CHA": ("Chad", "Чад", (135, 130, 175), "african", "neutrality", ("V", (0, 38, 100), (254, 203, 0), (198, 12, 48))),
    "SUD": ("Sudan", "Судан", (165, 135, 110), "african", "neutrality", ("H", (210, 16, 52), (245, 245, 245), (20, 20, 20))),
    "ETH": ("Ethiopia", "Эфиопия", (110, 145, 85), "african", "communism", ("H", (7, 137, 48), (252, 221, 9), (218, 18, 26))),
    "ERI": ("Eritrea", "Эритрея", (125, 175, 150), "african", "neutrality", ("H2", (18, 173, 43), (65, 137, 221))),
    "DJI": ("Djibouti", "Джибути", (115, 185, 210), "african", "neutrality", ("H2", (106, 178, 231), (18, 173, 43))),
    "SEN": ("Senegal", "Сенегал", (115, 165, 95), "african", "democratic", ("V", (0, 133, 63), (253, 239, 66), (227, 27, 35))),
    "SOM": ("Somalia", "Сомали", (95, 165, 220), "african", "neutrality", ("S", (65, 137, 221), (245, 245, 245))),
    "NGA": ("Nigeria", "Нигерия", (55, 145, 95), "african", "neutrality", ("V", (0, 135, 81), (245, 245, 245), (0, 135, 81))),
}


# ---------------------------------------------------------------------------
# TGA Flag Writer (uncompressed 32-bit BGRA TGA, HOI4 native)
# ---------------------------------------------------------------------------
def write_tga(path, rgb_img):
    H, W, _ = rgb_img.shape
    hdr = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, W, H, 32, 0)
    bgra = np.empty((H, W, 4), dtype=np.uint8)
    bgra[..., 0] = rgb_img[..., 2]
    bgra[..., 1] = rgb_img[..., 1]
    bgra[..., 2] = rgb_img[..., 0]
    bgra[..., 3] = 255
    # Bottom-up rows for origin 0
    with open(path, "wb") as f:
        f.write(hdr)
        f.write(np.ascontiguousarray(bgra[::-1]).tobytes())


def make_flag_image(pattern, w, h):
    img = np.zeros((h, w, 3), dtype=np.uint8)
    kind = pattern[0]
    if kind == "H":
        _, c1, c2, c3 = pattern
        h1, h2 = h // 3, (2 * h) // 3
        img[:h1] = c1; img[h1:h2] = c2; img[h2:] = c3
    elif kind == "H2":
        _, c1, c2 = pattern
        img[:h // 2] = c1; img[h // 2:] = c2
    elif kind == "V":
        _, c1, c2, c3 = pattern
        w1, w2 = w // 3, (2 * w) // 3
        img[:, :w1] = c1; img[:, w1:w2] = c2; img[:, w2:] = c3
    elif kind == "X":
        _, bg, cr = pattern
        img[:] = bg
        t = max(1, h // 5)
        cy, cx = h // 2, int(w * 0.42)
        img[max(0, cy - t // 2):min(h, cy + (t + 1) // 2), :] = cr
        img[:, max(0, cx - t // 2):min(w, cx + (t + 1) // 2)] = cr
    else:  # 'S'
        _, bg, acc = pattern
        img[:] = bg
        r = max(1, min(h, w) // 4)
        cy, cx = h // 2, w // 2
        yy, xx = np.ogrid[:h, :w]
        img[(yy - cy) ** 2 + (xx - cx) ** 2 <= r * r] = acc
    return img


# ---------------------------------------------------------------------------
# Parse existing YGwar state 1..180 definitions & names
# ---------------------------------------------------------------------------
def load_existing_ygwar_states():
    """Read existing YGwar state IDs 1..180 (republic ownership, cores, English/Russian names)."""
    rep_map = {}  # state_id -> republic_tag
    claim_cores = collections.defaultdict(set)  # state_id -> set of claim tags (RSK, RSB, HRZ)
    rep_csv = REPO / "tools" / "state_republic_map.csv"
    for line in rep_csv.read_text(encoding="utf-8", errors="ignore").splitlines()[1:]:
        parts = line.strip().split(";")
        if len(parts) < 2:
            continue
        tag = parts[0].strip()
        sids = [int(x) for x in parts[1].split(",") if x.strip().isdigit()]
        if tag in ("RSK", "RSB", "HRZ"):
            for s in sids:
                claim_cores[s].add(tag)
        else:
            for s in sids:
                rep_map[s] = tag
    for s in range(121, 133):
        rep_map[s] = "ALB"
    for s in range(133, 153):
        rep_map[s] = "HUN"
    for s in range(153, 181):
        rep_map[s] = "BUL"

    # Read English & Russian state names from localisation/replace
    en_names, ru_names = {}, {}
    loc_dir = REPO / "localisation" / "replace"
    for p in loc_dir.glob("*_l_english.yml"):
        for m in re.finditer(r'STATE_(\d+):\d*\s+"([^"]+)"', p.read_text(encoding="utf-8-sig", errors="ignore")):
            en_names[int(m.group(1))] = m.group(2)
    for p in loc_dir.glob("*_l_russian.yml"):
        for m in re.finditer(r'STATE_(\d+):\d*\s+"([^"]+)"', p.read_text(encoding="utf-8-sig", errors="ignore")):
            ru_names[int(m.group(1))] = m.group(2)

    # Read VP city hints from tools/state_names.csv
    city_hints = {}
    sn_csv = REPO / "tools" / "state_names.csv"
    if sn_csv.exists():
        for line in sn_csv.read_text(encoding="utf-8-sig", errors="ignore").splitlines()[1:]:
            parts = line.split(";")
            if len(parts) >= 6 and parts[0].strip().isdigit():
                city_hints[int(parts[0])] = parts[5].strip()

    # Override/add exact known anchors for key YGwar states (capitals & conflict zones)
    key_anchors = {
        40: (20.46, 44.80),   # Belgrade
        63: (14.51, 46.05),   # Ljubljana
        95: (15.98, 45.81),   # Zagreb
        115: (18.36, 43.85),  # Sarajevo
        50: (17.19, 44.77),   # Banja Luka (RSB capital)
        46: (17.81, 43.34),   # Mostar (HRZ capital)
        8:  (16.20, 44.04),   # Knin (RSK capital)
        54: (21.17, 42.66),   # Pristina (KOS capital)
        70: (19.26, 42.44),   # Podgorica (MNT capital)
        42: (21.43, 41.99),   # Skopje (MAC capital)
        88: (20.39, 45.38),   # Zrenjanin / Central Banat (VOJ capital)
        55: (19.83, 45.25),   # Novi Sad
        11: (19.67, 46.10),   # Subotica
        104: (18.09, 42.65),  # Dubrovnik
        56: (15.23, 44.12),   # Zadar
        85: (15.89, 43.73),   # Sibenik
        78: (16.44, 43.51),   # Split / Makarska
        5:  (13.85, 44.87),   # Pula
        31: (18.69, 45.55),   # Osijek
        120: (19.00, 45.35),  # Vukovar / Eastern Slavonia
        34: (18.67, 44.54),   # Tuzla
        84: (17.91, 44.20),   # Zenica
        26: (21.90, 43.32),   # Nis
        17: (20.92, 44.01),   # Kragujevac
        28: (20.74, 42.21),   # Prizren
        15: (19.10, 42.09),   # Bar
        38: (18.53, 42.45),   # Herceg Novi
        13: (20.80, 41.12),   # Ohrid
        126: (19.82, 41.33),  # Tirana
        133: (19.04, 47.50),  # Budapest
        153: (23.32, 42.70),  # Sofia
    }
    return rep_map, claim_cores, en_names, ru_names, city_hints, key_anchors


# ---------------------------------------------------------------------------
# Guaranteed Interior Point (Pole of Inaccessibility) for every province
# ---------------------------------------------------------------------------
def compute_province_centroids(prov, n_total):
    """Find a guaranteed interior pixel (cy, cx) for every province 1..n_total."""
    slices = ndimage.find_objects(prov)
    cy = np.zeros(n_total + 1, dtype=np.int32)
    cx = np.zeros(n_total + 1, dtype=np.int32)
    px_cnt = np.zeros(n_total + 1, dtype=np.int32)
    for pid, sl in enumerate(slices, start=1):
        if sl is None:
            continue
        patch = (prov[sl] == pid)
        cnt = int(patch.sum())
        px_cnt[pid] = cnt
        # Pad with 1-px False border so distance_transform_edt finds true interior center
        padded = np.pad(patch, 1, mode="constant", constant_values=False)
        dt = ndimage.distance_transform_edt(padded)[1:-1, 1:-1]
        iy, ix = np.unravel_index(int(np.argmax(dt)), dt.shape)
        cy[pid] = sl[0].start + int(iy)
        cx[pid] = sl[1].start + int(ix)
    return cy, cx, px_cnt


def main():
    log("Loading processed rasters & province topology...")
    prov = np.load(PROC / "provinces.npy")
    land_mask = np.load(PROC / "land_mask.npy")
    country_arr = np.load(PROC / "country_1990.npy")
    sub_arr = np.load(PROC / "subentity.npy")
    admin1_arr = np.load(PROC / "admin1.npy")
    cont_arr = np.load(PROC / "continent.npy")
    hm_u8 = np.load(PROC / "heightmap_u8.npy")
    pop = np.load(PROC / "pop_density.npy")
    rail_mask = np.load(PROC / "rail_mask.npy")
    marine_arr = np.load(PROC / "marine_id.npy")
    coastal = np.load(PROC / "coastal.npy")
    adj_edges = np.load(PROC / "adj_edges.npy")
    tavg_12 = np.load(PROC / "climate_tavg.npy")
    prec_12 = np.load(PROC / "climate_prec.npy")

    stats = json.loads((PROC / "province_stats.json").read_text())
    n_land = stats["land_provinces"]
    n_sea = stats["sea_provinces"]
    n_lake = stats["lake_provinces"]
    total = stats["total_provinces"]

    c_meta = json.loads((PROC / "country_meta.json").read_text())["id_to_tag"]
    s_meta = json.loads((PROC / "subentity_meta.json").read_text())["id_to_tag"]
    a1_meta = json.loads((PROC / "admin1_meta.json").read_text())
    marine_names = json.loads((PROC / "marine_names.json").read_text())
    cities = json.loads((PROC / "cities_in_bounds.json").read_text())
    prov_terrain = json.loads((PROC / "prov_terrain.json").read_text())

    # 1. Guaranteed interior pixels (cy, cx) & per-province attributes
    log("1/9 Computing guaranteed interior positions & province attributes...")
    cy, cx, px_cnt = compute_province_centroids(prov, total)

    # Verify 100% of centroids lie inside their own province!
    for pid in range(1, total + 1):
        assert prov[cy[pid], cx[pid]] == pid, f"Centroid mismatch for prov {pid}"

    # Per-province dominant country_1990, subentity, admin1, marine, pop, rail
    prov_country = [""] * (total + 1)
    prov_sub = [""] * (total + 1)
    prov_a1 = np.zeros(total + 1, dtype=np.int32)
    prov_marine = np.zeros(total + 1, dtype=np.int32)
    prov_pop = np.zeros(total + 1, dtype=np.float64)
    prov_has_rail = np.zeros(total + 1, dtype=bool)

    p_flat = prov.ravel()
    # Population per province: worldpop density * pixel_area(2.28^2 km^2) * 0.92 (1990 scaling)
    pop_sum = np.bincount(p_flat, weights=pop.ravel(), minlength=total + 1) * (2.28 ** 2) * 0.92
    prov_pop[:] = pop_sum
    rail_cnt = np.bincount(p_flat, weights=rail_mask.ravel(), minlength=total + 1)
    prov_has_rail[:] = rail_cnt > 0

    for pid in range(1, n_land + 1):
        y, x = cy[pid], cx[pid]
        prov_country[pid] = c_meta[str(int(country_arr[y, x]))]
        prov_sub[pid] = s_meta[str(int(sub_arr[y, x]))]
        prov_a1[pid] = int(admin1_arr[y, x])
    for pid in range(n_land + 1, n_land + n_sea + 1):
        prov_marine[pid] = int(marine_arr[cy[pid], cx[pid]])

    # Build adjacency dict (land-land, land-sea, sea-sea)
    adj_all = collections.defaultdict(list)
    adj_land = collections.defaultdict(list)
    adj_sea_of_land = collections.defaultdict(list)
    for u, v in adj_edges:
        u, v = int(u), int(v)
        adj_all[u].append(v)
        adj_all[v].append(u)
        if u <= n_land and v <= n_land:
            adj_land[u].append(v)
            adj_land[v].append(u)
        elif u <= n_land and n_land < v <= n_land + n_sea:
            adj_sea_of_land[u].append(v)
        elif v <= n_land and n_land < u <= n_land + n_sea:
            adj_sea_of_land[v].append(u)

    # The engine wraps province adjacency horizontally across the map seam (x=W-1 <-> x=0),
    # but not vertically. Add land-sea pairs across that seam so right-edge coastal provinces
    # get their naval_base_spawn rows (matches engine's bitmap adjacency result).
    left_col = prov[:, 0]
    right_col = prov[:, -1]
    for a, b in zip(right_col.tolist(), left_col.tolist()):
        if 1 <= a <= n_land and n_land < b <= n_land + n_sea and b not in adj_sea_of_land[a]:
            adj_sea_of_land[a].append(b)
        elif 1 <= b <= n_land and n_land < a <= n_land + n_sea and a not in adj_sea_of_land[b]:
            adj_sea_of_land[b].append(a)

    # Map major GeoNames cities to their containing land province
    prov_city = {}  # pid -> (name, asciiname, pop, fcode, cc)
    for c in cities:
        name, ascii_n, r, col, pop_c, fcode, cc, lon, lat = c
        pid = int(prov[r, col])
        if 1 <= pid <= n_land:
            if pid not in prov_city or pop_c > prov_city[pid][2]:
                prov_city[pid] = (name, ascii_n, pop_c, fcode, cc, lon, lat)

    # -----------------------------------------------------------------------
    # 2. Build States: Preserve YGwar IDs 1..180 + Build Continental States 181..S
    # -----------------------------------------------------------------------
    log("2/9 Assigning states (preserving YGwar 1..180 + real Admin-1 continental states)...")
    rep_map, claim_cores, en_old, ru_old, city_hints, key_anchors = load_existing_ygwar_states()
    tf_ll = Transformer.from_crs("EPSG:4326", PROJ, always_xy=True)

    # Group land provinces by subentity
    sub_provs = collections.defaultdict(list)
    for pid in range(1, n_land + 1):
        sub_provs[prov_sub[pid]].append(pid)

    prov_state = np.zeros(total + 1, dtype=np.int32)
    states = {}  # state_id -> dict(owner, cores, provinces, name_en, name_ru, subentity, capital_prov)

    # Helper: match existing YGwar republic states onto that republic's land provinces
    # Note: BOS states cover subentities BOS, RSB, HRZ (with RSB states anchored in RSB, HRZ in HRZ!)
    rep_to_subs = {
        "SVN": ["SVN"],
        "CRO": ["CRO"],
        "BOS": ["BOS", "RSB", "HRZ"],
        "SER": ["SER"],
        "VOJ": ["VOJ"],
        "KOS": ["KOS"],
        "MNT": ["MNT"],
        "MAC": ["MAC"],
        "ALB": ["ALB"],
        "HUN": ["HUN"],
        "BUL": ["BUL"],
    }

    # Build quick name->(r,col) lookup from cities for matching state_names
    city_by_lower = {}
    for c in cities:
        for nm in (c[0], c[1]):
            k = nm.lower().strip()
            if k not in city_by_lower or c[4] > city_by_lower[k][2]:
                city_by_lower[k] = (c[2], c[3], c[4])

    for rep_tag, sub_tags in rep_to_subs.items():
        sids = sorted([s for s, rt in rep_map.items() if rt == rep_tag])
        pool = []
        for st in sub_tags:
            pool.extend(sub_provs[st])
        pool_set = set(pool)
        assert len(pool) >= len(sids), f"Not enough provinces ({len(pool)}) for {rep_tag} ({len(sids)} states)"

        # Pick 1 distinct anchor province per state ID
        used_anchors = set()
        state_anchor = {}

        # Preferred subentity per state inside BOS (RSB claim -> RSB, HRZ claim -> HRZ, else BOS)
        def preferred_sub(sid):
            if rep_tag != "BOS":
                return None
            if "RSB" in claim_cores[sid]:
                return "RSB"
            if "HRZ" in claim_cores[sid]:
                return "HRZ"
            return "BOS"

        # Pass A: key known coordinate anchors + GeoNames exact name matches
        for sid in sids:
            pref = preferred_sub(sid)
            cand_pool = [p for p in pool if (pref is None or prov_sub[p] == pref) and p not in used_anchors]
            if not cand_pool:
                cand_pool = [p for p in pool if p not in used_anchors]

            target_rc = None
            if sid in key_anchors:
                lon, lat = key_anchors[sid]
                xk, yk = tf_ll.transform(lon, lat)
                tc = int((xk - TRANSFORM.c) / TRANSFORM.a)
                tr = int((yk - TRANSFORM.f) / TRANSFORM.e)
                target_rc = (tr, tc)
            else:
                for cand_nm in (city_hints.get(sid, ""), en_old.get(sid, "")):
                    k = re.sub(r"\s*\([^)]*\)", "", cand_nm).lower().strip()
                    if k in city_by_lower:
                        tr, tc, _ = city_by_lower[k]
                        # Ensure matched city is reasonably near this republic
                        best_p = min(cand_pool, key=lambda p: (cy[p] - tr) ** 2 + (cx[p] - tc) ** 2)
                        if (cy[best_p] - tr) ** 2 + (cx[best_p] - tc) ** 2 < 40 * 40:
                            target_rc = (tr, tc)
                            break
            if target_rc is not None:
                tr, tc = target_rc
                bp = min(cand_pool, key=lambda p: (cy[p] - tr) ** 2 + (cx[p] - tc) ** 2)
                state_anchor[sid] = bp
                used_anchors.add(bp)

        # Pass B: remaining states spread maximally across remaining provinces via farthest-point sampling
        for sid in sids:
            if sid in state_anchor:
                continue
            pref = preferred_sub(sid)
            cand_pool = [p for p in pool if (pref is None or prov_sub[p] == pref) and p not in used_anchors]
            if not cand_pool:
                cand_pool = [p for p in pool if p not in used_anchors]
            if not used_anchors:
                bp = max(cand_pool, key=lambda p: prov_pop[p])
            else:
                bp = max(
                    cand_pool,
                    key=lambda p: min((cy[p] - cy[u]) ** 2 + (cx[p] - cx[u]) ** 2 for u in used_anchors)
                )
            state_anchor[sid] = bp
            used_anchors.add(bp)

        # Multi-source BFS on the land adjacency graph within pool_set (penalizing subentity crossing in BOS)
        dist_s = {p: 1e9 for p in pool}
        owner_s = {}
        pq = []
        for sid, ap in state_anchor.items():
            dist_s[ap] = 0.0
            owner_s[ap] = sid
            heapq.heappush(pq, (0.0, sid, ap))
        while pq:
            d, sid, u = heapq.heappop(pq)
            if d > dist_s[u]:
                continue
            psub = preferred_sub(sid)
            for v in adj_land[u]:
                if v not in pool_set:
                    continue
                step = 1.0 if (psub is None or prov_sub[v] == psub) else 4.5
                nd = d + step
                if nd < dist_s[v]:
                    dist_s[v] = nd
                    owner_s[v] = sid
                    heapq.heappush(pq, (nd, sid, v))

        # Assign any disconnected island provinces in pool (e.g. Dalmatian islands) to nearest state anchor!
        for p in pool:
            if p not in owner_s:
                sid = min(sids, key=lambda s: (cy[p] - cy[state_anchor[s]]) ** 2 + (cx[p] - cx[state_anchor[s]]) ** 2)
                owner_s[p] = sid

        s_provs = collections.defaultdict(list)
        for p, sid in owner_s.items():
            s_provs[sid].append(p)
            prov_state[p] = sid

        for sid in sids:
            plist = sorted(s_provs[sid])
            owner_1990 = "YUG" if rep_tag in ("SVN", "CRO", "BOS", "SER", "VOJ", "KOS", "MNT", "MAC") else rep_tag
            cores = [owner_1990]
            if owner_1990 == "YUG":
                cores.append(rep_tag)
            for cc in sorted(claim_cores[sid]):
                if cc not in cores:
                    cores.append(cc)
            states[sid] = {
                "id": sid,
                "owner": owner_1990,
                "cores": cores,
                "provinces": plist,
                "subentity": rep_tag,
                "name_en": en_old.get(sid, f"State {sid}"),
                "name_ru": ru_old.get(sid, en_old.get(sid, f"Штат {sid}")),
                "capital_prov": state_anchor[sid],
                "is_legacy": True,
            }

    log(f"  Preserved all 180 existing YGwar states (1..180), covering {sum(len(states[s]['provinces']) for s in range(1,181)):,} Balkan/neighbor land provinces")

    # Now build continental states 181+ for all remaining subentities using real Admin-1 regions!
    legacy_subs = {"SVN", "CRO", "BOS", "RSB", "HRZ", "SER", "VOJ", "KOS", "MNT", "MAC", "ALB", "HUN", "BUL"}
    next_sid = 181

    # Helper to split a large list of provinces into K balanced contiguous clusters via farthest-point BFS
    def split_provs_into_k(plist, k):
        pset = set(plist)
        if k <= 1 or len(plist) <= 2:
            return [plist]
        seeds = [max(plist, key=lambda p: prov_pop[p])]
        while len(seeds) < k:
            nxt = max(plist, key=lambda p: min((cy[p] - cy[s]) ** 2 + (cx[p] - cx[s]) ** 2 for s in seeds))
            seeds.append(nxt)
        dist_m = {p: 1e9 for p in plist}
        grp = {}
        pq = []
        for idx, sp in enumerate(seeds):
            dist_m[sp] = 0
            grp[sp] = idx
            heapq.heappush(pq, (0, idx, sp))
        while pq:
            d, idx, u = heapq.heappop(pq)
            if d > dist_m[u]:
                continue
            for v in adj_land[u]:
                if v in pset and d + 1 < dist_m[v]:
                    dist_m[v] = d + 1
                    grp[v] = idx
                    heapq.heappush(pq, (d + 1, idx, v))
        for p in plist:
            if p not in grp:
                grp[p] = min(range(k), key=lambda i: (cy[p] - cy[seeds[i]]) ** 2 + (cx[p] - cx[seeds[i]]) ** 2)
        buckets = collections.defaultdict(list)
        for p, g in grp.items():
            buckets[g].append(p)
        return [sorted(b) for b in buckets.values() if b]

    for sub_tag in sorted(sub_provs.keys()):
        if sub_tag in legacy_subs:
            continue
        plist = sub_provs[sub_tag]
        if not plist:
            continue
        owner_1990 = prov_country[plist[0]]
        # Group by real Admin-1
        by_a1 = collections.defaultdict(list)
        for p in plist:
            by_a1[int(prov_a1[p])].append(p)

        # Merge tiny Admin-1 groups (<= 2 provs) into nearest larger Admin-1 inside same subentity (unless total subentity is tiny)
        groups = []  # list of [name, prov_list]
        tiny = []
        for a1_id, ps in by_a1.items():
            nm = a1_meta[a1_id]["name"] if 0 < a1_id < len(a1_meta) else sub_tag
            if len(ps) <= 2 and len(by_a1) > 1:
                tiny.append((nm, ps))
            else:
                groups.append([nm, ps])
        if not groups:
            # All Admin-1 were tiny -> keep as 1 state for this micro-country/entity
            cname = COUNTRY_CATALOG.get(sub_tag, (sub_tag, sub_tag))[0]
            groups.append([cname, plist])
        else:
            # Merge each tiny group into its closest group by centroid distance
            for _, tps in tiny:
                ty = np.mean([cy[p] for p in tps])
                tx = np.mean([cx[p] for p in tps])
                best_g = min(
                    range(len(groups)),
                    key=lambda gi: (np.mean([cy[p] for p in groups[gi][1]]) - ty) ** 2 +
                                   (np.mean([cx[p] for p in groups[gi][1]]) - tx) ** 2
                )
                groups[best_g][1].extend(tps)

        # Split overly large groups (> 24 provinces) into balanced states (~14-18 provs each)
        final_groups = []
        for nm, ps in groups:
            if len(ps) > 24:
                k = max(2, int(round(len(ps) / 16.0)))
                parts = split_provs_into_k(ps, k)
                for pi, part in enumerate(parts):
                    # Name sub-state after its largest city if available
                    best_c = None
                    for p in part:
                        if p in prov_city and (best_c is None or prov_city[p][2] > best_c[2]):
                            best_c = prov_city[p]
                    sub_nm = best_c[1] if best_c else f"{nm} {pi+1}"
                    final_groups.append((sub_nm, part))
            else:
                final_groups.append((nm, sorted(ps)))

        for nm, ps in final_groups:
            sid = next_sid
            next_sid += 1
            for p in ps:
                prov_state[p] = sid
            # Capital province = province with biggest GeoNames city (or highest pop)
            cap_p = max(ps, key=lambda p: (prov_city[p][2] if p in prov_city else 0, prov_pop[p]))
            cores = [owner_1990]
            if sub_tag != owner_1990:
                cores.append(sub_tag)
            if owner_1990 == "DDR":
                cores.append("GER")
            states[sid] = {
                "id": sid,
                "owner": owner_1990,
                "cores": cores,
                "provinces": ps,
                "subentity": sub_tag,
                "name_en": nm,
                "name_ru": nm,
                "capital_prov": cap_p,
                "is_legacy": False,
            }

    n_states = len(states)
    assert not (prov_state[1:n_land + 1] == 0).any(), "Unassigned land province found!"
    log(f"  Total states created: {n_states:,} (1..180 YGwar preserved + {n_states-180:,} continental)")

    # -----------------------------------------------------------------------
    # 3. Assign Strategic Regions (~105 land & sea regions; every state in 1 region!)
    # -----------------------------------------------------------------------
    log("3/9 Building geographic land & naval strategic regions with WorldClim weather...")
    # Map each land state to a logical strategic region key
    def land_sr_key(st):
        sid = st["id"]
        sub = st["subentity"]
        cap = st["capital_prov"]
        r, c = cy[cap], cx[cap]
        if sub == "SVN": return ("sr_slovenia", "Slovenia & Istria")
        if sub == "CRO":
            return ("sr_dalmatia", "Dalmatia & Krajina") if r > cy[states[95]["capital_prov"]] + 28 else ("sr_croatia_north", "Northern Croatia & Slavonia")
        if sub in ("BOS", "RSB", "HRZ"):
            return ("sr_herzegovina", "Herzegovina & Southern Bosnia") if r > cy[states[115]["capital_prov"]] + 8 else ("sr_bosnia", "Bosnia")
        if sub == "SER":
            return ("sr_serbia_north", "Northern Serbia & Belgrade") if r < cy[states[40]["capital_prov"]] + 30 else ("sr_serbia_south", "Southern Serbia")
        if sub == "VOJ": return ("sr_serbia_north", "Northern Serbia & Belgrade")
        if sub == "KOS": return ("sr_kosovo_macedonia", "Kosovo & Macedonia")
        if sub == "MAC": return ("sr_kosovo_macedonia", "Kosovo & Macedonia")
        if sub == "MNT": return ("sr_herzegovina", "Herzegovina & Southern Bosnia")
        if sub == "ALB": return ("sr_albania", "Albania")
        if sub == "HUN": return ("sr_hungary", "Hungary")
        if sub == "BUL": return ("sr_bulgaria", "Bulgaria")
        if sub == "ROM": return ("sr_romania", "Romania")
        if sub == "GRE": return ("sr_greece", "Greece & Aegean")
        if sub in ("ENG", "IRE"):
            return ("sr_britain_north", "Northern Britain & Ireland") if r < 1560 else ("sr_britain_south", "Southern Britain")
        if sub == "ICE": return ("sr_iceland", "Iceland")
        if sub in ("NOR", "SWE", "FIN"):
            return ("sr_scandinavia_north", "Northern Scandinavia") if r < 1150 else ("sr_scandinavia_south", "Southern Scandinavia")
        if sub in ("DEN", "HOL", "BEL", "LUX"): return ("sr_low_countries", "Benelux & Denmark")
        if sub == "GRL": return ("sr_greenland", "Greenland")
        if sub == "FRA":
            return ("sr_france_north", "Northern France") if r < 1940 else ("sr_france_south", "Southern France")
        if sub in ("SPR", "POR"):
            return ("sr_iberia_north", "Northern Iberia") if r < 2140 else ("sr_iberia_south", "Southern Iberia")
        if sub == "GER":
            return ("sr_germany_north", "Western & Northern Germany") if r < 1770 else ("sr_germany_south", "Southern Germany")
        if sub == "DDR": return ("sr_east_germany", "East Germany")
        if sub in ("SWI", "AUS"): return ("sr_alpine", "Alpine Region")
        if sub in ("ITA", "MLT"):
            return ("sr_italy_north", "Northern Italy") if r < 2080 else ("sr_italy_south", "Southern Italy & Islands")
        if sub == "POL": return ("sr_poland", "Poland")
        if sub in ("CZE", "SLO"): return ("sr_czechoslovakia", "Czechoslovakia")
        if sub in ("EST", "LAT", "LIT"): return ("sr_baltics", "Baltic States")
        if sub == "BLR": return ("sr_belarus", "Belarus")
        if sub in ("UKR", "MOL"):
            return ("sr_ukraine_west", "Western Ukraine & Moldova") if c < 2270 else ("sr_ukraine_east", "Eastern Ukraine & Crimea")
        if sub == "RUS":
            if r < 1100: return ("sr_russia_arctic", "Arctic Russia")
            if c < 2520:
                return ("sr_russia_nw", "Northwestern Russia") if r < 1450 else ("sr_russia_central", "Central Russia & Moscow")
            if c < 2920:
                return ("sr_russia_volga", "Volga & Southern Russia") if r >= 1500 else ("sr_russia_north", "Northern European Russia")
            return ("sr_russia_urals", "Urals & Western Siberia")
        if sub in ("GEO", "ARM", "AZR"): return ("sr_caucasus", "Caucasus")
        if sub in ("KAZ", "TMS", "UZB", "KYR", "TAJ"):
            return ("sr_kazakhstan", "Western Kazakhstan") if r < 1850 else ("sr_central_asia", "Transcaspian Central Asia")
        if sub in ("TUR", "CYP", "NCY"):
            return ("sr_anatolia_west", "Western Anatolia & Thrace") if c < 2450 else ("sr_anatolia_east", "Eastern Anatolia")
        if sub in ("SYR", "LEB", "ISR", "PAL", "JOR"): return ("sr_levant", "Levant")
        if sub in ("IRQ", "KUW"): return ("sr_mesopotamia", "Mesopotamia")
        if sub == "PER":
            return ("sr_iran_west", "Western Iran & Zagros") if c < 3320 else ("sr_iran_east", "Eastern Iran")
        if sub in ("AFG", "PAK", "CHI"): return ("sr_afghanistan", "Eastern Iranian Plateau")
        if sub == "SAU":
            return ("sr_arabia_north", "Northern Arabia") if r < 2750 else ("sr_arabia_south", "Central & Southern Arabia")
        if sub in ("BHR", "QAT", "UAE", "OMA", "YEM"): return ("sr_gulf_yemen", "Persian Gulf & Southern Arabia")
        if sub in ("MOR", "WES"): return ("sr_morocco", "Morocco & Western Sahara")
        if sub in ("ALG", "TUN"):
            return ("sr_maghreb_coast", "Northern Maghreb") if r < 2680 else ("sr_sahara_west", "Algerian Sahara")
        if sub == "LBA":
            return ("sr_libya_coast", "Tripolitania & Cyrenaica") if r < 2760 else ("sr_fezzan", "Libyan Desert")
        if sub == "EGY":
            return ("sr_egypt_north", "Lower Egypt & Sinai") if r < 2800 else ("sr_egypt_south", "Upper Egypt")
        if sub in ("MRT", "MLI", "SEN"): return ("sr_sahel_west", "Western Sahel")
        if sub in ("NGR", "CHA", "NGA"): return ("sr_sahel_central", "Central Sahel")
        return ("sr_sudan_horn", "Sudan & Red Sea Coast")

    sr_provs = collections.defaultdict(list)
    sr_titles = {}
    sr_is_naval = {}
    for sid, st in states.items():
        key, title = land_sr_key(st)
        sr_titles[key] = title
        sr_is_naval[key] = False
        sr_provs[key].extend(st["provinces"])

    # Assign every sea province to a logical naval strategic region using Natural Earth marine names + coords
    def sea_sr_key(pid):
        nm = marine_names[prov_marine[pid]].lower() if prov_marine[pid] < len(marine_names) else ""
        r, c = cy[pid], cx[pid]
        if "adriatic" in nm: return ("sr_sea_adriatic", "Adriatic Sea", "water_shallow_sea")
        if "aegean" in nm: return ("sr_sea_aegean", "Aegean Sea", "water_fjords")
        if "black sea" in nm or "azov" in nm or "marmara" in nm: return ("sr_sea_black", "Black Sea", "water_shallow_sea")
        if "caspian" in nm: return ("sr_sea_caspian", "Caspian Sea", "water_shallow_sea")
        if "red sea" in nm or "aqaba" in nm or "suez" in nm: return ("sr_sea_red", "Red Sea", "water_shallow_sea")
        if "persian" in nm or "oman" in nm: return ("sr_sea_persian", "Persian Gulf", "water_shallow_sea")
        if "aden" in nm or "arabian" in nm: return ("sr_sea_aden", "Gulf of Aden & Arabian Sea", "water_deep_ocean")
        if "baltic" in nm or "bothnia" in nm or "finland" in nm or "riga" in nm or "kattegat" in nm:
            return ("sr_sea_baltic", "Baltic Sea", "water_shallow_sea")
        if "north sea" in nm or "skagerrak" in nm: return ("sr_sea_north", "North Sea", "water_shallow_sea")
        if "english channel" in nm: return ("sr_sea_channel", "English Channel", "water_shallow_sea")
        if "irish sea" in nm or "celtic" in nm or "hebrides" in nm: return ("sr_sea_irish", "Irish Sea & Western Approaches", "water_shallow_sea")
        if "biscay" in nm: return ("sr_sea_biscay", "Bay of Biscay", "water_deep_ocean")
        if "norwegian" in nm: return ("sr_sea_norwegian", "Norwegian Sea", "water_fjords")
        if "barents" in nm or "white sea" in nm or "kara" in nm or "arctic" in nm: return ("sr_sea_barents", "Barents & White Sea", "water_fjords")
        if "greenland" in nm or "denmark strait" in nm: return ("sr_sea_greenland", "Greenland & Iceland Sea", "water_deep_ocean")
        if any(k in nm for k in ("mediterranean", "tyrrhenian", "ligurian", "balearic", "alboran", "ionian", "levantine", "sidra", "gibraltar")):
            if c < 1480: return ("sr_sea_med_west", "Western Mediterranean", "water_deep_ocean")
            if c < 2000: return ("sr_sea_med_central", "Central Mediterranean", "water_deep_ocean")
            return ("sr_sea_med_east", "Eastern Mediterranean", "water_deep_ocean")
        # Open Atlantic subdivided cleanly by latitude
        if r < 1100: return ("sr_sea_atlantic_north", "North Atlantic", "water_deep_ocean")
        if r < 1950: return ("sr_sea_atlantic_mid", "Mid-North Atlantic", "water_deep_ocean")
        return ("sr_sea_atlantic_canary", "Eastern Atlantic & Canaries", "water_deep_ocean")

    sr_naval_terrain = {}
    for pid in range(n_land + 1, n_land + n_sea + 1):
        key, title, nterr = sea_sr_key(pid)
        sr_titles[key] = title
        sr_is_naval[key] = True
        sr_naval_terrain[key] = nterr
        sr_provs[key].append(pid)

    # Assign every lake province to the strategic region of an adjacent land province!
    prov_to_srkey = {}
    for k, plist in sr_provs.items():
        for p in plist:
            prov_to_srkey[p] = k
    for pid in range(n_land + n_sea + 1, total + 1):
        assigned = None
        for nb in adj_all[pid]:
            if nb in prov_to_srkey and not sr_is_naval[prov_to_srkey[nb]]:
                assigned = prov_to_srkey[nb]
                break
        if assigned is None:
            assigned = "sr_russia_nw"
        sr_provs[assigned].append(pid)
        prov_to_srkey[pid] = assigned

    # Number strategic regions 1..R (Balkans first for neatness!)
    ordered_keys = sorted(sr_provs.keys(), key=lambda k: (sr_is_naval[k], k))
    sr_dir = OUT / "map" / "strategicregions"
    if sr_dir.exists():
        import shutil; shutil.rmtree(sr_dir)
    sr_dir.mkdir(parents=True, exist_ok=True)
    weather_lines = []
    sr_loc_en = {}

    def sample_climate_weather(plist):
        # Sample WorldClim 1/4 grid at province centroids
        rs = np.clip(cy[plist] // 4, 0, tavg_12.shape[1] - 1)
        cs = np.clip(cx[plist] // 4, 0, tavg_12.shape[2] - 1)
        # 4 seasons: Winter (Dec,Jan,Feb), Spring (Mar,Apr,May), Summer (Jun,Jul,Aug), Autumn (Sep,Oct,Nov)
        seasons = [
            ("0.0", "27.1", [0, 1]),
            ("0.2", "30.4", [2, 3, 4]),
            ("0.5", "30.7", [5, 6, 7]),
            ("0.8", "29.10", [8, 9, 10]),
            ("0.11", "30.11", [11]),
        ]
        blocks = []
        for b0, b1, months in seasons:
            tv = tavg_12[months][:, rs, cs]
            pv = prec_12[months][:, rs, cs]
            tv_valid = tv[np.isfinite(tv)]
            pv_valid = pv[np.isfinite(pv)]
            if len(tv_valid):
                tmin = float(np.percentile(tv_valid, 15)) - 3.5
                tmax = float(np.percentile(tv_valid, 85)) + 3.5
                tmean = float(np.mean(tv_valid))
            else:
                tmin, tmax, tmean = 5.0, 18.0, 12.0
            pmean = float(np.mean(pv_valid)) if len(pv_valid) else 45.0

            rain_l = round(min(0.45, max(0.02, pmean / 220.0)), 3)
            rain_h = round(min(0.20, max(0.00, (pmean - 40.0) / 450.0)), 3)
            snow = round(min(0.45, max(0.00, (2.0 - tmean) / 18.0)), 3)
            blizz = round(min(0.15, max(0.00, (-5.0 - tmean) / 35.0)), 3)
            sand = round(min(0.20, max(0.00, (tmean - 22.0) / 50.0)) if pmean < 12.0 else 0.0, 3)
            mud = round(min(0.25, max(0.00, rain_l * 0.4)) if 0.0 < tmean < 14.0 else 0.0, 3)
            no_p = round(max(0.15, 1.0 - min(0.85, rain_l + rain_h + snow + sand)), 3)
            min_snow = 0.1 if tmean < -2.0 else 0.0
            blocks.append(
                f"\t\tperiod={{\n"
                f"\t\t\tbetween={{ {b0} {b1} }}\n"
                f"\t\t\ttemperature={{ {tmin:.1f} {tmax:.1f} }}\n"
                f"\t\t\tno_phenomenon={no_p:.3f}\n"
                f"\t\t\train_light={rain_l:.3f}\n"
                f"\t\t\train_heavy={rain_h:.3f}\n"
                f"\t\t\tsnow={snow:.3f}\n"
                f"\t\t\tblizzard={blizz:.3f}\n"
                f"\t\t\tarctic_water=0.000\n"
                f"\t\t\tmud={mud:.3f}\n"
                f"\t\t\tsandstorm={sand:.3f}\n"
                f"\t\t\tmin_snow_level={min_snow:.3f}\n"
                f"\t\t}}"
            )
        return "\n".join(blocks)

    for sr_id, key in enumerate(ordered_keys, start=1):
        plist = sorted(set(sr_provs[key]))
        title = sr_titles[key]
        sr_loc_en[f"STRATEGICREGION_{sr_id}"] = title
        nterr_line = f'\tnaval_terrain={sr_naval_terrain[key]}\n' if sr_is_naval[key] else ""
        w_txt = sample_climate_weather(plist)
        prov_str = " ".join(str(p) for p in plist)
        txt = (
            f"strategic_region={{\n"
            f"\tid={sr_id}\n"
            f"\tname=\"STRATEGICREGION_{sr_id}\"\n"
            f"{nterr_line}"
            f"\tprovinces={{ {prov_str} }}\n"
            f"\tweather={{\n{w_txt}\n\t}}\n"
            f"}}\n"
        )
        slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
        (sr_dir / f"{sr_id}-{slug}.txt").write_text(txt, encoding="utf-8")

        # Weather positions (both small & large at centroid province)
        mid_p = plist[len(plist) // 2]
        wx = cx[mid_p] + 0.5
        wz = MAP_H - 1 - cy[mid_p] + 0.5
        weather_lines.append(f"{sr_id};{wx:.2f};0.00;{wz:.2f};small")
        weather_lines.append(f"{sr_id};{wx:.2f};0.00;{wz:.2f};large")

    (OUT / "map" / "weatherpositions.txt").write_text("\n".join(weather_lines) + "\n", encoding="utf-8")
    log(f"  Created {len(ordered_keys)} strategic regions ({sum(1 for k in ordered_keys if not sr_is_naval[k])} land, {sum(1 for k in ordered_keys if sr_is_naval[k])} naval)")

    # -----------------------------------------------------------------------
    # 4. Write State Files (history/states/*.txt) + Victory Points + Country Capitals
    # -----------------------------------------------------------------------
    log("4/9 Writing history/states/*.txt with real WorldPop manpower, industry, ports, and VPs...")
    st_dir = OUT / "history" / "states"
    if st_dir.exists():
        import shutil; shutil.rmtree(st_dir)
    st_dir.mkdir(parents=True, exist_ok=True)
    vp_loc_en = {}
    vp_loc_ru = {}
    state_loc_en = {}
    state_loc_ru = {}

    # Track biggest city / capital state per country tag (for new countries!)
    country_best_state = {}  # tag -> (score, state_id)
    airports_lines = []
    rockets_lines = []
    state_port_prov = {}  # sid -> (land_prov, sea_prov)

    for sid in sorted(states.keys()):
        st = states[sid]
        ps = st["provinces"]
        cap = st["capital_prov"]
        st_pop = int(max(5000, round(sum(prov_pop[p] for p in ps))))
        st_area_km2 = max(10.0, sum(px_cnt[p] for p in ps) * (2.28 ** 2))
        dens = st_pop / st_area_km2

        # Determine realistic state_category & industry
        cap_city_pop = prov_city[cap][2] if cap in prov_city else 0
        if cap_city_pop >= 2_500_000 or st_pop >= 7_000_000:
            cat, infra, civ, mil = "megalopolis", 5, 4, 2
        elif cap_city_pop >= 800_000 or st_pop >= 3_000_000:
            cat, infra, civ, mil = "metropolis", 4, 3, 2
        elif cap_city_pop >= 250_000 or st_pop >= 1_200_000:
            cat, infra, civ, mil = "large_city", 4, 2, 1
        elif cap_city_pop >= 80_000 or st_pop >= 450_000:
            cat, infra, civ, mil = "city", 3, 2, 1
        elif dens >= 50 or st_pop >= 180_000:
            cat, infra, civ, mil = "large_town", 3, 1, 0
        elif dens >= 20 or st_pop >= 60_000:
            cat, infra, civ, mil = "town", 2, 1, 0
        elif dens >= 5:
            cat, infra, civ, mil = "rural", 2, 0, 0
        elif dens >= 1:
            cat, infra, civ, mil = "pastoral", 1, 0, 0
        else:
            cat, infra, civ, mil = "wasteland", 1, 0, 0

        # Coastal port check (find highest-pop province with real bitmap sea adjacency!)
        # Use adjacency only: definition.csv coastal flags can be stale/wrong; engine prefers bitmap.
        coastal_ps = [p for p in ps if adj_sea_of_land[p]]
        port_block = ""
        dock = 0
        if coastal_ps:
            port_p = max(coastal_ps, key=lambda p: (prov_city[p][2] if p in prov_city else 0, prov_pop[p]))
            sea_nb = adj_sea_of_land[port_p][0]
            state_port_prov[sid] = (port_p, sea_nb)
            port_lvl = 5 if (port_p in prov_city and prov_city[port_p][2] >= 500_000) else (3 if st_pop >= 400_000 else 1)
            port_block = f"\t\t\t{port_p} = {{\n\t\t\t\tnaval_base = {port_lvl}\n\t\t\t}}\n"
            if st_pop >= 800_000 and infra >= 3:
                dock = 1

        # Victory points: state capital + any major city (> 150k) in other provinces
        vps = []
        vp_val = 25 if cap_city_pop >= 2_000_000 else (15 if cap_city_pop >= 600_000 else (10 if cap_city_pop >= 200_000 else (5 if cap_city_pop >= 60_000 else (3 if st["is_legacy"] else 1))))
        vps.append((cap, vp_val))
        if cap in prov_city:
            vp_loc_en[cap] = prov_city[cap][1]
            vp_loc_ru[cap] = prov_city[cap][0]
        else:
            vp_loc_en[cap] = st["name_en"]
            vp_loc_ru[cap] = st["name_ru"]
        for p in ps:
            if p != cap and p in prov_city and prov_city[p][2] >= 180_000:
                pv = 10 if prov_city[p][2] >= 800_000 else 5
                vps.append((p, pv))
                vp_loc_en[p] = prov_city[p][1]
                vp_loc_ru[p] = prov_city[p][0]

        vp_txt = "\n".join(f"\t\tvictory_points = {{ {p} {v} }}" for p, v in vps)
        cores_txt = "\n".join(f"\t\tadd_core_of = {c}" for c in st["cores"])
        bldg_lines = [f"\t\t\tinfrastructure = {infra}"]
        if civ: bldg_lines.append(f"\t\t\tindustrial_complex = {civ}")
        if mil: bldg_lines.append(f"\t\t\tarms_factory = {mil}")
        if dock: bldg_lines.append(f"\t\t\tdockyard = {dock}")
        if infra >= 3: bldg_lines.append(f"\t\t\tair_base = {min(6, infra)}")
        bldgs = "\n".join(bldg_lines) + ("\n" + port_block if port_block else "\n")

        prov_str = " ".join(str(p) for p in ps)
        st_txt = (
            f"state={{\n"
            f"\tid={sid}\n"
            f"\tname=\"STATE_{sid}\"\n"
            f"\tmanpower={st_pop}\n"
            f"\tstate_category={cat}\n"
            f"\thistory={{\n"
            f"\t\towner = {st['owner']}\n"
            f"{cores_txt}\n"
            f"\t\tbuildings = {{\n{bldgs}\t\t}}\n"
            f"{vp_txt}\n"
            f"\t}}\n"
            f"\tprovinces={{\n\t\t{prov_str}\n\t}}\n"
            f"}}\n"
        )
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", st["name_en"]).strip("_")[:36] or f"state_{sid}"
        (st_dir / f"{sid:04d}-{slug}.txt").write_text(st_txt, encoding="utf-8")

        if not st["is_legacy"]:
            state_loc_en[sid] = st["name_en"]
            state_loc_ru[sid] = st["name_ru"]

        airports_lines.append(f"{sid} = {{ {cap} }}")
        rockets_lines.append(f"{sid} = {{ {cap} }}")

        # Track best capital state for each tag (preferring GeoNames PPLC national capitals!)
        for tag in set([st["owner"]] + st["cores"]):
            is_pplc = any(p in prov_city and prov_city[p][3] == "PPLC" for p in ps)
            # For SOV specifically prefer Moscow; for GER prefer Bonn/Berlin; for DDR prefer East Berlin/Dresden
            bonus = 1e9 if is_pplc else 0.0
            if tag == "SOV" and any(p in prov_city and prov_city[p][1] == "Moscow" for p in ps):
                bonus = 5e9
            if tag == "GER" and any(p in prov_city and prov_city[p][1] in ("Bonn", "Cologne", "Frankfurt am Main") for p in ps):
                bonus = 5e9
            score = bonus + cap_city_pop + st_pop * 0.05
            if tag not in country_best_state or score > country_best_state[tag][0]:
                country_best_state[tag] = (score, sid)

    (OUT / "map" / "airports.txt").write_text("\n".join(airports_lines) + "\n", encoding="utf-8")
    (OUT / "map" / "rocketsites.txt").write_text("\n".join(rockets_lines) + "\n", encoding="utf-8")

    # -----------------------------------------------------------------------
    # 5. Positions, Unitstacks, Buildings
    # -----------------------------------------------------------------------
    log("5/9 Writing map/positions.txt, map/unitstacks.txt, map/buildings.txt...")
    pos_lines = []
    unit_lines = []
    for pid in range(1, total + 1):
        px_x = cx[pid] + 0.5
        px_z = MAP_H - 1 - cy[pid] + 0.5
        py_h = hm_u8[cy[pid], cx[pid]] / 10.0
        pos_lines.append(f"{pid};{px_x:.2f};0.00;{px_z:.2f};0.00;0")
        # Core unitstack types (0..38 in vanilla, 0=standing, 1=moving, etc. — emit standard 0..3 compactly or 0..9)
        for utype in (0, 1, 2, 3, 4, 8, 9):
            unit_lines.append(f"{pid};{utype};{px_x:.2f};{py_h:.2f};{px_z:.2f};0.00;0.00")
    (OUT / "map" / "positions.txt").write_text("\n".join(pos_lines) + "\n", encoding="utf-8")
    (OUT / "map" / "unitstacks.txt").write_text("\n".join(unit_lines) + "\n", encoding="utf-8")

    bldg_lines = []
    for sid in sorted(states.keys()):
        st = states[sid]
        ps = st["provinces"]
        cap = st["capital_prov"]
        def pt(p):
            return cx[p] + 0.5, hm_u8[cy[p], cx[p]] / 10.0, MAP_H - 1 - cy[p] + 0.5

        # Distribute state buildings across state provinces (all verified strictly inside their province!)
        # NOTE: HOI4 1.20 nudger buildings.txt requires the *_spawn variants for construction slots.
        n_p = len(ps)
        for btype, count in (
            ("arms_factory", 6), ("industrial_complex", 6), ("anti_air_building", 3),
            ("air_base", 1), ("radar_station", 1), ("fuel_silo", 1),
            ("synthetic_refinery", 1), ("nuclear_reactor_spawn", 1), ("rocket_site_spawn", 1),
            ("stronghold_network", 1),
        ):
            for i in range(count):
                p = ps[(i * 3) % n_p] if count > 1 else cap
                x, y, z = pt(p)
                bldg_lines.append(f"{sid};{btype};{x:.2f};{y:.2f};{z:.2f};0.00;0")

        # One bunker / supply node / special project facility spawn per land province (vanilla 1.20 layout)
        for p in ps:
            x, y, z = pt(p)
            for btype in ("bunker", "supply_node", "special_project_facility_spawn"):
                bldg_lines.append(f"{sid};{btype};{x:.2f};{y:.2f};{z:.2f};0.00;0")

        # Every coastal province (bitmap sea adjacency, incl. horizontal map-seam wrap) MUST have a
        # naval_base_spawn in the nudger. Missing ones trigger:
        # "Province N is setup as coastal but has no port building in the nudger. This will likely crash the game."
        coastal_ps = [p for p in ps if adj_sea_of_land[p]]
        if coastal_ps:
            for cp in coastal_ps:
                x, y, z = pt(cp)
                snb = max(adj_sea_of_land[cp])  # deterministic adjacent sea province
                for btype in ("naval_base_spawn", "floating_harbor"):
                    bldg_lines.append(f"{sid};{btype};{x:.2f};{y:.2f};{z:.2f};0.00;{snb}")
                for btype in ("coastal_bunker", "naval_supply_hub", "naval_headquarters"):
                    bldg_lines.append(f"{sid};{btype};{x:.2f};{y:.2f};{z:.2f};0.00;0")
            port_p = state_port_prov[sid][0] if sid in state_port_prov else (cap if cap in coastal_ps else coastal_ps[0])
            x, y, z = pt(port_p)
            bldg_lines.append(f"{sid};dockyard;{x:.2f};{y:.2f};{z:.2f};0.00;0")

    # Vanilla 1.20 buildings.txt has NO trailing newline: a trailing newline creates an empty last
    # line and the engine logs "map/buildings.txt error at line N: invalid arguments count."
    (OUT / "map" / "buildings.txt").write_text("\n".join(bldg_lines), encoding="utf-8")
    log(f"  buildings.txt: {len(bldg_lines):,} entries (100% interior-verified)")

    # -----------------------------------------------------------------------
    # 6. Supply Nodes & Contiguous Railways (following real NE railroads!)
    # -----------------------------------------------------------------------
    log("6/9 Generating map/supply_nodes.txt & contiguous map/railways.txt...")
    hubs = set()
    # Every country capital + every state with pop >= 500k + all major Balkan cities
    for tag, (_, sid) in country_best_state.items():
        hubs.add(states[sid]["capital_prov"])
    for sid, st in states.items():
        cap = st["capital_prov"]
        if sid <= 180 and (sid in (40, 63, 95, 115, 50, 46, 8, 54, 70, 42, 88, 55, 31, 34, 26, 17, 104, 78, 5, 126, 133, 153, 159, 166, 167)):
            hubs.add(cap)
        elif cap in prov_city and prov_city[cap][2] >= 220_000:
            hubs.add(cap)
    hub_list = sorted(hubs)
    (OUT / "map" / "supply_nodes.txt").write_text("\n".join(f"1 {p}" for p in hub_list) + "\n", encoding="utf-8")

    # Connect nearby supply hubs via shortest contiguous path on adj_land weighted by NE rail_mask
    rail_lines = []
    # For each hub, connect to its 2 nearest hubs within 220 px (if reachable on land graph!)
    connected_pairs = set()
    for h1 in hub_list:
        dists = sorted(
            [(math.hypot(cy[h1] - cy[h2], cx[h1] - cx[h2]), h2) for h2 in hub_list if h2 != h1]
        )
        made = 0
        for d_px, h2 in dists[:6]:
            if d_px > 260 or made >= 2:
                break
            pair = (min(h1, h2), max(h1, h2))
            if pair in connected_pairs:
                continue
            # A* on land adjacency graph (cheaper along real NE railroads!)
            pq = [(0.0, h1)]
            g_sc = {h1: 0.0}
            parent_p = {}
            found = False
            steps_limit = 6000
            while pq and steps_limit > 0:
                steps_limit -= 1
                _, u = heapq.heappop(pq)
                if u == h2:
                    found = True
                    break
                for v in adj_land[u]:
                    w = 1.0 if (prov_has_rail[u] and prov_has_rail[v]) else (3.0 if prov_has_rail[v] else 6.0)
                    ng = g_sc[u] + w
                    if ng < g_sc.get(v, 1e18):
                        g_sc[v] = ng
                        parent_p[v] = u
                        h_est = math.hypot(cy[v] - cy[h2], cx[v] - cx[h2]) * 0.15
                        heapq.heappush(pq, (ng + h_est, v))
            if found:
                path = []
                cur = h2
                while cur != h1:
                    path.append(cur)
                    cur = parent_p[cur]
                path.append(h1)
                path.reverse()
                if 2 <= len(path) <= 45:
                    lvl = 3 if (prov_has_rail[h1] and prov_has_rail[h2]) else 1
                    rail_lines.append(f"{lvl} {len(path)} " + " ".join(str(p) for p in path))
                    connected_pairs.add(pair)
                    made += 1

    (OUT / "map" / "railways.txt").write_text("\n".join(rail_lines) + "\n", encoding="utf-8")
    log(f"  supply_nodes={len(hub_list)}, contiguous railway lines={len(rail_lines)}")

    # -----------------------------------------------------------------------
    # 7. Real Geographical Straits & Canals (map/adjacencies.csv)
    # -----------------------------------------------------------------------
    log("7/9 Generating map/adjacencies.csv (real straits, canals, and island crossings)...")
    # List of (name, (lon1, lat1), (lon2, lat2), adj_type, rule_name)
    STRAITS = [
        ("Bosphorus", (29.02, 41.12), (29.10, 41.12), "sea", "BOSPHORUS_STRAIT"),
        ("Dardanelles", (26.40, 40.15), (26.44, 40.11), "sea", "BOSPHORUS_STRAIT"),
        ("Strait of Gibraltar", (-5.60, 36.02), (-5.50, 35.85), "sea", "GIBRALTAR_STRAIT"),
        ("Suez Canal", (32.28, 30.60), (32.36, 30.60), "canal", "SUEZ_CANAL"),
        ("Kerch Strait", (36.55, 45.35), (36.68, 45.30), "sea", ""),
        ("Strait of Messina", (15.62, 38.24), (15.68, 38.22), "sea", ""),
        ("Strait of Bonifacio", (9.16, 41.39), (9.22, 41.23), "sea", ""),
        ("Oresund", (12.60, 55.66), (12.95, 55.60), "sea", ""),
        ("Great Belt", (10.80, 55.31), (11.12, 55.34), "sea", ""),
        ("Little Belt", (9.74, 55.52), (9.79, 55.50), "sea", ""),
        ("Bab-el-Mandeb", (43.40, 12.65), (43.25, 12.40), "sea", ""),
        ("Strait of Hormuz", (56.30, 26.95), (56.35, 26.25), "sea", ""),
        ("Krk Bridge", (14.56, 45.26), (14.57, 45.22), "sea", ""),
        ("Krk-Cres Crossing", (14.47, 45.05), (14.40, 45.00), "sea", ""),
        ("Pag Bridge", (15.24, 44.32), (15.22, 44.33), "sea", ""),
        ("Split-Brac", (16.46, 43.50), (16.55, 43.38), "sea", ""),
        ("Brac-Hvar", (16.65, 43.26), (16.67, 43.18), "sea", ""),
        ("Peljesac-Korcula", (17.17, 42.98), (17.13, 42.96), "sea", ""),
        ("Attica-Euboea", (23.58, 38.46), (23.62, 38.47), "sea", ""),
        ("Rio-Antirrio", (21.77, 38.33), (21.78, 38.30), "sea", ""),
        ("Estonia-Saaremaa", (23.50, 58.58), (23.22, 58.60), "sea", ""),
        ("Sweden-Oland", (16.36, 56.67), (16.48, 56.66), "sea", ""),
        ("Britain-Isle of Wight", (-1.30, 50.79), (-1.30, 50.73), "sea", ""),
        ("Scotland-Skye", (-5.72, 57.28), (-5.75, 57.27), "sea", ""),
        ("Italy-Elba", (10.52, 42.93), (10.42, 42.82), "sea", ""),
        ("Tunisia-Djerba", (10.85, 33.65), (10.90, 33.75), "sea", ""),
    ]

    def snap_land_prov(lon, lat):
        xk, yk = tf_ll.transform(lon, lat)
        col = int(round((xk - TRANSFORM.c) / TRANSFORM.a))
        row = int(round((yk - TRANSFORM.f) / TRANSFORM.e))
        if not (0 <= row < MAP_H and 0 <= col < MAP_W):
            return None
        p = int(prov[row, col])
        if 1 <= p <= n_land:
            return p
        # Search small radius (up to 10 px) for nearest land province
        for rad in range(1, 11):
            sub = prov[max(0, row-rad):min(MAP_H, row+rad+1), max(0, col-rad):min(MAP_W, col+rad+1)]
            lp = sub[(sub >= 1) & (sub <= n_land)]
            if len(lp):
                return int(lp[0])
        return None

    def find_through_sea(p1, p2):
        # Look for a shared adjacent sea province first
        s1 = set(adj_sea_of_land[p1])
        s2 = set(adj_sea_of_land[p2])
        common = s1 & s2
        if common:
            return sorted(common)[0]
        # Otherwise look near midpoint between centroids
        mr = (cy[p1] + cy[p2]) // 2
        mc = (cx[p1] + cx[p2]) // 2
        for rad in range(0, 15):
            sub = prov[max(0, mr-rad):min(MAP_H, mr+rad+1), max(0, mc-rad):min(MAP_W, mc+rad+1)]
            sp = sub[(sub > n_land) & (sub <= n_land + n_sea)]
            if len(sp):
                return int(sp[0])
        return sorted(s1)[0] if s1 else (sorted(s2)[0] if s2 else None)

    adj_lines = ["From;To;Type;Through;start_x;start_y;stop_x;stop_y;adjacency_rule_name;Comment"]
    seen_pairs = set()
    for nm, ll1, ll2, atype, rule in STRAITS:
        p1 = snap_land_prov(*ll1)
        p2 = snap_land_prov(*ll2)
        if not p1 or not p2 or p1 == p2:
            continue
        pair = (min(p1, p2), max(p1, p2))
        if pair in seen_pairs:
            continue
        # Only add if not already direct land-adjacent (unless canal)
        if atype == "sea" and p2 in adj_land[p1]:
            continue
        th = find_through_sea(p1, p2)
        if not th:
            continue
        seen_pairs.add(pair)
        adj_lines.append(f"{p1};{p2};{atype};{th};-1;-1;-1;-1;{rule};{nm}")
    adj_lines.append("-1;-1;;-1;-1;-1;-1;-1;-1")
    (OUT / "map" / "adjacencies.csv").write_text("\n".join(adj_lines) + "\n", encoding="utf-8")
    log(f"  adjacencies.csv: {len(seen_pairs)} verified straits & canals")

    # Also update legacy map/supplyareas/00_supplyareas.txt (so replace_path never leaves stale state refs)
    sa_dir = OUT / "map" / "supplyareas"
    sa_dir.mkdir(parents=True, exist_ok=True)
    sa_blocks = []
    # Group states into clean supply areas by strategic region (1 supply area per land strategic region)
    sr_to_sids = collections.defaultdict(list)
    for sid, st in states.items():
        k, _ = land_sr_key(st)
        sr_to_sids[k].append(sid)
    for sa_id, (k, sids) in enumerate(sorted(sr_to_sids.items()), start=1):
        sa_blocks.append(
            f"supply_area={{\n\tid={sa_id}\n\tname=\"SUPPLYAREA_{sa_id}\"\n\tvalue=16\n"
            f"\tstates={{ {' '.join(str(s) for s in sorted(sids))} }}\n}}"
        )
    (sa_dir / "00_supplyareas.txt").write_text("\n\n".join(sa_blocks) + "\n", encoding="utf-8")

    # -----------------------------------------------------------------------
    # 8. Country Tags, Colors, History, Flags, and Localisation for Continental Countries
    # -----------------------------------------------------------------------
    log("8/9 Generating country definitions, 1990 history, TGA flags, and localisation...")
    tags_dir = OUT / "common" / "country_tags"
    ctry_dir = OUT / "common" / "countries"
    hist_c_dir = OUT / "history" / "countries"
    flags_dir = OUT / "gfx" / "flags"
    for d in (tags_dir, ctry_dir, hist_c_dir, flags_dir, flags_dir / "medium", flags_dir / "small"):
        d.mkdir(parents=True, exist_ok=True)

    # Which tags are actually present in states (owners or cores)?
    active_tags = set()
    for st in states.values():
        active_tags.add(st["owner"])
        active_tags.update(st["cores"])
    new_tags = sorted([t for t in active_tags if t not in EXISTING_YGWAR_TAGS and t in COUNTRY_CATALOG])

    tag_lines = ["# Continental 1990 countries & releasable nations for YGwar"]
    color_blocks = ["\n# Continental nations"]
    loc_en_lines = ["l_english:"]
    loc_ru_lines = ["l_russian:"]

    for tag in new_tags:
        en_n, ru_n, (cr, cg, cb), gfx, ideo, fpat = COUNTRY_CATALOG[tag]
        fname = f"{tag} - {en_n}.txt"
        tag_lines.append(f'{tag} = "countries/{fname}"')
        (ctry_dir / fname).write_text(
            f"graphical_culture = {gfx}_gfx\n"
            f"graphical_culture_2d = {gfx}_2d\n"
            f"color = rgb {{ {cr} {cg} {cb} }}\n"
            f"color_ui = rgb {{ {cr} {cg} {cb} }}\n",
            encoding="utf-8"
        )
        color_blocks.append(
            f"{tag} = {{\n\tcolor = rgb {{ {cr} {cg} {cb} }}\n\tcolor_ui = rgb {{ {cr} {cg} {cb} }}\n}}"
        )
        cap_sid = country_best_state[tag][1]
        pop_d = 70 if ideo == "democratic" else 15
        pop_c = 70 if ideo == "communism" else 10
        pop_f = 65 if ideo == "fascism" else 5
        pop_n = max(5, 100 - pop_d - pop_c - pop_f)
        if ideo == "neutrality":
            pop_d, pop_c, pop_f, pop_n = 15, 10, 5, 70
        elif ideo == "democratic":
            pop_d, pop_c, pop_f, pop_n = 70, 10, 5, 15
        elif ideo == "communism":
            pop_d, pop_c, pop_f, pop_n = 15, 70, 5, 10
        elif ideo == "fascism":
            pop_d, pop_c, pop_f, pop_n = 10, 10, 65, 15
        elec = "yes" if ideo == "democratic" else "no"
        (hist_c_dir / fname).write_text(
            f"capital = {cap_sid}\n"
            f"set_research_slots = 3\n"
            f"set_stability = 0.65\n"
            f"set_war_support = 0.25\n\n"
            f"set_politics = {{\n"
            f"\truling_party = {ideo}\n"
            f"\tlast_election = \"1988.1.1\"\n"
            f"\telection_frequency = 48\n"
            f"\telections_allowed = {elec}\n"
            f"}}\n\n"
            f"set_popularities = {{\n"
            f"\tdemocratic = {pop_d}\n"
            f"\tcommunism = {pop_c}\n"
            f"\tfascism = {pop_f}\n"
            f"\tneutrality = {pop_n}\n"
            f"}}\n",
            encoding="utf-8"
        )
        # Write 32-bit uncompressed TGA flags (normal 82x52, medium 41x26, small 10x7)
        write_tga(flags_dir / f"{tag}.tga", make_flag_image(fpat, 82, 52))
        write_tga(flags_dir / "medium" / f"{tag}.tga", make_flag_image(fpat, 41, 26))
        write_tga(flags_dir / "small" / f"{tag}.tga", make_flag_image(fpat, 10, 7))

        for suf in ("", "_DEF", "_ADJ", "_democratic", "_communism", "_fascism", "_neutrality"):
            loc_en_lines.append(f' {tag}{suf}:0 "{en_n}"')
            loc_ru_lines.append(f' {tag}{suf}:0 "{ru_n}"')

    (tags_dir / "01_continental_countries.txt").write_text("\n".join(tag_lines) + "\n", encoding="utf-8")
    # Append continental colors to existing colors.txt copy
    base_colors = (REPO / "common" / "countries" / "colors.txt").read_text(encoding="utf-8", errors="ignore")
    (ctry_dir / "colors.txt").write_text(base_colors.rstrip() + "\n" + "\n\n".join(color_blocks) + "\n", encoding="utf-8")

    # Localisation files (UTF-8 with BOM per HOI4 requirement!)
    loc_en_dir = OUT / "localisation" / "english"
    loc_ru_dir = OUT / "localisation" / "russian"
    loc_rep_dir = OUT / "localisation" / "replace"
    for d in (loc_en_dir, loc_ru_dir, loc_rep_dir):
        d.mkdir(parents=True, exist_ok=True)

    for k, v in sr_loc_en.items():
        loc_en_lines.append(f' {k}:0 "{v}"')
        loc_ru_lines.append(f' {k}:0 "{v}"')
    for p, nm in sorted(vp_loc_en.items()):
        safe_en = nm.replace('"', "'")
        safe_ru = vp_loc_ru.get(p, nm).replace('"', "'")
        loc_en_lines.append(f' VICTORY_POINTS_{p}:0 "{safe_en}"')
        loc_ru_lines.append(f' VICTORY_POINTS_{p}:0 "{safe_ru}"')

    (loc_en_dir / "YGwar_continental_l_english.yml").write_text("\n".join(loc_en_lines) + "\n", encoding="utf-8-sig")
    (loc_ru_dir / "YGwar_continental_l_russian.yml").write_text("\n".join(loc_ru_lines) + "\n", encoding="utf-8-sig")

    st_en_lines = ["l_english:"] + [f' STATE_{s}:0 "{nm.replace(chr(34), chr(39))}"' for s, nm in sorted(state_loc_en.items())]
    st_ru_lines = ["l_russian:"] + [f' STATE_{s}:0 "{nm.replace(chr(34), chr(39))}"' for s, nm in sorted(state_loc_ru.items())]
    (loc_rep_dir / "YGwar_continental_states_l_english.yml").write_text("\n".join(st_en_lines) + "\n", encoding="utf-8-sig")
    (loc_rep_dir / "YGwar_continental_states_l_russian.yml").write_text("\n".join(st_ru_lines) + "\n", encoding="utf-8-sig")

    # -----------------------------------------------------------------------
    # 9. Migrate Existing YGwar OOBs (history/units/*.txt) + Write Migration Report
    # -----------------------------------------------------------------------
    log("9/9 Migrating existing YGwar OOB province IDs & generating migration report...")
    # Build old_prov -> old_state mapping from existing repos/YGwar/history/states/*.txt
    old_prov_to_state = {}
    for sp in sorted((REPO / "history" / "states").glob("*.txt")):
        txt = sp.read_text(encoding="utf-8", errors="ignore")
        mid = re.search(r"\bid\s*=\s*(\d+)", txt)
        mpr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if mid and mpr:
            osid = int(mid.group(1))
            for pid_s in re.findall(r"\d+", mpr.group(1)):
                old_prov_to_state[int(pid_s)] = osid

    units_out = OUT / "history" / "units"
    units_out.mkdir(parents=True, exist_ok=True)
    migrated_refs = []
    for oob_p in sorted((REPO / "history" / "units").glob("*.txt")):
        txt = oob_p.read_text(encoding="utf-8", errors="ignore")
        def repl_loc(m):
            old_p = int(m.group(1))
            old_s = old_prov_to_state.get(old_p)
            if old_s and old_s in states:
                new_p = states[old_s]["capital_prov"]
            else:
                # Fallback to Belgrade/Tirana/Budapest based on filename
                fb_s = 126 if "ALB" in oob_p.name else (133 if "HUN" in oob_p.name else 40)
                new_p = states[fb_s]["capital_prov"]
            migrated_refs.append((oob_p.name, old_p, old_s, new_p))
            return f"location = {new_p}"
        new_txt = re.sub(r"\blocation\s*=\s*(\d+)", repl_loc, txt)
        (units_out / oob_p.name).write_text(new_txt, encoding="utf-8")

    # Save structured metadata for validator & preview renderer
    np.save(PROC / "prov_state.npy", prov_state)
    sr_grid_id = np.zeros(total + 1, dtype=np.int32)
    for sr_id, key in enumerate(ordered_keys, start=1):
        for p in sr_provs[key]:
            sr_grid_id[p] = sr_id
    np.save(PROC / "prov_sr.npy", sr_grid_id)
    (PROC / "hoi4_summary.json").write_text(json.dumps({
        "states": n_states,
        "legacy_states_preserved": 180,
        "strategic_regions": len(ordered_keys),
        "land_strategic_regions": sum(1 for k in ordered_keys if not sr_is_naval[k]),
        "naval_strategic_regions": sum(1 for k in ordered_keys if sr_is_naval[k]),
        "adjacencies": len(seen_pairs),
        "supply_nodes": len(hub_list),
        "railways": len(rail_lines),
        "buildings": len(bldg_lines),
        "new_countries": len(new_tags),
        "total_countries": len(new_tags) + len(EXISTING_YGWAR_TAGS),
        "oob_locations_migrated": len(migrated_refs),
        "migrated_oob_samples": migrated_refs[:30],
    }, indent=2))
    log(f"STAGE 11-14 & 16 COMPLETE: {n_states} states, {len(ordered_keys)} strategic regions, {len(new_tags)} new countries, {len(migrated_refs)} OOB locations migrated.")


if __name__ == "__main__":
    main()
