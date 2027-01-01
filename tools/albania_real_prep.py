#!/usr/bin/env python3
"""Prep for the real-outline Albania (pass3 v3.1). Needs the Natural Earth 10m GeoJSON files
(ne_10m_admin_0_countries.geojson, ne_10m_admin_1_states_provinces.geojson from github.com/nvkelso/natural-earth-vector)
and the PRISTINE pass3 map. Output: tools/_albania_inputs/real_geo.npz (already shipped - you normally do not need to run this).
1) fits one affine map lon/lat -> map pixel by overlaying Slovenia..North Macedonia (+Kosovo) on the mod's hand-drawn land (IoU 0.965),
2) the hand-drawn neighbours are not exactly where the global fit puts them (Montenegro ~3 px, Kosovo ~6 px, North Macedonia ~16 px too far north), so the
   real Albania is shifted locally to follow them: each neighbour is fitted on its own, and every point of Albania gets the shift of the neighbours
   it is closest to (inverse-distance weights),
3) rasterises the real Albania outline and its 12 counties (qark) in that warped map frame."""
import json, sys, os, glob, re, numpy as np
from PIL import Image, ImageDraw
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NE = sys.argv[1] if len(sys.argv) > 1 else '.'
a0 = json.load(open(os.path.join(NE, 'ne_10m_admin_0_countries.geojson'))); a1 = json.load(open(os.path.join(NE, 'ne_10m_admin_1_states_provinces.geojson')))
G = {f['properties'].get('ADMIN'): f['geometry'] for f in a0['features']}
def polys(g): return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def raster(par, geoms, shape=(2048, 2048), scale=1):
    a, b, c, d, e, f = par; im = Image.new('L', (shape[1], shape[0]), 0); dr = ImageDraw.Draw(im)
    for g in geoms:
        for poly in polys(g):
            for k, ring in enumerate(poly): dr.polygon([((a*x+b*y+c)/scale, (d*x+e*y+f)/scale) for x, y in ring], fill=255 if k == 0 else 0)
    return np.array(im) > 0
Y = [G[n] for n in ('Slovenia', 'Croatia', 'Bosnia and Herzegovina', 'Republic of Serbia', 'Montenegro', 'Kosovo', 'North Macedonia')]
land0 = np.load(os.path.join(HERE, '_albania_inputs', 'land_mask.npy'))      # original land (neighbours only; Albania was never land there)
F = 4; ym = land0[::F, ::F]
xs_, ys_ = [], []
for g in Y:
    for p in polys(g):
        for x, y in p[0]: xs_.append(x); ys_.append(y)
yy, xx = np.where(land0)
sx = (xx.max()-xx.min())/(max(xs_)-min(xs_)); sy = (yy.max()-yy.min())/(max(ys_)-min(ys_))
init = [sx, 0, xx.min()-min(xs_)*sx, 0, -sy, yy.min()+max(ys_)*sy]
alb_zone = np.zeros((2048, 2048), bool); alb_zone[1280:2048, 1150:1620] = True; az = alb_zone[::F, ::F]
def loss(par):
    r = raster(par, Y, ym.shape, F); m = ~az
    return 1 - (r & ym & m).sum() / ((r | ym) & m).sum()
best = minimize(loss, init, method='Powell', options={'xtol': 1e-3, 'ftol': 1e-6, 'maxiter': 20000}); par = best.x
print('fit 1-IoU = %.4f' % best.fun, par)
# ---- local neighbour fits -> displacement field over the Albania area
import glob, csv, re
from scipy.ndimage import distance_transform_edt, gaussian_filter
im = np.array(Image.open(os.path.join(ROOT, 'map/provinces.bmp')).convert('RGB')); key = (im[..., 0].astype(np.int64) << 16) | (im[..., 1].astype(np.int64) << 8) | im[..., 2]
defs = [r for r in csv.reader(open(os.path.join(ROOT, 'map/definition.csv'), encoding='utf-8'), delimiter=';') if len(r) >= 8 and r[0].isdigit()]
k2 = {(int(r[1]) << 16) | (int(r[2]) << 8) | int(r[3]): int(r[0]) for r in defs}; lk_ = np.array(sorted(k2)); li_ = np.array([k2[k] for k in lk_]); pid = li_[np.searchsorted(lk_, key)]
def provs(tag):
    s = set()
    for fn in glob.glob(os.path.join(ROOT, 'history/states/*.txt')):
        t_ = open(fn, encoding='utf-8').read()
        if re.search(r'add_core_of\s*=\s*%s\b' % tag, t_): s |= set(int(x) for x in re.search(r'provinces\s*=\s*\{([^}]*)\}', t_).group(1).split())
    return s
