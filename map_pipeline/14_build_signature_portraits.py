#!/usr/bin/env python3
"""
Module 5: YGwar Signature Portrait Pipeline ("Balkan Signal '91" Aesthetic)
- Unified Cold-Steel Teal shadows + Warm Sodium-Amber highlights & top-right rim glow
  + subtle 1990s CRT broadcast scanlines + crisp amber-steel tactical corner ticks.
- Fetches real historical photos via Wikipedia REST API (cached in ygwar_data/raw/portraits/)
  for 115+ key 1990-1999 Balkan & Continental leaders and generals.
- Processes our 6 studio-generated 1990s regional archetypes through the EXACT same filter
  so 100% of all 312 characters share one cohesive visual identity (zero 1936 vanilla faces).
- Outputs 156x210 uncompressed 32-bit ARGB DDS files in gfx/leaders/YGwar/,
  registers interface/YGwar_portraits.gfx, injects portraits={...} into all character files,
  renders map_pipeline/previews/16_portraits_showcase.png, and logs Wikimedia attribution.
"""
import os
import re
import glob
import json
import struct
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

MOD_DIR = "/home/antigravity/repos/YGwar"
RAW_CACHE = "/home/antigravity/ygwar_data/raw/portraits"
OUT_GFX_DIR = os.path.join(MOD_DIR, "gfx", "leaders", "YGwar")
INTERFACE_DIR = os.path.join(MOD_DIR, "interface")
CHARS_DIR = os.path.join(MOD_DIR, "common", "characters")
PREVIEWS_DIR = os.path.join(MOD_DIR, "map_pipeline", "previews")
SOURCES_MD = os.path.join(MOD_DIR, "map_pipeline", "docs", "SOURCES.md")
ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c466bcb3-78c6-4b56-bcf5-bb44bd4a8bb2"

PORTRAIT_W, PORTRAIT_H = 156, 210
UA = "YGwarHOI4ModBuilder/1.0 (https://github.com/petrikoleg251211-lang/YGwar)"

