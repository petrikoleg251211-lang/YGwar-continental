#!/usr/bin/env python3
"""YGwar v26 stage 2 - tag HUN.  Run AFTER tools/build_hungary.py (needs tools/hungary_meta.json).
Creates: tag + colour, countries/HUN, history/countries/HUN, history/units/HUN_OOB (switched off in the country file, like ALB),
leader, AI, unit names, MIO tag lists, core effects for states 133-152, flags (gfx/flags, medium, small), focus tree HUN_focus_tree, localisation en/ru."""
import os, sys, re, json
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
meta = json.load(open(os.path.join(HERE, 'hungary_meta.json'), encoding='utf-8'))


def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8', errors='ignore').read()


def wr(rel, t, mode='w'):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, mode, encoding='utf-8', newline='\n') as f: f.write(t)


STATES = list(range(133, 153)); CAP = 133
# ---------------------------------------------------------------- tag, colour, country, history
if 'HUN =' not in rd('common/country_tags/YGwar_tags.txt'):
    wr('common/country_tags/YGwar_tags.txt', rd('common/country_tags/YGwar_tags.txt').rstrip('\n') + '\nHUN = "countries/HUN - Hungary.txt"\n')
    wr('common/countries/colors.txt', rd('common/countries/colors.txt').rstrip('\n') + '\n\nHUN = {\n    color = rgb { 60 150 70 }\n    color_ui = rgb { 60 150 70 }\n}\n')
wr('common/countries/HUN - Hungary.txt', 'graphical_culture = eastern_european_gfx\ngraphical_culture_2d = eastern_european_2d\ncolor = rgb { 60 150 70 }\ncolor_ui = rgb { 60 150 70 }\n')
wr('history/countries/HUN - Hungary.txt', f'''capital = {CAP}
set_research_slots = 3
set_stability = 0.55
set_war_support = 0.30
set_politics = {{
    ruling_party = democratic
    last_election = "1990.4.8"
    election_frequency = 48
    elections_allowed = yes
}}
set_popularities = {{
    democratic = 55
    neutrality = 20
    communism = 15
    fascism = 10
}}
add_ideas = {{
    partial_mobilization
    export_focus
    extensive_conscription
}}
set_technology = {{
    infantry_weapons = 1
    infantry_weapons1 = 1
    tech_support = 1
    tech_engineers = 1
    tech_recon = 1
    gw_artillery = 1
}}
recruit_character = HUN_YGwar_leader

add_manpower = 90000

# oob = "HUN_OOB"   # switched off until the ALB divisions are tested (v24 crash on the hourly tick). Remove the # to test.
''')
div = ['# HUN_OOB - one infantry division per county, in its main province', '', 'division_template = {', '\tname = "Піхотна дивізія"', '\tregiments = {']
for x_ in range(2):
    for y_ in range(3): div.append(f'\t\tinfantry = {{ x = {x_} y = {y_} }}')
div += ['\t}', '\tsupport = {', '\t\tengineer = { x = 0 y = 0 }', '\t}', '}', '', 'units = {']
for n, ci in enumerate(range(20), 1):
    div += ['\tdivision = {', f'\t\tname = "{n}-ша піхотна дивізія"', f'\t\tlocation = {meta["seat_province"][str(ci)]}', '\t\tdivision_template = "Піхотна дивізія"',
            '\t\tstart_experience_factor = 0.2', '\t\tstart_equipment_factor = 1.0', '\t}']
div.append('}')
wr('history/units/HUN_OOB.txt', '\n'.join(div) + '\n')
lead = rd('common/characters/YGwar_leaders.txt').rstrip()
if 'HUN_YGwar_leader' not in lead:
    lead = lead[:-1].rstrip() + '\n    HUN_YGwar_leader = {\n        name = HUN_YGwar_leader\n        country_leader = {\n            ideology = liberalism\n            expire = "2100.1.1"\n            id = -1\n        }\n    }\n}\n'
    wr('common/characters/YGwar_leaders.txt', lead)
    wr('common/ai_strategy/YGwar_ai.txt', rd('common/ai_strategy/YGwar_ai.txt').rstrip('\n') + '\nYGwar_ai_HUN = {\n\tenable = { tag = HUN }\n\tabort = { always = no }\n\tai_strategy = { type = befriend id = "SVN" value = 60 }\n\tai_strategy = { type = befriend id = "CRO" value = 60 }\n\tai_strategy = { type = befriend id = "VOJ" value = 30 }\n}\n')
    wr('common/units/names/YGwar_unit_names.txt', rd('common/units/names/YGwar_unit_names.txt').rstrip('\n') + '\n\nHUN = {\n\tair_wing_names_template = YGWAR_AIR_WING_NAME\n\tfleet_names_template = YGWAR_FLEET_NAME\n\ttask_force_names_template = YGWAR_TASK_FORCE_NAME\n}\n')
    fn = 'common/military_industrial_organization/organizations/00_generic_organization.txt'
    mio, n = re.subn(r'(?m)^([ \t]*)tag = ALB[ \t]*$', lambda m: m.group(0) + '\n' + m.group(1) + 'tag = HUN', rd(fn)); wr(fn, mio); print('MIO tag lists extended:', n)
    fn = 'common/scripted_effects/YGwar_core_effects.txt'; t = rd(fn)
    add = ''.join('\t%d = { add_core_of = HUN }\n' % s for s in STATES)
    t2 = t.replace('\t132 = { add_core_of = ALB }\n', '\t132 = { add_core_of = ALB }\n' + add); assert t2 != t; wr(fn, t2)
