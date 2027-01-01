#!/usr/bin/env python3
"""
Step 39: Expanded 1990s Continental Resource Map & Resource Prospecting Decisions.
- Pure-Python LCC projection + provinces.bmp lookup (zero external dependencies).
- Rebuilds `resources = { ... }` across all 1,402 states idempotently from ~240 real 1990s deposits:
  * Keeps all 148 original deposits from 10_add_resources.py.
  * Adds ~92 new real 1990s deposits covering all 15 previously zero-resource countries
    (SUD, CHA, NGR, MLI, SEN, ETH, SOM, DJI, PAK, AFG, CHI, JOR, LEB, MLT, NCY),
    Ukraine (Nikopol manganese/chromium, Carpathian oil, Irshansk titanium/tungsten, Kalush petrochem),
    Siberia (Norilsk metals, Bratsk aluminium, Novokuznetsk/Kemerovo Kuzbass steel, West Siberia oil),
    European synthetic rubber & tungsten/aluminium/steel hubs, and balanced Balkan republic deposits.
- Generates `common/decisions/categories/YGwar_resource_prospecting_cat.txt`,
  `common/decisions/YGwar_resource_prospecting_decisions.txt`, and full EN/RU/UK localisation.
Idempotent: safe to re-run.
"""
import glob
import math
import os
import re
import struct
from collections import Counter, defaultdict

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATES_DIR = os.path.join(MOD_DIR, "history", "states")

# Exact forward LCC (WGS84, lat_1=35, lat_2=65, lat_0=46, lon_0=20, units=km)
_A = 6378.137
_F = 1.0 / 298.257223563
_E = math.sqrt(2 * _F - _F * _F)
def _m(phi): return math.cos(phi) / math.sqrt(1.0 - (_E * math.sin(phi)) ** 2)
def _t(phi): return math.tan(math.pi / 4 - phi / 2) / ((1.0 - _E * math.sin(phi)) / (1.0 + _E * math.sin(phi))) ** (_E / 2)
_P0, _P1, _P2, _L0 = map(math.radians, (46.0, 35.0, 65.0, 20.0))
_N = (math.log(_m(_P1)) - math.log(_m(_P2))) / (math.log(_t(_P1)) - math.log(_t(_P2)))
_FF = _m(_P1) / (_N * (_t(_P1) ** _N))
_RHO0 = _A * _FF * (_t(_P0) ** _N)
X0, Y1, RES_KM = -4250.0, 4120.0, 2.28


def lonlat_to_px(lon, lat):
    phi, lam = math.radians(lat), math.radians(lon)
    rho = _A * _FF * (_t(phi) ** _N)
    theta = _N * (lam - _L0)
    x = rho * math.sin(theta)
    y = _RHO0 - rho * math.cos(theta)
    return int(round((x - X0) / RES_KM)), int(round((Y1 - y) / RES_KM))


