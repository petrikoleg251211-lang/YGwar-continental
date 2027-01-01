#!/usr/bin/env python3
"""Stage 8-10: Build all HOI4 map bitmap layers and definition.csv.

Outputs written directly to $OUT/map/ (staged before final integration):
  - provinces.bmp     24-bit RGB, uncompressed BITMAPINFOHEADER
  - definition.csv    CRLF line endings, contiguous IDs 0..N
  - heightmap.bmp     8-bit greyscale (indexed 0..255), sea level = 95
  - world_normal.bmp  24-bit RGB tangent-space normals from heightmap
  - terrain.bmp       8-bit indexed, authentic HOI4 graphical terrain palette
  - rivers.bmp        8-bit indexed, strict 4-connected tree rivers with source(0)/merge(1)
  - trees.bmp         8-bit indexed (1/4 resolution 960x832), forest tree clusters
  - cities.bmp        8-bit indexed, city model footprint map
  - continent.txt     HOI4 continent definitions
  - default.map       HOI4 map manifest
  - seasons.txt       seasonal shader config
  - ambient_object.txt
  - adjacency_rules.txt
"""
import json, struct, time
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import skeletonize
from numba import njit

from config import PROC, OUT, MAP_W, MAP_H, SEA_LEVEL

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Strict BITMAPINFOHEADER (40-byte DIB, BI_RGB=0) BMP writers for Clausewitz
# ---------------------------------------------------------------------------
def write_bmp_24(path, rgb):
    """Write 24-bit uncompressed bottom-up BMP with BITMAPINFOHEADER (dib=40, comp=0)."""
    H, W, _ = rgb.shape
    row_bytes = W * 3
    pad = (4 - (row_bytes % 4)) % 4
    stride = row_bytes + pad
    img_size = stride * H
    file_size = 54 + img_size

    # Convert RGB -> BGR and flip vertically (bottom-up)
    bgr = rgb[::-1, :, ::-1]
    if pad == 0:
        raw = np.ascontiguousarray(bgr, dtype=np.uint8).tobytes()
    else:
        buf = np.zeros((H, stride), dtype=np.uint8)
        buf[:, :row_bytes] = bgr.reshape(H, row_bytes)
        raw = buf.tobytes()

    fh = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, 54)
    ih = struct.pack("<IiiHHIIiiII", 40, W, H, 1, 24, 0, img_size, 2835, 2835, 0, 0)
    with open(path, "wb") as f:
        f.write(fh)
        f.write(ih)
        f.write(raw)


def write_bmp_8(path, idx, palette_rgb):
    """Write 8-bit indexed uncompressed bottom-up BMP with 256-color table (dib=40, off=1078)."""
    H, W = idx.shape
    pad = (4 - (W % 4)) % 4
    stride = W + pad
    img_size = stride * H
    off = 54 + 256 * 4
    file_size = off + img_size

    # Build 256x4 BGRA color table
    ct = bytearray(256 * 4)
    for i in range(256):
        r, g, b = palette_rgb[i]
        ct[4*i:4*i+4] = bytes((b, g, r, 0))

    flipped = idx[::-1, :]
    if pad == 0:
        raw = np.ascontiguousarray(flipped, dtype=np.uint8).tobytes()
    else:
        buf = np.zeros((H, stride), dtype=np.uint8)
        buf[:, :W] = flipped
        raw = buf.tobytes()

    fh = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, off)
    ih = struct.pack("<IiiHHIIiiII", 40, W, H, 1, 8, 0, img_size, 2835, 2835, 256, 256)
    with open(path, "wb") as f:
        f.write(fh)
        f.write(ih)
        f.write(ct)
        f.write(raw)


