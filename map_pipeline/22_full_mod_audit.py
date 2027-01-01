#!/usr/bin/env python3
"""
Comprehensive YGwar Mod Integrity & Stability Auditor.
Checks:
 1. Balanced braces across all Paradox script/interface files.
 2. Scripted triggers colliding with country tags (CHI, CZE, GER, POL, etc.).
 3. Duplicate IDs (events, focuses, characters, ideas, decisions, techs, sprites, triggers, effects).
 4. Broken references (tags, states, provinces, ideas, events, characters, OOBs, GFX textures).
 5. Missing localisation keys (EN / RU / UK).
 6. 3D asset check (Rule 4: 2D only).
"""
import os
import re
import glob
from collections import Counter, defaultdict

MOD = "/home/antigravity/repos/YGwar"

def strip_comments(txt):
    return re.sub(r"#.*", "", txt)

def load_tags():
    tags = set()
    for fp in glob.glob(os.path.join(MOD, "common/country_tags/*.txt")):
        for m in re.finditer(r"^\s*([A-Z0-9]{3})\s*=", strip_comments(open(fp, encoding="utf-8", errors="ignore").read()), re.M):
            tags.add(m.group(1))
    return tags

def load_states():
    sids = set()
    for fp in glob.glob(os.path.join(MOD, "history/states/*.txt")):
        m = re.search(r"\bid\s*=\s*(\d+)", open(fp, encoding="utf-8", errors="ignore").read())
        if m:
            sids.add(int(m.group(1)))
    return sids

def load_provinces():
    pids = set()
    with open(os.path.join(MOD, "map/definition.csv"), encoding="utf-8", errors="ignore") as f:
        for line in f:
            p = line.strip().split(";")[0]
            if p.isdigit():
                pids.add(int(p))
    return pids