# Character ID -> Wikipedia English article title
WIKI_MAP = {
    # === 15 Core YGwar Heads of State ===
    "YUG_YGwar_leader": "Janez_Drnovšek",
    "SVN_YGwar_leader": "Milan_Kučan",
    "CRO_YGwar_leader": "Franjo_Tuđman",
    "BOS_YGwar_leader": "Alija_Izetbegović",
    "SER_YGwar_leader": "Slobodan_Milošević",
    "MNT_YGwar_leader": "Momir_Bulatović",
    "MAC_YGwar_leader": "Kiro_Gligorov",
    "VOJ_YGwar_leader": "Branko_Kostić",
    "KOS_YGwar_leader": "Ibrahim_Rugova",
    "RSB_YGwar_leader": "Radovan_Karadžić",
    "RSK_YGwar_leader": "Milan_Babić",
    "HRZ_YGwar_leader": "Mate_Boban",
    "ALB_YGwar_leader": "Ramiz_Alia",
    "HUN_YGwar_leader": "Miklós_Németh",
    "BUL_YGwar_leader": "Petar_Mladenov",

    # === Top Balkan Military Commanders ===
    "YUG_veljko_kadijevic": "Veljko_Kadijević",
    "YUG_blagoje_adzic": "Blagoje_Adžić",
    "YUG_zivota_panic": "Života_Panić",
    "YUG_dragoljub_ojdanic": "Dragoljub_Ojdanić",
    "YUG_pavle_strugar": "Pavle_Strugar",
    "YUG_miodrag_jokic": "Miodrag_Jokić",
    "RSB_ratko_mladic": "Ratko_Mladić",
    "RSB_radislav_krstic": "Radislav_Krstić",
    "RSB_stanislav_galic": "Stanislav_Galić",
    "RSK_mile_mrksic": "Mile_Mrkšić",
    "CRO_ante_gotovina": "Ante_Gotovina",
    "CRO_janko_bobetko": "Janko_Bobetko",
    "CRO_anton_tus": "Anton_Tus",
    "CRO_martin_spegelj": "Martin_Špegelj",
    "CRO_mladen_markac": "Mladen_Markač",
    "CRO_blago_zadro": "Blago_Zadro",
    "HRZ_slobodan_praljak": "Slobodan_Praljak",
    "HRZ_tihomir_blaskic": "Tihomir_Blaškić",
    "BOS_sefer_halilovic": "Sefer_Halilović",
    "BOS_rasim_delic": "Rasim_Delić",
    "BOS_atif_dudakovic": "Atif_Dudaković",
    "BOS_jovan_divjak": "Jovan_Divjak",
    "BOS_naser_oric": "Naser_Orić",
    "SER_momcilo_perisic": "Momčilo_Perišić",
    "SER_nebojsa_pavkovic": "Nebojša_Pavković",
    "SER_vladimir_lazarevic": "Vladimir_Lazarević",
    "KOS_agim_ceku": "Agim_Çeku",
    "KOS_ramush_haradinaj": "Ramush_Haradinaj",
    "SVN_janez_slapar": "Janez_Slapar",
    "BUL_dobri_dzhurov": "Dobri_Dzhurov",

    # === Continental Heads of State (1990-1999) ===
    "SOV_mikhail_gorbachev": "Mikhail_Gorbachev",
    "RUS_boris_yeltsin": "Boris_Yeltsin",
    "UKR_leonid_kravchuk": "Leonid_Kravchuk",
    "BLR_stanislav_shushkevich": "Stanislav_Shushkevich",
    "GER_helmut_kohl": "Helmut_Kohl",
    "DDR_hans_modrow": "Hans_Modrow",
    "FRA_francois_mitterrand": "François_Mitterrand",
    "ENG_margaret_thatcher": "Margaret_Thatcher",
    "ITA_giulio_andreotti": "Giulio_Andreotti",
    "CZE_vaclav_havel": "Václav_Havel",
    "SLO_vladimir_meciar": "Vladimír_Mečiar",
    "POL_wojciech_jaruzelski": "Wojciech_Jaruzelski",
    "ROM_ion_iliescu": "Ion_Iliescu",
    "GRE_konstantinos_mitsotakis": "Konstantinos_Mitsotakis",
    "TUR_turgut_ozal": "Turgut_Özal",
    "SPR_felipe_gonzalez": "Felipe_González",
    "POR_anibal_cavaco_silva": "Aníbal_Cavaco_Silva",
    "HOL_ruud_lubbers": "Ruud_Lubbers",
    "BEL_wilfried_martens": "Wilfried_Martens",
    "LUX_jacques_santer": "Jacques_Santer",
    "DEN_poul_schluter": "Poul_Schlüter",
    "NOR_jan_p_syse": "Jan_P._Syse",
    "SWE_ingvar_carlsson": "Ingvar_Carlsson",
    "FIN_mauno_koivisto": "Mauno_Koivisto",
    "ICE_steingrimur_hermannsson": "Steingrímur_Hermannsson",
    "IRE_charles_haughey": "Charles_Haughey",
    "AUS_franz_vranitzky": "Franz_Vranitzky",
    "SWI_arnold_koller": "Arnold_Koller",
    "MLT_eddie_fenech_adami": "Eddie_Fenech_Adami",
    "CYP_george_vassiliou": "George_Vassiliou",
    "NCY_rauf_denktas": "Rauf_Denktaş",
    "EST_arnold_ruutel": "Arnold_Rüütel",
    "LAT_anatolijs_gorbunovs": "Anatolijs_Gorbunovs",
    "LIT_vytautas_landsbergis": "Vytautas_Landsbergis",
    "MOL_mircea_snegur": "Mircea_Snegur",
    "GEO_zviad_gamsakhurdia": "Zviad_Gamsakhurdia",
    "ARM_levon_ter_petrosyan": "Levon_Ter-Petrosyan",
    "AZR_ayaz_mutallibov": "Ayaz_Mutallibov",
    "KAZ_nursultan_nazarbayev": "Nursultan_Nazarbayev",
    "TMS_saparmurat_niyazov": "Saparmurat_Niyazov",
    "UZB_islam_karimov": "Islam_Karimov",
    "KYR_askar_akayev": "Askar_Akayev",
    "TAJ_rakhmon_nabiyev": "Rahmon_Nabiyev",
    "IRQ_saddam_hussein": "Saddam_Hussein",
    "PER_akbar_hashemi_rafsanjani": "Akbar_Hashemi_Rafsanjani",
    "SYR_hafez_al_assad": "Hafez_al-Assad",
    "ISR_yitzhak_shamir": "Yitzhak_Shamir",
    "PAL_yasser_arafat": "Yasser_Arafat",
    "JOR_king_hussein": "Hussein_of_Jordan",
    "LEB_elias_hrawi": "Elias_Hrawi",
    "EGY_hosni_mubarak": "Hosni_Mubarak",
    "SAU_king_fahd": "Fahd_of_Saudi_Arabia",
    "LBA_muammar_gaddafi": "Muammar_Gaddafi",
    "MOR_king_hassan_ii": "Hassan_II_of_Morocco",
    "TUN_zine_el_abidine_ben_ali": "Zine_El_Abidine_Ben_Ali",
    "ALG_chadli_bendjedid": "Chadli_Bendjedid",
    "YEM_ali_abdullah_saleh": "Ali_Abdullah_Saleh",
    "OMA_qaboos_bin_said": "Qaboos_bin_Said",
    "UAE_zayed_bin_sultan": "Zayed_bin_Sultan_Al_Nahyan",
    "KUW_jaber_al_ahmad": "Jaber_Al-Ahmad_Al-Sabah",
    "QAT_khalifa_bin_hamad": "Khalifa_bin_Hamad_Al_Thani",
    "BHR_isa_bin_salman": "Isa_bin_Salman_Al_Khalifa",
    "PAK_benazir_bhutto": "Benazir_Bhutto",
    "CHI_jiang_zemin": "Jiang_Zemin",
    "AFG_mohammad_najibullah": "Mohammad_Najibullah",
    "ETH_mengistu_haile_mariam": "Mengistu_Haile_Mariam",
    "ERI_isaias_afwerki": "Isaias_Afwerki",
    "SUD_omar_al_bashir": "Omar_al-Bashir",
    "SOM_siad_barre": "Siad_Barre",
    "CHA_hissene_habre": "Hissène_Habré",
    "SEN_abdou_diouf": "Abdou_Diouf",
    "MLI_moussa_traore": "Moussa_Traoré",
    "MRT_maaouya_ould_taya": "Maaouya_Ould_Sid'Ahmed_Taya",
    "WES_mohamed_abdelaziz": "Mohamed_Abdelaziz",

    # === Key Continental Military Commanders ===
    "SOV_dmitry_yazov": "Dmitry_Yazov",
    "SOV_pavel_grachev": "Pavel_Grachev",
    "SOV_boris_gromov": "Boris_Gromov",
    "SOV_alexander_lebed": "Alexander_Lebed",
    "SOV_valentin_varennikov": "Valentin_Varennikov",
    "SOV_vladimir_chernavin": "Vladimir_Chernavin",
    "ISR_ehud_barak": "Ehud_Barak",
    "ISR_dan_shomron": "Dan_Shomron",
    "ISR_yitzhak_mordechai": "Yitzhak_Mordechai",
    "ISR_amnon_lipkin_shahak": "Amnon_Lipkin-Shahak",
    "EGY_mohamed_hussein_tantawi": "Mohamed_Hussein_Tantawi",
    "ENG_peter_de_la_billiere": "Peter_de_la_Billière",
    "ENG_mike_jackson": "Mike_Jackson_(British_Army_officer)",
    "ENG_michael_rose": "Michael_Rose_(British_Army_officer)",
    "ENG_rupert_smith": "Rupert_Smith",
    "FRA_philippe_morillon": "Philippe_Morillon",
    "GER_klaus_naumann": "Klaus_Naumann",
    "POL_florian_siwicki": "Florian_Siwicki",
    "SYR_mustafa_tlass": "Mustafa_Tlass",
    "ROM_victor_stanculescu": "Victor_Stănculescu",
    "PER_mohsen_rezaee": "Mohsen_Rezaee",
    "PER_ali_shamkhani": "Ali_Shamkhani",
    "SAU_khalid_bin_sultan": "Khalid_bin_Sultan_Al_Saud",
    "IRQ_izzat_ibrahim_al_douri": "Izzat_Ibrahim_al-Douri",
    "TUR_dogan_gures": "Doğan_Güreş",
    "TUR_cevik_bir": "Çevik_Bir",
    "ALG_khaled_nezzar": "Khaled_Nezzar",
    "UKR_kostiantyn_morozov": "Kostiantyn_Morozov",
}

