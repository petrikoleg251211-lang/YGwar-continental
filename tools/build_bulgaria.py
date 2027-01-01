#!/usr/bin/env python3
"""YGwar v29 - add Bulgaria (tag BUL). Run once from the mod root:  python tools/build_bulgaria.py
Canvas grows 2048 -> 3328 px to the east (height unchanged, so no row shifts). 28 oblasts -> states 153..180, ~250 provinces (k-means inside each oblast).
Also writes: tag/colour/country/history BUL, leader, flags, cores, localisation en/ru. No focus tree / AI / MIO (kept minimal like HUN in v26e)."""
import os, sys, re, csv, json, shutil, collections
import numpy as np
from PIL import Image
import scipy.ndimage as ndi

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
rng = np.random.RandomState(29)
W0, H = 2048, 2560; W1 = 3328
SCALE, PX, PY = 0.83, 1816, 1210            # placement of the oblast picture on the canvas (found by fitting against SER/MAC)
SEA_T, BG_T = 20000, 40000
P8 = np.ones((3, 3), bool)
TARGET = 250

# state_id order -> (key, en, ru, pop_k, seat_en, vp, seat_ru, resources, buildings, category, base terrain)
ST = [
 ('Sofia City', 'Sofia City', 'София-град', 1190, 'Sofia', 25, 'Sofia', 'София', {'steel': 6}, dict(infrastructure=4, industrial_complex=4, arms_factory=2), 'large_city', 'plains'),
 ('Sofia', 'Sofia Province', 'Софийская область', 300, 'Botevgrad', 4, 'Botevgrad', 'Ботевград', {}, dict(infrastructure=3, industrial_complex=1), 'town', 'hills'),
 ('Pernik', 'Pernik', 'Перник', 180, 'Pernik', 5, 'Pernik', 'Перник', {'steel': 4}, dict(infrastructure=3, industrial_complex=2, arms_factory=1), 'large_town', 'hills'),
 ('Kyustendil', 'Kyustendil', 'Кюстендил', 180, 'Kyustendil', 3, 'Kyustendil', 'Кюстендил', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'mountain'),
 ('Blagoevgrad', 'Blagoevgrad', 'Благоевград', 340, 'Blagoevgrad', 4, 'Blagoevgrad', 'Благоевград', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'mountain'),
 ('Pazardzhik', 'Pazardzhik', 'Пазарджик', 310, 'Pazardzhik', 4, 'Pazardzhik', 'Пазарджик', {}, dict(infrastructure=3, industrial_complex=1), 'town', 'plains'),
 ('Plovdiv', 'Plovdiv', 'Пловдив', 760, 'Plovdiv', 10, 'Plovdiv', 'Пловдив', {}, dict(infrastructure=4, industrial_complex=3, arms_factory=1), 'large_town', 'plains'),
 ('Smolyan', 'Smolyan', 'Смолян', 150, 'Smolyan', 3, 'Smolyan', 'Смолян', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'mountain'),
 ('Kardzhali', 'Kardzhali', 'Кырджали', 190, 'Kardzhali', 3, 'Kardzhali', 'Кърджали', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'hills'),
 ('Haskovo', 'Haskovo', 'Хасково', 280, 'Haskovo', 4, 'Haskovo', 'Хасково', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'plains'),
 ('Stara Zagora', 'Stara Zagora', 'Стара-Загора', 380, 'Stara Zagora', 5, 'Stara Zagora', 'Стара-Загора', {}, dict(infrastructure=3, industrial_complex=2), 'large_town', 'plains'),
 ('Yambol', 'Yambol', 'Ямбол', 190, 'Yambol', 3, 'Yambol', 'Ямбол', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'plains'),
 ('Sliven', 'Sliven', 'Сливен', 230, 'Sliven', 4, 'Sliven', 'Сливен', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'hills'),
 ('Burgas', 'Burgas', 'Бургас', 440, 'Burgas', 8, 'Burgas', 'Бургас', {}, dict(infrastructure=3, industrial_complex=2, dockyard=1), 'large_town', 'plains'),
 ('Varna', 'Varna', 'Варна', 470, 'Varna', 9, 'Varna', 'Варна', {}, dict(infrastructure=3, industrial_complex=2, dockyard=2), 'large_town', 'plains'),
 ('Dobrich', 'Dobrich', 'Добрич', 220, 'Dobrich', 3, 'Dobrich', 'Добрич', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'plains'),
 ('Shumen', 'Shumen', 'Шумен', 220, 'Shumen', 3, 'Shumen', 'Шумен', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'hills'),
 ('Targovishte', 'Targovishte', 'Търговище', 130, 'Targovishte', 3, 'Targovishte', 'Търговище', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'hills'),
 ('Razgrad', 'Razgrad', 'Разград', 190, 'Razgrad', 3, 'Razgrad', 'Разград', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'plains'),
 ('Silistra', 'Silistra', 'Силистра', 160, 'Silistra', 3, 'Silistra', 'Силистра', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'plains'),
 ('Ruse', 'Ruse', 'Русе', 280, 'Ruse', 6, 'Ruse', 'Русе', {}, dict(infrastructure=3, industrial_complex=2), 'large_town', 'plains'),
 ('Veliko Tarnovo', 'Veliko Tarnovo', 'Велико-Тырново', 330, 'Veliko Tarnovo', 4, 'Veliko Tarnovo', 'Велико-Търново', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'hills'),
 ('Gabrovo', 'Gabrovo', 'Габрово', 170, 'Gabrovo', 3, 'Gabrovo', 'Габрово', {}, dict(infrastructure=2, industrial_complex=2), 'town', 'mountain'),
 ('Lovech', 'Lovech', 'Ловеч', 190, 'Lovech', 3, 'Lovech', 'Ловеч', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'hills'),
 ('Pleven', 'Pleven', 'Плевен', 370, 'Pleven', 5, 'Pleven', 'Плевен', {}, dict(infrastructure=3, industrial_complex=2), 'large_town', 'plains'),
 ('Vratsa', 'Vratsa', 'Враца', 270, 'Vratsa', 4, 'Vratsa', 'Враца', {}, dict(infrastructure=2, industrial_complex=1), 'town', 'hills'),
 ('Montana', 'Montana', 'Монтана', 220, 'Montana', 3, 'Montana', 'Монтана', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'hills'),
 ('Vidin', 'Vidin', 'Видин', 150, 'Vidin', 3, 'Vidin', 'Видин', {}, dict(infrastructure=1, industrial_complex=1), 'rural', 'plains'),
]
SID0 = 153; STATES = list(range(SID0, SID0 + len(ST))); CAP = SID0
# Stara Planina ridge (picture coordinates) - provinces near it become mountains
RIDGE = [(170, 300), (330, 340), (480, 400), (600, 420), (700, 400), (800, 390), (900, 430), (1000, 420), (1150, 400), (1280, 380)]