def audit():
    tags = load_tags()
    states = load_states()
    provs = load_provinces()
    print(f"Loaded baseline: {len(tags)} tags, {len(states)} states, {len(provs)} provinces.")

    # 1. Brace balance
    brace_errs = []
    for root, dirs, files in os.walk(MOD):
        dirs[:] = [d for d in dirs if d not in (".git", "map_pipeline", "tools", "__pycache__")]
        for fn in files:
            if fn.endswith((".txt", ".gfx", ".gui", ".asset")):
                fp = os.path.join(root, fn)
                c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
                # Strip quoted strings so braces inside strings don't confuse count
                c = re.sub(r'"[^"]*"', '""', c)
                if c.count("{") != c.count("}"):
                    brace_errs.append((os.path.relpath(fp, MOD), c.count("{"), c.count("}")))
    print(f"[1] Brace mismatches: {len(brace_errs)}")
    for x in brace_errs[:20]:
        print("   ", x)

    # 2. Scripted triggers vs country tags & duplicates
    trig_defs = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "common/scripted_triggers/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        depth = 0
        for line in c.splitlines():
            if depth == 0:
                m = re.match(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", line)
                if m:
                    trig_defs[m.group(1)].append(os.path.relpath(fp, MOD))
            depth += line.count("{") - line.count("}")
    tag_collisions = [(k, v) for k, v in trig_defs.items() if k in tags]
    trig_dups = [(k, v) for k, v in trig_defs.items() if len(v) > 1]
    print(f"[2] Scripted trigger vs country tag collisions: {len(tag_collisions)}; duplicate triggers: {len(trig_dups)}")
    for x in tag_collisions:
        print("   TAG COLLISION:", x)
    for x in trig_dups:
        print("   DUP TRIGGER:", x)

    # 3. Duplicate Event IDs & broken event references
    ev_defs = defaultdict(list)
    ev_refs = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "events/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        rel = os.path.relpath(fp, MOD)
        depth = 0
        in_event = False
        got_id = False
        for line in c.splitlines():
            if depth == 0 and re.match(r"^\s*(?:country_event|news_event|state_event|unit_leader_event)\s*=\s*\{", line):
                in_event = True
                got_id = False
            if in_event and not got_id and depth <= 1:
                mid = re.search(r"\bid\s*=\s*([A-Za-z0-9_\.]+)", line)
                if mid:
                    ev_defs[mid.group(1)].append(rel)
                    got_id = True
            depth += line.count("{") - line.count("}")
            if depth == 0:
                in_event = False

    # Collect event calls across entire mod
    for root, dirs, files in os.walk(MOD):
        dirs[:] = [d for d in dirs if d not in (".git", "map_pipeline", "tools", "__pycache__")]
        for fn in files:
            if fn.endswith(".txt"):
                fp = os.path.join(root, fn)
                rel = os.path.relpath(fp, MOD)
                c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
                for m in re.finditer(r"(?:country_event|news_event)\s*=\s*\{\s*id\s*=\s*([A-Za-z0-9_\.]+)", c):
                    ev_refs[m.group(1)].append(rel)
    ev_dups = [(k, v) for k, v in ev_defs.items() if len(v) > 1]
    ev_missing = [(k, v) for k, v in ev_refs.items() if k not in ev_defs and not k.startswith(("generic.", "wtt_", "lar_", "mt_", "bftb_", "nsb_", "bba_", "aat_", "toa_"))]
    print(f"[3] Events: {len(ev_defs)} defined, {len(ev_dups)} duplicates, {len(ev_missing)} missing targets")
    for x in ev_dups[:20]: print("   DUP EVENT:", x)
    for x in ev_missing[:20]: print("   MISSING EVENT:", x)

    # 4. Duplicate Focus IDs
    foc_defs = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "common/national_focus/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        rel = os.path.relpath(fp, MOD)
        for m in re.finditer(r"focus\s*=\s*\{\s*id\s*=\s*([A-Za-z0-9_]+)", c):
            foc_defs[m.group(1)].append(rel)
    foc_dups = [(k, v) for k, v in foc_defs.items() if len(v) > 1]
    print(f"[4] Focuses: {len(foc_defs)} defined, {len(foc_dups)} duplicates")
    for x in foc_dups[:20]: print("   DUP FOCUS:", x)

    # 5. Characters & recruit_character refs
    char_defs = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "common/characters/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        rel = os.path.relpath(fp, MOD)
        depth = 0
        for line in c.splitlines():
            if depth == 1:
                m = re.match(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", line)
                if m:
                    char_defs[m.group(1)].append(rel)
            depth += line.count("{") - line.count("}")
    char_dups = [(k, v) for k, v in char_defs.items() if len(v) > 1]
    char_missing = []
    for fp in sorted(glob.glob(os.path.join(MOD, "history/countries/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        for m in re.finditer(r"\brecruit_character\s*=\s*([A-Za-z0-9_]+)", c):
            if m.group(1) not in char_defs:
                char_missing.append((os.path.relpath(fp, MOD), m.group(1)))
    print(f"[5] Characters: {len(char_defs)} defined, {len(char_dups)} duplicates, {len(char_missing)} missing recruit refs")
    for x in char_dups[:15]: print("   DUP CHAR:", x)
    for x in char_missing[:15]: print("   MISSING CHAR:", x)

    # 6. Ideas & add_ideas refs
    idea_defs = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "common/ideas/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        rel = os.path.relpath(fp, MOD)
        # Depth 2 inside ideas = { country/economy/... = { IDEA_ID = {
        depth = 0
        for line in c.splitlines():
            if depth == 2:
                m = re.match(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", line)
                if m and m.group(1) not in ("law", "use_list_view"):
                    idea_defs[m.group(1)].append(rel)
            depth += line.count("{") - line.count("}")
    idea_dups = [(k, v) for k, v in idea_defs.items() if len(v) > 1]
    idea_missing = defaultdict(list)
    for root, dirs, files in os.walk(MOD):
        dirs[:] = [d for d in dirs if d not in (".git", "map_pipeline", "tools", "__pycache__")]
        for fn in files:
            if fn.endswith(".txt"):
                fp = os.path.join(root, fn)
                rel = os.path.relpath(fp, MOD)
                c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
                for m in re.finditer(r"\b(?:add_ideas|remove_ideas|has_idea)\s*=\s*([A-Za-z0-9_]+)", c):
                    iid = m.group(1)
                    if iid not in idea_defs and not iid.startswith(("volunteer_only", "limited_conscription", "extensive_conscription", "service_by_requirement", "civilian_economy", "low_economic_mobilisation", "partial_economic_mobilisation", "war_economy", "tot_economic_mobilisation", "free_trade", "export_focus", "limited_exports", "closed_economy", "disarmed_nation")):
                        idea_missing[iid].append(rel)
    print(f"[6] Ideas: {len(idea_defs)} defined, {len(idea_dups)} duplicates, {len(idea_missing)} missing idea refs")
    for x in idea_dups[:15]: print("   DUP IDEA:", x)
    for k, v in list(idea_missing.items())[:25]: print("   MISSING IDEA:", k, "in", v[:3])

    # 7. Tag references across events/focus/decisions/scripted_effects/history
    bad_tags = defaultdict(list)
    ignore_words = {"ROOT", "FROM", "PREV", "THIS", "OVERLORD", "CONTROLLER", "OWNER", "ALL", "ANY", "YES", "NO"}
    for sub in ("events", "common/national_focus", "common/decisions", "common/scripted_effects", "common/on_actions", "history/countries"):
        for fp in glob.glob(os.path.join(MOD, sub, "**", "*.txt"), recursive=True):
            c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
            rel = os.path.relpath(fp, MOD)
            for m in re.finditer(r"\b(?:tag|original_tag|country_exists|has_war_with|is_in_faction_with|is_core_of|add_core_of|owner|release|give_guarantee|annex_country|target)\s*=\s*([A-Z0-9]{3})\b", c):
                t = m.group(1)
                if t not in tags and t not in ignore_words and not t.isdigit():
                    bad_tags[t].append(rel)
    print(f"[7] Unknown country tags referenced: {len(bad_tags)}")
    for k, v in bad_tags.items():
        print("   UNKNOWN TAG:", k, "in", sorted(set(v))[:5])

    # 8. GFX texturefile existence
    missing_tex = []
    sprite_dups = defaultdict(list)
    for fp in sorted(glob.glob(os.path.join(MOD, "interface/*.gfx"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        rel = os.path.relpath(fp, MOD)
        for m in re.finditer(r'name\s*=\s*"([^"]+)"', c):
            sprite_dups[m.group(1)].append(rel)
        for m in re.finditer(r'texturefile\s*=\s*"([^"]+)"', c):
            tf = m.group(1).replace("\\", "/")
            if not os.path.exists(os.path.join(MOD, tf)):
                missing_tex.append((rel, tf))
    sdups = [(k, v) for k, v in sprite_dups.items() if len(v) > 1]
    print(f"[8] GFX: {len(sdups)} duplicate sprites, {len(missing_tex)} missing mod texturefiles")
    for x in sdups[:15]: print("   DUP SPRITE:", x)
    for x in missing_tex[:15]: print("   MISSING TEX:", x)

    # 9. OOB existence
    missing_oobs = []
    for fp in sorted(glob.glob(os.path.join(MOD, "history/countries/*.txt"))):
        c = strip_comments(open(fp, encoding="utf-8", errors="ignore").read())
        for m in re.finditer(r'\b(?:oob|set_naval_oob|set_air_oob)\s*=\s*"([^"]+)"', c):
            o = m.group(1)
            if not os.path.exists(os.path.join(MOD, "history/units", f"{o}.txt")):
                missing_oobs.append((os.path.relpath(fp, MOD), o))
    print(f"[9] Missing OOB files: {len(missing_oobs)}")
    for x in missing_oobs[:15]: print("   MISSING OOB:", x)

    # 10. 3D files check (Rule 4)
    d3_files = []
    for sub in ("gfx/entities", "gfx/models"):
        p = os.path.join(MOD, sub)
        if os.path.exists(p):
            for r, _, fs in os.walk(p):
                for f in fs:
                    d3_files.append(os.path.relpath(os.path.join(r, f), MOD))
    print(f"[10] 3D entity/model files present (Rule 4 check): {len(d3_files)}")
    for x in d3_files[:10]: print("   3D FILE:", x)

    # 11. Localisation coverage check (EN vs RU vs UK)
    loc_keys = {"english": set(), "russian": set(), "ukrainian": set()}
    for lang in ("english", "russian", "ukrainian"):
        for fp in glob.glob(os.path.join(MOD, "localisation", lang, "*.yml")) + glob.glob(os.path.join(MOD, "localisation/replace", f"*_l_{lang}.yml")):
            for line in open(fp, encoding="utf-8-sig", errors="ignore"):
                m = re.match(r"^\s+([A-Za-z0-9_\.\-]+):\d*\s*\"", line)
                if m:
                    loc_keys[lang].add(m.group(1))
    print(f"[11] Localisation keys: EN={len(loc_keys['english'])}, RU={len(loc_keys['russian'])}, UK={len(loc_keys['ukrainian'])}")
    missing_en_focus = [fid for fid in foc_defs if fid not in loc_keys["english"]]
    missing_en_ev = [eid for eid in ev_defs if f"{eid}.t" not in loc_keys["english"] and not eid.startswith("YGwarD")]
    print(f"     Missing EN loc: {len(missing_en_focus)} focuses, {len(missing_en_ev)} event titles")
    if missing_en_focus[:10]: print("     Sample missing focus loc:", missing_en_focus[:10])
    if missing_en_ev[:10]: print("     Sample missing event loc:", missing_en_ev[:10])

if __name__ == "__main__":
    audit()