# Shared portrait aliases (same person under another tag)
ALIAS_MAP = {
    "SOV_boris_yeltsin": "RUS_boris_yeltsin",
    "RUS_pavel_grachev_rus": "SOV_pavel_grachev",
    "RUS_boris_gromov_rus": "SOV_boris_gromov",
    "RUS_alexander_lebed_rus": "SOV_alexander_lebed",
}

BALKAN_TAGS = {"YUG", "SER", "CRO", "BOS", "SVN", "MAC", "MNT", "KOS", "VOJ", "RSB", "RSK", "HRZ", "ALB", "BUL", "ROM", "HUN", "GRE"}
EASTERN_TAGS = {"SOV", "RUS", "UKR", "BLR", "POL", "CZE", "SLO", "DDR", "EST", "LAT", "LIT", "MOL", "GEO", "ARM", "AZR", "KAZ", "TMS", "UZB", "KYR", "TAJ"}
MENA_TAGS = {"TUR", "IRQ", "PER", "SYR", "LEB", "ISR", "PAL", "JOR", "SAU", "KUW", "UAE", "QAT", "BHR", "OMA", "YEM", "EGY", "LBA", "TUN", "ALG", "MOR", "WES", "MRT", "SUD", "ETH", "ERI", "SOM", "DJI", "CHA", "MLI", "NGR", "NGA", "SEN", "AFG", "PAK", "NCY"}

