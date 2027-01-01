#!/usr/bin/env python3
"""YGwar v26 - map extension.   python tools/build_hungary.py [mod_root]

1. the canvas grows from 2048x2048 to 2048x2560 (256 rows of sea on top for Hungary, 256 rows at the bottom for the missing south of Albania)
2. Albania: the real outline continues south of the old bottom edge -> the cut wedge (Sarande/Konispol) is added to the provinces that touched the edge
3. Hungary: real outline (Natural Earth, shifted a few px to fit the hand-drawn Slovenia / Croatia / Vojvodina), 20 states (19 counties + Budapest),
   173 provinces = the districts of the user's map 104625.png (traced from the picture, see tools/hungary_inputs.npz)
Rewrites: provinces.bmp, definition.csv, heightmap, world_normal, terrain, rivers, trees, cities (padded), positions, unitstacks, weatherpositions, buildings (y shifted),
supply_nodes, railways, airports, strategic regions 2/3 (+ new 4), supply area 15, history/states 133-152, tag HUN (country files, flags, leader, loc, focus tree).
Single-shot, backups in tools/_hungary_backup/.  Needs numpy, scipy, Pillow only (all geography is already inside hungary_inputs.npz)."""
import os, sys, re, csv, json, shutil, collections, numpy as np
from PIL import Image
import scipy.ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
BK = os.path.join(HERE, '_hungary_backup')
TOP = BOT = 256; H0 = W = 2048; H1 = H0 + TOP + BOT
SEA_T = 1_000_000; HU_T = 2_000_000
P4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool); P8 = np.ones((3, 3), bool)
rng = np.random.RandomState(1990)

# ----------------------------------------------------------------------------- county data (state ids 133..152, order = county index in the inputs)
# (state id, en, ru, population 1990, seat key, VP, VP en, VP ru, resources, buildings, category override)
COUNTY = [
 (133, 'Budapest', 'Будапешт', 2016000, 'Budapest', 25, 'Budapest', 'Будапешт', {}, dict(infrastructure=4, industrial_complex=5, arms_factory=2), 'large_city'),
 (134, 'Pest', 'Пешт', 910000, 'Erd', 4, 'Érd', 'Эрд', {}, dict(infrastructure=3, industrial_complex=2, arms_factory=1), 'large_town'),
 (135, 'Fejér', 'Фейер', 420000, 'Szekesfehervar', 5, 'Székesfehérvár', 'Секешфехервар', {'aluminium': 6}, dict(infrastructure=3, industrial_complex=2), 'town'),
 (136, 'Komárom-Esztergom', 'Комаром-Эстергом', 320000, 'Tatabanya', 4, 'Tatabánya', 'Татабанья', {'aluminium': 4}, dict(infrastructure=3, industrial_complex=2), 'town'),
 (137, 'Veszprém', 'Веспрем', 400000, 'Veszprem', 4, 'Veszprém', 'Веспрем', {'aluminium': 12}, dict(infrastructure=3, industrial_complex=1), 'town'),
 (138, 'Győr-Moson-Sopron', 'Дьёр-Мошон-Шопрон', 420000, 'Gyor', 5, 'Győr', 'Дьёр', {}, dict(infrastructure=3, industrial_complex=2, arms_factory=1), 'town'),
 (139, 'Vas', 'Ваш', 275000, 'Szombathely', 3, 'Szombathely', 'Сомбатхей', {}, dict(infrastructure=2, industrial_complex=1), 'rural'),
 (140, 'Zala', 'Зала', 305000, 'Zalaegerszeg', 3, 'Zalaegerszeg', 'Залаэгерсег', {'oil': 4}, dict(infrastructure=2, industrial_complex=1), 'rural'),
 (141, 'Somogy', 'Шомодь', 350000, 'Kaposvar', 3, 'Kaposvár', 'Капошвар', {}, dict(infrastructure=2), 'town'),
 (142, 'Tolna', 'Толна', 260000, 'Szekszard', 3, 'Szekszárd', 'Сексард', {}, dict(infrastructure=2, industrial_complex=1), 'rural'),
 (143, 'Baranya', 'Баранья', 420000, 'Pecs', 5, 'Pécs', 'Печ', {}, dict(infrastructure=3, industrial_complex=1), 'town'),
 (144, 'Bács-Kiskun', 'Бач-Кишкун', 545000, 'Kecskemet', 4, 'Kecskemét', 'Кечкемет', {}, dict(infrastructure=3, industrial_complex=1), 'town'),
 (145, 'Csongrád', 'Чонград', 440000, 'Szeged', 5, 'Szeged', 'Сегед', {}, dict(infrastructure=3, industrial_complex=1), 'town'),
 (146, 'Békés', 'Бекеш', 405000, 'Bekescsaba', 3, 'Békéscsaba', 'Бекешчаба', {}, dict(infrastructure=2, industrial_complex=1), 'town'),
 (147, 'Jász-Nagykun-Szolnok', 'Яс-Надькун-Солнок', 425000, 'Szolnok', 4, 'Szolnok', 'Сольнок', {}, dict(infrastructure=3, industrial_complex=1), 'town'),
 (148, 'Hajdú-Bihar', 'Хайду-Бихар', 550000, 'Debrecen', 5, 'Debrecen', 'Дебрецен', {}, dict(infrastructure=3, industrial_complex=1), 'large_town'),
 (149, 'Szabolcs-Szatmár-Bereg', 'Сабольч-Сатмар-Берег', 580000, 'Nyiregyhaza', 4, 'Nyíregyháza', 'Ньиредьхаза', {}, dict(infrastructure=2, industrial_complex=1), 'large_town'),
 (150, 'Borsod-Abaúj-Zemplén', 'Боршод-Абауй-Земплен', 770000, 'Miskolc', 5, 'Miskolc', 'Мишкольц', {'steel': 10}, dict(infrastructure=3, industrial_complex=3, arms_factory=1), 'large_town'),
 (151, 'Heves', 'Хевеш', 335000, 'Eger', 3, 'Eger', 'Эгер', {}, dict(infrastructure=2, industrial_complex=1), 'town'),
 (152, 'Nógrád', 'Ноград', 230000, 'Salgotarjan', 3, 'Salgótarján', 'Шалготарьян', {'steel': 3}, dict(infrastructure=2, industrial_complex=1), 'rural'),
]
HUN_CAPITAL_STATE = 133
# terrain by rough geography (lon, lat of the province centre): hills / mountain regions
MOUNT = [(19.95, 47.87, 0.20), (20.45, 48.05, 0.22), (21.35, 48.40, 0.22)]            # Matra, Bukk, Zemplen
HILLS = [(17.75, 47.15, 0.55), (18.40, 47.55, 0.30), (16.85, 46.70, 0.30), (18.25, 46.10, 0.40), (19.35, 47.80, 0.35), (20.85, 48.35, 0.35),
         (16.40, 47.40, 0.30), (19.80, 47.95, 0.30), (21.1, 48.25, 0.3), (17.1, 46.45, 0.3)]