CEN = (20.0, 41.2); anchors = {}; dist = {}
for tag, name in (('MAC', 'North Macedonia'), ('KOS', 'Kosovo'), ('MNT', 'Montenegro')):
    m = np.isin(pid, list(provs(tag)))[::F, ::F]
    b2 = minimize(lambda p_: 1 - (raster(p_, [G[name]], m.shape, F) & m).sum() / (raster(p_, [G[name]], m.shape, F) | m).sum(), par, method='Powell', options={'xtol': 1e-3, 'ftol': 1e-7, 'maxiter': 20000}).x
    x0_, y0_ = par[0]*CEN[0] + par[1]*CEN[1] + par[2], par[3]*CEN[0] + par[4]*CEN[1] + par[5]
    x1_, y1_ = b2[0]*CEN[0] + b2[1]*CEN[1] + b2[2], b2[3]*CEN[0] + b2[4]*CEN[1] + b2[5]
    anchors[tag] = (x1_ - x0_, y1_ - y0_); print('local shift', tag, '(%.1f, %.1f) px' % anchors[tag])
    dist[tag] = distance_transform_edt(~raster(par, [G[name]]))
num_x = sum(anchors[t_][0] / (dist[t_] + 25.0) ** 2 for t_ in anchors); num_y = sum(anchors[t_][1] / (dist[t_] + 25.0) ** 2 for t_ in anchors)
den = sum(1.0 / (dist[t_] + 25.0) ** 2 for t_ in anchors)
DX = gaussian_filter(num_x / den, 6).astype(np.float32); DY = gaussian_filter(num_y / den, 6).astype(np.float32)
def warp(par_, geom_list):
    """like raster(), but every vertex is moved by the displacement field"""
    a, b, c, d, e, f = par_; im_ = Image.new('L', (2048, 2048), 0); dr = ImageDraw.Draw(im_)
    for g_ in geom_list:
        for poly in polys(g_):
            for k, ring in enumerate(poly):
                pts = []
                for x, y in ring:
                    X_, Y_ = a*x + b*y + c, d*x + e*y + f; xi, yi = int(min(max(round(X_), 0), 2047)), int(min(max(round(Y_), 0), 2047))
                    pts.append((X_ + DX[yi, xi], Y_ + DY[yi, xi]))
                dr.polygon(pts, fill=255 if k == 0 else 0)
    return np.array(im_) > 0
R = warp(par, [G['Albania']])
names = ['Korçë', 'Shkodër', 'Elbasan', 'Gjirokastër', 'Vlorë', 'Dibër', 'Kukës', 'Fier', 'Berat', 'Tiranë', 'Lezhë', 'Durrës']   # same order as albania_map.COUNTY
cn = {f['properties']['name']: f['geometry'] for f in a1['features'] if f['properties'].get('adm0_a3') == 'ALB'}
C = np.full((2048, 2048), -1, np.int8)
for i, n in enumerate(names): C[warp(par, [cn[n]])] = i
np.savez_compressed(os.path.join(HERE, '_albania_inputs', 'real_geo.npz'), R=R, C=C, affine=par, DX=DX, DY=DY)
print('saved', R.sum(), (C >= 0).sum(), '| overlap with hand-drawn neighbours: %d px' % (R & land0).sum())