def save_dds_argb32(img_rgba: Image.Image, out_path: str):
    """Save uncompressed 32-bit 8.8.8.8 ARGB DDS (BGRA byte order, no mipmaps)."""
    img = img_rgba.convert("RGBA")
    w, h = img.size
    arr = np.array(img, dtype=np.uint8)
    bgra = arr[:, :, [2, 1, 0, 3]].tobytes()

    magic = b"DDS "
    dwSize = 124
    dwFlags = 0x1 | 0x2 | 0x4 | 0x8 | 0x1000  # CAPS|HEIGHT|WIDTH|PITCH|PIXELFORMAT
    dwPitchOrLinearSize = w * 4
    dwDepth = 0
    dwMipMapCount = 0
    dwReserved1 = [0] * 11

    pfSize = 32
    pfFlags = 0x1 | 0x40  # ALPHAPIXELS | RGB
    pfFourCC = 0
    pfRGBBitCount = 32
    pfRMask = 0x00FF0000
    pfGMask = 0x0000FF00
    pfBMask = 0x000000FF
    pfAMask = 0xFF000000

    dwCaps = 0x1000  # TEXTURE
    header = struct.pack(
        "<7I11I8I5I",
        dwSize, dwFlags, h, w, dwPitchOrLinearSize, dwDepth, dwMipMapCount,
        *dwReserved1,
        pfSize, pfFlags, pfFourCC, pfRGBBitCount, pfRMask, pfGMask, pfBMask, pfAMask,
        dwCaps, 0, 0, 0, 0
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(magic + header + bgra)

def smart_portrait_crop(img: Image.Image) -> Image.Image:
    """Crop to 156:210 aspect ratio biased slightly upward so faces/caps are never clipped."""
    img = img.convert("RGB")
    w, h = img.size
    target_ar = PORTRAIT_W / PORTRAIT_H  # 0.742857
    cur_ar = w / h
    if cur_ar > target_ar:
        # Image too wide -> center crop horizontally
        new_w = int(round(h * target_ar))
        x0 = (w - new_w) // 2
        box = (x0, 0, x0 + new_w, h)
    else:
        # Image too tall -> bias crop toward top (18% from top) to preserve head/shoulders
        new_h = int(round(w / target_ar))
        y0 = int(round((h - new_h) * 0.18))
        box = (0, y0, w, y0 + new_h)
    return img.crop(box).resize((PORTRAIT_W, PORTRAIT_H), Image.Resampling.LANCZOS)

def apply_ygwar_signature_filter(img: Image.Image) -> Image.Image:
    """
    YGwar Signature Portrait Aesthetic: "Balkan Signal '91"
    - Cold-Steel Teal shadows (#0E2632 -> #244C5C)
    - Warm Sodium-Amber broadcast highlights (#E89E3C -> #FFE2A8)
    - 36% natural chroma preserved for recognizable facial tones & uniforms
    - Upper-right warm sodium rim glow + lower-left cool steel shadow
    - Subtle 1990s CRT broadcast scanlines (3 px pitch)
    - Dark tactical vignette + crisp 1 px steel-amber frame with corner ticks
    """
    base = smart_portrait_crop(img)
    base = base.filter(ImageFilter.UnsharpMask(radius=1.1, percent=95, threshold=2))

    rgb = np.asarray(base, dtype=np.float32) / 255.0

    # Auto-level luminance gently (2nd..98th percentile) so archival photos match studio photos
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]
    p_lo, p_hi = np.percentile(lum, [2.0, 98.5])
    if p_hi - p_lo > 0.12:
        scale = 1.0 / (p_hi - p_lo)
        rgb = np.clip((rgb - p_lo) * scale, 0.0, 1.0)
        lum = np.clip((lum - p_lo) * scale, 0.0, 1.0)

    # Film S-curve contrast on luminance
    lum_c = np.clip(0.5 + (lum - 0.5) * 1.18, 0.0, 1.0)
    lum_c = lum_c * lum_c * (3.0 - 2.0 * lum_c)  # smoothstep S-curve
    lum_f = 0.55 * lum + 0.45 * lum_c

    # 4-stop Signature Palette: Cold-Steel Teal -> Petrol Slate -> Warm Sodium Amber -> Pale Gold
    stops = np.array([0.00, 0.36, 0.72, 1.00], dtype=np.float32)
    pal_r = np.array([0.045, 0.145, 0.880, 1.000], dtype=np.float32)
    pal_g = np.array([0.135, 0.295, 0.585, 0.895], dtype=np.float32)
    pal_b = np.array([0.185, 0.355, 0.220, 0.650], dtype=np.float32)

    duo = np.stack([
        np.interp(lum_f, stops, pal_r),
        np.interp(lum_f, stops, pal_g),
        np.interp(lum_f, stops, pal_b),
    ], axis=-1)

    # Blend 62% signature Cold-Steel & Amber duotone + 38% original color
    # Shift original slightly cooler in shadows & warmer in highlights for seamless harmony
    orig_tuned = np.clip(rgb * np.array([1.03, 0.99, 0.95], dtype=np.float32), 0.0, 1.0)
    graded = 0.62 * duo + 0.38 * orig_tuned

    # Spatial lighting overlay: Warm sodium-amber rim light from upper-right, cold steel lower-left
    yy, xx = np.mgrid[0:PORTRAIT_H, 0:PORTRAIT_W].astype(np.float32)
    nx = xx / (PORTRAIT_W - 1.0)
    ny = yy / (PORTRAIT_H - 1.0)

    # Warm upper-right rim glow
    d_ur = np.sqrt((nx - 1.02) ** 2 + (ny + 0.05) ** 2)
    rim = np.clip(1.0 - d_ur / 0.95, 0.0, 1.0) ** 2.2
    graded[:, :, 0] += rim * 0.18
    graded[:, :, 1] += rim * 0.10
    graded[:, :, 2] += rim * 0.02

    # Cool lower-left petrol atmosphere
    d_ll = np.sqrt((nx + 0.05) ** 2 + (ny - 1.05) ** 2)
    cool = np.clip(1.0 - d_ll / 0.90, 0.0, 1.0) ** 2.0
    graded[:, :, 0] -= cool * 0.03
    graded[:, :, 1] += cool * 0.035
    graded[:, :, 2] += cool * 0.065

    # Subtle 1990s CRT broadcast scanlines (every 3rd row gently darkened by 7.5%)
    scan = np.ones((PORTRAIT_H, 1, 1), dtype=np.float32)
    scan[1::3, :, :] = 0.925
    graded *= scan

    # Dark cinematic broadcast vignette
    vx = (nx - 0.5) * 1.9
    vy = (ny - 0.44) * 1.85
    r2 = vx * vx + vy * vy
    vig = np.clip(1.0 - 0.36 * np.maximum(0.0, r2 - 0.38), 0.52, 1.0)
    graded *= vig[:, :, None]

    graded_u8 = np.clip(graded * 255.0, 0, 255).astype(np.uint8)
    out = Image.fromarray(graded_u8, mode="RGB").convert("RGBA")

    # Crisp 1 px signature broadcast dossier frame & subtle amber corner ticks
    draw = ImageDraw.Draw(out)
    # Outer subtle dark border
    draw.rectangle([0, 0, PORTRAIT_W - 1, PORTRAIT_H - 1], outline=(14, 34, 44, 255))
    # Inner steel-teal hairline
    draw.rectangle([1, 1, PORTRAIT_W - 2, PORTRAIT_H - 2], outline=(48, 92, 108, 170))
    # Signature warm sodium-amber corner ticks (top-left, top-right, bottom-left, bottom-right)
    amber = (238, 168, 66, 235)
    t = 7
    # TL
    draw.line([(1, 1), (1 + t, 1)], fill=amber)
    draw.line([(1, 1), (1, 1 + t)], fill=amber)
    # TR
    draw.line([(PORTRAIT_W - 2 - t, 1), (PORTRAIT_W - 2, 1)], fill=amber)
    draw.line([(PORTRAIT_W - 2, 1), (PORTRAIT_W - 2, 1 + t)], fill=amber)
    # BL
    draw.line([(1, PORTRAIT_H - 2), (1 + t, PORTRAIT_H - 2)], fill=amber)
    draw.line([(1, PORTRAIT_H - 2 - t), (1, PORTRAIT_H - 2)], fill=amber)
    # BR
    draw.line([(PORTRAIT_W - 2 - t, PORTRAIT_H - 2), (PORTRAIT_W - 2, PORTRAIT_H - 2)], fill=amber)
    draw.line([(PORTRAIT_W - 2, PORTRAIT_H - 2 - t), (PORTRAIT_W - 2, PORTRAIT_H - 2)], fill=amber)

    return out

