#!/usr/bin/env python3
"""Generate Clausewitz-Engine-native 32-bit ARGB (8.8.8.8, uncompressed, no mipmaps)
DDS colour maps for map/terrain/:
  - colormap_rgb_cityemissivemask_a.dds  (1920x1664, half map size)
      RGB = natural satellite-inspired continental land colouring (ESA CCI 1992 + SRTM)
      A   = authentic night-time city lights emissive mask (WorldPop + NE urban + GeoNames)
  - colormap_water_0.dds                 (1920x1664, half map size)
  - colormap_water_1.dds                 (960x832,  quarter map size)
  - colormap_water_2.dds                 (480x416,  eighth map size)
      Calibrated to vanilla HOI4 water shader shelf/deep/lake tints using real bathymetry.
"""
import json, struct, time
import numpy as np
from PIL import Image
from scipy import ndimage

from config import PROC, OUT, REPO, PREVIEW, MAP_W, MAP_H

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


def write_dds_argb32(path, rgba: np.ndarray):
    """Write standard DirectDraw Surface (DDS) uncompressed 8.8.8.8 ARGB (BGRA bytes), no mipmaps.

    Exact format documented by the Hearts of Iron IV Map Modding Wiki for
    map/terrain/colormap_rgb_cityemissivemask_a.dds and colormap_water_*.dds.
    """
    assert rgba.ndim == 3 and rgba.shape[2] == 4 and rgba.dtype == np.uint8
    H, W, _ = rgba.shape
    pitch = W * 4

    # DDS_HEADER flags: CAPS | HEIGHT | WIDTH | PIXELFORMAT | PITCH
    DDS_HEADER_FLAGS = 0x1 | 0x2 | 0x4 | 0x1000 | 0x8
    # DDS_PIXELFORMAT flags: ALPHAPIXELS | RGB
    DDPF_FLAGS = 0x1 | 0x40
    # DDSCAPS_TEXTURE
    DDSCAPS_TEXTURE = 0x1000

    # 128-byte DDS header: 4-byte magic 'DDS ' + 124-byte DDS_HEADER
    header = struct.pack(
        "<4s7I11I8I5I",
        b"DDS ",
        124,                 # dwSize
        DDS_HEADER_FLAGS,    # dwFlags
        H,                   # dwHeight
        W,                   # dwWidth
        pitch,               # dwPitchOrLinearSize
        0,                   # dwDepth
        0,                   # dwMipMapCount (0 = no mipmaps per HOI4 colormap spec)
        *(0,) * 11,          # dwReserved1[11]
        32,                  # ddspf.dwSize
        DDPF_FLAGS,          # ddspf.dwFlags
        0,                   # ddspf.dwFourCC (uncompressed)
        32,                  # ddspf.dwRGBBitCount
        0x00FF0000,          # ddspf.dwRBitMask
        0x0000FF00,          # ddspf.dwGBitMask
        0x000000FF,          # ddspf.dwBBitMask
        0xFF000000,          # ddspf.dwABitMask
        DDSCAPS_TEXTURE,     # dwCaps
        0, 0, 0, 0,          # dwCaps2, dwCaps3, dwCaps4, dwReserved2
    )
    assert len(header) == 128

    # Convert RGBA -> BGRA (little-endian 0xAARRGGBB = [B, G, R, A])
    bgra = np.empty_like(rgba)
    bgra[..., 0] = rgba[..., 2]
    bgra[..., 1] = rgba[..., 1]
    bgra[..., 2] = rgba[..., 0]
    bgra[..., 3] = rgba[..., 3]

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        f.write(header)
        f.write(np.ascontiguousarray(bgra).tobytes())


def make_organic_noise(h, w, rng, sigmas=(4.0, 14.0, 40.0), weights=(0.25, 0.40, 0.35)):
    acc = np.zeros((h, w), dtype=np.float32)
    for sig, wt in zip(sigmas, weights):
        n = rng.standard_normal((max(8, int(h / sig)), max(8, int(w / sig)))).astype(np.float32)
        up = ndimage.zoom(n, (h / n.shape[0], w / n.shape[1]), order=1)[:h, :w]
        acc += wt * up
    acc = (acc - acc.mean()) / (acc.std() + 1e-6)
    return np.clip(acc, -2.5, 2.5)


