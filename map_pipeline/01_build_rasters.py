#!/usr/bin/env python3
"""Stage 3-5: Project all real-world GIS datasets onto the unified continental LCC grid.

Outputs (all in PROC = $YGW_DATA/processed, exact 3840x3328 grid except climate):
  - land_mask.npy       uint8   0=sea, 1=land, 2=inland_lake
  - country_1990.npy    uint16  index into country_meta.json (1990 sovereign tag)
  - subentity.npy       uint16  index into subentity_meta.json (republic/entity/region)
  - admin1.npy          uint16  index into admin1_meta.json (real ADM1 units)
  - continent.npy       uint8   HOI4 continent ID (0=water, 1=europe, 5=africa, 6=asia, 7=middle_east)
  - elev_m.npy          float32 elevation in meters (land >= 0, water <= 0 bathymetry)
  - landcover.npy       uint8   ESA CCI Land Cover 1992 class code
  - pop_density.npy     float32 WorldPop 2000 people/km^2
  - urban_mask.npy      uint8   Natural Earth 10m urban footprints
  - rail_mask.npy       uint8   Natural Earth 10m railroads
  - road_mask.npy       uint8   Natural Earth 10m major roads
  - river_rank.npy      uint8   Natural Earth 10m rivers (0=none, 1..10 importance)
  - marine_id.npy       uint8   Natural Earth 10m marine basin ID (0=land/lake, 1..N sea basins)
  - climate_tavg.npy    float32 (12, H//4, W//4) monthly mean temp C (WorldClim 2.1)
  - climate_prec.npy    float32 (12, H//4, W//4) monthly precipitation mm (WorldClim 2.1)
  - *.json metadata tables
"""
import json, pathlib, time, zipfile
import numpy as np
import geopandas as gpd
import shapely.geometry as sg
from shapely.ops import unary_union
import rasterio
from rasterio.features import rasterize
from rasterio.warp import reproject, Resampling
from rasterio.merge import merge
from scipy import ndimage

from config import RAW, PROC, PROJ, MAP_W, MAP_H, TRANSFORM, X0, Y0, X1, Y1

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)

# Bounding boxes for fast pre-clipping before reprojection
LONLAT_CLIP = sg.box(-65.0, 0.0, 115.0, 86.0)
LCC_BOX = sg.box(X0 - 50, Y0 - 50, X1 + 50, Y1 + 50)

def load_clipped(path, layer=None):
    kw = {"bbox": (-65.0, 0.0, 115.0, 86.0)}
    if layer is not None:
        kw["layer"] = layer
    g = gpd.read_file(path, **kw)
    if g.crs is None:
        g = g.set_crs("EPSG:4326")
    elif g.crs.to_epsg() != 4326:
        g = g.to_crs("EPSG:4326")
    g = g[g.geometry.notnull() & ~g.geometry.is_empty].copy()
    g["geometry"] = g.geometry.intersection(LONLAT_CLIP)
    g = g[~g.geometry.is_empty].to_crs(PROJ)
    g = g[g.geometry.intersects(LCC_BOX)].copy()
    return g

# ---------------------------------------------------------------------------
# 1. Land / Sea / Lake mask from OSM simplified land polygons + NE minor islands + NE lakes
# ---------------------------------------------------------------------------
log("1/8 Building land/sea/lake mask from OSM + Natural Earth...")
osm_zip = f"zip://{RAW}/osm/simplified-land-polygons-complete-3857.zip!simplified-land-polygons-complete-3857/simplified_land_polygons.shp"
# OSM land polygons are in EPSG:3857 -> compute 3857 bbox corresponding to (-65..115, 0..84.5)
from pyproj import Transformer
t3857 = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
bx0, by0 = t3857.transform(-65.0, 0.0)
bx1, by1 = t3857.transform(115.0, 84.5)
osm = gpd.read_file(osm_zip, bbox=(bx0, by0, bx1, by1))
osm = osm[osm.geometry.notnull() & ~osm.geometry.is_empty].to_crs(PROJ)
osm = osm[osm.geometry.intersects(LCC_BOX)]
log(f"  OSM land polygons in extent: {len(osm)}")

minor = load_clipped(f"zip://{RAW}/ne/ne_10m_minor_islands.zip")
log(f"  NE minor islands in extent: {len(minor)}")

land_geoms = [(g, 1) for g in osm.geometry if g is not None and not g.is_empty]
land_geoms += [(g, 1) for g in minor.geometry if g is not None and not g.is_empty]
land_mask = rasterize(
    land_geoms, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8
)

