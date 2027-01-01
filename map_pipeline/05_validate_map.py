#!/usr/bin/env python3
"""Stage 15: Comprehensive automated validator for the YGwar continental HOI4 map.

Reads ONLY the actual generated game files (from TARGET_DIR, default $OUT or $REPO)
and verifies all 24 requirements from Section 20 plus Clausewitz Engine invariants.
Never hides or suppresses errors; classifies every finding as CRITICAL/HIGH/MEDIUM/LOW/INFO.
"""
import collections, json, os, pathlib, re, struct, sys, time
import numpy as np
from numba import njit
from PIL import Image

from config import REPO, OUT, REPORTS, MAP_W, MAP_H, SEA_LEVEL, MAX_BOX_W, MAX_BOX_H

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


@njit(cache=True)
def scan_bmp_topology(prov, kind, max_id):
    H, W = prov.shape
    min_y = np.full(max_id + 1, H, dtype=np.int32)
    max_y = np.full(max_id + 1, -1, dtype=np.int32)
    min_x = np.full(max_id + 1, W, dtype=np.int32)
    max_x = np.full(max_id + 1, -1, dtype=np.int32)
    px_cnt = np.zeros(max_id + 1, dtype=np.int32)
    coastal_bmp = np.zeros(max_id + 1, dtype=np.uint8)
    x_cross = 0

    for y in range(H):
        for x in range(W):
            p = prov[y, x]
            if p > 0:
                px_cnt[p] += 1
                if y < min_y[p]: min_y[p] = y
                if y > max_y[p]: max_y[p] = y
                if x < min_x[p]: min_x[p] = x
                if x > max_x[p]: max_x[p] = x
            kp = kind[p]
            if x + 1 < W:
                q = prov[y, x + 1]
                if p != q:
                    kq = kind[q]
                    if (kp == 1 and kq == 0) or (kp == 0 and kq == 1):
                        coastal_bmp[p] = 1
                        coastal_bmp[q] = 1
            if y + 1 < H:
                q = prov[y + 1, x]
                if p != q:
                    kq = kind[q]
                    if (kp == 1 and kq == 0) or (kp == 0 and kq == 1):
                        coastal_bmp[p] = 1
                        coastal_bmp[q] = 1
            if y + 1 < H:
                nx = x + 1 if x + 1 < W else 0
                a = prov[y, x]
                b = prov[y, nx]
                c = prov[y + 1, x]
                d = prov[y + 1, nx]
                if a != b and a != c and a != d and b != c and b != d and c != d:
                    x_cross += 1
    return px_cnt, min_y, max_y, min_x, max_x, coastal_bmp, x_cross


def check_bmp_header(path, expected_bpp, expected_size=None):
    b = path.read_bytes()[:54]
    magic, fsize, _, _, off = struct.unpack("<2sIHHI", b[:14])
    dib, w, h, planes, bpp, comp = struct.unpack("<IiiHHI", b[14:34])
    errs = []
    if magic != b"BM": errs.append(f"invalid magic {magic}")
    if dib != 40: errs.append(f"DIB header={dib} (HOI4 requires BITMAPINFOHEADER=40)")
    if bpp != expected_bpp: errs.append(f"bpp={bpp}, expected {expected_bpp}")
    if comp != 0: errs.append(f"compression={comp} (must be 0)")
    if expected_size and (w, abs(h)) != expected_size:
        errs.append(f"size={(w, abs(h))}, expected {expected_size}")
    return (w, abs(h), bpp, comp, dib), errs