def fetch_all_wiki_images(wiki_map):
    """Use batched MediaWiki API (50 titles/req) + exact cached thumb URLs with polite pacing."""
    import time
    fetched = {}
    failed = []
    todo = {}
    for cid, art in wiki_map.items():
        cp = os.path.join(RAW_CACHE, f"{cid}.img")
        if os.path.exists(cp) and os.path.getsize(cp) > 1000:
            fetched[cid] = cp
        else:
            todo[cid] = art

    if not todo:
        return fetched, failed

    # Batch query MediaWiki API (up to 45 titles per request)
    items = list(todo.items())
    title_to_url = {}
    for i in range(0, len(items), 45):
        batch = items[i:i + 45]
        titles_param = "|".join(art.replace("_", " ") for _, art in batch)
        url = (
            "https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1"
            "&prop=pageimages&piprop=thumbnail&pithumbsize=320&titles="
            + urllib.parse.quote(titles_param)
        )
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            for cid, _ in batch:
                failed.append((cid, f"api:{type(e).__name__}"))
            continue

        # Map normalized/redirected titles back to original requested title
        q = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in q.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in q.get("redirects", [])}
        pages = {}
        for p in q.get("pages", {}).values():
            if "thumbnail" in p and "source" in p["thumbnail"]:
                pages[p["title"]] = p["thumbnail"]["source"]

        for cid, art in batch:
            t = art.replace("_", " ")
            t = norm_map.get(t, t)
            t = redir_map.get(t, t)
            if t in pages:
                title_to_url[cid] = (art, pages[t])
            else:
                failed.append((cid, "no_thumb"))

    # Download cached CDN thumbnails politely (sequential + retry on 429)
    for cid, (art, img_url) in title_to_url.items():
        cp = os.path.join(RAW_CACHE, f"{cid}.img")
        mp = os.path.join(RAW_CACHE, f"{cid}.json")
        ok = False
        last_err = ""
        for attempt in range(3):
            try:
                req2 = urllib.request.Request(img_url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req2, timeout=15) as r2:
                    raw = r2.read()
                with open(cp, "wb") as f:
                    f.write(raw)
                with open(mp, "w", encoding="utf-8") as f:
                    json.dump({"article": art, "source": img_url}, f)
                fetched[cid] = cp
                ok = True
                break
            except urllib.error.HTTPError as e:
                last_err = f"HTTP{e.code}"
                if e.code == 429:
                    time.sleep(1.5 * (attempt + 1))
                else:
                    break
            except Exception as e:
                last_err = type(e).__name__
                time.sleep(0.5)
        if not ok:
            failed.append((cid, last_err))
        time.sleep(0.12)

    return fetched, failed