# Lakes: Natural Earth 10m lakes + lakes_europe
lakes_w = load_clipped(f"zip://{RAW}/ne/ne_10m_lakes.zip")
lakes_e = load_clipped(f"zip://{RAW}/ne/ne_10m_lakes_europe.zip")
caspian = lakes_w[lakes_w["name"].fillna("").str.contains("Caspian", case=False)]
if len(caspian):
    casp_mask = rasterize(
        [(g, 1) for g in caspian.geometry], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8
    )
    land_mask[casp_mask == 1] = 0  # Caspian Sea is navigable sea per spec Section 12
    log(f"  Caspian Sea carved as navigable sea ({int(casp_mask.sum()):,} px)")

other_lakes_geoms = [
    g for df in (lakes_w, lakes_e) for g, nm in zip(df.geometry, df["name"].fillna(""))
    if "caspian" not in nm.lower() and g is not None and not g.is_empty
]
raw_lake = rasterize(
    [(g, 1) for g in other_lakes_geoms], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8
)
# Keep only lakes inside land that are >= 22 px (~115 km^2) so every lake province is well above HOI4 min size
lbl_lk, n_lk = ndimage.label(raw_lake & (land_mask == 1))
lk_sizes = np.bincount(lbl_lk.ravel())
keep_lk = lk_sizes >= 22
keep_lk[0] = False
# Also exclude any lake touching sea directly (estuaries/lagoons become sea or land)
sea_dil = ndimage.binary_dilation(land_mask == 0, iterations=1)
touching_sea = np.unique(lbl_lk[sea_dil & (lbl_lk > 0)])
keep_lk[touching_sea] = False
valid_lakes = keep_lk[lbl_lk]
land_mask[valid_lakes] = 2
n_valid_lakes = int(keep_lk.sum())
log(f"  Inland lakes kept (>=22 px, non-estuary): {n_valid_lakes} lakes ({int(valid_lakes.sum()):,} px)")

# Clean micro-specks of water inside land (<= 4 px) and micro-specks of land in sea (<= 3 px)
lbl_w, _ = ndimage.label(land_mask == 0)
wsz = np.bincount(lbl_w.ravel())
tiny_w = (wsz <= 4)
tiny_w[0] = False
land_mask[tiny_w[lbl_w]] = 1

lbl_l, _ = ndimage.label(land_mask == 1)
lsz = np.bincount(lbl_l.ravel())
tiny_l = (lsz <= 3)
tiny_l[0] = False
land_mask[tiny_l[lbl_l]] = 0

np.save(PROC / "land_mask.npy", land_mask)
log(f"  land_mask saved: land={int((land_mask==1).sum()):,} px, sea={int((land_mask==0).sum()):,} px, lake={int((land_mask==2).sum()):,} px")

# ---------------------------------------------------------------------------
# 2. Political 1990 Countries, Subentities (Balkans + USSR + CZE + GER/DDR), Admin-1, Continents
# ---------------------------------------------------------------------------
log("2/8 Building 1990 political, subentity, admin-1, and continent rasters...")
mu = load_clipped(f"zip://{RAW}/ne/ne_10m_admin_0_map_units.zip")
a1 = load_clipped(f"zip://{RAW}/ne/ne_10m_admin_1_states_provinces.zip")

