#!/usr/bin/env python3
"""
Module 1: Real 1990 Continental Natural Resources (Oil, Steel, Aluminium,
Chromium, Tungsten, Rubber/Synthetic Elastomers) mapped by real geographic
coordinates (lon, lat) -> LCC projection -> verified HOI4 state IDs.
Idempotent: cleanly replaces/inserts `resources = { ... }` inside state files.
"""
import os
import re
import glob
import json
import numpy as np
from pyproj import Transformer

MOD_DIR = "/home/antigravity/repos/YGwar"
PROC_DIR = "/home/antigravity/ygwar_data/processed"
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

PROJ_STR = (
    "+proj=lcc +lat_1=35 +lat_2=65 +lat_0=46 +lon_0=20 "
    "+x_0=0 +y_0=0 +ellps=WGS84 +units=km +no_defs"
)
X0, Y1, RES_KM = -4250.0, 4120.0, 2.28
W, H = 3840, 3328

# Real 1990 geological & industrial resource deposits:
# (name, lon, lat, expected_owner_or_None, {resource: amount})
DEPOSITS = [
    # ==================== BALKANS & YUGOSLAVIA (High detail) ====================
    ("Zenica Steelworks (BIH)", 17.91, 44.20, "YUG", {"steel": 24}),
    ("Mostar Bauxite & Aluminij (BIH)", 17.81, 43.34, "YUG", {"aluminium": 22}),
    ("Zvornik / Vlasenica Bauxite (BIH)", 19.10, 44.38, "YUG", {"aluminium": 12}),
    ("Tuzla / Ljubija Iron & Coal (BIH)", 18.67, 44.54, "YUG", {"steel": 14}),
    ("Sisak Refinery & Steel (CRO)", 16.37, 45.49, "YUG", {"oil": 10, "steel": 12}),
    ("Slavonia / Đeletovci Oil (CRO)", 18.95, 45.25, "YUG", {"oil": 12}),
    ("Šibenik / Obrovac Aluminium (CRO)", 15.89, 43.73, "YUG", {"aluminium": 10}),
    ("Zagreb Petrochemicals (CRO)", 15.98, 45.81, "YUG", {"rubber": 6}),
    ("Smederevo Steelworks (SER)", 20.93, 44.66, "YUG", {"steel": 22}),
    ("Bor / Majdanpek Strategic Metals (SER)", 22.10, 44.07, "YUG", {"tungsten": 14, "steel": 8}),
    ("Elemir / Zrenjanin Oil & Synth Rubber (VOJ)", 20.38, 45.38, "YUG", {"oil": 14, "rubber": 10}),
    ("Pančevo Petrochemical Hub (VOJ)", 20.64, 44.87, "YUG", {"oil": 8, "rubber": 6}),
    ("Trepča Mining Complex (KOS)", 20.87, 42.90, "YUG", {"tungsten": 16, "chromium": 10, "steel": 6}),
    ("Đakovica / Deve Chromium (KOS)", 20.43, 42.38, "YUG", {"chromium": 10}),
    ("Podgorica KAP Aluminium (MNT)", 19.26, 42.44, "YUG", {"aluminium": 18}),
    ("Nikšić Iron & Bauxite (MNT)", 18.95, 42.77, "YUG", {"steel": 10, "aluminium": 8}),
    ("Jesenice / Ravne Steel (SVN)", 14.06, 46.43, "YUG", {"steel": 12}),
    ("Kidričevo Talum Aluminium (SVN)", 15.79, 46.40, "YUG", {"aluminium": 8}),
    ("Raduša / Skopje Chromium & Steel (MAC)", 21.43, 42.00, "YUG", {"chromium": 14, "steel": 8}),

    # Balkan neighbors
    ("Bulqizë / Kukës Chromium (ALB)", 20.22, 41.49, "ALB", {"chromium": 36}),
    ("Patos-Marinza Oil & Elbasan Steel (ALB)", 19.62, 40.72, "ALB", {"oil": 10, "steel": 6}),
    ("Ploiești / Prahova Oil (ROM)", 26.02, 44.94, "ROM", {"oil": 34, "rubber": 8}),
    ("Hunedoara / Reșița Steel (ROM)", 22.90, 45.75, "ROM", {"steel": 24}),
    ("Galați Sidex Steelworks (ROM)", 28.05, 45.44, "ROM", {"steel": 22}),
    ("Tulcea / Bihor Bauxite (ROM)", 28.80, 45.18, "ROM", {"aluminium": 14}),
    ("Onești Synthetic Rubber (ROM)", 26.77, 46.25, "ROM", {"rubber": 8}),
    ("Pernik / Kremikovtsi Steel (BUL)", 23.32, 42.70, "BUL", {"steel": 18}),
    ("Burgas Neftochim (BUL)", 27.47, 42.50, "BUL", {"oil": 6, "rubber": 6}),
    ("Rhodope / Kardzhali Metals (BUL)", 25.37, 41.64, "BUL", {"tungsten": 8, "chromium": 6}),
    ("Boeotia / Parnassus Bauxite (GRE)", 22.88, 38.44, "GRE", {"aluminium": 26}),
    ("Kozani / Vourinos Chromium (GRE)", 21.79, 40.30, "GRE", {"chromium": 18}),
    ("Kavala / Prinos Oil & Steel (GRE)", 24.41, 40.94, "GRE", {"oil": 8, "steel": 8}),
    ("Miskolc / Ózd Steel (HUN)", 20.78, 48.10, "HUN", {"steel": 16}),
    ("Bakony / Székesfehérvár Bauxite (HUN)", 18.00, 47.18, "HUN", {"aluminium": 26}),
    ("Szeged / Algyő Oil (HUN)", 20.15, 46.25, "HUN", {"oil": 12}),

    # ==================== WESTERN & CENTRAL EUROPE ====================
    ("Ruhr Basin Steel (GER)", 7.01, 51.45, "GER", {"steel": 72, "rubber": 18}),
    ("Saarland Steel (GER)", 7.00, 49.24, "GER", {"steel": 28}),
    ("Bavaria / Ingolstadt Refining (GER)", 11.42, 48.76, "GER", {"oil": 6, "aluminium": 10}),
    ("Lower Saxony Oil & Steel (GER)", 10.30, 52.30, "GER", {"oil": 14, "steel": 22}),
    ("Brandenburg Eisenhüttenstadt Steel (DDR)", 14.63, 52.15, "DDR", {"steel": 24}),
    ("Schkopau Buna Synth Rubber (DDR)", 11.98, 51.40, "DDR", {"rubber": 16, "steel": 12}),
    ("Saxony Ore Mountains Tungsten (DDR)", 12.92, 50.65, "DDR", {"tungsten": 10, "steel": 10}),
    ("Lorraine Iron & Steel (FRA)", 6.18, 49.12, "FRA", {"steel": 52}),
    ("Dunkirk / Nord Steel & Synth Rubber (FRA)", 2.38, 51.03, "FRA", {"steel": 26, "rubber": 14}),
    ("Provence / Gardanne Bauxite (FRA)", 5.47, 43.45, "FRA", {"aluminium": 30}),
    ("Rhône-Alpes / Lyon Petrochem (FRA)", 4.83, 45.76, "FRA", {"aluminium": 14, "rubber": 14}),
    ("Pyrenees Tungsten (FRA)", 1.30, 42.85, "FRA", {"tungsten": 10}),
    ("Aberdeen North Sea Oil (ENG)", -2.09, 57.15, "ENG", {"oil": 68}),
    ("Shetland / Sullom Voe Oil (ENG)", -1.27, 60.45, "ENG", {"oil": 32}),
    ("Yorkshire / Sheffield / Teesside Steel (ENG)", -1.47, 53.38, "ENG", {"steel": 48, "rubber": 12}),
    ("South Wales Port Talbot Steel (ENG)", -3.78, 51.59, "ENG", {"steel": 28}),
    ("Fawley / Southampton Synth Rubber (ENG)", -1.35, 50.83, "ENG", {"rubber": 14}),
    ("Cornwall Tungsten & Tin (ENG)", -5.05, 50.26, "ENG", {"tungsten": 12}),
    ("Lombardy / Brescia Steel (ITA)", 10.21, 45.54, "ITA", {"steel": 34, "rubber": 8}),
    ("Taranto ILVA Steelworks (ITA)", 17.24, 40.47, "ITA", {"steel": 28}),
    ("Ravenna / Emilia Synth Rubber & Oil (ITA)", 12.20, 44.42, "ITA", {"rubber": 16, "oil": 8}),
    ("Sicily / Gela Oil (ITA)", 14.25, 37.07, "ITA", {"oil": 12}),
    ("Sardinia / Sulcis Aluminium (ITA)", 8.50, 39.15, "ITA", {"aluminium": 18}),
    ("Bilbao / Asturias Steel (SPR)", -2.93, 43.26, "SPR", {"steel": 34}),
    ("Galicia Tungsten (SPR)", -8.40, 42.88, "SPR", {"tungsten": 18}),
    ("Tarragona / Catalonia Synth Rubber (SPR)", 1.25, 41.12, "SPR", {"rubber": 12, "aluminium": 8}),
    ("Panasqueira Tungsten (POR)", -7.75, 40.15, "POR", {"tungsten": 28}),
    ("Setúbal / Lisbon Steel (POR)", -8.89, 38.52, "POR", {"steel": 8}),
    ("Rotterdam / South Holland Petrochem (HOL)", 4.48, 51.92, "HOL", {"rubber": 18, "oil": 10}),
    ("Groningen / IJmuiden Steel & Gas (HOL)", 6.57, 53.22, "HOL", {"steel": 18, "oil": 8}),
    ("Liège / Charleroi Steel (BEL)", 5.57, 50.63, "BEL", {"steel": 28}),
    ("Antwerp Petrochem (BEL)", 4.40, 51.22, "BEL", {"rubber": 12}),
    ("Luxembourg Steel (LUX)", 6.00, 49.50, "LUX", {"steel": 16}),
    ("Styria / Linz Voestalpine Steel (AUS)", 15.09, 47.38, "AUS", {"steel": 24}),
    ("Mittersill / Salzburg Tungsten (AUS)", 12.48, 47.28, "AUS", {"tungsten": 20}),
    ("Valais / Basel Aluminium (SWI)", 7.59, 47.56, "SWI", {"aluminium": 10, "steel": 6}),
    ("Upper Silesia / Katowice Steel (POL)", 19.02, 50.26, "POL", {"steel": 46, "rubber": 10}),
    ("Kraków Nowa Huta Steel (POL)", 20.04, 50.07, "POL", {"steel": 24}),
    ("Płock / Mazovia Petrochem (POL)", 19.70, 52.55, "POL", {"oil": 6, "rubber": 10}),
    ("Ostrava / Moravia Steel (CZE)", 18.29, 49.82, "CZE", {"steel": 34}),
    ("Bohemia / Kralupy Synth Rubber (CZE)", 14.31, 50.24, "CZE", {"rubber": 10, "steel": 12}),
    ("Košice VSŽ Steelworks (CZE/SLO)", 21.26, 48.72, "CZE", {"steel": 22, "aluminium": 8}),

    # ==================== NORTHERN EUROPE ====================
    ("Stavanger / Rogaland North Sea Oil (NOR)", 5.73, 58.97, "NOR", {"oil": 72}),
    ("Bergen / Hordaland Oil & Aluminium (NOR)", 5.32, 60.39, "NOR", {"oil": 28, "aluminium": 28}),
    ("Nordland / Mo i Rana Steel & Aluminium (NOR)", 14.14, 66.31, "NOR", {"aluminium": 18, "steel": 12}),
    ("Kiruna / Norrbotten Iron Ore (SWE)", 20.22, 67.86, "SWE", {"steel": 56}),
    ("Bergslagen / Dalarna Steel & Tungsten (SWE)", 15.63, 60.60, "SWE", {"steel": 24, "tungsten": 14}),
    ("Kemi / Lapland Chromium (FIN)", 24.56, 65.74, "FIN", {"chromium": 24, "steel": 10}),
    ("Raahe / Oulu Steel (FIN)", 24.48, 64.68, "FIN", {"steel": 14}),
    ("Esbjerg / Jutland North Sea Oil (DEN)", 8.45, 55.47, "DEN", {"oil": 18}),
    ("Reykjavík / Straumsvík Aluminium (ICE)", -21.94, 64.15, "ICE", {"aluminium": 22}),
    ("Shannon / Aughinish Alumina (IRE)", -9.06, 52.62, "IRE", {"aluminium": 14}),

    # ==================== SOVIET UNION / EASTERN EUROPE ====================
    ("Donbas / Donetsk Steel (SOV/UKR)", 37.80, 48.02, "SOV", {"steel": 58}),
    ("Kryvyi Rih / Dnipropetrovsk Iron (SOV/UKR)", 33.39, 47.91, "SOV", {"steel": 52}),
    ("Zaporizhzhia Steel & Aluminium (SOV/UKR)", 35.14, 47.84, "SOV", {"steel": 24, "aluminium": 18}),
    ("Mykolaiv Alumina (SOV/UKR)", 31.99, 46.97, "SOV", {"aluminium": 16}),
    ("Poltava / Kremenchuk Oil (SOV/UKR)", 34.55, 49.59, "SOV", {"oil": 12}),
    ("Mozyr / Gomel Oil Refining (SOV/BLR)", 29.25, 52.05, "SOV", {"oil": 8, "rubber": 6}),
    ("Kursk Magnetic Anomaly / Lipetsk Steel (SOV/RUS)", 36.19, 51.73, "SOV", {"steel": 58}),
    ("Cherepovets / Vologda Steel (SOV/RUS)", 37.90, 59.13, "SOV", {"steel": 38}),
    ("Magnitogorsk / Chelyabinsk Urals Steel (SOV/RUS)", 58.98, 53.41, "SOV", {"steel": 64, "chromium": 18}),
    ("Yekaterinburg / Sverdlovsk Urals Metals (SOV/RUS)", 60.60, 56.84, "SOV", {"steel": 42, "aluminium": 24, "tungsten": 14}),
    ("Tatarstan / Almetyevsk Volga-Ural Oil (SOV/RUS)", 52.30, 54.90, "SOV", {"oil": 64, "rubber": 22}),
    ("Bashkortostan / Ufa Oil (SOV/RUS)", 55.97, 54.74, "SOV", {"oil": 42, "rubber": 12}),
    ("Samara / Tolyatti Oil & Synth Rubber (SOV/RUS)", 50.10, 53.20, "SOV", {"oil": 28, "rubber": 18}),
    ("Komi / Ukhta Pechora Oil (SOV/RUS)", 53.69, 63.57, "SOV", {"oil": 34}),
    ("Grozny / North Caucasus Oil (SOV/RUS)", 45.69, 43.32, "SOV", {"oil": 22}),
    ("Tyrnyauz / Kabardino-Balkaria Tungsten (SOV/RUS)", 42.92, 43.38, "SOV", {"tungsten": 22}),
    ("Voronezh / Yaroslavl Synth Rubber (SOV/RUS)", 39.20, 51.67, "SOV", {"rubber": 20}),
    ("Volgograd Aluminium & Steel (SOV/RUS)", 44.51, 48.71, "SOV", {"aluminium": 18, "steel": 18}),
    ("Karelia / Murmansk Kola Aluminium & Iron (SOV/RUS)", 33.08, 68.97, "SOV", {"aluminium": 20, "steel": 20}),
    ("Baku / Absheron Caspian Oil (SOV/AZR)", 49.87, 40.41, "SOV", {"oil": 48, "rubber": 10}),
    ("Rustavi / Chiatura Steel & Manganese (SOV/GEO)", 45.00, 41.55, "SOV", {"steel": 14, "chromium": 8}),
    ("Atyrau / Tengiz Oil (SOV/KAZ)", 51.92, 47.11, "SOV", {"oil": 44}),
    ("Khromtau / Aktobe Chromium (SOV/KAZ)", 58.44, 50.25, "SOV", {"chromium": 46}),
    ("Balkanabat / Cheleken Oil (SOV/TMS)", 54.37, 39.51, "SOV", {"oil": 24}),
    ("Fergana / Bukhara Oil & Metals (SOV/UZB)", 64.42, 39.77, "SOV", {"oil": 14, "tungsten": 10}),
    ("Ida-Viru Oil Shale (SOV/EST)", 27.42, 59.36, "SOV", {"oil": 8}),

    # ==================== WESTERN ASIA & MIDDLE EAST ====================
    ("Karabük / Ereğli Steel (TUR)", 32.62, 41.20, "TUR", {"steel": 28}),
    ("İskenderun / Hatay Steel (TUR)", 36.17, 36.58, "TUR", {"steel": 20}),
    ("Elazığ / Guleman Chromium (TUR)", 39.22, 38.67, "TUR", {"chromium": 38}),
    ("Muğla / Fethiye Chromium (TUR)", 29.12, 36.65, "TUR", {"chromium": 24}),
    ("Seydişehir / Konya Aluminium (TUR)", 31.85, 37.42, "TUR", {"aluminium": 18}),
    ("Bursa / Uludağ Tungsten (TUR)", 29.06, 40.18, "TUR", {"tungsten": 16}),
    ("Batman / Diyarbakır Oil (TUR)", 41.13, 37.89, "TUR", {"oil": 14}),
    ("Aliağa / İzmir Petrochem (TUR)", 26.97, 38.80, "TUR", {"rubber": 8}),
    ("Troodos Chromium (CYP)", 32.88, 34.92, "CYP", {"chromium": 8}),
    ("Kirkuk Oil Field (IRQ)", 44.39, 35.47, "IRQ", {"oil": 72}),
    ("Basra / Rumaila Oil Field (IRQ)", 47.78, 30.51, "IRQ", {"oil": 84}),
    ("Burgan Oil Field (KUW)", 47.98, 29.08, "KUW", {"oil": 78}),
    ("Khuzestan / Ahvaz Oil (PER)", 48.68, 31.32, "PER", {"oil": 92}),
    ("Bushehr / Fars Oil (PER)", 50.84, 28.97, "PER", {"oil": 36}),
    ("Esfahan Mobarakeh Steel (PER)", 51.67, 32.65, "PER", {"steel": 24}),
    ("Kerman / Hormozgan Chromium & Copper (PER)", 57.08, 30.28, "PER", {"chromium": 24, "aluminium": 10}),
    ("Ghawar / Eastern Province Oil (SAU)", 49.60, 25.40, "SAU", {"oil": 140}),
    ("Jubail / Yanbu Petrochem & Steel (SAU)", 49.66, 27.01, "SAU", {"oil": 48, "steel": 14, "rubber": 10}),
    ("Abu Dhabi / Murban Oil (UAE)", 54.37, 24.45, "UAE", {"oil": 84}),
    ("Dubai Aluminium (UAE)", 55.27, 25.20, "UAE", {"aluminium": 22}),
    ("Dukhan / North Dome Oil (QAT)", 51.20, 25.30, "QAT", {"oil": 46}),
    ("Bahrain Oil & Alba Aluminium (BHR)", 50.55, 26.07, "BHR", {"oil": 18, "aluminium": 20}),
    ("Fahud / Sohar Oil & Chromium (OMA)", 56.50, 22.30, "OMA", {"oil": 38, "chromium": 14}),
    ("Marib / Hadhramaut Oil (YEM)", 45.32, 15.46, "YEM", {"oil": 24}),
    ("Deir ez-Zor / Hasakah Oil (SYR)", 40.14, 35.34, "SYR", {"oil": 26}),
    ("Haifa / Negev Industrial & Potash (ISR)", 34.99, 32.79, "ISR", {"steel": 10, "rubber": 6}),

    # ==================== NORTHERN AFRICA ====================
    ("Gulf of Suez / Sinai Oil (EGY)", 33.05, 28.95, "EGY", {"oil": 44}),
    ("Western Desert Oil (EGY)", 27.24, 31.10, "EGY", {"oil": 18}),
    ("Helwan / Cairo Steel (EGY)", 31.33, 29.85, "EGY", {"steel": 18}),
    ("Nag Hammadi Aluminium (EGY)", 32.24, 26.05, "EGY", {"aluminium": 16}),
    ("Sirte Basin / Brega Oil (LBA)", 19.57, 30.40, "LBA", {"oil": 76}),
    ("Sarir / Cyrenaica Oil (LBA)", 22.00, 27.65, "LBA", {"oil": 44}),
    ("Misrata Steel (LBA)", 15.09, 32.38, "LBA", {"steel": 10}),
    ("Hassi Messaoud Oil (ALG)", 6.07, 31.68, "ALG", {"oil": 74}),
    ("In Amenas / Illizi Oil (ALG)", 9.56, 28.04, "ALG", {"oil": 28}),
    ("Annaba / El Hadjar Steel (ALG)", 7.76, 36.90, "ALG", {"steel": 16}),
    ("El Borma / Sfax Oil (TUN)", 9.20, 31.68, "TUN", {"oil": 14}),
    ("Casablanca / Bou Azzer Metals (MOR)", -7.59, 33.57, "MOR", {"steel": 10, "tungsten": 8, "chromium": 6}),
    ("Zouérat Iron Ore (MRT)", -12.47, 22.73, "MRT", {"steel": 18}),
]

