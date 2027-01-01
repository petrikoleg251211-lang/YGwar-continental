#!/usr/bin/env python3
"""Albania v3 - rebuilt on the REAL outline.   python tools/albania_real.py [mod_root]
Takes the pass3 map (the one with the hand-scaled Albania) and replaces that Albania by one that follows the real geography:
  * outline  = Natural Earth 1:10m Albania, projected with one affine map lon/lat -> map pixel that was fitted on the mod's own
               Slovenia..North Macedonia land (IoU 0.965, so the mod map IS a true-scale map; ~2.37 px/km), then shifted locally (a few px, up to
               ~12 px towards Macedonia) so that it fits the hand-drawn Montenegro, Kosovo and Macedonia
  * 12 states = the 12 real counties (qark), borders from Natural Earth admin-1
  * provinces = the 36 districts (rrethe) of the user's district map, placed around the real district seats and sized like on that map
                (+ a few extra provinces: every sea province that gets swallowed by the coast needs its id back as a land province)
  * the old Albania footprint is returned to the sea provinces it was cut out of (the sea is a regular 64x64 grid), then the new one is cut
Rewrites: map/provinces.bmp, definition.csv, heightmap.bmp, world_normal.bmp, positions, unitstacks, buildings (Albanian rows only), supply_nodes,
railways, airports, strategic regions 2+3, history/states 121-132 (province lists + VP province), history/units/ALB_OOB (locations), VP names.
Single-shot, backups in tools/_real_backup/.  Needs tools/_albania_inputs/{real_geo.npz,partition.npz,land_mask.npy,provinces_meta.json}."""
import os, sys, re, csv, json, shutil, collections, numpy as np
from PIL import Image
import scipy.ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
IN = os.path.join(HERE, '_albania_inputs'); BK = os.path.join(HERE, '_real_backup')
sys.path.insert(0, HERE)
import albania_map as am                       # COUNTY, NAMES
from albania_partition import DIST             # (ascii, seat, ?, terrain)

# county -> state id, ascii of the main district (gets the victory point)
STATE = {'Shkodër': 121, 'Kukës': 122, 'Lezhë': 123, 'Dibër': 124, 'Durrës': 125, 'Tiranë': 126, 'Elbasan': 127, 'Fier': 128, 'Berat': 129,
         'Korçë': 130, 'Gjirokastër': 131, 'Vlorë': 132}
MAIN = {'Shkodër': 'Shkoder', 'Kukës': 'Kukes', 'Lezhë': 'Lezhe', 'Dibër': 'Diber', 'Durrës': 'Durres', 'Tiranë': 'Tirane', 'Elbasan': 'Elbasan',
        'Fier': 'Fier', 'Berat': 'Berat', 'Korçë': 'Korce', 'Gjirokastër': 'Gjirokaster', 'Vlorë': 'Vlore'}
VPNAME = {121: ('Shkodër', 'Шкодер'), 122: ('Kukës', 'Кукес'), 123: ('Lezhë', 'Леже'), 124: ('Peshkopi', 'Пешкопи'), 125: ('Durrës', 'Дуррес'),
          126: ('Tiranë', 'Тирана'), 127: ('Elbasan', 'Эльбасан'), 128: ('Fier', 'Фиер'), 129: ('Berat', 'Берат'), 130: ('Korçë', 'Корча'),
          131: ('Gjirokastër', 'Гирокастра'), 132: ('Vlorë', 'Влёра')}
# district seats (lat, lon) in the order of albania_map.NAMES
SEAT = [(42.2167, 19.4333), (42.3586, 20.0786), (42.1850, 20.4150), (42.0683, 19.5126), (42.0450, 19.8950), (42.0767, 20.4217), (41.7836, 19.6436),
        (41.7681, 19.8767), (41.6333, 19.7167), (41.6086, 20.0083), (41.5086, 19.7928), (41.6850, 20.4286), (41.4917, 20.2206), (41.3233, 19.4414),
        (41.3275, 19.8187), (41.1856, 19.5569), (41.1833, 20.3167), (41.1125, 20.0822), (41.0425, 19.7525), (40.9419, 19.7050), (40.8683, 20.1844),
        (40.9025, 20.6525), (40.8000, 19.9167), (40.7239, 19.5561), (40.7058, 19.9522), (40.6000, 19.7333), (40.5000, 20.2167), (40.6186, 20.7808),
        (40.6286, 20.9892), (40.4667, 19.4897), (40.3000, 20.0167), (40.3358, 20.6786), (40.2339, 20.3517), (40.0758, 20.1389), (39.9500, 20.0997),
        (39.8750, 20.0050)]
