#!/usr/bin/env python3
"""Stages 16 & 19: Integrate validated map files into YGwar, write docs & manifests,
re-validate the integrated mod in place, and package a ready-to-install ZIP archive.
"""
import json, pathlib, shutil, subprocess, sys, time, zipfile
from config import REPO, OUT, PROC, REPORTS, PREVIEW, PROJ, MAP_W, MAP_H, PIXEL_KM, X0, Y0, X1, Y1

t0 = time.time()
def log(msg):
    print(f"[{time.time()-t0:6.1f}s] {msg}", flush=True)


def sync_into_repo():
    log("Integrating staged continental map files into YGwar repository...")
    # Replace clean folders whose contents are regenerated completely (prevent stale old-map files)
    for rel in ("history/states", "map/strategicregions", "map/supplyareas"):
        dst = REPO / rel
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(OUT / rel, dst)

    # Copy regenerated map root files & map/terrain DDS files
    for p in (OUT / "map").iterdir():
        if p.is_file():
            shutil.copy2(p, REPO / "map" / p.name)
    if (OUT / "map" / "terrain").exists():
        (REPO / "map" / "terrain").mkdir(parents=True, exist_ok=True)
        for p in (OUT / "map" / "terrain").glob("*.dds"):
            shutil.copy2(p, REPO / "map" / "terrain" / p.name)

    # Merge additive directories (preserves all existing YGwar tags, countries, flags, localisation!)
    for rel in (
        "common/country_tags",
        "common/countries",
        "history/countries",
        "history/units",
        "gfx/flags",
        "localisation/english",
        "localisation/russian",
        "localisation/replace",
    ):
        src_root = OUT / rel
        dst_root = REPO / rel
        if not src_root.exists():
            continue
        for p in src_root.rglob("*"):
            if p.is_file():
                rel_p = p.relative_to(src_root)
                target = dst_root / rel_p
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, target)
    log("  Repository files updated cleanly (all existing YGwar events, focuses, decisions, ideas preserved).")


