# Geographical Data Source Manifest — YGwar Continental Map

All geographical layers in the YGwar continental map were generated exclusively from real-world authoritative GIS datasets. No coastlines, borders, elevations, rivers, or populations were fabricated.

| Dataset | Source | Download URL | Version / Epoch | Licence | Processing Applied |
|---|---|---|---|---|---|
| **OSM Simplified Land Polygons** | OpenStreetMap / osmdata.openstreetmap.de | `https://osmdata.openstreetmap.de/download/simplified-land-polygons-complete-3857.zip` | 2026-12 | ODbL 1.0 (© OpenStreetMap contributors) | Clipped to continental bounds, reprojected from EPSG:3857 to custom LCC (`3840×3328`), rasterized as primary coastline & island foundation. |
| **Natural Earth 10m Cultural & Physical Vectors** | Natural Earth (`naciscdn.org`) | `https://naciscdn.org/naturalearth/10m/` (18 packages: admin-0 countries/map units, admin-1, land, minor islands, lakes, Europe lakes, rivers, Europe rivers, urban areas, railroads, roads, marine polys, bathymetry) | 10m v5.1.2 | Public Domain (CC0) | Reprojected to LCC; 1990 historical sovereign mapping (SFRY, USSR, WGR/DDR, Czechoslovakia); inland lakes >= 65 px (+ Balkan lakes >= 22 px); Caspian Sea carved as navigable sea; 4-connected river trees; marine basins & bathymetry. |
| **geoBoundaries ADM1/ADM2 (Balkans)** | geoBoundaries (William & Mary geoLab) | `https://www.geoboundaries.org/api/current/gbOpen/{ISO}/{ADM}/` (BIH, HRV, SRB, SVN, MNE, MKD, ALB, BGR, HUN, ROU, GRC) | gbOpen Current | CC BY 4.0 | Used for high-precision Yugoslav Wars entity boundaries (Republika Srpska, Federation of BiH cantons, Vojvodina districts, Croatian counties, Balkan Admin-1 regions). |
| **WorldClim 2.1 Elevation (SRTM 30s)** | WorldClim / NASA SRTM + Arctic GMTED | `https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_30s_elev.zip` | v2.1 (30 arc-sec, ~1 km) | CC BY-SA 4.0 | Bilinear reprojection to LCC grid; mapped to 8-bit `heightmap.bmp` (`96..255` above `SEA_LEVEL=95`), Sobel `world_normal.bmp`, and slope/relief inputs for hills & mountains. |
| **ESA CCI Land Cover 1992** | European Space Agency CCI via Microsoft Planetary Computer | `https://planetarycomputer.microsoft.com/api/stac/v1/collections/esa-cci-lc` (9 COG tiles covering 1992 epoch) | v2.0.7cds (1992, 300 m) | ESA CCI Open Data Licence | Mode-resampled onto LCC grid; drives `terrain.bmp`, provincial terrain in `definition.csv`, and forest clusters in `trees.bmp` using the exact 1992 historical land cover. |
| **WorldPop 2000 Global 1 km Mosaic** | WorldPop (University of Southampton) | `https://data.worldpop.org/GIS/Population/Global_2000_2020/2000/0_Mosaicked/ppp_2000_1km_Aggregated.tif` | 2000 Unconstrained 1 km | CC BY 4.0 | Average-resampled to LCC; drives population-weighted province density and state manpower (scaled by `0.92` for 1990 baseline). |
| **GeoNames `cities500`** | GeoNames | `https://download.geonames.org/export/dump/cities500.zip` | Live dump | CC BY 4.0 | Filtered to pop >= 5,000 inside map bounds (`27,044` cities); anchors urban provinces, state capitals, Victory Points, and Balkan legacy state placement. |
| **WorldClim 2.1 Monthly Climate** | WorldClim | `https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_10m_{tavg,prec}.zip` | v2.1 (10 arc-min) | CC BY-SA 4.0 | Sampled per strategic region across 5 seasonal periods to generate authentic `weather` blocks (temperature, rain, snow, blizzard, mud, sandstorm). |




## Real Historical Portraits (Wikimedia Commons)
- **Dataset**: 350 real archival 1990s historical photographs of heads of state, military commanders, air force chiefs, admirals, and cabinet ministers (covering 390/899 character slots with exact individual historical portraits + 7 real archival Wikimedia Commons period fallbacks; **zero AI-generated portraits**).
- **Source**: Wikimedia Commons via Wikipedia MediaWiki API (`en/ru/sr/hr/de/fr/es/it/pl/tr/uk/sv/no/fi/nl/cs.wikipedia.org`).
- **License**: Public Domain / Creative Commons (CC BY / CC BY-SA / GFDL per individual Wikimedia Commons file pages).
- **Processing Applied**: Face/top-weighted crop to `156×210`, unified YGwar *"Balkan Signal ’91"* Cold-Steel Teal & Warm Sodium-Amber CRT broadcast grading, exported as uncompressed 32-bit ARGB DDS (`gfx/leaders/YGwar/*.dds`).

## 2D Icons, Loading Screens & Original OST
- **Technology, Equipment & Focus Icons**: Original procedural 2D ARGB DDS blueprints (`gfx/interface/technologies/`, `gfx/interface/goals/`).
- **Soundtrack (`music/*.ogg`)**: Original DSP-synthesized stereo 44.1 kHz Ogg Vorbis compositions (`YGwar FM '91 OST`).
