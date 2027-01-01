#!/usr/bin/env python3
"""
Step 42: Generate Historically Accurate 1990s Balkan Flags (TGA 32-bit BGRA, 82x52 / 41x26 / 10x7).
- Covers all 10 Balkan tags previously missing custom 1990s flags:
  YUG (SFRY with gold-bordered red star), SER (Serbia 1990s tricolor + shield),
  CRO (Croatia with sahovnica), HRZ (Herzeg-Bosnia with crowned sahovnica & pleter),
  BOS (Republic of Bosnia and Herzegovina 1992 blue-shield lilies),
  SVN (Slovenia with Triglav coat of arms), MAC (Macedonia 1992 Vergina Sun),
  MNT (Montenegro 1990s tricolor), KOS (Kosovo blue/gold/6 stars), ALB (Albania double-headed eagle).
- Renders at 4x supersampling in pure Python and downsamples to crisp anti-aliased uncompressed 32-bit TGA
  matching existing mod flags (type=2, bpp=32, desc=0x08).
- Writes base <TAG>.tga plus all 4 ideology variants so HOI4 never falls back to 1936 vanilla or black flags.
Idempotent: safe to re-run.
"""
import math
import os
import struct

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLAGS_DIR = os.path.join(MOD_DIR, "gfx", "flags")

SIZES = [
    ("", 82, 52),
    ("medium", 41, 26),
    ("small", 10, 7),
]

IDEOLOGIES = ["", "_democratic", "_communism", "_neutrality", "_fascism"]


def point_in_star(x, y, cx, cy, r_outer, r_inner, points=5, rot=-math.pi / 2):
    dx, dy = x - cx, y - cy
    r = math.hypot(dx, dy)
    if r > r_outer:
        return False
    if r <= r_inner:
        return True
    ang = (math.atan2(dy, dx) - rot) % (2 * math.pi)
    sector = 2 * math.pi / points
    half = sector / 2.0
    a = ang % sector
    if a > half:
        a = sector - a
    # Line from (r_outer, 0) to (r_inner, half)
    x0, y0 = r_outer, 0.0
    x1, y1 = r_inner * math.cos(half), r_inner * math.sin(half)
    px, py = r * math.cos(a), r * math.sin(a)
    # Cross product test (origin is inside)
    return (x1 - x0) * (py - y0) - (y1 - y0) * (px - x0) >= 0.0


def point_in_shield(x, y, cx, cy, w, h):
    """Normalized heraldic shield centered at (cx, cy) with width w, height h."""
    nx = (x - cx) / (w * 0.5)
    ny = (y - cy) / (h * 0.5)
    if ny < -1.0 or ny > 1.0 or abs(nx) > 1.0:
        return False
    if ny <= 0.15:
        return True
    # Taper smoothly to point at ny = 1.0
    t = (ny - 0.15) / 0.85
    max_x = max(0.0, 1.0 - t * t * 0.95)
    return abs(nx) <= max_x


# ===== 10 HISTORICAL 1990s FLAG RENDERERS (u, v in [0, 1], returns (R, G, B)) =====

def flag_yug(u, v):
    # SFR Yugoslavia: Blue / White / Red + gold-bordered red 5-pointed star
    if point_in_star(u, v, 0.5, 0.5, 0.27, 0.105):
        if point_in_star(u, v, 0.5, 0.5, 0.215, 0.083):
            return (212, 24, 30)   # Crimson star
        return (245, 206, 40)      # Gold border
    if v < 1 / 3:
        return (0, 56, 147)        # Yugoslav blue
    elif v < 2 / 3:
        return (245, 245, 245)     # White
    return (206, 17, 38)           # Red


def flag_ser(u, v):
    # Serbia 1990s: Red / Blue / White + red heraldic shield with gold border & white cross
    if point_in_shield(u, v, 0.42, 0.50, 0.22, 0.38):
        if not point_in_shield(u, v, 0.42, 0.50, 0.19, 0.33):
            return (230, 185, 40)  # Gold shield border
        # White Serbian cross inside red shield
        if abs(u - 0.42) < 0.020 or abs(v - 0.50) < 0.032:
            return (245, 245, 245)
        return (198, 28, 40)
    if v < 1 / 3:
        return (198, 30, 44)
    elif v < 2 / 3:
        return (12, 64, 138)
    return (245, 245, 245)


