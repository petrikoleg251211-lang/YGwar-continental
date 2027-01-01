# YGwar Continental Map — Technical Documentation

## 1. Cartographic Projection & Coordinate System
- **Projection**: Lambert Conformal Conic (LCC), WGS84 ellipsoid
- **PROJ String**: `+proj=lcc +lat_1=35 +lat_2=65 +lat_0=46 +lon_0=20 +x_0=0 +y_0=0 +ellps=WGS84 +units=km +no_defs`
- **Rationale**: Standard parallels `35°N` and `65°N` match EuroGeographics EPSG:3034 while re-centering the central meridian on `20°E` (Belgrade / Balkan core) gives near-zero angular & scale distortion across the Yugoslav Wars theater and symmetric continental coverage from Iceland/Azores/Canaries/Mauritania in the west to the Urals/Iran/Oman in the east and Svalbard to Yemen/Sahel north-to-south. Conformality preserves coastline and province shapes across the entire map.
- **Raster Dimensions**: `3840 × 3328` pixels (`12,779,520` px — both multiples of 256 and safely beneath the Clausewitz Engine ~13,238,272 px ceiling)
- **Pixel Resolution**: `2.28 km/px` at standard parallels (`X ∈ [-4250, 4505] km`, `Y ∈ [-3468, 4120] km`)

## 2. Quantitative Map Statistics
- **Total Provinces**: `17,857`
  - Land Provinces: `14,991` (including ~1,737 in ex-Yugoslavia and ~1,334 in immediate Balkan neighbors)
  - Sea Provinces: `2,742` (including navigable Black Sea, Marmara, Adriatic, Aegean, Mediterranean, Caspian Sea, Red Sea, Persian Gulf, Baltic, North Sea, Atlantic)
  - Lake Provinces: `124`
- **States**: `1,402` (`1..180` legacy YGwar IDs preserved 1-to-1 + `1,222` real Admin-1 continental states)
- **Strategic Regions**: `83` (`62` land + `21` naval)
- **Special Adjacencies (Straits & Canals)**: `18` (Gibraltar, Bosphorus, Dardanelles, Suez Canal, Kerch, Messina, Bonifacio, Øresund, Great Belt, Bab-el-Mandeb, Hormuz, Adriatic/Greek/Baltic island crossings)
- **Countries**: `92` (`15` preserved YGwar tags + `77` continental 1990 & releasable tags)
- **Buildings**: `46,518` | **Supply Nodes**: `453` | **Contiguous Railways**: `838`
- **Topology & Performance**:
  - Drawn province borders: `48,374` / `65,536` engine limit (`73.8%`)
  - 4-way X-crossings: `0`
  - Min / Max province pixels: `12` / `21,129`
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
