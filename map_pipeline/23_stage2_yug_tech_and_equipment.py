#!/usr/bin/env python3
"""
STAGE 2: Yugoslav-Exclusive Technology Tree & Real 1990-2000 Equipment
- 12 Yugoslav tags: YUG, SVN, CRO, BOS, SER, MNT, MAC, VOJ, KOS, RSB, RSK, HRZ
  receive ONLY custom YGwar technologies (zero vanilla technologies in their history!).
- 7 dedicated research tabs in interface/countrytechtreeview.gui:
    1. ygwar_infantry_folder     (Піхота: M70, M76, M21, Osa/Zolja, Strela/Igla, TO/Milicija)
    2. ygwar_armor_folder        (Танки та БМП: T-55A, M-84, M-84A, M-95 Degman, BVP M-80A, BOV-M)
    3. ygwar_artillery_folder    (Артилерія: D-30J/2S1 Gvozdika, M-84 Nora, Plamen, Oganj, Orkan)
    4. ygwar_air_folder          (Авіація: G-4 Super Galeb, J-22 Orao, MiG-21bis, MiG-29B, SAM)
    5. ygwar_navy_folder         (Флот: Koncar RTOP-401, Kotor VPBR-33, Heroj/Sava subs, ASM)
    6. ygwar_electronics_folder  (Електроніка: RUP-12, P-18/TPS-70 radars, EW, C4I, UAVs)
    7. ygwar_industry_folder     (Промисловість: Zastava/Djuro Djakovic, conversion, synthetic oil)
- Real DLC-safe equipment definitions in common/units/equipment/YGwar_yug_equipment.txt
  and custom battalions in common/units/YGwar_yug_units.txt.
- Custom 2D ARGB DDS icons for every technology & equipment item.
- Trilingual localisation: English, Russian, Ukrainian (UTF-8 BOM).
"""
import os
import re
import glob
import struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont

MOD = "/home/antigravity/repos/YGwar"
YUG_TAGS = ("YUG", "SVN", "CRO", "BOS", "SER", "MNT", "MAC", "VOJ", "KOS", "RSB", "RSK", "HRZ")

FOLDERS = [
    ("ygwar_infantry_folder",    "army",     "Піхота",       "Infantry",      "Пехота",       (72, 118, 92)),
    ("ygwar_armor_folder",       "army",     "Танки та БМП", "Armor & IFVs",  "Танки и БМП",  (118, 98, 66)),
    ("ygwar_artillery_folder",   "army",     "Артилерія",    "Artillery",     "Артиллерия",   (132, 82, 62)),
    ("ygwar_air_folder",         "air",      "Авіація",      "Aviation",      "Авиация",      (66, 108, 138)),
    ("ygwar_navy_folder",        "navy",     "Флот",         "Navy",          "Флот",         (48, 86, 126)),
    ("ygwar_electronics_folder", "all",      "Електроніка",  "Electronics",   "Электроника",  (62, 124, 126)),
    ("ygwar_industry_folder",    "civilian", "Промисловість","Industry",      "Промышленность",(116, 104, 72)),
]