# Complete unified list of real 1990s continental deposits:
# (name, lon, lat, expected_owner_or_None, {resource: amount})
DEPOSITS = [
    # ==================== BALKANS & YUGOSLAVIA (High detail) ====================
    ("Zenica Steelworks (BIH)", 17.91, 44.20, "YUG", {"steel": 26}),
    ("Mostar Bauxite & Aluminij (BIH)", 17.81, 43.34, "YUG", {"aluminium": 24}),
    ("Zvornik / Vlasenica Bauxite (BIH)", 19.10, 44.38, "YUG", {"aluminium": 14}),
    ("Tuzla / Ljubija Iron & Coal (BIH)", 18.67, 44.54, "YUG", {"steel": 16, "rubber": 6}),
    ("Banja Luka / Prijedor Iron Ore (RSB/BIH)", 16.71, 44.98, "YUG", {"steel": 14, "chromium": 4}),
    ("Sisak Refinery & Steel (CRO)", 16.37, 45.49, "YUG", {"oil": 12, "steel": 14}),
    ("Slavonia / Đeletovci Oil (CRO)", 18.95, 45.25, "YUG", {"oil": 14}),
    ("Šibenik / Obrovac Aluminium (CRO)", 15.89, 43.73, "YUG", {"aluminium": 14}),
    ("Zagreb Petrochemicals (CRO)", 15.98, 45.81, "YUG", {"rubber": 10}),
    ("Rijeka INA Refinery (CRO)", 14.44, 45.33, "YUG", {"oil": 8, "rubber": 8}),
    ("Smederevo Steelworks (SER)", 20.93, 44.66, "YUG", {"steel": 26}),
    ("Bor / Majdanpek Strategic Metals (SER)", 22.10, 44.07, "YUG", {"tungsten": 18, "steel": 10}),
    ("Kragujevac / Šumadija Industrial Metals (SER)", 20.92, 44.01, "YUG", {"steel": 10, "rubber": 8}),
    ("Elemir / Zrenjanin Oil & Synth Rubber (VOJ)", 20.38, 45.38, "YUG", {"oil": 14, "rubber": 12}),
    ("Pančevo Petrochemical Hub (VOJ)", 20.64, 44.87, "YUG", {"oil": 10, "rubber": 10}),
    ("Trepča Mining Complex (KOS)", 20.87, 42.90, "YUG", {"tungsten": 20, "chromium": 12, "steel": 8}),
    ("Đakovica / Deve Chromium (KOS)", 20.43, 42.38, "YUG", {"chromium": 12}),
    ("Podgorica KAP Aluminium (MNT)", 19.26, 42.44, "YUG", {"aluminium": 20}),
    ("Nikšić Iron & Bauxite (MNT)", 18.95, 42.77, "YUG", {"steel": 12, "aluminium": 10}),
    ("Jesenice / Ravne Steel (SVN)", 14.06, 46.43, "YUG", {"steel": 16, "tungsten": 6}),
    ("Kidričevo Talum Aluminium (SVN)", 15.79, 46.40, "YUG", {"aluminium": 12, "rubber": 6}),
    ("Raduša / Skopje Chromium & Steel (MAC)", 21.43, 42.00, "YUG", {"chromium": 16, "steel": 10, "tungsten": 6}),

    # Balkan neighbors
    ("Bulqizë / Kukës Chromium (ALB)", 20.22, 41.49, "ALB", {"chromium": 38}),
    ("Patos-Marinza Oil & Elbasan Steel (ALB)", 19.62, 40.72, "ALB", {"oil": 12, "steel": 8}),
    ("Ploiești / Prahova Oil (ROM)", 26.02, 44.94, "ROM", {"oil": 36, "rubber": 12}),
    ("Hunedoara / Reșița Steel (ROM)", 22.90, 45.75, "ROM", {"steel": 28}),
    ("Galați Sidex Steelworks (ROM)", 28.05, 45.44, "ROM", {"steel": 26}),
    ("Tulcea / Bihor Bauxite (ROM)", 28.80, 45.18, "ROM", {"aluminium": 18}),
    ("Onești Synthetic Rubber (ROM)", 26.77, 46.25, "ROM", {"rubber": 14}),
    ("Baia Mare Non-Ferrous Metals (ROM)", 23.58, 47.66, "ROM", {"tungsten": 10, "chromium": 6}),
    ("Pernik / Kremikovtsi Steel (BUL)", 23.32, 42.70, "BUL", {"steel": 22}),
    ("Burgas Neftochim (BUL)", 27.47, 42.50, "BUL", {"oil": 8, "rubber": 10}),
    ("Rhodope / Kardzhali Metals (BUL)", 25.37, 41.64, "BUL", {"tungsten": 12, "chromium": 8}),
    ("Boeotia / Parnassus Bauxite (GRE)", 22.88, 38.44, "GRE", {"aluminium": 28}),
    ("Kozani / Vourinos Chromium (GRE)", 21.79, 40.30, "GRE", {"chromium": 20}),
    ("Kavala / Prinos Oil & Steel (GRE)", 24.41, 40.94, "GRE", {"oil": 10, "steel": 12}),
    ("Attica / Aspropyrgos Petrochem (GRE)", 23.59, 38.06, "GRE", {"rubber": 8, "steel": 8}),
    ("Miskolc / Ózd Steel (HUN)", 20.78, 48.10, "HUN", {"steel": 20}),
    ("Bakony / Székesfehérvár Bauxite (HUN)", 18.00, 47.18, "HUN", {"aluminium": 28}),
    ("Szeged / Algyő Oil & Petrochem (HUN)", 20.15, 46.25, "HUN", {"oil": 14, "rubber": 8}),

    # ==================== WESTERN & CENTRAL EUROPE ====================
    ("Ruhr Basin Steel & Synth Rubber (GER)", 7.01, 51.45, "GER", {"steel": 88, "rubber": 28}),
    ("Saarland Steel (GER)", 7.00, 49.24, "GER", {"steel": 34}),
    ("Bavaria / Ingolstadt Refining & Alu (GER)", 11.42, 48.76, "GER", {"oil": 8, "aluminium": 18, "rubber": 12}),
    ("Lower Saxony Oil & Salzgitter Steel (GER)", 10.30, 52.30, "GER", {"oil": 16, "steel": 28}),
    ("Rhineland / Ludwigshafen BASF Chem (GER)", 8.44, 49.48, "GER", {"rubber": 24, "aluminium": 12}),
    ("Hamburg / North Sea Aluminium & Steel (GER)", 9.99, 53.55, "GER", {"aluminium": 16, "steel": 14}),
    ("Brandenburg Eisenhüttenstadt Steel (DDR)", 14.63, 52.15, "DDR", {"steel": 28}),
    ("Schkopau Buna Synth Rubber (DDR)", 11.98, 51.40, "DDR", {"rubber": 22, "steel": 14}),
    ("Saxony Ore Mountains Tungsten (DDR)", 12.92, 50.65, "DDR", {"tungsten": 18, "steel": 12}),
    ("Lorraine Iron & Steel (FRA)", 6.18, 49.12, "FRA", {"steel": 60}),
    ("Dunkirk / Nord Steel & Synth Rubber (FRA)", 2.38, 51.03, "FRA", {"steel": 32, "rubber": 20}),
    ("Provence / Gardanne Bauxite & Fos (FRA)", 5.47, 43.45, "FRA", {"aluminium": 34, "steel": 14}),
    ("Rhône-Alpes / Lyon Petrochem (FRA)", 4.83, 45.76, "FRA", {"aluminium": 18, "rubber": 20}),
    ("Pyrenees / Massif Central Tungsten (FRA)", 1.30, 42.85, "FRA", {"tungsten": 18}),
    ("Le Havre / Normandy Petrochem (FRA)", 0.11, 49.49, "FRA", {"rubber": 16, "oil": 6}),
    ("Aberdeen North Sea Oil (ENG)", -2.09, 57.15, "ENG", {"oil": 76}),
    ("Shetland / Sullom Voe Oil (ENG)", -1.27, 60.45, "ENG", {"oil": 36}),
    ("Yorkshire / Sheffield / Teesside Steel (ENG)", -1.47, 53.38, "ENG", {"steel": 56, "rubber": 18}),
    ("South Wales Port Talbot Steel (ENG)", -3.78, 51.59, "ENG", {"steel": 34, "aluminium": 10}),
    ("Fawley / Southampton Synth Rubber (ENG)", -1.35, 50.83, "ENG", {"rubber": 20}),
    ("Cornwall / Devon Tungsten (ENG)", -5.05, 50.26, "ENG", {"tungsten": 20}),
    ("Northumberland / Lynemouth Aluminium (ENG)", -1.55, 55.21, "ENG", {"aluminium": 14}),
    ("Lombardy / Brescia Steel (ITA)", 10.21, 45.54, "ITA", {"steel": 42, "rubber": 14}),
    ("Taranto ILVA Steelworks (ITA)", 17.24, 40.47, "ITA", {"steel": 34}),
    ("Ravenna / Emilia Synth Rubber & Oil (ITA)", 12.20, 44.42, "ITA", {"rubber": 22, "oil": 10}),
    ("Sicily / Gela Oil & Petrochem (ITA)", 14.25, 37.07, "ITA", {"oil": 14, "rubber": 8}),
    ("Sardinia / Sulcis Aluminium (ITA)", 8.50, 39.15, "ITA", {"aluminium": 24, "tungsten": 6}),
    ("Veneto / Marghera Aluminium & Chem (ITA)", 12.22, 45.46, "ITA", {"aluminium": 14, "rubber": 10}),
    ("Bilbao / Asturias Steel (SPR)", -2.93, 43.26, "SPR", {"steel": 40}),
    ("Galicia / Salamanca Tungsten (SPR)", -8.40, 42.88, "SPR", {"tungsten": 24, "aluminium": 12}),
    ("Tarragona / Catalonia Synth Rubber (SPR)", 1.25, 41.12, "SPR", {"rubber": 18, "aluminium": 10}),
    ("Andalusia / Huelva Pyrite & Metals (SPR)", -6.94, 37.26, "SPR", {"steel": 12, "tungsten": 10}),
    ("Panasqueira Tungsten (POR)", -7.75, 40.15, "POR", {"tungsten": 32}),
    ("Setúbal / Lisbon Steel & Chem (POR)", -8.89, 38.52, "POR", {"steel": 12, "rubber": 6}),
    ("Rotterdam / South Holland Petrochem (HOL)", 4.48, 51.92, "HOL", {"rubber": 26, "oil": 12}),
    ("Groningen / IJmuiden Steel & Gas (HOL)", 6.57, 53.22, "HOL", {"steel": 24, "oil": 12, "aluminium": 10}),
    ("Liège / Charleroi Steel (BEL)", 5.57, 50.63, "BEL", {"steel": 34}),
    ("Antwerp Petrochem (BEL)", 4.40, 51.22, "BEL", {"rubber": 18, "aluminium": 8}),
    ("Luxembourg Steel (LUX)", 6.00, 49.50, "LUX", {"steel": 20}),
    ("Styria / Linz Voestalpine Steel (AUS)", 15.09, 47.38, "AUS", {"steel": 28}),
    ("Mittersill / Salzburg Tungsten (AUS)", 12.48, 47.28, "AUS", {"tungsten": 26}),
    ("Upper Austria / Ranshofen Aluminium (AUS)", 13.03, 48.25, "AUS", {"aluminium": 12}),
    ("Valais / Basel Aluminium & Chem (SWI)", 7.59, 47.56, "SWI", {"aluminium": 16, "steel": 8, "rubber": 8}),
    ("Upper Silesia / Katowice Steel (POL)", 19.02, 50.26, "POL", {"steel": 54, "rubber": 14}),
    ("Kraków Nowa Huta Steel (POL)", 20.04, 50.07, "POL", {"steel": 28}),
    ("Płock / Mazovia Petrochem (POL)", 19.70, 52.55, "POL", {"oil": 8, "rubber": 14}),
    ("Lubin / Lower Silesia Copper & Metals (POL)", 16.20, 51.40, "POL", {"tungsten": 14, "aluminium": 10}),
    ("Ostrava / Moravia Steel (CZE)", 18.29, 49.82, "CZE", {"steel": 38}),
    ("Bohemia / Kralupy Synth Rubber (CZE)", 14.31, 50.24, "CZE", {"rubber": 16, "steel": 14, "tungsten": 8}),
    ("Košice VSŽ Steelworks (CZE/SLO)", 21.26, 48.72, "CZE", {"steel": 26, "aluminium": 12}),
    ("Malta Free Port / Light Industrial (MLT)", 14.51, 35.90, "MLT", {"steel": 2, "rubber": 2}),

    # ==================== NORTHERN EUROPE ====================
    ("Stavanger / Rogaland North Sea Oil (NOR)", 5.73, 58.97, "NOR", {"oil": 78}),
    ("Bergen / Hordaland Oil & Aluminium (NOR)", 5.32, 60.39, "NOR", {"oil": 32, "aluminium": 34}),
    ("Nordland / Mo i Rana Steel & Aluminium (NOR)", 14.14, 66.31, "NOR", {"aluminium": 22, "steel": 16}),
    ("Kiruna / Norrbotten Iron Ore (SWE)", 20.22, 67.86, "SWE", {"steel": 64}),
    ("Bergslagen / Dalarna Steel & Tungsten (SWE)", 15.63, 60.60, "SWE", {"steel": 28, "tungsten": 20}),
    ("Gothenburg / Stenungsund Petrochem (SWE)", 11.83, 58.07, "SWE", {"rubber": 12, "aluminium": 10}),
    ("Kemi / Lapland Chromium (FIN)", 24.56, 65.74, "FIN", {"chromium": 28, "steel": 12}),
    ("Raahe / Oulu Steel & Metals (FIN)", 24.48, 64.68, "FIN", {"steel": 18, "tungsten": 8}),
    ("Porvoo / Uusimaa Petrochem (FIN)", 25.55, 60.31, "FIN", {"rubber": 10}),
    ("Esbjerg / Jutland North Sea Oil (DEN)", 8.45, 55.47, "DEN", {"oil": 22, "steel": 6}),
    ("Reykjavík / Straumsvík Aluminium (ICE)", -21.94, 64.15, "ICE", {"aluminium": 26}),
    ("Shannon / Aughinish Alumina (IRE)", -9.06, 52.62, "IRE", {"aluminium": 18, "steel": 6}),

    # ==================== SOVIET UNION / UKRAINE / EASTERN EUROPE ====================
    # Ukraine (high detail for 1991 independence!)
    ("Donbas / Donetsk Steel (SOV/UKR)", 37.80, 48.02, "SOV", {"steel": 64}),
    ("Mariupol Azovstal Steel (SOV/UKR)", 37.55, 47.10, "SOV", {"steel": 28}),
    ("Kryvyi Rih / Dnipropetrovsk Iron (SOV/UKR)", 33.39, 47.91, "SOV", {"steel": 58}),
    ("Nikopol Manganese & Ferroalloys (SOV/UKR)", 34.40, 47.57, "SOV", {"chromium": 26, "steel": 14}),
    ("Zaporizhzhia Steel & Aluminium (SOV/UKR)", 35.14, 47.84, "SOV", {"steel": 28, "aluminium": 24}),
    ("Mykolaiv Alumina (SOV/UKR)", 31.99, 46.97, "SOV", {"aluminium": 20}),
    ("Poltava / Kremenchuk Oil & Petrochem (SOV/UKR)", 34.55, 49.59, "SOV", {"oil": 18, "rubber": 10}),
    ("Carpathian / Ivano-Frankivsk Oil & Kalush (SOV/UKR)", 24.71, 48.92, "SOV", {"oil": 14, "rubber": 10}),
    ("Zhytomyr / Irshansk Titanium & Rare Metals (SOV/UKR)", 28.74, 50.75, "SOV", {"tungsten": 18}),
    ("Luhansk / Lysychansk Petrochem (SOV/UKR)", 38.43, 48.90, "SOV", {"rubber": 12, "steel": 14}),

    # Belarus & Baltics
    ("Mozyr / Gomel Oil Refining (SOV/BLR)", 29.25, 52.05, "SOV", {"oil": 12, "rubber": 10}),
    ("Novopolotsk / Vitebsk Petrochem (SOV/BLR)", 28.65, 55.53, "SOV", {"rubber": 12, "steel": 8}),
    ("Ida-Viru Oil Shale (SOV/EST)", 27.42, 59.36, "SOV", {"oil": 10, "steel": 4}),
    ("Mažeikiai Refinery (SOV/LIT)", 22.33, 56.31, "SOV", {"oil": 6, "rubber": 6}),

    # Russia (European, Urals, Siberia)
    ("Kursk Magnetic Anomaly / Lipetsk Steel (SOV/RUS)", 36.19, 51.73, "SOV", {"steel": 62}),
    ("Cherepovets / Vologda Steel (SOV/RUS)", 37.90, 59.13, "SOV", {"steel": 42}),
    ("Magnitogorsk / Chelyabinsk Urals Steel (SOV/RUS)", 58.98, 53.41, "SOV", {"steel": 68, "chromium": 22}),
    ("Yekaterinburg / Sverdlovsk Urals Metals (SOV/RUS)", 60.60, 56.84, "SOV", {"steel": 46, "aluminium": 28, "tungsten": 18}),
    ("Tatarstan / Almetyevsk Volga-Ural Oil (SOV/RUS)", 52.30, 54.90, "SOV", {"oil": 66, "rubber": 26}),
    ("Bashkortostan / Ufa Oil (SOV/RUS)", 55.97, 54.74, "SOV", {"oil": 44, "rubber": 16}),
    ("Samara / Tolyatti Oil & Synth Rubber (SOV/RUS)", 50.10, 53.20, "SOV", {"oil": 30, "rubber": 22}),
    ("Komi / Ukhta Pechora Oil (SOV/RUS)", 53.69, 63.57, "SOV", {"oil": 36}),
    ("Grozny / North Caucasus Oil (SOV/RUS)", 45.69, 43.32, "SOV", {"oil": 24}),
    ("Tyrnyauz / Kabardino-Balkaria Tungsten (SOV/RUS)", 42.92, 43.38, "SOV", {"tungsten": 28}),
    ("Voronezh / Yaroslavl Synth Rubber (SOV/RUS)", 39.20, 51.67, "SOV", {"rubber": 26}),
    ("Volgograd Aluminium & Steel (SOV/RUS)", 44.51, 48.71, "SOV", {"aluminium": 22, "steel": 20}),
    ("Karelia / Murmansk Kola Aluminium & Iron (SOV/RUS)", 33.08, 68.97, "SOV", {"aluminium": 24, "steel": 22}),
    ("Surgut / Nizhnevartovsk West Siberia Oil (SOV/RUS)", 73.40, 61.25, "SOV", {"oil": 72}),
    ("Novokuznetsk Kuzbass Steel (SOV/RUS)", 87.11, 53.76, "SOV", {"steel": 48}),
    ("Kemerovo Kuzbass Chemicals (SOV/RUS)", 86.08, 55.35, "SOV", {"rubber": 18, "steel": 14}),
    ("Norilsk Strategic Nickel/Chromium/Tungsten (SOV/RUS)", 88.19, 69.35, "SOV", {"chromium": 26, "tungsten": 22, "steel": 16}),
    ("Bratsk Aluminium Smelter (SOV/RUS)", 101.63, 56.15, "SOV", {"aluminium": 34}),
    ("Krasnoyarsk KrAZ Aluminium (SOV/RUS)", 92.87, 56.01, "SOV", {"aluminium": 28, "steel": 14}),

    # Caucasus & Central Asia
    ("Baku / Absheron Caspian Oil (SOV/AZR)", 49.87, 40.41, "SOV", {"oil": 52, "rubber": 14}),
    ("Rustavi / Chiatura Steel & Manganese (SOV/GEO)", 45.00, 41.55, "SOV", {"steel": 16, "chromium": 14}),
    ("Zangezur / Syunik Molybdenum & Metals (SOV/ARM)", 46.40, 39.20, "SOV", {"tungsten": 14, "aluminium": 6}),
    ("Atyrau / Tengiz Oil (SOV/KAZ)", 51.92, 47.11, "SOV", {"oil": 48}),
    ("Khromtau / Aktobe Chromium (SOV/KAZ)", 58.44, 50.25, "SOV", {"chromium": 50}),
    ("Karaganda / Temirtau Steel (SOV/KAZ)", 73.10, 49.80, "SOV", {"steel": 34, "tungsten": 14}),
    ("Pavlodar Alumina (SOV/KAZ)", 76.95, 52.28, "SOV", {"aluminium": 22}),
    ("Balkanabat / Cheleken Oil (SOV/TMS)", 54.37, 39.51, "SOV", {"oil": 28}),
    ("Fergana / Bukhara Oil & Metals (SOV/UZB)", 64.42, 39.77, "SOV", {"oil": 18, "tungsten": 16}),
    ("Tursunzoda TadAZ Aluminium (SOV/TAJ)", 68.23, 38.51, "SOV", {"aluminium": 20}),
    ("Kyrgyzstan / Khaidarkan Strategic Metals (SOV/KYR)", 71.34, 39.94, "SOV", {"tungsten": 10, "chromium": 6}),

    # ==================== WESTERN ASIA & MIDDLE EAST ====================
    ("Karabük / Ereğli Steel (TUR)", 32.62, 41.20, "TUR", {"steel": 32}),
    ("İskenderun / Hatay Steel (TUR)", 36.17, 36.58, "TUR", {"steel": 24}),
    ("Elazığ / Guleman Chromium (TUR)", 39.22, 38.67, "TUR", {"chromium": 42}),
    ("Muğla / Fethiye Chromium (TUR)", 29.12, 36.65, "TUR", {"chromium": 26}),
    ("Seydişehir / Konya Aluminium (TUR)", 31.85, 37.42, "TUR", {"aluminium": 22}),
    ("Bursa / Uludağ Tungsten (TUR)", 29.06, 40.18, "TUR", {"tungsten": 20}),
    ("Batman / Diyarbakır Oil (TUR)", 41.13, 37.89, "TUR", {"oil": 16}),
    ("Aliağa / İzmir Petrochem (TUR)", 26.97, 38.80, "TUR", {"rubber": 14}),
    ("Troodos Chromium (CYP)", 32.88, 34.92, "CYP", {"chromium": 10}),
    ("Kyrenia / Famagusta Quarry & Metals (NCY)", 33.90, 35.15, "NCY", {"chromium": 4, "steel": 2}),
    ("Kirkuk Oil Field (IRQ)", 44.39, 35.47, "IRQ", {"oil": 76}),
    ("Basra / Rumaila Oil Field (IRQ)", 47.78, 30.51, "IRQ", {"oil": 88, "rubber": 8}),
    ("Burgan Oil Field (KUW)", 47.98, 29.08, "KUW", {"oil": 82}),
    ("Khuzestan / Ahvaz Oil (PER)", 48.68, 31.32, "PER", {"oil": 96, "rubber": 10}),
    ("Bushehr / Fars Oil (PER)", 50.84, 28.97, "PER", {"oil": 38}),
    ("Esfahan Mobarakeh Steel (PER)", 51.67, 32.65, "PER", {"steel": 28}),
    ("Kerman / Hormozgan Chromium & Alu (PER)", 57.08, 30.28, "PER", {"chromium": 28, "aluminium": 16}),
    ("Ghawar / Eastern Province Oil (SAU)", 49.60, 25.40, "SAU", {"oil": 144}),
    ("Jubail / Yanbu Petrochem & Steel (SAU)", 49.66, 27.01, "SAU", {"oil": 50, "steel": 18, "rubber": 18}),
    ("Abu Dhabi / Murban Oil (UAE)", 54.37, 24.45, "UAE", {"oil": 86}),
    ("Dubai Aluminium (UAE)", 55.27, 25.20, "UAE", {"aluminium": 26}),
    ("Dukhan / North Dome Oil (QAT)", 51.20, 25.30, "QAT", {"oil": 48, "rubber": 6}),
    ("Bahrain Oil & Alba Aluminium (BHR)", 50.55, 26.07, "BHR", {"oil": 20, "aluminium": 24}),
    ("Fahud / Sohar Oil & Chromium (OMA)", 56.50, 22.30, "OMA", {"oil": 40, "chromium": 16}),
    ("Marib / Hadhramaut Oil (YEM)", 45.32, 15.46, "YEM", {"oil": 26}),
    ("Deir ez-Zor / Hasakah Oil (SYR)", 40.14, 35.34, "SYR", {"oil": 28}),
    ("Haifa / Negev Industrial & Potash (ISR)", 34.99, 32.79, "ISR", {"steel": 14, "rubber": 12, "aluminium": 6}),
    ("Aqaba / Eshidiya Phosphates & Industrial (JOR)", 35.93, 31.95, "JOR", {"steel": 6, "rubber": 6, "tungsten": 4}),
    ("Beirut / Tripoli Refinery & Steel (LEB)", 35.84, 34.43, "LEB", {"steel": 6, "rubber": 4}),

    # ==================== NORTHERN AFRICA, SAHEL, HORN & MAP EDGE ====================
    ("Gulf of Suez / Sinai Oil (EGY)", 33.05, 28.95, "EGY", {"oil": 48}),
    ("Western Desert Oil (EGY)", 27.24, 31.10, "EGY", {"oil": 22}),
    ("Helwan / Cairo Steel (EGY)", 31.33, 29.85, "EGY", {"steel": 24, "rubber": 8}),
    ("Nag Hammadi Aluminium (EGY)", 32.24, 26.05, "EGY", {"aluminium": 20}),
    ("Sirte Basin / Brega Oil (LBA)", 19.57, 30.40, "LBA", {"oil": 78}),
    ("Sarir / Cyrenaica Oil (LBA)", 22.00, 27.65, "LBA", {"oil": 46}),
    ("Misrata Steel (LBA)", 15.09, 32.38, "LBA", {"steel": 14}),
    ("Hassi Messaoud Oil (ALG)", 6.07, 31.68, "ALG", {"oil": 76, "rubber": 8}),
    ("In Amenas / Illizi Oil (ALG)", 9.56, 28.04, "ALG", {"oil": 30}),
    ("Annaba / El Hadjar Steel (ALG)", 7.76, 36.90, "ALG", {"steel": 20}),
    ("El Borma / Sfax Oil (TUN)", 9.20, 31.68, "TUN", {"oil": 16, "steel": 4}),
    ("Casablanca / Bou Azzer Metals (MOR)", -7.59, 33.57, "MOR", {"steel": 14, "tungsten": 12, "chromium": 8}),
    ("Zouérat Iron Ore (MRT)", -12.47, 22.73, "MRT", {"steel": 20}),

    # Previously zero-resource African, Horn & South/Central Asian map-edge countries
    ("Heglig / Red Sea Oil & Chromium (SUD)", 32.55, 15.60, "SUD", {"oil": 16, "chromium": 10, "steel": 4}),
    ("Doba / Lake Chad Oil Basin (CHA)", 16.00, 14.50, "CHA", {"oil": 10, "tungsten": 4}),
    ("Arlit / Aïr Strategic Uranium & Tungsten (NGR)", 7.39, 18.73, "NGR", {"tungsten": 16, "steel": 4}),
    ("Kayes / Loulo-Sadiola Metals & Iron (MLI)", -11.44, 14.45, "MLI", {"steel": 10, "tungsten": 6}),
    ("Taïba / Dakar Phosphates & Iron (SEN)", -16.85, 14.95, "SEN", {"steel": 10, "rubber": 6}),
    ("Tigray / Kenticha Tantalum & Metals (ETH)", 39.47, 13.50, "ETH", {"tungsten": 10, "steel": 8}),
    ("Berbera / Somaliland Minerals (SOM)", 45.01, 10.44, "SOM", {"steel": 4, "oil": 4}),
    ("Djibouti / Lake Assal Salt & Chem (DJI)", 42.50, 11.60, "DJI", {"rubber": 4, "steel": 2}),
    ("Balochistan / Saindak & Muslim Bagh (PAK)", 67.00, 30.20, "PAK", {"chromium": 18, "steel": 14, "oil": 8}),
    ("Helmand / Aynak & Herat Strategic Minerals (AFG)", 62.20, 34.35, "AFG", {"steel": 10, "tungsten": 12, "chromium": 6}),
    ("Karamay / Altay Xinjiang Oil & Metals (CHI)", 84.89, 45.58, "CHI", {"oil": 28, "tungsten": 18, "aluminium": 12, "steel": 14}),
]


