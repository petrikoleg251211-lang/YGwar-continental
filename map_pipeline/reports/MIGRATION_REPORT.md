# YGwar Continental Map — Legacy State & Province Migration Report

## State ID Compatibility (`1..180`)
All **180 legacy YGwar state IDs** (`1..120` Yugoslavia, `121..132` Albania, `133..152` Hungary, `153..180` Bulgaria) were preserved 1-to-1 at their real geographical coordinates on the new continental map. Consequently:
- `common/scripted_effects/YGwar_secession_effects.txt` (180 state transfers & core swaps) remains valid.
- `common/scripted_effects/YGwar_core_effects.txt` remains valid.
- All 15 existing `history/countries/*.txt` capital IDs remain valid.
- Continental states begin at `id = 181` through `id = 1402`.

## Province ID Replacement & OOB Migration
Because the old 2,466-province regional map was replaced by the new 17,857-province continental map, all old province IDs (`1..2466`) were retired and replaced by continental IDs (`1..17857`).
- Total OOB `location = <id>` entries migrated across `history/units/YUG_OOB.txt`, `ALB_OOB.txt`, `HUN_OOB.txt`: **132**.

### Sample Migrated OOB References
| OOB File | Old Province ID | Preserved State ID | New Continental Province ID |
|---|---:|---:|---:|
| `ALB_OOB.txt` | 974 | 121 | 75 |
| `ALB_OOB.txt` | 1001 | 122 | 82 |
| `ALB_OOB.txt` | 948 | 123 | 90 |
| `ALB_OOB.txt` | 1081 | 124 | 116 |
| `ALB_OOB.txt` | 1108 | 125 | 72 |
| `ALB_OOB.txt` | 1110 | 126 | 71 |
| `ALB_OOB.txt` | 1169 | 127 | 74 |
| `ALB_OOB.txt` | 1031 | 128 | 78 |
| `ALB_OOB.txt` | 1056 | 129 | 77 |
| `ALB_OOB.txt` | 1083 | 130 | 79 |
| `ALB_OOB.txt` | 1201 | 131 | 86 |
| `ALB_OOB.txt` | 1139 | 132 | 73 |
| `HUN_OOB.txt` | 521 | 133 | 4718 |
| `HUN_OOB.txt` | 531 | 134 | 4727 |
| `HUN_OOB.txt` | 558 | 135 | 4859 |
| `HUN_OOB.txt` | 584 | 136 | 4861 |
| `HUN_OOB.txt` | 591 | 137 | 4737 |
| `HUN_OOB.txt` | 619 | 138 | 4966 |
| `HUN_OOB.txt` | 624 | 139 | 4942 |
| `HUN_OOB.txt` | 646 | 140 | 4834 |
| `HUN_OOB.txt` | 660 | 141 | 4719 |
| `HUN_OOB.txt` | 681 | 142 | 4819 |
| `HUN_OOB.txt` | 688 | 143 | 4745 |
| `HUN_OOB.txt` | 705 | 144 | 4844 |
| `HUN_OOB.txt` | 746 | 145 | 4786 |
| `HUN_OOB.txt` | 1248 | 146 | 4775 |
| `HUN_OOB.txt` | 1253 | 147 | 4752 |
| `HUN_OOB.txt` | 1266 | 148 | 4892 |
| `HUN_OOB.txt` | 1271 | 149 | 4781 |
| `HUN_OOB.txt` | 1288 | 150 | 4826 |