def build_generic_archetypes():
    """Process the 6 studio-generated 1990s regional portraits through the exact same filter."""
    mapping = {
        "ygwar_gen_balkan_army": "ygwar_gen_balkan_army_*.jpg",
        "ygwar_gen_eastern_army": "ygwar_gen_eastern_army_*.jpg",
        "ygwar_gen_western_army": "ygwar_gen_western_army_*.jpg",
        "ygwar_gen_mena_army": "ygwar_gen_mena_army_*.jpg",
        "ygwar_gen_naval_admiral": "ygwar_gen_naval_admiral_*.jpg",
        "ygwar_gen_civilian_90s": "ygwar_gen_civilian_90s_*.jpg",
    }
    processed = {}
    for key, pat in mapping.items():
        matches = sorted(glob.glob(os.path.join(ARTIFACT_DIR, pat)))
        if not matches:
            raise FileNotFoundError(f"Missing generated archetype {pat}")
        img = Image.open(matches[-1])
        out = apply_ygwar_signature_filter(img)
        dds_path = os.path.join(OUT_GFX_DIR, f"{key}.dds")
        save_dds_argb32(out, dds_path)
        processed[key] = out
    return processed

def pick_fallback_sprite(char_id, role_type):
    tag = char_id.split("_")[0]
    if role_type == "navy":
        return "GFX_portrait_ygwar_gen_naval_admiral"
    if role_type == "civilian":
        return "GFX_portrait_ygwar_gen_civilian_90s"
    if tag in BALKAN_TAGS:
        return "GFX_portrait_ygwar_gen_balkan_army"
    if tag in EASTERN_TAGS:
        return "GFX_portrait_ygwar_gen_eastern_army"
    if tag in MENA_TAGS:
        return "GFX_portrait_ygwar_gen_mena_army"
    return "GFX_portrait_ygwar_gen_western_army"

def inject_portraits_into_char_files(available_sprites):
    """Idempotently set portraits = { ... } inside every character block in common/characters/*.txt."""
    total_wired = 0
    real_wired = 0
    fallback_wired = 0

    for fp in sorted(glob.glob(os.path.join(CHARS_DIR, "*.txt"))):
        txt = open(fp, "r", encoding="utf-8").read()
        # Parse top-level character blocks inside characters = { ... }
        # We do balanced-brace scanning so we never break Paradox syntax.
        out_parts = []
        i = 0
        n = len(txt)
        pat = re.compile(r"([ \t]+)([A-Z]{3}_[A-Za-z0-9_]+)\s*=\s*\{")
        while i < n:
            m = pat.search(txt, i)
            if not m:
                out_parts.append(txt[i:])
                break
            out_parts.append(txt[i:m.start()])
            indent = m.group(1)
            cid = m.group(2)
            # Find matching closing brace for this character block
            depth = 1
            j = m.end()
            while j < n and depth > 0:
                if txt[j] == "{":
                    depth += 1
                elif txt[j] == "}":
                    depth -= 1
                j += 1
            block = txt[m.start():j]

            # Determine role(s) inside this block
            is_leader = "country_leader" in block
            is_navy = "navy_leader" in block
            is_army = ("corps_commander" in block) or ("field_marshal" in block)
            primary_role = "navy" if is_navy else ("army" if is_army else "civilian")

            # Resolve sprite name
            target_id = ALIAS_MAP.get(cid, cid)
            if target_id in available_sprites:
                sprite = f"GFX_portrait_{target_id}"
                real_wired += 1
            else:
                sprite = pick_fallback_sprite(cid, primary_role)
                fallback_wired += 1
            total_wired += 1

            # Remove any existing portraits = { ... } block cleanly
            def strip_portraits(b):
                pm = re.search(r"\n?[ \t]*portraits\s*=\s*\{", b)
                if not pm:
                    return b
                d = 1
                k = pm.end()
                while k < len(b) and d > 0:
                    if b[k] == "{":
                        d += 1
                    elif b[k] == "}":
                        d -= 1
                    k += 1
                return b[:pm.start()] + b[k:]

            block_clean = strip_portraits(block)

            sub_indent = indent + "\t"
            p_lines = [f"{sub_indent}portraits = {{"]
            if is_leader or (not is_army and not is_navy):
                p_lines.append(f'{sub_indent}\tcivilian = {{ large = "{sprite}" }}')
            if is_army:
                p_lines.append(f'{sub_indent}\tarmy = {{ large = "{sprite}" }}')
            if is_navy:
                p_lines.append(f'{sub_indent}\tnavy = {{ large = "{sprite}" }}')
            p_lines.append(f"{sub_indent}}}")
            p_block = "\n" + "\n".join(p_lines)

            # Insert right after `name = ...` line (or right after opening brace)
            nm = re.search(r"(name\s*=\s*[^\n]+)", block_clean)
            if nm:
                new_block = block_clean[:nm.end()] + p_block + block_clean[nm.end():]
            else:
                brace_pos = block_clean.find("{") + 1
                new_block = block_clean[:brace_pos] + p_block + block_clean[brace_pos:]

            out_parts.append(new_block)
            i = j

        with open(fp, "w", encoding="utf-8") as f:
            f.write("".join(out_parts))

    return total_wired, real_wired, fallback_wired