def load_states():
    """Parse all state files -> prov_to_state, state_owner, state_path."""
    prov_to_state = {}
    state_owner = {}
    state_path = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
        m_id = re.search(r"\bid\s*=\s*(\d+)", txt)
        m_own = re.search(r"\bowner\s*=\s*([A-Z0-9]{3})", txt)
        m_pr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if not m_id or not m_pr:
            continue
        sid = int(m_id.group(1))
        state_path[sid] = fp
        state_owner[sid] = m_own.group(1) if m_own else None
        for p in re.findall(r"\d+", m_pr.group(1)):
            prov_to_state[int(p)] = sid
    return prov_to_state, state_owner, state_path

def find_state_for_point(px, py, prov_arr, prov_to_state, state_owner, expected_owner):
    """Find state at (px, py) or nearest valid land pixel (preferring expected_owner)."""
    px = max(0, min(W - 1, int(round(px))))
    py = max(0, min(H - 1, int(round(py))))
    p0 = int(prov_arr[py, px])
    s0 = prov_to_state.get(p0)
    if s0 is not None and (expected_owner is None or state_owner.get(s0) == expected_owner):
        return s0

    # Spiral/box search up to radius 45 px (~100 km)
    fallback_sid = s0
    for r in (5, 12, 24, 45):
        y0, y1 = max(0, py - r), min(H, py + r + 1)
        x0, x1 = max(0, px - r), min(W, px + r + 1)
        patch = prov_arr[y0:y1, x0:x1]
        uniq = np.unique(patch)
        best_match = None
        best_d2 = 1e18
        for p in uniq:
            sid = prov_to_state.get(int(p))
            if sid is None:
                continue
            if fallback_sid is None:
                fallback_sid = sid
            if expected_owner is None or state_owner.get(sid) == expected_owner:
                ys, xs = np.where(patch == p)
                d2 = float(np.min((xs + x0 - px) ** 2 + (ys + y0 - py) ** 2))
                if d2 < best_d2:
                    best_d2 = d2
                    best_match = sid
        if best_match is not None:
            return best_match
    return fallback_sid