# Equipment definitions (real producible 1990-2000 Yugoslav hardware, 100% DLC-safe)
EQUIPMENT_TXT = """# YGwar Stage 2 — Real Yugoslav 1990-2000 Equipment (DLC-independent)
equipments = {

\t# ===================== INFANTRY SMALL ARMS =====================
\tyug_m70_equipment = {
\t\tyear = 1990
\t\tarchetype = infantry_equipment
\t\tpriority = 10
\t\tvisual_level = 0
\t\tactive = no
\t\treliability = 0.90
\t\tsoft_attack = 6.5
\t\thard_attack = 1.2
\t\tdefense = 24
\t\tbreakthrough = 3.5
\t\tbuild_cost_ic = 0.50
\t\tresources = { steel = 2 }
\t}
\tyug_m76_equipment = {
\t\tyear = 1992
\t\tarchetype = infantry_equipment
\t\tparent = yug_m70_equipment
\t\tpriority = 15
\t\tvisual_level = 1
\t\tactive = no
\t\treliability = 0.90
\t\tsoft_attack = 8.5
\t\thard_attack = 1.8
\t\tdefense = 29
\t\tbreakthrough = 4.8
\t\tbuild_cost_ic = 0.58
\t\tresources = { steel = 2 tungsten = 1 }
\t}
\tyug_m90_equipment = {
\t\tyear = 1995
\t\tarchetype = infantry_equipment
\t\tparent = yug_m76_equipment
\t\tpriority = 20
\t\tvisual_level = 2
\t\tactive = no
\t\treliability = 0.92
\t\tsoft_attack = 11.0
\t\thard_attack = 2.4
\t\tdefense = 34
\t\tbreakthrough = 6.0
\t\tbuild_cost_ic = 0.65
\t\tresources = { steel = 3 tungsten = 1 }
\t}
\tyug_m21_equipment = {
\t\tyear = 1998
\t\tarchetype = infantry_equipment
\t\tparent = yug_m90_equipment
\t\tpriority = 25
\t\tvisual_level = 3
\t\tactive = no
\t\treliability = 0.94
\t\tsoft_attack = 13.5
\t\thard_attack = 3.2
\t\tdefense = 39
\t\tbreakthrough = 7.5
\t\tbuild_cost_ic = 0.72
\t\tresources = { steel = 3 aluminium = 1 }
\t}

\t# ===================== ANTI-TANK & MANPADS =====================
\tyug_osa_equipment = {
\t\tyear = 1990
\t\tarchetype = anti_tank_equipment
\t\tpriority = 40
\t\tactive = no
\t\treliability = 0.85
\t\thard_attack = 24
\t\tap_attack = 75
\t\tdefense = 6
\t\tbuild_cost_ic = 4.2
\t\tresources = { steel = 2 tungsten = 1 }
\t}
\tyug_fagot_equipment = {
\t\tyear = 1994
\t\tarchetype = anti_tank_equipment
\t\tparent = yug_osa_equipment
\t\tpriority = 45
\t\tactive = no
\t\treliability = 0.88
\t\thard_attack = 34
\t\tap_attack = 105
\t\tdefense = 8
\t\tbuild_cost_ic = 5.4
\t\tresources = { steel = 2 tungsten = 2 }
\t}
\tyug_strela_equipment = {
\t\tyear = 1990
\t\tarchetype = anti_air_equipment
\t\tpriority = 40
\t\tactive = no
\t\treliability = 0.85
\t\tair_attack = 26
\t\thard_attack = 8
\t\tap_attack = 28
\t\tbuild_cost_ic = 4.4
\t\tresources = { steel = 2 aluminium = 1 }
\t}
\tyug_igla_equipment = {
\t\tyear = 1995
\t\tarchetype = anti_air_equipment
\t\tparent = yug_strela_equipment
\t\tpriority = 45
\t\tactive = no
\t\treliability = 0.90
\t\tair_attack = 38
\t\thard_attack = 10
\t\tap_attack = 32
\t\tbuild_cost_ic = 5.6
\t\tresources = { steel = 2 aluminium = 2 }
\t}

\t# ===================== ARTILLERY & MLRS =====================
\tyug_2s1_equipment = {
\t\tyear = 1990
\t\tarchetype = artillery_equipment
\t\tpriority = 50
\t\tactive = no
\t\treliability = 0.86
\t\tsoft_attack = 32
\t\thard_attack = 4.5
\t\tdefense = 14
\t\tbreakthrough = 8
\t\tbuild_cost_ic = 4.2
\t\tresources = { steel = 2 tungsten = 1 }
\t}
\tyug_nora_equipment = {
\t\tyear = 1995
\t\tarchetype = artillery_equipment
\t\tparent = yug_2s1_equipment
\t\tpriority = 55
\t\tactive = no
\t\treliability = 0.88
\t\tsoft_attack = 42
\t\thard_attack = 6.5
\t\tdefense = 18
\t\tbreakthrough = 11
\t\tbuild_cost_ic = 5.0
\t\tresources = { steel = 3 tungsten = 1 }
\t}
\tyug_oganj_equipment = {
\t\tyear = 1991
\t\tarchetype = rocket_artillery_equipment
\t\tpriority = 50
\t\tactive = no
\t\treliability = 0.84
\t\tsoft_attack = 38
\t\thard_attack = 3.0
\t\tdefense = 12
\t\tbreakthrough = 14
\t\tbuild_cost_ic = 4.8
\t\tresources = { steel = 2 tungsten = 2 }
\t}
\tyug_orkan_equipment = {
\t\tyear = 1996
\t\tarchetype = rocket_artillery_equipment
\t\tparent = yug_oganj_equipment
\t\tpriority = 55
\t\tactive = no
\t\treliability = 0.86
\t\tsoft_attack = 52
\t\thard_attack = 5.0
\t\tdefense = 15
\t\tbreakthrough = 20
\t\tbuild_cost_ic = 6.2
\t\tresources = { steel = 3 tungsten = 2 }
\t}

\t# ===================== IFV / APC =====================
\tyug_bov_equipment = {
\t\tyear = 1990
\t\tarchetype = motorized_equipment
\t\tpriority = 30
\t\tactive = no
\t\tmaximum_speed = 12
\t\treliability = 0.85
\t\thardness = 0.25
\t\tbreakthrough = 6
\t\tbuild_cost_ic = 3.2
\t\tresources = { steel = 2 rubber = 1 }
\t}
\tyug_m80_equipment = {
\t\tyear = 1990
\t\tarchetype = mechanized_equipment
\t\tpriority = 40
\t\tactive = no
\t\tmaximum_speed = 10
\t\treliability = 0.85
\t\tdefense = 28
\t\tbreakthrough = 10
\t\thardness = 0.65
\t\tarmor_value = 22
\t\tsoft_attack = 8
\t\thard_attack = 10
\t\tap_attack = 45
\t\tbuild_cost_ic = 8.5
\t\tresources = { steel = 3 rubber = 1 }
\t}
\tyug_m80ab_equipment = {
\t\tyear = 1996
\t\tarchetype = mechanized_equipment
\t\tparent = yug_m80_equipment
\t\tpriority = 45
\t\tactive = no
\t\tmaximum_speed = 11
\t\treliability = 0.88
\t\tdefense = 34
\t\tbreakthrough = 14
\t\thardness = 0.72
\t\tarmor_value = 32
\t\tsoft_attack = 12
\t\thard_attack = 16
\t\tap_attack = 65
\t\tbuild_cost_ic = 10.0
\t\tresources = { steel = 3 aluminium = 1 rubber = 1 }
\t}

\t# ===================== MAIN BATTLE TANKS (DLC-INDEPENDENT ARCHETYPE) =====================
\tyug_mbt_equipment = {
\t\tyear = 1990
\t\tis_archetype = yes
\t\tpicture = archetype_medium_tank_equipment
\t\tis_buildable = no
\t\ttype = armor
\t\tgroup_by = archetype
\t\tinterface_category = interface_category_armor
\t\tmaximum_speed = 8
\t\treliability = 0.82
\t\tdefense = 6
\t\tbreakthrough = 36
\t\thardness = 0.88
\t\tarmor_value = 65
\t\tsoft_attack = 22
\t\thard_attack = 24
\t\tap_attack = 75
\t\tair_attack = 0
\t\tbuild_cost_ic = 13.0
\t\tresources = { steel = 3 chromium = 1 }
\t\tfuel_consumption = 3.2
\t}
\tyug_t55_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_mbt_equipment
\t\tpriority = 50
\t\tactive = no
\t\tmaximum_speed = 7.5
\t\treliability = 0.86
\t\tdefense = 6
\t\tbreakthrough = 32
\t\tarmor_value = 58
\t\tsoft_attack = 20
\t\thard_attack = 20
\t\tap_attack = 65
\t\tbuild_cost_ic = 11.0
\t\tresources = { steel = 3 }
\t}
\tyug_m84_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_mbt_equipment
\t\tparent = yug_t55_equipment
\t\tpriority = 55
\t\tactive = no
\t\tmaximum_speed = 9.0
\t\treliability = 0.84
\t\tdefense = 8
\t\tbreakthrough = 44
\t\tarmor_value = 78
\t\tsoft_attack = 26
\t\thard_attack = 32
\t\tap_attack = 92
\t\tbuild_cost_ic = 14.5
\t\tresources = { steel = 3 chromium = 2 }
\t}
\tyug_m84a_equipment = {
\t\tyear = 1994
\t\tarchetype = yug_mbt_equipment
\t\tparent = yug_m84_equipment
\t\tpriority = 60
\t\tactive = no
\t\tmaximum_speed = 9.5
\t\treliability = 0.86
\t\tdefense = 10
\t\tbreakthrough = 52
\t\tarmor_value = 92
\t\tsoft_attack = 31
\t\thard_attack = 38
\t\tap_attack = 110
\t\tbuild_cost_ic = 16.0
\t\tresources = { steel = 4 chromium = 2 tungsten = 1 }
\t}
\tyug_degman_equipment = {
\t\tyear = 1998
\t\tarchetype = yug_mbt_equipment
\t\tparent = yug_m84a_equipment
\t\tpriority = 65
\t\tactive = no
\t\tmaximum_speed = 10.2
\t\treliability = 0.88
\t\tdefense = 12
\t\tbreakthrough = 60
\t\tarmor_value = 108
\t\tsoft_attack = 36
\t\thard_attack = 45
\t\tap_attack = 128
\t\tbuild_cost_ic = 18.0
\t\tresources = { steel = 4 chromium = 2 tungsten = 2 }
\t}

\t# ===================== AVIATION (DLC-INDEPENDENT ARCHETYPES) =====================
\tyug_fighter_equipment = {
\t\tyear = 1990
\t\tis_archetype = yes
\t\tis_convertable = yes
\t\tpicture = archetype_fighter_equipment
\t\tis_buildable = no
\t\ttype = fighter
\t\tallowed_types = { fighter interceptor }
\t\tgroup_by = archetype
\t\tsprite = light_plane
\t\tair_map_icon_frame = 1
\t\tinterface_category = interface_category_air
\t\tair_superiority = 1.2
\t\treliability = 0.82
\t\tair_range = 950
\t\tmaximum_speed = 820
\t\tair_agility = 62
\t\tair_attack = 32
\t\tair_defence = 18
\t\tbuild_cost_ic = 28
\t\tresources = { aluminium = 3 rubber = 1 }
\t\tmanpower = 20
\t\tfuel_consumption = 0.28
\t}
\tyug_mig21_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_fighter_equipment
\t\tpriority = 10
\t\tactive = no
\t\tair_range = 900
\t\tmaximum_speed = 780
\t\tair_agility = 58
\t\tair_attack = 28
\t\tair_defence = 16
\t\tbuild_cost_ic = 24
\t\tresources = { aluminium = 2 rubber = 1 }
\t}
\tyug_mig29_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_fighter_equipment
\t\tparent = yug_mig21_equipment
\t\tpriority = 15
\t\tactive = no
\t\tair_superiority = 1.4
\t\tair_range = 1250
\t\tmaximum_speed = 920
\t\tair_agility = 78
\t\tair_attack = 46
\t\tair_defence = 24
\t\tbuild_cost_ic = 34
\t\tresources = { aluminium = 4 rubber = 1 }
\t}
\tyug_mig29sm_equipment = {
\t\tyear = 1997
\t\tarchetype = yug_fighter_equipment
\t\tparent = yug_mig29_equipment
\t\tpriority = 20
\t\tactive = no
\t\tair_superiority = 1.6
\t\tair_range = 1500
\t\tmaximum_speed = 960
\t\tair_agility = 84
\t\tair_attack = 56
\t\tair_defence = 28
\t\tbuild_cost_ic = 38
\t\tresources = { aluminium = 4 rubber = 1 tungsten = 1 }
\t}

\tyug_cas_equipment = {
\t\tyear = 1990
\t\tis_archetype = yes
\t\tis_convertable = yes
\t\tpicture = archetype_CAS_equipment
\t\tis_buildable = no
\t\ttype = cas
\t\tgroup_by = archetype
\t\tsprite = light_plane
\t\tair_map_icon_frame = 2
\t\tinterface_category = interface_category_air
\t\tair_superiority = 0.8
\t\treliability = 0.84
\t\tair_range = 850
\t\tmaximum_speed = 650
\t\tair_agility = 48
\t\tair_attack = 14
\t\tair_defence = 20
\t\tair_ground_attack = 22
\t\tnaval_strike_attack = 8
\t\tnaval_strike_targetting = 10
\t\tbuild_cost_ic = 26
\t\tresources = { aluminium = 2 rubber = 1 }
\t\tmanpower = 20
\t\tfuel_consumption = 0.24
\t}
\tyug_g4_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_cas_equipment
\t\tpriority = 20
\t\tactive = no
\t\tair_range = 800
\t\tmaximum_speed = 620
\t\tair_agility = 50
\t\tair_ground_attack = 18
\t\tbuild_cost_ic = 22
\t\tresources = { aluminium = 2 rubber = 1 }
\t}
\tyug_orao_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_cas_equipment
\t\tparent = yug_g4_equipment
\t\tpriority = 25
\t\tactive = no
\t\tair_range = 1050
\t\tmaximum_speed = 740
\t\tair_agility = 54
\t\tair_attack = 18
\t\tair_defence = 24
\t\tair_ground_attack = 30
\t\tnaval_strike_attack = 14
\t\tbuild_cost_ic = 29
\t\tresources = { aluminium = 3 rubber = 1 }
\t}
\tyug_orao_modern_equipment = {
\t\tyear = 1996
\t\tarchetype = yug_cas_equipment
\t\tparent = yug_orao_equipment
\t\tpriority = 30
\t\tactive = no
\t\tair_range = 1200
\t\tmaximum_speed = 780
\t\tair_agility = 58
\t\tair_attack = 22
\t\tair_defence = 28
\t\tair_ground_attack = 40
\t\tnaval_strike_attack = 20
\t\tbuild_cost_ic = 33
\t\tresources = { aluminium = 3 rubber = 1 tungsten = 1 }
\t}

\t# ===================== NAVY (KONCAR MISSILE BOAT, KOTOR FRIGATE, HEROJ SUB) =====================
\tyug_surface_equipment = {
\t\tyear = 1990
\t\tis_archetype = yes
\t\tis_buildable = no
\t\ttype = screen_ship
\t\tinterface_category = interface_category_screen_ships
\t\tgroup_by = archetype
\t\tsprite = destroyer
\t\tlg_armor_piercing = 8
\t\tlg_attack = 10
\t\ttorpedo_attack = 14
\t\tsub_attack = 10
\t\tanti_air_attack = 12
\t\tarmor_value = 2
\t\tsurface_detection = 30
\t\tsub_detection = 24
\t\tsurface_visibility = 10
\t\tnaval_speed = 36
\t\treliability = 0.86
\t\tnaval_range = 1800
\t\tmax_strength = 45
\t\tfuel_consumption = 18
\t\tbuild_cost_ic = 950
\t\tresources = { steel = 3 chromium = 1 }
\t\tmanpower = 120
\t}
\tyug_koncar_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_surface_equipment
\t\tpriority = 20
\t\tactive = no
\t\tlg_attack = 12
\t\ttorpedo_attack = 18
\t\tanti_air_attack = 10
\t\tsurface_visibility = 7
\t\tnaval_speed = 40
\t\tmax_strength = 35
\t\tbuild_cost_ic = 820
\t\tresources = { steel = 2 chromium = 1 }
\t\tmanpower = 60
\t}
\tyug_kotor_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_surface_equipment
\t\tparent = yug_koncar_equipment
\t\tpriority = 25
\t\tactive = no
\t\tlg_attack = 18
\t\ttorpedo_attack = 22
\t\tsub_attack = 18
\t\tanti_air_attack = 22
\t\tsurface_detection = 42
\t\tsub_detection = 36
\t\tsurface_visibility = 12
\t\tnaval_speed = 32
\t\tnaval_range = 2800
\t\tmax_strength = 75
\t\tbuild_cost_ic = 1450
\t\tresources = { steel = 4 chromium = 2 }
\t\tmanpower = 160
\t}
\tyug_kralj_equipment = {
\t\tyear = 1995
\t\tarchetype = yug_surface_equipment
\t\tparent = yug_kotor_equipment
\t\tpriority = 30
\t\tactive = no
\t\tlg_attack = 24
\t\ttorpedo_attack = 28
\t\tsub_attack = 22
\t\tanti_air_attack = 28
\t\tsurface_detection = 48
\t\tsub_detection = 42
\t\tsurface_visibility = 10
\t\tnaval_speed = 36
\t\tnaval_range = 3000
\t\tmax_strength = 85
\t\tbuild_cost_ic = 1650
\t\tresources = { steel = 4 chromium = 2 aluminium = 1 }
\t\tmanpower = 140
\t}

\tyug_sub_equipment = {
\t\tyear = 1990
\t\tis_archetype = yes
\t\tis_buildable = no
\t\ttype = submarine
\t\tinterface_category = interface_category_other_ships
\t\tgroup_by = archetype
\t\tsprite = submarine
\t\ttorpedo_attack = 24
\t\tsurface_detection = 28
\t\tsub_detection = 18
\t\tsurface_visibility = 2
\t\tsub_visibility = 14
\t\tnaval_speed = 16
\t\treliability = 0.85
\t\tnaval_range = 2600
\t\tmax_strength = 22
\t\tfuel_consumption = 8
\t\tbuild_cost_ic = 780
\t\tresources = { steel = 2 chromium = 1 }
\t\tmanpower = 65
\t}
\tyug_heroj_equipment = {
\t\tyear = 1990
\t\tarchetype = yug_sub_equipment
\t\tpriority = 20
\t\tactive = no
\t\ttorpedo_attack = 26
\t\tsub_visibility = 13
\t\tbuild_cost_ic = 760
\t}
\tyug_sava_equipment = {
\t\tyear = 1994
\t\tarchetype = yug_sub_equipment
\t\tparent = yug_heroj_equipment
\t\tpriority = 25
\t\tactive = no
\t\ttorpedo_attack = 34
\t\tsub_visibility = 10
\t\tnaval_range = 3200
\t\tmax_strength = 28
\t\tbuild_cost_ic = 920
\t}
}
"""

