# YGwar Continental Map — Automated Validation Report

- **Target**: `/home/antigravity/repos/YGwar`
- **Resolution**: `3840x3328` (12,779,520 px)
- **Provinces**: `17,857` total (`14,991` land, `2,742` sea, `124` lake)
- **States**: `1,402` | **Strategic Regions**: `83` | **Adjacencies**: `18`
- **Drawn Province Borders**: `48,374` / 65,536 | **X-Crossings**: `0`
- **Min / Max Province Pixels**: `12` / `21,129`
- **Rivers**: `44,782` px (`352` sources, `186` merges)
- **Buildings**: `46,518` | **Supply Nodes**: `453` | **Railways**: `838`

## Severity Summary
| Severity | Count |
|---|---:|
| **CRITICAL** | 0 |
| **HIGH** | 0 |
| **MEDIUM** | 0 |
| **LOW** | 0 |
| **INFO** | 2 |

## Findings

- **[INFO]** `border_cap`: Drawn province borders: 48,374 / 65,536 (73.8% of cap)
- **[INFO]** `connectivity`: Single-province coastal islands: 226 (reachable via sea/ports)

## Actual HOI4 Engine Testing Status

The Hearts of Iron IV game binary is not installed in this Linux cloud build environment. All binary file formats (BITMAPINFOHEADER, uncompressed 8/24-bit BMPs, CRLF CSV, TGA flags), topology invariants (0 X-crossings, bounding boxes, min pixel size, <65,536 borders, 4-connected river trees), and cross-file references (states, strategic regions, buildings, railways, adjacencies, capitals, OOBs) were verified automatically. Live launch in HOI4 `-debug` mode remains to be verified on the user's Windows installation.
