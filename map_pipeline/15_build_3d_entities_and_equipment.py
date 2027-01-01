#!/usr/bin/env python3
"""
Module 6: 3D Unit Entities Foundation, 1990s Tactical Camo DDS Textures, and
Authentic 1990-1999 Country-Specific Equipment Localisation (EN & RU) for 30 nations.
"""
import os
import struct
import numpy as np
from PIL import Image, ImageFilter

MOD_DIR = "/home/antigravity/repos/YGwar"
ENTITIES_DIR = os.path.join(MOD_DIR, "gfx", "entities")
TEX_DIR = os.path.join(MOD_DIR, "gfx", "models", "units", "textures")
LOC_REP = os.path.join(MOD_DIR, "localisation", "replace")

def save_dds_argb32(img_rgba: Image.Image, out_path: str):
    img = img_rgba.convert("RGBA")
    w, h = img.size
    arr = np.array(img, dtype=np.uint8)
    bgra = arr[:, :, [2, 1, 0, 3]].tobytes()
    magic = b"DDS "
    header = struct.pack(
        "<7I11I8I5I",
        124, 0x1 | 0x2 | 0x4 | 0x8 | 0x1000, h, w, w * 4, 0, 0,
        *([0] * 11),
        32, 0x1 | 0x40, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        0x1000, 0, 0, 0, 0
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(magic + header + bgra)

def make_camo_tile(seed, palette, weights, size=256):
    """Generate a seamless tileable 1990s military camouflage texture (256x256 RGBA)."""
    rng = np.random.default_rng(seed)
    # Periodic multi-octave smooth noise for crisp camo blobs
    y, x = np.mgrid[0:size, 0:size].astype(np.float32) / size * 2.0 * np.pi
    field = np.zeros((size, size), dtype=np.float32)
    for freq, amp in ((2, 1.0), (4, 0.55), (7, 0.30), (11, 0.14)):
        ph1, ph2 = rng.uniform(0, 2 * np.pi, 2)
        ph3, ph4 = rng.uniform(0, 2 * np.pi, 2)
        field += amp * np.sin(freq * x + ph1) * np.cos(freq * y + ph2)
        field += 0.65 * amp * np.cos(freq * (x + y) + ph3) * np.sin(freq * (x - y) + ph4)
    # Normalize to [0, 1]
    fmin, fmax = field.min(), field.max()
    fn = (field - fmin) / max(1e-6, fmax - fmin)

    # Quantize into palette bands by cumulative weights
    out = np.zeros((size, size, 3), dtype=np.uint8)
    cdf = np.cumsum(weights)
    cdf = cdf / cdf[-1]
    prev = -0.01
    for col, th in zip(palette, cdf):
        mask = (fn > prev) & (fn <= th + 0.001)
        out[mask] = col
        prev = th

    # Subtle fabric weave / weathered paint grain
    grain = rng.normal(0, 4.5, (size, size, 1))
    out = np.clip(out.astype(np.float32) + grain, 0, 255).astype(np.uint8)
    img = Image.fromarray(out, mode="RGB").filter(ImageFilter.SMOOTH_MORE).convert("RGBA")
    return img

def generate_camo_textures():
    os.makedirs(TEX_DIR, exist_ok=True)
    specs = {
        # Yugoslav JNA SMB Olive-Drab weathered paint
        "ygwar_camo_jna_olive.dds": (
            1990,
            [(76, 84, 58), (88, 96, 66), (64, 72, 49), (98, 104, 74)],
            [0.35, 0.35, 0.20, 0.10],
        ),
        # 1990s Balkan M89/M93 Oakleaf Woodland (Croatia/Bosnia/Serbia/Slovenia)
        "ygwar_camo_balkan_woodland.dds": (
            1993,
            [(46, 64, 42), (92, 108, 62), (104, 76, 48), (30, 34, 28)],
            [0.36, 0.26, 0.24, 0.14],
        ),
        # NATO 1990s CARC 3-Tone Woodland (Germany/France/UK/Italy/Greece)
        "ygwar_camo_nato_tricolor.dds": (
            1995,
            [(52, 72, 46), (112, 82, 54), (32, 34, 32)],
            [0.52, 0.28, 0.20],
        ),
        # 1990s Desert Storm / MENA Sand & Ochre Camo
        "ygwar_camo_desert_90s.dds": (
            1991,
            [(194, 172, 134), (168, 142, 104), (134, 106, 76), (212, 194, 158)],
            [0.42, 0.28, 0.16, 0.14],
        ),
    }
    for fname, (seed, pal, wts) in specs.items():
        img = make_camo_tile(seed, pal, wts)
        save_dds_argb32(img, os.path.join(TEX_DIR, fname))
    return len(specs)

def generate_3d_entities_asset():
    """
    Create safe HOI4 1.19.* entity overrides mapping custom YGwar nations to
    visually matching Eastern/Western/Desert vanilla base entities so the map
    renders cleanly immediately while giving drop-in hooks for custom .mesh files.
    """
    # Group nations by visual 1990s military silhouette archetype
    eastern_tags = ["YUG", "SER", "RSB", "RSK", "MNT", "VOJ", "MAC", "BUL", "ROM", "UKR", "BLR", "RUS", "DDR", "POL", "CZE", "SLO", "HUN", "ALB", "SYR", "LBA", "ALG", "ARM", "AZR", "GEO", "KAZ"]
    western_tags = ["CRO", "SVN", "BOS", "HRZ", "KOS", "GRE", "TUR", "ISR", "AUS", "SWI", "FIN", "SWE", "NOR", "DEN", "HOL", "BEL", "SPR", "POR", "IRE", "CYP"]
    desert_tags = ["IRQ", "PER", "SAU", "EGY", "JOR", "KUW", "UAE", "OMA", "YEM", "MOR", "TUN", "SUD", "ETH", "ERI"]

    lines = [
        "# YGwar 1990-1999 3D Unit Entity Foundation",
        "# Safe clone-based entity hooks for HOI4 1.19.*. Replace `clone = ...` with",
        "# `pdxmesh = ...` + `gfx/models/units/textures/ygwar_camo_*.dds` whenever",
        "# adding custom 3D .mesh models (M-84, BVP M-80A, MiG-29, JNA infantry, etc.).",
        "",
    ]

    for tag in eastern_tags:
        lines.append(f'entity = {{ name = "{tag}_infantry_entity" clone = "SOV_infantry_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_medium_armor_entity" clone = "SOV_medium_armor_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_mechanized_entity" clone = "SOV_mechanized_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_fighter_equipment_entity" clone = "SOV_fighter_equipment_entity" }}')
    lines.append("")
    for tag in western_tags:
        lines.append(f'entity = {{ name = "{tag}_infantry_entity" clone = "GER_infantry_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_medium_armor_entity" clone = "GER_medium_armor_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_mechanized_entity" clone = "ENG_mechanized_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_fighter_equipment_entity" clone = "ENG_fighter_equipment_entity" }}')
    lines.append("")
    for tag in desert_tags:
        lines.append(f'entity = {{ name = "{tag}_infantry_entity" clone = "ITA_infantry_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_medium_armor_entity" clone = "SOV_medium_armor_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_mechanized_entity" clone = "SOV_mechanized_entity" }}')
        lines.append(f'entity = {{ name = "{tag}_fighter_equipment_entity" clone = "SOV_fighter_equipment_entity" }}')

    os.makedirs(ENTITIES_DIR, exist_ok=True)
    out_path = os.path.join(ENTITIES_DIR, "YGwar_1990_units.asset")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(eastern_tags) + len(western_tags) + len(desert_tags)

# Authentic 1990-1999 country-specific equipment names:
# TAG -> (inf0, inf1, inf2, inf3, art1, art2, mbt0, mbt1, mbt2, mech1, ftr0, ftr1, tac0)
EQUIP_1990 = {
    "YUG": ("Zastava M70AB2", "Zastava M80 / M84", "Zastava M90", "Zastava M21 Prototype",
            "M-77 Oganj 128mm", "M-87 Orkan 262mm", "T-55A", "M-84", "M-84A / Vihor", "BVP M-80A",
            "MiG-21bis", "L-18 MiG-29B", "J-22 Orao / G-4 Super Galeb"),
    "SER": ("Zastava M70AB2", "Zastava M84 / M76", "Zastava M92", "Zastava M21",
            "M-77 Oganj", "Nora B-52 / Orkan", "T-55A", "M-84A", "M-84AS", "BVP M-80A",
            "MiG-21bis", "MiG-29B", "J-22 Orao"),
    "RSB": ("Zastava M70AB2", "Zastava M72 / M84", "Zastava M92", "Zastava M21",
            "122mm D-30J", "M-77 Oganj", "T-55", "M-84", "M-84A", "BVP M-80A",
            "J-21 Jastreb", "J-22 Orao", "G-4 Super Galeb"),
    "RSK": ("Zastava M70AB2", "Zastava M72", "Zastava M84", "Zastava M92",
            "130mm M-46", "M-63 Plamen", "T-55", "M-84", "M-84A", "BVP M-80A",
            "J-21 Jastreb", "J-22 Orao", "G-4 Super Galeb"),
    "CRO": ("AKM / Zastava M70", "Ero / APS-95", "FN FAL / G3A3", "VHS Prototype",
            "130mm M-46 / RAK-12", "155mm M1 / Grad", "T-55", "M-84A4 Snajper", "M-95 Degman", "BVP M-80A / LOV-1",
            "MiG-21bisD", "MiG-21UMD", "Mi-24V / Pilatus PC-9"),
    "HRZ": ("Zastava M70 / AKM", "FN FAL / G3", "APS-95", "G36K",
            "122mm D-30", "BM-21 Grad", "T-55", "M-84", "M-84A4", "BVP M-80A",
            "Mi-8MTV", "Mi-24D", "UTVA-75"),
    "BOS": ("Zastava M70AB2", "AK-47 / M84", "HK G3 / M16A1", "M16A2 / M4",
            "122mm D-30", "155mm M114 / Grad", "T-55", "T-55A / M-84", "M60A3 TTS", "BVP M-80A / M113A2",
            "Mi-8MTV", "Bell UH-1H", "J-21 Jastreb"),
    "SVN": ("SAR 80 / M70", "Zastava M70 / MP5", "FN F2000 Early", "FN F2000 S",
            "155mm TN90", "Soltam M-71", "T-55", "M-55S", "M-84", "Valuk 6x6 / BVP M-80",
            "PC-9M Hudournik", "Zlin 242L", "Bell 412"),
    "MNT": ("Zastava M70AB2", "Zastava M84", "Zastava M92", "HK G36",
            "122mm D-30J", "M-77 Oganj", "T-55", "M-84", "M-84A", "BVP M-80A",
            "G-4 Super Galeb", "MiG-21bis", "J-22 Orao"),
    "MAC": ("Zastava M70AB2", "AK-74", "M4 Carbine", "M4A1",
            "122mm M-30", "BM-21 Grad", "T-55", "T-72A", "T-72M1", "BTR-70 / TM-170",
            "Su-25 Frogfoot", "Mi-24V", "Su-25UB"),
    "KOS": ("AK-47 / Type 56", "Zastava M70", "HK G3 / M16", "HK G36",
            "120mm Mortar", "105mm M101", "T-55", "T-55AM", "M60A3", "M113 / Humvee",
            "UH-1H", "Bell 206", "PC-9"),
    "BUL": ("AK-47 / AKK", "Arsenal AR-M1", "Arsenal AR-M2F", "Arsenal AR-M9",
            "2S1 Gvozdika", "BM-21 Grad", "T-55AM2", "T-72M", "T-72M2", "BMP-23",
            "MiG-21bis", "MiG-29A", "Su-25K Frogfoot"),
    "ROM": ("PM md. 63", "PA md. 86 (5.45mm)", "PA md. 86 Tactical", "PA md. 97",
            "152mm M1981", "APR-40 / LAROM", "TR-580", "TR-85", "TR-85M1 Bizonul", "MLI-84",
            "MiG-21MF", "MiG-21 LanceR / MiG-29", "IAR-93 Vultur"),
    "GRE": ("HK G3A3", "HK G3A4 / FN MAG", "M16A2 / MP5", "M4A1 SOPMOD",
            "M109A2 155mm", "RM-70 / MLRS M270", "M48A5 MOLF", "Leopard 1A5 / M60A3", "Leopard 2A4", "ELVO Leonidas-2",
            "F-4E Phantom II", "F-16C Block 30 / Mirage 2000", "A-7H Corsair II"),
    "HUN": ("AMD-65", "AK-63D", "AK-63F", "Gepárd / Bren",
            "2S1 Gvozdika", "BM-21 Grad", "T-55A", "T-72M", "T-72M1", "BMP-1 / BTR-80",
            "MiG-21bis", "MiG-29B", "Su-22M3"),
    "ALB": ("ASH-78 (Type 56)", "ASH-82", "HK G3", "Beretta ARX",
            "130mm Type 59", "107mm Type 63", "Type 59", "Type 59M", "T-55A", "YW-531 APC",
            "Shenyang F-6", "Chengdu F-7A", "Harbin H-5"),
    "SOV": ("AK-74", "AKS-74 / PKM", "AK-74M", "AN-94 Abakan",
            "2S3 Akatsiya", "2S19 Msta-S / BM-30 Smerch", "T-64B / T-72A", "T-72B / T-80U", "T-90", "BMP-2 / BMP-3",
            "MiG-29 (9-13)", "Su-27 Flanker", "Su-24M / Su-25"),
    "RUS": ("AK-74", "AK-74M", "AS Val / VSS", "AK-74M Modernized",
            "2S19 Msta-S", "BM-30 Smerch", "T-72B", "T-80U", "T-90A", "BMP-2 / BMP-3",
            "MiG-29SMT", "Su-27SM", "Su-24M / Su-25T"),
    "UKR": ("AK-74", "AK-74M / Fort", "Vepr Prototype", "Fort-221",
            "2S19 Msta-S", "BM-30 Smerch", "T-64BV", "T-80UD", "T-84 Oplot", "BMP-2 / BTR-80",
            "MiG-29MU1", "Su-27S", "Su-24M / Su-25M1"),
    "GER": ("HK G3A3", "HK G3A4 / MG3", "HK G36", "HK G36A2",
            "M109A3G", "PzH 2000 / MARS", "Leopard 1A5", "Leopard 2A4", "Leopard 2A5", "Marder 1A3",
            "F-4F Phantom II", "MiG-29G / EF2000", "Panavia Tornado IDS"),
    "DDR": ("MPi-KM", "MPi-AK-74N", "MPi-AKS-74N", "Wieger StG-940",
            "2S1 Gvozdika", "RM-70", "T-55AM2B", "T-72M", "T-72S", "BMP-2",
            "MiG-21bis", "MiG-29A", "Su-22M4"),
    "FRA": ("FAMAS F1", "FAMAS G2", "FAMAS Valorisé", "FAMAS FELIN",
            "AMX-30 AuF1", "TRF1 / LRM M270", "AMX-30B2", "AMX-56 Leclerc S1", "Leclerc S2", "AMX-10P",
            "Mirage F1C", "Mirage 2000C / Rafale", "Mirage 2000D / Jaguar"),
    "ENG": ("L1A1 SLR", "SA80 L85A1", "L85A1 + SUSAT", "L85A2",
            "FH-70 155mm", "AS-90 / M270 MLRS", "Chieftain Mk.11", "Challenger 1", "Challenger 2", "FV510 Warrior",
            "Tornado F3", "Eurofighter Typhoon", "Tornado GR1 / Harrier GR7"),
    "ITA": ("Beretta BM 59", "Beretta AR70/90", "SC70/90", "AR70/90 Tactical",
            "FH-70 / M109L", "M270 MLRS", "Leopard 1A2", "Leopard 1A5", "C1 Ariete", "VCC-80 Dardo",
            "F-104S ASA", "Tornado ADV / EF2000", "AMX Ghibli / Tornado IDS"),
    "POL": ("AKMS", "kbk wz. 88 Tantal", "kbk wz. 96 Beryl", "Beryl Commando",
            "2S1 Goździk", "RM-70 / Dana", "T-55AM Merida", "T-72M1", "PT-91 Twardy", "BWP-1 / BWP-2",
            "MiG-21bis", "MiG-29A", "Su-22M4"),
    "CZE": ("Sa vz. 58", "Sa vz. 58P", "CZ 2000 Lada", "vz. 58 Tactical",
            "152mm ShKH vz. 77 Dana", "RM-70", "T-55AM2 Kladivo", "T-72M1", "T-72M4 CZ", "BVP-2",
            "MiG-21MF", "MiG-29A / L-159 ALCA", "Su-25K"),
    "TUR": ("HK G3A7", "MKE G3 / HK33E", "HK33E-A2", "MPT Prototype",
            "M110A2 / M109", "T-122 Sakarya / M270", "M48A5T2", "M60A3 TTS / Leopard 1T", "Leopard 2A4", "FNSS ACV-15",
            "F-4E 2020 Terminator", "F-16C Block 40/50", "F-5A / F-4E"),
    "IRQ": ("Tabuk / AKM", "Al-Qadissiya", "AK-74 / Tabuk", "Tabuk Sniper",
            "155mm GHN-45", "Ababil-50 / Astros II", "T-55 Enigma", "T-72M1 Asad Babil", "T-72S", "BMP-1 / BMP-2",
            "MiG-23ML / Mirage F1EQ", "MiG-29A / MiG-25PD", "Su-24MK / Su-22M4"),
    "PER": ("HK G3A6", "KL-7.62", "KH-2002 Prototype", "G3 Tactical",
            "155mm M109A1", "Fajr-3 / Fajr-5", "T-55 / Type 59", "T-72S / Chieftain", "Zulfiqar-1", "BMP-2",
            "F-4E / F-5E", "F-14A Tomcat / MiG-29A", "Su-24MK"),
    "ISR": ("IMI Galil AR", "M16A1 / CAR-15", "M4A1 Flat-Top", "IMI Tavor Prototype",
            "M109A2 Doher", "M270 Menatetz", "Magach 6B", "Merkava Mk 2", "Merkava Mk 3 Baz", "Achzarit / Nagmachon",
            "F-16A/B Netz", "F-15C Baz / F-16C Barak", "F-15I Ra'am"),
    "EGY": ("Maadi AKM", "Maadi MISR", "M16A2 / Beretta", "M4A1",
            "155mm M109A2", "Sakr-36 / M270", "T-62E", "M60A3 TTS", "M1A1 Abrams", "YPR-765 / Fahd",
            "MiG-21MF / Mirage 5", "F-16C Block 40 / Mirage 2000", "F-4E Phantom II"),
}

def write_equipment_localisation():
    os.makedirs(LOC_REP, exist_ok=True)
    en_lines = ["l_english:"]
    ru_lines = ["l_russian:"]

    keys = [
        "infantry_equipment_0", "infantry_equipment_1", "infantry_equipment_2", "infantry_equipment_3",
        "artillery_equipment_1", "artillery_equipment_2",
        "medium_tank_equipment_1", "medium_tank_equipment_2", "medium_tank_equipment_3",
        "mechanized_equipment_1",
        "fighter_equipment_0", "fighter_equipment_1", "tac_bomber_equipment_0",
    ]
    for tag, vals in sorted(EQUIP_1990.items()):
        for k, v in zip(keys, vals):
            en_lines.append(f' {tag}_{k}:0 "{v}"')
            ru_lines.append(f' {tag}_{k}:0 "{v}"')

    with open(os.path.join(LOC_REP, "YGwar_equipment_1990_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_REP, "YGwar_equipment_1990_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")
    return len(EQUIP_1990) * len(keys)

def main():
    n_tex = generate_camo_textures()
    n_ent = generate_3d_entities_asset()
    n_eq = write_equipment_localisation()
    print(f"Generated {n_tex} 1990s camo DDS textures, 3D entity hooks for {n_ent} nations ({n_ent*4} entities), and {n_eq} authentic 1990s equipment localisation entries (EN & RU).")

if __name__ == "__main__":
    main()
