#!/usr/bin/env python3
"""
Step 44: 1990s Ideologies & Sub-Ideologies Overhaul.
- Creates `common/ideologies/00_ideologies.txt` retaining all 4 core HoI4 ideology groups
  (democratic, communism, fascism, neutrality) + all vanilla sub-ideology types for 100% compatibility,
  while adding 18 authentic 1990s sub-ideologies (Yugoslav Non-Alignment, Perestroika Reformism,
  Hardline GKChP Marxism, Liberal/Social/Christian/National Democracy, Ethnonationalism,
  Baathist Militarism, Militant Islamism, Gulf Monarchy, Islamic Republic, Arab Jamahiriya,
  Authoritarian Presidentialism, Military Junta, Post-Soviet Transitional, etc.).
- Updates key 1990s leaders in `common/characters/` to their authentic sub-ideologies (strictly within
  each leader's existing parent ideology group so ruling parties never desync).
- Writes full trilingual (EN / RU / UK) localisation for all new sub-ideologies and modern 1990s
  group labels in `localisation/replace/`.
Idempotent: safe to re-run.
"""
import glob
import os
import re

MOD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IDEOLOGIES_TXT = """ideologies = {

	democratic = {
		types = {
			conservatism = {}
			liberalism = {}
			socialism = {}
			populism = {}
			# YGwar 1990s Sub-Ideologies
			liberal_democracy = {}
			social_democracy = {}
			christian_democracy = {}
			national_democracy = {}
			market_reformism = {}
		}

		dynamic_faction_names = {
			"FACTION_NAME_DEMOCRATIC_1"
			"FACTION_NAME_DEMOCRATIC_2"
			"FACTION_NAME_DEMOCRATIC_3"
			"FACTION_NAME_DEMOCRATIC_4"
			"FACTION_NAME_DEMOCRATIC_5"
			"FACTION_NAME_DEMOCRATIC_6"
		}

		color = { 0 70 190 }

		rules = {
			can_create_collaboration_government = no
			can_declare_war_on_same_ideology = no
			can_force_government = yes
			can_send_volunteers = yes
			can_puppet = no
			can_lower_tension = yes
			can_only_justify_war_on_threat_country = yes
			can_guarantee_other_ideologies = yes
		}

		can_host_government_in_exile = yes

		war_impact_on_world_tension = 0.25
		faction_impact_on_world_tension = 0.1

		modifiers = {
			generate_wargoal_tension = 0.75
			join_faction_tension = 0.50
			lend_lease_tension = 0.25
			send_volunteers_tension = 0.25
			guarantee_tension = 0.20
			civilian_intel_to_others = 20.0
			army_intel_to_others = 5.0
			navy_intel_to_others = 20.0
			airforce_intel_to_others = 5
		}

		faction_modifiers = {
			faction_trade_opinion_factor = 0.50
		}
		ai_democratic = yes
		ai_ideology_wanted_units_factor = 1.0
	}

	communism = {
		types = {
			marxism = {}
			leninism = {}
			stalinism = {}
			anti_revisionism = {}
			anarchist_communism = {}
			# YGwar 1990s Sub-Ideologies
			perestroika_reformism = {}
			hardline_marxism = {}
			yugoslav_self_management = {}
			democratic_socialism_90s = {}
		}

		dynamic_faction_names = {
			"FACTION_NAME_COMMUNIST_1"
			"FACTION_NAME_COMMUNIST_2"
			"FACTION_NAME_COMMUNIST_3"
			"FACTION_NAME_COMMUNIST_4"
			"FACTION_NAME_COMMUNIST_5"
		}

		color = { 195 25 25 }

		war_impact_on_world_tension = 0.65
		faction_impact_on_world_tension = 0.45

		ai_communist = yes
		ai_ideology_wanted_units_factor = 1.15

		rules = {
			can_force_government = yes
			can_send_volunteers = yes
			can_puppet = yes
		}

		can_collaborate = yes

		modifiers = {
			puppet_cost_factor = -0.25
			civilian_intel_to_others = 10.0
			army_intel_to_others = 7.5
			navy_intel_to_others = 12.5
			airforce_intel_to_others = 7.5
		}

		faction_modifiers = {}
	}

	fascism = {
		types = {
			nazism = {}
			gen_nazism = {}
			fascism_ideology = {}
			falangism = {}
			rexism = {}
			# YGwar 1990s Sub-Ideologies
			ethnonationalism = {}
			ultranationalist_populism = {}
			baathist_militarism = {}
			militant_islamism = {}
		}

		dynamic_faction_names = {
			"FACTION_NAME_FASCIST_1"
			"FACTION_NAME_FASCIST_2"
			"FACTION_NAME_FASCIST_3"
			"FACTION_NAME_FASCIST_4"
			"FACTION_NAME_FASCIST_5"
		}

		color = { 165 82 20 }

		war_impact_on_world_tension = 0.85
		faction_impact_on_world_tension = 0.65

		rules = {
			can_force_government = yes
			can_send_volunteers = yes
			can_puppet = yes
		}

		can_collaborate = yes

		modifiers = {
			justify_war_goal_when_in_major_war_time = -0.70
			civilian_intel_to_others = 15.0
			army_intel_to_others = 10.0
			navy_intel_to_others = 10.0
			airforce_intel_to_others = 10.0
		}

		ai_fascist = yes
		ai_ideology_wanted_units_factor = 1.25
	}

	neutrality = {
		types = {
			despotism = {}
			oligarchism = {}
			anarchism = {}
			moderatism = {}
			centrism = {}
			# YGwar 1990s Sub-Ideologies
			yugoslav_non_aligned = {}
			gulf_monarchy = {}
			islamic_republic = {}
			arab_jamahiriya = {}
			authoritarian_presidentialism = {}
			military_junta = {}
			post_soviet_transitional = {}
		}

		dynamic_faction_names = {
			"FACTION_NAME_NONALIGNED_1"
			"FACTION_NAME_NONALIGNED_2"
			"FACTION_NAME_NONALIGNED_3"
			"FACTION_NAME_NONALIGNED_4"
			"FACTION_NAME_NONALIGNED_5"
		}

		color = { 124 124 124 }

		war_impact_on_world_tension = 0.35
		faction_impact_on_world_tension = 0.15

		rules = {
			can_force_government = yes
			can_puppet = yes
			can_send_volunteers = yes
		}

		modifiers = {
			generate_wargoal_tension = 0.40
			join_faction_tension = 0.35
			lend_lease_tension = 0.25
			send_volunteers_tension = 0.25
			guarantee_tension = 0.25
			drift_defence_factor = -0.20
			civilian_intel_to_others = 20.0
			army_intel_to_others = 10.0
			navy_intel_to_others = 20.0
			airforce_intel_to_others = 10.0
		}

		faction_modifiers = {}
		ai_neutral = yes
		ai_ideology_wanted_units_factor = 1.0
	}
}
"""