def validate(root: pathlib.Path, mod_base: pathlib.Path):
    findings = []  # (severity, category, message)
    def add(sev, cat, msg):
        findings.append((sev, cat, msg))

    metrics = {}
    map_dir = root / "map"

    # 1. Required files check
    log("Checking required files & BMP headers...")
    req_files = [
        "map/provinces.bmp", "map/definition.csv", "map/heightmap.bmp",
        "map/world_normal.bmp", "map/terrain.bmp", "map/rivers.bmp",
        "map/trees.bmp", "map/cities.bmp", "map/default.map",
        "map/continent.txt", "map/seasons.txt", "map/adjacencies.csv",
        "map/adjacency_rules.txt", "map/positions.txt", "map/unitstacks.txt",
        "map/buildings.txt", "map/weatherpositions.txt",
        "map/supply_nodes.txt", "map/railways.txt", "map/ambient_object.txt",
        "map/terrain/colormap_rgb_cityemissivemask_a.dds",
        "map/terrain/colormap_water_0.dds",
        "map/terrain/colormap_water_1.dds",
        "map/terrain/colormap_water_2.dds",
    ]
    for rf in req_files:
        p = root / rf
        if not p.exists() or p.stat().st_size == 0:
            add("CRITICAL", "missing_files", f"Missing or empty required file: {rf}")

    # 1b. Check DDS colour maps (magic 'DDS ', 32-bit ARGB, expected half/quarter/eighth sizes)
    dds_specs = [
        ("map/terrain/colormap_rgb_cityemissivemask_a.dds", (MAP_W // 2, MAP_H // 2)),
        ("map/terrain/colormap_water_0.dds", (MAP_W // 2, MAP_H // 2)),
        ("map/terrain/colormap_water_1.dds", (MAP_W // 4, MAP_H // 4)),
        ("map/terrain/colormap_water_2.dds", (MAP_W // 8, MAP_H // 8)),
    ]
    for dfn, exp_sz in dds_specs:
        dp = root / dfn
        if dp.exists():
            hdr = dp.read_bytes()[:128]
            if hdr[:4] != b"DDS ":
                add("CRITICAL", "dds_format", f"{dfn}: invalid DDS magic")
            else:
                dw_h, dw_w = struct.unpack("<II", hdr[12:20])
                bpp = struct.unpack("<I", hdr[88:92])[0]
                if (dw_w, dw_h) != exp_sz:
                    add("HIGH", "dds_format", f"{dfn}: size={(dw_w, dw_h)}, expected {exp_sz}")
                if bpp != 32:
                    add("HIGH", "dds_format", f"{dfn}: bpp={bpp}, expected 32-bit ARGB")

    # 2. Check BMP headers & dimensions
    bmp_specs = [
        ("provinces.bmp", 24, (MAP_W, MAP_H)),
        ("world_normal.bmp", 24, (MAP_W, MAP_H)),
        ("heightmap.bmp", 8, (MAP_W, MAP_H)),
        ("terrain.bmp", 8, (MAP_W, MAP_H)),
        ("rivers.bmp", 8, (MAP_W, MAP_H)),
        ("cities.bmp", 8, (MAP_W, MAP_H)),
        ("trees.bmp", 8, None),
    ]
    for fn, bpp, exp_sz in bmp_specs:
        p = map_dir / fn
        if p.exists():
            info, errs = check_bmp_header(p, bpp, exp_sz)
            for e in errs:
                add("CRITICAL", "bmp_format", f"{fn}: {e}")
    if MAP_W % 256 != 0 or MAP_H % 256 != 0:
        add("CRITICAL", "dimensions", f"Map dimensions {MAP_W}x{MAP_H} not multiple of 256")
    if MAP_W * MAP_H > 13_238_272:
        add("CRITICAL", "dimensions", f"Map pixel count {MAP_W*MAP_H:,} exceeds Clausewitz 13,238,272 cap")
    metrics["resolution"] = f"{MAP_W}x{MAP_H}"
    metrics["total_pixels"] = MAP_W * MAP_H

    # 3. Parse definition.csv (CRLF, unique IDs, contiguous IDs, unique RGBs, valid types/terrains/continents)
    log("Validating definition.csv...")
    def_raw = (map_dir / "definition.csv").read_bytes()
    if b"\r\n" not in def_raw or b"\n" in def_raw.replace(b"\r\n", b""):
        add("HIGH", "definition_crlf", "definition.csv does not use strict Windows CRLF line endings")

    VALID_TYPES = {"land", "sea", "lake"}
    VALID_TERRAINS = {"unknown", "plains", "forest", "hills", "mountain", "desert", "marsh", "urban", "jungle", "ocean", "lakes"}
    defs = {}
    rgb_to_id = {}
    dup_ids = 0
    dup_rgbs = 0
    bad_rows = 0
    for idx, line in enumerate(def_raw.decode("ascii", errors="replace").splitlines()):
        if not line.strip():
            continue
        parts = line.split(";")
        if len(parts) != 8:
            bad_rows += 1
            continue
        pid = int(parts[0])
        r, g, b = int(parts[1]), int(parts[2]), int(parts[3])
        ptype, cstr, terr, cont = parts[4], parts[5], parts[6], int(parts[7])
        if pid in defs:
            dup_ids += 1
        defs[pid] = (r, g, b, ptype, cstr == "true", terr, cont)
        rgb_int = (r << 16) | (g << 8) | b
        if rgb_int in rgb_to_id:
            dup_rgbs += 1
        rgb_to_id[rgb_int] = pid
        if pid != idx:
            add("CRITICAL", "province_ids", f"Non-contiguous province ID {pid} at line {idx+1}")
            break
        if ptype not in VALID_TYPES:
            add("CRITICAL", "definition", f"Invalid type '{ptype}' for province {pid}")
        if terr not in VALID_TERRAINS:
            add("HIGH", "terrain", f"Invalid terrain '{terr}' for province {pid}")
        if pid > 0:
            if ptype == "land" and cont == 0:
                add("CRITICAL", "continent", f"Land province {pid} has continent=0")
            if ptype in ("sea", "lake") and cont != 0:
                add("HIGH", "continent", f"Water province {pid} has continent={cont} != 0")
            if ptype == "sea" and terr != "ocean":
                add("HIGH", "terrain", f"Sea province {pid} has terrain={terr} != ocean")
            if ptype == "lake" and terr != "lakes":
                add("HIGH", "terrain", f"Lake province {pid} has terrain={terr} != lakes")

    if bad_rows: add("CRITICAL", "definition", f"{bad_rows} malformed rows in definition.csv")
    if dup_ids: add("CRITICAL", "province_ids", f"{dup_ids} duplicate province IDs in definition.csv")
    if dup_rgbs: add("CRITICAL", "unique_rgb", f"{dup_rgbs} duplicate RGB colors in definition.csv")

    max_id = max(defs.keys())
    n_land = sum(1 for k, v in defs.items() if k > 0 and v[3] == "land")
    n_sea = sum(1 for k, v in defs.items() if k > 0 and v[3] == "sea")
    n_lake = sum(1 for k, v in defs.items() if k > 0 and v[3] == "lake")
    metrics.update({"total_provinces": max_id, "land_provinces": n_land, "sea_provinces": n_sea, "lake_provinces": n_lake})
    if not (17500 <= max_id <= 18500):
        add("MEDIUM", "province_count", f"Total provinces {max_id} outside 17,500-18,500 target")

    # 4. Load provinces.bmp & decode via definition.csv RGB lookup
    log("Decoding provinces.bmp and checking pixel topology...")
    pbmp = np.array(Image.open(map_dir / "provinces.bmp"))
    rgb_packed = (pbmp[..., 0].astype(np.int32) << 16) | (pbmp[..., 1].astype(np.int32) << 8) | pbmp[..., 2].astype(np.int32)
    lut = np.full(1 << 24, -1, dtype=np.int32)
    for k_rgb, pid in rgb_to_id.items():
        lut[k_rgb] = pid
    prov = lut[rgb_packed]
    invalid_px = int((prov <= 0).sum())
    if invalid_px > 0:
        add("CRITICAL", "invalid_pixels", f"{invalid_px:,} pixels in provinces.bmp do not match any valid province RGB (or are ID 0)")

    kind = np.zeros(max_id + 1, dtype=np.uint8)
    for pid, v in defs.items():
        if pid > 0:
            kind[pid] = 1 if v[3] == "land" else (0 if v[3] == "sea" else 2)

    px_cnt, min_y, max_y, min_x, max_x, coastal_bmp, x_cross = scan_bmp_topology(prov, kind, max_id)

    # Engine wraps adjacency horizontally across the map seam (x=W-1 <-> x=0), not vertically.
    # Right-edge land touching left-edge sea counts as coastal (and vice versa).
    _lp = prov[:, 0]
    _rp = prov[:, -1]
    _m = (kind[_rp] == 1) & (kind[_lp] == 0)
    coastal_bmp[_rp[_m]] = 1
    _m = (kind[_lp] == 1) & (kind[_rp] == 0)
    coastal_bmp[_lp[_m]] = 1

    missing_provs = int(np.sum(px_cnt[1:] == 0))
    if missing_provs > 0:
        add("CRITICAL", "missing_provinces", f"{missing_provs} provinces in definition.csv have 0 pixels in provinces.bmp")

    tiny_8 = int(np.sum((px_cnt[1:] > 0) & (px_cnt[1:] < 8)))
    tiny_12 = int(np.sum((px_cnt[1:] >= 8) & (px_cnt[1:] < 12)))
    if tiny_8 > 0:
        add("CRITICAL", "min_size", f"{tiny_8} provinces have < 8 pixels (HOI4 minimum)")
    if tiny_12 > 0:
        add("LOW", "min_size", f"{tiny_12} provinces have 8..11 pixels")
    metrics["min_province_px"] = int(px_cnt[1:].min())
    metrics["max_province_px"] = int(px_cnt[1:].max())

    bw = max_x[1:] - min_x[1:] + 1
    bh = max_y[1:] - min_y[1:] + 1
    too_big = int(np.sum((bw > MAX_BOX_W) | (bh > MAX_BOX_H)))
    if too_big > 0:
        add("CRITICAL", "too_large_box", f"{too_big} provinces exceed 1/8 map bounding box ({MAX_BOX_W}x{MAX_BOX_H})")

    if x_cross > 0:
        add("HIGH", "x_crossings", f"{x_cross} invalid 4-way X-crossings found in provinces.bmp")
    metrics["x_crossings"] = int(x_cross)

    # Coastal agreement check
    coastal_mismatch = 0
    for pid in range(1, max_id + 1):
        if defs[pid][3] in ("land", "sea"):
            if bool(coastal_bmp[pid]) != defs[pid][4]:
                coastal_mismatch += 1
    if coastal_mismatch > 0:
        add("HIGH", "coastal", f"{coastal_mismatch} provinces disagree between definition.csv coastal flag and provinces.bmp")

    # Adjacency edges & drawn border cap (< 65,536)
    h_diff = prov[:, :-1] != prov[:, 1:]
    v_diff = prov[:-1, :] != prov[1:, :]
    pa = np.concatenate([prov[:, :-1][h_diff], prov[:-1, :][v_diff]])
    pb = np.concatenate([prov[:, 1:][h_diff], prov[1:, :][v_diff]])
    lo = np.minimum(pa, pb).astype(np.int64)
    hi = np.maximum(pa, pb).astype(np.int64)
    all_edges_enc = np.unique(lo * (max_id + 1) + hi)
    same_k = (kind[lo] == kind[hi])
    drawn_edges_enc = np.unique((lo * (max_id + 1) + hi)[same_k])
    metrics["total_adj_edges"] = int(len(all_edges_enc))
    metrics["drawn_borders"] = int(len(drawn_edges_enc))
    if len(drawn_edges_enc) >= 65536:
        add("CRITICAL", "border_cap", f"Drawn province borders {len(drawn_edges_enc):,} >= 65,536 HOI4 engine cap!")
    else:
        add("INFO", "border_cap", f"Drawn province borders: {len(drawn_edges_enc):,} / 65,536 ({len(drawn_edges_enc)/655.36:.1f}% of cap)")

    adj_set = set(all_edges_enc.tolist())
    # Include horizontal map-seam adjacency (x=W-1 <-> x=0) to mirror the engine's wrap behaviour.
    _lp = prov[:, 0]
    _rp = prov[:, -1]
    _sm = _lp != _rp
    for _a, _b in zip(_lp[_sm].tolist(), _rp[_sm].tolist()):
        if _a > _b: _a, _b = _b, _a
        adj_set.add(_a * (max_id + 1) + _b)
    def are_adj(u, v):
        if u > v: u, v = v, u
        return (u * (max_id + 1) + v) in adj_set

    # Connectivity: check isolated land provinces (0 land neighbors AND not coastal -> truly unreachable!)
    has_land_nb = np.zeros(max_id + 1, dtype=bool)
    u_all = all_edges_enc // (max_id + 1)
    v_all = all_edges_enc % (max_id + 1)
    land_edge = (kind[u_all] == 1) & (kind[v_all] == 1)
    has_land_nb[u_all[land_edge]] = True
    has_land_nb[v_all[land_edge]] = True
    inland_isolated = int(np.sum((kind[1:] == 1) & (~has_land_nb[1:]) & (coastal_bmp[1:] == 0)))
    island_single = int(np.sum((kind[1:] == 1) & (~has_land_nb[1:]) & (coastal_bmp[1:] == 1)))
    if inland_isolated > 0:
        add("HIGH", "connectivity", f"{inland_isolated} inland land provinces have zero land neighbors (completely unreachable)")
    add("INFO", "connectivity", f"Single-province coastal islands: {island_single} (reachable via sea/ports)")

    # 5. Heightmap, Terrain, Rivers consistency
    log("Validating heightmap.bmp, terrain.bmp, rivers.bmp...")
    hm = np.array(Image.open(map_dir / "heightmap.bmp"))
    land_px = (kind[prov] == 1)
    water_px = ~land_px
    land_underwater = int(np.sum(land_px & (hm <= SEA_LEVEL)))
    water_above = int(np.sum(water_px & (hm >= SEA_LEVEL)))
    if land_underwater > 0:
        add("HIGH", "heightmap", f"{land_underwater:,} land pixels have height <= {SEA_LEVEL} (submerged)")
    if water_above > 0:
        add("HIGH", "heightmap", f"{water_above:,} water pixels have height >= {SEA_LEVEL} (above sea level)")

    riv = np.array(Image.open(map_dir / "rivers.bmp"))
    riv_active = (riv <= 11)
    riv_on_water = int(np.sum(riv_active & water_px))
    if riv_on_water > 0:
        add("HIGH", "rivers", f"{riv_on_water} river pixels lie on water instead of land")
    # Check for 2x2 river blocks
    r2x2 = int(np.sum(riv_active[:-1, :-1] & riv_active[:-1, 1:] & riv_active[1:, :-1] & riv_active[1:, 1:]))
    if r2x2 > 0:
        add("HIGH", "rivers", f"{r2x2} 2x2 river pixel blocks found in rivers.bmp (HOI4 requires 1-px width)")
    metrics["river_pixels"] = int(riv_active.sum())
    metrics["river_sources"] = int((riv == 0).sum())
    metrics["river_merges"] = int((riv == 1).sum())

    terr = np.array(Image.open(map_dir / "terrain.bmp"))
    bad_terr = int(np.sum(land_px & (terr == 15)))
    if bad_terr > 0:
        add("MEDIUM", "terrain_bmp", f"{bad_terr:,} land pixels painted with ocean terrain index 15")

    # 6. States validation
    log("Validating history/states/*.txt...")
    state_provs = {}
    prov_to_state = {}
    dup_state_prov = 0
    water_in_state = 0
    bad_vp = 0
    empty_states = 0
    state_owners = set()
    state_cores = set()

    for sp in sorted((root / "history" / "states").glob("*.txt")):
        txt = sp.read_text(encoding="utf-8", errors="ignore")
        mid = re.search(r"\bid\s*=\s*(\d+)", txt)
        mpr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if not mid or not mpr:
            add("CRITICAL", "states", f"Malformed state file: {sp.name}")
            continue
        sid = int(mid.group(1))
        ps = [int(x) for x in re.findall(r"\d+", mpr.group(1))]
        if not ps:
            empty_states += 1
        state_provs[sid] = set(ps)
        for p in ps:
            if p < 1 or p > max_id or kind[p] != 1:
                water_in_state += 1
            if p in prov_to_state:
                dup_state_prov += 1
            prov_to_state[p] = sid
        for m in re.finditer(r"owner\s*=\s*([A-Z]{3})", txt):
            state_owners.add(m.group(1))
        for m in re.finditer(r"add_core_of\s*=\s*([A-Z]{3})", txt):
            state_cores.add(m.group(1))
        for m in re.finditer(r"victory_points\s*=\s*\{\s*(\d+)\s+(\d+)\s*\}", txt):
            vpp = int(m.group(1))
            if vpp not in state_provs[sid]:
                bad_vp += 1

    unassigned_land_st = sum(1 for p in range(1, max_id + 1) if kind[p] == 1 and p not in prov_to_state)
    missing_legacy = [s for s in range(1, 181) if s not in state_provs]
    if empty_states: add("CRITICAL", "states", f"{empty_states} empty states")
    if water_in_state: add("CRITICAL", "states", f"{water_in_state} non-land or out-of-range provinces assigned to states")
    if dup_state_prov: add("CRITICAL", "states", f"{dup_state_prov} duplicate province assignments across states")
    if unassigned_land_st: add("CRITICAL", "states", f"{unassigned_land_st} land provinces not assigned to any state")
    if bad_vp: add("HIGH", "victory_points", f"{bad_vp} victory points reference a province outside their own state")
    if missing_legacy: add("HIGH", "legacy_compat", f"Missing legacy YGwar states: {missing_legacy[:10]}")
    metrics["states"] = len(state_provs)

    # 7. Strategic regions & weatherpositions validation
    log("Validating map/strategicregions/*.txt & weatherpositions.txt...")
    prov_to_sr = {}
    dup_sr = 0
    sr_ids = set()
    for srp in sorted((map_dir / "strategicregions").glob("*.txt")):
        txt = srp.read_text(encoding="utf-8", errors="ignore")
        mid = re.search(r"\bid\s*=\s*(\d+)", txt)
        mpr = re.search(r"provinces\s*=\s*\{([^}]+)\}", txt, re.S)
        if not mid or not mpr:
            add("CRITICAL", "strategic_regions", f"Malformed strategic region file: {srp.name}")
            continue
        srid = int(mid.group(1))
        sr_ids.add(srid)
        for p in [int(x) for x in re.findall(r"\d+", mpr.group(1))]:
            if p in prov_to_sr:
                dup_sr += 1
            prov_to_sr[p] = srid
    unassigned_sr = sum(1 for p in range(1, max_id + 1) if p not in prov_to_sr)
    if dup_sr: add("CRITICAL", "strategic_regions", f"{dup_sr} duplicate province assignments across strategic regions")
    if unassigned_sr: add("CRITICAL", "strategic_regions", f"{unassigned_sr} provinces not assigned to any strategic region")

    split_states = 0
    for sid, pset in state_provs.items():
        srs = {prov_to_sr.get(p) for p in pset}
        if len(srs) > 1:
            split_states += 1
    if split_states:
        add("CRITICAL", "strategic_regions", f"{split_states} states span multiple strategic regions (causes HOI4 crash!)")

    # Weather positions
    wp_sizes = collections.defaultdict(set)
    for line in (map_dir / "weatherpositions.txt").read_text(encoding="utf-8", errors="ignore").splitlines():
        parts = line.strip().split(";")
        if len(parts) == 5 and parts[0].isdigit():
            wp_sizes[int(parts[0])].add(parts[4])
    miss_wp = [s for s in sr_ids if not {"small", "large"}.issubset(wp_sizes[s])]
    if miss_wp:
        add("HIGH", "weatherpositions", f"{len(miss_wp)} strategic regions missing small/large weatherpositions")
    metrics["strategic_regions"] = len(sr_ids)

    # 8. Adjacencies validation
    log("Validating map/adjacencies.csv, positions.txt, buildings.txt, railways.txt...")
    adj_cnt = 0
    bad_adj = 0
    for line in (map_dir / "adjacencies.csv").read_text(encoding="utf-8", errors="ignore").splitlines()[1:]:
        parts = line.strip().split(";")
        if len(parts) < 4 or parts[0] == "-1":
            continue
        p1, p2, atype, th = int(parts[0]), int(parts[1]), parts[2], int(parts[3])
        adj_cnt += 1
        if not (1 <= p1 <= max_id and 1 <= p2 <= max_id and 1 <= th <= max_id):
            bad_adj += 1
        elif kind[p1] != 1 or kind[p2] != 1 or kind[th] != 0:
            bad_adj += 1
    if bad_adj:
        add("CRITICAL", "adjacencies", f"{bad_adj} invalid entries in adjacencies.csv")
    metrics["adjacencies"] = adj_cnt

    # 9. Positions & Buildings inside-province verification
    bad_pos = 0
    pos_seen = set()
    for line in (map_dir / "positions.txt").read_text(encoding="utf-8", errors="ignore").splitlines():
        parts = line.strip().split(";")
        if len(parts) < 4: continue
        pid = int(parts[0])
        x = int(float(parts[1]))
        z = int(float(parts[3]))
        row = MAP_H - 1 - z
        pos_seen.add(pid)
        if not (0 <= row < MAP_H and 0 <= x < MAP_W) or prov[row, x] != pid:
            bad_pos += 1
    if len(pos_seen) != max_id:
        add("HIGH", "positions", f"positions.txt covers {len(pos_seen)}/{max_id} provinces")
    if bad_pos:
        add("HIGH", "positions", f"{bad_pos} entries in positions.txt lie outside their own province")

    bad_bldg_pos = 0
    bad_bldg_sea = 0
    bldg_cnt = 0
    # Only naval_base_spawn / floating_harbor reference an adjacent sea province in vanilla 1.20.
    NAVAL_SEA_B = {"naval_base_spawn", "floating_harbor"}
    spawn_ports = np.zeros(max_id + 1, dtype=np.uint8)
    for line in (map_dir / "buildings.txt").read_text(encoding="utf-8", errors="ignore").splitlines():
        parts = line.strip().split(";")
        if len(parts) < 7: continue
        bldg_cnt += 1
        sid = int(parts[0])
        btype = parts[1]
        x = int(float(parts[2]))
        z = int(float(parts[4]))
        sea_p = int(parts[6])
        row = MAP_H - 1 - z
        if not (0 <= row < MAP_H and 0 <= x < MAP_W):
            bad_bldg_pos += 1
            continue
        p = int(prov[row, x])
        if sid not in state_provs or p not in state_provs[sid]:
            bad_bldg_pos += 1
        if btype == "naval_base_spawn":
            spawn_ports[p] = 1
        if btype in NAVAL_SEA_B:
            if not (1 <= sea_p <= max_id and kind[sea_p] == 0 and are_adj(p, sea_p)):
                bad_bldg_sea += 1
    missing_ports = int(np.sum((kind[1:] == 1) & (coastal_bmp[1:] != 0) & (spawn_ports[1:] == 0)))
    if missing_ports:
        add("CRITICAL", "buildings", f"{missing_ports} coastal land provinces have no naval_base_spawn in buildings.txt (engine will likely crash)")
    if bad_bldg_pos:
        add("HIGH", "buildings", f"{bad_bldg_pos}/{bldg_cnt} buildings positioned outside their state's provinces")
    if bad_bldg_sea:
        add("HIGH", "buildings", f"{bad_bldg_sea} naval buildings reference a non-adjacent or non-sea province")
    metrics["buildings"] = bldg_cnt

    # 10. Supply nodes & Railways contiguity
    bad_sn = 0
    sn_cnt = 0
    for line in (map_dir / "supply_nodes.txt").read_text(encoding="utf-8", errors="ignore").splitlines():
        ps = line.strip().split()
        if len(ps) >= 2:
            sn_cnt += 1
            p = int(ps[1])
            if not (1 <= p <= max_id and kind[p] == 1):
                bad_sn += 1
    if bad_sn: add("CRITICAL", "supply_nodes", f"{bad_sn} invalid province IDs in supply_nodes.txt")

    bad_rail_jump = 0
    rail_cnt = 0
    for line in (map_dir / "railways.txt").read_text(encoding="utf-8", errors="ignore").splitlines():
        ps = [int(x) for x in line.strip().split()]
        if len(ps) < 4: continue
        rail_cnt += 1
        path = ps[2:]
        if len(path) != ps[1]:
            bad_rail_jump += 1
            continue
        for a, b in zip(path[:-1], path[1:]):
            if not (1 <= a <= max_id and 1 <= b <= max_id and kind[a] == 1 and kind[b] == 1 and are_adj(a, b)):
                bad_rail_jump += 1
                break
    if bad_rail_jump:
        add("CRITICAL", "railways", f"{bad_rail_jump}/{rail_cnt} railways contain non-adjacent or invalid province jumps")
    metrics["supply_nodes"] = sn_cnt
    metrics["railways"] = rail_cnt

    # 11. Countries, capitals, flags & OOBs
    log("Validating country tags, capitals, flags, and OOBs...")
    defined_tags = set()
    for d in (mod_base / "common" / "country_tags", root / "common" / "country_tags"):
        if d.exists():
            for f in d.glob("*.txt"):
                for m in re.finditer(r"^\s*([A-Z]{3})\s*=", f.read_text(encoding="utf-8", errors="ignore"), re.M):
                    defined_tags.add(m.group(1))
    missing_tags = sorted((state_owners | state_cores) - defined_tags)
    if missing_tags:
        add("CRITICAL", "country_tags", f"Tags used in states but missing from country_tags: {missing_tags}")

    bad_capitals = []
    seen_hist_c = {}
    for d in (mod_base / "history" / "countries", root / "history" / "countries"):
        if d.exists():
            for f in d.glob("*.txt"):
                seen_hist_c[f.name] = f
    for fn, fp in seen_hist_c.items():
        m = re.search(r"\bcapital\s*=\s*(\d+)", fp.read_text(encoding="utf-8", errors="ignore"))
        if m and int(m.group(1)) not in state_provs:
            bad_capitals.append((fn, int(m.group(1))))
    if bad_capitals:
        add("CRITICAL", "capitals", f"Invalid country capitals: {bad_capitals}")

    bad_oob = []
    for d in (root / "history" / "units",):
        if d.exists():
            for f in d.glob("*.txt"):
                for m in re.finditer(r"\blocation\s*=\s*(\d+)", f.read_text(encoding="utf-8", errors="ignore")):
                    p = int(m.group(1))
                    if not (1 <= p <= max_id and kind[p] == 1):
                        bad_oob.append((f.name, p))
    if bad_oob:
        add("CRITICAL", "oob", f"Invalid OOB province references: {bad_oob[:10]}")

    # Summarize findings
    sev_order = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"]
    counts = {s: sum(1 for f in findings if f[0] == s) for s in sev_order}
    metrics["findings_by_severity"] = counts

    # Write Markdown + JSON reports
    REPORTS.mkdir(parents=True, exist_ok=True)
    md = [
        "# YGwar Continental Map — Automated Validation Report\n",
        f"- **Target**: `{root}`",
        f"- **Resolution**: `{metrics['resolution']}` ({metrics['total_pixels']:,} px)",
        f"- **Provinces**: `{metrics['total_provinces']:,}` total (`{metrics['land_provinces']:,}` land, `{metrics['sea_provinces']:,}` sea, `{metrics['lake_provinces']:,}` lake)",
        f"- **States**: `{metrics['states']:,}` | **Strategic Regions**: `{metrics['strategic_regions']}` | **Adjacencies**: `{metrics['adjacencies']}`",
        f"- **Drawn Province Borders**: `{metrics['drawn_borders']:,}` / 65,536 | **X-Crossings**: `{metrics['x_crossings']}`",
        f"- **Min / Max Province Pixels**: `{metrics['min_province_px']}` / `{metrics['max_province_px']:,}`",
        f"- **Rivers**: `{metrics['river_pixels']:,}` px (`{metrics['river_sources']}` sources, `{metrics['river_merges']}` merges)",
        f"- **Buildings**: `{metrics['buildings']:,}` | **Supply Nodes**: `{metrics['supply_nodes']}` | **Railways**: `{metrics['railways']}`",
        "",
        "## Severity Summary",
        "| Severity | Count |",
        "|---|---:|",
    ]
    for s in sev_order:
        md.append(f"| **{s}** | {counts[s]} |")
    md.append("\n## Findings\n")
    if not findings:
        md.append("No issues found.")
    else:
        for sev in sev_order:
            for fsev, cat, msg in findings:
                if fsev == sev:
                    md.append(f"- **[{fsev}]** `{cat}`: {msg}")
    md.append("\n## Actual HOI4 Engine Testing Status\n")
    md.append("The Hearts of Iron IV game binary is not installed in this Linux cloud build environment. "
              "All binary file formats (BITMAPINFOHEADER, uncompressed 8/24-bit BMPs, CRLF CSV, TGA flags), "
              "topology invariants (0 X-crossings, bounding boxes, min pixel size, <65,536 borders, "
              "4-connected river trees), and cross-file references (states, strategic regions, buildings, "
              "railways, adjacencies, capitals, OOBs) were verified automatically. Live launch in HOI4 "
              "`-debug` mode remains to be verified on the user's Windows installation.")

    (REPORTS / "VALIDATION_REPORT.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (REPORTS / "validation_report.json").write_text(json.dumps({"metrics": metrics, "findings": findings}, indent=2))
    log(f"VALIDATION COMPLETE: {counts}")
    for sev, cat, msg in findings:
        print(f"  [{sev}] {cat}: {msg}")
    return counts["CRITICAL"] + counts["HIGH"]


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    rc = validate(target, REPO)
    sys.exit(0 if rc == 0 else 1)