# Specialized Yugoslav Sub-units (used in Stage 2 & Stage 3)
UNITS_TXT = """# YGwar Stage 2/3 — Yugoslav Tank Battalion, Territorial Defense (TO), Special Police (Milicija), Paramilitaries
sub_units = {

\tyug_mbt_battalion = {
\t\tabbreviation = "MBT"
\t\tsprite = medium_armor
\t\tmap_icon_category = armored
\t\tpriority = 2502
\t\tai_priority = 3500
\t\tactive = no
\t\ttype = { armor }
\t\tgroup = armor
\t\tcategories = { category_tanks category_front_line category_all_armor category_army }
\t\tcombat_width = 2
\t\tneed = { yug_mbt_equipment = 40 }
\t\tmanpower = 450
\t\tmax_organisation = 18
\t\tmax_strength = 2
\t\tdefault_morale = 0.35
\t\ttraining_time = 150
\t\tweight = 1.25
\t\tsupply_consumption = 0.22
\t\tsuppression = 2.0
\t\tforest = { attack = -0.25 movement = -0.35 }
\t\tmountain = { attack = -0.20 movement = -0.25 }
\t\turban = { attack = -0.30 defence = -0.10 }
\t}

\tyug_to_militia = {
\t\tabbreviation = "TO"
\t\tsprite = infantry
\t\tmap_icon_category = infantry
\t\tpriority = 590
\t\tai_priority = 180
\t\tactive = no
\t\ttype = { infantry }
\t\tgroup = infantry
\t\tcategories = { category_front_line category_light_infantry category_all_infantry category_army }
\t\tcombat_width = 2
\t\tneed = { infantry_equipment = 70 }
\t\tmanpower = 850
\t\tmax_organisation = 46
\t\tmax_strength = 20
\t\tdefault_morale = 0.32
\t\ttraining_time = 55
\t\tweight = 0.45
\t\tsupply_consumption = 0.05
\t\tsuppression = 1.5
\t\tforest = { defence = 0.12 }
\t\thills = { defence = 0.14 }
\t\tmountain = { defence = 0.16 }
\t\turban = { defence = 0.15 }
\t}

\tyug_milicija = {
\t\tabbreviation = "MUP"
\t\tsprite = infantry
\t\tmap_icon_category = infantry
\t\tpriority = 595
\t\tai_priority = 150
\t\tactive = no
\t\ttype = { infantry }
\t\tgroup = infantry
\t\tcategories = { category_front_line category_light_infantry category_all_infantry category_army }
\t\tcombat_width = 2
\t\tneed = { infantry_equipment = 60 }
\t\tmanpower = 700
\t\tmax_organisation = 55
\t\tmax_strength = 18
\t\tdefault_morale = 0.38
\t\ttraining_time = 70
\t\tweight = 0.40
\t\tsupply_consumption = 0.05
\t\tsuppression = 4.0
\t\turban = { attack = 0.12 defence = 0.18 }
\t}

\tyug_paramilitary = {
\t\tabbreviation = "VOL"
\t\tsprite = infantry
\t\tmap_icon_category = infantry
\t\tpriority = 580
\t\tai_priority = 120
\t\tactive = no
\t\ttype = { infantry }
\t\tgroup = infantry
\t\tcategories = { category_front_line category_light_infantry category_all_infantry category_army }
\t\tcombat_width = 2
\t\tneed = { infantry_equipment = 80 }
\t\tmanpower = 750
\t\tmax_organisation = 38
\t\tmax_strength = 18
\t\tdefault_morale = 0.42
\t\ttraining_time = 40
\t\tweight = 0.45
\t\tsupply_consumption = 0.05
\t\tsuppression = 2.2
\t\turban = { attack = 0.15 defence = 0.10 }
\t\thills = { attack = 0.08 }
\t}

\tyug_surface_unit = {
\t\tabbreviation = "FRG"
\t\tsprite = destroyer
\t\tmap_icon_category = ship
\t\tpriority = 3
\t\tactive = yes
\t\ttype = { screen_ship }
\t\tneed = { yug_surface_equipment = 1 }
\t\tmax_organisation = 40
\t\tsupply_consumption = 0.02
\t\tcritical_parts = { rudder_jammed destroyed_ammo_storage broken_propeller on_fire }
\t\tcritical_part_damage_chance_mult = 1
\t\thit_profile_mult = 1.0
\t}

\tyug_sub_unit = {
\t\tabbreviation = "SUB"
\t\tsprite = submarine
\t\tmap_icon_category = ship
\t\tpriority = 2
\t\tactive = yes
\t\ttype = { submarine }
\t\tneed = { yug_sub_equipment = 1 }
\t\tmax_organisation = 40
\t\tsupply_consumption = 0.01
\t\tcritical_parts = { damaged_torpedo_tubes ballast_tanks_inoperable }
\t\tcritical_part_damage_chance_mult = 1
\t\thit_profile_mult = 1.0
\t}
}
"""