P8 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)


def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8', errors='ignore').read()
def wr(rel, t):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(t)
def pole(mask):
    d = ndi.distance_transform_edt(mask); y, x = np.unravel_index(d.argmax(), d.shape); return int(x), int(y)
def merge_fragments(img, ids, fallback_neg=False):
    """every province in `ids` one 4-connected piece: other pieces go to the neighbour with the longest border"""
    n_px = 0
    for it in range(3):
        for p in ids:
            m = img == p; lab, n = ndi.label(m)
            if n <= 1: continue
            sizes = ndi.sum(m, lab, range(1, n + 1)); keep = int(np.argmax(sizes)) + 1
            for k in range(1, n + 1):
                if k == keep: continue
                fr = lab == k; nb = img[ndi.binary_dilation(fr) & ~fr]; nb = nb[(nb != p) & (nb >= 0)]
                if len(nb): v, c = np.unique(nb, return_counts=True); img[fr] = v[c.argmax()]; n_px += int(fr.sum())
                elif fallback_neg:                       # enclosed by Albania: the piece becomes Albanian too
                    nb = img[ndi.binary_dilation(fr) & ~fr]; nb = nb[nb < 0]
                    if len(nb): v, c = np.unique(nb, return_counts=True); img[fr] = v[c.argmax()]; n_px += int(fr.sum())
    return n_px