# Character ID -> new 1990s sub-ideology (STRICTLY preserving parent ideology group!)
LEADER_SUBIDEOLOGIES = {
    # Neutrality group leaders
    "YUG_YGwar_leader":             "yugoslav_non_aligned",
    "SER_YGwar_leader":             "authoritarian_presidentialism",
    "BOS_YGwar_leader":             "post_soviet_transitional",
    "MNT_YGwar_leader":             "authoritarian_presidentialism",
    "MAC_YGwar_leader":             "post_soviet_transitional",
    "VOJ_YGwar_leader":             "authoritarian_presidentialism",
    "PER_akbar_hashemi_rafsanjani": "islamic_republic",
    "SAU_king_fahd":                "gulf_monarchy",
    "EGY_hosni_mubarak":            "authoritarian_presidentialism",
    "SYR_hafez_al_assad":           "authoritarian_presidentialism",
    "LBA_muammar_gaddafi":          "arab_jamahiriya",
    "BLR_stanislav_shushkevich":    "post_soviet_transitional",
    "POL_wojciech_jaruzelski":      "military_junta",
    "CHE_leader_1991":              "authoritarian_presidentialism",

    # Communism group leaders
    "SOV_mikhail_gorbachev":        "perestroika_reformism",
    "DDR_hans_modrow":              "democratic_socialism_90s",

    # Democratic group leaders
    "GER_helmut_kohl":              "christian_democracy",
    "ITA_giulio_andreotti":         "christian_democracy",
    "ENG_margaret_thatcher":        "market_reformism",
    "FRA_francois_mitterrand":      "social_democracy",
    "ROM_ion_iliescu":              "social_democracy",
    "CZE_vaclav_havel":             "liberal_democracy",
    "RUS_boris_yeltsin":            "market_reformism",
    "SOV_boris_yeltsin":            "market_reformism",
    "UKR_leonid_kravchuk":          "national_democracy",
    "CRO_YGwar_leader":             "national_democracy",
    "SVN_YGwar_leader":             "liberal_democracy",
    "KOS_YGwar_leader":             "national_democracy",
    "TUR_turgut_ozal":              "market_reformism",
    "GRE_konstantinos_mitsotakis":  "liberal_democracy",
    "ISR_yitzhak_shamir":           "national_democracy",

    # Fascism (Nationalism & Extremism) group leaders
    "IRQ_saddam_hussein":           "baathist_militarism",
}