# Map Natural Earth GU_A3 / ADM0_A3 -> (tag_1990, subentity_tag, continent_id)
# HOI4 continent IDs from map/continent.txt: 1=europe, 5=africa, 6=asia, 7=middle_east
GU_TO_POL = {
    # SFR Yugoslavia (1990 united YUG; subentities preserve every republic & entity!)
    "SVN": ("YUG", "SVN", 1),
    "HRV": ("YUG", "CRO", 1),
    "BHF": ("YUG", "BOS", 1),
    "BIS": ("YUG", "RSB", 1),
    "BHB": ("YUG", "RSB", 1),
    "SRS": ("YUG", "SER", 1),
    "SRV": ("YUG", "VOJ", 1),
    "KOS": ("YUG", "KOS", 1),
    "MNE": ("YUG", "MNT", 1),
    "MKD": ("YUG", "MAC", 1),
    # Immediate Balkan / YGwar existing neighbors
    "ALB": ("ALB", "ALB", 1),
    "HUN": ("HUN", "HUN", 1),
    "BGR": ("BUL", "BUL", 1),
    # Rest of Europe
    "ISL": ("ICE", "ICE", 1),
    "IRL": ("IRE", "IRE", 1),
    "ENG": ("ENG", "ENG", 1),
    "SCT": ("ENG", "ENG", 1),
    "WLS": ("ENG", "ENG", 1),
    "NIR": ("ENG", "ENG", 1),
    "IMN": ("ENG", "ENG", 1),
    "GGY": ("ENG", "ENG", 1),
    "JEY": ("ENG", "ENG", 1),
    "GIB": ("ENG", "ENG", 1),
    "PRX": ("POR", "POR", 1),
    "PAZ": ("POR", "POR", 1),
    "PMD": ("POR", "POR", 5),
    "ESP": ("SPR", "SPR", 1),
    "AND": ("SPR", "SPR", 1),
    "FXX": ("FRA", "FRA", 1),
    "MCO": ("FRA", "FRA", 1),
    "BCR": ("BEL", "BEL", 1),
    "BFR": ("BEL", "BEL", 1),
    "BWR": ("BEL", "BEL", 1),
    "NLX": ("HOL", "HOL", 1),
    "LUX": ("LUX", "LUX", 1),
    "DEU": ("GER", "GER", 1),  # East Germany split applied below via Admin-1!
    "CHE": ("SWI", "SWI", 1),
    "LIE": ("SWI", "SWI", 1),
    "AUT": ("AUS", "AUS", 1),
    "ITA": ("ITA", "ITA", 1),
    "SMR": ("ITA", "ITA", 1),
    "VAT": ("ITA", "ITA", 1),
    "MLT": ("MLT", "MLT", 1),
    "DNK": ("DEN", "DEN", 1),
    "FRO": ("DEN", "DEN", 1),
    "GRL": ("DEN", "GRL", 1),
    "NOW": ("NOR", "NOR", 1),
    "NSV": ("NOR", "NOR", 1),
    "NJM": ("NOR", "NOR", 1),
    "SWE": ("SWE", "SWE", 1),
    "FIN": ("FIN", "FIN", 1),
    "ALD": ("FIN", "FIN", 1),
    "POL": ("POL", "POL", 1),
    "CZE": ("CZE", "CZE", 1),  # Czechoslovakia united in 1990
    "SVK": ("CZE", "SLO", 1),
    "ROU": ("ROM", "ROM", 1),
    "GRC": ("GRE", "GRE", 1),
    # Soviet Union (1990 united SOV; subentities preserve every SSR!)
    "RUS": ("SOV", "RUS", 1),  # East of Urals adjusted to asia (6) below
    "UKR": ("SOV", "UKR", 1),
    "BLR": ("SOV", "BLR", 1),
    "EST": ("SOV", "EST", 1),
    "LVA": ("SOV", "LAT", 1),
    "LTU": ("SOV", "LIT", 1),
    "MDA": ("SOV", "MOL", 1),
    "GEG": ("SOV", "GEO", 7),
    "GEA": ("SOV", "GEO", 7),
    "ARM": ("SOV", "ARM", 7),
    "AZE": ("SOV", "AZR", 7),
    "KAZ": ("SOV", "KAZ", 6),
    "KAB": ("SOV", "KAZ", 6),
    "TKM": ("SOV", "TMS", 6),
    "UZB": ("SOV", "UZB", 6),
    "KGZ": ("SOV", "KYR", 6),
    "TJK": ("SOV", "TAJ", 6),
    # Western Asia / Middle East
    "TUR": ("TUR", "TUR", 7),  # European Thrace adjusted to europe (1) below
    "CYP": ("CYP", "CYP", 1),
    "CNM": ("CYP", "CYP", 1),
    "WSB": ("CYP", "CYP", 1),
    "ESB": ("CYP", "CYP", 1),
    "CYN": ("NCY", "NCY", 1),
    "SYX": ("SYR", "SYR", 7),
    "SYU": ("SYR", "SYR", 7),
    "LBN": ("LEB", "LEB", 7),
    "ISR": ("ISR", "ISR", 7),
    "WEB": ("ISR", "PAL", 7),
    "GAZ": ("ISR", "PAL", 7),
    "JOR": ("JOR", "JOR", 7),
    "IRR": ("IRQ", "IRQ", 7),
    "IRK": ("IRQ", "IRQ", 7),
    "IRN": ("PER", "PER", 7),
    "SAU": ("SAU", "SAU", 7),
    "KWT": ("KUW", "KUW", 7),
    "BHR": ("BHR", "BHR", 7),
    "QAT": ("QAT", "QAT", 7),
    "ARE": ("UAE", "UAE", 7),
    "OMN": ("OMA", "OMA", 7),
    "YEM": ("YEM", "YEM", 7),
    "AFG": ("AFG", "AFG", 6),
    "PAK": ("PAK", "PAK", 6),
    # Northern Africa & Sahel continuity
    "MAR": ("MOR", "MOR", 5),
    "SAH": ("MOR", "WES", 5),
    "DZA": ("ALG", "ALG", 5),
    "TUN": ("TUN", "TUN", 5),
    "LBY": ("LBA", "LBA", 5),
    "EGY": ("EGY", "EGY", 5),
    "BRT": ("EGY", "EGY", 5),
    "MRT": ("MRT", "MRT", 5),
    "MLI": ("MLI", "MLI", 5),
    "NER": ("NGR", "NGR", 5),
    "TCD": ("CHA", "CHA", 5),
    "SDN": ("SUD", "SUD", 5),
    "ETH": ("ETH", "ETH", 5),
    "ERI": ("ETH", "ERI", 5),  # Part of Ethiopia in 1990, Eritrean cores
    "DJI": ("DJI", "DJI", 5),
    "SEN": ("SEN", "SEN", 5),
    "GMB": ("SEN", "SEN", 5),
    "BFA": ("MLI", "MLI", 5),
    "GIN": ("SEN", "SEN", 5),
    "GNB": ("SEN", "SEN", 5),
    "SOL": ("SOM", "SOM", 5),
    "SOP": ("SOM", "SOM", 5),
    "NGA": ("NGA", "NGA", 5),
    "CMR": ("CHA", "CHA", 5),
    "BEN": ("NGR", "NGR", 5),
    "TGO": ("NGR", "NGR", 5),
    "GHA": ("MLI", "MLI", 5),
    "CIV": ("MLI", "MLI", 5),
    "SLE": ("SEN", "SEN", 5),
    "CHN": ("CHI", "CHI", 6),
    "IND": ("PAK", "PAK", 6),
}