# ---------------------------------------------------------------- flags (Republic of Hungary 1990: red-white-green)
for sub, (w, h) in (('', (82, 52)), ('medium', (41, 26)), ('small', (10, 7))):
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    for i, c in enumerate(((206, 17, 38), (255, 255, 255), (67, 111, 77))):
        d.rectangle([0, round(h * i / 3), w, round(h * (i + 1) / 3) - 1], fill=c + (255,))
    for suf in ('', '_communism', '_democratic', '_fascism'):
        p = os.path.join(ROOT, 'gfx/flags', sub, 'HUN%s.tga' % suf); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, format='TGA')
# ---------------------------------------------------------------- focus tree
F = [  # id, x, y, cost, prerequisites (AND), reward lines, en, en_desc, ru, ru_desc
 ('roundtable_legacy', 0, 0, 2, [], ['add_stability = 0.05', 'add_political_power = 50'], 'The Roundtable Legacy', 'The 1989 talks wrote the rules. Now somebody has to follow them.',
  'Наследие круглого стола', 'Переговоры 1989 года написали правила. Теперь кто-то должен им следовать.'),
 ('spring_elections', -3, 1, 3, ['roundtable_legacy'], ['add_popularity = { ideology = democratic popularity = 0.05 }', 'add_political_power = 75'], 'The Spring Elections',
  'The first free vote in forty-three years.', 'Весенние выборы', 'Первое свободное голосование за сорок три года.'),
 ('visegrad', 0, 1, 3, ['roundtable_legacy'], ['add_political_power = 60', 'add_stability = 0.03'], 'The Visegrád Meetings',
  'Three capitals discover they want the same thing: a seat at the western table.', 'Вышеградские встречи', 'Три столицы выясняют, что хотят одного: места за западным столом.'),
 ('leave_pact', 3, 1, 3, ['roundtable_legacy'], ['add_war_support = -0.03', 'add_political_power = 50'], 'Leave the Pact',
  'The Warsaw Pact is a habit, and habits can be broken with enough paperwork.', 'Выход из Варшавского договора', 'Варшавский договор — привычка, а привычки можно бросить при достаточном количестве бумаг.'),
 ('national_bank', -4, 2, 3, ['spring_elections'], ['add_stability = 0.05', 'add_political_power = 40'], 'A Real National Bank',
  'A two-tier banking system and a currency people actually want to hold.', 'Настоящий национальный банк', 'Двухуровневая банковская система и валюта, которую люди действительно хотят хранить.'),
 ('privatisation', -2, 2, 3, ['spring_elections'], ['133 = { add_building_construction = { type = industrial_complex level = 1 instant_build = yes } }', 'add_political_power = 30'],
  'The Privatisation Agency', 'State factories get owners. Some of them even know what the factories make.', 'Агентство приватизации', 'У государственных заводов появляются владельцы. Некоторые даже знают, что эти заводы выпускают.'),
 ('hungarians_abroad', -1, 2, 2, ['visegrad'], ['add_political_power = 40', 'add_stability = 0.02'], 'Hungarians Beyond the Border',
  'A prime minister who feels himself the prime minister of fifteen million. Neighbours notice.', 'Венгры за границей', 'Премьер-министр, считающий себя премьером пятнадцати миллионов. Соседи это замечают.'),
 ('southern_border', 1, 2, 3, ['visegrad'], ['add_manpower = 20000', 'add_political_power = 30'], 'Secure the Southern Border',
  'War is on the other side of the Drava, and the refugees are on this one.', 'Защитить южную границу', 'Война идёт по ту сторону Дравы, а беженцы — по эту.'),
 ('soviet_troops_home', 3, 2, 3, ['leave_pact'], ['add_stability = 0.04', 'add_manpower = 15000'], 'Soviet Troops Go Home',
  'Four decades of garrisons are packed onto trains.', 'Советские войска уходят домой', 'Четыре десятилетия гарнизонов грузятся в эшелоны.'),
 ('motorway', -2, 3, 3, ['privatisation'], ['134 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } }', '138 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } }'],
  'The Motorway Programme', 'The road from Vienna to Budapest finally has the lanes it was promised.', 'Программа автомагистралей', 'У дороги от Вены до Будапешта наконец появляются обещанные полосы.'),
 ('hdf_reform', 3, 3, 3, ['soviet_troops_home'], ['army_experience = 10', 'add_war_support = 0.03'], 'Reform the Defence Forces',
  'A conscript army built for an eastern war learns to think about a western one.', 'Реформа сил обороны', 'Призывная армия, созданная для войны на востоке, учится думать о войне на западе.'),
 ('euro_atlantic', 0, 4, 4, ['hdf_reform', 'national_bank'], ['add_political_power = 100', 'add_stability = 0.05'], 'Knock on the Western Door',
  'Strasbourg first, Brussels next, and Brussels does not rush.', 'Стук в западную дверь', 'Сначала Страсбург, потом Брюссель, а Брюссель не торопится.'),
]
ICON = ['GFX_goal_generic_national_unity', 'GFX_goal_generic_political_pressure', 'GFX_goal_generic_construct_civilian', 'GFX_goal_generic_construct_military', 'GFX_goal_generic_major_war']
ICON_OF = {'roundtable_legacy': 0, 'spring_elections': 1, 'visegrad': 1, 'leave_pact': 4, 'national_bank': 0, 'privatisation': 2, 'hungarians_abroad': 1, 'southern_border': 3,
           'soviet_troops_home': 3, 'motorway': 2, 'hdf_reform': 3, 'euro_atlantic': 0}