LOC_ENTRIES = {
    # Modernized 1990s ideology group names (in localisation/replace)
    "democratic": ("Democracy", "Демократия", "Демократія"),
    "democratic_noun": ("Democracy", "Демократия", "Демократія"),
    "communism": ("Socialism & Communism", "Социализм и коммунизм", "Соціалізм і комунізм"),
    "communism_noun": ("Socialism", "Социализм", "Соціалізм"),
    "fascism": ("Nationalism & Extremism", "Национализм и радикализм", "Націоналізм та радикалізм"),
    "fascism_noun": ("Nationalism", "Национализм", "Націоналізм"),
    "neutrality": ("Authoritarian & Non-Aligned", "Авторитаризм и внеблоковость", "Авторитаризм і позаблоковість"),
    "neutrality_noun": ("Non-Aligned", "Внеблоковость", "Позаблоковість"),

    # 1990s Sub-ideologies + descriptions
    "liberal_democracy": ("Liberal Democracy", "Либеральная демократия", "Ліберальна демократія"),
    "liberal_democracy_desc": ("Multi-party parliamentary republic grounded in rule of law, civil rights, and European integration.", "Многопартийная парламентская республика, основанная на верховенстве права и европейской интеграции.", "Багатопартійна парламентська республіка, заснована на верховенстві права, громадянських свободах та євроінтеграції."),
    "social_democracy": ("Social Democracy", "Социал-демократия", "Соціал-демократія"),
    "social_democracy_desc": ("Mixed-economy welfare state combining democratic governance with strong social protections.", "Социальное государство со смешанной экономикой и демократическим управлением.", "Соціальна держава зі змішаною економікою, демократичним устроєм і сильним соціальним захистом."),
    "christian_democracy": ("Christian Democracy", "Христианская демократия", "Християнська демократія"),
    "christian_democracy_desc": ("Center-right European social market model advocating unity, stability, and institutional consensus.", "Правоцентристская европейская модель социальной рыночной экономики.", "Правоцентристська європейська модель соціальної ринкової економіки та інституційної стабільності."),
    "national_democracy": ("National Democracy", "Национал-демократия", "Націонал-демократія"),
    "national_democracy_desc": ("Sovereignty-focused democratic movement defending national statehood and independence in the 1990s.", "Демократическое движение, отстаивающее национальный суверенитет и независимость в 1990-е годы.", "Демократичний рух, що обстоює національний суверенітет, державність і незалежність у 1990-ті роки."),
    "market_reformism": ("Market Reformism", "Рыночный реформизм", "Ринковий реформізм"),
    "market_reformism_desc": ("Free-market liberalization, privatization, and rapid transition toward global capitalism.", "Рыночная либерализация, приватизация и ускоренный переход к глобальному капитализму.", "Ринкова лібералізація, приватизація та прискорена інтеграція у світову економіку."),

    "perestroika_reformism": ("Perestroika Reformism", "Реформизм Перестройки", "Реформізм Перебудови"),
    "perestroika_reformism_desc": ("Attempts to preserve the socialist federation through glasnost, partial market reforms, and a renewed union treaty.", "Попытка сохранить социалистическую федерацию через гласность, реформы и новый союзный договор.", "Спроба зберегти соціалістичну федерацію через гласність, часткові реформи та новий союзний договір."),
    "hardline_marxism": ("Orthodox Marxism (GKChP)", "Ортодоксальный марксизм (ГКЧП)", "Ортодоксальний марксизм (ГКЧП)"),
    "hardline_marxism_desc": ("Hardline state-socialist preservationism relying on central planning and security organs to hold the bloc together.", "Жёсткий государственный социализм, опирающийся на плановую экономику и силовые органы.", "Жорсткий державний соціалізм, що спирається на планову економіку та силовий апарат для збереження блоку."),
    "yugoslav_self_management": ("Yugoslav Self-Management", "Югославское самоуправление", "Югославське самоврядування"),
    "yugoslav_self_management_desc": ("Titoist market-socialist federal system balancing workers' councils with multi-republic autonomy.", "Титоистская модель рыночного социализма и рабочего самоуправления.", "Тітоїстська модель ринкового соціалізму та робітничого самоврядування між республіками."),
    "democratic_socialism_90s": ("Reformed Democratic Socialism", "Реформированный социализм", "Реформований демократичний соціалізм"),
    "democratic_socialism_90s_desc": ("Post-Cold War left-wing parties transitioning from single-party rule to parliamentary socialism.", "Посткоммунистические левые партии, переходящие к парламентскому социализму.", "Посткомуністичні ліві сили, що переходять до парламентського соціалізму."),

    "ethnonationalism": ("Ethnonationalism", "Этнонационализм", "Етнонаціоналізм"),
    "ethnonationalism_desc": ("Militant irredentist nationalism prioritizing ethnic territorial unity by force of arms.", "Воинствующий ирредентистский национализм, стремящийся перекроить границы силой.", "Войовничий іредентистський націоналізм, що ставить за мету об'єднання етнічних територій силою зброї."),
    "ultranationalist_populism": ("Ultranationalist Populism", "Ультранационализм", "Ультранаціоналізм"),
    "ultranationalist_populism_desc": ("Radical revanchist populism rejecting post-Cold War borders and international institutions.", "Радикальный реваншистский популизм, отвергающий границы конца Холодной войны.", "Радикальний реваншистський популізм, що заперечує кордони кінця Холодної війни."),
    "baathist_militarism": ("Ba'athist Militarism", "Баасистский милитаризм", "Баасистський мілітаризм"),
    "baathist_militarism_desc": ("Authoritarian pan-Arab nationalist regime backed by a massive party-state security apparatus and Republican Guard.", "Авторитарный панарабский режим, опирающийся на партию Баас и Республиканскую гвардию.", "Авторитарний панарабський режим, що спирається на партію Баас та Республіканську гвардію."),
    "militant_islamism": ("Militant Islamism", "Радикальный исламизм", "Радикальний ісламізм"),
    "militant_islamism_desc": ("Armed fundamentalist movement seeking revolutionary religious rule.", "Вооружённое фундаменталистское движение, стремящееся к теократии.", "Збройний фундаменталістський рух, що прагне встановлення радикального релігійного правління."),

    "yugoslav_non_aligned": ("Yugoslav Non-Aligned Federalism", "Югославский федерализм", "Югославський позаблоковий федералізм"),
    "yugoslav_non_aligned_desc": ("Collective presidency and federal executive balancing six republics outside NATO and the Warsaw Pact.", "Коллективный президиум СФРЮ, балансирующий между шестью республиками вне блоков.", "Колективна президія СФРЮ, що балансує між шістьма республіками поза НАТО та Варшавським договором."),
    "gulf_monarchy": ("Gulf Absolute Monarchy", "Монархия Персидского залива", "Монархія Перської затоки"),
    "gulf_monarchy_desc": ("Oil-rich dynastic monarchy combining traditional royal rule with modern strategic defense partnerships.", "Нефтяная династическая монархия с сильными международными связями.", "Нафтова династична монархія, що поєднує традиційну владу із сучасними оборонними союзами."),
    "islamic_republic": ("Islamic Republic", "Исламская республика", "Ісламська республіка"),
    "islamic_republic_desc": ("Theocratic-republican constitutional system blending clerical guardianship with elected institutions.", "Теократическая республиканская система с верховенством духовенства.", "Теократично-республіканська система, що поєднує верховний нагляд духовенства з виборними інститутами."),
    "arab_jamahiriya": ("Arab Jamahiriya", "Арабская Джамахирия", "Арабська Джамахірія"),
    "arab_jamahiriya_desc": ("Revolutionary Third International Theory state ruled through popular committees and personal charisma.", "Революционное государство Третьей мировой теории под руководством лидера революции.", "Революційна держава Третьої світової теорії під керівництвом лідера революції."),
    "authoritarian_presidentialism": ("Authoritarian Presidentialism", "Авторитарный президентализм", "Авторитарний президенталізм"),
    "authoritarian_presidentialism_desc": ("Strongman executive rule leveraging state media, security forces, and managed elections.", "Сильная президентская вертикаль с опорой на силовиков и управляемые выборы.", "Сильна президентська вертикаль із опорою на силові структури та контрольовані вибори."),
    "military_junta": ("Military Transitional Council", "Военный переходный совет", "Військова перехідна рада"),
    "military_junta_desc": ("Armed forces leadership overseeing national emergency or controlled political transition.", "Руководство вооружённых сил, контролирующее чрезвычайное положение или транзит власти.", "Командування збройних сил, що контролює надзвичайний стан або транзит влади."),
    "post_soviet_transitional": ("Transitional Republic", "Переходная республика", "Перехідна республіка"),
    "post_soviet_transitional_desc": ("Newly sovereign 1990s republic navigating institutional collapse, privatization, and ethnic politics.", "Новая суверенная республика 1990-х в период институционального транзита.", "Нова суверенна республіка 1990-х у період розбудови державних інститутів та економічного транзиту."),
}