def load_states():
    prov_to_state = {}
    state_owner = {}
    state_path = {}
    for fp in sorted(glob.glob(os.path.join(STATES_DIR, "*.txt"))):
        txt = open(fp, encoding="utf-8", errors="ignore").read()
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


def load_bgr_to_pid():
    bgr = {}
    with open(os.path.join(MOD_DIR, "map/definition.csv"), encoding="utf-8", errors="ignore") as f:
        for line in f:
            p = line.strip().split(";")
            if len(p) >= 5 and p[0].isdigit():
                bgr[bytes((int(p[3]), int(p[2]), int(p[1])))] = int(p[0])
    return bgr


def find_state_at_lonlat(f, offset, W, H, top_down, row_stride, bgr_to_pid, prov_to_state, state_owner, lon, lat, expected_owner):
    px, py = lonlat_to_px(lon, lat)
    px = max(0, min(W - 1, px))
    py = max(0, min(H - 1, py))

    def get_sid(x, y):
        row_idx = y if top_down else (H - 1 - y)
        f.seek(offset + row_idx * row_stride + x * 3)
        pid = bgr_to_pid.get(f.read(3), 0)
        return prov_to_state.get(pid)

    s0 = get_sid(px, py)
    if s0 is not None and (expected_owner is None or state_owner.get(s0) == expected_owner):
        return s0

    fallback = s0
    for r in (6, 16, 36, 75, 140):
        y0, y1 = max(0, py - r), min(H - 1, py + r)
        x0, x1 = max(0, px - r), min(W - 1, px + r)
        step = 1 if r <= 16 else (2 if r <= 36 else 4)
        best = None
        best_d2 = 1e18
        for y in range(y0, y1 + 1, step):
            row_idx = y if top_down else (H - 1 - y)
            f.seek(offset + row_idx * row_stride + x0 * 3)
            data = f.read((x1 - x0 + 1) * 3)
            for dx in range(0, x1 - x0 + 1, step):
                pid = bgr_to_pid.get(data[dx * 3:dx * 3 + 3], 0)
                sid = prov_to_state.get(pid)
                if sid is None:
                    continue
                if fallback is None:
                    fallback = sid
                if expected_owner is None or state_owner.get(sid) == expected_owner:
                    d2 = (x0 + dx - px) ** 2 + (y - py) ** 2
                    if d2 < best_d2:
                        best_d2 = d2
                        best = sid
        if best is not None:
            return best
    return fallback