def flag_cro(u, v):
    # Croatia 1990: Red / White / Blue + 5x5 red-white sahovnica + blue crown strip
    if point_in_shield(u, v, 0.50, 0.53, 0.21, 0.34):
        if not point_in_shield(u, v, 0.50, 0.53, 0.195, 0.315):
            return (200, 16, 46)
        gx = int((u - (0.50 - 0.105)) / (0.21 / 5.0))
        gy = int((v - (0.53 - 0.17)) / (0.34 / 5.0))
        return (215, 20, 38) if (gx + gy) % 2 == 0 else (248, 248, 248)
    # Crown above shield (5 small shields alternating blue/light blue)
    if 0.395 <= u <= 0.605 and 0.295 <= v <= 0.365:
        seg = int((u - 0.395) / (0.21 / 5.0))
        return (0, 145, 215) if seg % 2 == 0 else (20, 52, 135)
    if v < 1 / 3:
        return (220, 20, 36)
    elif v < 2 / 3:
        return (248, 248, 248)
    return (23, 23, 150)


def flag_hrz(u, v):
    # Croatian Republic of Herzeg-Bosnia (1991-1994): Red / White / Blue + gold-bordered sahovnica with gold pleter crest
    if point_in_shield(u, v, 0.50, 0.54, 0.23, 0.38):
        if not point_in_shield(u, v, 0.50, 0.54, 0.20, 0.335):
            return (235, 192, 42)  # Distinct golden border
        gx = int((u - (0.50 - 0.10)) / (0.20 / 5.0))
        gy = int((v - (0.54 - 0.168)) / (0.335 / 5.0))
        return (212, 20, 36) if (gx + gy) % 2 == 0 else (248, 248, 248)
    # Golden Croatian wattle (pleter) crest atop shield
    if 0.39 <= u <= 0.61 and 0.28 <= v <= 0.36:
        if 0.41 <= u <= 0.59 and 0.30 <= v <= 0.34:
            return (195, 28, 36) if int((u - 0.41) * 45) % 2 == 0 else (240, 200, 48)
        return (235, 192, 42)
    if v < 1 / 3:
        return (218, 22, 36)
    elif v < 2 / 3:
        return (248, 248, 248)
    return (16, 46, 138)


def flag_bos(u, v):
    # Republic of Bosnia and Herzegovina (1992-1998): White field, blue shield, white diagonal bend, 6 gold lilies
    if point_in_shield(u, v, 0.50, 0.50, 0.30, 0.54):
        if not point_in_shield(u, v, 0.50, 0.50, 0.275, 0.50):
            return (230, 190, 45)  # Gold edge
        # White diagonal bend from top-left to bottom-right
        diag = (u - 0.50) / 0.14 - (v - 0.50) / 0.25
        if abs(diag) < 0.28:
            return (248, 248, 248)
        # 6 golden fleurs-de-lis (3 upper-right, 3 lower-left)
        lilies = [
            (0.54, 0.33), (0.59, 0.41), (0.55, 0.47),
            (0.42, 0.53), (0.46, 0.60), (0.48, 0.68),
        ]
        for lx, ly in lilies:
            if math.hypot((u - lx) * 1.4, v - ly) < 0.036:
                return (242, 204, 42)
        return (12, 54, 152)       # Royal Bosnian blue
    return (248, 248, 248)


def flag_svn(u, v):
    # Slovenia 1991: White / Blue / Red + Triglav shield at upper hoist
    if point_in_shield(u, v, 0.26, 0.34, 0.15, 0.26):
        if not point_in_shield(u, v, 0.26, 0.34, 0.132, 0.23):
            return (218, 24, 34)
        # White Mount Triglav peaks in lower half of shield
        if v > 0.36:
            peak = 0.42 - 0.06 * math.exp(-((u - 0.26) / 0.025) ** 2) - 0.035 * math.exp(-((u - 0.22) / 0.02) ** 2) - 0.035 * math.exp(-((u - 0.30) / 0.02) ** 2)
            if v > peak and v < 0.43:
                return (248, 248, 248)
        # 3 gold Celje stars in upper half
        for sx, sy in ((0.235, 0.28), (0.285, 0.28), (0.26, 0.32)):
            if math.hypot(u - sx, v - sy) < 0.015:
                return (245, 210, 42)
        return (0, 82, 165)
    if v < 1 / 3:
        return (248, 248, 248)
    elif v < 2 / 3:
        return (0, 82, 165)
    return (218, 24, 34)


def flag_mac(u, v):
    # Macedonia 1992-1995 (Vergina Sun): Red field + golden 16-ray sun
    dx = (u - 0.50) * 1.58
    dy = v - 0.50
    r = math.hypot(dx, dy)
    if r < 0.135:
        return (248, 210, 32)
    if r < 0.42:
        ang = math.atan2(dy, dx)
        # 16 sharp golden rays (alternating long/medium)
        ray_idx = int(((ang + math.pi) / (2 * math.pi)) * 16.0)
        ray_center = -math.pi + (ray_idx + 0.5) * (2 * math.pi / 16.0)
        diff = abs(ang - ray_center)
        max_r = 0.41 if ray_idx % 2 == 0 else 0.33
        if r < max_r and diff < 0.085 * (1.0 - r / (max_r * 1.05)):
            return (248, 210, 32)
    return (210, 16, 36)


