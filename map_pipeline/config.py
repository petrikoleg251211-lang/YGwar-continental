"""Global configuration for the YGwar continental map pipeline.

Every geographic layer is transformed with the SAME projection (PROJ string
below) onto the SAME pixel grid (MAP_W x MAP_H, PIXEL_KM km per pixel,
origin at the top-left corner X0/Y1 in projected kilometres).
"""
import os, pathlib

# --------------------------------------------------------------------------
# Paths
# --------------------------------------------------------------------------
REPO = pathlib.Path(__file__).resolve().parents[1]          # YGwar mod root
PIPE = REPO / "map_pipeline"
DATA = pathlib.Path(os.environ.get("YGW_DATA", pathlib.Path.home() / "ygwar_data"))
RAW = DATA / "raw"
PROC = DATA / "processed"
OUT = DATA / "out"              # staging copy of generated game files
PREVIEW = REPO / "map_pipeline" / "previews"
REPORTS = REPO / "map_pipeline" / "reports"
for p in (PROC, OUT, PREVIEW, REPORTS):
    p.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------------------------------
# Projection: Lambert Conformal Conic, standard parallels 35N / 65N
# (same parallels as the official European LCC, EPSG:3034), re-centred on
# 20E / 46N so the central meridian passes through the Balkans (the focus of
# YGwar), giving minimum distortion there and a symmetric fan over Iceland
# (west) and Iran / Arabia (east).  Conformal => province and coastline shapes
# are locally undistorted, which matters more than equal area for a game map.
# --------------------------------------------------------------------------
PROJ = "+proj=lcc +lat_1=35 +lat_2=65 +lat_0=46 +lon_0=20 +x_0=0 +y_0=0 +ellps=WGS84 +units=km +no_defs"

# Map raster.  HOI4 requires width/height to be multiples of 256 and the total
# pixel area to stay below ~13.24 Mpx (engine limit, see docs).  3840x3328 =
# 12,779,520 px.  The extent was chosen to contain Iceland, the Azores,
# the Canary Islands and Mauritania (west), Svalbard (north), Aden / Socotra
# and the Sahel (south), and the whole of Iran and Oman (east).
MAP_W, MAP_H = 3840, 3328
PIXEL_KM = 2.28                       # km per pixel at the standard parallels
X0 = -4250.0                          # projected km of the left edge
Y1 = 4120.0                           # projected km of the top edge
X1 = X0 + MAP_W * PIXEL_KM
Y0 = Y1 - MAP_H * PIXEL_KM

# Affine transform (rasterio style): pixel (col,row) -> projected km
from affine import Affine  # noqa: E402
TRANSFORM = Affine(PIXEL_KM, 0.0, X0, 0.0, -PIXEL_KM, Y1)

# Target province counts (land + sea ~= 18,000)
TARGET_TOTAL = 18000
TARGET_SEA = 2700
TARGET_LAKE = 60          # approximate; lakes are taken from data, not forced
TARGET_LAND = TARGET_TOTAL - TARGET_SEA - TARGET_LAKE

# HOI4 constants
SEA_LEVEL = 95            # heightmap value of the water plane (Y = 9.5)
MIN_PROVINCE_PX = 12      # engine warns below 8 px; keep a margin
MAX_BOX_W = MAP_W // 8    # engine "TOO LARGE BOX" limits
MAX_BOX_H = MAP_H // 8
START_DATE = "1990.1.1"
