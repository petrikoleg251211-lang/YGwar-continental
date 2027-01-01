#!/usr/bin/env python3
"""Render all 10 required visual previews (Spec Section 18) + 1:1 Balkan Focus Zoom."""
import json, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from pyproj import Transformer

from config import PROC, OUT, PREVIEW, PROJ, MAP_W, MAP_H, TRANSFORM

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


def compute_hillshade(hm_u8):
    gy, gx = np.gradient(hm_u8.astype(np.float32))
    # Sun from NW (azimuth 315 deg, altitude 45 deg)
    shade = np.clip(0.75 + (-gx * 0.14 - gy * 0.14), 0.35, 1.25)
    return shade


def save_resized(rgb, name, scale=2):
    im = Image.fromarray(rgb, mode="RGB")
    if scale > 1:
        im = im.resize((rgb.shape[1] // scale, rgb.shape[0] // scale), Image.Resampling.LANCZOS)
    im.save(PREVIEW / name, optimize=True)
    log(f"  saved {name} ({im.size[0]}x{im.size[1]})")


def main():
    PREVIEW.mkdir(parents=True, exist_ok=True)
    log("Loading map arrays for preview rendering...")
    prov = np.load(PROC / "provinces.npy")
    rgb_table = np.load(PROC / "rgb_table.npy")
    lm = np.load(PROC / "land_mask.npy")
    hm = np.load(PROC / "heightmap_u8.npy")
    terr = np.load(PROC / "terrain_idx.npy")
    riv = np.load(PROC / "rivers_bmp.npy")
    c_arr = np.load(PROC / "country_1990.npy")
    sub_arr = np.load(PROC / "subentity.npy")
    prov_state = np.load(PROC / "prov_state.npy")
    prov_sr = np.load(PROC / "prov_sr.npy")
    elev = np.load(PROC / "elev_m.npy")
    rail = np.load(PROC / "rail_mask.npy")

    stats = json.loads((PROC / "province_stats.json").read_text())
    n_land = stats["land_provinces"]
    c_meta = json.loads((PROC / "country_meta.json").read_text())["id_to_tag"]

    # Downsample 2x (1920x1664) for crisp continental previews
    S = 2
    prov_s = prov[::S, ::S]
    lm_s = lm[::S, ::S]
    hm_s = hm[::S, ::S]
    terr_s = terr[::S, ::S]
    c_s = c_arr[::S, ::S]
    sub_s = sub_arr[::S, ::S]
    elev_s = elev[::S, ::S]
    # Preserve thin rivers when downsampling 2x via min filter
    riv_any = (riv <= 11)
    riv_s = riv_any[0::S, 0::S] | riv_any[1::S, 0::S] | riv_any[0::S, 1::S] | riv_any[1::S, 1::S]
    rail_s = (rail[0::S, 0::S] | rail[1::S, 0::S] | rail[0::S, 1::S] | rail[1::S, 1::S]) > 0

    H2, W2 = prov_s.shape
    shade = compute_hillshade(hm_s)
    coast_line = (lm_s == 1) & ndimage.binary_dilation(lm_s != 1, iterations=1)

    # 1. Geographical Map (hypsometric tint + bathymetry + hillshade + rivers)
    log("Rendering 01_geographical_map.png...")
    geo = np.zeros((H2, W2, 3), dtype=np.float32)
    # Sea bathymetry blue gradient
    sea_t = np.clip(-elev_s / 4500.0, 0.0, 1.0)
    geo[lm_s == 0, 0] = 38 - 28 * sea_t[lm_s == 0]
    geo[lm_s == 0, 1] = 88 - 55 * sea_t[lm_s == 0]
    geo[lm_s == 0, 2] = 152 - 72 * sea_t[lm_s == 0]
    geo[lm_s == 2] = (75, 165, 215)
    # Hypsometric land colors blended with terrain
    e = np.clip(elev_s, 0, 4500)
    # Lowlands green -> hills ochre -> mountains brown -> peaks white
    r_l = np.interp(e, [0, 250, 700, 1500, 2600, 4200], [105, 152, 194, 162, 185, 245])
    g_l = np.interp(e, [0, 250, 700, 1500, 2600, 4200], [148, 174, 174, 134, 175, 245])
    b_l = np.interp(e, [0, 250, 700, 1500, 2600, 4200], [92, 110, 114, 102, 165, 248])
    # Warm desert tint where desert
    des = (lm_s == 1) & ((terr_s == 3) | (terr_s == 7) | (terr_s == 8))
    r_l = np.where(des, 224, r_l)
    g_l = np.where(des, 202, g_l)
    b_l = np.where(des, 150, b_l)
    geo[lm_s == 1, 0] = r_l[lm_s == 1] * shade[lm_s == 1]
    geo[lm_s == 1, 1] = g_l[lm_s == 1] * shade[lm_s == 1]
    geo[lm_s == 1, 2] = b_l[lm_s == 1] * shade[lm_s == 1]
    geo[riv_s] = (45, 130, 205)
    geo[coast_line] = (40, 52, 65)
    save_resized(np.clip(geo, 0, 255).astype(np.uint8), "01_geographical_map.png", scale=1)

    # 2. Province Map
    log("Rendering 02_province_map.png...")
    pmap = rgb_table[prov_s].copy()
    p_edge = np.zeros((H2, W2), dtype=bool)
    p_edge[:, :-1] |= (prov_s[:, :-1] != prov_s[:, 1:])
    p_edge[:-1, :] |= (prov_s[:-1, :] != prov_s[1:, :])
    pmap[p_edge & (lm_s == 1)] = (pmap[p_edge & (lm_s == 1)] * 0.55).astype(np.uint8)
    save_resized(pmap, "02_province_map.png", scale=1)

    # 3. Terrain Map (clean cartographic colors)
    log("Rendering 03_terrain_map.png...")
    t_colors = {
        0:  (148, 186, 102),  # plains
        1:  (38, 106, 46),    # dense forest
        2:  (176, 146, 94),   # hills
        3:  (232, 208, 146),  # desert
        4:  (82, 148, 72),    # sparse forest
        6:  (124, 92, 68),    # mountain
        8:  (188, 162, 114),  # rocky desert
        9:  (88, 152, 156),   # marsh
        13: (218, 56, 48),    # urban
        15: (28, 62, 118),    # ocean/lake
        16: (242, 246, 252),  # alpine snow
    }
    t_lut = np.zeros((256, 3), dtype=np.uint8)
    for k, v in t_colors.items():
        t_lut[k] = v
    timg = t_lut[terr_s].astype(np.float32)
    timg[lm_s == 1] *= shade[lm_s == 1, None]
    timg[lm_s == 2] = (70, 155, 215)
    timg[coast_line] = (20, 35, 55)
    save_resized(np.clip(timg, 0, 255).astype(np.uint8), "03_terrain_map.png", scale=1)

    # 4. Heightmap
    log("Rendering 04_heightmap.png...")
    hm_rgb = np.stack([hm_s, hm_s, hm_s], axis=-1)
    save_resized(hm_rgb, "04_heightmap.png", scale=1)

    # 5. River Map
    log("Rendering 05_river_map.png...")
    rmap = np.full((H2, W2, 3), (235, 232, 222), dtype=np.uint8)
    rmap[lm_s == 0] = (26, 56, 102)
    rmap[lm_s == 2] = (65, 160, 225)
    rmap[coast_line] = (65, 75, 85)
    # Highlight rivers brightly
    riv_dil = ndimage.binary_dilation(riv_s, iterations=1) & (lm_s == 1)
    rmap[riv_dil] = (30, 130, 220)
    rmap[riv_s] = (0, 200, 255)
    save_resized(rmap, "05_river_map.png", scale=1)

    # 6. Country Borders (1990 political)
    log("Rendering 06_country_borders.png...")
    # Import country colors from 04_build_hoi4_data + YGwar colors
    import importlib.util
    spec = importlib.util.spec_from_file_location("b04", str(PREVIEW.parent / "04_build_hoi4_data.py"))
    b04 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b04)
    c_lut = np.zeros((100, 3), dtype=np.uint8)
    c_lut[0] = (24, 52, 96)
    yg_cols = {"YUG": (170, 195, 220), "ALB": (175, 45, 75), "HUN": (90, 160, 95), "BUL": (85, 145, 110)}
    for cid_s, tag in c_meta.items():
        cid = int(cid_s)
        if tag in yg_cols:
            c_lut[cid] = yg_cols[tag]
        elif tag in b04.COUNTRY_CATALOG:
            c_lut[cid] = b04.COUNTRY_CATALOG[tag][2]
        else:
            c_lut[cid] = (160, 160, 160)
    cmap = c_lut[c_s].astype(np.float32)
    cmap[lm_s == 1] *= (0.55 + 0.45 * shade[lm_s == 1, None])
    cmap[lm_s == 2] = (75, 165, 220)
    c_edge = np.zeros((H2, W2), dtype=bool)
    c_edge[:, :-1] |= (c_s[:, :-1] != c_s[:, 1:])
    c_edge[:-1, :] |= (c_s[:-1, :] != c_s[1:, :])
    sub_edge = np.zeros((H2, W2), dtype=bool)
    sub_edge[:, :-1] |= (sub_s[:, :-1] != sub_s[:, 1:])
    sub_edge[:-1, :] |= (sub_s[:-1, :] != sub_s[1:, :])
    cmap[sub_edge & (lm_s == 1)] = (90, 90, 90)
    cmap[ndimage.binary_dilation(c_edge, iterations=1) & (lm_s == 1)] = (25, 25, 25)
    save_resized(np.clip(cmap, 0, 255).astype(np.uint8), "06_country_borders.png", scale=1)

    # 7. State Borders
    log("Rendering 07_state_borders.png...")
    st_s = prov_state[prov_s]
    rng = np.random.default_rng(77)
    st_pal = rng.integers(65, 230, size=(int(prov_state.max()) + 2, 3), dtype=np.uint8)
    st_pal[0] = (24, 52, 96)
    smap = st_pal[st_s].copy()
    smap[lm_s == 2] = (75, 165, 220)
    s_edge = np.zeros((H2, W2), dtype=bool)
    s_edge[:, :-1] |= (st_s[:, :-1] != st_s[:, 1:])
    s_edge[:-1, :] |= (st_s[:-1, :] != st_s[1:, :])
    smap[s_edge & (lm_s == 1)] = (35, 35, 35)
    save_resized(smap, "07_state_borders.png", scale=1)

    # 8. Strategic Regions (land + naval)
    log("Rendering 08_strategic_regions.png...")
    sr_s = prov_sr[prov_s]
    sr_pal = rng.integers(55, 235, size=(int(prov_sr.max()) + 2, 3), dtype=np.uint8)
    srmap = sr_pal[sr_s].astype(np.float32)
    srmap[lm_s == 0] = srmap[lm_s == 0] * 0.55 + np.array([10, 35, 80]) * 0.45
    sr_edge = np.zeros((H2, W2), dtype=bool)
    sr_edge[:, :-1] |= (sr_s[:, :-1] != sr_s[:, 1:])
    sr_edge[:-1, :] |= (sr_s[:-1, :] != sr_s[1:, :])
    srmap[ndimage.binary_dilation(sr_edge, iterations=1)] = (20, 20, 20)
    save_resized(np.clip(srmap, 0, 255).astype(np.uint8), "08_strategic_regions.png", scale=1)

    # 9. Sea Provinces
    log("Rendering 09_sea_provinces.png...")
    seamap = np.full((H2, W2, 3), (58, 66, 60), dtype=np.uint8)
    sea_m = (lm_s == 0)
    seamap[sea_m] = rgb_table[prov_s[sea_m]]
    seamap[lm_s == 2] = (100, 215, 240)
    seamap[p_edge & sea_m] = (20, 40, 75)
    seamap[coast_line] = (225, 225, 215)
    save_resized(seamap, "09_sea_provinces.png", scale=1)

    # 10. Full Map Overview (political + shaded relief + rivers + railways + major cities)
    log("Rendering 10_full_map_overview.png...")
    ov = cmap.copy()
    ov[riv_s] = (45, 130, 210)
    ov[rail_s & (lm_s == 1)] = ov[rail_s & (lm_s == 1)] * 0.65 + np.array([90, 50, 35]) * 0.35
    ov_im = Image.fromarray(np.clip(ov, 0, 255).astype(np.uint8), mode="RGB")
    draw = ImageDraw.Draw(ov_im)
    tf = Transformer.from_crs("EPSG:4326", PROJ, always_xy=True)
    LABEL_CITIES = [
        ("Belgrade", 20.46, 44.80), ("Zagreb", 15.98, 45.81), ("Sarajevo", 18.36, 43.85),
        ("Ljubljana", 14.51, 46.05), ("Skopje", 21.43, 41.99), ("Tirana", 19.82, 41.33),
        ("London", -0.12, 51.51), ("Paris", 2.35, 48.86), ("Berlin", 13.40, 52.52),
        ("Rome", 12.50, 41.90), ("Madrid", -3.70, 40.42), ("Lisbon", -9.14, 38.72),
        ("Vienna", 16.37, 48.21), ("Prague", 14.42, 50.08), ("Warsaw", 21.01, 52.23),
        ("Oslo", 10.75, 59.91), ("Stockholm", 18.07, 59.33), ("Helsinki", 24.94, 60.17),
        ("Reykjavik", -21.94, 64.15), ("Kyiv", 30.52, 50.45), ("Moscow", 37.62, 55.76),
        ("Bucharest", 26.10, 44.43), ("Sofia", 23.32, 42.70), ("Budapest", 19.04, 47.50),
        ("Athens", 23.73, 37.98), ("Istanbul", 28.98, 41.01), ("Ankara", 32.86, 39.93),
        ("Damascus", 36.29, 33.51), ("Baghdad", 44.36, 33.31), ("Tehran", 51.39, 35.69),
        ("Jerusalem", 35.21, 31.77), ("Riyadh", 46.72, 24.71), ("Cairo", 31.24, 30.04),
        ("Tripoli", 13.19, 32.89), ("Tunis", 10.18, 36.81), ("Algiers", 3.06, 36.75),
        ("Casablanca", -7.59, 33.57),
    ]
    for cname, lon, lat in LABEL_CITIES:
        xk, yk = tf.transform(lon, lat)
        x = int((xk - TRANSFORM.c) / TRANSFORM.a) // S
        y = int((yk - TRANSFORM.f) / TRANSFORM.e) // S
        if 10 <= x < W2 - 40 and 10 <= y < H2 - 12:
            draw.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 230, 60), outline=(20, 20, 20))
            draw.text((x + 5, y - 6), cname, fill=(15, 15, 15))
            draw.text((x + 4, y - 7), cname, fill=(255, 255, 245))
    ov_im.save(PREVIEW / "10_full_map_overview.png", optimize=True)
    log(f"  saved 10_full_map_overview.png ({W2}x{H2})")

    # 11. 1:1 High-Detail Balkan Focus Zoom (Yugoslavia + neighbors!)
    log("Rendering 11_balkans_detail.png (full 1:1 Balkan theater zoom)...")
    # Box covering lon 11.5..27.0, lat 39.0..48.5
    x0_k, y1_k = tf.transform(11.5, 48.5)
    x1_k, y0_k = tf.transform(27.0, 39.0)
    c0 = max(0, int((x0_k - TRANSFORM.c) / TRANSFORM.a))
    c1 = min(MAP_W, int((x1_k - TRANSFORM.c) / TRANSFORM.a))
    r0 = max(0, int((y1_k - TRANSFORM.f) / TRANSFORM.e))
    r1 = min(MAP_H, int((y0_k - TRANSFORM.f) / TRANSFORM.e))

    p_b = prov[r0:r1, c0:c1]
    lm_b = lm[r0:r1, c0:c1]
    hm_b = hm[r0:r1, c0:c1]
    sub_b = sub_arr[r0:r1, c0:c1]
    riv_b = (riv[r0:r1, c0:c1] <= 11)
    sh_b = compute_hillshade(hm_b)

    # Distinct colors per Balkan subentity (SVN, CRO, BOS, RSB, HRZ, SER, VOJ, KOS, MNT, MAC, ALB, HUN, BUL, ROM, GRE, ITA, AUS)
    s_meta = json.loads((PROC / "subentity_meta.json").read_text())["id_to_tag"]
    sub_cols = {
        "SVN": (195, 225, 195), "CRO": (225, 155, 155), "BOS": (145, 185, 225),
        "RSB": (205, 165, 215), "HRZ": (235, 190, 145), "SER": (215, 130, 130),
        "VOJ": (230, 185, 160), "KOS": (160, 175, 225), "MNT": (185, 145, 145),
        "MAC": (230, 215, 135), "ALB": (190, 120, 140), "HUN": (145, 195, 145),
        "BUL": (135, 180, 155), "ROM": (220, 205, 140), "GRE": (150, 195, 230),
        "ITA": (155, 195, 150), "AUS": (215, 215, 220),
    }
    sb_lut = np.full((120, 3), 185, dtype=np.uint8)
    sb_lut[0] = (32, 72, 128)
    for k, tag in s_meta.items():
        if tag in sub_cols:
            sb_lut[int(k)] = sub_cols[tag]
    bimg = sb_lut[sub_b].astype(np.float32)
    bimg[lm_b == 1] *= (0.55 + 0.45 * sh_b[lm_b == 1, None])
    bimg[lm_b == 2] = (75, 170, 225)
    # Draw province borders subtly, subentity borders boldly, rivers in bright blue
    pe_b = np.zeros_like(lm_b, dtype=bool)
    pe_b[:, :-1] |= (p_b[:, :-1] != p_b[:, 1:])
    pe_b[:-1, :] |= (p_b[:-1, :] != p_b[1:, :])
    se_b = np.zeros_like(lm_b, dtype=bool)
    se_b[:, :-1] |= (sub_b[:, :-1] != sub_b[:, 1:])
    se_b[:-1, :] |= (sub_b[:-1, :] != sub_b[1:, :])
    bimg[pe_b & (lm_b == 1)] *= 0.72
    bimg[pe_b & (lm_b == 0)] = (48, 96, 155)
    bimg[riv_b] = (25, 130, 225)
    bimg[ndimage.binary_dilation(se_b, iterations=1) & (lm_b == 1)] = (25, 25, 25)
    bim = Image.fromarray(np.clip(bimg, 0, 255).astype(np.uint8), mode="RGB")
    # Upscale 2x so labels and fine provinces are crystal clear
    bim = bim.resize((bim.size[0] * 2, bim.size[1] * 2), Image.Resampling.NEAREST)
    bd = ImageDraw.Draw(bim)
    BALKAN_CITIES = [
        ("Belgrade", 20.46, 44.80), ("Zagreb", 15.98, 45.81), ("Sarajevo", 18.36, 43.85),
        ("Ljubljana", 14.51, 46.05), ("Split", 16.44, 43.51), ("Dubrovnik", 18.09, 42.65),
        ("Banja Luka", 17.19, 44.77), ("Mostar", 17.81, 43.34), ("Novi Sad", 19.83, 45.25),
        ("Podgorica", 19.26, 42.44), ("Skopje", 21.43, 41.99), ("Pristina", 21.17, 42.66),
        ("Tirana", 19.82, 41.33), ("Knin", 16.20, 44.04), ("Vukovar", 19.00, 45.35),
        ("Tuzla", 18.67, 44.54), ("Nis", 21.90, 43.32), ("Budapest", 19.04, 47.50),
        ("Sofia", 23.32, 42.70), ("Bucharest", 26.10, 44.43), ("Thessaloniki", 22.94, 40.64),
    ]
    for cname, lon, lat in BALKAN_CITIES:
        xk, yk = tf.transform(lon, lat)
        x = (int((xk - TRANSFORM.c) / TRANSFORM.a) - c0) * 2
        y = (int((yk - TRANSFORM.f) / TRANSFORM.e) - r0) * 2
        if 8 <= x < bim.size[0] - 60 and 8 <= y < bim.size[1] - 14:
            bd.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 225, 40), outline=(15, 15, 15))
            bd.text((x + 7, y - 6), cname, fill=(10, 10, 10))
            bd.text((x + 6, y - 7), cname, fill=(255, 255, 255))
    bim.save(PREVIEW / "11_balkans_detail.png", optimize=True)
    log(f"  saved 11_balkans_detail.png ({bim.size[0]}x{bim.size[1]})")
    log("ALL 11 VISUAL PREVIEWS RENDERED.")


if __name__ == "__main__":
    main()