# ---------------------------------------------------------------------------
# Authentic HOI4 Palettes (match vanilla colourmap IDs!)
# ---------------------------------------------------------------------------
def hoi4_terrain_palette():
    pal = [(i, i, i) for i in range(256)]
    known = {
        0:  (86, 124, 27),   # plains
        1:  (0, 86, 6),      # dense forest
        2:  (112, 74, 31),   # hills
        3:  (206, 169, 99),  # desert
        4:  (6, 200, 11),    # sparse forest
        5:  (255, 0, 24),    # farmland plains
        6:  (134, 84, 30),   # mountain
        7:  (252, 255, 0),   # sand desert
        8:  (73, 59, 15),    # rocky desert
        9:  (75, 147, 174),  # marsh
        10: (174, 0, 255),   # mountain highland
        11: (92, 83, 76),    # mountain rock
        12: (255, 0, 240),   # arid steppe/desert
        13: (240, 255, 0),   # urban
        14: (55, 90, 220),   # lakes (unused visually; ocean 15 used per wiki)
        15: (8, 31, 130),    # ocean / water
        16: (255, 255, 255), # permanent snow mountain
        17: (132, 255, 0),   # green hills
        19: (114, 137, 105), # tundra / snow plains
        20: (58, 131, 82),   # forested mountain
        21: (255, 0, 127),   # jungle
    }
    for k, v in known.items():
        pal[k] = v
    return pal


def hoi4_rivers_palette():
    pal = [(0, 0, 0)] * 256
    pal[0] = (0, 255, 0)       # river source
    pal[1] = (255, 0, 0)       # tributary flow-in merge
    pal[2] = (255, 252, 0)     # river split
    pal[3] = (0, 225, 255)     # width 1
    pal[4] = (0, 200, 255)
    pal[5] = (0, 175, 255)
    pal[6] = (0, 150, 255)
    pal[7] = (0, 125, 255)
    pal[8] = (0, 100, 255)
    pal[9] = (0, 75, 255)
    pal[10] = (0, 50, 255)
    pal[11] = (0, 0, 200)      # widest river
    pal[254] = (255, 0, 128)   # ocean / lake water
    pal[255] = (255, 255, 255) # land
    return pal


def hoi4_trees_palette():
    pal = [(0, 0, 0)] * 256
    pal[0] = (0, 0, 0)
    pal[3] = (34, 139, 34)     # temperate deciduous
    pal[4] = (0, 100, 0)       # temperate mixed
    pal[7] = (15, 75, 45)      # boreal pine
    pal[10] = (85, 130, 50)    # mediterranean / sparse
    return pal


def hoi4_cities_palette():
    pal = [(0, 0, 0)] * 256
    pal[0] = (0, 0, 0)
    pal[1] = (180, 180, 180)   # Western / European city
    pal[2] = (200, 160, 120)   # Eastern European / Balkan
    pal[3] = (220, 190, 130)   # Middle Eastern / North African
    return pal