# Build sorted unique lists of 1990 countries & subentities (1-indexed; 0=unassigned)
c1990_list = sorted({v[0] for v in GU_TO_POL.values()} | {"DDR"})
sub_list = sorted({v[1] for v in GU_TO_POL.values()} | {"DDR", "HRZ", "RSK"})
c1990_to_id = {t: i + 1 for i, t in enumerate(c1990_list)}
sub_to_id = {t: i + 1 for i, t in enumerate(sub_list)}

c_shapes, s_shapes, cont_shapes = [], [], []
unmapped = set()
for _, row in mu.iterrows():
    gu = row["GU_A3"]
    if gu not in GU_TO_POL:
        unmapped.add((row["ADM0_A3"], gu, row["ADMIN"]))
        continue
    c_tag, s_tag, cont = GU_TO_POL[gu]
    geom = row.geometry
    c_shapes.append((geom, c1990_to_id[c_tag]))
    s_shapes.append((geom, sub_to_id[s_tag]))
    cont_shapes.append((geom, cont))

if unmapped:
    log(f"  NOTE unmapped map_units outside scope: {sorted(unmapped)}")

country_arr = rasterize(c_shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint16)
sub_arr = rasterize(s_shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint16)
cont_arr = rasterize(cont_shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)

# Split East Germany (DDR) in 1990 using NE Admin-1 Länder
DDR_NAMES = {"Brandenburg", "Mecklenburg-Vorpommern", "Sachsen", "Sachsen-Anhalt", "Thüringen"}
ddr_geoms = a1[(a1["adm0_a3"] == "DEU") & (a1["name"].isin(DDR_NAMES))].geometry
if len(ddr_geoms):
    ddr_m = rasterize([(g, 1) for g in ddr_geoms], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
    country_arr[ddr_m == 1] = c1990_to_id["DDR"]
    sub_arr[ddr_m == 1] = sub_to_id["DDR"]
    log(f"  Split DDR (East Germany 1990): {int(ddr_m.sum()):,} px")

# Refine Balkans with geoBoundaries ADM1/ADM2 for exact Republika Srpska, Herzeg-Bosnia, Vojvodina, RSK zones
GB_DIR = RAW / "geoboundaries"
# 1) Bosnia entities from BIH_ADM1 & BIH_ADM2
bih1 = gpd.read_file(GB_DIR / "BIH_ADM1.geojson").to_crs(PROJ)
bih2 = gpd.read_file(GB_DIR / "BIH_ADM2.geojson").to_crs(PROJ)
rsb_g = bih1[bih1["shapeName"].str.contains("Srpska", case=False, na=False)].geometry
if len(rsb_g):
    m = rasterize([(g, 1) for g in rsb_g], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
    sub_arr[(m == 1) & (country_arr == c1990_to_id["YUG"])] = sub_to_id["RSB"]
hrz_g = bih2[bih2["shapeName"].str.contains("West Herzegovina|Canton 10|Herzegovina-Neretva|Posavina", case=False, na=False)].geometry
if len(hrz_g):
    m = rasterize([(g, 1) for g in hrz_g], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
    # Mark Croat-majority Herzegovina cantons (within FBiH, not overwriting RSB)
    sub_arr[(m == 1) & (sub_arr == sub_to_id["BOS"])] = sub_to_id["HRZ"]

# 2) Serbia Vojvodina districts from SRB_ADM1
srb1 = gpd.read_file(GB_DIR / "SRB_ADM1.geojson").to_crs(PROJ)
voj_names = {"North Bačka", "South Bačka", "West Bačka", "North Banat", "Central Banat", "South Banat", "Syrmia"}
voj_g = srb1[srb1["shapeName"].isin(voj_names)].geometry
if len(voj_g):
    m = rasterize([(g, 1) for g in voj_g], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
    sub_arr[(m == 1) & (country_arr == c1990_to_id["YUG"])] = sub_to_id["VOJ"]

# 3) Admin-1 raster: combine Natural Earth Admin-1 + geoBoundaries Balkan ADM1 (Balkans override NE for higher detail!)
a1_meta = [{"id": 0, "name": "Unassigned", "iso": "", "sub": ""}]
a1_shapes = []
next_a1 = 1
balkan_isos = {"BIH", "HRV", "SRB", "SVN", "MNE", "MKD", "ALB", "BGR", "HUN", "ROU", "GRC"}
for _, row in a1.iterrows():
    if row.get("adm0_a3") in balkan_isos:
        continue
    nm = str(row.get("name") or row.get("name_en") or f"Region_{next_a1}")
    a1_shapes.append((row.geometry, next_a1))
    a1_meta.append({"id": next_a1, "name": nm, "iso": str(row.get("adm0_a3") or ""), "source": "NE"})
    next_a1 += 1

# Add high-detail geoBoundaries for Balkans
for iso, fn in [
    ("BIH", "BIH_ADM2.geojson"), ("HRV", "HRV_ADM1.geojson"), ("SRB", "SRB_ADM1.geojson"),
    ("SVN", "SVN_ADM1.geojson"), ("MNE", "MNE_ADM1.geojson"), ("MKD", "MKD_ADM1.geojson"),
    ("ALB", "ALB_ADM1.geojson"), ("BGR", "BGR_ADM1.geojson"), ("HUN", "HUN_ADM1.geojson"),
    ("ROU", "ROU_ADM1.geojson"), ("GRC", "GRC_ADM1.geojson"),
]:
    g = gpd.read_file(GB_DIR / fn).to_crs(PROJ)
    for _, row in g.iterrows():
        nm = str(row.get("shapeName") or f"{iso}_{next_a1}")
        a1_shapes.append((row.geometry, next_a1))
        a1_meta.append({"id": next_a1, "name": nm, "iso": iso, "source": "geoBoundaries"})
        next_a1 += 1

# Also add Kosovo NE Admin-1
for _, row in a1[a1["adm0_a3"] == "KOS"].iterrows():
    nm = str(row.get("name") or f"Kosovo_{next_a1}")
    a1_shapes.append((row.geometry, next_a1))
    a1_meta.append({"id": next_a1, "name": nm, "iso": "KOS", "source": "NE"})
    next_a1 += 1

admin1_arr = rasterize(a1_shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint16)

# Fill any coastal land pixels missed by NE polygons using nearest assigned land pixel
land_bool = (land_mask == 1)
missing = land_bool & (country_arr == 0)
if missing.any():
    _, (iy, ix) = ndimage.distance_transform_edt(country_arr == 0, return_indices=True)
    country_arr[missing] = country_arr[iy[missing], ix[missing]]
    sub_arr[missing] = sub_arr[iy[missing], ix[missing]]
    cont_arr[missing] = cont_arr[iy[missing], ix[missing]]
    log(f"  Filled {int(missing.sum()):,} coastal edge pixels via nearest-polygon Voronoi")

missing_a1 = land_bool & (admin1_arr == 0)
if missing_a1.any():
    _, (iy, ix) = ndimage.distance_transform_edt(admin1_arr == 0, return_indices=True)
    admin1_arr[missing_a1] = admin1_arr[iy[missing_a1], ix[missing_a1]]

# Mask water to 0
country_arr[~land_bool] = 0
sub_arr[~land_bool] = 0
admin1_arr[~land_bool] = 0
cont_arr[~land_bool] = 0

# Adjust geographic continent boundaries (Europe/Asia at 60E Ural line, European Thrace west of Bosphorus)
rows_g, cols_g = np.mgrid[0:MAP_H:4, 0:MAP_W:4]
xs_km = X0 + (cols_g + 0.5) * (TRANSFORM.a)
ys_km = Y1 + (rows_g + 0.5) * (TRANSFORM.e)
inv_t = Transformer.from_crs(PROJ, "EPSG:4326", always_xy=True)
lon_4, lat_4 = inv_t.transform(xs_km, ys_km)
lon_full = np.repeat(np.repeat(lon_4, 4, axis=0), 4, axis=1)
lat_full = np.repeat(np.repeat(lat_4, 4, axis=0), 4, axis=1)

# Russia east of 60E -> Asia (6); Turkey west of 29.0E & north of 40.5N -> Europe (1); Sinai east of 32.55E -> Middle East (7)
rus_asia = (sub_arr == sub_to_id["RUS"]) & (lon_full > 60.0)
cont_arr[rus_asia] = 6
tur_eur = (country_arr == c1990_to_id["TUR"]) & (lon_full < 29.05) & (lat_full > 40.2)
cont_arr[tur_eur] = 1
sinai = (country_arr == c1990_to_id["EGY"]) & (lon_full > 32.55) & (lat_full > 27.6)
cont_arr[sinai] = 7

# Verify 100% land has valid continent & country
assert not ((land_mask == 1) & (country_arr == 0)).any()
assert not ((land_mask == 1) & (cont_arr == 0)).any()

np.save(PROC / "country_1990.npy", country_arr)
np.save(PROC / "subentity.npy", sub_arr)
np.save(PROC / "admin1.npy", admin1_arr)
np.save(PROC / "continent.npy", cont_arr)
(PROC / "country_meta.json").write_text(json.dumps({
    "id_to_tag": {str(v): k for k, v in c1990_to_id.items()},
    "tag_to_id": c1990_to_id,
}, indent=2))
(PROC / "subentity_meta.json").write_text(json.dumps({
    "id_to_tag": {str(v): k for k, v in sub_to_id.items()},
    "tag_to_id": sub_to_id,
}, indent=2))
(PROC / "admin1_meta.json").write_text(json.dumps(a1_meta, indent=2))
log(f"  1990 countries: {len(c1990_list)}, subentities: {len(sub_list)}, admin1: {len(a1_meta)-1}")

# ---------------------------------------------------------------------------
# 3. Elevation (SRTM 30s) & Bathymetry (NE 10m Bathymetry)
# ---------------------------------------------------------------------------
log("3/8 Reprojecting SRTM 30s elevation (wc2.1_30s_elev.tif) & NE bathymetry...")
elev = np.zeros((MAP_H, MAP_W), dtype=np.float32)
srtm_src = f"zip://{RAW}/srtm/wc2.1_30s_elev.zip!wc2.1_30s_elev.tif"
with rasterio.open(srtm_src) as src:
    reproject(
        source=rasterio.band(src, 1),
        destination=elev,
        src_transform=src.transform,
        src_crs=src.crs,
        src_nodata=src.nodata,
        dst_transform=TRANSFORM,
        dst_crs=PROJ,
        dst_nodata=-9999.0,
        resampling=Resampling.bilinear,
        num_threads=4,
    )

# Fill any nodata on land (e.g. tiny coastal islands) from nearest valid land elevation
bad_land = (land_mask == 1) & ((elev < -500) | ~np.isfinite(elev))
if bad_land.any():
    valid_e = (elev > -500) & np.isfinite(elev) & (land_mask == 1)
    _, (iy, ix) = ndimage.distance_transform_edt(~valid_e, return_indices=True)
    elev[bad_land] = elev[iy[bad_land], ix[bad_land]]
elev[land_mask == 1] = np.clip(elev[land_mask == 1], 1.0, 5650.0)

# Bathymetry from NE 10m bathymetry layers (L=0m .. A=10000m)
bathy = np.zeros((MAP_H, MAP_W), dtype=np.float32)
bathy_zip = RAW / "ne" / "ne_10m_bathymetry_all.zip"
with zipfile.ZipFile(bathy_zip) as zf:
    shps = sorted([n for n in zf.namelist() if n.endswith(".shp")], reverse=True)
for shp in shps:
    # Filename contains depth in meters, e.g. ne_10m_bathymetry_K_200.shp
    parts = pathlib.Path(shp).stem.split("_")
    depth = float(parts[-1]) if parts[-1].isdigit() else 0.0
    if depth <= 0:
        continue
    try:
        bg = load_clipped(f"zip://{bathy_zip}!{shp}")
        if len(bg):
            bm = rasterize([(g, 1) for g in bg.geometry], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
            bathy[bm == 1] = np.maximum(bathy[bm == 1], depth)
    except Exception as e:
        log(f"  WARN bathy {shp}: {e}")

# Smooth coastal shelf bathymetry on sea pixels using distance from coast + NE depth contours
dist_sea = ndimage.distance_transform_edt(land_mask == 0).astype(np.float32)
shelf = np.clip(dist_sea * 18.0, 10.0, 4500.0)
sea_depth = np.maximum(bathy, np.minimum(shelf, 600.0))
sea_depth = ndimage.gaussian_filter(sea_depth, sigma=3.0)
elev[land_mask == 0] = -np.clip(sea_depth[land_mask == 0], 10.0, 5500.0)
elev[land_mask == 2] = -30.0  # Inland lakes shallow underwater

np.save(PROC / "elev_m.npy", elev)
log(f"  elev_m saved: land min/max={elev[land_mask==1].min():.0f}/{elev[land_mask==1].max():.0f}m, sea min={elev[land_mask==0].min():.0f}m")

# ---------------------------------------------------------------------------
# 4. ESA CCI Land Cover 1992 (300 m, 9 tiles)
# ---------------------------------------------------------------------------
log("4/8 Reprojecting ESA CCI Land Cover 1992 (9 tiles)...")
lc = np.zeros((MAP_H, MAP_W), dtype=np.uint8)
lc_tiles = sorted((RAW / "landcover").glob("*.tif"))
for tif in lc_tiles:
    tmp = np.zeros((MAP_H, MAP_W), dtype=np.uint8)
    with rasterio.open(tif) as src:
        reproject(
            source=rasterio.band(src, 1),
            destination=tmp,
            src_transform=src.transform,
            src_crs=src.crs,
            src_nodata=0,
            dst_transform=TRANSFORM,
            dst_crs=PROJ,
            dst_nodata=0,
            resampling=Resampling.mode,
            num_threads=4,
        )
    mask_new = (tmp > 0) & (lc == 0)
    lc[mask_new] = tmp[mask_new]
np.save(PROC / "landcover.npy", lc)
u_lc, c_lc = np.unique(lc[land_mask == 1], return_counts=True)
top_lc = sorted(zip(c_lc.tolist(), u_lc.tolist()), reverse=True)[:8]
log(f"  landcover saved: top land CCI classes (count, code) = {top_lc}")

# ---------------------------------------------------------------------------
# 5. WorldPop 2000 1 km population density
# ---------------------------------------------------------------------------
log("5/8 Reprojecting WorldPop 2000 1 km population mosaic...")
pop = np.zeros((MAP_H, MAP_W), dtype=np.float32)
wp_tif = RAW / "pop" / "ppp_2000_1km_Aggregated.tif"
with rasterio.open(wp_tif) as src:
    reproject(
        source=rasterio.band(src, 1),
        destination=pop,
        src_transform=src.transform,
        src_crs=src.crs,
        src_nodata=src.nodata,
        dst_transform=TRANSFORM,
        dst_crs=PROJ,
        dst_nodata=0.0,
        resampling=Resampling.average,
        num_threads=4,
    )
pop = np.where(np.isfinite(pop) & (pop > 0) & (land_mask == 1), pop, 0.0).astype(np.float32)
# WorldPop 1km pixel area ~0.86 km^2 at equator; at our 2.28 km pixel (~5.2 km^2), store people per km^2
# Scale estimate: multiply by pixel area (2.28^2 = 5.1984 km^2) when computing total population in states!
np.save(PROC / "pop_density.npy", pop)
log(f"  pop_density saved: max={pop.max():.0f}/km2, approx total pop={pop.sum() * (2.28**2) / 1e6:.1f}M")

# ---------------------------------------------------------------------------
# 6. Urban areas, Railroads, Roads, Rivers (Natural Earth 10m)
# ---------------------------------------------------------------------------
log("6/8 Rasterizing NE 10m urban areas, railroads, roads, and rivers...")
urb = load_clipped(f"zip://{RAW}/ne/ne_10m_urban_areas.zip")
urb_mask = rasterize([(g, 1) for g in urb.geometry], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8)
urb_mask[land_mask != 1] = 0
np.save(PROC / "urban_mask.npy", urb_mask)

rr = load_clipped(f"zip://{RAW}/ne/ne_10m_railroads.zip")
rail_mask = rasterize([(g, 1) for g in rr.geometry], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8, all_touched=True)
rail_mask[land_mask != 1] = 0
np.save(PROC / "rail_mask.npy", rail_mask)

rd = load_clipped(f"zip://{RAW}/ne/ne_10m_roads.zip")
rd_major = rd[rd["scalerank"].fillna(9) <= 6] if "scalerank" in rd.columns else rd
road_mask = rasterize([(g, 1) for g in rd_major.geometry], out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8, all_touched=True)
road_mask[land_mask != 1] = 0
np.save(PROC / "road_mask.npy", road_mask)

# Rivers: world + Europe supplement, burning inverted scalerank (higher = wider/more important river)
riv_w = load_clipped(f"zip://{RAW}/ne/ne_10m_rivers_lake_centerlines.zip")
riv_e = load_clipped(f"zip://{RAW}/ne/ne_10m_rivers_europe.zip")
river_rank = np.zeros((MAP_H, MAP_W), dtype=np.uint8)
for df in (riv_e, riv_w):
    if "featurecla" in df.columns:
        df = df[df["featurecla"].fillna("").str.contains("River", case=False)]
    # Sort ascending importance so major rivers overwrite minor ones
    df = df.copy()
    df["_imp"] = np.clip(12 - df["scalerank"].fillna(9).astype(int), 1, 10)
    df = df.sort_values("_imp")
    shapes = [(g, int(imp)) for g, imp in zip(df.geometry, df["_imp"]) if g is not None and not g.is_empty]
    if shapes:
        tmp = rasterize(shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint8, all_touched=True)
        river_rank = np.maximum(river_rank, tmp)
river_rank[land_mask != 1] = 0
np.save(PROC / "river_rank.npy", river_rank)
log(f"  urban={int(urb_mask.sum()):,} px, rail={int(rail_mask.sum()):,} px, road={int(road_mask.sum()):,} px, river={int((river_rank>0).sum()):,} px")

# ---------------------------------------------------------------------------
# 7. Marine basins (NE 10m geography_marine_polys) for sea provinces & naval strategic regions
# ---------------------------------------------------------------------------
log("7/8 Rasterizing marine basins...")
mp = load_clipped(f"zip://{RAW}/ne/ne_10m_geography_marine_polys.zip")
mp = mp[mp["name"].notnull()].copy()
# Sort by area descending so smaller named seas (Adriatic, Aegean, Marmara, Azov) overwrite Mediterranean/Atlantic
mp["_area"] = mp.geometry.area
mp = mp.sort_values("_area", ascending=False)
marine_names = ["Land_or_Lake"]
m_shapes = []
name_to_mid = {}
for _, row in mp.iterrows():
    nm = str(row["name"]).strip()
    if nm not in name_to_mid:
        name_to_mid[nm] = len(marine_names)
        marine_names.append(nm)
    m_shapes.append((row.geometry, name_to_mid[nm]))
marine_id = rasterize(m_shapes, out_shape=(MAP_H, MAP_W), transform=TRANSFORM, fill=0, dtype=np.uint16)
# Explicitly tag Caspian Sea
if "Caspian Sea" not in name_to_mid:
    name_to_mid["Caspian Sea"] = len(marine_names)
    marine_names.append("Caspian Sea")
if len(caspian):
    marine_id[casp_mask == 1] = name_to_mid["Caspian Sea"]
# Fill any unassigned sea pixels from nearest named sea
sea_bool = (land_mask == 0)
miss_sea = sea_bool & (marine_id == 0)
if miss_sea.any():
    _, (iy, ix) = ndimage.distance_transform_edt(marine_id == 0, return_indices=True)
    marine_id[miss_sea] = marine_id[iy[miss_sea], ix[miss_sea]]
marine_id[~sea_bool] = 0
np.save(PROC / "marine_id.npy", marine_id.astype(np.uint16))
(PROC / "marine_names.json").write_text(json.dumps(marine_names, indent=2))
log(f"  marine_id saved: {len(marine_names)-1} named seas/oceans")

# ---------------------------------------------------------------------------
# 8. WorldClim 2.1 Monthly Climate (12 months tavg & prec at 1/4 res)
# ---------------------------------------------------------------------------
log("8/8 Reprojecting WorldClim 2.1 monthly climate (tavg & prec)...")
ch, cw = MAP_H // 4, MAP_W // 4
c_tf = TRANSFORM * TRANSFORM.scale(4, 4)
for var in ("tavg", "prec"):
    arr = np.zeros((12, ch, cw), dtype=np.float32)
    zpath = RAW / "worldclim" / f"wc2.1_10m_{var}.zip"
    with zipfile.ZipFile(zpath) as zf:
        tifs = sorted([n for n in zf.namelist() if n.endswith(".tif")])
    for i, tif in enumerate(tifs[:12]):
        dst = np.full((ch, cw), np.nan, dtype=np.float32)
        with rasterio.open(f"zip://{zpath}!{tif}") as src:
            reproject(
                source=rasterio.band(src, 1),
                destination=dst,
                src_transform=src.transform,
                src_crs=src.crs,
                src_nodata=src.nodata,
                dst_transform=c_tf,
                dst_crs=PROJ,
                dst_nodata=np.nan,
                resampling=Resampling.bilinear,
                num_threads=4,
            )
        arr[i] = dst
    np.save(PROC / f"climate_{var}.npy", arr)

log("STAGE 3-5 COMPLETE.")
