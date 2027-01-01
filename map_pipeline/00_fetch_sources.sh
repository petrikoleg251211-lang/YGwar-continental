#!/usr/bin/env bash
# YGwar continental map - raw source data download.
# Downloads all real-world geographic datasets used by the pipeline into $YGW_DATA/raw.
# Re-running is safe (existing files are skipped). See SOURCES.md for licences.
set -euo pipefail
YGW_DATA="${YGW_DATA:-$HOME/ygwar_data}"
RAW="$YGW_DATA/raw"
mkdir -p "$RAW/ne" "$RAW/osm" "$RAW/etopo" "$RAW/geonames" "$RAW/worldclim" "$RAW/geoboundaries" "$RAW/pop" "$RAW/landcover"

fetch() { # url dest
  if [ -s "$2" ]; then echo "skip $2"; return; fi
  echo "get  $1"; curl -fL --retry 5 --retry-delay 10 -sS -o "$2.part" "$1" && mv "$2.part" "$2"
}

NE=https://naciscdn.org/naturalearth/10m
for f in cultural/ne_10m_admin_0_countries cultural/ne_10m_admin_0_map_units cultural/ne_10m_admin_1_states_provinces \
         cultural/ne_10m_populated_places cultural/ne_10m_urban_areas cultural/ne_10m_railroads cultural/ne_10m_roads \
         physical/ne_10m_land physical/ne_10m_minor_islands physical/ne_10m_lakes physical/ne_10m_lakes_europe \
         physical/ne_10m_rivers_lake_centerlines physical/ne_10m_rivers_europe physical/ne_10m_geography_regions_polys \
         physical/ne_10m_geography_marine_polys physical/ne_10m_coastline physical/ne_10m_ocean; do
  fetch "$NE/$f.zip" "$RAW/ne/$(basename $f).zip"
done

fetch https://osmdata.openstreetmap.de/download/simplified-land-polygons-complete-3857.zip "$RAW/osm/simplified-land-polygons-complete-3857.zip"
fetch https://www.ngdc.noaa.gov/thredds/fileServer/global/ETOPO2022/60s/60s_surface_elev_netcdf/ETOPO_2022_v1_60s_N90W180_surface.nc "$RAW/etopo/ETOPO_2022_v1_60s_N90W180_surface.nc"
fetch https://download.geonames.org/export/dump/cities500.zip "$RAW/geonames/cities500.zip"
fetch https://download.geonames.org/export/dump/countryInfo.txt "$RAW/geonames/countryInfo.txt"
for v in tavg tmin tmax prec; do
  fetch https://geodata.ucdavis.edu/climate/worldclim/2_1/base/wc2.1_10m_$v.zip "$RAW/worldclim/wc2.1_10m_$v.zip"
done
echo "core downloads done"