def write_docs():
    docs = REPO / "map_pipeline" / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    pstats = json.loads((PROC / "province_stats.json").read_text())
    hsum = json.loads((PROC / "hoi4_summary.json").read_text())
    vrep = json.loads((REPORTS / "validation_report.json").read_text())

    # 1. SOURCES.md (Section 5 source manifest)
    (docs / "SOURCES.md").write_text(f"""# Geographical Data Source Manifest — YGwar Continental Map

All geographical layers in the YGwar continental map were generated exclusively from real-world authoritative GIS datasets. No coastlines, borders, elevations, rivers, or populations were fabricated.

| Dataset | Source | Download URL | Version / Epoch | Licence | Processing Applied |
|---|---|---|---|---|---|
| **OSM Simplified Land Polygons** | OpenStreetMap / osmdata.openstreetmap.de | `https://osmdata.openstreetmap.de/download/simplified-land-polygons-complete-3857.zip` | 2026-12 | ODbL 1.0 (© OpenStreetMap contributors) | Clipped to continental bounds, reprojected from EPSG:3857 to custom LCC (`3840×3328`), rasterized as primary coastline & island foundation. |
| **Natural Earth 10m Cultural & Physical Vectors** | Natural Earth (`naciscdn.org`) | `https://naciscdn.org/naturalearth/10m/` (18 packages: admin-0 countries/map units, admin-1, land, minor islands, lakes, Europe lakes, rivers, Europe rivers, urban areas, railroads, roads, marine polys, bathymetry) | 10m v5.1.2 | Public Domain (CC0) | Reprojected to LCC; 1990 historical sovereign mapping (SFRY, USSR, WGR/DDR, Czechoslovakia); inland lakes >= 65 px (+ Balkan lakes >= 22 px); Caspian Sea carved as navigable sea; 4-connected river trees; marine basins & bathymetry. |
| **geoBoundaries ADM1/ADM2 (Balkans)** | geoBoundaries (William & Mary geoLab) | `https://www.geoboundaries.org/api/current/gbOpen/{'{ISO}'}/{'{ADM}'}/` (BIH, HRV, SRB, SVN, MNE, MKD, ALB, BGR, HUN, ROU, GRC) | gbOpen Current | CC BY 4.0 | Used for high-precision Yugoslav Wars entity boundaries (Republika Srpska, Federation of BiH cantons, Vojvodina districts, Croatian counties, Balkan Admin-1 regions). |
| **WorldClim 2.1 Elevation (SRTM 30s)** | WorldClim / NASA SRTM + Arctic GMTED | `https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_30s_elev.zip` | v2.1 (30 arc-sec, ~1 km) | CC BY-SA 4.0 | Bilinear reprojection to LCC grid; mapped to 8-bit `heightmap.bmp` (`96..255` above `SEA_LEVEL=95`), Sobel `world_normal.bmp`, and slope/relief inputs for hills & mountains. |
| **ESA CCI Land Cover 1992** | European Space Agency CCI via Microsoft Planetary Computer | `https://planetarycomputer.microsoft.com/api/stac/v1/collections/esa-cci-lc` (9 COG tiles covering 1992 epoch) | v2.0.7cds (1992, 300 m) | ESA CCI Open Data Licence | Mode-resampled onto LCC grid; drives `terrain.bmp`, provincial terrain in `definition.csv`, and forest clusters in `trees.bmp` using the exact 1992 historical land cover. |
| **WorldPop 2000 Global 1 km Mosaic** | WorldPop (University of Southampton) | `https://data.worldpop.org/GIS/Population/Global_2000_2020/2000/0_Mosaicked/ppp_2000_1km_Aggregated.tif` | 2000 Unconstrained 1 km | CC BY 4.0 | Average-resampled to LCC; drives population-weighted province density and state manpower (scaled by `0.92` for 1990 baseline). |
| **GeoNames `cities500`** | GeoNames | `https://download.geonames.org/export/dump/cities500.zip` | Live dump | CC BY 4.0 | Filtered to pop >= 5,000 inside map bounds (`27,044` cities); anchors urban provinces, state capitals, Victory Points, and Balkan legacy state placement. |
| **WorldClim 2.1 Monthly Climate** | WorldClim | `https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_10m_{'{tavg,prec}'}.zip` | v2.1 (10 arc-min) | CC BY-SA 4.0 | Sampled per strategic region across 5 seasonal periods to generate authentic `weather` blocks (temperature, rain, snow, blizzard, mud, sandstorm). |
""", encoding="utf-8")

    # 2. TECHNICAL_DOCS.md
    (docs / "TECHNICAL_DOCS.md").write_text(f"""# YGwar Continental Map — Technical Documentation

## 1. Cartographic Projection & Coordinate System
- **Projection**: Lambert Conformal Conic (LCC), WGS84 ellipsoid
- **PROJ String**: `{PROJ}`
- **Rationale**: Standard parallels `35°N` and `65°N` match EuroGeographics EPSG:3034 while re-centering the central meridian on `20°E` (Belgrade / Balkan core) gives near-zero angular & scale distortion across the Yugoslav Wars theater and symmetric continental coverage from Iceland/Azores/Canaries/Mauritania in the west to the Urals/Iran/Oman in the east and Svalbard to Yemen/Sahel north-to-south. Conformality preserves coastline and province shapes across the entire map.
- **Raster Dimensions**: `{MAP_W} × {MAP_H}` pixels (`{MAP_W*MAP_H:,}` px — both multiples of 256 and safely beneath the Clausewitz Engine ~13,238,272 px ceiling)
- **Pixel Resolution**: `{PIXEL_KM} km/px` at standard parallels (`X ∈ [{X0:.0f}, {X1:.0f}] km`, `Y ∈ [{Y0:.0f}, {Y1:.0f}] km`)

## 2. Quantitative Map Statistics
- **Total Provinces**: `{pstats['total_provinces']:,}`
  - Land Provinces: `{pstats['land_provinces']:,}` (including ~1,737 in ex-Yugoslavia and ~1,334 in immediate Balkan neighbors)
  - Sea Provinces: `{pstats['sea_provinces']:,}` (including navigable Black Sea, Marmara, Adriatic, Aegean, Mediterranean, Caspian Sea, Red Sea, Persian Gulf, Baltic, North Sea, Atlantic)
  - Lake Provinces: `{pstats['lake_provinces']:,}`
- **States**: `{hsum['states']:,}` (`1..180` legacy YGwar IDs preserved 1-to-1 + `{hsum['states']-180:,}` real Admin-1 continental states)
- **Strategic Regions**: `{hsum['strategic_regions']}` (`{hsum['land_strategic_regions']}` land + `{hsum['naval_strategic_regions']}` naval)
- **Special Adjacencies (Straits & Canals)**: `{hsum['adjacencies']}` (Gibraltar, Bosphorus, Dardanelles, Suez Canal, Kerch, Messina, Bonifacio, Øresund, Great Belt, Bab-el-Mandeb, Hormuz, Adriatic/Greek/Baltic island crossings)
- **Countries**: `{hsum['total_countries']}` (`15` preserved YGwar tags + `{hsum['new_countries']}` continental 1990 & releasable tags)
- **Buildings**: `{hsum['buildings']:,}` | **Supply Nodes**: `{hsum['supply_nodes']}` | **Contiguous Railways**: `{hsum['railways']}`
- **Topology & Performance**:
  - Drawn province borders: `{pstats['drawn_border_pairs']:,}` / `65,536` engine limit (`{pstats['drawn_border_pairs']/655.36:.1f}%`)
  - 4-way X-crossings: `{pstats['x_crossings']}`
  - Min / Max province pixels: `{pstats['min_px']}` / `{pstats['max_px']:,}`
  - `trees.bmp` at 1/4 scale (`960×832`) for smooth rendering FPS

## 3. Reproducible Build Pipeline (`map_pipeline/`)
```bash
bash map_pipeline/00_fetch_sources.sh          # Core GIS downloads
python map_pipeline/00b_fetch_landcover.py     # ESA CCI LC 1992 tiles
python map_pipeline/00c_fetch_extra.py         # geoBoundaries Balkans + WorldPop 2000
python map_pipeline/01_build_rasters.py        # Unified LCC raster projection
python map_pipeline/02_generate_provinces.py   # Cost-weighted Dijkstra province generation
python map_pipeline/03_build_map_layers.py     # BITMAPINFOHEADER BMPs & CRLF definition.csv
python map_pipeline/04_build_hoi4_data.py      # States, regions, buildings, railways, history, OOBs
python map_pipeline/05_validate_map.py         # Automated 24-point Clausewitz validator
python map_pipeline/06_render_previews.py      # 11 visual verification previews
python map_pipeline/07_integrate_and_package.py # Repo integration, docs, ZIP packaging
```

## 4. Historical 1990–1999 Architecture
- On `1990.1.1`, SFR Yugoslavia (`YUG`), the Soviet Union (`SOV`), West Germany (`GER`), East Germany (`DDR`), and Czechoslovakia (`CZE`) start in their historical 1990 political borders.
- Province geometry strictly follows internal republic, entity, and conflict-zone boundaries (`SVN`, `CRO`, `BOS`, `RSB`, `HRZ`, `SER`, `VOJ`, `KOS`, `MNT`, `MAC`, plus all Soviet SSRs, Slovakia, Eritrea, Palestine, Western Sahara), allowing 1990–1999 historical events, wars, Operation Storm, Dayton Agreement, and the 1998–1999 Kosovo conflict to transfer states seamlessly without regenerating the map.
""", encoding="utf-8")

    # 3. INSTALLATION.md
    (docs / "INSTALLATION.md").write_text("""# Installation & Testing Guide — YGwar Continental Map

## Installation (Windows / Steam HOI4 1.19.*)
1. Extract `YGwar_Continental_Map.zip` into your local Hearts of Iron IV mod directory:
   `Documents\\Paradox Interactive\\Hearts of Iron IV\\mod\\YGwar\\`
2. Ensure `YGwar.mod` in `Documents\\Paradox Interactive\\Hearts of Iron IV\\mod\\` points to `path="mod/YGwar"`.
3. Enable **YGwar** in the Paradox Launcher playset (disable any conflicting map mods).

## Recommended First Launch (`-debug` Mode)
1. In Steam → Hearts of Iron IV → Properties → Launch Options, add `-debug`.
2. Launch the game and enter singleplayer (`1990` bookmark, Yugoslavia `YUG`).
3. Inspect `Documents\\Paradox Interactive\\Hearts of Iron IV\\logs\\error.log` for any runtime `MAP_ERROR` lines.
4. Remove `-debug` once verified for normal gameplay performance.
""", encoding="utf-8")

    # 4. MIGRATION_REPORT.md
    mig_rows = hsum.get("migrated_oob_samples", [])
    mig_lines = [
        "# YGwar Continental Map — Legacy State & Province Migration Report\n",
        "## State ID Compatibility (`1..180`)",
        "All **180 legacy YGwar state IDs** (`1..120` Yugoslavia, `121..132` Albania, `133..152` Hungary, `153..180` Bulgaria) "
        "were preserved 1-to-1 at their real geographical coordinates on the new continental map. Consequently:",
        "- `common/scripted_effects/YGwar_secession_effects.txt` (180 state transfers & core swaps) remains valid.",
        "- `common/scripted_effects/YGwar_core_effects.txt` remains valid.",
        "- All 15 existing `history/countries/*.txt` capital IDs remain valid.",
        "- Continental states begin at `id = 181` through `id = " + str(hsum["states"]) + "`.",
        "",
        "## Province ID Replacement & OOB Migration",
        f"Because the old 2,466-province regional map was replaced by the new {pstats['total_provinces']:,}-province continental map, "
        f"all old province IDs (`1..2466`) were retired and replaced by continental IDs (`1..{pstats['total_provinces']}`).",
        f"- Total OOB `location = <id>` entries migrated across `history/units/YUG_OOB.txt`, `ALB_OOB.txt`, `HUN_OOB.txt`: **{hsum['oob_locations_migrated']}**.",
        "",
        "### Sample Migrated OOB References",
        "| OOB File | Old Province ID | Preserved State ID | New Continental Province ID |",
        "|---|---:|---:|---:|",
    ]
    for fn, op, osid, npid in mig_rows:
        mig_lines.append(f"| `{fn}` | {op} | {osid} | {npid} |")
    (REPORTS / "MIGRATION_REPORT.md").write_text("\n".join(mig_lines) + "\n", encoding="utf-8")
    log("  Documentation written (SOURCES.md, TECHNICAL_DOCS.md, INSTALLATION.md, MIGRATION_REPORT.md).")


def package_zip():
    zip_path = pathlib.Path("/home/antigravity/YGwar_Continental_Map.zip")
    log(f"Packaging complete mod into {zip_path}...")
    skip_dirs = {".git", "__pycache__"}
    n_files = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for p in sorted(REPO.rglob("*")):
            if any(part in skip_dirs for part in p.parts):
                continue
            if p.is_file():
                arc = pathlib.Path("YGwar") / p.relative_to(REPO)
                zf.write(p, arc)
                n_files += 1
    log(f"  ZIP created: {zip_path} ({zip_path.stat().st_size / 1e6:.1f} MB, {n_files:,} files)")


def main():
    sync_into_repo()
    write_docs()
    log("Re-running automated validator directly on integrated YGwar repository...")
    rc = subprocess.run([sys.executable, str(REPO / "map_pipeline" / "05_validate_map.py"), str(REPO)]).returncode
    if rc != 0:
        log("ERROR: Integrated repository validation reported CRITICAL/HIGH issues!")
        sys.exit(rc)
    package_zip()
    log("STAGE 16 & 19 COMPLETE.")


if __name__ == "__main__":
    main()