def main():
    if os.path.exists(BK): sys.exit('tools/_real_backup exists - already applied')
    for rel in ('map/provinces.bmp', 'map/definition.csv', 'map/heightmap.bmp', 'map/world_normal.bmp', 'map/positions.txt', 'map/unitstacks.txt', 'map/buildings.txt',
                'map/supply_nodes.txt', 'map/railways.txt', 'map/airports.txt', 'map/strategicregions/2_adriatic.txt', 'map/strategicregions/3_albania.txt',
                'history/units/ALB_OOB.txt', 'localisation/replace/YGwar_albania_names_l_english.yml', 'localisation/replace/YGwar_albania_names_l_russian.yml',
                'tools/_albania_inputs/provinces_meta.json') + tuple('history/states/%d_state_%d.txt' % (s, s) for s in STATE.values()):
        os.makedirs(os.path.dirname(os.path.join(BK, rel)), exist_ok=True); shutil.copy(os.path.join(ROOT, rel), os.path.join(BK, rel))
    rng = np.random.RandomState(1992)

    # ---------------------------------------------------------------- inputs
    g = np.load(os.path.join(IN, 'real_geo.npz')); R, Craw, aff = g['R'], g['C'], g['affine']; DXf, DYf = g['DX'], g['DY']
    z = np.load(os.path.join(IN, 'partition.npz')); Psch, dist_county = z['P'], z['dist_county']
    land0 = np.load(os.path.join(IN, 'land_mask.npy'))
    meta_old = json.load(open(os.path.join(IN, 'provinces_meta.json'), encoding='utf-8'))
    old_alb = {m['id']: m for m in meta_old['provinces']}; old_by_ascii = {m['ascii']: m['id'] for m in meta_old['provinces']}
    defs = [r for r in csv.reader(open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8'), delimiter=';') if len(r) >= 8 and r[0].isdigit()]
    assert [int(r[0]) for r in defs] == list(range(len(defs)))
    typ = {int(r[0]): r[4] for r in defs}
    im = np.array(Image.open(os.path.join(ROOT, 'map/provinces.bmp')).convert('RGB'))
    key = (im[..., 0].astype(np.int64) << 16) | (im[..., 1].astype(np.int64) << 8) | im[..., 2]
    col2id = {(int(r[1]) << 16) | (int(r[2]) << 8) | int(r[3]): int(r[0]) for r in defs}
    lk = np.array(sorted(col2id)); li = np.array([col2id[k] for k in lk]); pid = li[np.searchsorted(lk, key)]
    oldalb = np.isin(pid, list(old_alb))
    Y, X = np.mgrid[0:2048, 0:2048]; cellkey = (Y // 64) * 100 + X // 64

    # ---------------------------------------------------------------- 1. pristine sea under the old Albania (regular 64x64 grid, ids row-major)
    keys = np.unique(cellkey[~land0]); byrow = collections.defaultdict(list)
    for k in keys: byrow[int(k) // 100].append(int(k))
    cell_of_id = {}
    for p in range(len(defs)):
        if typ[p] == 'sea' and p not in old_alb:
            m = pid == p
            if m.any(): v, c = np.unique(cellkey[m], return_counts=True); cell_of_id[p] = int(v[c.argmax()])
    cell2id = {}
    for r, ks in byrow.items():
        ks = sorted(ks); known = [(p, k) for p, k in cell_of_id.items() if k // 100 == r]
        if known: p0, k0 = min(known); first = p0 - ks.index(k0); cell2id.update({k: first + i for i, k in enumerate(ks)})
    lut = np.full(cellkey.max() + 1, -1, int)
    for k, v in cell2id.items(): lut[k] = v
    base = pid.copy(); base[oldalb] = lut[cellkey[oldalb]]
    assert (base < 0).sum() == 0, 'cannot restore the sea grid under the old Albania'
    print('sea restored under the old footprint: %d px' % oldalb.sum())

    # ---------------------------------------------------------------- 2. target land mask T
    T0 = R & ~land0
    dT = ndi.distance_transform_edt(~T0); dL = ndi.distance_transform_edt(~land0)
    T = T0 | ((~land0) & (dT <= 8) & (dL <= 6))                      # close the thin gaps to the hand-drawn neighbours
    lab, n = ndi.label(T); T = lab == (int(np.argmax(ndi.sum(T, lab, range(1, n + 1)))) + 1)
    filled = ndi.binary_fill_holes(T | land0); pk = filled & ~(T | land0); lab, n = ndi.label(pk)
    for i in range(1, n + 1):
        pk_i = lab == i
        if pk_i.sum() < 400 and (ndi.binary_dilation(pk_i) & T).any(): T |= pk_i      # only pockets that touch Albania
    print('Albania land: %d px (real outline %d px)' % (T.sum(), R.sum()))

    # ---------------------------------------------------------------- 3. which ids get freed -> how many land provinces
    newp = base.copy(); newp[T] = -1
    cnt0 = collections.Counter(base.ravel().tolist()); cnt1 = collections.Counter(newp[newp >= 0].ravel().tolist())
    # sea provinces that the new coast leaves as a few-pixel sliver are merged into the neighbouring sea province (their id then becomes a land id)
    for p in sorted(cnt1):
        if cnt1[p] < 80 and cnt0[p] >= 500:
            fr = newp == p; nb = newp[ndi.binary_dilation(fr) & ~fr]; nb = nb[(nb != p) & (nb >= 0)]
            if len(nb): v, c_ = np.unique(nb, return_counts=True); newp[fr] = v[c_.argmax()]; print('sliver merged: sea province %d (%d px left of %d)' % (p, cnt1[p], cnt0[p]))
    cnt1 = collections.Counter(newp[newp >= 0].ravel().tolist())
    Z = sorted(p for p in cnt0 if p != 0 and p not in cnt1)
    assert all(p < len(defs) for p in Z)
    N = max(36, len(Z)); n_split = N - 36
    print('sea provinces swallowed: %d -> land provinces: %d (%d districts split in two)' % (len(Z) - 0, N, n_split))

    # ---------------------------------------------------------------- 4. counties (real) and districts
    Cc = np.where(T, Craw, -1).astype(int); miss = T & (Cc < 0)
    if miss.any():
        ix = ndi.distance_transform_edt(~((Craw >= 0) & T), return_indices=True)[1]; Cc[miss] = Craw[ix[0][miss], ix[1][miss]]
    a, b, c, d, e, f = aff
    seat = np.array([(a * lon + b * lat + c, d * lon + e * lat + f) for lat, lon in SEAT])
    seat = seat + np.array([(DXf[int(min(max(round(y), 0), 2047)), int(min(max(round(x), 0), 2047))], DYf[int(min(max(round(y), 0), 2047)), int(min(max(round(x), 0), 2047))]) for x, y in seat])   # same local shift as the outline
    areaP = np.array([(Psch == i).sum() for i in range(36)], float)
    nz = lambda s, amp: (lambda n_: n_ / n_.std() * amp)(ndi.gaussian_filter(np.random.RandomState(5).randn(2048, 2048), s))
    dx = nz(14, 5.0); dy = np.roll(nz(14, 5.0), 777, axis=0)
    Dm = np.full((2048, 2048), -1, int)
    for ci in range(12):
        ds = [i for i in range(36) if dist_county[i] == ci]
        py, px = np.where((Cc == ci) & T); n_ = len(px)
        xx = px + dx[py, px]; yy = py + dy[py, px]
        tgt = areaP[ds] / areaP[ds].sum() * n_
        S = seat[ds]; d2 = (xx[:, None] - S[None, :, 0]) ** 2 + (yy[:, None] - S[None, :, 1]) ** 2; w_ = np.zeros(len(ds))
        for it in range(300):
            lb = np.argmin(d2 - w_[None, :], axis=1); cn = np.bincount(lb, minlength=len(ds)).astype(float)
            w_ += (tgt - cn) / max(n_, 1) * 18 * n_ ** 0.5 * 0.6
        Dm[py, px] = np.array(ds)[np.argmin(d2 - w_[None, :], axis=1)]
    merge_fragments(Dm, range(36))
    names = [DIST[i][0] for i in range(36)]; terr = {i: DIST[i][3] for i in range(36)}; cty = {i: am.COUNTY[int(dist_county[i])] for i in range(36)}
    # extra provinces: split the largest districts along their long axis (equal halves)
    part_of = {i: i for i in range(36)}; nxt = 36
    for i in sorted(range(36), key=lambda i: -(Dm == i).sum())[:n_split]:
        ys, xs = np.where(Dm == i); pts = np.stack([xs, ys], 1).astype(float); pts -= pts.mean(0)
        ax = np.linalg.svd(pts, full_matrices=False)[2][0]; pr = pts @ ax; half = pr > np.median(pr)
        Dm[ys[half], xs[half]] = nxt; names.append(names[i] + '_2'); terr[nxt] = terr[i]; cty[nxt] = cty[i]; nxt += 1
        names[i] = names[i] + '_1'
    NP_ = nxt; assert NP_ == N, (NP_, N)
    merge_fragments(Dm, range(NP_))
    # dist index -> old id of the same district (before the split naming)
    stem = lambda s: re.sub(r'_[12]$', '', s)

    # ---------------------------------------------------------------- 5. assemble the province raster, merge fragments left in the sea
    img = newp.copy(); mark = -1 - Dm; img[T] = mark[T]
    changed_sea = [p for p in cnt1 if cnt1[p] != cnt0[p]]
    nfr = merge_fragments(img, changed_sea, fallback_neg=True); print('sea fragments merged:', nfr, 'px')
    extra = (img < 0) & ~T
    if extra.any(): T = T | extra; Dm[extra] = -1 - img[extra]; print('enclosed leftovers added to Albania:', int(extra.sum()), 'px')
    cnt2 = collections.Counter(img[img >= 0].ravel().tolist()); Z2 = sorted(p for p in cnt0 if p != 0 and p not in cnt2)
    assert Z2 == Z, ('fragment merge changed the freed ids', set(Z2) ^ set(Z))

    # ---------------------------------------------------------------- 6. ids for the land provinces
    pool = list(Z) + [len(defs) - 17 + k for k in range(max(0, NP_ - len(Z)))]    # mid ids first, then ids of the old tail rows if needed
    stem_i = {i: [j for j in range(36) if DIST[j][0] == stem(names[i])][0] for i in range(NP_)}
    new_id = {}
    for i in range(NP_):
        o = old_by_ascii.get(DIST[stem_i[i]][0])
        if o is not None and o in pool and not names[i].endswith('_2') and o not in new_id.values(): new_id[i] = o
    free = [p for p in pool if p not in new_id.values()]
    for i in range(NP_):
        if i not in new_id: new_id[i] = free.pop(0)
    assert not free and len(set(new_id.values())) == NP_
    final = img.copy()
    for i in range(NP_): final[T & (Dm == i)] = new_id[i]
    assert (final < 0).sum() == 0
    used = set(np.unique(final).tolist()) - {0}; keep_n = max(used) + 1
    assert used == set(range(1, keep_n)), 'definition ids would not be sequential'
    restored_sea = sorted(p for p in old_alb if p < keep_n and p not in new_id.values())   # old Albanian ids that are sea again
    print('definition rows: %d -> %d' % (len(defs), keep_n))
    print('land ids:', sorted(new_id.values())); print('old Albanian ids turned back into sea:', restored_sea)

    # ---------------------------------------------------------------- 7. provinces.bmp + definition.csv
    rowc = {int(r[0]): [int(r[1]), int(r[2]), int(r[3])] for r in defs}
    lutc = np.zeros((keep_n, 3), np.uint8)
    for p in range(keep_n): lutc[p] = rowc[p]
    Image.fromarray(lutc[final]).save(os.path.join(ROOT, 'map/provinces.bmp'), format='BMP')
    is_sea = np.zeros(keep_n, bool); is_land = np.zeros(keep_n, bool)
    seaid = {p for p in range(keep_n) if typ[p] == 'sea' and p not in new_id.values()} | set(restored_sea)
    for p in seaid: is_sea[p] = True
    for p in new_id.values(): is_land[p] = True
    for p in range(1, keep_n):
        if typ[p] == 'land' and p not in old_alb: is_land[p] = True
    sea_px = is_sea[final]; edge_sea = ndi.binary_dilation(sea_px, structure=P8)
    nrows = []; flag_changes = 0
    for r in defs[:keep_n]:
        r = list(r); p = int(r[0])
        if p in new_id.values():
            i = [k for k, v in new_id.items() if v == p][0]; r[4] = 'land'; r[5] = 'true' if (edge_sea & (final == p)).any() else 'false'; r[6] = terr[i]; r[7] = '1'
        elif p in restored_sea:
            r[4] = 'sea'; r[5] = 'false'; r[6] = 'ocean'; r[7] = '0'
        elif r[4] == 'land' and p != 0:
            v = 'true' if (edge_sea & (final == p)).any() else 'false'
            if v != r[5]: flag_changes += 1; r[5] = v
        nrows.append(r)
    print('coastal flags changed on neighbouring land provinces:', flag_changes)
    raw = open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8').read(); first = raw.split('\n')[0]
    with open(os.path.join(ROOT, 'map/definition.csv'), 'w', encoding='utf-8', newline='') as fh:
        if not first[:1].isdigit(): fh.write(first + '\n')
        for r in nrows: fh.write(';'.join(r) + '\n')

    # ---------------------------------------------------------------- 8. heightmap + world_normal
    h = np.array(Image.open(os.path.join(ROOT, 'map/heightmap.bmp'))).astype(float)
    truesea = ~oldalb & ~land0 & ~T
    ix = ndi.distance_transform_edt(~truesea, return_indices=True)[1]
    h_sea = h[ix[0], ix[1]]
    h2 = h.copy(); free_old = oldalb & ~T; h2[free_old] = h_sea[free_old]
    noise = ndi.gaussian_filter(np.random.RandomState(7).randn(*h.shape), 5); noise /= noise.std()
    bh = {'plains': 100, 'hills': 128, 'mountain': 175}; basev = np.zeros(h.shape)
    for i in range(NP_): basev[Dm == i] = bh[terr[i]]
    msk = T
    num = ndi.gaussian_filter(np.where(msk, basev, 0.0), 14); den = ndi.gaussian_filter(msk.astype(float), 14)
    sm = np.where(msk, num / np.maximum(den, 1e-6), 0); amp = np.where(sm > 140, 28, np.where(sm > 112, 14, 4))
    alt = np.clip(sm + noise * amp, 96, 255)
    w2 = np.clip(ndi.distance_transform_edt(~land0) / 22.0, 0, 1)
    nbh = ndi.gaussian_filter(np.where(land0, h, 0.0), 10) / np.maximum(ndi.gaussian_filter(land0.astype(float), 10), 1e-6)
    alt = np.where(msk, w2 * alt + (1 - w2) * np.clip(nbh, 96, 255), h)
    ctl = np.clip(ndi.distance_transform_edt(msk) / 18.0, 0, 1)
    alt = np.where(msk, np.clip(96 + (alt - 96) * np.maximum(ctl, 0.25), 96, 255), alt)
    h2[msk] = np.round(alt[msk])
    Image.fromarray(h2.astype(np.uint8), 'L').save(os.path.join(ROOT, 'map/heightmap.bmp'), format='BMP')
    nm = np.array(Image.open(os.path.join(ROOT, 'map/world_normal.bmp')).convert('RGB')).astype(float)
    gy, gx = np.gradient(ndi.gaussian_filter(h, 1.2)); mm = land0
    kx = ((nm[..., 0][mm] - 127.5) * gx[mm]).sum() / (gx[mm] ** 2).sum(); ky = ((nm[..., 1][mm] - 127.5) * gy[mm]).sum() / (gy[mm] ** 2).sum()
    gy2, gx2 = np.gradient(ndi.gaussian_filter(h2, 1.2)); band = ndi.binary_dilation(T | oldalb, iterations=3)
    nm2 = nm.copy(); nm2[..., 0][band] = np.clip(127.5 + kx * gx2[band], 0, 255); nm2[..., 1][band] = np.clip(127.5 + ky * gy2[band], 0, 255)
    nx = (nm2[..., 0][band] - 127.5) / 127.5; ny = (nm2[..., 1][band] - 127.5) / 127.5
    nm2[..., 2][band] = np.clip(127.5 + 127.5 * np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)), 0, 255)
    Image.fromarray(nm2.astype(np.uint8), 'RGB').save(os.path.join(ROOT, 'map/world_normal.bmp'), format='BMP')

    # ---------------------------------------------------------------- 9. text files
    PROV = []
    for i in range(NP_):
        m = final == new_id[i]; x, y = pole(m); ys, xs = np.where(m)
        PROV.append(dict(i=i, id=new_id[i], ascii=names[i], stem=DIST[stem_i[i]][0], county=cty[i], terrain=terr[i], area=int(m.sum()), px=(x, y), mask=m))
    ids_land = set(new_id.values()); affected = ids_land | set(restored_sea)
    # strategic regions
    t = rd('map/strategicregions/2_adriatic.txt'); m_ = re.search(r'(provinces\s*=\s*\{)([^}]*)(\})', t)
    s2 = sorted((set(int(x) for x in m_.group(2).split()) | set(restored_sea)) - ids_land)
    wr('map/strategicregions/2_adriatic.txt', t[:m_.start(2)] + '\n        ' + ' '.join(map(str, s2)) + '\n    ' + t[m_.end(2):])
    t = rd('map/strategicregions/3_albania.txt'); m_ = re.search(r'(provinces\s*=\s*\{)([^}]*)(\})', t)
    wr('map/strategicregions/3_albania.txt', t[:m_.start(2)] + '\n        ' + ' '.join(str(p) for p in sorted(ids_land)) + '\n    ' + t[m_.end(2):])
    # states
    main_of = {}
    for cname, sid in STATE.items():
        provs = [p for p in PROV if p['county'] == cname]; assert provs, cname
        cand = [p for p in provs if p['stem'] == MAIN[cname]]
        if len(cand) > 1:
            sj = [j for j in range(36) if DIST[j][0] == MAIN[cname]][0]; sx, sy = seat[sj]
            cand = [min(cand, key=lambda p: (p['px'][0] - sx) ** 2 + (p['px'][1] - sy) ** 2)]
        mainp = cand[0] if cand else max(provs, key=lambda p: p['area']); main_of[cname] = mainp
        fn = 'history/states/%d_state_%d.txt' % (sid, sid); t = rd(fn)
        t = re.sub(r'(provinces\s*=\s*\{)[^}]*(\})', lambda m: m.group(1) + '\n        ' + ' '.join(str(p['id']) for p in sorted(provs, key=lambda p: p['id'])) + '\n    ' + m.group(2), t, count=1)
        t = re.sub(r'(victory_points\s*=\s*\{\s*)\d+(\s+\d+)', lambda m: m.group(1) + str(mainp['id']) + m.group(2), t, count=1)
        wr(fn, t)
    # OOB
    t = rd('history/units/ALB_OOB.txt'); order = list(STATE); it = iter(order)
    t = re.sub(r'location\s*=\s*\d+', lambda m: 'location = %d' % main_of[next(it)]['id'], t); wr('history/units/ALB_OOB.txt', t)
    # VP names
    for lang, idx in (('english', 0), ('russian', 1)):
        fn = 'localisation/replace/YGwar_albania_names_l_%s.yml' % lang; t = rd(fn)
        lines = [l for l in t.split('\n') if l.strip() and 'VICTORY_POINTS_' not in l]
        for cname, sid in STATE.items(): lines.append(' VICTORY_POINTS_%d:0 "%s"' % (main_of[cname]['id'], VPNAME[sid][idx]))
        wr(fn, '\n'.join(lines) + '\n')

    # positions + unitstacks
    touched = {p for p in cnt2 if cnt2[p] != cnt0.get(p, 0)} | affected
    newpos = {}
    for p in sorted(touched):
        x, y = pole(final == p); newpos[p] = (x + 0.5, 2048 - (y + 0.5))
    lines = [l for l in rd('map/positions.txt').split('\n') if l.strip()]; kept = []; seen = set()
    for l in lines:
        p = int(l.split(';')[0])
        if p in affected or p >= keep_n: continue
        if p in touched:
            f = l.split(';'); xi, yi = int(float(f[1])), int(2048 - float(f[3]))
            if final[min(max(yi, 0), 2047), min(max(xi, 0), 2047)] != p: f[1] = '%.2f' % newpos[p][0]; f[3] = '%.2f' % newpos[p][1]; l = ';'.join(f)
        kept.append(l)
    for p in sorted(affected): kept.append('%d;%.2f;0.00;%.2f;0.00;0' % (p, newpos[p][0], newpos[p][1]))
    kept.sort(key=lambda l: int(l.split(';')[0])); wr('map/positions.txt', '\n'.join(kept) + '\n')
    lines = [l for l in rd('map/unitstacks.txt').split('\n') if l.strip()]; kept = []
    for l in lines:
        f = l.split(';'); p = int(f[0])
        if p in affected or p >= keep_n: continue
        if p in touched:
            xi, yi = int(float(f[2])), int(2048 - float(f[4]))
            if final[min(max(yi, 0), 2047), min(max(xi, 0), 2047)] != p: f[2] = '%.2f' % newpos[p][0]; f[4] = '%.2f' % (newpos[p][1] + 1.0); l = ';'.join(f)
        kept.append(l)
    for p in sorted(affected):
        for t_ in range(39): kept.append('%d;%d;%.2f;9.50;%.2f;0.00;0.00' % (p, t_, newpos[p][0], newpos[p][1]))
    kept.sort(key=lambda l: (int(l.split(';')[0]), int(l.split(';')[1]))); wr('map/unitstacks.txt', '\n'.join(kept) + '\n')

    # buildings: drop Albanian rows and rows pointing at sea provinces that are land now, regenerate Albania
    seaset = set(int(p) for p in np.where(is_sea)[0]); coast = ndi.binary_dilation(sea_px, structure=P8)
    COUNT = {'arms_factory': 6, 'industrial_complex': 7, 'supply_node': 5, 'anti_air_building': 4, 'bunker': 4, 'special_project_facility_spawn': 4,
             'air_base': 2, 'synthetic_refinery': 2, 'fuel_silo': 2, 'radar_station': 2, 'rocket_site': 3, 'nuclear_reactor': 3, 'stronghold_network': 1,
             'rocket_site_spawn': 1, 'nuclear_reactor_spawn': 1}
    NAVAL = {'naval_base_spawn': 2, 'floating_harbor': 1, 'naval_supply_hub': 1, 'naval_headquarters': 1, 'coastal_bunker': 2, 'dockyard': 1, 'naval_base': 1}
    kept = []; dropped = 0
    for l in [l for l in rd('map/buildings.txt').split('\n') if l.strip()]:
        p = l.split(';')
        if len(p) >= 7 and p[0].isdigit() and (121 <= int(p[0]) <= 132): continue
        if len(p) >= 7 and p[6].isdigit() and int(p[6]) in ids_land: dropped += 1; continue
        kept.append(l)
    rows = []
    for cname, sid in STATE.items():
        smask = np.zeros(h.shape, bool)
        for p in PROV:
            if p['county'] == cname: smask |= p['mask']
        inner = ndi.binary_erosion(smask, iterations=4); ys, xs = np.where(inner if inner.sum() > 200 else smask)
        def pick(n, my, mx):
            sel = rng.choice(len(my), size=min(n, len(my)), replace=False); return [(int(mx[k]), int(my[k])) for k in sel]
        for ty, n in COUNT.items():
            for (x, y) in pick(n, ys, xs): rows.append('%d;%s;%.2f;%.2f;%.2f;%.2f;0' % (sid, ty, x, max(9.5, h2[y, x] / 10.0), 2048 - y, rng.uniform(0, 6.28)))
        cm = smask & coast
        if cm.any():
            cy_, cx_ = np.where(cm)
            for ty, n in NAVAL.items():
                for (x, y) in pick(n, cy_, cx_):
                    seap = 0
                    if ty in ('naval_base_spawn', 'floating_harbor', 'naval_base'):
                        win = final[max(0, y - 2):y + 3, max(0, x - 2):x + 3]; cand = [v for v in win.ravel().tolist() if v in seaset]
                        seap = collections.Counter(cand).most_common(1)[0][0] if cand else 0
                    rows.append('%d;%s;%.2f;9.50;%.2f;%.2f;%d' % (sid, ty, x, 2048 - y, -rng.uniform(0, 3.14), seap))
    wr('map/buildings.txt', '\n'.join(kept + rows) + '\n')
    print('buildings: other-state rows dropped (sea province now land): %d, Albanian rows: %d' % (dropped, len(rows)))

    # supply nodes, railways, airports
    tir = next(p for p in PROV if p['stem'] == 'Tirane')['id']; dur = next(p for p in PROV if p['stem'] == 'Durres')['id']
    old_ids = set(old_alb)
    sn = [l for l in rd('map/supply_nodes.txt').split('\n') if l.strip() and not (l.split()[0] == '1' and len(l.split()) == 2 and int(l.split()[1]) in old_ids)]
    wr('map/supply_nodes.txt', '\n'.join(sn + ['1 %d' % tir, '1 %d' % dur]) + '\n')
    adj = collections.defaultdict(set)
    for sl_a, sl_b in ((final[:, :-1], final[:, 1:]), (final[:-1, :], final[1:, :])):
        mm = (sl_a != sl_b)
        for u, v in set(zip(sl_a[mm].tolist(), sl_b[mm].tolist())):
            if u in ids_land and v in ids_land: adj[u].add(v); adj[v].add(u)
    nm2id = {}
    for p in PROV: nm2id.setdefault(p['stem'], []).append(p['id'])
    def path(src, dst):
        s = min(nm2id[src]); dd = set(nm2id[dst]); prev = {s: None}; q = collections.deque([s]); end = None
        while q:
            u = q.popleft()
            if u in dd: end = u; break
            for v in sorted(adj[u]):
                if v not in prev: prev[v] = u; q.append(v)
        out = []; u = end
        while u is not None: out.append(u); u = prev[u]
        return out[::-1]
    def chain(ns):
        seq = []
        for s_, d_ in zip(ns, ns[1:]):
            p_ = path(s_, d_); seq += p_ if not seq else p_[1:]
        return seq
    rail_old = [l for l in rd('map/railways.txt').split('\n') if l.strip() and not all(int(x) in old_ids for x in l.split()[2:])]
    rail = []
    for lvl, ns in ((3, ['Durres', 'Tirane', 'Elbasan', 'Librazhd', 'Pogradec']), (2, ['Durres', 'Kavaje', 'Lushnje', 'Fier', 'Vlore']), (2, ['Durres', 'Kurbin', 'Lezhe', 'Shkoder']), (1, ['Fier', 'Berat', 'Kucove'])):
        try: ch = chain(ns); rail.append('%d %d %s' % (lvl, len(ch), ' '.join(map(str, ch))))
        except Exception as ex_: print('railway skipped', ns, ex_)
    wr('map/railways.txt', '\n'.join(rail_old + rail) + '\n')
    ap = [l for l in rd('map/airports.txt').split('\n') if l.strip() and not l.startswith('126 =')]
    wr('map/airports.txt', '\n'.join(ap + ['126 = { %d }' % tir]) + '\n')

    # tool metadata
    meta = [dict(id=p['id'], name=am.NAMES[[j for j in range(36) if DIST[j][0] == p['stem']][0]], ascii=p['ascii'], seat=DIST[stem_i[p['i']]][1], county=p['county'],
                 terrain=p['terrain'], coastal=bool((edge_sea & p['mask']).any()), cx=p['px'][0], cy=p['px'][1], area=p['area'], rgb=rowc[p['id']]) for p in PROV]
    json.dump(dict(provinces=meta, freed_sea_ids=Z, first_new_id=keep_n), open(os.path.join(IN, 'provinces_meta.json'), 'w'), ensure_ascii=False, indent=1)
    rast = np.full(final.shape, -1, np.int16)
    for j, p in enumerate(PROV): rast[p['mask']] = j
    np.save(os.path.join(IN, 'province_raster.npy'), rast)
    print('done: %d land provinces in 12 states, %d definition rows' % (len(PROV), len(nrows)))


if __name__ == '__main__':
    main()