ft = ['# YGwar - HUN focus tree (generated by tools/build_hungary_country.py).', 'focus_tree = {', '\tid = HUN_focus_tree', '\tcountry = {', '\t\tfactor = 0', '\t\tmodifier = { add = 100 tag = HUN }', '\t}', '']
for fid, x, y, cost, pre, rew, *_ in F:
    ft += ['\tfocus = {', f'\t\tid = HUN_{fid}', f'\t\ticon = {ICON[ICON_OF[fid]]}', f'\t\tx = {x}', f'\t\ty = {y}', f'\t\tcost = {cost}']
    for p in pre: ft.append(f'\t\tprerequisite = {{ focus = HUN_{p} }}')
    ft += ['\t\tai_will_do = { factor = 10 }', '\t\tcompletion_reward = {'] + ['\t\t\t' + r for r in rew] + ['\t\t}', '\t}', '']
ft.append('}')
wr('common/national_focus/YGwar_HUN_focus.txt', '\n'.join(ft) + '\n')
# ---------------------------------------------------------------- localisation
BOM = '\ufeff'
en = [BOM + 'l_english:', ' HUN_YGwar_leader:0 "Miklós Németh"', ' STRATEGIC_REGION_HUNGARY:0 "Hungary"']
ru = [BOM + 'l_russian:', ' HUN_YGwar_leader:0 "Миклош Немет"', ' STRATEGIC_REGION_HUNGARY:0 "Венгрия"']
for fid, *_r in F:
    en += [f' HUN_{fid}:0 "{_r[0]}"', f' HUN_{fid}_desc:0 "{_r[1]}"']; ru += [f' HUN_{fid}:0 "{_r[2]}"', f' HUN_{fid}_desc:0 "{_r[3]}"']
wr('localisation/english/YGwar_hungary_l_english.yml', '\n'.join(en) + '\n'); wr('localisation/russian/YGwar_hungary_l_russian.yml', '\n'.join(ru) + '\n')
# state + VP names; the data table lives in build_hungary.py
src = open(os.path.join(HERE, 'build_hungary.py'), encoding='utf-8').read(); i0 = src.index('COUNTY = ['); i1 = src.index(']\nHUN_CAPITAL_STATE')
COUNTY = eval(src[i0 + len('COUNTY = '):i1 + 1])
sen = [BOM + 'l_english:']; sru = [BOM + 'l_russian:']
for sid, e_, r_, *_x in COUNTY: sen.append(f' STATE_{sid}:0 "{e_}"'); sru.append(f' STATE_{sid}:0 "{r_}"')
for pid, (e_, r_) in sorted(((int(k), v) for k, v in meta['vp_loc'].items())): sen.append(f' VICTORY_POINTS_{pid}:0 "{e_}"'); sru.append(f' VICTORY_POINTS_{pid}:0 "{r_}"')
wr('localisation/replace/YGwar_hungary_names_l_english.yml', '\n'.join(sen) + '\n'); wr('localisation/replace/YGwar_hungary_names_l_russian.yml', '\n'.join(sru) + '\n')
print('Hungary country files written')