def main():
    rng = np.random.default_rng(199005)
    log("Loading processed GIS layers for DDS colormaps...")
    lm = np.load(PROC / "land_mask.npy")
    elev = np.load(PROC / "elev_m.npy")
    lc = np.load(PROC / "landcover.npy")
    terr = np.load(PROC / "terrain_idx.npy")
    pop = np.load(PROC / "pop_density.npy")
    urb = np.load(PROC / "urban_mask.npy")
    hm = np.load(PROC / "heightmap_u8.npy")

    # Target half-resolution grid (1920x1664)
    H2, W2 = MAP_H // 2, MAP_W // 2

    # Downsample cleanly (2x2 block averages for continuous fields, 2x stride/mode for masks)
    lm2 = lm[::2, ::2]
    lc2 = lc[::2, ::2]
    terr2 = terr[::2, ::2]
    elev2 = elev.reshape(H2, 2, W2, 2).mean(axis=(1, 3)).astype(np.float32)
    pop2 = pop.reshape(H2, 2, W2, 2).max(axis=(1, 3)).astype(np.float32)
    urb2 = (urb.reshape(H2, 2, W2, 2).max(axis=(1, 3)) > 0)
    hm2 = hm.reshape(H2, 2, W2, 2).mean(axis=(1, 3)).astype(np.float32)

    land2 = (lm2 == 1)
    sea2 = (lm2 == 0)
    lake2 = (lm2 == 2)

    # Fill any ESA CCI nodata pixels on land (e.g. far-NE corner >90E) from nearest valid landcover pixel
    lc_miss = land2 & (lc2 == 0)
    if lc_miss.any():
        _, (ly, lx) = ndimage.distance_transform_edt(~(land2 & (lc2 > 0)), return_indices=True)
        lc2 = lc2.copy()
        terr2 = terr2.copy()
        lc2[lc_miss] = lc2[ly[lc_miss], lx[lc_miss]]
        terr2[lc_miss] = terr2[ly[lc_miss], lx[lc_miss]]

    # -----------------------------------------------------------------------
    # 1. Land Colormap RGB + City Lights Emissive Alpha (1920x1664)
    # -----------------------------------------------------------------------
    log("1/3 Synthesizing natural continental land colormap + night city lights...")
    noise = make_organic_noise(H2, W2, rng)

    # Natural, muted Paradox-style satellite base palette (avoids over-saturation when multiplied by atlas0)
    rgb = np.zeros((H2, W2, 3), dtype=np.float32)

    # Base plains / farmland (temperate olive-green)
    rgb[..., 0] = 112.0
    rgb[..., 1] = 128.0
    rgb[..., 2] = 84.0

    # Cropland / mosaic (warm agricultural green-ochre)
    is_crop = (lc2 == 10) | (lc2 == 11) | (lc2 == 12) | (lc2 == 20) | (lc2 == 30)
    rgb[is_crop] = (122.0, 134.0, 86.0)

    # Grassland / Mediterranean scrub (CCI 110, 120, 130, 150)
    is_grass = (lc2 == 110) | (lc2 == 120) | (lc2 == 130) | (lc2 == 150) | (lc2 == 152) | (lc2 == 153)
    rgb[is_grass] = (144.0, 138.0, 96.0)

    # Sparse / deciduous forest
    is_sp_for = (terr2 == 4)
    rgb[is_sp_for] = (86.0, 110.0, 68.0)

    # Dense temperate & boreal forest (Scandinavia, Carpathians, Bosnia, Russia)
    is_dn_for = (terr2 == 1)
    rgb[is_dn_for] = (64.0, 88.0, 56.0)

    # Marsh / wetlands (Pripyat, Danube delta, northern taiga bogs)
    is_marsh = (terr2 == 9)
    rgb[is_marsh] = (82.0, 102.0, 82.0)

    # Hills (warm upland earth/olive-brown)
    is_hills = (terr2 == 2)
    rgb[is_hills] = (132.0, 122.0, 92.0)

    # Mountains (rocky brown-grey: Alps, Dinaric Alps, Pyrenees, Carpathians, Caucasus, Zagros, Atlas)
    is_mtn = (terr2 == 6)
    rgb[is_mtn] = (122.0, 110.0, 96.0)

    # Desert: Sahara sand & Arabian sand (warm pale sandstone/ochre)
    is_sand = (terr2 == 3) | (terr2 == 7)
    rgb[is_sand] = (188.0, 166.0, 126.0)

    # Rocky desert / hamada (Sahara plateaus, Iranian plateau, Syrian desert)
    is_rock_des = (terr2 == 8)
    rgb[is_rock_des] = (162.0, 142.0, 108.0)

    # High alpine / permanent ice & snow (Greenland ice sheet, High Alps, Caucasus, Elbrus, Svalbard)
    is_snow = (terr2 == 16) | (lc2 == 220)
    rgb[is_snow] = (208.0, 214.0, 218.0)

    # Subtle urban masonry tint on dense urban footprints
    is_urb = (terr2 == 13)
    rgb[is_urb] = (124.0, 118.0, 110.0)

    # Smooth biome boundaries slightly so transitions look satellite-natural (no harsh pixel steps!)
    # Bleed land colors into water edge BEFORE blurring so coastline never gets dark sea halo!
    _, (iy, ix) = ndimage.distance_transform_edt(~land2, return_indices=True)
    for ch in range(3):
        bleed = np.where(land2, rgb[..., ch], rgb[iy, ix, ch])
        sm = ndimage.gaussian_filter(bleed, sigma=1.6)
        # Subtle altitude brightening on ridges + low-frequency natural biome variation
        alt_mod = np.clip((elev2 - 600.0) / 3800.0, 0.0, 0.25) * 28.0
        rgb[..., ch] = sm + noise * 7.5 + np.where(land2, alt_mod, 0.0)

    # Soft hillshade baked lightly (15% depth) for subtle macro-relief readability at high zoom-out
    gy, gx = np.gradient(ndimage.gaussian_filter(hm2, sigma=1.0))
    macro_shade = np.clip(1.0 + (-gx * 0.035 - gy * 0.035), 0.86, 1.14)
    rgb *= macro_shade[..., None]
    rgb_u8 = np.clip(np.round(rgb), 12, 240).astype(np.uint8)

    # Alpha channel: authentic night-time city lights emissive mask!
    # Combine WorldPop density + NE urban footprints + GeoNames major cities
    # In HOI4: 0 = completely dark at night, 255 = bright golden city glow
    pop_glow = np.clip(np.log1p(np.maximum(0.0, pop2 - 45.0) / 35.0) * 52.0, 0.0, 235.0)
    urb_glow = np.where(urb2, 165.0, 0.0)
    alpha_f = np.maximum(pop_glow, urb_glow)
    # Add crisp pinpoints for GeoNames cities (pop >= 25,000) so Balkans & continental cities sparkle realistically!
    cities = json.loads((PROC / "cities_in_bounds.json").read_text())
    for c in cities:
        r_full, c_full, cpop = c[2], c[3], c[4]
        if cpop < 25000:
            continue
        r2, c2 = r_full // 2, c_full // 2
        if 0 <= r2 < H2 and 0 <= c2 < W2 and land2[r2, c2]:
            val = min(255.0, 125.0 + 28.0 * np.log10(cpop / 20000.0))
            if val > alpha_f[r2, c2]:
                alpha_f[r2, c2] = val
    # Soft bloom around cities (1-px gaussian) strictly clipped to land
    alpha_bloom = ndimage.gaussian_filter(alpha_f, sigma=0.9)
    alpha_final = np.where(land2, np.maximum(alpha_f * 0.85, alpha_bloom), 0.0)
    # Suppress tiny low-level rural noise below threshold 18 so countryside stays cleanly dark at night
    alpha_final = np.where(alpha_final >= 18.0, alpha_final, 0.0)
    alpha_u8 = np.clip(np.round(alpha_final), 0, 255).astype(np.uint8)

    land_rgba = np.dstack([rgb_u8, alpha_u8])

    # -----------------------------------------------------------------------
    # 2. Water Colormaps (colormap_water_0 / _1 / _2.dds)
    # -----------------------------------------------------------------------
    log("2/3 Synthesizing bathymetric water colormaps (half / quarter / eighth)...")
    # Distance from land in full-res pixels (at half-res, 1 px = 2 full-res px)
    dist_land_px = ndimage.distance_transform_edt(~land2).astype(np.float32) * 2.0
    # Combine distance-to-coast shelf gradient + real NE bathymetry depth (-elev2)
    depth_m = np.clip(-elev2, 0.0, 5000.0)
    # Normalized deepness t in [0, 1]: 0 = bright turquoise shelf, 1 = deep navy abyss
    t_dist = np.clip((dist_land_px - 4.0) / 150.0, 0.0, 1.0)
    t_bathy = np.clip(depth_m / 3600.0, 0.0, 1.0)
    t_sea = np.clip(0.55 * t_dist + 0.45 * t_bathy, 0.0, 1.0)

    # Calibrated to vanilla HOI4 colormap_water_0.dds means:
    #   shallow shelf (t=0): (83, 130, 175)
    #   mid-basin     (t=0.4): (56, 91, 126)
    #   deep abyss    (t=1.0): (34, 57, 78)
    wr = np.interp(t_sea, [0.0, 0.35, 1.0], [83.0, 56.0, 34.0])
    wg = np.interp(t_sea, [0.0, 0.35, 1.0], [130.0, 91.0, 57.0])
    wb = np.interp(t_sea, [0.0, 0.35, 1.0], [175.0, 126.0, 78.0])

    # Inland lakes: calibrated base-game lake tint (58, 102, 147) with lighter shore
    lake_shore = np.clip(dist_land_px / 12.0, 0.0, 1.0)
    wr = np.where(lake2, 76.0 - 18.0 * lake_shore, wr)
    wg = np.where(lake2, 122.0 - 20.0 * lake_shore, wg)
    wb = np.where(lake2, 166.0 - 19.0 * lake_shore, wb)

    # Subtle oceanic large-scale variation so deep seas never look flat
    w_noise = make_organic_noise(H2, W2, rng, sigmas=(10.0, 32.0), weights=(0.4, 0.6))
    wr = ndimage.gaussian_filter(wr, sigma=2.0) + w_noise * 3.5
    wg = ndimage.gaussian_filter(wg, sigma=2.0) + w_noise * 4.2
    wb = ndimage.gaussian_filter(wb, sigma=2.0) + w_noise * 5.0

    water_rgba = np.empty((H2, W2, 4), dtype=np.uint8)
    water_rgba[..., 0] = np.clip(np.round(wr), 15, 140).astype(np.uint8)
    water_rgba[..., 1] = np.clip(np.round(wg), 30, 185).astype(np.uint8)
    water_rgba[..., 2] = np.clip(np.round(wb), 48, 220).astype(np.uint8)
    water_rgba[..., 3] = 255

    # -----------------------------------------------------------------------
    # 3. Write all 4 DDS files to BOTH $OUT/map/terrain/ and $REPO/map/terrain/
    # -----------------------------------------------------------------------
    log("3/3 Writing uncompressed 32-bit ARGB DDS files & verifying with Pillow...")
    w0_im = Image.fromarray(water_rgba, mode="RGBA")
    w1_rgba = np.array(w0_im.resize((W2 // 2, H2 // 2), Image.Resampling.LANCZOS))
    w2_rgba = np.array(w0_im.resize((W2 // 4, H2 // 4), Image.Resampling.LANCZOS))

    targets = [
        ("colormap_rgb_cityemissivemask_a.dds", land_rgba),
        ("colormap_water_0.dds", water_rgba),
        ("colormap_water_1.dds", w1_rgba),
        ("colormap_water_2.dds", w2_rgba),
    ]
    for base_dir in (OUT / "map" / "terrain", REPO / "map" / "terrain"):
        base_dir.mkdir(parents=True, exist_ok=True)
        for fn, arr in targets:
            out_p = base_dir / fn
            write_dds_argb32(out_p, arr)

    # Verify every written DDS reads back cleanly via Pillow DDS decoder
    for fn, arr in targets:
        p = REPO / "map" / "terrain" / fn
        im = Image.open(p)
        im.load()
        assert im.size == (arr.shape[1], arr.shape[0]), f"Size mismatch in {fn}: {im.size}"
        log(f"  verified {fn:38s} {im.size[0]}x{im.size[1]} mode={im.mode} size={p.stat().st_size/1e6:.2f} MB")

    # Render visual verification previews (day + night city lights composite & water colormap)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    # Day colormap (masked cleanly with ocean for preview) + golden city lights preview
    day_prev = rgb_u8.copy()
    day_prev[~land2] = water_rgba[~land2, :3]
    Image.fromarray(day_prev, mode="RGB").save(PREVIEW / "12_colormap_day.png", optimize=True)

    # Night city lights preview (darkened earth + warm golden emissive glow)
    night = (day_prev.astype(np.float32) * 0.22)
    a_norm = alpha_u8.astype(np.float32) / 255.0
    night[..., 0] += a_norm * 255.0
    night[..., 1] += a_norm * 205.0
    night[..., 2] += a_norm * 95.0
    Image.fromarray(np.clip(night, 0, 255).astype(np.uint8), mode="RGB").save(
        PREVIEW / "13_colormap_night_lights.png", optimize=True
    )
    Image.fromarray(water_rgba[..., :3], mode="RGB").save(
        PREVIEW / "14_colormap_water.png", optimize=True
    )
    log(f"DDS COLORMAPS & PREVIEWS COMPLETE. City-light lit pixels: {int((alpha_u8 > 0).sum()):,}")


if __name__ == "__main__":
    main()