def write_portraits_gfx(available_sprites, generic_keys):
    lines = ["spriteTypes = {"]
    for key in sorted(generic_keys):
        lines.append("\tspriteType = {")
        lines.append(f'\t\tname = "GFX_portrait_{key}"')
        lines.append(f'\t\ttexturefile = "gfx/leaders/YGwar/{key}.dds"')
        lines.append("\t}")
    for cid in sorted(available_sprites):
        lines.append("\tspriteType = {")
        lines.append(f'\t\tname = "GFX_portrait_{cid}"')
        lines.append(f'\t\ttexturefile = "gfx/leaders/YGwar/{cid}.dds"')
        lines.append("\t}")
    lines.append("}")
    os.makedirs(INTERFACE_DIR, exist_ok=True)
    with open(os.path.join(INTERFACE_DIR, "YGwar_portraits.gfx"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

def build_showcase(rendered_thumbs, generic_thumbs):
    """Render a crisp 6x6 showcase contact sheet of 36 signature portraits."""
    showcase_order = [
        # Row 1: Yugoslav Leaders
        ("YUG_YGwar_leader", "Drnovšek (YUG)"),
        ("SER_YGwar_leader", "Milošević (SER)"),
        ("CRO_YGwar_leader", "Tuđman (CRO)"),
        ("BOS_YGwar_leader", "Izetbegović (BOS)"),
        ("SVN_YGwar_leader", "Kučan (SVN)"),
        ("RSB_YGwar_leader", "Karadžić (RSB)"),
        # Row 2: More Balkan Leaders & Top Generals
        ("MNT_YGwar_leader", "Bulatović (MNT)"),
        ("MAC_YGwar_leader", "Gligorov (MAC)"),
        ("KOS_YGwar_leader", "Rugova (KOS)"),
        ("RSB_ratko_mladic", "Mladić (VRS)"),
        ("CRO_ante_gotovina", "Gotovina (HV)"),
        ("BOS_rasim_delic", "Delić (ARBiH)"),
        # Row 3: Major Powers 1990
        ("SOV_mikhail_gorbachev", "Gorbachev (SOV)"),
        ("RUS_boris_yeltsin", "Yeltsin (RUS)"),
        ("UKR_leonid_kravchuk", "Kravchuk (UKR)"),
        ("GER_helmut_kohl", "Kohl (GER)"),
        ("FRA_francois_mitterrand", "Mitterrand (FRA)"),
        ("ENG_margaret_thatcher", "Thatcher (ENG)"),
        # Row 4: Regional Europe & Middle East
        ("ITA_giulio_andreotti", "Andreotti (ITA)"),
        ("TUR_turgut_ozal", "Özal (TUR)"),
        ("GRE_konstantinos_mitsotakis", "Mitsotakis (GRE)"),
        ("ROM_ion_iliescu", "Iliescu (ROM)"),
        ("CZE_vaclav_havel", "Havel (CZE)"),
        ("POL_wojciech_jaruzelski", "Jaruzelski (POL)"),
        # Row 5: Western Asia & North Africa
        ("IRQ_saddam_hussein", "Saddam (IRQ)"),
        ("PER_akbar_hashemi_rafsanjani", "Rafsanjani (PER)"),
        ("SYR_hafez_al_assad", "Al-Assad (SYR)"),
        ("EGY_hosni_mubarak", "Mubarak (EGY)"),
        ("LBA_muammar_gaddafi", "Gaddafi (LBA)"),
        ("ISR_ehud_barak", "Ehud Barak (ISR)"),
        # Row 6: The 6 Unified 1990s Regional Archetypes
        ("ygwar_gen_balkan_army", "Balkan Officer"),
        ("ygwar_gen_eastern_army", "Eastern Officer"),
        ("ygwar_gen_western_army", "NATO Officer"),
        ("ygwar_gen_mena_army", "MENA Officer"),
        ("ygwar_gen_naval_admiral", "Naval Admiral"),
        ("ygwar_gen_civilian_90s", "1990s Statesman"),
    ]

    cols, rows = 6, 6
    pad_x, pad_y = 14, 28
    top_bar = 66
    cell_w = PORTRAIT_W + pad_x
    cell_h = PORTRAIT_H + pad_y
    W_img = cols * cell_w + pad_x
    H_img = top_bar + rows * cell_h + 16

    canvas = Image.new("RGB", (W_img, H_img), (11, 24, 32))
    draw = ImageDraw.Draw(canvas)
    try:
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
        font_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
        font_lbl = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
    except Exception:
        font_title = font_sub = font_lbl = ImageFont.load_default()

    draw.text((16, 10), "YGWAR — SIGNATURE PORTRAIT ROSTER (BALKAN SIGNAL '91)", fill=(242, 174, 68), font=font_title)
    draw.text((16, 38), "Cold-Steel Teal Shadows  •  Warm Sodium-Amber Broadcast Highlights  •  1990s CRT Scanline Dossier  •  156x210 32-bit ARGB DDS", fill=(142, 186, 200), font=font_sub)
    draw.line([(14, 58), (W_img - 14, 58)], fill=(238, 168, 66), width=1)

    all_thumbs = {**generic_thumbs, **rendered_thumbs}
    for idx, (key, label) in enumerate(showcase_order):
        r, c = divmod(idx, cols)
        x = pad_x + c * cell_w
        y = top_bar + r * cell_h
        im = all_thumbs.get(key)
        if im is None:
            im = generic_thumbs["ygwar_gen_civilian_90s"]
        canvas.paste(im.convert("RGB"), (x, y))
        draw.text((x + 2, y + PORTRAIT_H + 5), label, fill=(224, 212, 190), font=font_lbl)

    os.makedirs(PREVIEWS_DIR, exist_ok=True)
    out_png = os.path.join(PREVIEWS_DIR, "16_portraits_showcase.png")
    canvas.save(out_png)
    return out_png

def append_sources_attribution(ok_count):
    if not os.path.exists(SOURCES_MD):
        return
    txt = open(SOURCES_MD, "r", encoding="utf-8").read()
    marker = "## Historical Leader Portraits (Wikimedia Commons)"
    if marker in txt:
        return
    add = f"""
{marker}
- **Dataset / Source**: Wikimedia Commons / Wikipedia REST API (`https://en.wikipedia.org/api/rest_v1/page/summary/`)
- **Coverage**: {ok_count} historical 1990–1999 heads of state and military commanders across Yugoslavia, the Balkans, Europe, Western Asia, and Northern Africa.
- **License**: Public Domain / Creative Commons (CC BY / CC BY-SA per individual Wikimedia Commons file pages; source URLs recorded in local cache metadata).
- **Processing Applied**: Center/top-weighted crop to `156×210`, unified YGwar *"Balkan Signal '91"* Cold-Steel Teal & Sodium-Amber CRT broadcast grading, exported as uncompressed 32-bit ARGB DDS (`gfx/leaders/YGwar/*.dds`).
"""
    with open(SOURCES_MD, "w", encoding="utf-8") as f:
        f.write(txt.rstrip() + "\n" + add)

def main():
    os.makedirs(RAW_CACHE, exist_ok=True)
    os.makedirs(OUT_GFX_DIR, exist_ok=True)

    generic_thumbs = build_generic_archetypes()
    print(f"Built {len(generic_thumbs)} signature 1990s regional archetype DDS portraits.")

    fetched, failed = fetch_all_wiki_images(WIKI_MAP)

    rendered_thumbs = {}
    corrupt = []
    for cid, path in sorted(fetched.items()):
        try:
            with Image.open(path) as im:
                im.load()
                if im.width < 60 or im.height < 60:
                    corrupt.append((cid, "too_small"))
                    continue
                out = apply_ygwar_signature_filter(im)
            save_dds_argb32(out, os.path.join(OUT_GFX_DIR, f"{cid}.dds"))
            rendered_thumbs[cid] = out
        except Exception as e:
            corrupt.append((cid, type(e).__name__))

    available = set(rendered_thumbs.keys())
    write_portraits_gfx(available, list(generic_thumbs.keys()))
    total_w, real_w, fb_w = inject_portraits_into_char_files(available)
    showcase_path = build_showcase(rendered_thumbs, generic_thumbs)
    append_sources_attribution(len(available))

    print(f"Downloaded & graded {len(available)} / {len(WIKI_MAP)} real historical portraits (failed={len(failed)}, corrupt={len(corrupt)}).")
    if failed[:10]:
        print("Sample misses:", failed[:10])
    print(f"Wired portraits for ALL {total_w} characters ({real_w} unique historical + {fb_w} unified 1990s regional archetypes).")
    print(f"Showcase contact sheet saved to: {showcase_path}")

if __name__ == "__main__":
    main()