def write_ideologies():
    out_dir = os.path.join(MOD_DIR, "common", "ideologies")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "00_ideologies.txt"), "w", encoding="utf-8") as f:
        f.write(IDEOLOGIES_TXT)


def update_leader_subideologies():
    updated = 0
    for fp in sorted(glob.glob(os.path.join(MOD_DIR, "common", "characters", "*.txt"))):
        txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
        orig = txt
        for cid, new_sub in LEADER_SUBIDEOLOGIES.items():
            # Match character block and replace its country_leader ideology = ...
            pat = re.compile(rf"(\b{re.escape(cid)}\s*=\s*\{{.*?country_leader\s*=\s*\{{[^}}]*?\bideology\s*=\s*)(\w+)", re.S)
            m = pat.search(txt)
            if m and m.group(2) != new_sub:
                txt = txt[:m.start(2)] + new_sub + txt[m.end(2):]
                updated += 1
        if txt != orig:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(txt)
    return updated


def write_localisation():
    rep_dir = os.path.join(MOD_DIR, "localisation", "replace")
    os.makedirs(rep_dir, exist_ok=True)
    for idx, lang in enumerate(["english", "russian", "ukrainian"]):
        fp = os.path.join(rep_dir, f"YGwar_ideologies_1990s_l_{lang}.yml")
        lines = [f"l_{lang}:\n"]
        for k, vals in LOC_ENTRIES.items():
            lines.append(f' {k}:0 "{vals[idx]}"\n')
        with open(fp, "w", encoding="utf-8-sig") as f:
            f.writelines(lines)


def main():
    write_ideologies()
    u = update_leader_subideologies()
    write_localisation()
    print(f"Created common/ideologies/00_ideologies.txt (18 new 1990s sub-ideologies), updated {u} key leaders, wrote EN/RU/UK loc.")


if __name__ == "__main__":
    main()