# 7-tab technology tree definition (74 technologies across 7 dedicated folders, 1990-2000)
# Each tuple: (id, folder, cat, col_x, row_y, year, prereq_or_None, extra_body, (uk, en, ru), (uk_d, en_d, ru_d))
TECHS = [
    # ========== TAB 1: INFANTRY (ygwar_infantry_folder) ==========
    ("ygwar_inf_1990", "ygwar_infantry_folder", "ygwar_inf_cat", 1, 0, 1990, None,
     "enable_equipments = { yug_m70_equipment }\n\t\tenable_subunits = { infantry yug_to_militia yug_milicija yug_paramilitary }",
     ("Автомат Zastava M70AB2", "Zastava M70AB2 Rifle", "Автомат Zastava M70AB2"),
     ("Основний югославський автомат 7.62 мм. Відкриває M70, дивізії піхоти, ТО, поліцію й добровольців.", "Standard Yugoslav 7.62mm rifle. Unlocks M70 gear, infantry, TO militia, police, and paramilitaries.", "Основной югославский автомат 7.62 мм. Открывает M70, пехоту, ТО, полицию и добровольцев.")),
    ("ygwar_inf_1992", "ygwar_infantry_folder", "ygwar_inf_cat", 1, 2, 1992, "ygwar_inf_1990",
     "enable_equipments = { yug_m76_equipment }\n\t\tcategory_all_infantry = { soft_attack = 0.05 }",
     ("Снайперська Zastava M76 та кулемет M84", "Zastava M76 Marksman & M84 MG", "Винтовка Zastava M76 и пулемёт M84"),
     ("Відділення вогневої підтримки з гвинтівками M76 7.92 мм і кулеметами M84.", "Squad-level precision marksman rifles and general-purpose machine guns.", "Отделения огневой поддержки с винтовками M76 и пулемётами M84.")),
    ("ygwar_inf_1995", "ygwar_infantry_folder", "ygwar_inf_cat", 1, 4, 1995, "ygwar_inf_1992",
     "enable_equipments = { yug_m90_equipment }\n\t\tcategory_all_infantry = { defense = 0.06 breakthrough = 0.05 }",
     ("Модернізація M90 / Бронежилети M93", "M90 Carbines & Kevlar Armor", "Карабины M90 и кевларовые бронежилеты"),
     ("Покращена стрілецька зброя, бронежилети та штурмові підрозділи середини 90-х.", "Mid-1990s tactical carbines, flak vests, and urban assault kits.", "Модернизированные карабины, бронежилеты и штурмовые комплекты 90-х.")),
    ("ygwar_inf_1998", "ygwar_infantry_folder", "ygwar_inf_cat", 1, 6, 1998, "ygwar_inf_1995",
     "enable_equipments = { yug_m21_equipment }\n\t\tcategory_all_infantry = { soft_attack = 0.08 breakthrough = 0.06 }",
     ("Zastava M21 (5.56 мм NATO)", "Zastava M21 (5.56mm)", "Автомат Zastava M21 (5.56 мм)"),
     ("Нове покоління штурмових гвинтівок 5.56 мм із планками оптики та підствольниками.", "Next-generation 5.56mm assault rifle with optical rails and night sights.", "Новое поколение штурмовых винтовок 5.56 мм с оптикой и подствольными гранатомётами.")),

    # Anti-Tank / MANPADS column
    ("ygwar_at_1990", "ygwar_infantry_folder", "ygwar_inf_cat", 4, 0, 1990, None,
     "enable_equipments = { yug_osa_equipment yug_strela_equipment }\n\t\tenable_subunits = { anti_tank anti_air engineer recon }",
     ("ПТРК M79 Osa / M80 Zolja та ПЗРК Стріла-2М", "M79 Osa, M80 Zolja & Strela-2M", "РПГ M79 Osa / Zolja и ПЗРК Стрела-2М"),
     ("Відкриває гранатомети Osa/Zolja, ПЗРК Стріла-2М, інженерні та розвідувальні роти.", "Unlocks M79 Osa/M80 Zolja launchers, Strela-2M MANPADS, engineers, and recon.", "Открывает гранатомёты Osa/Zolja, ПЗРК Стрела-2М, инженеров и разведку.")),
    ("ygwar_at_1994", "ygwar_infantry_folder", "ygwar_inf_cat", 4, 3, 1994, "ygwar_at_1990",
     "enable_equipments = { yug_fagot_equipment }\n\t\tcategory_all_infantry = { hard_attack = 0.10 ap_attack = 0.12 }",
     ("ПТРК 9К111 «Фагот» / «Малютка-2»", "9K111 Fagot & Malyutka-2 ATGM", "ПТРК 9К111 «Фагот» / «Малютка-2»"),
     ("Керовані протитанкові ракети напівавтоматичного наведення проти сучасних ОБТ.", "SACLOS wire-guided anti-tank missiles capable of defeating 1990s armor.", "Управляемые ПТРК с полуавтоматическим наведением против современных танков.")),
    ("ygwar_aa_1995", "ygwar_infantry_folder", "ygwar_inf_cat", 4, 5, 1995, "ygwar_at_1994",
     "enable_equipments = { yug_igla_equipment }\n\t\tcategory_all_infantry = { air_attack = 0.15 }",
     ("ПЗРК 9К38 «Ігла» та теплові ГСН", "9K38 Igla MANPADS", "ПЗРК 9К38 «Игла»"),
     ("Переносні зенітні комплекси з підвищеною стійкістю до теплових пасток.", "Improved infrared-homing shoulder-fired air-defense missiles.", "Переносные ЗРК с повышенной защитой от тепловых ловушек.")),

    # Support & Special Forces column
    ("ygwar_sf_1991", "ygwar_infantry_folder", "ygwar_inf_cat", 7, 1, 1991, "ygwar_inf_1990",
     "enable_subunits = { mountaineers paratrooper }\n\t\tcategory_special_forces = { max_organisation = 6 }",
     ("Гірські та десантні бригади (63-тя ПДБ)", "Mountain & Airborne Brigades", "Горные и десантные бригады"),
     ("Відкриває гірську піхоту та десант для дій у Динарських Альпах і Боснії.", "Unlocks mountaineers and paratroopers tailored for Dinaric Alps warfare.", "Открывает горнострелковые и десантные части для боёв в горах Балкан.")),
    ("ygwar_to_doc_1993", "ygwar_infantry_folder", "ygwar_inf_cat", 7, 3, 1993, "ygwar_sf_1991",
     "yug_to_militia = { defense = 0.12 max_organisation = 6 }\n\t\tyug_milicija = { suppression = 0.25 defense = 0.10 }",
     ("Доктрина Територіальної оборони й МВС", "Territorial Defense & MUP Doctrine", "Доктрина ТО и спецполиции МВД"),
     ("Посилює обороноздатність батальйонів ТО та антипартизанську ефективність поліції.", "Strengthens Territorial Defense entrenchment and Special Police urban security.", "Усиливает оборону батальонов ТО и эффективность полиции в городах.")),
    ("ygwar_nvg_1996", "ygwar_infantry_folder", "ygwar_inf_cat", 7, 5, 1996, "ygwar_to_doc_1993",
     "land_night_attack = 0.18\n\t\tcategory_all_infantry = { recon = 0.15 }",
     ("Прилади нічного бачення ПНВ-2 та тепловізори", "Gen-2 Night Vision & Optics", "Приборы ночного видения и оптика"),
     ("Суттєво підвищує ефективність нічних боїв і розвідки піхоти.", "Dramatically improves night combat performance and infantry reconnaissance.", "Значительно повышает эффективность ночных боёв и разведки.")),
    ("ygwar_inf_2000", "ygwar_infantry_folder", "ygwar_inf_cat", 4, 7, 2000, "ygwar_inf_1998",
     "category_all_infantry = { soft_attack = 0.08 defense = 0.08 max_organisation = 5 }",
     ("Піхотна система XXI століття", "21st Century Soldier System", "Экипировка пехотинца XXI века"),
     ("Інтегрований зв’язок відділення, модульні жилети та високоточна оптика.", "Integrated squad comms, modular armor, and precision tactical optics.", "Интегрированная связь, модульная броня и современная тактическая оптика.")),

    # ========== TAB 2: ARMOR & IFVs (ygwar_armor_folder) ==========
    ("ygwar_mbt_1990", "ygwar_armor_folder", "ygwar_arm_cat", 1, 0, 1990, None,
     "enable_equipments = { yug_t55_equipment yug_m84_equipment }\n\t\tenable_subunits = { yug_mbt_battalion }",
     ("Основні танки T-55A та M-84", "T-55A & M-84 Main Battle Tanks", "Основные танки Т-55А и М-84"),
     ("Флагман югославського танкобудування M-84 із цифровою СУО SUV-M-84 та батальйони ОБТ.", "Yugoslavia's flagship M-84 MBT with computerized fire control plus T-55A reserves.", "Флагман югославского танкостроения М-84 с цифровой СУО и батальоны ОБТ.")),
    ("ygwar_mbt_1994", "ygwar_armor_folder", "ygwar_arm_cat", 1, 3, 1994, "ygwar_mbt_1990",
     "enable_equipments = { yug_m84a_equipment }\n\t\tyug_mbt_battalion = { hard_attack = 0.08 breakthrough = 0.08 }",
     ("Модернізація M-84A / Двигун 1000 к.с.", "M-84A / 1000hp Engine & Armor", "Модернизация М-84А (1000 л.с.)"),
     ("Посилене лобове бронювання, 1000-сильний дизель V46-TK та нові підкаліберні снаряди.", "Upgraded composite glacis, 1000hp diesel, and improved APFSDS ammunition.", "Усиленная броня, дизель 1000 л.с. и новые подкалиберные боеприпасы.")),
    ("ygwar_mbt_1998", "ygwar_armor_folder", "ygwar_arm_cat", 1, 6, 1998, "ygwar_mbt_1994",
     "enable_equipments = { yug_degman_equipment }\n\t\tyug_mbt_battalion = { armor_value = 0.12 breakthrough = 0.10 }",
     ("M-95 Degman / Проєкт Vihor", "M-95 Degman / Vihor MBT", "Танк М-95 «Дегман» / проект «Вихор»"),
     ("Модульний динамічний захист, тепловізійні приціли та автоматична система виявлення лазеру.", "Modular ERA armor, thermal fire control, and laser warning receivers.", "Модульная динамическая защита, тепловизоры и датчики лазерного облучения.")),

    # IFV / APC column
    ("ygwar_ifv_1990", "ygwar_armor_folder", "ygwar_arm_cat", 5, 0, 1990, None,
     "enable_equipments = { yug_m80_equipment yug_bov_equipment }\n\t\tenable_subunits = { mechanized motorized }",
     ("БМП BVP M-80A та БТР BOV-M", "BVP M-80A IFV & BOV-M APC", "БМП BVP M-80A и БТР BOV-M"),
     ("Амфібійна БМП M-80A з 20-мм гарматою та ПТРК Малютка, а також колісні БТР BOV.", "Amphibious BVP M-80A infantry fighting vehicle and BOV-M wheeled patrol APCs.", "Амфибийная БМП М-80А с 20-мм пушкой и ПТРК, а также колёсные БТР BOV.")),
    ("ygwar_ifv_1993", "ygwar_armor_folder", "ygwar_arm_cat", 5, 2, 1993, "ygwar_ifv_1990",
     "mechanized = { soft_attack = 0.08 defense = 0.08 }\n\t\tmotorized = { defense = 0.08 }",
     ("Бронеавтомобілі LOV-1 / BOV-3 ЗСУ", "LOV-1 Armored Carrier & BOV-3", "Бронемашины LOV-1 и ЗСУ BOV-3"),
     ("Легкі бронетранспортери воєнного часу та зенітні установки BOV-3 (3×20 мм).", "Wartime wheeled armored carriers and triple-20mm BOV-3 fire-support vehicles.", "Лёгкие бронетранспортёры военного времени и зенитные установки BOV-3.")),
    ("ygwar_ifv_1996", "ygwar_armor_folder", "ygwar_arm_cat", 5, 5, 1996, "ygwar_ifv_1993",
     "enable_equipments = { yug_m80ab_equipment }\n\t\tmechanized = { breakthrough = 0.10 hard_attack = 0.10 }",
     ("BVP M-80AB1 / 30-мм башта Vidra", "BVP M-80AB1 (30mm Turret)", "БМП М-80АБ1 (30-мм башня)"),
     ("Посилена броня, 30-мм автоматична гармата та сучасний протитанковий комплекс.", "Up-armored M-80 IFV with 30mm autocannon and modern ATGM launcher.", "Усиленная броня, 30-мм пушка и обновлённый ПТРК.")),
    ("ygwar_era_1995", "ygwar_armor_folder", "ygwar_arm_cat", 8, 4, 1995, "ygwar_mbt_1994",
     "category_all_armor = { armor_value = 0.10 defense = 0.08 }",
     ("Динамічний захист ERA M94", "M94 Explosive Reactive Armor", "Динамическая защита ERA M94"),
     ("Комплекти навісного динамічного захисту проти кумулятивних боєприпасів у міських боях.", "Add-on reactive armor tiles protecting tanks against RPGs in urban combat.", "Комплекты навесной динамической защиты от кумулятивных гранат в городе.")),

    # ========== TAB 3: ARTILLERY (ygwar_artillery_folder) ==========
    ("ygwar_arty_1990", "ygwar_artillery_folder", "ygwar_arm_cat", 1, 0, 1990, None,
     "enable_equipments = { yug_2s1_equipment }\n\t\tenable_subunits = { artillery artillery_brigade }",
     ("САУ 2С1 «Гвоздика» та гаубиці D-30J", "2S1 Gvozdika SPG & D-30J 122mm", "САУ 2С1 «Гвоздика» и гаубицы Д-30J"),
     ("Відкриває 122-мм самохідні гаубиці 2С1 «Гвоздика» та артилерійські бригади.", "Unlocks 122mm 2S1 Gvozdika self-propelled howitzers and artillery units.", "Открывает 122-мм САУ 2С1 «Гвоздика» и артиллерийские бригады.")),
    ("ygwar_arty_1993", "ygwar_artillery_folder", "ygwar_arm_cat", 1, 2, 1993, "ygwar_arty_1990",
     "category_artillery = { soft_attack = 0.10 defense = 0.05 }",
     ("130-мм гармати М-46 та цифрова корекція", "M-46 130mm & Fire Direction", "130-мм пушки М-46 и управление огнём"),
     ("Далекобійна контрбатарейна артилерія та лазерні далекоміри коригувальників.", "Long-range counter-battery guns paired with laser rangefinders.", "Дальнобойная контрбатарейная артиллерия и лазерные дальномеры.")),
    ("ygwar_arty_1995", "ygwar_artillery_folder", "ygwar_arm_cat", 1, 4, 1995, "ygwar_arty_1993",
     "enable_equipments = { yug_nora_equipment }\n\t\tcategory_artillery = { soft_attack = 0.10 breakthrough = 0.08 }",
     ("152-мм гаубиця M-84 NORA", "152mm M-84 NORA Howitzer", "152-мм гаубица M-84 NORA"),
     ("Югославська далекобійна гаубиця-гармата калібру 152/155 мм із дальністю до 34 км.", "Yugoslav 152mm long-range gun-howitzer delivering heavy corps fire support.", "Югославская дальнобойная гаубица-пушка калибра 152 мм.")),
    ("ygwar_arty_1999", "ygwar_artillery_folder", "ygwar_arm_cat", 1, 6, 1999, "ygwar_arty_1995",
     "category_artillery = { soft_attack = 0.12 hard_attack = 0.10 }",
     ("Колісна САУ Nora B-52", "Nora B-52 Self-Propelled 155mm", "Колёсная САУ Nora B-52"),
     ("Автоматизована 155-мм колісна САУ швидкого розгортання «вистрілив-поїхав».", "Automated shoot-and-scoot 155mm wheeled self-propelled howitzer.", "Автоматизированная колёсная САУ 155 мм для быстрой смены позиций.")),

    # MLRS column
    ("ygwar_mlrs_1991", "ygwar_artillery_folder", "ygwar_arm_cat", 5, 1, 1991, "ygwar_arty_1990",
     "enable_equipments = { yug_oganj_equipment }\n\t\tenable_subunits = { rocket_artillery rocket_artillery_brigade }",
     ("РСЗВ M-63 Plamen та M-77 Oganj (128 мм)", "M-63 Plamen & M-77 Oganj MLRS", "РСЗО M-63 Plamen и M-77 Oganj"),
     ("Мобільна 32-ствольна система залпового вогню Oganj 128 мм на базі FAP 2026.", "32-tube 128mm M-77 Oganj mobile multiple rocket launcher.", "Мобильная 32-ствольная РСЗО M-77 Oganj калибра 128 мм.")),
    ("ygwar_mlrs_1996", "ygwar_artillery_folder", "ygwar_arm_cat", 5, 5, 1996, "ygwar_mlrs_1991",
     "enable_equipments = { yug_orkan_equipment }\n\t\tcategory_artillery = { breakthrough = 0.12 }",
     ("Важка РСЗВ M-87 Orkan (262 мм)", "M-87 Orkan 262mm Heavy MLRS", "Тяжёлая РСЗО M-87 Orkan (262 мм)"),
     ("Найпотужніша югославська ракетна система залпового вогню дальністю 50 км.", "Yugoslavia's heaviest 262mm rocket artillery system with 50 km reach.", "Мощнейшая югославская РСЗО калибра 262 мм с дальностью 50 км.")),

    # ========== TAB 4: AVIATION (ygwar_air_folder) ==========
    ("ygwar_air_1990", "ygwar_air_folder", "ygwar_air_cat", 1, 0, 1990, None,
     "enable_equipments = { yug_mig21_equipment yug_g4_equipment yug_orao_equipment }",
     ("G-4 Super Galeb, J-22 Orao та MiG-21bis", "G-4 Super Galeb, J-22 Orao & MiG-21", "G-4 Super Galeb, J-22 Orao и МиГ-21бис"),
     ("Відкриває виробництво штурмовиків G-4 Super Galeb, J-22 Orao та перехоплювачів MiG-21bis.", "Unlocks G-4 Super Galeb, J-22 Orao attack jets, and MiG-21bis interceptors.", "Открывает штурмовики G-4 Super Galeb, J-22 Orao и перехватчики МиГ-21бис.")),
    ("ygwar_air_mig29_1990", "ygwar_air_folder", "ygwar_air_cat", 4, 0, 1990, "ygwar_air_1990",
     "enable_equipments = { yug_mig29_equipment }",
     ("Винищувач L-18 МіГ-29Б", "L-18 MiG-29B Fulcrum", "Истребитель L-18 МиГ-29Б"),
     ("Найсучасніший винищувач ВПС Югославії 4-го покоління з ракетами Р-73 та Р-27.", "4th-generation air-superiority fighter armed with R-73 and R-27 missiles.", "Современный истребитель 4-го поколения с ракетами Р-73 и Р-27.")),
    ("ygwar_air_orao_1996", "ygwar_air_folder", "ygwar_air_cat", 1, 4, 1996, "ygwar_air_1990",
     "enable_equipments = { yug_orao_modern_equipment }\n\t\tair_cas_efficiency = 0.10",
     ("Модернізований J-22M Orao / Керовані бомби", "Upgraded J-22M Orao & PGM", "Модернизированный J-22M Orao"),
     ("Оснащення J-22 Orao ракетами AGM-65 Maverick, лазерними прицілами та форсажем.", "Upgrades Orao attack aircraft with precision Mavericks and night avionics.", "Оснащение штурмовиков Orao ракетами Maverick и ночной авионикой.")),
    ("ygwar_air_mig29_1997", "ygwar_air_folder", "ygwar_air_cat", 4, 5, 1997, "ygwar_air_mig29_1990",
     "enable_equipments = { yug_mig29sm_equipment }\n\t\tair_superiority_efficiency = 0.10",
     ("Модернізація МіГ-29СМ / БВБ-РЛС", "MiG-29SM Avionics Upgrade", "Модернизация МиГ-29СМ"),
     ("Оновлений радар, ракети Р-77 та покращені засоби радіоелектронного захисту.", "Upgraded BVR radar, active missiles, and self-protection EW pods.", "Обновлённая РЛС, ракеты Р-77 и комплекс радиоэлектронной защиты.")),
    ("ygwar_sam_1992", "ygwar_air_folder", "ygwar_air_cat", 7, 1, 1992, "ygwar_air_1990",
     "static_anti_air_damage_factor = 0.20\n\t\tstatic_anti_air_hit_chance_factor = 0.15",
     ("ЗРК 2К12 «Куб» та С-125 «Нева»", "2K12 Kub & S-125 Neva SAMs", "ЗРК 2К12 «Куб» и С-125 «Нева»"),
     ("Мобільна та об’єктова ППО середньої дальності, здатна збивати літаки-невидимки.", "Mobile and site SAM batteries engineered for radar-ambush tactics.", "Мобильные и стационарные ЗРК, освоившие тактику зенитных засад.")),
    ("ygwar_sam_1998", "ygwar_air_folder", "ygwar_air_cat", 7, 6, 1998, "ygwar_sam_1992",
     "static_anti_air_damage_factor = 0.25\n\t\tstatic_anti_air_hit_chance_factor = 0.20",
     ("Інтегрована ППО / С-300 та хибні РЛС", "Integrated SAM & Decoy Network", "Интегрированная ПВО и ложные РЛС"),
     ("Глибока маскувальна доктрина ППО, швидка зміна позицій та далекобійні комплекси.", "Deep air-defense camouflage, shoot-and-move drills, and long-range SAMs.", "Маскировка, быстрая смена позиций и дальнобойные комплексы ПВО.")),

    # ========== TAB 5: NAVY (ygwar_navy_folder) ==========
    ("ygwar_nav_koncar_1990", "ygwar_navy_folder", "ygwar_nav_cat", 1, 0, 1990, None,
     "enable_equipments = { yug_koncar_equipment }",
     ("Ракетні катери класу Končar (RTOP-401)", "Končar-Class Missile Boat (RTOP-401)", "Ракетные катера типа Končar"),
     ("Швидкісні ударні ракетні катери Адріатики з протикорабельними ракетами П-15 та гарматою Bofors 57 мм.", "Fast Adriatic missile boats armed with P-15 anti-ship missiles and 57mm Bofors.", "Скоростные ракетные катера Адриатики с ПКР П-15 и орудием Bofors 57 мм.")),
    ("ygwar_nav_kotor_1990", "ygwar_navy_folder", "ygwar_nav_cat", 4, 0, 1990, "ygwar_nav_koncar_1990",
     "enable_equipments = { yug_kotor_equipment }",
     ("Фрегати класу Kotor (VPBR-33/34)", "Kotor-Class Guided Missile Frigate", "Фрегаты типа Kotor (VPBR-33/34)"),
     ("Флагманські ракетні фрегати югославського проєкту з ПКР, ЗРК Оса-М та ПЧО.", "Indigenous Yugoslav guided-missile frigates built in Kraljevica for Adriatic sea control.", "Флагманские ракетные фрегаты югославской постройки для контроля Адриатики.")),
    ("ygwar_nav_kralj_1995", "ygwar_navy_folder", "ygwar_nav_cat", 4, 4, 1995, "ygwar_nav_kotor_1990",
     "enable_equipments = { yug_kralj_equipment }\n\t\tnaval_hit_chance = 0.08",
     ("Корвети Kralj / Ракети RBS-15", "Kralj-Class & RBS-15 Anti-Ship", "Корветы типа Kralj и ПКР RBS-15"),
     ("Новітні адріатичні ракетні кораблі зі шведськими ПКР RBS-15 дальністю 70 км.", "Modern stealthy Adriatic missile craft equipped with RBS-15 sea-skimming missiles.", "Современные адриатические ракетные корабли с ПКР RBS-15.")),
    ("ygwar_nav_heroj_1990", "ygwar_navy_folder", "ygwar_nav_cat", 7, 0, 1990, None,
     "enable_equipments = { yug_heroj_equipment }",
     ("Підводні човни класу Heroj (P-821)", "Heroj-Class Attack Submarine", "Подводные лодки типа Heroj"),
     ("Дизель-електричні підводні човни югославської побудови для дій у вузьких протоках.", "Yugoslav-built diesel-electric attack submarines optimized for Adriatic ambushes.", "Дизель-электрические субмарины югославской постройки для Адриатики.")),
    ("ygwar_nav_sava_1994", "ygwar_navy_folder", "ygwar_nav_cat", 7, 3, 1994, "ygwar_nav_heroj_1990",
     "enable_equipments = { yug_sava_equipment }\n\t\tnaval_torpedo_hit_chance_factor = 0.12",
     ("Підводні човни класу Sava та міні-субмарини Una", "Sava-Class & Una Midget Subs", "Подлодки типа Sava и Una"),
     ("Малошумні глибоководні субмарини та диверсійні міні-човни для мінних постановок.", "Quiet deep-diving attack subs and Una-class special-operations midget submarines.", "Малошумные субмарины и диверсионные мини-подлодки типа Una.")),
    ("ygwar_nav_coastal_1996", "ygwar_navy_folder", "ygwar_nav_cat", 1, 5, 1996, "ygwar_nav_koncar_1990",
     "naval_coordination = 0.12\n\t\tconvoy_raiding_efficiency_factor = 0.12",
     ("Мобільні берегові батареї «Рубіж»", "Mobile Coastal Missile Batteries", "Береговые ракетные комплексы «Рубеж»"),
     ("Острівні тунелі, берегові пускові установки ПКР і контроль протоки Отранто.", "Island bunkers, mobile anti-ship launchers, and Adriatic chokepoint denial.", "Островные туннели, мобильные береговые ПКР и контроль проливов.")),

    # ========== TAB 6: ELECTRONICS (ygwar_electronics_folder) ==========
    ("ygwar_comp_1990", "ygwar_electronics_folder", "ygwar_elec_cat", 1, 0, 1990, None,
     "research_speed_factor = 0.04\n\t\tland_reinforce_rate = 0.03",
     ("Радіостанції RUP-12 та штабна автоматика", "RUP-12 Tactical Radios & Staff C2", "Радиостанции RUP-12 и штабная связь"),
     ("Базова тактична радіомережа корпусів, дивізій та територіальної оборони.", "Standard tactical VHF/HF field radio nets for divisions and TO staffs.", "Базовая тактическая радиосвязь корпусов, дивизий и штабов ТО.")),
    ("ygwar_comp_1993", "ygwar_electronics_folder", "ygwar_elec_cat", 1, 3, 1993, "ygwar_comp_1990",
     "research_speed_factor = 0.05\n\t\tencryption = 1\n\t\tdecryption = 1",
     ("Цифрове шифрування та ПК-мережі", "Digital Encryption & Computing", "Цифровое шифрование и ЭВМ"),
     ("Захищений цифровий радіозв’язок і автоматизація штабних розрахунків.", "Encrypted tactical links and computerized staff logistics.", "Защищённая цифровая связь и автоматизация штабов.")),
    ("ygwar_comp_1997", "ygwar_electronics_folder", "ygwar_elec_cat", 1, 6, 1997, "ygwar_comp_1993",
     "research_speed_factor = 0.06\n\t\tplanning_speed = 0.12\n\t\tencryption = 1\n\t\tdecryption = 1",
     ("Автоматизована система управління C4I", "Automated C4I Command Network", "Автоматизированная система C4I"),
     ("Єдина цифрова карта обстановки, супутникова навігація GPS і швидке цілевказання.", "Digital battlefield awareness, GPS navigation, and rapid target handoff.", "Единая цифровая карта обстановки, навигация GPS и целеуказание.")),

    ("ygwar_radar_1991", "ygwar_electronics_folder", "ygwar_elec_cat", 5, 1, 1991, "ygwar_comp_1990",
     "enable_building = { building = radar_station level = 2 }\n\t\tstatic_anti_air_hit_chance_factor = 0.10",
     ("РЛС П-18, С-600 та AN/TPS-70", "P-18, S-600 & AN/TPS-70 Radars", "РЛС П-18, S-600 и AN/TPS-70"),
     ("Метрові та трикоординатні радари далекого виявлення повітряних цілей.", "Metric-wave and 3D long-range surveillance radars covering the Balkans.", "Метровые и трёхкоординатные радары дальнего обнаружения.")),
    ("ygwar_ew_1995", "ygwar_electronics_folder", "ygwar_elec_cat", 5, 4, 1995, "ygwar_radar_1991",
     "enable_building = { building = radar_station level = 4 }\n\t\tcoordination_bonus = 0.08",
     ("Системи РЕБ та радіоперехоплення", "Electronic Warfare & SIGINT", "Системы РЭБ и радиоперехвата"),
     ("Придушення ворожої тактичної радіомережі та пеленгація командних пунктів.", "Tactical radio jamming, radar warning, and enemy HQ direction-finding.", "Подавление вражеской радиосвязи и пеленгация командных пунктов.")),
    ("ygwar_uav_1998", "ygwar_electronics_folder", "ygwar_elec_cat", 5, 7, 1998, "ygwar_ew_1995",
     "recon_factor = 0.15\n\t\tarmy_artillery_attack_factor = 0.08",
     ("Тактичні БПЛА розвідки (MBL / Vrabac)", "Tactical Recon UAVs", "Тактические БПЛА разведки"),
     ("Безпілотники оптичної розвідки для точного коригування артилерії.", "Unmanned aerial reconnaissance vehicles guiding precision artillery fire.", "Беспилотники оптической разведки для корректировки огня.")),

    # ========== TAB 7: INDUSTRY (ygwar_industry_folder) ==========
    ("ygwar_ind_1990", "ygwar_industry_folder", "ygwar_ind_cat", 1, 0, 1990, None,
     "production_factory_max_efficiency_factor = 0.08\n\t\tindustrial_capacity_factory = 0.06",
     ("ВПК «Застава», «Джуро Джакович», «Слобода»", "Zastava & Djuro Djakovic Industry", "ВПК «Застава» и «Джуро Джакович»"),
     ("Мережа оборонних заводів Крагуєваця, Славонського Броду, Травніка та Чачака.", "Core Yugoslav military-industrial manufacturing network across the republics.", "Сеть оборонных заводов Крагуеваца, Славонского Брода и Чачака.")),
    ("ygwar_ind_1993", "ygwar_industry_folder", "ygwar_ind_cat", 1, 3, 1993, "ygwar_ind_1990",
     "production_factory_max_efficiency_factor = 0.08\n\t\tindustrial_capacity_factory = 0.08\n\t\tglobal_building_slots_factor = 0.10",
     ("Децентралізовані цехи воєнного часу", "Dispersed Wartime Workshops", "Рассредоточенные цеха военного времени"),
     ("Переведення виробництва боєприпасів і ремонту техніки в захищені підземні цехи.", "Hardened underground munitions lines and dispersed vehicle repair depots.", "Перевод выпуска боеприпасов и ремонта в защищённые цеха.")),
    ("ygwar_ind_1997", "ygwar_industry_folder", "ygwar_ind_cat", 1, 6, 1997, "ygwar_ind_1993",
     "production_factory_max_efficiency_factor = 0.10\n\t\tindustrial_capacity_factory = 0.10\n\t\tglobal_building_slots_factor = 0.15",
     ("Повоєнна реіндустріалізація й експорт", "Post-War Industrial Modernization", "Послевоенная модернизация индустрии"),
     ("Оновлення верстатів із ЧПК, цивільно-військова інтеграція та експортний ВПК.", "CNC machine tools, industrial restructuring, and modern manufacturing.", "Обновление станков с ЧПУ и восстановление промышленного потенциала.")),

    ("ygwar_constr_1991", "ygwar_industry_folder", "ygwar_ind_cat", 5, 1, 1991, "ygwar_ind_1990",
     "production_speed_buildings_factor = 0.10\n\t\tindustry_repair_factor = 0.15",
     ("Інженерна відбудова мостів та шляхів", "Bridge & Infrastructure Repair", "Восстановление мостов и дорог"),
     ("Швидкісне відновлення зруйнованих переправ, залізниць і електропідстанцій.", "Rapid engineering repair of bombed bridges, railways, and power grids.", "Ускоренное восстановление мостов, железных дорог и подстанций.")),
    ("ygwar_synth_1994", "ygwar_industry_folder", "ygwar_ind_cat", 5, 4, 1994, "ygwar_constr_1991",
     "fuel_gain_factor = 0.18\n\t\tmax_fuel_factor = 0.15\n\t\tlocal_resources_factor = 0.10",
     ("Паливна автономія під санкціями", "Sanctions Fuel & Refining Self-Reliance", "Топливная автономия под санкциями"),
     ("Модернізація НПЗ у Панчево, Сісаку та Броді, видобуток місцевих ресурсів.", "Refinery efficiency and domestic resource extraction to survive embargoes.", "Модернизация НПЗ в Панчево и Сисаке для выживания под санкциями.")),
    ("ygwar_ind_2000", "ygwar_industry_folder", "ygwar_ind_cat", 5, 7, 2000, "ygwar_synth_1994",
     "production_speed_buildings_factor = 0.12\n\t\tlocal_resources_factor = 0.12\n\t\tconsumer_goods_factor = -0.05",
     ("Інтеграція в європейську економіку 2000", "Year 2000 Economic Integration", "Экономическая интеграция 2000"),
     ("Сучасна енергетика, телекомунікації та інвестиційна відбудова Балкан.", "Modern energy grids, telecoms, and reconstruction investment.", "Современная энергетика, телекоммуникации и восстановление региона.")),
]