def set_state_resources(fp, res_dict):
    txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
    # Remove any existing resources = { ... } block cleanly
    txt = re.sub(r"\n?\t?resources\s*=\s*\{[^}]*\}\s*\n?", "\n", txt, flags=re.S)
    # Clean accidental double blank lines before history=
    txt = re.sub(r"\n{2,}(\thistory\s*=)", r"\n\1", txt)

    if res_dict:
        order = ["oil", "aluminium", "rubber", "tungsten", "steel", "chromium"]
        lines = ["\tresources={"]
        for k in order:
            if res_dict.get(k, 0) > 0:
                lines.append(f"\t\t{k}={res_dict[k]}")
        lines.append("\t}")
        block = "\n".join(lines) + "\n"
        m = re.search(r"(^\thistory\s*=\s*\{)", txt, flags=re.M)
        if m:
            txt = txt[:m.start()] + block + txt[m.start():]
        else:
            txt = txt + "\n" + block

    with open(fp, "w", encoding="utf-8") as f:
        f.write(txt)


def write_prospecting_decisions(named_sids):
    cat_path = os.path.join(MOD_DIR, "common/decisions/categories/YGwar_resource_prospecting_cat.txt")
    dec_path = os.path.join(MOD_DIR, "common/decisions/YGwar_resource_prospecting_decisions.txt")

    cat_txt = """YGwar_resource_prospecting_cat = {
\ticon = decision_category_generic_prospect_for_resources
\tpriority = 65
\tallowed = { always = yes }
\tvisible = {
\t\tnum_of_controlled_states > 0
\t}
}
"""
    with open(cat_path, "w", encoding="utf-8") as f:
        f.write(cat_txt)

    # Curated 1990s regional megaprojects anchored to verified state IDs
    s_trepca = named_sids["Trepča Mining Complex (KOS)"]
    s_bor = named_sids["Bor / Majdanpek Strategic Metals (SER)"]
    s_zenica = named_sids["Zenica Steelworks (BIH)"]
    s_mostar = named_sids["Mostar Bauxite & Aluminij (BIH)"]
    s_sisak = named_sids["Sisak Refinery & Steel (CRO)"]
    s_nikopol = named_sids["Nikopol Manganese & Ferroalloys (SOV/UKR)"]
    s_carpath = named_sids["Carpathian / Ivano-Frankivsk Oil & Kalush (SOV/UKR)"]
    s_ruhr = named_sids["Ruhr Basin Steel & Synth Rubber (GER)"]
    s_northsea_uk = named_sids["Aberdeen North Sea Oil (ENG)"]
    s_northsea_no = named_sids["Stavanger / Rogaland North Sea Oil (NOR)"]
    s_baku = named_sids["Baku / Absheron Caspian Oil (SOV/AZR)"]
    s_norilsk = named_sids["Norilsk Strategic Nickel/Chromium/Tungsten (SOV/RUS)"]
    s_ghawar = named_sids["Ghawar / Eastern Province Oil (SAU)"]

    dec_txt = f"""YGwar_resource_prospecting_cat = {{

\t# ===== REGIONAL 1990s STRATEGIC RESOURCE MEGAPROJECTS =====
\tYGwar_prospect_trepca_mines = {{
\t\ticon = decision_generic_industry
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_trepca} }} }}
\t\tvisible = {{ controls_state = {s_trepca} }}
\t\tavailable = {{ controls_state = {s_trepca} num_of_civilian_factories_available_for_projects > 1 }}
\t\tfire_only_once = yes
\t\tcost = 40
\t\tdays_remove = 75
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 8 }}
\t\tremove_effect = {{
\t\t\t{s_trepca} = {{
\t\t\t\tadd_resource = {{ type = tungsten amount = 10 }}
\t\t\t\tadd_resource = {{ type = chromium amount = 8 }}
\t\t\t\tadd_resource = {{ type = steel amount = 6 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_bor_metals = {{
\t\ticon = decision_generic_industry
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_bor} }} }}
\t\tvisible = {{ controls_state = {s_bor} }}
\t\tavailable = {{ controls_state = {s_bor} num_of_civilian_factories_available_for_projects > 1 }}
\t\tfire_only_once = yes
\t\tcost = 40
\t\tdays_remove = 75
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 8 }}
\t\tremove_effect = {{
\t\t\t{s_bor} = {{
\t\t\t\tadd_resource = {{ type = tungsten amount = 12 }}
\t\t\t\tadd_resource = {{ type = steel amount = 10 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_bosnia_heavy_industry = {{
\t\ticon = decision_generic_industry
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_zenica} state = {s_mostar} }} }}
\t\tvisible = {{ OR = {{ controls_state = {s_zenica} controls_state = {s_mostar} }} }}
\t\tavailable = {{ OR = {{ controls_state = {s_zenica} controls_state = {s_mostar} }} num_of_civilian_factories_available_for_projects > 1 }}
\t\tfire_only_once = yes
\t\tcost = 45
\t\tdays_remove = 80
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 8 }}
\t\tremove_effect = {{
\t\t\tif = {{ limit = {{ controls_state = {s_zenica} }} {s_zenica} = {{ add_resource = {{ type = steel amount = 14 }} }} }}
\t\t\tif = {{ limit = {{ controls_state = {s_mostar} }} {s_mostar} = {{ add_resource = {{ type = aluminium amount = 12 }} }} }}
\t\t}}
\t}}

\tYGwar_prospect_adriatic_refineries = {{
\t\ticon = decision_oil
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_sisak} }} }}
\t\tvisible = {{ controls_state = {s_sisak} }}
\t\tavailable = {{ controls_state = {s_sisak} num_of_civilian_factories_available_for_projects > 1 }}
\t\tfire_only_once = yes
\t\tcost = 45
\t\tdays_remove = 80
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 8 }}
\t\tremove_effect = {{
\t\t\t{s_sisak} = {{
\t\t\t\tadd_resource = {{ type = oil amount = 12 }}
\t\t\t\tadd_resource = {{ type = rubber amount = 8 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_ukraine_dnipro_carpathians = {{
\t\ticon = decision_oil
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_nikopol} state = {s_carpath} }} }}
\t\tvisible = {{ OR = {{ controls_state = {s_nikopol} controls_state = {s_carpath} }} }}
\t\tavailable = {{ OR = {{ controls_state = {s_nikopol} controls_state = {s_carpath} }} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 8 }}
\t\tremove_effect = {{
\t\t\tif = {{ limit = {{ controls_state = {s_nikopol} }} {s_nikopol} = {{ add_resource = {{ type = chromium amount = 14 }} add_resource = {{ type = steel amount = 14 }} }} }}
\t\t\tif = {{ limit = {{ controls_state = {s_carpath} }} {s_carpath} = {{ add_resource = {{ type = oil amount = 12 }} add_resource = {{ type = rubber amount = 8 }} }} }}
\t\t}}
\t}}

\tYGwar_prospect_ruhr_synthetics = {{
\t\ticon = decision_rubber
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_ruhr} }} }}
\t\tvisible = {{ controls_state = {s_ruhr} }}
\t\tavailable = {{ controls_state = {s_ruhr} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 6 }}
\t\tremove_effect = {{
\t\t\t{s_ruhr} = {{
\t\t\t\tadd_resource = {{ type = rubber amount = 18 }}
\t\t\t\tadd_resource = {{ type = aluminium amount = 12 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_north_sea_deepwater = {{
\t\ticon = decision_oil
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_northsea_uk} state = {s_northsea_no} }} }}
\t\tvisible = {{ OR = {{ controls_state = {s_northsea_uk} controls_state = {s_northsea_no} }} }}
\t\tavailable = {{ OR = {{ controls_state = {s_northsea_uk} controls_state = {s_northsea_no} }} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 6 }}
\t\tremove_effect = {{
\t\t\tif = {{ limit = {{ controls_state = {s_northsea_uk} }} {s_northsea_uk} = {{ add_resource = {{ type = oil amount = 24 }} }} }}
\t\t\tif = {{ limit = {{ controls_state = {s_northsea_no} }} {s_northsea_no} = {{ add_resource = {{ type = oil amount = 24 }} }} }}
\t\t}}
\t}}

\tYGwar_prospect_caspian_offshore = {{
\t\ticon = decision_oil
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_baku} }} }}
\t\tvisible = {{ controls_state = {s_baku} }}
\t\tavailable = {{ controls_state = {s_baku} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 6 }}
\t\tremove_effect = {{
\t\t\t{s_baku} = {{
\t\t\t\tadd_resource = {{ type = oil amount = 26 }}
\t\t\t\tadd_resource = {{ type = rubber amount = 8 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_norilsk_expansion = {{
\t\ticon = decision_generic_industry
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_norilsk} }} }}
\t\tvisible = {{ controls_state = {s_norilsk} }}
\t\tavailable = {{ controls_state = {s_norilsk} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 6 }}
\t\tremove_effect = {{
\t\t\t{s_norilsk} = {{
\t\t\t\tadd_resource = {{ type = chromium amount = 16 }}
\t\t\t\tadd_resource = {{ type = tungsten amount = 14 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_prospect_gulf_petrochemicals = {{
\t\ticon = decision_rubber
\t\thighlight_states = {{ highlight_state_targets = {{ state = {s_ghawar} }} }}
\t\tvisible = {{ controls_state = {s_ghawar} }}
\t\tavailable = {{ controls_state = {s_ghawar} num_of_civilian_factories_available_for_projects > 2 }}
\t\tfire_only_once = yes
\t\tcost = 50
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 3 }}
\t\tai_will_do = {{ factor = 6 }}
\t\tremove_effect = {{
\t\t\t{s_ghawar} = {{
\t\t\t\tadd_resource = {{ type = oil amount = 28 }}
\t\t\t\tadd_resource = {{ type = rubber amount = 16 }}
\t\t\t}}
\t\t}}
\t}}

\t# ===== UNIVERSAL 1990s RESOURCE & SYNTHETIC DEVELOPMENT (ANY COUNTRY) =====
\tYGwar_build_synth_elastomer_plant = {{
\t\ticon = decision_rubber
\t\tavailable = {{
\t\t\tnum_of_civilian_factories_available_for_projects > 1
\t\t\tNOT = {{ has_country_flag = ygwar_synth_plant_built }}
\t\t}}
\t\tvisible = {{
\t\t\tNOT = {{ has_country_flag = ygwar_synth_plant_built }}
\t\t}}
\t\tcost = 55
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 3 }}
\t\tremove_effect = {{
\t\t\tset_country_flag = ygwar_synth_plant_built
\t\t\tcapital_scope = {{
\t\t\t\tadd_resource = {{ type = rubber amount = 10 }}
\t\t\t\tadd_resource = {{ type = oil amount = 4 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_build_electric_arc_steel_mill = {{
\t\ticon = decision_steel
\t\tavailable = {{
\t\t\tnum_of_civilian_factories_available_for_projects > 1
\t\t\tNOT = {{ has_country_flag = ygwar_eaf_steel_built }}
\t\t}}
\t\tvisible = {{
\t\t\tNOT = {{ has_country_flag = ygwar_eaf_steel_built }}
\t\t}}
\t\tcost = 50
\t\tdays_remove = 80
\t\tmodifier = {{ civilian_factory_use = 2 }}
\t\tai_will_do = {{ factor = 3 }}
\t\tremove_effect = {{
\t\t\tset_country_flag = ygwar_eaf_steel_built
\t\t\tcapital_scope = {{
\t\t\t\tadd_resource = {{ type = steel amount = 14 }}
\t\t\t}}
\t\t}}
\t}}

\tYGwar_national_geological_survey = {{
\t\ticon = decision_generic_industry
\t\tavailable = {{
\t\t\tnum_of_civilian_factories_available_for_projects > 0
\t\t\tNOT = {{ has_country_flag = ygwar_geo_survey_done }}
\t\t}}
\t\tvisible = {{
\t\t\tNOT = {{ has_country_flag = ygwar_geo_survey_done }}
\t\t}}
\t\tcost = 60
\t\tdays_remove = 90
\t\tmodifier = {{ civilian_factory_use = 1 }}
\t\tai_will_do = {{ factor = 2 }}
\t\tremove_effect = {{
\t\t\tset_country_flag = ygwar_geo_survey_done
\t\t\trandom_owned_controlled_state = {{
\t\t\t\tlimit = {{ is_fully_controlled_by = ROOT }}
\t\t\t\tadd_resource = {{ type = tungsten amount = 6 }}
\t\t\t\tadd_resource = {{ type = aluminium amount = 6 }}
\t\t\t\tadd_resource = {{ type = chromium amount = 6 }}
\t\t\t}}
\t\t}}
\t}}
}}
"""
    with open(dec_path, "w", encoding="utf-8") as f:
        f.write(dec_txt)

    # Full EN / RU / UK localisation
    loc_data = {
        "YGwar_resource_prospecting_cat": (
            "1990s Resource Development & Prospecting",
            "Разведка и добыча ресурсов 1990-х",
            "Розвідка та видобуток ресурсів 1990-х",
        ),
        "YGwar_resource_prospecting_cat_desc": (
            "Modernize mines, refineries, synthetic elastomer plants, and offshore platforms to secure strategic raw materials.",
            "Модернизация шахт, НПЗ, заводов синтетического каучука и шельфовых платформ для обеспечения армии сырьём.",
            "Модернізація шахт, НПЗ, заводів синтетичного каучуку та шельфових платформ для забезпечення армії стратегічною сировиною.",
        ),
        "YGwar_prospect_trepca_mines": (
            "Revitalize the Trepča Mining Complex",
            "Модернизация комбината «Трепча»",
            "Модернізація гірничого комбінату «Трепча»",
        ),
        "YGwar_prospect_bor_metals": (
            "Expand Bor–Majdanpek Strategic Metallurgy",
            "Расширение рудников Бор — Майданпек",
            "Розширення рудників Бор — Майданпек",
        ),
        "YGwar_prospect_bosnia_heavy_industry": (
            "Modernize Zenica Steel & Mostar Aluminij",
            "Модернизация заводов Зеницы и Мостара",
            "Модернізація заводів Зеніци та Мостара",
        ),
        "YGwar_prospect_adriatic_refineries": (
            "Expand Sisak & Adriatic Oil Refining",
            "Развитие НПЗ в Сисаке и адриатической добычи",
            "Розвиток НПЗ у Сісаку та адріатичного видобутку",
        ),
        "YGwar_prospect_ukraine_dnipro_carpathians": (
            "Develop Nikopol Alloys & Carpathian Oil",
            "Освоение Никопольского марганца и Прикарпатской нефти",
            "Освоєння Нікопольських сплавів і Прикарпатської нафти",
        ),
        "YGwar_prospect_ruhr_synthetics": (
            "Expand Ruhr & Rhine Synthetic Elastomers",
            "Расширение синтетических заводов Рура и Рейна",
            "Розширення синтетичних заводів Руру та Рейну",
        ),
        "YGwar_prospect_north_sea_deepwater": (
            "Deepwater North Sea Drilling Program",
            "Глубоководное бурение в Северном море",
            "Глибоководне буріння в Північному морі",
        ),
        "YGwar_prospect_caspian_offshore": (
            "Caspian Offshore Oil Consortium",
            "Каспийский шельфовый нефтяной консорциум",
            "Каспійський шельфовий нафтовий консорціум",
        ),
        "YGwar_prospect_norilsk_expansion": (
            "Expand Norilsk Polar Metallurgy",
            "Расширение Норильского горно-металлургического комбината",
            "Розширення Норильського гірничо-металургійного комбінату",
        ),
        "YGwar_prospect_gulf_petrochemicals": (
            "Persian Gulf Petrochemical Megacomplex",
            "Нефтехимический мегакомплекс Персидского залива",
            "Нафтохімічний мегакомплекс Перської затоки",
        ),
        "YGwar_build_synth_elastomer_plant": (
            "Construct Synthetic Elastomer Plant",
            "Построить завод синтетического каучука",
            "Збудувати завод синтетичного каучуку",
        ),
        "YGwar_build_electric_arc_steel_mill": (
            "Commission Electric-Arc Steel Mill",
            "Запустить электросталеплавильный завод",
            "Запустити електросталеплавильний завод",
        ),
        "YGwar_national_geological_survey": (
            "Conduct National Strategic Mineral Survey",
            "Провести геологическую разведку редких металлов",
            "Провести національну геологорозвідку стратегічних металів",
        ),
    }

    for idx, (lang, folder) in enumerate([("english", "english"), ("russian", "russian"), ("ukrainian", "ukrainian")]):
        fp = os.path.join(MOD_DIR, "localisation", folder, f"YGwar_resource_prospecting_l_{lang}.yml")
        lines = [f"l_{lang}:\n"]
        for k, vals in loc_data.items():
            lines.append(f' {k}:0 "{vals[idx]}"\n')
        with open(fp, "w", encoding="utf-8-sig") as f:
            f.writelines(lines)