def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8', errors='ignore').read()
def wr(rel, t):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(t)
def bbox(m, pad=2):
    ys, xs = np.nonzero(m); return max(ys.min() - pad, 0), min(ys.max() + pad + 1, m.shape[0]), max(xs.min() - pad, 0), min(xs.max() + pad + 1, m.shape[1])
def pole(mask):
    y0, y1, x0, x1 = bbox(mask, 1); sub = np.pad(mask[y0:y1, x0:x1], 1)
    d = ndi.distance_transform_edt(sub); y, x = np.unravel_index(d.argmax(), d.shape); return int(x - 1 + x0), int(y - 1 + y0)


def kmeans(pts, k, iters=25):
    c = pts[rng.choice(len(pts), 1)]
    for _ in range(k - 1):                                   # k-means++ seeding
        d = ((pts[:, None, :] - c[None]) ** 2).sum(2).min(1); c = np.vstack([c, pts[rng.choice(len(pts), 1, p=d / d.sum())]])
    for _ in range(iters):
        a = ((pts[:, None, :] - c[None]) ** 2).sum(2).argmin(1)
        c = np.array([pts[a == i].mean(0) if (a == i).any() else c[i] for i in range(k)])
    return c


def main():
    if 'BUL =' in rd('common/country_tags/YGwar_tags.txt'): sys.exit('BUL already present')
    BK = '/tmp/_bulgaria_backup'
    for rel in ('map/provinces.bmp', 'map/definition.csv', 'map/heightmap.bmp', 'map/world_normal.bmp', 'map/terrain.bmp', 'map/rivers.bmp', 'map/trees.bmp', 'map/cities.bmp', 'map/positions.txt', 'map/unitstacks.txt',
                'map/buildings.txt', 'map/supply_nodes.txt', 'map/railways.txt', 'map/airports.txt', 'map/supplyareas/00_supplyareas.txt', 'common/country_tags/YGwar_tags.txt', 'common/countries/colors.txt',
                'common/characters/YGwar_leaders.txt', 'common/scripted_effects/YGwar_core_effects.txt'):
        os.makedirs(os.path.dirname(os.path.join(BK, rel)), exist_ok=True); shutil.copy(os.path.join(ROOT, rel), os.path.join(BK, rel))
    Z = np.load(os.path.join(HERE, 'bulgaria_inputs.npz')); lab0 = Z['lab']; names0 = list(Z['names'])
    assert sorted(names0) == sorted(s[0] for s in ST)
    # ------------------------------------------------------------ old map
    defs = [r for r in csv.reader(open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8'), delimiter=';') if len(r) >= 8 and r[0].isdigit()]
    assert [int(r[0]) for r in defs] == list(range(len(defs)))
    NOLD = len(defs); typ = {int(r[0]): r[4] for r in defs}; rowc = {int(r[0]): [int(r[1]), int(r[2]), int(r[3])] for r in defs}
    im = np.array(Image.open(os.path.join(ROOT, 'map/provinces.bmp')).convert('RGB')); assert im.shape[:2] == (H, W0)
    key = (im[..., 0].astype(np.int64) << 16) | (im[..., 1].astype(np.int64) << 8) | im[..., 2]
    col2id = {(c[0] << 16) | (c[1] << 8) | c[2]: i for i, c in rowc.items()}
    lk = np.array(sorted(col2id)); li = np.array([col2id[k] for k in lk]); pid_old = li[np.searchsorted(lk, key)].astype(np.int32); del im, key
    old_sea = {p for p in range(1, NOLD) if typ[p] == 'sea'}
    land_old = np.isin(pid_old, [p for p in range(1, NOLD) if typ[p] == 'land'])
    # ------------------------------------------------------------ oblast map placed on the canvas
    h0, w0 = int(lab0.shape[0] * SCALE), int(lab0.shape[1] * SCALE)
    lab = np.zeros((H, W1), np.uint8); lab[PY:PY + h0, PX:PX + w0] = np.array(Image.fromarray(lab0).resize((w0, h0), Image.NEAREST))
    lab[:, :W0][land_old] = 0                                        # existing land (SER/MAC/...) wins on overlaps
    bl = lab > 0
    lab_sm = ndi.binary_opening(bl, structure=P8, iterations=1)       # drop 1-px whiskers
    lab[~lab_sm] = 0
    # keep only the largest piece of every oblast
    for o in range(1, lab.max() + 1):
        m = lab == o; l_, n_ = ndi.label(m)
        if n_ > 1:
            s_ = ndi.sum(m, l_, range(1, n_ + 1)); keepk = int(np.argmax(s_)) + 1; lab[m & (l_ != keepk)] = 0
    area = {o: int((lab == o).sum()) for o in range(1, lab.max() + 1)}; tot = sum(area.values()); print('Bulgaria px', tot, 'oblast px min/max', min(area.values()), max(area.values()))
    # ------------------------------------------------------------ provinces inside each oblast
    nprov = {o: max(3, int(round(TARGET * area[o] / tot))) for o in area}; print('provinces:', sum(nprov.values()))
    Bl = np.full((H, W1), -1, np.int32); oblast_of = {}; next_l = 0
    for o in sorted(area):
        ys, xs = np.nonzero(lab == o); sel = np.arange(0, len(ys), 3)
        pts = np.stack([ys[sel], xs[sel]], 1).astype(float); cen = kmeans(pts, nprov[o])
        a = np.empty(len(ys), np.int32)
        for i in range(0, len(ys), 20000):
            P = np.stack([ys[i:i + 20000], xs[i:i + 20000]], 1).astype(float); a[i:i + 20000] = ((P[:, None, :] - cen[None]) ** 2).sum(2).argmin(1)
        for k in range(nprov[o]): Bl[ys[a == k], xs[a == k]] = next_l + k; oblast_of[next_l + k] = o
        next_l += nprov[o]
    hole = ndi.binary_fill_holes(Bl >= 0) & (Bl < 0)
    if hole.any():
        ix_ = ndi.distance_transform_edt(Bl < 0, return_indices=True)[1]; Bl[hole] = Bl[ix_[0][hole], ix_[1][hole]]
    # contiguity inside the oblast + minimum size
    def frag_fix(Bl):
        changed = 0
        for l in range(next_l):
            m = Bl == l
            if not m.any(): continue
            lb, n_ = ndi.label(m)
            if n_ <= 1: continue
            s_ = ndi.sum(m, lb, range(1, n_ + 1)); keepk = int(np.argmax(s_)) + 1
            for k in range(1, n_ + 1):
                if k == keepk: continue
                fm = lb == k; y0, y1, x0, x1 = bbox(fm, 2); sub = Bl[y0:y1, x0:x1]; f = fm[y0:y1, x0:x1]
                nb = sub[ndi.binary_dilation(f) & ~f]; nb = nb[(nb >= 0) & (nb != l)]
                nb = nb[[oblast_of[int(v)] == oblast_of[l] for v in nb]] if len(nb) else nb
                if len(nb): v, c = np.unique(nb, return_counts=True); Bl[y0:y1, x0:x1][f] = v[c.argmax()]; changed += 1
        return changed
    for it in range(4):
        if not frag_fix(Bl): break
    small = [l for l in range(next_l) if 0 < (Bl == l).sum() < 120]
    for l in small:
        fm = Bl == l; y0, y1, x0, x1 = bbox(fm, 2); sub = Bl[y0:y1, x0:x1]; f = fm[y0:y1, x0:x1]
        nb = sub[ndi.binary_dilation(f) & ~f]; nb = nb[(nb >= 0) & (nb != l)]
        if len(nb): v, c = np.unique(nb, return_counts=True); Bl[y0:y1, x0:x1][f] = v[c.argmax()]
    holes = ndi.binary_fill_holes(Bl >= 0) & (Bl < 0)
    if holes.any():
        ix_ = ndi.distance_transform_edt(Bl < 0, return_indices=True)[1]; Bl[holes] = Bl[ix_[0][holes], ix_[1][holes]]; print('holes filled:', int(holes.sum()))
    bg_labels = sorted(int(v) for v in np.unique(Bl[Bl >= 0])); print('Bulgarian provinces after cleanup:', len(bg_labels))
    # ------------------------------------------------------------ canvas
    img = np.full((H, W1), -1, np.int32); img[:, :W0] = pid_old
    Y, X = np.mgrid[0:H, 0:W1]; cellkey = (Y // 64) * 100 + X // 64
    new = img < 0; img[new] = SEA_T + cellkey[new]
    cnt0 = collections.Counter(img.ravel().tolist())
    T = Bl >= 0; img[T] = BG_T + Bl[T]
    def issea(v): return (v in old_sea) or (SEA_T <= v < BG_T)
    def merge_into_neighbour(frag_mask, p, sea_first=True):
        y0, y1, x0, x1 = bbox(frag_mask, 2); sub = img[y0:y1, x0:x1]; fm = frag_mask[y0:y1, x0:x1]
        nb = sub[ndi.binary_dilation(fm) & ~fm]; nb = nb[nb != p]
        if not len(nb): return 0
        if sea_first:
            s = [v for v in nb.tolist() if issea(v)]
            if s: nb = np.array(s)
        v, c = np.unique(nb, return_counts=True); img[y0:y1, x0:x1][fm] = v[c.argmax()]; return int(fm.sum())
    cnt1 = collections.Counter(img.ravel().tolist())
    for p in sorted(k for k in cnt1 if issea(k)):
        if cnt1[p] < 80 and cnt0.get(p, 0) >= 500: print('sliver merged:', p, cnt1[p], 'of', cnt0[p]); merge_into_neighbour(img == p, p)
    cnt1 = collections.Counter(img.ravel().tolist()); moved = 0
    changed = [p for p in cnt1 if issea(p) and cnt1[p] != cnt0.get(p, 0)]
    for it in range(3):
        for p in changed:
            m = img == p
            if not m.any(): continue
            lb, n_ = ndi.label(m)
            if n_ <= 1: continue
            s_ = ndi.sum(m, lb, range(1, n_ + 1)); keepk = int(np.argmax(s_)) + 1
            for k in range(1, n_ + 1):
                if k != keepk: moved += merge_into_neighbour(lb == k, p)
    print('sea fragments merged:', moved, 'px')
    cnt2 = collections.Counter(img.ravel().tolist())
    for p in sorted(k for k in cnt2 if issea(k) and cnt2[k] < 120 and cnt2[k] < cnt0.get(k, 0)):
        print('late sliver merged:', p, cnt2[p], 'of', cnt0[p]); merge_into_neighbour(img == p, p)
    # wrap-around: a sea province that touched both x=0 and x=2047 is now split by the new band -> keep the larger piece (handled above), X-crossings next
    def xcross():
        e = np.concatenate([img, img[:, :1]], axis=1); a, b, c, d = e[:-1, :-1], e[:-1, 1:], e[1:, :-1], e[1:, 1:]
        return e, (a != b) & (a != c) & (a != d) & (b != c) & (b != d) & (c != d)
    def xcross_f(arr):
        e = np.concatenate([arr, arr[:, :1]], axis=1); a, b, c, d = e[:-1, :-1], e[:-1, 1:], e[1:, :-1], e[1:, 1:]
        return e, (a != b) & (a != c) & (a != d) & (b != c) & (b != d) & (c != d)
    for it in range(30):
        e, bad = xcross(); ys, xs = np.nonzero(bad)
        if not len(ys): break
        cc = collections.Counter(img.ravel().tolist())
        for y, x in zip(ys.tolist(), xs.tolist()):
            cand = [((y, x), e[y, x + 1]), ((y, x + 1), e[y + 1, x + 1]), ((y + 1, x), e[y, x]), ((y + 1, x + 1), e[y + 1, x])]
            (py, px), v = max(cand, key=lambda t: cc[img[t[0][0], t[0][1] % W1]]); img[py, px % W1] = v
        print('x-crossings fixed:', len(ys))
    assert not xcross()[1].any()
    # ------------------------------------------------------------ ids
    used_old = set(np.unique(img[img < SEA_T]).tolist()) - {0}
    freed = sorted(p for p in old_sea if p not in used_old)
    sea_cells = sorted(int(v) for v in np.unique(img[(img >= SEA_T) & (img < BG_T)]))
    bg_labels = sorted(int(v) - BG_T for v in np.unique(img[img >= BG_T]))
    print('freed old sea ids: %d, Bulgarian provinces: %d, new sea cells: %d' % (len(freed), len(bg_labels), len(sea_cells)))
    state_idx = {s[0]: i for i, s in enumerate(ST)}; names_of_label = {i + 1: n for i, n in enumerate(names0)}
    cen = {}
    for l in bg_labels: ys, xs = np.nonzero(img == BG_T + l); cen[l] = (ys.mean(), xs.mean())
    bg_labels.sort(key=lambda l: (state_idx[names_of_label[oblast_of[l]]], round(cen[l][0] / 60), cen[l][1]))
    if len(freed) > len(bg_labels): sys.exit('more freed ids than Bulgarian provinces')
    pool = freed + [NOLD + k for k in range(len(bg_labels) - len(freed))]
    land_id = {l: pool[i] for i, l in enumerate(bg_labels)}
    n_extra = len(bg_labels) - len(freed); sea_id = {c: NOLD + n_extra + i for i, c in enumerate(sea_cells)}; K = NOLD + n_extra + len(sea_cells)
    final = img.copy()
    for l, p in land_id.items(): final[img == BG_T + l] = p
    for c, p in sea_id.items(): final[img == c] = p
    assert final.max() == K - 1 and (final >= 0).all() and set(np.unique(final).tolist()) == set(range(1, K)), 'ids not sequential'
    # final pass: every Bulgarian province and every changed sea province must be one connected piece
    land_ids_ = set(land_id.values()); sea_ids_ = set(sea_id.values()) | {p for p in changed if p in used_old}
    for it in range(3):
        moved_ = 0
        for p in sorted(land_ids_ | sea_ids_):
            m = final == p
            if not m.any(): continue
            lb, n_ = ndi.label(m)
            if n_ <= 1: continue
            s_ = ndi.sum(m, lb, range(1, n_ + 1)); keepk = int(np.argmax(s_)) + 1
            for k in range(1, n_ + 1):
                if k == keepk: continue
                fm = lb == k; y0, y1, x0, x1 = bbox(fm, 2); sub = final[y0:y1, x0:x1]; f = fm[y0:y1, x0:x1]
                nb = sub[ndi.binary_dilation(f) & ~f]; nb = nb[nb != p]
                if not len(nb): continue
                same = [v for v in nb.tolist() if (v in land_ids_) == (p in land_ids_)]
                if same: nb = np.array(same)
                v, c = np.unique(nb, return_counts=True); final[y0:y1, x0:x1][f] = v[c.argmax()]; moved_ += int(f.sum())
        print('piece cleanup pass', it, 'moved', moved_, 'px')
        if not moved_: break
    for it in range(30):
        e, bad = xcross_f(final); ys, xs = np.nonzero(bad)
        if not len(ys): break
        cc = collections.Counter(final.ravel().tolist())
        for y, x in zip(ys.tolist(), xs.tolist()):
            cand = [((y, x), e[y, x + 1]), ((y, x + 1), e[y + 1, x + 1]), ((y + 1, x), e[y, x]), ((y + 1, x + 1), e[y + 1, x])]
            (py, px), v = max(cand, key=lambda t: cc[final[t[0][0], t[0][1] % W1]]); final[py, px % W1] = v
        print('late x-crossings fixed:', len(ys))
    taken = {(c[0] << 16) | (c[1] << 8) | c[2] for c in rowc.values()}
    def newcol():
        while True:
            c = rng.randint(1, 256, 3).tolist(); k = (c[0] << 16) | (c[1] << 8) | c[2]
            if k not in taken: taken.add(k); return c
    for p in list(land_id.values()) + list(sea_id.values()):
        if p >= NOLD: rowc[p] = newcol()
    lutc = np.zeros((K, 3), np.uint8)
    for p in range(K): lutc[p] = rowc[p]
    Image.fromarray(lutc[final]).save(os.path.join(ROOT, 'map/provinces.bmp'), format='BMP')
    # ------------------------------------------------------------ terrain per province
    def ridge_dist(py_, px_):
        u, v = (px_ - PX) / SCALE, (py_ - PY) / SCALE; return min(np.hypot(u - a, v - b) for a, b in RIDGE)
    terr = {}
    for l in bg_labels:
        o = oblast_of[l]; sidx = state_idx[names_of_label[o]]; t = ST[sidx][11]
        if ridge_dist(*cen[l]) < 70 and ST[sidx][0] not in ('Pazardzhik', 'Plovdiv', 'Stara Zagora', 'Yambol', 'Haskovo', 'Burgas', 'Varna', 'Dobrich', 'Ruse', 'Silistra', 'Razgrad'): t = 'mountain'
        if ST[sidx][0] in ('Smolyan', 'Blagoevgrad', 'Kyustendil') and rng.rand() < 0.25: t = 'forest' if ST[sidx][0] == 'Smolyan' else t
        terr[l] = t
    big_sofia = max([l for l in bg_labels if names_of_label[oblast_of[l]] == 'Sofia City'], key=lambda l: (final == land_id[l]).sum()); terr[big_sofia] = 'urban'
    print('terrain:', collections.Counter(terr.values()))
    # ------------------------------------------------------------ definition.csv
    is_sea = np.zeros(K, bool)
    for p in range(1, K):
        if (p in old_sea and p in used_old) or p in sea_id.values(): is_sea[p] = True
    edge_sea = ndi.binary_dilation(is_sea[final], structure=P8); land_set = set(land_id.values()); flag = {}
    for p in range(1, K):
        if is_sea[p]: continue
        m = final == p; y0, y1, x0, x1 = bbox(m, 2); flag[p] = bool((edge_sea[y0:y1, x0:x1] & m[y0:y1, x0:x1]).any())
    rows = [list(defs[0])]; flips = 0; inv_land = {v: k for k, v in land_id.items()}
    for p in range(1, K):
        c = rowc[p]
        if p in land_set: rows.append([str(p), *map(str, c), 'land', 'true' if flag[p] else 'false', terr[inv_land[p]], '1'])
        elif is_sea[p]: rows.append([str(p), *map(str, c), 'sea', 'false', 'ocean', '0'])
        else:
            r = list(defs[p]); v = 'true' if flag[p] else 'false'
            if v != r[5]: flips += 1; r[5] = v
            rows.append(r)
    print('coastal flags changed on old land provinces:', flips)
    raw = open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8').read().split('\n')[0]
    with open(os.path.join(ROOT, 'map/definition.csv'), 'w', encoding='utf-8', newline='') as fh:
        if not raw[:1].isdigit(): fh.write(raw + '\n')
        for r in rows: fh.write(';'.join(r) + '\n')
    # ------------------------------------------------------------ bitmaps (canvas widened to the east)
    def padP(fn, fill):
        o = Image.open(os.path.join(ROOT, fn)); a = np.array(o); n = np.full((H, W1), fill, a.dtype); n[:, :W0] = a
        r = Image.fromarray(n, 'P'); r.putpalette(o.getpalette()); r.save(os.path.join(ROOT, fn), format='BMP')
    padP('map/terrain.bmp', 0); padP('map/rivers.bmp', 255); padP('map/trees.bmp', 0); padP('map/cities.bmp', 0)
    h_old = np.array(Image.open(os.path.join(ROOT, 'map/heightmap.bmp'))).astype(float); h = np.zeros((H, W1)); h[:, :W0] = h_old
    lnd = np.zeros((H, W1), bool); lnd[:, :W0] = land_old
    noise = ndi.gaussian_filter(np.random.RandomState(7).randn(H, W1), 5); noise /= noise.std()
    Dm = np.full((H, W1), -1, int)
    for l in bg_labels: Dm[final == land_id[l]] = l
    bh = {'plains': 100, 'hills': 128, 'mountain': 175, 'urban': 100, 'forest': 135}; basev = np.zeros((H, W1))
    for l in bg_labels: basev[Dm == l] = bh[terr[l]]
    msk = Dm >= 0
    num = ndi.gaussian_filter(np.where(msk, basev, 0.0), 14); den = ndi.gaussian_filter(msk.astype(float), 14)
    sm = np.where(msk, num / np.maximum(den, 1e-6), 0); amp = np.where(sm > 140, 28, np.where(sm > 112, 14, 4))
    alt = np.clip(sm + noise * amp, 96, 255)
    w2 = np.clip(ndi.distance_transform_edt(~lnd) / 22.0, 0, 1)
    nbh = ndi.gaussian_filter(np.where(lnd, h, 0.0), 10) / np.maximum(ndi.gaussian_filter(lnd.astype(float), 10), 1e-6)
    alt = np.where(msk, w2 * alt + (1 - w2) * np.clip(nbh, 96, 255), h)
    ctl = np.clip(ndi.distance_transform_edt(msk) / 18.0, 0, 1); alt = np.where(msk, np.clip(96 + (alt - 96) * np.maximum(ctl, 0.25), 96, 255), alt)
    h2 = h.copy(); h2[msk] = np.round(alt[msk])
    Image.fromarray(h2.astype(np.uint8), 'L').save(os.path.join(ROOT, 'map/heightmap.bmp'), format='BMP')
    nm_old = np.array(Image.open(os.path.join(ROOT, 'map/world_normal.bmp')).convert('RGB')).astype(float)
    nm = np.zeros((H, W1, 3)); nm[..., 0] = 127; nm[..., 1] = 127; nm[..., 2] = 255; nm[:, :W0] = nm_old
    gy, gx = np.gradient(ndi.gaussian_filter(h, 1.2)); mm = lnd
    kx = ((nm[..., 0][mm] - 127.5) * gx[mm]).sum() / (gx[mm] ** 2).sum(); ky = ((nm[..., 1][mm] - 127.5) * gy[mm]).sum() / (gy[mm] ** 2).sum()
    gy2, gx2 = np.gradient(ndi.gaussian_filter(h2, 1.2)); band = ndi.binary_dilation(msk, iterations=3)
    nm[..., 0][band] = np.clip(127.5 + kx * gx2[band], 0, 255); nm[..., 1][band] = np.clip(127.5 + ky * gy2[band], 0, 255)
    nx = (nm[..., 0][band] - 127.5) / 127.5; ny = (nm[..., 1][band] - 127.5) / 127.5; nm[..., 2][band] = np.clip(127.5 + 127.5 * np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)), 0, 255)
    Image.fromarray(nm.astype(np.uint8), 'RGB').save(os.path.join(ROOT, 'map/world_normal.bmp'), format='BMP'); del nm, nm_old
    # ------------------------------------------------------------ positions / unitstacks
    old_in_new = np.zeros((H, W1), np.int32); old_in_new[:, :W0] = pid_old
    chg = (final != old_in_new) & (np.arange(W1)[None, :] < W0)
    touched = (set(np.unique(old_in_new[chg]).tolist()) | set(np.unique(final[chg]).tolist())); touched = {p for p in touched if 0 < p < K}
    newids = set(range(NOLD, K)) | set(land_id.values()); poles = {}
    for p in sorted(touched | newids):
        m = final == p
        if m.any(): x, y = pole(m); poles[p] = (x + 0.5, H - (y + 0.5))
    def fix_pos(f, ix, iy):
        p = int(f[0])
        if p in touched:
            xi, yi = int(float(f[ix])), int(H - float(f[iy]))
            if final[min(max(yi, 0), H - 1), min(max(xi, 0), W1 - 1)] != p: f[ix] = '%.2f' % poles[p][0]; f[iy] = '%.2f' % poles[p][1]
        return f
    lines = [';'.join(fix_pos(l.split(';'), 1, 3)) for l in rd('map/positions.txt').split('\n') if l.strip() and int(l.split(';')[0]) not in newids]
    for p in sorted(newids): lines.append('%d;%.2f;0.00;%.2f;0.00;0' % (p, *poles[p]))
    lines.sort(key=lambda l: int(l.split(';')[0])); wr('map/positions.txt', '\n'.join(lines) + '\n')
    out = []
    for l in rd('map/unitstacks.txt').split('\n'):
        if not l.strip(): continue
        f = l.split(';')
        if int(f[0]) in newids: continue
        f = fix_pos(f, 2, 4)
        if int(f[0]) in touched and f[4] == '%.2f' % poles[int(f[0])][1]: f[4] = '%.2f' % (poles[int(f[0])][1] + 1.0)
        out.append(';'.join(f))
    for p in sorted(newids):
        for t_ in range(39): out.append('%d;%d;%.2f;9.50;%.2f;0.00;0.00' % (p, t_, *poles[p]))
    out.sort(key=lambda l: (int(l.split(';')[0]), int(l.split(';')[1]))); wr('map/unitstacks.txt', '\n'.join(out) + '\n')
    # ------------------------------------------------------------ states: provinces, seats
    prov_of_state = collections.defaultdict(list)
    for l in bg_labels: prov_of_state[state_idx[names_of_label[oblast_of[l]]]].append(land_id[l])
    for si in prov_of_state: prov_of_state[si].sort()
    assert len(prov_of_state) == len(ST)
    seat_p = {}
    for si in range(len(ST)):
        m = np.isin(final, prov_of_state[si]); x, y = pole(m); v = int(final[y, x]); seat_p[si] = v if v in prov_of_state[si] else prov_of_state[si][0]
    print('seat provinces:', {ST[si][4]: seat_p[si] for si in range(len(ST))})
    freed_set_ = set(freed)
    # strategic regions: land -> 5_bulgaria, new sea cells -> 6_black_sea
    t = rd('map/strategicregions/1_yugoslavia.txt'); weather = re.search(r'    weather=\{.*\n\}', t, re.S).group(0)
    wr('map/strategicregions/5_bulgaria.txt', 'strategic_region={\n    id=5\n    name="STRATEGIC_REGION_BULGARIA"\n    provinces={\n        ' + ' '.join(str(p) for p in sorted(land_set)) + '\n    }\n' + weather + '\n')
    wr('map/strategicregions/6_black_sea.txt', 'strategic_region={\n    id=6\n    name="STRATEGIC_REGION_BLACK_SEA"\n    naval_terrain=water_deep_ocean\n    provinces={\n        ' + ' '.join(str(p) for p in sorted(sea_id.values())) + '\n    }\n' + weather + '\n')
    import glob as _glob
    for fn_ in _glob.glob(os.path.join(ROOT, 'map/strategicregions/*.txt')):
        rel_ = 'map/strategicregions/' + os.path.basename(fn_)
        if os.path.basename(fn_) in ('5_bulgaria.txt', '6_black_sea.txt'): continue
        t_ = rd(rel_); m_ = re.search(r'(provinces\s*=\s*\{)([^}]*)(\})', t_)
        ids_ = [x for x in m_.group(2).split() if int(x) not in freed_set_]
        wr(rel_, t_[:m_.start(2)] + ' ' + ' '.join(ids_) + ' ' + t_[m_.end(2):])
    sa = rd('map/supplyareas/00_supplyareas.txt').rstrip('\n'); assert 'id=16' not in sa
    wr('map/supplyareas/00_supplyareas.txt', sa + '\n\nsupply_area={\n    id=16\n    name="SUPPLYAREA_16"\n    value=22\n    states={\n        ' + ' '.join(map(str, STATES)) + '\n    }\n}\n')
    # ------------------------------------------------------------ buildings
    COUNT = {'arms_factory': 3, 'industrial_complex': 4, 'supply_node': 3, 'anti_air_building': 2, 'bunker': 3, 'special_project_facility_spawn': 2, 'air_base': 1, 'synthetic_refinery': 1, 'fuel_silo': 1, 'radar_station': 1, 'rocket_site': 1, 'nuclear_reactor': 1, 'stronghold_network': 1, 'rocket_site_spawn': 1, 'nuclear_reactor_spawn': 1}
    freed_set = set(freed); kept = []; dropped = 0
    for l in rd('map/buildings.txt').split('\n'):
        if not l.strip(): continue
        p = l.split(';')
        if len(p) >= 7 and p[6].isdigit() and int(p[6]) in freed_set: dropped += 1; continue
        kept.append(l)
    brow = []; coast_sea = {}
    for si, c in enumerate(ST):
        sid = STATES[si]; smask = np.isin(final, prov_of_state[si]); inner = ndi.binary_erosion(smask, iterations=4); ys, xs = np.where(inner if inner.sum() > 200 else smask)
        for ty, n in COUNT.items():
            sel = rng.choice(len(ys), size=min(n, len(ys)), replace=False)
            for k in sel: x, y = int(xs[k]), int(ys[k]); brow.append('%d;%s;%.2f;%.2f;%.2f;%.2f;0' % (sid, ty, x, max(9.5, h2[y, x] / 10.0), H - y, rng.uniform(0, 6.28)))
        if c[0] in ('Varna', 'Burgas', 'Dobrich'):
            sea_p = set(sea_id.values()); cand = []
            for p_ in prov_of_state[si]:
                m = final == p_; d = ndi.binary_dilation(m, structure=P8) & ~m; y0, y1, x0, x1 = bbox(m, 3); nb = final[y0:y1, x0:x1][(d[y0:y1, x0:x1])]
                s_ = [v for v in np.unique(nb).tolist() if v in sea_p or (v in old_sea and v in used_old)]
                if s_:
                    yy, xx = np.nonzero(m & ndi.binary_dilation(is_sea[final], structure=P8)); 
                    if len(yy): cand.append((p_, s_[0], int(xx[len(xx) // 2]), int(yy[len(yy) // 2])))
            for (p_, sp_, x, y) in cand[:2]:
                brow.append('%d;naval_base;%.2f;9.50;%.2f;%.2f;%d' % (sid, x, H - y, 0.0, sp_)); brow.append('%d;naval_base_spawn;%.2f;9.50;%.2f;%.2f;%d' % (sid, x, H - y, 0.0, sp_))
    wr('map/buildings.txt', '\n'.join(kept + brow) + '\n'); print('buildings: kept %d rows, dropped %d, Bulgarian rows %d' % (len(kept), dropped, len(brow)))
    # ------------------------------------------------------------ supply nodes, railways, airports
    sidx = {c[0]: i for i, c in enumerate(ST)}
    sn = rd('map/supply_nodes.txt').rstrip('\n') + '\n' + ''.join('1 %d\n' % seat_p[sidx[n]] for n in ('Sofia City', 'Plovdiv', 'Varna', 'Burgas', 'Ruse', 'Pleven'))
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
            p = path(seat_p[sidx[s]], seat_p[sidx[d]]); seq += p if not seq else p[1:]
        return seq
    rail = ''
    for lvl, ns in ((3, ['Sofia City', 'Pazardzhik', 'Plovdiv', 'Haskovo']), (3, ['Plovdiv', 'Stara Zagora', 'Sliven', 'Burgas']), (3, ['Sofia City', 'Pleven', 'Veliko Tarnovo', 'Ruse']),
                    (2, ['Veliko Tarnovo', 'Shumen', 'Varna']), (2, ['Sofia City', 'Vratsa', 'Montana', 'Vidin']), (1, ['Sofia City', 'Pernik', 'Kyustendil']), (1, ['Sofia City', 'Blagoevgrad']),
                    (1, ['Ruse', 'Razgrad', 'Shumen']), (1, ['Varna', 'Dobrich', 'Silistra']), (1, ['Sliven', 'Yambol'])):
        try: ch = chain(ns); rail += '%d %d %s\n' % (lvl, len(ch), ' '.join(map(str, ch)))
        except Exception as ex: print('railway skipped', ns, ex)
    wr('map/railways.txt', rd('map/railways.txt').rstrip('\n') + '\n' + rail)
    wr('map/airports.txt', rd('map/airports.txt').rstrip('\n') + '\n%d = { %d }\n' % (CAP, seat_p[0]))
    # ------------------------------------------------------------ state files
    mp = []
    for sid in range(1, 121):
        m = re.search(r'manpower\s*=\s*(\d+)', rd('history/states/%03d_state_%d.txt' % (sid, sid)))
        if m: mp.append(int(m.group(1)))
    ratio = sum(mp) / 23_500_000.0; vp_loc = {}
    coastal_by_state = {si: [p for p in prov_of_state[si] if flag[p]] for si in range(len(ST))}
    for si, (key_, en, ru, pop, seat_en, vpv, seat_ru, seat_ru2, res, bld, cat, bt) in enumerate(ST):
        sid = STATES[si]
        lines = ['state={', f'    id={sid}', f'    name="STATE_{sid}"', f'    manpower={int(pop * 1000 * ratio)}', f'    state_category = {cat}']
        if res: lines += ['    resources={'] + [f'        {k} = {v}' for k, v in res.items()] + ['    }']
        hist = ['    history={', '        buildings = {'] + [f'            {k} = {v}' for k, v in bld.items()]
        if key_ in ('Varna', 'Burgas') and coastal_by_state[si]: hist += [f'            {coastal_by_state[si][0]} = {{', '                naval_base = 2', '            }']
        hist += ['        }', '        owner = BUL', '        add_core_of = BUL', '        victory_points = {', f'            {seat_p[si]} {vpv}', '        }', '    }']
        lines += hist + ['    provinces={', '        ' + ' '.join(map(str, prov_of_state[si])), '    }', '}']
        wr('history/states/%03d_state_%d.txt' % (sid, sid), '\n'.join(lines) + '\n'); vp_loc[seat_p[si]] = (seat_en, seat_ru2)
    # ------------------------------------------------------------ country BUL (minimal)
    wr('common/country_tags/YGwar_tags.txt', rd('common/country_tags/YGwar_tags.txt').rstrip('\n') + '\nBUL = "countries/BUL - Bulgaria.txt"\n')
    wr('common/countries/colors.txt', rd('common/countries/colors.txt').rstrip('\n') + '\n\nBUL = {\n    color = rgb { 70 130 90 }\n    color_ui = rgb { 70 130 90 }\n}\n')
    wr('common/countries/BUL - Bulgaria.txt', 'graphical_culture = eastern_european_gfx\ngraphical_culture_2d = eastern_european_2d\ncolor = rgb { 70 130 90 }\ncolor_ui = rgb { 70 130 90 }\n')
    wr('history/countries/BUL - Bulgaria.txt', f'''capital = {CAP}
set_research_slots = 3
set_stability = 0.50
set_war_support = 0.30
set_politics = {{
    ruling_party = communism
    last_election = "1986.6.8"
    election_frequency = 48
    elections_allowed = no
}}
set_popularities = {{
    democratic = 30
    neutrality = 15
    communism = 50
    fascism = 5
}}
recruit_character = BUL_YGwar_leader
''')
    lead = rd('common/characters/YGwar_leaders.txt').rstrip()
    wr('common/characters/YGwar_leaders.txt', lead[:-1].rstrip() + '\n    BUL_YGwar_leader = {\n        name = BUL_YGwar_leader\n        country_leader = {\n            ideology = marxism\n            expire = "2100.1.1"\n            id = -1\n        }\n    }\n}\n')
    fn = 'common/scripted_effects/YGwar_core_effects.txt'; t = rd(fn); anchor = '\t152 = { add_core_of = HUN }\n'; assert anchor in t
    wr(fn, t.replace(anchor, anchor + ''.join('\t%d = { add_core_of = BUL }\n' % s for s in STATES)))
    from PIL import ImageDraw
    for sub, (w, h_) in (('', (82, 52)), ('medium', (41, 26)), ('small', (10, 7))):
        im_ = Image.new('RGBA', (w, h_)); d = ImageDraw.Draw(im_)
        for i, c in enumerate(((255, 255, 255), (0, 150, 110), (214, 38, 18))): d.rectangle([0, round(h_ * i / 3), w, round(h_ * (i + 1) / 3) - 1], fill=c + (255,))
        for suf in ('', '_communism', '_democratic', '_fascism', '_neutrality'):
            p = os.path.join(ROOT, 'gfx/flags', sub, 'BUL%s.tga' % suf); os.makedirs(os.path.dirname(p), exist_ok=True); im_.save(p, format='TGA')
    # ------------------------------------------------------------ localisation
    def loc(lang, fn, fn_rep, ctry, pick):
        L = [f'l_{lang}:', ' BUL:0 "%s"' % ctry[0], ' BUL_DEF:0 "%s"' % ctry[1], ' BUL_ADJ:0 "%s"' % ctry[2], ' BUL_YGwar_leader:0 "%s"' % pick['leader'], ' STRATEGIC_REGION_BULGARIA:0 "%s"' % pick['sr'], ' STRATEGIC_REGION_BLACK_SEA:0 "%s"' % pick['bs']]
        wr(fn, '\ufeff' + '\n'.join(L) + '\n')
        R_ = [f'l_{lang}:']
        for si, c in enumerate(ST): R_.append(' STATE_%d:0 "%s"' % (STATES[si], c[pick['i']]))
        for p, (a, b) in vp_loc.items(): R_.append(' VICTORY_POINTS_%d:0 "%s"' % (p, a if lang == 'english' else b))
        wr(fn_rep, '\ufeff' + '\n'.join(R_) + '\n')
    loc('english', 'localisation/english/YGwar_bulgaria_l_english.yml', 'localisation/replace/YGwar_bulgaria_names_l_english.yml', ('Bulgaria', 'Bulgaria', 'Bulgarian'), dict(leader='Petar Mladenov', sr='Bulgaria', bs='Black Sea', i=1))
    loc('russian', 'localisation/russian/YGwar_bulgaria_l_russian.yml', 'localisation/replace/YGwar_bulgaria_names_l_russian.yml', ('Болгария', 'Болгарии', 'болгарский'), dict(leader='Петр Младенов', sr='Болгария', bs='Чёрное море', i=2))
    json.dump(dict(K=K, states=STATES, seat={str(STATES[si]): seat_p[si] for si in range(len(ST))}, new_sea=sorted(sea_id.values()), freed=freed, n_bg=len(bg_labels)), open(os.path.join(HERE, 'bulgaria_meta.json'), 'w'), indent=1)
    print('done: %d definition rows (was %d), %d Bulgarian provinces in %d states' % (K, NOLD, len(bg_labels), len(ST)))


if __name__ == '__main__':
    main()
