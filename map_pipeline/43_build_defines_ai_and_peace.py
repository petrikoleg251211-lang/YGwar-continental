#!/usr/bin/env python3
"""
Step 43: Build 1990-2005 Defines, Modern AI Division Templates, and Anti-Border-Gore AI Peace Rules.
- Creates `common/defines/YGwar_defines.lua` for the 1990.1.1 -> 2005.1.1 timeline & AI anti-lag tuning.
- Creates `common/ai_templates/YGwar_ai_templates.txt` so AI builds modern balanced infantry, motorized,
  armored, and mountain divisions instead of stalling on the empty placeholder.
- Creates `common/peace_conference/ai_peace/YGwar_ai_peace.txt` so AI prioritizes cores, claims,
  contiguous borders, and avoids chaotic border gore.
Idempotent: safe to re-run.
"""
import os

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write_defines():
    out_dir = os.path.join(MOD_DIR, "common", "defines")
    os.makedirs(out_dir, exist_ok=True)
    fp = os.path.join(out_dir, "YGwar_defines.lua")
    content = """-- YGwar 1990-2005 Continental Defines
NDefines.NGame.START_DATE = "1990.1.1.12"
NDefines.NGame.END_DATE = "2005.1.1.1"
NDefines.NGame.MAX_SCRIPTED_LOC_RECURSION = 60

-- Faster modern 1990s diplomacy & crisis pacing
NDefines.NDiplomacy.TENSION_DECAY_DAILY = 0.004
NDefines.NDiplomacy.BASE_GENERATE_WARGOAL_DAILY_PP = 0.25
NDefines.NDiplomacy.WARGOAL_JUSTIFY_TENSION_FROM_PRODUCTION = 20.0
NDefines.NDiplomacy.VOLUNTEERS_DIVISIONS_REQUIRED = 10

-- AI Performance & Anti-Lag Division Management (Kaiserreich / TFR style)
NDefines.NAI.MAX_MICRO_ATTACKS_PER_ORDER = 4
NDefines.NAI.DIVISION_UPGRADE_MIN_XP = 10
NDefines.NAI.DIVISION_CREATE_MIN_XP = 25
NDefines.NAI.MIN_FIELD_STRENGTH_TO_BUILD_UNITS = 0.72
NDefines.NAI.MIN_MANPOWER_TO_BUILD_UNITS = 0.65
NDefines.NAI.DESIRED_UNITS_FACTOR_AREA_ORDER = 0.75
NDefines.NAI.MAX_FUEL_CONSUMPTION_RATIO_FOR_AIR_TRAINING = 0.3
NDefines.NAI.MAX_FUEL_CONSUMPTION_RATIO_FOR_NAVY_TRAINING = 0.3

-- Modern 1990s combat & supply flow
NDefines.NMilitary.MAX_ARMY_EXPERIENCE = 500
NDefines.NMilitary.MAX_NAVY_EXPERIENCE = 500
NDefines.NMilitary.MAX_AIR_EXPERIENCE = 500
NDefines.NCountry.BASE_MAX_COMMAND_POWER = 200.0
"""
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def write_ai_templates():
    out_dir = os.path.join(MOD_DIR, "common", "ai_templates")
    os.makedirs(out_dir, exist_ok=True)
    fp = os.path.join(out_dir, "YGwar_ai_templates.txt")
    content = """# YGwar 1990s AI Division Templates (Modernized Infantry, Motorized, Armor, Mountain, Garrison)

infantry_generic = {
\trole = infantry
\tupgrade_prio = {
\t\tfactor = 2
\t}

\tinfantry_default = {
\t\tupgrade_prio = { factor = 2 }
\t\ttarget_width = 21
\t\twidth_weight = 1.0
\t\tcolumn_swap_factor = 0.5
\t\ttarget_template = {
\t\t\tsupport = {
\t\t\t\tengineer = 1
\t\t\t\trecon = 1
\t\t\t\tartillery = 1
\t\t\t\tanti_tank = 1
\t\t\t}
\t\t\tregiments = {
\t\t\t\tinfantry = 9
\t\t\t\tartillery_brigade = 1
\t\t\t}
\t\t}
\t\tallowed_types = {
\t\t\tinfantry
\t\t\tartillery_brigade
\t\t\tengineer
\t\t\trecon
\t\t\tartillery
\t\t\tanti_tank
\t\t\tanti_air
\t\t}
\t}
}

motorized_generic = {
\trole = mobile
\tupgrade_prio = {
\t\tfactor = 2
\t}

\tmotorized_default = {
\t\tupgrade_prio = { factor = 2 }
\t\ttarget_width = 20
\t\twidth_weight = 1.0
\t\tcolumn_swap_factor = 0.5
\t\ttarget_template = {
\t\t\tsupport = {
\t\t\t\tengineer = 1
\t\t\t\trecon = 1
\t\t\t\tartillery = 1
\t\t\t\tanti_air = 1
\t\t\t}
\t\t\tregiments = {
\t\t\t\tmotorized = 8
\t\t\t\tlight_armor = 2
\t\t\t}
\t\t}
\t\tallowed_types = {
\t\t\tmotorized
\t\t\tmechanized
\t\t\tlight_armor
\t\t\tengineer
\t\t\trecon
\t\t\tartillery
\t\t\tanti_air
\t\t\tanti_tank
\t\t}
\t}
}

armor_generic = {
\trole = armor
\tupgrade_prio = {
\t\tfactor = 3
\t}

\tmedium_armor_default = {
\t\tupgrade_prio = { factor = 3 }
\t\ttarget_width = 24
\t\twidth_weight = 1.0
\t\tcolumn_swap_factor = 0.5
\t\ttarget_template = {
\t\t\tsupport = {
\t\t\t\tengineer = 1
\t\t\t\trecon = 1
\t\t\t\tartillery = 1
\t\t\t\tanti_air = 1
\t\t\t}
\t\t\tregiments = {
\t\t\t\tmedium_armor = 6
\t\t\t\tmotorized = 6
\t\t\t}
\t\t}
\t\tallowed_types = {
\t\t\tmedium_armor
\t\t\tlight_armor
\t\t\tmodern_armor
\t\t\tmotorized
\t\t\tmechanized
\t\t\tengineer
\t\t\trecon
\t\t\tartillery
\t\t\tanti_air
\t\t}
\t}
}

mountaineers_generic = {
\trole = mountaineers
\tupgrade_prio = {
\t\tfactor = 2
\t}

\tmountaineers_default = {
\t\tupgrade_prio = { factor = 2 }
\t\ttarget_width = 18
\t\twidth_weight = 1.0
\t\tcolumn_swap_factor = 0.5
\t\ttarget_template = {
\t\t\tsupport = {
\t\t\t\tengineer = 1
\t\t\t\trecon = 1
\t\t\t\tartillery = 1
\t\t\t}
\t\t\tregiments = {
\t\t\t\tmountaineers = 9
\t\t\t}
\t\t}
\t\tallowed_types = {
\t\t\tmountaineers
\t\t\tengineer
\t\t\trecon
\t\t\tartillery
\t\t\tanti_tank
\t\t}
\t}
}

garrison_generic = {
\trole = garrison
\tupgrade_prio = {
\t\tfactor = 1
\t}

\tgarrison_default = {
\t\tupgrade_prio = { factor = 1 }
\t\ttarget_width = 12
\t\twidth_weight = 1.0
\t\tcolumn_swap_factor = 0.5
\t\ttarget_template = {
\t\t\tsupport = {
\t\t\t\tengineer = 1
\t\t\t}
\t\t\tregiments = {
\t\t\t\tinfantry = 6
\t\t\t}
\t\t}
\t\tallowed_types = {
\t\t\tinfantry
\t\t\tengineer
\t\t}
\t}
}
"""
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def write_ai_peace():
    out_dir = os.path.join(MOD_DIR, "common", "peace_conference", "ai_peace")
    os.makedirs(out_dir, exist_ok=True)
    fp = os.path.join(out_dir, "YGwar_ai_peace.txt")
    content = """# YGwar Anti-Border-Gore Peace Conference AI Desires

peace_ai_desires = {
\t# Strongly prefer taking own cores and claims
\tygwar_take_cores = {
\t\tpeace_action_type = take_states
\t\tenable = {
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tis_core_of = ROOT
\t\t\t}
\t\t}
\t\tai_desire = 120
\t}

\tygwar_take_claims = {
\t\tpeace_action_type = take_states
\t\tenable = {
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tis_claimed_by = ROOT
\t\t\t}
\t\t}
\t\tai_desire = 80
\t}

\t# Prefer contiguous border expansion
\tygwar_contiguous_states = {
\t\tpeace_action_type = take_states
\t\tenable = {
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tany_neighbor_state = {
\t\t\t\t\tOR = {
\t\t\t\t\t\tis_owned_by = ROOT
\t\t\t\t\t\tpc_is_state_claimed_by = ROOT
\t\t\t\t\t}
\t\t\t\t}
\t\t\t}
\t\t}
\t\tai_desire = 35
\t}

\t# Strongly discourage annexing distant non-core/non-claim enclaves (anti-border-gore)
\tygwar_avoid_distant_border_gore = {
\t\tpeace_action_type = take_states
\t\tenable = {
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tNOT = { is_core_of = ROOT }
\t\t\t\tNOT = { is_claimed_by = ROOT }
\t\t\t\tNOT = {
\t\t\t\t\tany_neighbor_state = {
\t\t\t\t\t\tOR = {
\t\t\t\t\t\t\tis_owned_by = ROOT
\t\t\t\t\t\t\tpc_is_state_claimed_by = ROOT
\t\t\t\t\t\t}
\t\t\t\t\t}
\t\t\t\t}
\t\t\t}
\t\t}
\t\tai_desire = -90
\t}

\t# Democracies prefer liberating or puppet/government change over annexing foreign cores
\tygwar_democratic_liberate = {
\t\tpeace_action_type = { liberate force_government }
\t\tenable = {
\t\t\tROOT = { has_government = democratic }
\t\t}
\t\tai_desire = 65
\t}

\tygwar_democratic_avoid_annex = {
\t\tpeace_action_type = take_states
\t\tenable = {
\t\t\tROOT = { has_government = democratic }
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tNOT = { is_core_of = ROOT }
\t\t\t\tNOT = { is_claimed_by = ROOT }
\t\t\t}
\t\t}
\t\tai_desire = -75
\t}

\t# Non-democracies prefer puppet/buffer states when far from home
\tygwar_prefer_buffer_puppet = {
\t\tpeace_action_type = puppet
\t\tenable = {
\t\t\tROOT = { NOT = { has_government = democratic } }
\t\t\tROOT.FROM.FROM.FROM = {
\t\t\t\tNOT = { is_core_of = ROOT }
\t\t\t\tNOT = { is_claimed_by = ROOT }
\t\t\t}
\t\t}
\t\tai_desire = 40
\t}
}
"""
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    write_defines()
    write_ai_templates()
    write_ai_peace()
    print("Created common/defines/YGwar_defines.lua, common/ai_templates/YGwar_ai_templates.txt, and common/peace_conference/ai_peace/YGwar_ai_peace.txt.")


if __name__ == "__main__":
    main()