def flag_mnt(u, v):
    # Montenegro 1993-2004: Red / Plavetna (light sky blue) / White tricolor
    if v < 1 / 3:
        return (206, 22, 36)
    elif v < 2 / 3:
        return (66, 152, 220)      # Iconic Montenegrin plavetna light blue
    return (248, 248, 248)


def flag_kos(u, v):
    # Kosovo: Royal blue field, gold Kosovo diamond-map silhouette, 6 white stars in arc above
    # 6 white stars in an arc
    for i in range(6):
        ang = math.radians(-135 + i * 18)
        sx = 0.50 + 0.25 * math.cos(ang)
        sy = 0.46 + 0.28 * math.sin(ang)
        if point_in_star(u, v, sx, sy, 0.042, 0.017):
            return (248, 248, 248)
    # Stylized golden diamond silhouette of Kosovo
    kx = (u - 0.50) / 0.17
    ky = (v - 0.58) / 0.24
    if abs(kx) + abs(ky) <= 1.0:
        return (212, 168, 62)
    return (24, 68, 152)


def flag_alb(u, v):
    # Albania 1990s: Crimson field with black double-headed eagle
    dx = abs(u - 0.50)
    dy = v - 0.50
    # Body + tail
    in_eagle = False
    if dx < 0.055 and -0.14 <= dy <= 0.20:
        in_eagle = True
    # Spread wings (feathered upper/mid wing shape)
    if 0.04 <= dx <= 0.22 and -0.12 <= dy <= 0.14:
        wing_top = -0.12 + 0.35 * (dx - 0.04)
        wing_bot = 0.14 - 0.45 * (dx - 0.04)
        if wing_top <= dy <= wing_bot:
            in_eagle = True
    # Two necks & heads
    if 0.02 <= dx <= 0.095 and -0.25 <= dy <= -0.11:
        in_eagle = True
    # Tail feathers
    if dx <= 0.10 and 0.18 <= dy <= 0.27:
        in_eagle = True
    if in_eagle:
        return (18, 18, 18)
    return (214, 18, 28)


RENDERERS = {
    "YUG": flag_yug,
    "SER": flag_ser,
    "CRO": flag_cro,
    "HRZ": flag_hrz,
    "BOS": flag_bos,
    "SVN": flag_svn,
    "MAC": flag_mac,
    "MNT": flag_mnt,
    "KOS": flag_kos,
    "ALB": flag_alb,
}


def render_tga_bytes(fn, w, h, ss=4):
    """Render supersampled uncompressed 32-bit BGRA TGA (bottom-up, desc=0x08)."""
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 0x08)
    pixels = bytearray(w * h * 4)
    inv_ss2 = 1.0 / (ss * ss)
    idx = 0
    # Bottom-up rows (row 0 in TGA is bottom of image -> v near 1.0)
    for row in range(h):
        y_img = h - 1 - row
        for x_img in range(w):
            r_sum = g_sum = b_sum = 0.0
            for sy in range(ss):
                v = (y_img + (sy + 0.5) / ss) / h
                for sx in range(ss):
                    u = (x_img + (sx + 0.5) / ss) / w
                    r, g, b = fn(u, v)
                    r_sum += r
                    g_sum += g
                    b_sum += b
            pixels[idx] = int(round(b_sum * inv_ss2))
            pixels[idx + 1] = int(round(g_sum * inv_ss2))
            pixels[idx + 2] = int(round(r_sum * inv_ss2))
            pixels[idx + 3] = 255
            idx += 4
    return header + bytes(pixels)


def main():
    written = 0
    for tag, fn in sorted(RENDERERS.items()):
        for subdir, w, h in SIZES:
            out_dir = os.path.join(FLAGS_DIR, subdir) if subdir else FLAGS_DIR
            os.makedirs(out_dir, exist_ok=True)
            data = render_tga_bytes(fn, w, h, ss=4)
            for ideo in IDEOLOGIES:
                fp = os.path.join(out_dir, f"{tag}{ideo}.tga")
                with open(fp, "wb") as f:
                    f.write(data)
                written += 1
    print(f"Generated {written} TGA flag files across 10 Balkan tags (82x52, 41x26, 10x7; base + 4 ideologies).")


if __name__ == "__main__":
    main()