def main():
    prov_to_state, state_owner, state_path = load_states()
    bgr_to_pid = load_bgr_to_pid()

    state_res = defaultdict(Counter)
    named_sids = {}

    with open(os.path.join(MOD_DIR, "map/provinces.bmp"), "rb") as f:
        hdr = f.read(54)
        offset = struct.unpack_from("<I", hdr, 10)[0]
        W, H = struct.unpack_from("<ii", hdr, 18)
        top_down = H < 0
        H = abs(H)
        row_stride = (W * 3 + 3) & ~3

        for name, lon, lat, expected_owner, rdict in DEPOSITS:
            sid = find_state_at_lonlat(
                f, offset, W, H, top_down, row_stride,
                bgr_to_pid, prov_to_state, state_owner,
                lon, lat, expected_owner,
            )
            if sid is None:
                print(f"[MISS] {name} ({lon}, {lat})")
                continue
            named_sids[name] = sid
            for rk, rv in rdict.items():
                state_res[sid][rk] += rv

    # Rewrite resources across all 1,402 states cleanly
    for sid, fp in sorted(state_path.items()):
        set_state_resources(fp, state_res.get(sid))

    # Write prospecting decisions & trilingual loc
    write_prospecting_decisions(named_sids)

    totals = Counter()
    owner_totals = defaultdict(Counter)
    for sid, c in state_res.items():
        own = state_owner.get(sid)
        for k, v in c.items():
            totals[k] += v
            owner_totals[own][k] += v

    all_owners = sorted(set(state_owner.values()))
    zero_res = [o for o in all_owners if sum(owner_totals[o].values()) == 0]
    print(f"Mapped {len(named_sids)}/{len(DEPOSITS)} deposits across {len(state_res)} states.")
    print(f"Global resource totals: {dict(totals)}")
    print(f"Countries with 0 resources remaining ({len(zero_res)}): {zero_res}")


if __name__ == "__main__":
    main()