def save_dds_argb32(img_rgba: Image.Image, out_path: str):
    img = img_rgba.convert("RGBA")
    w, h = img.size
    arr = np.array(img, dtype=np.uint8)
    bgra = arr[:, :, [2, 1, 0, 3]].tobytes()
    header = struct.pack(
        "<7I11I8I5I",
        124, 0x1 | 0x2 | 0x4 | 0x8 | 0x1000, h, w, w * 4, 0, 0,
        *([0] * 11),
        32, 0x1 | 0x40, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        0x1000, 0, 0, 0, 0
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(b"DDS " + header + bgra)

def draw_tech_icon(tid, folder, label_short, accent):
    """Draw a crisp 2D 112x68 Cold-Steel & Amber blueprint icon for tech/equipment."""
    W, H = 112, 68
    img = Image.new("RGBA", (W, H), (14, 30, 40, 255))
    draw = ImageDraw.Draw(img)
    # Subtle blueprint grid
    for gx in range(8, W, 12):
        draw.line([(gx, 2), (gx, H - 3)], fill=(24, 48, 60, 255))
    for gy in range(8, H, 12):
        draw.line([(2, gy), (W - 3, gy)], fill=(24, 48, 60, 255))
    # Header bar
    draw.rectangle([2, 2, W - 3, 15], fill=(accent[0] // 2, accent[1] // 2, accent[2] // 2, 255))
    # Silhouette glyph by category
    amber = (240, 174, 70, 255)
    steel = (196, 222, 232, 255)
    if "armor" in folder:
        # Tank/IFV silhouette
        draw.rectangle([28, 36, 84, 48], fill=steel, outline=amber)
        draw.polygon([(40, 36), (48, 25), (68, 25), (74, 36)], fill=steel, outline=amber)
        draw.line([(68, 29), (98, 27)], fill=amber, width=3)
        for wx in range(32, 82, 10):
            draw.ellipse([wx, 45, wx + 7, 52], fill=(40, 62, 72, 255), outline=amber)
    elif "artillery" in folder:
        # Howitzer / MLRS silhouette
        draw.rectangle([28, 38, 76, 50], fill=steel, outline=amber)
        draw.line([(54, 40), (94, 22)], fill=amber, width=4)
        draw.ellipse([44, 44, 58, 56], fill=(32, 54, 66, 255), outline=amber)
    elif "air" in folder:
        # Jet fighter / attack silhouette
        draw.polygon([(56, 18), (64, 32), (96, 44), (62, 42), (66, 53), (56, 48), (46, 53), (50, 42), (16, 44), (48, 32)], fill=steel, outline=amber)
    elif "navy" in folder:
        # Frigate / missile boat / sub silhouette
        draw.polygon([(16, 44), (96, 44), (86, 53), (24, 53)], fill=steel, outline=amber)
        draw.rectangle([38, 33, 66, 44], fill=steel, outline=amber)
        draw.line([(52, 21), (52, 33)], fill=amber, width=2)
        draw.line([(68, 38), (82, 32)], fill=amber, width=2)
    elif "electronics" in folder:
        # Radar dish & waves
        draw.arc([34, 20, 78, 54], start=210, end=330, fill=amber, width=2)
        draw.arc([42, 26, 70, 50], start=210, end=330, fill=steel, width=2)
        draw.ellipse([52, 38, 60, 46], fill=amber)
        draw.line([(56, 46), (48, 56), (64, 56), (56, 46)], fill=steel, width=2)
    elif "industry" in folder:
        # Factory sawtooth roof
        draw.polygon([(20, 52), (20, 32), (38, 40), (38, 32), (56, 40), (56, 32), (74, 40), (74, 52)], fill=steel, outline=amber)
        draw.rectangle([78, 22, 88, 52], fill=steel, outline=amber)
    else:
        # Assault rifle silhouette
        draw.line([(18, 37), (94, 37)], fill=steel, width=4)
        draw.line([(72, 34), (96, 34)], fill=amber, width=2)
        draw.polygon([(52, 39), (58, 52), (65, 51), (60, 39)], fill=amber)
        draw.polygon([(18, 37), (28, 37), (26, 46), (16, 44)], fill=steel)

    try:
        ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 9)
    except Exception:
        ft = ImageFont.load_default()
    draw.text((5, 3), label_short[:18], fill=(244, 228, 194, 255), font=ft)
    draw.rectangle([0, 0, W - 1, H - 1], outline=(52, 98, 114, 255))
    draw.line([(1, 1), (9, 1)], fill=amber)
    draw.line([(1, 1), (1, 9)], fill=amber)
    draw.line([(W - 10, H - 2), (W - 2, H - 2)], fill=amber)
    draw.line([(W - 2, H - 10), (W - 2, H - 2)], fill=amber)
    return img

def draw_tab_button(accent):
    """2-frame horizontal tab button (260x44 = two 130x44 frames)."""
    fw, fh = 130, 44
    sheet = Image.new("RGBA", (fw * 2, fh), (0, 0, 0, 0))
    for idx, mult in enumerate((0.65, 1.0)):
        im = Image.new("RGBA", (fw, fh), (int(16 * mult), int(34 * mult), int(44 * mult), 255))
        d = ImageDraw.Draw(im)
        top_c = tuple(int(c * mult) for c in accent) + (255,)
        d.rectangle([1, 1, fw - 2, 5], fill=top_c)
        d.rectangle([0, 0, fw - 1, fh - 1], outline=(62, 110, 126, 255) if idx == 0 else (240, 174, 70, 255))
        sheet.paste(im, (idx * fw, 0))
    return sheet

def write_yug_trigger():
    p = os.path.join(MOD, "common/scripted_triggers/YGwar_scripted_triggers.txt")
    txt = """# YGwar scripted triggers (clean names — never collide with 3-letter country tags)
YGwar_is_yugoslav_tag = {
\tOR = {
\t\ttag = YUG
\t\ttag = SVN
\t\ttag = CRO
\t\ttag = BOS
\t\ttag = SER
\t\ttag = MNT
\t\ttag = MAC
\t\ttag = VOJ
\t\ttag = KOS
\t\ttag = RSB
\t\ttag = RSK
\t\ttag = HRZ
\t}
}
"""
    with open(p, "w", encoding="utf-8") as f:
        f.write(txt)

def write_tech_tags():
    p = os.path.join(MOD, "common/technology_tags/YGwar_technology_tags.txt")
    lines = [
        "# YGwar 1990-2000 Research Tree Folders & Categories (7 dedicated tabs)",
        "technology_categories = {",
        "\tygwar_inf_cat",
        "\tygwar_arm_cat",
        "\tygwar_air_cat",
        "\tygwar_nav_cat",
        "\tygwar_elec_cat",
        "\tygwar_ind_cat",
        "}",
        "",
        "technology_folders = {",
    ]
    for fid, ledger, *_ in FOLDERS:
        lines.append(f"\t{fid} = {{ ledger = {ledger} }}")
    lines.append("}")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

def write_technologies():
    p = os.path.join(MOD, "common/technologies/YGwar_1990_2000_techs.txt")
    # Map prereqs -> children for `path = { leads_to_tech = ... }`
    children = {}
    for row in TECHS:
        tid, _, _, _, _, _, pre, *_ = row
        if pre:
            children.setdefault(pre, []).append(tid)

    lines = ["# YGwar 1990-2000 Yugoslav & Continental Research Tree (7 tabs, real equipment)", "technologies = {"]
    for tid, folder, cat, cx, cy, yr, pre, extra, names, descs in TECHS:
        lines.append(f"\t{tid} = {{")
        if extra.strip():
            lines.append(f"\t\t{extra.strip()}")
        for ch in children.get(tid, []):
            lines.append(f"\t\tpath = {{ leads_to_tech = {ch} research_cost_coeff = 1 }}")
        lines.append("\t\tresearch_cost = 1.6")
        lines.append(f"\t\tstart_year = {yr}")
        lines.append(f"\t\tfolder = {{ name = {folder} position = {{ x = {cx} y = {cy} }} }}")
        lines.append(f"\t\tcategories = {{ {cat} }}")
        lines.append("\t\tai_will_do = { factor = 4 }")
        lines.append("\t}")
    lines.append("}")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

def write_gui_and_gfx():
    # Generate 2D icons for all technologies + equipment + 7 tab buttons
    gfx_lines = ["spriteTypes = {"]
    folder_colors = {f[0]: f[5] for f in FOLDERS}

    # Background panel
    bg_path = os.path.join(MOD, "gfx/interface/techtree/ygwar_techtree_bg.dds")
    if not os.path.exists(bg_path):
        bg = Image.new("RGBA", (1280, 720), (12, 24, 34, 255))
        save_dds_argb32(bg, bg_path)
    gfx_lines.append('\tspriteType = { name = "GFX_ygwar_techtree_bg" texturefile = "gfx/interface/techtree/ygwar_techtree_bg.dds" }')

    for fid, _, _, _, _, accent in FOLDERS:
        tpath = os.path.join(MOD, f"gfx/interface/techtree/{fid}_tab.dds")
        save_dds_argb32(draw_tab_button(accent), tpath)
        gfx_lines.append(f'\tspriteType = {{ name = "GFX_{fid}_tab" texturefile = "gfx/interface/techtree/{fid}_tab.dds" noOfFrames = 2 }}')

    for tid, folder, _, _, _, _, _, _, names, _ in TECHS:
        ipath = os.path.join(MOD, f"gfx/interface/technologies/{tid}.dds")
        save_dds_argb32(draw_tech_icon(tid, folder, names[1], folder_colors[folder]), ipath)
        gfx_lines.append(f'\tspriteType = {{ name = "GFX_{tid}_medium" texturefile = "gfx/interface/technologies/{tid}.dds" }}')

    # Equipment icons matching equipment keys
    eq_icons = [
        ("yug_m70_equipment", "ygwar_infantry_folder", "Zastava M70"),
        ("yug_m76_equipment", "ygwar_infantry_folder", "Zastava M76"),
        ("yug_m90_equipment", "ygwar_infantry_folder", "Zastava M90"),
        ("yug_m21_equipment", "ygwar_infantry_folder", "Zastava M21"),
        ("yug_osa_equipment", "ygwar_infantry_folder", "M79 Osa"),
        ("yug_fagot_equipment", "ygwar_infantry_folder", "9K111 Fagot"),
        ("yug_strela_equipment", "ygwar_infantry_folder", "Strela-2M"),
        ("yug_igla_equipment", "ygwar_infantry_folder", "9K38 Igla"),
        ("yug_2s1_equipment", "ygwar_artillery_folder", "2S1 Gvozdika"),
        ("yug_nora_equipment", "ygwar_artillery_folder", "M-84 Nora"),
        ("yug_oganj_equipment", "ygwar_artillery_folder", "M-77 Oganj"),
        ("yug_orkan_equipment", "ygwar_artillery_folder", "M-87 Orkan"),
        ("yug_bov_equipment", "ygwar_armor_folder", "BOV-M"),
        ("yug_m80_equipment", "ygwar_armor_folder", "BVP M-80A"),
        ("yug_m80ab_equipment", "ygwar_armor_folder", "BVP M-80AB1"),
        ("yug_t55_equipment", "ygwar_armor_folder", "T-55A"),
        ("yug_m84_equipment", "ygwar_armor_folder", "M-84 MBT"),
        ("yug_m84a_equipment", "ygwar_armor_folder", "M-84A MBT"),
        ("yug_degman_equipment", "ygwar_armor_folder", "M-95 Degman"),
        ("yug_mig21_equipment", "ygwar_air_folder", "MiG-21bis"),
        ("yug_mig29_equipment", "ygwar_air_folder", "MiG-29B"),
        ("yug_mig29sm_equipment", "ygwar_air_folder", "MiG-29SM"),
        ("yug_g4_equipment", "ygwar_air_folder", "G-4 Galeb"),
        ("yug_orao_equipment", "ygwar_air_folder", "J-22 Orao"),
        ("yug_orao_modern_equipment", "ygwar_air_folder", "J-22M Orao"),
        ("yug_koncar_equipment", "ygwar_navy_folder", "Koncar RTOP"),
        ("yug_kotor_equipment", "ygwar_navy_folder", "Kotor VPBR"),
        ("yug_kralj_equipment", "ygwar_navy_folder", "Kralj RTOP"),
        ("yug_heroj_equipment", "ygwar_navy_folder", "Heroj P-821"),
        ("yug_sava_equipment", "ygwar_navy_folder", "Sava P-831"),
    ]
    for eq, fld, lbl in eq_icons:
        epath = os.path.join(MOD, f"gfx/interface/technologies/{eq}.dds")
        save_dds_argb32(draw_tech_icon(eq, fld, lbl, folder_colors[fld]), epath)
        gfx_lines.append(f'\tspriteType = {{ name = "GFX_{eq}_medium" texturefile = "gfx/interface/technologies/{eq}.dds" }}')

    gfx_lines.append("}")
    with open(os.path.join(MOD, "interface/YGwar_technologies.gfx"), "w", encoding="utf-8") as f:
        f.write("\n".join(gfx_lines) + "\n")

    # Build clean 7-tab countrytechtreeview.gui
    gui_lines = [
        "guiTypes = {",
        "\tcontainerWindowType = {",
        '\t\tname = "countrytechtreeview"',
        "\t\tposition = { x = -606 y = 78 }",
        "\t\tsize = { width = 100%% height = 100%% }",
        "\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
        "\t\tdrag_scroll = { left middle }",
        "\t\tverticalScrollbar = \"right_vertical_slider\"",
        "\t\thorizontalScrollbar = \"bottom_horizontal_slider\"",
        "\t\tscroll_wheel_factor = 40",
        '\t\tbackground = { name = "Background" quadTextureSprite = "GFX_tiled_window_2b_border" }',
        "",
        "\t\tcontainerWindowType = {",
        '\t\t\tname = "folder_tabs"',
        "\t\t\tposition = { x = 40 y = 7 }",
        "\t\t\tsize = { width = 100%% height = 52 }",
    ]
    for idx, (fid, *_) in enumerate(FOLDERS):
        tx = idx * 134
        gui_lines.extend([
            "\t\t\tbuttonType = {",
            f'\t\t\t\tname = "{fid}_tab"',
            f"\t\t\t\tposition = {{ x = {tx} y = 0 }}",
            f'\t\t\t\tquadTextureSprite = "GFX_{fid}_tab"',
            "\t\t\t\tframe = 1",
            '\t\t\t\tclicksound = click_default',
            "\t\t\t}",
            "\t\t\tinstantTextBoxType = {",
            f'\t\t\t\tname = "{fid}_tab_title"',
            f"\t\t\t\tposition = {{ x = {tx + 4} y = 13 }}",
            '\t\t\t\tfont = "hoi_16mbs"',
            f'\t\t\t\ttext = "{fid}"',
            "\t\t\t\tmaxWidth = 122",
            "\t\t\t\tmaxHeight = 24",
            "\t\t\t\tformat = center",
            "\t\t\t\talwaystransparent = yes",
            "\t\t\t}",
        ])
    gui_lines.append("\t\t}")
    gui_lines.append("")

    for fid, *_ in FOLDERS:
        gui_lines.extend([
            "\t\tcontainerWindowType = {",
            f'\t\t\tname = "{fid}"',
            "\t\t\tposition = { x = 0 y = 56 }",
            "\t\t\tsize = { width = 100%% height = 100%% }",
            "\t\t\tmargin = { top = 13 left = 13 bottom = 24 right = 25 }",
            "\t\t\tdrag_scroll = { left middle }",
            '\t\t\tverticalScrollbar = "right_vertical_slider"',
            '\t\t\thorizontalScrollbar = "bottom_horizontal_slider"',
            "\t\t\tscroll_wheel_factor = 40",
            '\t\t\tbackground = { name = "Background" quadTextureSprite = "GFX_ygwar_techtree_bg" }',
            "\t\t\tgridboxtype = {",
            f'\t\t\t\tname = "{fid}_grid"',
            "\t\t\t\tposition = { x = 90 y = 20 }",
            "\t\t\t\tsize = { width = 100%% height = 100%% }",
            "\t\t\t\tslotsize = { width = 110 height = 110 }",
            "\t\t\t\tformat = UPPER_LEFT",
            "\t\t\t}",
            "\t\t}",
            "",
        ])

    gui_lines.extend([
        "\t\tbuttonType = {",
        '\t\t\tname = "close_button"',
        "\t\t\tposition = { x = -50 y = 11 }",
        '\t\t\tquadTextureSprite = "GFX_closebutton"',
        '\t\t\tbuttonFont = "Main_14_black"',
        '\t\t\tshortcut = "ESCAPE"',
        "\t\t\tOrientation = UPPER_RIGHT",
        '\t\t\tclicksound = click_close',
        "\t\t}",
        "\t}",
        "",
        "\tcontainerWindowType = {",
        '\t\tname = "techtree_item"',
        "\t\tposition = { x = 0 y = 5 }",
        "\t\tsize = { width = 72 height = 72 }",
        "\t\tclipping = no",
        "\t\tbuttonType = {",
        '\t\t\tname = "Background"',
        "\t\t\tposition = { x = 0 y = 0 }",
        '\t\t\tquadTextureSprite = "GFX_technology_unavailable_item_bg"',
        "\t\t}",
        "\t\ticonType = {",
        '\t\t\tname = "Icon"',
        "\t\t\tposition = { x = 3 y = 3 }",
        "\t\t\talwaystransparent = yes",
        "\t\t}",
        "\t\ticonType = {",
        '\t\t\tname = "bonus_icon"',
        "\t\t\tposition = { x = -1 y = -22 }",
        '\t\t\tspriteType = "GFX_tech_sharing_icon"',
        "\t\t}",
        "\t\tinstantTextBoxType = {",
        '\t\t\tname = "Name"',
        "\t\t\tposition = { x = 3 y = 3 }",
        '\t\t\tfont = "hoi_16mbs"',
        "\t\t\tmaxWidth = 138",
        "\t\t\tmaxHeight = 20",
        "\t\t\tformat = left",
        "\t\t\talwaystransparent = yes",
        "\t\t}",
        "\t\tinstantTextBoxType = {",
        '\t\t\tname = "bonus"',
        "\t\t\tposition = { x = 0 y = -22 }",
        '\t\t\tfont = "hoi_16mbs"',
        "\t\t\tmaxWidth = 80",
        "\t\t\tmaxHeight = 20",
        "\t\t\tformat = center",
        "\t\t}",
        "\t}",
        "}",
    ])
    with open(os.path.join(MOD, "interface/countrytechtreeview.gui"), "w", encoding="utf-8") as f:
        f.write("\n".join(gui_lines) + "\n")

def update_yug_countries_exclusive_tech():
    """
    For all 12 Yugoslav tags (YUG SVN CRO BOS SER MNT MAC VOJ KOS RSB RSK HRZ),
    remove legacy vanilla set_technology blocks and grant ONLY custom YGwar 1990 technologies!
    """
    yug_tech_block = """# --- YGWAR_1990_TECH_START ---
set_technology = {
\tygwar_inf_1990 = 1
\tygwar_at_1990 = 1
\tygwar_mbt_1990 = 1
\tygwar_ifv_1990 = 1
\tygwar_arty_1990 = 1
\tygwar_air_1990 = 1
\tygwar_air_mig29_1990 = 1
\tygwar_nav_koncar_1990 = 1
\tygwar_nav_kotor_1990 = 1
\tygwar_nav_heroj_1990 = 1
\tygwar_comp_1990 = 1
\tygwar_ind_1990 = 1
}
# --- YGWAR_1990_TECH_END ---"""

    yug_count = 0
    for tag in YUG_TAGS:
        matches = glob.glob(os.path.join(MOD, "history/countries", f"{tag}*.txt"))
        if not matches:
            continue
        fp = matches[0]
        txt = open(fp, encoding="utf-8").read()
        # Strip any old vanilla set_technology = { ... } blocks and old YGWAR_1990_TECH block
        txt = re.sub(r"# --- YGWAR_1990_TECH_START ---.*?(?=# --- YGWAR_|\Z)", "", txt, flags=re.S)
        # Also remove standalone vanilla set_technology blocks (containing infantry_weapons or gw_artillery)
        def strip_vanilla_tech(s):
            out = []
            i = 0
            for m in re.finditer(r"\bset_technology\s*=\s*\{", s):
                # find matching }
                d = 1
                j = m.end()
                while j < len(s) and d > 0:
                    if s[j] == "{": d += 1
                    elif s[j] == "}": d -= 1
                    j += 1
                blk = s[m.start():j]
                if any(v in blk for v in ("infantry_weapons", "gw_artillery", "early_ship_hull", "early_destroyer", "iw_small_airframe", "early_fighter")):
                    out.append(s[i:m.start()])
                    i = j
            out.append(s[i:])
            return "".join(out)

        txt = strip_vanilla_tech(txt)
        # For YUG, also remove old vanilla MtG/BBA naval/air block (Stage 3 replaces YUG navy/air with custom Koncar/Kotor/MiG-29/Orao/G-4!)
        if tag == "YUG":
            txt = re.sub(r"# --- YGWAR_AIR_NAVY_1990_START ---.*?# --- YGWAR_AIR_NAVY_1990_END ---", "", txt, flags=re.S)

        txt = re.sub(r"\n{3,}", "\n\n", txt).rstrip() + "\n\n" + yug_tech_block + "\n"
        with open(fp, "w", encoding="utf-8") as f:
            f.write(txt)
        yug_count += 1
    return yug_count

def write_trilingual_loc():
    en, ru, uk = ["l_english:"], ["l_russian:"], ["l_ukrainian:"]

    for fid, _, luk, len_, lru, _ in FOLDERS:
        en.append(f' {fid}:0 "{len_}"')
        ru.append(f' {fid}:0 "{lru}"')
        uk.append(f' {fid}:0 "{luk}"')

    for tid, _, _, _, _, _, _, _, (luk, len_, lru), (duk, den, dru) in TECHS:
        en.append(f' {tid}:0 "{len_}"')
        en.append(f' {tid}_desc:0 "{den}"')
        ru.append(f' {tid}:0 "{lru}"')
        ru.append(f' {tid}_desc:0 "{dru}"')
        uk.append(f' {tid}:0 "{luk}"')
        uk.append(f' {tid}_desc:0 "{duk}"')

    eq_names = [
        ("yug_m70_equipment", ("Zastava M70AB2", "Zastava M70AB2", "Zastava M70AB2")),
        ("yug_m76_equipment", ("Zastava M76 / M84", "Zastava M76 / M84", "Zastava M76 / M84")),
        ("yug_m90_equipment", ("Zastava M90", "Zastava M90", "Zastava M90")),
        ("yug_m21_equipment", ("Zastava M21 (5.56 мм)", "Zastava M21 (5.56mm)", "Zastava M21 (5.56 мм)")),
        ("yug_osa_equipment", ("M79 Osa / M80 Zolja", "M79 Osa / M80 Zolja", "M79 Osa / M80 Zolja")),
        ("yug_fagot_equipment", ("9К111 «Фагот»", "9K111 Fagot ATGM", "9К111 «Фагот»")),
        ("yug_strela_equipment", ("ПЗРК «Стріла-2М»", "Strela-2M MANPADS", "ПЗРК «Стрела-2М»")),
        ("yug_igla_equipment", ("ПЗРК 9К38 «Ігла»", "9K38 Igla MANPADS", "ПЗРК 9К38 «Игла»")),
        ("yug_2s1_equipment", ("2С1 «Гвоздика» / D-30J", "2S1 Gvozdika / D-30J", "2С1 «Гвоздика» / Д-30J")),
        ("yug_nora_equipment", ("M-84 Nora 152 мм", "M-84 Nora 152mm", "M-84 Nora 152 мм")),
        ("yug_oganj_equipment", ("M-77 Oganj 128 мм", "M-77 Oganj 128mm", "M-77 Oganj 128 мм")),
        ("yug_orkan_equipment", ("M-87 Orkan 262 мм", "M-87 Orkan 262mm", "M-87 Orkan 262 мм")),
        ("yug_bov_equipment", ("БТР BOV-M / TAM-110", "BOV-M / TAM-110 APC", "БТР BOV-M / TAM-110")),
        ("yug_m80_equipment", ("БМП BVP M-80A", "BVP M-80A IFV", "БМП BVP M-80A")),
        ("yug_m80ab_equipment", ("БМП BVP M-80AB1", "BVP M-80AB1 IFV", "БМП BVP M-80AB1")),
        ("yug_mbt_equipment", ("Югославський ОБТ", "Yugoslav Main Battle Tank", "Югославский ОБТ")),
        ("yug_t55_equipment", ("Танк T-55A", "T-55A Tank", "Танк Т-55А")),
        ("yug_m84_equipment", ("Танк M-84", "M-84 Main Battle Tank", "Танк М-84")),
        ("yug_m84a_equipment", ("Танк M-84A", "M-84A Main Battle Tank", "Танк М-84А")),
        ("yug_degman_equipment", ("Танк M-95 Degman", "M-95 Degman MBT", "Танк М-95 «Дегман»")),
        ("yug_fighter_equipment", ("Югославський винищувач", "Yugoslav Fighter", "Югославский истребитель")),
        ("yug_mig21_equipment", ("МіГ-21біс", "MiG-21bis", "МиГ-21бис")),
        ("yug_mig29_equipment", ("L-18 МіГ-29Б", "L-18 MiG-29B", "L-18 МиГ-29Б")),
        ("yug_mig29sm_equipment", ("МіГ-29СМ", "MiG-29SM", "МиГ-29СМ")),
        ("yug_cas_equipment", ("Югославський штурмовик", "Yugoslav Attack Jet", "Югославский штурмовик")),
        ("yug_g4_equipment", ("G-4 Super Galeb", "G-4 Super Galeb", "G-4 Super Galeb")),
        ("yug_orao_equipment", ("J-22 Orao", "J-22 Orao", "J-22 Orao")),
        ("yug_orao_modern_equipment", ("J-22M Orao", "J-22M Orao", "J-22M Orao")),
        ("yug_surface_equipment", ("Ракетний корабель ЮРМ", "Yugoslav Missile Craft", "Ракетный корабль ЮВМ")),
        ("yug_koncar_equipment", ("Ракетний катер класу Končar", "Končar-Class Missile Boat", "Ракетный катер типа Končar")),
        ("yug_kotor_equipment", ("Фрегат класу Kotor", "Kotor-Class Frigate", "Фрегат типа Kotor")),
        ("yug_kralj_equipment", ("Корвет класу Kralj", "Kralj-Class Corvette", "Корвет типа Kralj")),
        ("yug_sub_equipment", ("Підводний човен ЮРМ", "Yugoslav Submarine", "Подводная лодка ЮВМ")),
        ("yug_heroj_equipment", ("ПЧ класу Heroj (P-821)", "Heroj-Class Submarine", "ПЛ типа Heroj")),
        ("yug_sava_equipment", ("ПЧ класу Sava (P-831)", "Sava-Class Submarine", "ПЛ типа Sava")),
        ("yug_mbt_battalion", ("Танковий батальйон (M-84 / T-55)", "MBT Battalion (M-84 / T-55)", "Танковый батальон (М-84 / Т-55)")),
        ("yug_to_militia", ("Територіальна оборона (ТО)", "Territorial Defense (TO)", "Территориальная оборона (ТО)")),
        ("yug_milicija", ("Спеціальна поліція (Міліція)", "Special Police (Milicija)", "Специальная полиция (Милиция)")),
        ("yug_paramilitary", ("Воєнізоване формування", "Paramilitary Unit", "Военизированное формирование")),
        ("yug_surface_unit", ("Ракетний корабель / Фрегат", "Missile Craft / Frigate", "Ракетный корабль / Фрегат")),
        ("yug_sub_unit", ("Підводний човен", "Attack Submarine", "Подводная лодка")),
    ]
    for k, (luk, len_, lru) in eq_names:
        en.append(f' {k}:0 "{len_}"')
        ru.append(f' {k}:0 "{lru}"')
        uk.append(f' {k}:0 "{luk}"')

    for sub, fn, lines in (
        ("english", "YGwar_technologies_l_english.yml", en),
        ("russian", "YGwar_technologies_l_russian.yml", ru),
        ("ukrainian", "YGwar_technologies_l_ukrainian.yml", uk),
    ):
        d = os.path.join(MOD, "localisation", sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, fn), "w", encoding="utf-8-sig") as f:
            f.write("\n".join(lines) + "\n")

def main():
    write_yug_trigger()
    write_tech_tags()
    os.makedirs(os.path.join(MOD, "common/units/equipment"), exist_ok=True)
    with open(os.path.join(MOD, "common/units/equipment/YGwar_yug_equipment.txt"), "w", encoding="utf-8") as f:
        f.write(EQUIPMENT_TXT)
    with open(os.path.join(MOD, "common/units/YGwar_yug_units.txt"), "w", encoding="utf-8") as f:
        f.write(UNITS_TXT)
    write_technologies()
    write_gui_and_gfx()
    yc = update_yug_countries_exclusive_tech()
    write_trilingual_loc()
    print(f"Stage 2 complete: 7 dedicated tabs, {len(TECHS)} custom technologies, 30 real Yugoslav equipment items (M70/M76/M-84/M-80/2S1/MiG-29/Orao/G-4/Koncar/Kotor), 6 custom units, {yc} Yugoslav tags stripped of vanilla tech, EN/RU/UK loc.")

if __name__ == "__main__":
    main()