# ---------------------------------------------------------------------------
# Strict 4-connected spanning-forest river builder (Numba)
# ---------------------------------------------------------------------------
@njit(cache=True)
def build_river_trees(skel, water_mask, rank_arr):
    """Build strict 4-connected directed river trees draining into water_mask.

    Guarantees:
      - No loops, no 2x2 blobs, no floating disconnected segments.
      - Source pixels marked with 0, tributary merge pixels marked with 1,
        main river pixels marked with width 3..11.
    """
    H, W = skel.shape
    parent = np.full((H, W), -1, dtype=np.int32)
    dist = np.full((H, W), -1, dtype=np.int32)
    # BFS queue from all skeleton pixels 4-adjacent to water
    q_y = np.empty(H * W // 8 + 10000, dtype=np.int32)
    q_x = np.empty(H * W // 8 + 10000, dtype=np.int32)
    head = 0
    tail = 0

    dy = np.array([-1, 1, 0, 0], dtype=np.int32)
    dx = np.array([0, 0, -1, 1], dtype=np.int32)

    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if skel[y, x] == 0:
                continue
            touches_w = False
            for k in range(4):
                if water_mask[y + dy[k], x + dx[k]] == 1:
                    touches_w = True
                    break
            if touches_w:
                dist[y, x] = 0
                parent[y, x] = -2  # root (mouth)
                q_y[tail] = y
                q_x[tail] = x
                tail += 1

    # Also bridge 8-connected diagonal skeleton pixels during BFS?
    # Better: stay strictly 4-connected, and if a diagonal neighbor is skeleton, add an intermediate 4-neighbor bridge!
    while head < tail:
        y = q_y[head]
        x = q_x[head]
        head += 1
        d0 = dist[y, x]
        for k in range(4):
            ny, nx = y + dy[k], x + dx[k]
            if 1 <= ny < H - 1 and 1 <= nx < W - 1:
                if skel[ny, nx] == 1 and dist[ny, nx] == -1:
                    # Ensure adding (ny,nx) does not create a 2x2 filled square with already visited pixels
                    creates_2x2 = False
                    for oy in (-1, 0):
                        for ox in (-1, 0):
                            c = 0
                            for iy in range(2):
                                for ix in range(2):
                                    yy, xx = ny + oy + iy, nx + ox + ix
                                    if (yy == ny and xx == nx) or dist[yy, xx] >= 0:
                                        c += 1
                            if c == 4:
                                creates_2x2 = True
                                break
                        if creates_2x2:
                            break
                    if not creates_2x2:
                        dist[ny, nx] = d0 + 1
                        parent[ny, nx] = y * W + x
                        q_y[tail] = ny
                        q_x[tail] = nx
                        tail += 1

    # Compute subtree size (flow accumulation) in reverse BFS order
    sub_sz = np.zeros((H, W), dtype=np.int32)
    n_children = np.zeros((H, W), dtype=np.int16)
    for i in range(tail - 1, -1, -1):
        y, x = q_y[i], q_x[i]
        sub_sz[y, x] += 1
        p = parent[y, x]
        if p >= 0:
            py, px = p // W, p - (p // W) * W
            sub_sz[py, px] += sub_sz[y, x]
            n_children[py, px] += 1

    # Prune tiny 1-2 px twigs & render HOI4 river indices
    out = np.where(water_mask == 1, 254, 255).astype(np.uint8)
    # Keep only river branches with total mouth flow >= 8 px (eliminates coastal 2px stubs)
    keep = np.zeros((H, W), dtype=np.uint8)
    for i in range(tail):
        y, x = q_y[i], q_x[i]
        p = parent[y, x]
        if p == -2:
            if sub_sz[y, x] >= 8:
                keep[y, x] = 1
        elif p >= 0:
            py, px = p // W, p - (p // W) * W
            if keep[py, px] == 1 and (sub_sz[y, x] >= 4 or n_children[py, px] == 1):
                keep[y, x] = 1

    # Recompute kept child counts & assign main stem vs tributary
    kept_children = np.zeros((H, W), dtype=np.int16)
    best_child = np.full((H, W), -1, dtype=np.int32)
    best_child_sz = np.zeros((H, W), dtype=np.int32)
    for i in range(tail):
        y, x = q_y[i], q_x[i]
        if keep[y, x] == 0:
            continue
        p = parent[y, x]
        if p >= 0:
            py, px = p // W, p - (p // W) * W
            kept_children[py, px] += 1
            if sub_sz[y, x] > best_child_sz[py, px]:
                best_child_sz[py, px] = sub_sz[y, x]
                best_child[py, px] = y * W + x

    # Paint river widths (3..11), sources (0), and tributary merges (1)
    for i in range(tail):
        y, x = q_y[i], q_x[i]
        if keep[y, x] == 0:
            continue
        # Width based on both Natural Earth rank and upstream pixel accumulation
        s = sub_sz[y, x]
        rk = int(rank_arr[y, x])
        w_idx = 3
        if s >= 350 or rk >= 9:
            w_idx = 10
        elif s >= 200 or rk >= 8:
            w_idx = 9
        elif s >= 120 or rk >= 7:
            w_idx = 8
        elif s >= 70 or rk >= 6:
            w_idx = 7
        elif s >= 38 or rk >= 5:
            w_idx = 6
        elif s >= 20 or rk >= 4:
            w_idx = 5
        elif s >= 10:
            w_idx = 4
        out[y, x] = w_idx

    # Mark sources (0) at leaves and merges (1) at non-main-stem tributary junctions
    for i in range(tail):
        y, x = q_y[i], q_x[i]
        if keep[y, x] == 0:
            continue
        p = parent[y, x]
        if kept_children[y, x] == 0 and p >= 0:
            out[y, x] = 0  # headwater source
        elif p >= 0:
            py, px = p // W, p - (p // W) * W
            if kept_children[py, px] >= 2 and best_child[py, px] != (y * W + x):
                out[y, x] = 1  # tributary merge pixel adjacent to main stem

    return out


def main():
    map_dir = OUT / "map"
    map_dir.mkdir(parents=True, exist_ok=True)

    log("Loading processed arrays...")
    prov = np.load(PROC / "provinces.npy")
    rgb_table = np.load(PROC / "rgb_table.npy")
    land_mask = np.load(PROC / "land_mask.npy")
    coastal = np.load(PROC / "coastal.npy")
    cont_arr = np.load(PROC / "continent.npy")
    elev = np.load(PROC / "elev_m.npy")
    lc = np.load(PROC / "landcover.npy")
    urb = np.load(PROC / "urban_mask.npy")
    river_rank = np.load(PROC / "river_rank.npy")
    pop = np.load(PROC / "pop_density.npy")
    stats = json.loads((PROC / "province_stats.json").read_text())
    n_land = stats["land_provinces"]
    n_sea = stats["sea_provinces"]
    n_lake = stats["lake_provinces"]
    total = stats["total_provinces"]

    # -----------------------------------------------------------------------
    # 1. provinces.bmp (24-bit RGB uncompressed BITMAPINFOHEADER)
    # -----------------------------------------------------------------------
    log("1/7 Writing map/provinces.bmp (24-bit RGB)...")
    prov_rgb = rgb_table[prov]
    write_bmp_24(map_dir / "provinces.bmp", prov_rgb)

    # -----------------------------------------------------------------------
    # 2. heightmap.bmp (8-bit greyscale, sea level = 95) & world_normal.bmp
    # -----------------------------------------------------------------------
    log("2/7 Building map/heightmap.bmp & map/world_normal.bmp from SRTM + bathymetry...")
    hm_f = np.zeros((MAP_H, MAP_W), dtype=np.float32)
    land_bool = (land_mask == 1)
    sea_bool = (land_mask == 0)
    lake_bool = (land_mask == 2)

    # Land: 96..255 via smooth sqrt-like curve so valleys/hills/mountains all read clearly
    e_land = np.clip(elev, 0.0, 5600.0)
    # 0m -> 96, 300m -> 112, 800m -> 134, 1500m -> 162, 2500m -> 196, 4000m -> 235, 5500m -> 255
    hm_land = 96.0 + 159.0 * np.power(e_land / 5600.0, 0.62)
    # Water: 20..93 from bathymetry (shallow shelf ~86-93, deep abyss ~22-55)
    d_sea = np.clip(-elev, 5.0, 5200.0)
    hm_sea = 93.0 - 70.0 * np.power(d_sea / 5200.0, 0.55)

    hm_f[land_bool] = hm_land[land_bool]
    hm_f[sea_bool] = hm_sea[sea_bool]
    hm_f[lake_bool] = 88.0

    # Gentle smoothing within land & within sea separately so coastlines stay crisp (no underwater land!)
    hm_land_sm = ndimage.gaussian_filter(np.where(land_bool, hm_f, 96.0), sigma=1.1)
    hm_sea_sm = ndimage.gaussian_filter(np.where(~land_bool, hm_f, 92.0), sigma=1.5)
    hm_u8 = np.where(
        land_bool,
        np.clip(np.round(hm_land_sm), SEA_LEVEL + 1, 255),
        np.clip(np.round(hm_sea_sm), 15, SEA_LEVEL - 2),
    ).astype(np.uint8)
    # Slight coastal taper: pixels 1 px inside coast gently settle to <= 108 unless coastal cliffs
    coast_1 = land_bool & ndimage.binary_dilation(~land_bool, iterations=1)
    hm_u8[coast_1] = np.minimum(hm_u8[coast_1], 112)

    grey_pal = [(i, i, i) for i in range(256)]
    write_bmp_8(map_dir / "heightmap.bmp", hm_u8, grey_pal)
    np.save(PROC / "heightmap_u8.npy", hm_u8)

    # world_normal.bmp: tangent-space normal map from smoothed heightmap
    hf = ndimage.gaussian_filter(hm_u8.astype(np.float32), sigma=0.9)
    gy, gx = np.gradient(hf)
    strength = 0.28
    nx = -gx * strength
    ny = gy * strength
    nz = np.ones_like(nx)
    norm = np.sqrt(nx*nx + ny*ny + nz*nz)
    nx /= norm; ny /= norm; nz /= norm
    wn = np.empty((MAP_H, MAP_W, 3), dtype=np.uint8)
    wn[..., 0] = np.clip(np.round((nx * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    wn[..., 1] = np.clip(np.round((ny * 0.5 + 0.5) * 255.0), 0, 255).astype(np.uint8)
    wn[..., 2] = np.clip(np.round((nz * 0.5 + 0.5) * 255.0), 128, 255).astype(np.uint8)
    write_bmp_24(map_dir / "world_normal.bmp", wn)

    # -----------------------------------------------------------------------
    # 3. terrain.bmp (8-bit indexed HOI4 graphical terrain) + provincial terrain
    # -----------------------------------------------------------------------
    log("3/7 Classifying real terrain from ESA CCI LC 1992 + SRTM elevation/slope + urban...")
    gy_e, gx_e = np.gradient(np.where(land_bool, elev, 0.0))
    slope_m = np.hypot(gy_e, gx_e)  # m per 2.28 km pixel
    # Local topographic relief (max - min in ~11 km window) captures rugged Dinaric/Alpine/Carpathian terrain!
    relief = ndimage.maximum_filter(np.where(land_bool, elev, 0.0), size=5) - \
             ndimage.minimum_filter(np.where(land_bool, elev, 5000.0), size=5)

    terr = np.full((MAP_H, MAP_W), 15, dtype=np.uint8)  # 15 = ocean/water
    # Base land = 0 (plains)
    terr[land_bool] = 0

    # Farmland / cropland (CCI 10, 11, 12, 20, 30) -> 0 (plains) or 5 (farmland plains)
    is_crop = (lc == 10) | (lc == 11) | (lc == 12) | (lc == 20)
    terr[land_bool & is_crop] = 0

    # Forest (CCI 50, 60, 61, 62, 70, 71, 72, 80, 81, 82, 90, 100)
    is_dense_forest = (lc == 50) | (lc == 60) | (lc == 61) | (lc == 70) | (lc == 71) | (lc == 80) | (lc == 81) | (lc == 90)
    is_sparse_forest = (lc == 62) | (lc == 72) | (lc == 82) | (lc == 100) | (lc == 40)
    terr[land_bool & is_sparse_forest] = 4
    terr[land_bool & is_dense_forest] = 1

    # Desert / bare / sparse arid (CCI 200, 201, 202, 150, 152, 153 where dry)
    is_desert_sand = (lc == 200) | (lc == 201)
    is_desert_rock = (lc == 202)
    terr[land_bool & is_desert_rock] = 8
    terr[land_bool & is_desert_sand] = 3

    # Marsh / wetlands (CCI 160, 170, 180)
    is_marsh = (lc == 160) | (lc == 170) | (lc == 180)
    terr[land_bool & is_marsh] = 9

    # Hills: moderate elevation or rugged relief (not overridden if desert/marsh? Hills override plains/forest/desert on uplands)
    is_hills = land_bool & (((elev >= 450.0) & (elev < 1200.0) & (relief >= 180.0)) |
                            ((elev >= 300.0) & (relief >= 260.0)) |
                            ((elev >= 750.0) & (elev < 1300.0)))
    terr[is_hills] = 2

    # Mountains: high elevation or very steep relief (Alps, Dinaric Alps, Pyrenees, Carpathians, Caucasus, Zagros, Atlas, Scandes, Taurus)
    is_mtn = land_bool & (((elev >= 1200.0) & (relief >= 320.0)) | (elev >= 1650.0) | (relief >= 650.0))
    terr[is_mtn] = 6
    # Alpine snow peaks (permanent snow CCI 220 or > 2600m)
    is_snow = land_bool & ((lc == 220) | (elev >= 2700.0))
    terr[is_snow] = 16

    # Urban footprints (NE urban areas or CCI 190 or dense pop > 1800/km^2)
    is_urban = land_bool & ((urb == 1) | (lc == 190) | (pop >= 1800.0))
    terr[is_urban] = 13

    write_bmp_8(map_dir / "terrain.bmp", terr, hoi4_terrain_palette())
    np.save(PROC / "terrain_idx.npy", terr)

    # Map graphical terrain pixel -> provincial terrain category (0..7)
    # 0=plains, 1=forest, 2=hills, 3=mountain, 4=desert, 5=marsh, 6=urban
    pix_cat = np.zeros((MAP_H, MAP_W), dtype=np.uint8)
    pix_cat[(terr == 1) | (terr == 4)] = 1
    pix_cat[terr == 2] = 2
    pix_cat[(terr == 6) | (terr == 16)] = 3
    pix_cat[(terr == 3) | (terr == 7) | (terr == 8)] = 4
    pix_cat[terr == 9] = 5
    pix_cat[terr == 13] = 6

    # Compute provincial terrain for every land province (vectorized via bincount!)
    p_flat = prov.ravel()
    c_flat = pix_cat.ravel()
    cat_counts = np.zeros((n_land + 1, 7), dtype=np.int32)
    land_sel = p_flat <= n_land
    pf_l = p_flat[land_sel]
    cf_l = c_flat[land_sel]
    for k in range(7):
        cat_counts[:, k] = np.bincount(pf_l[cf_l == k], minlength=n_land + 1)

    CAT_NAMES = ["plains", "forest", "hills", "mountain", "desert", "marsh", "urban"]
    prov_terrain = ["unknown"] * (total + 1)
    # Also mark top urban centers (pop or urban share >= 28% and >= 5 urban px) as 'urban'
    tot_l = cat_counts.sum(axis=1)
    for pid in range(1, n_land + 1):
        cnts = cat_counts[pid]
        tpx = max(1, int(tot_l[pid]))
        if cnts[6] >= 5 and cnts[6] / tpx >= 0.25:
            prov_terrain[pid] = "urban"
        elif cnts[5] / tpx >= 0.30:
            prov_terrain[pid] = "marsh"
        else:
            # Dominant non-urban terrain
            best_k = int(np.argmax(cnts[:6]))
            prov_terrain[pid] = CAT_NAMES[best_k]

    for pid in range(n_land + 1, n_land + n_sea + 1):
        prov_terrain[pid] = "ocean"
    for pid in range(n_land + n_sea + 1, total + 1):
        prov_terrain[pid] = "lakes"

    # Log terrain distribution across land provinces
    from collections import Counter
    tc = Counter(prov_terrain[1:n_land + 1])
    log(f"  Land province terrain breakdown: {dict(tc)}")

    # -----------------------------------------------------------------------
    # 4. definition.csv (strict CRLF \r\n line endings!)
    # -----------------------------------------------------------------------
    log("4/7 Writing map/definition.csv (strict CRLF)...")
    # Dominant continent for each land province
    cont_flat = cont_arr.ravel()[land_sel]
    # Fast mode per province: continent values are in {1, 5, 6, 7}
    prov_cont = np.zeros(total + 1, dtype=np.uint8)
    best_c_cnt = np.zeros(n_land + 1, dtype=np.int32)
    for cid in (1, 5, 6, 7):
        cnt = np.bincount(pf_l[cont_flat == cid], minlength=n_land + 1)
        upd = cnt > best_c_cnt
        prov_cont[:n_land + 1][upd] = cid
        best_c_cnt[upd] = cnt[upd]
    # Fallback any missed land province to europe (1)
    prov_cont[1:n_land + 1] = np.where(prov_cont[1:n_land + 1] == 0, 1, prov_cont[1:n_land + 1])

    lines = ["0;0;0;0;land;false;unknown;0"]
    for pid in range(1, total + 1):
        r, g, b = int(rgb_table[pid, 0]), int(rgb_table[pid, 1]), int(rgb_table[pid, 2])
        if pid <= n_land:
            ptype = "land"
            cflag = "true" if coastal[pid] else "false"
            cont_id = int(prov_cont[pid])
        elif pid <= n_land + n_sea:
            ptype = "sea"
            cflag = "true" if coastal[pid] else "false"
            cont_id = 0
        else:
            ptype = "lake"
            cflag = "false"
            cont_id = 0
        lines.append(f"{pid};{r};{g};{b};{ptype};{cflag};{prov_terrain[pid]};{cont_id}")

    (map_dir / "definition.csv").write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))
    (PROC / "prov_terrain.json").write_text(json.dumps(prov_terrain))
    np.save(PROC / "prov_continent.npy", prov_cont)
    log(f"  definition.csv written: {len(lines)} lines (IDs 0..{total})")

    # -----------------------------------------------------------------------
    # 5. rivers.bmp (strict 4-connected spanning forest draining into sea/lake)
    # -----------------------------------------------------------------------
    log("5/7 Building strict 4-connected map/rivers.bmp from Natural Earth rivers...")
    water_u8 = (land_mask != 1).astype(np.uint8)
    # Keep important rivers (rank >= 2) and dilate slightly before skeletonizing to bridge 1px raster gaps
    riv_bin = (river_rank >= 2) & land_bool
    # Close tiny 1-pixel gaps so main stems connect continuously to sea/lake mouths
    riv_closed = ndimage.binary_closing(riv_bin, structure=np.ones((3, 3))) & land_bool
    skel = skeletonize(riv_closed).astype(np.uint8)
    # Convert 8-connected diagonal transitions in skeleton into 4-connected steps by adding 1 orthogonal pixel
    # (build_river_trees then safely strips any 2x2 redundancy via BFS!)
    diag1 = (skel[:-1, :-1] == 1) & (skel[1:, 1:] == 1) & (skel[:-1, 1:] == 0) & (skel[1:, :-1] == 0) & (land_bool[:-1, 1:])
    skel[:-1, 1:][diag1] = 1
    diag2 = (skel[:-1, 1:] == 1) & (skel[1:, :-1] == 1) & (skel[:-1, :-1] == 0) & (skel[1:, 1:] == 0) & (land_bool[:-1, :-1])
    skel[:-1, :-1][diag2] = 1

    # Propagate max river rank onto skeleton pixels (3x3 dilation of rank)
    rank_dil = ndimage.maximum_filter(river_rank, size=3)
    rivers_bmp = build_river_trees(skel, water_u8, rank_dil)
    write_bmp_8(map_dir / "rivers.bmp", rivers_bmp, hoi4_rivers_palette())
    np.save(PROC / "rivers_bmp.npy", rivers_bmp)
    n_riv_px = int(((rivers_bmp <= 11)).sum())
    n_src = int((rivers_bmp == 0).sum())
    n_mrg = int((rivers_bmp == 1).sum())
    log(f"  rivers.bmp written: {n_riv_px:,} river px ({n_src} sources, {n_mrg} tributary merges)")

    # -----------------------------------------------------------------------
    # 6. trees.bmp (1/4 resolution 960x832, 8-bit indexed, authentic forest cover)
    # -----------------------------------------------------------------------
    log("6/7 Building map/trees.bmp (960x832) from ESA CCI 1992 forest cover...")
    th, tw = MAP_H // 4, MAP_W // 4
    lc_sub = lc[::4, ::4]
    land_sub = land_bool[::4, ::4]
    elev_sub = elev[::4, ::4]
    trees = np.zeros((th, tw), dtype=np.uint8)
    rng = np.random.default_rng(1990)
    # Place natural scattered tree dots inside real forest pixels (matches default.map tree = { 3 4 7 10 })
    r_grid = rng.random((th, tw))
    # Boreal needleleaf (CCI 70,71,72,80,81,82) -> 7
    boreal = land_sub & ((lc_sub == 70) | (lc_sub == 71) | (lc_sub == 72) | (lc_sub == 80) | (lc_sub == 81) | (lc_sub == 82))
    trees[boreal & (r_grid < 0.38)] = 7
    # Temperate broadleaf / mixed (CCI 50,60,61,62,90) -> 3 or 4
    broad = land_sub & ((lc_sub == 50) | (lc_sub == 60) | (lc_sub == 61) | (lc_sub == 62) | (lc_sub == 90))
    trees[broad & (r_grid < 0.22)] = 3
    trees[broad & (r_grid >= 0.22) & (r_grid < 0.42)] = 4
    # Sparse/Mediterranean wood (CCI 40, 100) -> 10
    med = land_sub & ((lc_sub == 40) | (lc_sub == 100))
    trees[med & (r_grid < 0.16)] = 10
    # Clear trees on high alpine snow (>2400m)
    trees[elev_sub > 2400.0] = 0
    write_bmp_8(map_dir / "trees.bmp", trees, hoi4_trees_palette())
    log(f"  trees.bmp written: {tw}x{th}, {int((trees>0).sum()):,} forest tree markers")

    # -----------------------------------------------------------------------
    # 7. cities.bmp + static map configuration files
    # -----------------------------------------------------------------------
    log("7/7 Building map/cities.bmp & map configuration files...")
    cities_bmp = np.zeros((MAP_H, MAP_W), dtype=np.uint8)
    # Assign regional city style (1=European, 2=Eastern/Balkan, 3=Middle East/North Africa)
    cities_bmp[is_urban & (cont_arr == 1)] = 1
    cities_bmp[is_urban & ((cont_arr == 5) | (cont_arr == 6) | (cont_arr == 7))] = 3
    write_bmp_8(map_dir / "cities.bmp", cities_bmp, hoi4_cities_palette())

    (map_dir / "continent.txt").write_text(
        "continents = {\n"
        "\teurope\n"
        "\tnorth_america\n"
        "\tsouth_america\n"
        "\taustralia\n"
        "\tafrica\n"
        "\tasia\n"
        "\tmiddle_east\n"
        "}\n"
    )
    (map_dir / "default.map").write_text(
        'definitions = "definition.csv"\n'
        'provinces = "provinces.bmp"\n'
        'positions = "positions.txt"\n'
        'terrain = "terrain.bmp"\n'
        'rivers = "rivers.bmp"\n'
        'heightmap = "heightmap.bmp"\n'
        'tree_definition = "trees.bmp"\n'
        'continent = "continent.txt"\n'
        'adjacency_rules = "adjacency_rules.txt"\n'
        'adjacencies = "adjacencies.csv"\n'
        'ambient_object = "ambient_object.txt"\n'
        'seasons = "seasons.txt"\n'
        '\n'
        'tree = { 3 4 7 10 }\n'
    )
    (map_dir / "seasons.txt").write_text(
        "winter = {\n"
        "\tstart_date=00.12.01\n"
        "\tend_date=00.02.28\n"
        "\thsv_north={ 0 0.1 1 }\n"
        "\tcolorbalance_north={ 0.9 0.9 1 }\n"
        "\thsv_center={ 0 1 1 }\n"
        "\tcolorbalance_center={ 1 1 1 }\n"
        "\thsv_south={ 0 1 1 }\n"
        "\tcolorbalance_south={ 1 1 1 }\n"
        "}\n"
    )
    (map_dir / "ambient_object.txt").write_text("# YGwar continental map ambient objects\n")
    (map_dir / "adjacency_rules.txt").write_text(
        "# YGwar continental strait and canal adjacency rules\n"
        "adjacency_rule = {\n"
        "\tname = \"BOSPHORUS_STRAIT\"\n"
        "\tcontested = { army = no navy = no submarine = no trade = yes }\n"
        "\tenemy = { army = no navy = no submarine = no trade = no }\n"
        "\tfriend = { army = yes navy = yes submarine = yes trade = yes }\n"
        "\tneutral = { army = no navy = yes submarine = yes trade = yes }\n"
        "\ticon = 0\n"
        "}\n"
        "adjacency_rule = {\n"
        "\tname = \"SUEZ_CANAL\"\n"
        "\tcontested = { army = no navy = no submarine = no trade = no }\n"
        "\tenemy = { army = no navy = no submarine = no trade = no }\n"
        "\tfriend = { army = yes navy = yes submarine = yes trade = yes }\n"
        "\tneutral = { army = no navy = yes submarine = yes trade = yes }\n"
        "\ticon = 0\n"
        "}\n"
        "adjacency_rule = {\n"
        "\tname = \"GIBRALTAR_STRAIT\"\n"
        "\tcontested = { army = no navy = yes submarine = yes trade = yes }\n"
        "\tenemy = { army = no navy = no submarine = yes trade = no }\n"
        "\tfriend = { army = yes navy = yes submarine = yes trade = yes }\n"
        "\tneutral = { army = no navy = yes submarine = yes trade = yes }\n"
        "\ticon = 0\n"
        "}\n"
    )
    log("STAGE 8-10 COMPLETE.")


if __name__ == "__main__":
    main()