def upsert_resources(filepath, res_dict):
    txt = open(filepath, "r", encoding="utf-8").read()
    # Remove any existing resources={...} block cleanly
    txt = re.sub(r"\n?\t*resources\s*=\s*\{[^}]*\}\s*", "\n", txt, flags=re.S)

    lines = ["\tresources={"]
    for k in ("oil", "aluminium", "rubber", "tungsten", "steel", "chromium"):
        if res_dict.get(k, 0) > 0:
            lines.append(f"\t\t{k}={int(res_dict[k])}")
    lines.append("\t}")
    block = "\n".join(lines) + "\n"

    # Insert immediately before `history={`
    m = re.search(r"(\n[ \t]*history\s*=\s*\{)", txt)
    if m:
        new_txt = txt[:m.start()] + "\n" + block.rstrip("\n") + txt[m.start():]
    else:
        raise RuntimeError(f"Could not find history={{ in {filepath}")

    # Normalize excessive blank lines
    new_txt = re.sub(r"\n{3,}", "\n\n", new_txt)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(new_txt)

def main():
    prov_arr = np.load(os.path.join(PROC_DIR, "provinces.npy"))
    prov_to_state, state_owner, state_path = load_states()
    tf = Transformer.from_crs("EPSG:4326", PROJ_STR, always_xy=True)

    state_res = {}
    missed = []
    for name, lon, lat, exp_owner, rdict in DEPOSITS:
        x_km, y_km = tf.transform(lon, lat)
        px = (x_km - X0) / RES_KM
        py = (Y1 - y_km) / RES_KM
        if not (-20 <= px < W + 20 and -20 <= py < H + 20):
            missed.append((name, "out of bounds"))
            continue
        sid = find_state_for_point(px, py, prov_arr, prov_to_state, state_owner, exp_owner)
        if sid is None:
            missed.append((name, "no land state found"))
            continue
        cur = state_res.setdefault(sid, {})
        for k, v in rdict.items():
            cur[k] = cur.get(k, 0) + v

    # Clear resources from states not in state_res (keeps reruns 100% deterministic)
    for sid, fp in state_path.items():
        if sid in state_res:
            upsert_resources(fp, state_res[sid])
        else:
            txt = open(fp, "r", encoding="utf-8").read()
            if "resources=" in txt or "resources =" in txt:
                txt2 = re.sub(r"\n?\t*resources\s*=\s*\{[^}]*\}\s*", "\n", txt, flags=re.S)
                txt2 = re.sub(r"\n{3,}", "\n\n", txt2)
                with open(fp, "w", encoding="utf-8") as f:
                    f.write(txt2)

    totals = {}
    owner_totals = {}
    for sid, rdict in state_res.items():
        own = state_owner.get(sid, "???")
        for k, v in rdict.items():
            totals[k] = totals.get(k, 0) + v
            owner_totals.setdefault(own, {})[k] = owner_totals.get(own, {}).get(k, 0) + v

    print(f"Populated resources on {len(state_res)} states ({len(DEPOSITS)} deposits, missed={len(missed)}).")
    if missed:
        print("Missed:", missed)
    print("Continental totals:", json.dumps(totals, indent=2))
    print("YUG totals:", owner_totals.get("YUG"))
    print("Balkans (ALB/BUL/ROM/GRE/HUN):", {t: owner_totals.get(t, {}) for t in ("ALB", "BUL", "ROM", "GRE", "HUN")})

if __name__ == "__main__":
    main()