def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8', errors='ignore').read()


def wr(rel, t):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(t)


def bbox(m, pad=2):
    ys, xs = np.nonzero(m)
    return max(ys.min() - pad, 0), min(ys.max() + pad + 1, m.shape[0]), max(xs.min() - pad, 0), min(xs.max() + pad + 1, m.shape[1])


def pole(mask):
    y0, y1, x0, x1 = bbox(mask, 1); sub = np.pad(mask[y0:y1, x0:x1], 1)
    d = ndi.distance_transform_edt(sub); y, x = np.unravel_index(d.argmax(), d.shape); return int(x - 1 + x0), int(y - 1 + y0)


def main():
    if os.path.exists(BK): sys.exit('tools/_hungary_backup exists - already applied')
    for rel in ('map/provinces.bmp', 'map/definition.csv', 'map/heightmap.bmp', 'map/world_normal.bmp', 'map/terrain.bmp', 'map/rivers.bmp', 'map/trees.bmp', 'map/cities.bmp',
                'map/positions.txt', 'map/unitstacks.txt', 'map/weatherpositions.txt', 'map/buildings.txt', 'map/supply_nodes.txt', 'map/railways.txt', 'map/airports.txt',
                'map/strategicregions/2_adriatic.txt', 'map/strategicregions/3_albania.txt', 'map/supplyareas/00_supplyareas.txt',
                'common/country_tags/YGwar_tags.txt', 'common/countries/colors.txt', 'common/characters/YGwar_leaders.txt', 'common/ai_strategy/YGwar_ai.txt',
                'common/units/names/YGwar_unit_names.txt', 'common/military_industrial_organization/organizations/00_generic_organization.txt',
                'common/scripted_effects/YGwar_core_effects.txt'):
        os.makedirs(os.path.dirname(os.path.join(BK, rel)), exist_ok=True); shutil.copy(os.path.join(ROOT, rel), os.path.join(BK, rel))
    Z = np.load(os.path.join(HERE, 'hungary_inputs.npz'))
    T, Dlab, county_of, wedge, cities, city_names, county_names, par = Z['T'], Z['D'].astype(np.int32), Z['county'], Z['wedge'], Z['cities'], list(Z['city_names']), list(Z['county_names']), Z['par']
    city_px = {n: (float(x), float(y)) for n, (x, y) in zip(city_names, cities)}

    # ------------------------------------------------------------------ old map
    defs = [r for r in csv.reader(open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8'), delimiter=';') if len(r) >= 8 and r[0].isdigit()]
    assert [int(r[0]) for r in defs] == list(range(len(defs)))
    NOLD = len(defs); typ = {int(r[0]): r[4] for r in defs}; rowc = {int(r[0]): [int(r[1]), int(r[2]), int(r[3])] for r in defs}
    im = np.array(Image.open(os.path.join(ROOT, 'map/provinces.bmp')).convert('RGB'))
    key = (im[..., 0].astype(np.int64) << 16) | (im[..., 1].astype(np.int64) << 8) | im[..., 2]
    col2id = {(c[0] << 16) | (c[1] << 8) | c[2]: i for i, c in rowc.items()}
    lk = np.array(sorted(col2id)); li = np.array([col2id[k] for k in lk]); pid_old = li[np.searchsorted(lk, key)].astype(np.int32)
    old_sea = {p for p in range(1, NOLD) if typ[p] == 'sea'}
    land_old = np.isin(pid_old, [p for p in range(1, NOLD) if typ[p] == 'land'])
    alb_ids = set()
    for sid in range(121, 133):
        alb_ids |= set(int(x) for x in re.search(r'provinces\s*=\s*\{([^}]*)\}', rd('history/states/%d_state_%d.txt' % (sid, sid))).group(1).split())

    # ------------------------------------------------------------------ 1. new canvas
    img = np.full((H1, W), -1, np.int32); img[TOP:TOP + H0] = pid_old
    Y, X = np.mgrid[0:H1, 0:W]; cellkey = ((Y + 32 * (X < 64)) // 64) * 100 + X // 64     # first column staggered by half a cell: no 4-province point on the wrap seam
    new = img < 0; img[new] = SEA_T + cellkey[new]
    cnt0 = collections.Counter(img.ravel().tolist())
    # ------------------------------------------------------------------ 2. Albania wedge -> nearest Albanian province
    src = np.where(np.isin(img, list(alb_ids)), img, -1)
    ix = ndi.distance_transform_edt(src < 0, return_indices=True)[1]
    near = src[ix[0], ix[1]]; assert (near[wedge] > 0).all()
    img[wedge] = near[wedge]; print('Albania wedge: %d px added to provinces %s' % (wedge.sum(), sorted(set(near[wedge].tolist()))))
    # ------------------------------------------------------------------ 3. Hungary
    assert (Dlab[T] > 0).all()
    img[T] = HU_T + Dlab[T]

    def issea(v): return (v in old_sea) or (SEA_T <= v < HU_T)

    def merge_into_neighbour(frag_mask, p, sea_first=True):
        y0, y1, x0, x1 = bbox(frag_mask, 2); sub = img[y0:y1, x0:x1]; fm = frag_mask[y0:y1, x0:x1]
        nb = sub[ndi.binary_dilation(fm) & ~fm]; nb = nb[nb != p]
        if not len(nb): return 0
        if sea_first:
            s = [v for v in nb.tolist() if issea(v)]
            if s: nb = np.array(s)
        v, c = np.unique(nb, return_counts=True); img[y0:y1, x0:x1][fm] = v[c.argmax()]; return int(fm.sum())
    # sea slivers
    cnt1 = collections.Counter(img.ravel().tolist())
    for p in sorted(k for k in cnt1 if issea(k)):
        if cnt1[p] < 80 and cnt0[p] >= 500:
            print('sliver merged:', p, cnt1[p], 'of', cnt0[p]); merge_into_neighbour(img == p, p)
    # sea fragments (+ land enclosed by nothing but Hungary is handled by the neighbour rule)
    cnt1 = collections.Counter(img.ravel().tolist()); moved = 0
    changed = [p for p in cnt1 if issea(p) and cnt1[p] != cnt0.get(p, 0)]
    for it in range(3):
        for p in changed:
            m = img == p
            if not m.any(): continue
            lab, n = ndi.label(m)
            if n <= 1: continue
            sizes = ndi.sum(m, lab, range(1, n + 1)); keep = int(np.argmax(sizes)) + 1
            for k in range(1, n + 1):
                if k != keep: moved += merge_into_neighbour(lab == k, p)
    print('sea fragments merged:', moved, 'px')
    # every Hungarian district and every extended Albanian province = one piece
    for p in sorted(set(near[wedge].tolist())) + [HU_T + i for i in sorted(set(Dlab[T].tolist()))]:
        for it in range(3):
            m = img == p; lab, n = ndi.label(m)
            if n <= 1: break
            sizes = ndi.sum(m, lab, range(1, n + 1)); keep = int(np.argmax(sizes)) + 1
            for k in range(1, n + 1):
                if k != keep: merge_into_neighbour(lab == k, p, sea_first=False)
    # X-crossings (4 different provinces in one 2x2 block), the map wraps horizontally
    def xcross():
        e = np.concatenate([img, img[:, :1]], axis=1)
        a, b, c, d = e[:-1, :-1], e[:-1, 1:], e[1:, :-1], e[1:, 1:]
        return e, (a != b) & (a != c) & (a != d) & (b != c) & (b != d) & (c != d)
    for it in range(20):
        e, bad = xcross(); ys, xs = np.nonzero(bad)
        if not len(ys): break
        cc = collections.Counter(img.ravel().tolist())
        for y, x in zip(ys.tolist(), xs.tolist()):
            cand = [((y, x), e[y, x + 1]), ((y, x + 1), e[y + 1, x + 1]), ((y + 1, x), e[y, x]), ((y + 1, x + 1), e[y + 1, x])]
            (py, px), v = max(cand, key=lambda t: cc[img[t[0][0], t[0][1] % W]]); img[py, px % W] = v
        print('x-crossings fixed:', len(ys))
    assert not xcross()[1].any()

    # ------------------------------------------------------------------ 4. ids
    used_old = set(np.unique(img[img < SEA_T]).tolist()) - {0}
    freed = sorted(p for p in old_sea if p not in used_old)
    sea_cells = sorted(int(v) for v in np.unique(img[(img >= SEA_T) & (img < HU_T)]))
    hu_labels = sorted(int(v) - HU_T for v in np.unique(img[img >= HU_T]))
    print('freed old sea ids: %d, Hungarian provinces: %d, new sea cells: %d' % (len(freed), len(hu_labels), len(sea_cells)))
    # district order: by county then top-to-bottom
    cen = {}
    for l in hu_labels:
        ys, xs = np.nonzero(img == HU_T + l); cen[l] = (ys.mean(), xs.mean())
    hu_labels.sort(key=lambda l: (int(county_of[l]), round(cen[l][0] / 60), cen[l][1]))
    n_split = 0
    if len(freed) > len(hu_labels):
        sys.exit('more freed ids than Hungarian provinces (%d > %d) - split districts first' % (len(freed), len(hu_labels)))
    pool = freed + [NOLD + k for k in range(len(hu_labels) - len(freed))]
    land_id = {l: pool[i] for i, l in enumerate(hu_labels)}
    n_extra = len(hu_labels) - len(freed)
    sea_id = {c: NOLD + n_extra + i for i, c in enumerate(sea_cells)}
    K = NOLD + n_extra + len(sea_cells)
    lut = {**land_id}
    final = img.copy()
    for l, pid in land_id.items(): final[img == HU_T + l] = pid
    for c, pid in sea_id.items(): final[img == c] = pid
    assert final.max() == K - 1 and (final >= 0).all() and set(np.unique(final).tolist()) == (set(range(1, K))), 'ids not sequential'
    # colours
    taken = {(c[0] << 16) | (c[1] << 8) | c[2] for c in rowc.values()}
    def newcol():
        while True:
            c = rng.randint(1, 256, 3).tolist(); k = (c[0] << 16) | (c[1] << 8) | c[2]
            if k not in taken: taken.add(k); return c
    for pid in list(land_id.values()) + list(sea_id.values()):
        if pid >= NOLD: rowc[pid] = newcol()
    for pid in sea_id.values():
        if pid not in rowc: rowc[pid] = newcol()
    lutc = np.zeros((K, 3), np.uint8)
    for p in range(K): lutc[p] = rowc[p]
    Image.fromarray(lutc[final]).save(os.path.join(ROOT, 'map/provinces.bmp'), format='BMP')

    # ------------------------------------------------------------------ 5. terrain of the Hungarian provinces (rough geography)
    a_, b_, c_, d_, e_, f_ = par; Minv = np.linalg.inv(np.array([[a_, b_], [d_, e_]]))
    def lonlat(x, y): return tuple(Minv @ np.array([x - c_, y - f_]))
    terr = {}
    for l in hu_labels:
        lon, lat = lonlat(cen[l][1], cen[l][0]); t = 'plains'
        if any((lon - cx) ** 2 + (lat - cy) ** 2 < r * r for cx, cy, r in HILLS): t = 'hills'
        if any((lon - cx) ** 2 + (lat - cy) ** 2 < r * r for cx, cy, r in MOUNT): t = 'mountain'
        terr[l] = t
    bud_l = [l for l in hu_labels if county_of[l] == 0]; assert len(bud_l) == 1; terr[bud_l[0]] = 'urban'
    print('terrain:', collections.Counter(terr.values()))

    # ------------------------------------------------------------------ 6. definition.csv
    is_sea = np.zeros(K, bool)
    for p in range(1, K):
        if (p in old_sea and p in used_old) or p in sea_id.values(): is_sea[p] = True
    edge_sea = ndi.binary_dilation(is_sea[final], structure=P8)
    land_set = set(land_id.values())
    flag = {}
    for p in range(1, K):
        if is_sea[p]: continue
        m = final == p; y0, y1, x0, x1 = bbox(m, 2); flag[p] = bool((edge_sea[y0:y1, x0:x1] & m[y0:y1, x0:x1]).any())
    rows = [list(defs[0])]; flips = 0
    for p in range(1, K):
        c = rowc[p]
        if p in land_set:
            l = [k for k, v in land_id.items() if v == p][0]; rows.append([str(p), *map(str, c), 'land', 'true' if flag[p] else 'false', terr[l], '1'])
        elif is_sea[p]:
            rows.append([str(p), *map(str, c), 'sea', 'false', 'ocean', '0'])
        else:
            r = list(defs[p]); v = 'true' if flag[p] else 'false'
            if v != r[5]: flips += 1; r[5] = v
            rows.append(r)
    print('coastal flags changed on old land provinces:', flips)
    raw = open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8').read().split('\n')[0]
    with open(os.path.join(ROOT, 'map/definition.csv'), 'w', encoding='utf-8', newline='') as fh:
        if not raw[:1].isdigit(): fh.write(raw + '\n')
        for r in rows: fh.write(';'.join(r) + '\n')

    # ------------------------------------------------------------------ 7. bitmaps
    def padP(fn, fill):
        o = Image.open(os.path.join(ROOT, fn)); a = np.array(o); n = np.full((H1, W), fill, a.dtype); n[TOP:TOP + H0] = a
        r = Image.fromarray(n, 'P'); r.putpalette(o.getpalette()); r.save(os.path.join(ROOT, fn), format='BMP')
    padP('map/terrain.bmp', 0); padP('map/rivers.bmp', 255); padP('map/trees.bmp', 0); padP('map/cities.bmp', 0)
    h_old = np.array(Image.open(os.path.join(ROOT, 'map/heightmap.bmp'))).astype(float); h = np.zeros((H1, W)); h[TOP:TOP + H0] = h_old
    lnd = np.zeros((H1, W), bool); lnd[TOP:TOP + H0] = land_old
    noise = ndi.gaussian_filter(np.random.RandomState(7).randn(H1, W), 5); noise /= noise.std()
    # Hungary relief
    Dm = np.full((H1, W), -1, int)
    for l in hu_labels: Dm[final == land_id[l]] = l
    bh = {'plains': 100, 'hills': 128, 'mountain': 175, 'urban': 100}; basev = np.zeros((H1, W))
    for l in hu_labels: basev[Dm == l] = bh[terr[l]]
    msk = T | False
    msk = Dm >= 0
    num = ndi.gaussian_filter(np.where(msk, basev, 0.0), 14); den = ndi.gaussian_filter(msk.astype(float), 14)
    sm = np.where(msk, num / np.maximum(den, 1e-6), 0); amp = np.where(sm > 140, 28, np.where(sm > 112, 14, 4))
    alt = np.clip(sm + noise * amp, 96, 255)
    w2 = np.clip(ndi.distance_transform_edt(~lnd) / 22.0, 0, 1)
    nbh = ndi.gaussian_filter(np.where(lnd, h, 0.0), 10) / np.maximum(ndi.gaussian_filter(lnd.astype(float), 10), 1e-6)
    alt = np.where(msk, w2 * alt + (1 - w2) * np.clip(nbh, 96, 255), h)
    ctl = np.clip(ndi.distance_transform_edt(msk) / 18.0, 0, 1); alt = np.where(msk, np.clip(96 + (alt - 96) * np.maximum(ctl, 0.25), 96, 255), alt)
    h2 = h.copy(); h2[msk] = np.round(alt[msk])
    # Albania wedge relief: copy the nearest old Albanian height, small noise
    ixw = ndi.distance_transform_edt(~(lnd & ~wedge), return_indices=True)[1]
    wv = np.clip(h[ixw[0], ixw[1]] + noise * 4, 96, 255); h2[wedge] = np.round(wv[wedge])
    Image.fromarray(h2.astype(np.uint8), 'L').save(os.path.join(ROOT, 'map/heightmap.bmp'), format='BMP')
    nm_old = np.array(Image.open(os.path.join(ROOT, 'map/world_normal.bmp')).convert('RGB')).astype(float)
    nm = np.zeros((H1, W, 3)); nm[..., 0] = 127; nm[..., 1] = 127; nm[..., 2] = 255; nm[TOP:TOP + H0] = nm_old
    gy, gx = np.gradient(ndi.gaussian_filter(h, 1.2)); mm = lnd & ~wedge
    kx = ((nm[..., 0][mm] - 127.5) * gx[mm]).sum() / (gx[mm] ** 2).sum(); ky = ((nm[..., 1][mm] - 127.5) * gy[mm]).sum() / (gy[mm] ** 2).sum()
    gy2, gx2 = np.gradient(ndi.gaussian_filter(h2, 1.2)); band = ndi.binary_dilation(msk | wedge, iterations=3)
    nm[..., 0][band] = np.clip(127.5 + kx * gx2[band], 0, 255); nm[..., 1][band] = np.clip(127.5 + ky * gy2[band], 0, 255)
    nx = (nm[..., 0][band] - 127.5) / 127.5; ny = (nm[..., 1][band] - 127.5) / 127.5; nm[..., 2][band] = np.clip(127.5 + 127.5 * np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)), 0, 255)
    Image.fromarray(nm.astype(np.uint8), 'RGB').save(os.path.join(ROOT, 'map/world_normal.bmp'), format='BMP')

    # ------------------------------------------------------------------ 8. positions / unitstacks / weatherpositions (existing rows: z + BOT)
    touched = set()
    old_in_new = np.zeros((H1, W), np.int32); old_in_new[TOP:TOP + H0] = pid_old
    chg = (final != old_in_new) & (np.arange(H1)[:, None] >= TOP) & (np.arange(H1)[:, None] < TOP + H0)
    touched |= set(np.unique(old_in_new[chg]).tolist()) | set(np.unique(final[chg]).tolist())
    touched = {p for p in touched if 0 < p < K}
    newids = set(range(NOLD, K)) | set(land_id.values())
    poles = {}
    for p in sorted(touched | newids):
        m = final == p
        if m.any(): x, y = pole(m); poles[p] = (x + 0.5, H1 - (y + 0.5))
    def shift_pos(l):
        f = l.split(';'); p = int(f[0]); f[3] = '%.2f' % (float(f[3]) + BOT)
        if p in touched:
            xi, yi = int(float(f[1])), int(H1 - float(f[3]))
            if final[min(max(yi, 0), H1 - 1), min(max(xi, 0), W - 1)] != p: f[1] = '%.2f' % poles[p][0]; f[3] = '%.2f' % poles[p][1]
        return ';'.join(f)
    lines = [shift_pos(l) for l in rd('map/positions.txt').split('\n') if l.strip() and int(l.split(';')[0]) not in newids]
    for p in sorted(newids): lines.append('%d;%.2f;0.00;%.2f;0.00;0' % (p, *poles[p]))
    lines.sort(key=lambda l: int(l.split(';')[0])); wr('map/positions.txt', '\n'.join(lines) + '\n')
    out = []
    for l in rd('map/unitstacks.txt').split('\n'):
        if not l.strip(): continue
        f = l.split(';'); p = int(f[0])
        if p in newids: continue
        f[4] = '%.2f' % (float(f[4]) + BOT)
        if p in touched:
            xi, yi = int(float(f[2])), int(H1 - float(f[4]))
            if final[min(max(yi, 0), H1 - 1), min(max(xi, 0), W - 1)] != p: f[2] = '%.2f' % poles[p][0]; f[4] = '%.2f' % (poles[p][1] + 1.0)
        out.append(';'.join(f))
    for p in sorted(newids):
        for t_ in range(39): out.append('%d;%d;%.2f;9.50;%.2f;0.00;0.00' % (p, t_, *poles[p]))
    out.sort(key=lambda l: (int(l.split(';')[0]), int(l.split(';')[1]))); wr('map/unitstacks.txt', '\n'.join(out) + '\n')
    wp = []
    for l in rd('map/weatherpositions.txt').split('\n'):
        if l.strip(): f = l.split(';'); f[3] = '%.2f' % (float(f[3]) + BOT); wp.append(';'.join(f))
    wr('map/weatherpositions.txt', '\n'.join(wp) + '\n')

    # ------------------------------------------------------------------ 9. provinces of the Hungarian states, seats
    prov_of_county = collections.defaultdict(list)
    for l in hu_labels: prov_of_county[int(county_of[l])].append(land_id[l])
    for ci in prov_of_county: prov_of_county[ci].sort()
    assert len(prov_of_county) == 20
    def seat_province(ci):
        sx, sy = city_px[COUNTY[ci][4]]; v = int(final[min(max(int(round(sy)), 0), H1 - 1), min(max(int(round(sx)), 0), W - 1)])
        if v in prov_of_county[ci]: return v
        return min(prov_of_county[ci], key=lambda p: (poles[p][0] - sx) ** 2 + (H1 - poles[p][1] - sy) ** 2)
    seat_p = {ci: seat_province(ci) for ci in range(20)}
    def city_province(name, county_i=None):
        sx, sy = city_px[name]; v = int(final[min(max(int(round(sy)), 0), H1 - 1), min(max(int(round(sx)), 0), W - 1)])
        if v in land_set: return v
        return min(land_set, key=lambda p: (poles[p][0] - sx) ** 2 + (H1 - poles[p][1] - sy) ** 2)
    city_p = {n: city_province(n) for n in city_px}
    print('Budapest province', city_p['Budapest'], 'seats:', {COUNTY[ci][4]: seat_p[ci] for ci in range(20)})

    # strategic regions
    t = rd('map/strategicregions/2_adriatic.txt'); m_ = re.search(r'(provinces\s*=\s*\{)([^}]*)(\})', t)
    s2 = sorted((set(int(x) for x in m_.group(2).split()) - set(freed)) | set(sea_id.values()))
    wr('map/strategicregions/2_adriatic.txt', t[:m_.start(2)] + '\n        ' + ' '.join(map(str, s2)) + '\n    ' + t[m_.end(2):])
    t = rd('map/strategicregions/1_yugoslavia.txt'); weather = re.search(r'    weather=\{.*\n\}', t, re.S).group(0)
    wr('map/strategicregions/4_hungary.txt', 'strategic_region={\n    id=4\n    name="STRATEGIC_REGION_HUNGARY"\n    provinces={\n        ' + ' '.join(str(p) for p in sorted(land_set)) + '\n    }\n' + weather + '\n')
    # supply area 15
    sa = rd('map/supplyareas/00_supplyareas.txt').rstrip('\n')
    assert 'id=15' not in sa
    wr('map/supplyareas/00_supplyareas.txt', sa + '\n\nsupply_area={\n    id=15\n    name="SUPPLYAREA_15"\n    value=24\n    states={\n        ' + ' '.join(str(c[0]) for c in COUNTY) + '\n    }\n}\n')

    # ------------------------------------------------------------------ 10. buildings: shift existing, regenerate Hungary rows
    COUNT = {'arms_factory': 6, 'industrial_complex': 7, 'supply_node': 5, 'anti_air_building': 4, 'bunker': 4, 'special_project_facility_spawn': 4, 'air_base': 2,
             'synthetic_refinery': 2, 'fuel_silo': 2, 'radar_station': 2, 'rocket_site': 3, 'nuclear_reactor': 3, 'stronghold_network': 1, 'rocket_site_spawn': 1, 'nuclear_reactor_spawn': 1}
    kept = []; dropped = 0
    freed_set = set(freed)
    for l in rd('map/buildings.txt').split('\n'):
        if not l.strip(): continue
        p = l.split(';')
        if len(p) >= 7:
            if p[6].isdigit() and int(p[6]) in freed_set: dropped += 1; continue          # naval rows that pointed at sea provinces which are Hungarian land now
            p[4] = '%.2f' % (float(p[4]) + BOT); l = ';'.join(p)
        kept.append(l)
    brow = []
    for ci, c in enumerate(COUNTY):
        smask = np.isin(final, prov_of_county[ci]); inner = ndi.binary_erosion(smask, iterations=4); ys, xs = np.where(inner if inner.sum() > 200 else smask)
        for ty, n in COUNT.items():
            sel = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
            for k in sel: x, y = int(xs[k]), int(ys[k]); brow.append('%d;%s;%.2f;%.2f;%.2f;%.2f;0' % (c[0], ty, x, max(9.5, h2[y, x] / 10.0), H1 - y, rng.uniform(0, 6.28)))
    wr('map/buildings.txt', '\n'.join(kept + brow) + '\n'); print('buildings: shifted %d rows, dropped %d naval rows, Hungarian rows %d' % (len(kept), dropped, len(brow)))

    # ------------------------------------------------------------------ 11. supply nodes, railways, airports
    nodes = [city_p[n] for n in ('Budapest', 'Gyor', 'Debrecen', 'Pecs', 'Szeged', 'Miskolc')]
    sn = rd('map/supply_nodes.txt').rstrip('\n') + '\n' + ''.join('1 %d\n' % p for p in dict.fromkeys(nodes))
    wr('map/supply_nodes.txt', sn)
    adj = collections.defaultdict(set)
    for sl_a, sl_b in ((final[:, :-1], final[:, 1:]), (final[:-1, :], final[1:, :])):
        mm_ = sl_a != sl_b
        for u, v in set(zip(sl_a[mm_].tolist(), sl_b[mm_].tolist())):
            if u in land_set and v in land_set: adj[u].add(v); adj[v].add(u)
    def path(s, d):
        prev = {s: None}; q = collections.deque([s]); end = None
        while q:
            u = q.popleft()
            if u == d: end = u; break
            for v in sorted(adj[u]):
                if v not in prev: prev[v] = u; q.append(v)
        out = []; u = end
        while u is not None: out.append(u); u = prev[u]
        return out[::-1]
    def chain(names):
        seq = []
        for s, d in zip(names, names[1:]):
            p = path(city_p[s], city_p[d]); seq += p if not seq else p[1:]
        return seq
    rail = ''
    for lvl, ns in ((3, ['Budapest', 'Gyor', 'Sopron']), (3, ['Budapest', 'Szolnok', 'Debrecen', 'Nyiregyhaza']), (3, ['Budapest', 'Kecskemet', 'Szeged']),
                    (2, ['Budapest', 'Szekesfehervar', 'Veszprem', 'Zalaegerszeg', 'Nagykanizsa']), (2, ['Budapest', 'Dunaujvaros', 'Szekszard', 'Pecs']),
                    (2, ['Budapest', 'Salgotarjan']), (2, ['Szolnok', 'Eger', 'Miskolc']), (1, ['Szeged', 'Bekescsaba', 'Debrecen']), (1, ['Gyor', 'Szombathely']), (1, ['Pecs', 'Kaposvar'])):
        try: ch = chain(ns); rail += '%d %d %s\n' % (lvl, len(ch), ' '.join(map(str, ch)))
        except Exception as ex: print('railway skipped', ns, ex)
    wr('map/railways.txt', rd('map/railways.txt').rstrip('\n') + '\n' + rail)
    wr('map/airports.txt', rd('map/airports.txt').rstrip('\n') + '\n%d = { %d }\n' % (HUN_CAPITAL_STATE, city_p['Budapest']))

    # ------------------------------------------------------------------ 12. states
    mp = []
    for sid in range(1, 121):
        m = re.search(r'manpower\s*=\s*(\d+)', rd('history/states/%03d_state_%d.txt' % (sid, sid)));
        if m: mp.append(int(m.group(1)))
    ratio = sum(mp) / 23_500_000.0; print('manpower/population ratio %.3f' % ratio)
    vp_loc = {}
    for ci, (sid, en, ru, pop, seatkey, vpv, vpen, vpru, res, bld, cat) in enumerate(COUNTY):
        lines = ['state={', f'    id={sid}', f'    name="STATE_{sid}"', f'    manpower={int(pop * ratio)}', f'    state_category = {cat}']
        if res: lines += ['    resources={'] + [f'        {k} = {v}' for k, v in res.items()] + ['    }']
        lines += ['    history={', '        buildings = {'] + [f'            {k} = {v}' for k, v in bld.items()] + ['        }', '        owner = HUN', '        add_core_of = HUN',
                  '        victory_points = {', f'            {seat_p[ci]} {vpv}', '        }', '    }', '    provinces={', '        ' + ' '.join(map(str, prov_of_county[ci])), '    }', '}']
        wr('history/states/%03d_state_%d.txt' % (sid, sid), '\n'.join(lines) + '\n'); vp_loc[seat_p[ci]] = (vpen, vpru)
    # Albania: the provinces of the old states are unchanged (the wedge only enlarged existing ones)

    # ------------------------------------------------------------------ 13. save meta for the second stage
    meta = dict(hu_provinces={str(land_id[l]): dict(label=l, county=int(county_of[l]), terrain=terr[l], area=int((final == land_id[l]).sum())) for l in hu_labels},
                seat_province={str(ci): seat_p[ci] for ci in range(20)}, city_province=city_p, vp_loc={str(k): v for k, v in vp_loc.items()},
                freed=freed, new_sea=sorted(sea_id.values()), K=K, prov_of_county={str(k): v for k, v in prov_of_county.items()})
    json.dump(meta, open(os.path.join(HERE, 'hungary_meta.json'), 'w'), ensure_ascii=False, indent=1)
    np.save(os.path.join(HERE, '_hungary_final_ids.npy'), final.astype(np.int16))
    print('map stage done: %d definition rows (was %d), %d Hungarian provinces' % (K, NOLD, len(hu_labels)))


if __name__ == '__main__':
    main()
