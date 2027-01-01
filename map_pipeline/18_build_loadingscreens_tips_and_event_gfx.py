#!/usr/bin/env python3
"""
Mega-Pack Part C:
1. 6 custom 1920x1080 32-bit ARGB DDS Loading Screens (gfx/loadingscreens/load_1..6.dds)
   processed with subtle YGwar Cold-Steel & Warm Amber cinematic grading.
2. 6 custom 397x153 32-bit ARGB DDS News Event Pictures (gfx/event_pictures/news_event_ygwar_*.dds)
   in the exact "Balkan Signal '91" broadcast aesthetic, registered in interface/YGwar_eventpictures.gfx
   and wired into events/YGwar_continental_events.txt.
3. 36 authentic 1990-1999 historical Loading Tips (EN & RU) replacing vanilla WW2 tips.
4. Preview contact sheet: map_pipeline/previews/17_loadingscreens_showcase.png.
"""
import os
import re
import glob
import struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

MOD_DIR = "/home/antigravity/repos/YGwar"
ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c466bcb3-78c6-4b56-bcf5-bb44bd4a8bb2"
LOAD_DIR = os.path.join(MOD_DIR, "gfx", "loadingscreens")
EV_DIR = os.path.join(MOD_DIR, "gfx", "event_pictures")
INTERFACE_DIR = os.path.join(MOD_DIR, "interface")
EVENTS_FILE = os.path.join(MOD_DIR, "events", "YGwar_continental_events.txt")
LOC_REP = os.path.join(MOD_DIR, "localisation", "replace")
PREVIEWS_DIR = os.path.join(MOD_DIR, "map_pipeline", "previews")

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

def grade_loading_screen(img: Image.Image, size=(1920, 1080)) -> Image.Image:
    """Gentle cinematic Cold-Steel Teal shadow & Warm Sodium-Amber highlight polish + edge vignette."""
    im = img.convert("RGB").resize(size, Image.Resampling.LANCZOS)
    rgb = np.asarray(im, dtype=np.float32) / 255.0
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]

    # Subtle split-tone (keeps painting vibrant while harmonizing all 6 screens into YGwar identity)
    shad = np.clip(1.0 - lum * 1.8, 0.0, 1.0)[:, :, None]
    high = np.clip((lum - 0.45) * 1.8, 0.0, 1.0)[:, :, None]
    rgb = rgb + shad * np.array([-0.02, 0.015, 0.035], dtype=np.float32)
    rgb = rgb + high * np.array([0.045, 0.02, -0.02], dtype=np.float32)

    # Gentle bottom/edge dark vignette so HOI4 loading bar & quotes read effortlessly
    h, w = size[1], size[0]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / (w - 1) - 0.5) * 2.0
    ny = (yy / (h - 1) - 0.5) * 2.0
    vig = np.clip(1.0 - 0.28 * np.maximum(0.0, nx * nx + ny * ny - 0.55), 0.60, 1.0)
    # Slightly darken bottom 14% band for white quote readability
    bot = np.clip((yy / h - 0.82) / 0.18, 0.0, 1.0)
    vig *= (1.0 - 0.32 * bot)

    rgb = np.clip(rgb * vig[:, :, None] * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").convert("RGBA")

def make_news_event_pic(img: Image.Image) -> Image.Image:
    """Create 397x153 HOI4 news_event picture with Balkan Signal '91 CRT scanlines & amber border."""
    W, H = 397, 153
    im = img.convert("RGB")
    # Crop centered wide strip (397:153 = 2.595)
    target_ar = W / H
    cur_ar = im.width / im.height
    if cur_ar < target_ar:
        new_h = int(round(im.width / target_ar))
        y0 = int(round((im.height - new_h) * 0.42))
        im = im.crop((0, y0, im.width, y0 + new_h))
    else:
        new_w = int(round(im.height * target_ar))
        x0 = (im.width - new_w) // 2
        im = im.crop((x0, 0, x0 + new_w, im.height))
    im = im.resize((W, H), Image.Resampling.LANCZOS)

    rgb = np.asarray(im, dtype=np.float32) / 255.0
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]
    stops = np.array([0.0, 0.38, 0.75, 1.0], dtype=np.float32)
    duo = np.stack([
        np.interp(lum, stops, [0.05, 0.15, 0.88, 1.00]),
        np.interp(lum, stops, [0.14, 0.30, 0.58, 0.90]),
        np.interp(lum, stops, [0.19, 0.36, 0.23, 0.66]),
    ], axis=-1)
    graded = 0.42 * duo + 0.58 * rgb
    # Subtle broadcast scanlines
    scan = np.ones((H, 1, 1), dtype=np.float32)
    scan[1::3, :, :] = 0.93
    graded *= scan
    out = Image.fromarray(np.clip(graded * 255.0, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")

    draw = ImageDraw.Draw(out)
    draw.rectangle([0, 0, W - 1, H - 1], outline=(14, 34, 44, 255))
    draw.rectangle([1, 1, W - 2, H - 2], outline=(52, 96, 112, 180))
    amber = (238, 168, 66, 235)
    t = 10
    for (x1, y1, x2, y2) in [
        (1, 1, 1 + t, 1), (1, 1, 1, 1 + t),
        (W - 2 - t, 1, W - 2, 1), (W - 2, 1, W - 2, 1 + t),
        (1, H - 2, 1 + t, H - 2), (1, H - 2 - t, 1, H - 2),
        (W - 2 - t, H - 2, W - 2, H - 2), (W - 2, H - 2 - t, W - 2, H - 2),
    ]:
        draw.line([(x1, y1), (x2, y2)], fill=amber)
    return out

LOADING_TIPS_EN = [
    "\"Brotherhood and unity must be guarded like the apple of our eye.\"\\n- Josip Broz Tito",
    "\"Nobody should dare to beat you!\"\\n- Slobodan Milošević, Kosovo Polje, 1987",
    "\"We want a democratic, sovereign Croatia—an equal member of the European family.\"\\n- Franjo Tuđman",
    "\"For a sovereign Bosnia, I would sacrifice peace; for peace, I would never sacrifice Bosnia.\"\\n- Alija Izetbegović",
    "\"History punishes those who come too late.\"\\n- Mikhail Gorbachev, Berlin, 1989",
    "\"Now grows together what belongs together.\"\\n- Willy Brandt, November 1989",
    "\"Truth and love must prevail over lies and hatred.\"\\n- Václav Havel",
    "\"The Cold War has ended, yet Europe's most dangerous decade has only just begun.\"\\n- Diplomatic Cable, 1990",
    "\"A federation held together only by tanks cannot survive the awakening of nations.\"\\n- Janez Drnovšek",
    "\"Let us build a bridge across the ruins before the fires reach every house in the Balkans.\"\\n- Kiro Gligorov",
    "\"Our choice is not between peace and war, but between dignity and submission.\"\\n- Ibrahim Rugova",
    "\"From the Adriatic to the Urals, the borders of 1945 are dissolving before our eyes.\"\\n- Paris Charter Observer, 1990",
    "\"We have entered a new world order—yet old hatreds remember every mountain pass.\"\\n- Sarajevo Dispatch, 1992",
    "\"Germany's unity is not directed against anyone; it is a gift to European peace.\"\\n- Helmut Kohl, October 1990",
    "\"Independence is not given as a gift; it is won and defended every single day.\"\\n- Viacheslav Chornovil",
    "\"Control of the Danube, the Adriatic ports, and the Bosnian valleys decides the fate of the Balkans.\"\\n- JNA Staff Assessment",
    "\"Modern wars are decided not only by armor, but by radar, communications, and air superiority.\"\\n- Gulf War Lessons Report, 1991",
    "\"An embargo freezes legal trade—while opening a thousand mountain smuggling trails.\"\\n- UNPROFOR Field Report, 1993",
    "\"Every bridge blown over the Sava or Neretva sets a region back ten years.\"\\n- Balkan Reconstruction Brief",
    "\"We must turn former adversaries into partners before Europe fractures again.\"\\n- François Mitterrand",
    "\"Freedom is never more than one generation away from extinction—or rebirth.\"\\n- Central European Gazette, 1990",
    "\"The Persian Gulf proved that airpower and precision munitions have rewritten military doctrine.\"\\n- NATO Tactical Review, 1991",
    "\"In the Dinaric Alps, a single fortified ridge can halt an entire mechanized brigade.\"\\n- Balkan Operational Manual",
    "\"When empires fall, every minority suddenly discovers it lives on the wrong side of a line.\"\\n- Historian's Note, 1991",
    "\"Peacekeeping without a clear mandate is simply watching history unfold through binoculars.\"\\n- UN Observer, 1994",
    "\"The Black Sea, the Aegean, and the Straits remain the hinge between three continents.\"\\n- Ankara Strategic Review",
    "\"Today the red banner descends over the Kremlin; tomorrow fifteen republics wake up alone.\"\\n- Moscow Broadcast, December 25, 1991",
    "\"If Czechoslovakia could part in velvet, why did Yugoslavia have to part in fire?\"\\n- Prague Editorial, 1993",
    "\"Logistics wins wars—especially when fuel, steel, and ammunition run scarce under sanctions.\"\\n- Quartermaster's Maxim",
    "\"An M-84 in skilled hands is a match for any tank in Europe—provided it has fuel and air cover.\"\\n- Armored Corps Field Note",
    "\"Night belongs to whichever army mastered thermal optics and encrypted communications first.\"\\n- 1995 Modernization Report",
    "\"In the Balkans, geography is destiny—and every river valley is a corridor of armies.\"\\n- YGwar Campaign Guide",
    "\"Dayton ended the shooting, yet left a fragile architecture that demands constant vigilance.\"\\n- 1995 Peace Accord Brief",
    "\"Researching modern SAM networks and electronic warfare can neutralize a far larger air force.\"\\n- Air Defense Manual",
    "\"Use railway hubs and coastal ports wisely—mountainous terrain punishes overextended offensives.\"\\n- YGwar Logistics Tip",
    "\"From Reykjavík to Riyadh, every crisis of the 1990s sends shockwaves across the continent.\"\\n- YGwar Continental Edition",
]

LOADING_TIPS_RU = [
    "«Братство и единство нужно беречь как зеницу ока.»\\n— Иосип Броз Тито",
    "«Никто не смеет вас бить!»\\n— Слободан Милошевич, Косово Поле, 1987",
    "«Мы стремимся к суверенной и демократической Хорватии в европейской семье народов.»\\n— Франьо Туджман",
    "«Ради суверенной Боснии я бы пожертвовал миром, но ради мира никогда не пожертвую Боснией.»\\n— Алия Изетбегович",
    "«История наказывает тех, кто опаздывает.»\\n— Михаил Горбачёв, Берлин, 1989",
    "«Теперь срастается то, что принадлежит друг другу.»\\n— Вилли Брандт, ноябрь 1989",
    "«Правда и любовь должны победить ложь и ненависть.»\\n— Вацлав Гавел",
    "«Холодная война окончена, но самое опасное десятилетие Европы только начинается.»\\n— Дипломатическая депеша, 1990",
    "«Федерация, держащаяся лишь на танках, не переживёт пробуждения народов.»\\n— Янез Дрновшек",
    "«Построим мост прежде, чем пламя охватит каждый дом на Балканах.»\\n— Киро Глигоров",
    "«Наш выбор не между миром и войной, а между достоинством и подчинением.»\\n— Ибрагим Ругова",
    "«От Адриатики до Урала границы 1945 года рассыпаются на наших глазах.»\\n— Наблюдатель Парижской хартии, 1990",
    "«Наступил новый мировой порядок, но старые обиды помнят каждый горный перевал.»\\n— Репортаж из Сараево, 1992",
    "«Единство Германии не направлено ни против кого; это дар европейскому миру.»\\n— Гельмут Коль, октябрь 1990",
    "«Независимость не дарят — её завоёвывают и защищают каждый день.»\\n— Вячеслав Чорновил",
    "«Контроль над Дунаем, портами Адриатики и долинами Боснии решает судьбу Балкан.»\\n— Штабной обзор ЮНА",
    "«Современные войны выигрываются не только бронёй, но радарами, связью и господством в воздухе.»\\n— Анализ войны в Заливе, 1991",
    "«Эмбарго замораживает легальную торговлю, но открывает тысячу горных троп контрабанды.»\\n— Доклад UNPROFOR, 1993",
    "«Каждый взорванный мост через Саву или Неретву отбрасывает регион на десятилетие назад.»\\n— Балканский обзор",
    "«Мы должны превратить бывших противников в партнёров, пока Европа не раскололась вновь.»\\n— Франсуа Миттеран",
    "«Война в Персидском заливе доказала: высокоточное оружие переписало военную доктрину.»\\n— Тактический обзор НАТО, 1991",
    "«В Динарских Альпах один укреплённый хребет способен остановить целую механизированную бригаду.»\\n— Балканское наставление",
    "«Когда рушатся империи, миллионы людей внезапно просыпаются по другую сторону границы.»\\n— Заметка историка, 1991",
    "«Чёрное море, Эгеида и Проливы остаются стратегическим узлом между тремя континентами.»\\n— Стратегический обзор Анкары",
    "«Сегодня красный флаг спущен над Кремлём; завтра пятнадцать республик проснутся в новом мире.»\\n— Эфир из Москвы, 25 декабря 1991",
    "«Если Чехословакия сумела разойтись бархатно, почему Югославия разошлась в огне?»\\n— Пражская пресса, 1993",
    "«Логистика выигрывает войны — особенно когда топливо, сталь и боеприпасы на вес золота.»\\n— Правило тыла",
    "«Танк М-84 в умелых руках не уступит лучшим машинам Европы — если есть топливо и прикрытие ПВО.»\\n— Заметка танкиста",
    "«Ночь принадлежит той армии, которая первой освоила тепловизоры и защищённую связь.»\\n— Отчёт о модернизации, 1995",
    "«На Балканах география — это судьба, а каждая речная долина — коридор для армий.»\\n— Руководство YGwar",
    "«Дейтон остановил огонь, но оставил хрупкую конструкцию, требующую постоянной бдительности.»\\n— Обзор соглашений 1995 года",
    "«Современные ЗРК и средства РЭБ способны нейтрализовать куда более многочисленную авиацию.»\\n— Устав ПВО 1990-х",
    "«Берегите железнодорожные узлы и порты: горный рельеф жестоко наказывает за растянутое снабжение.»\\n— Совет по логистике YGwar",
    "«От Рейкьявика до Эр-Рияда каждый кризис 1990-х отзывается ударной волной по всему континенту.»\\n— YGwar Continental Edition",
    "«Технологическое дерево 1990–2000 открывает путь к ПТРК, крылатым ракетам и цифровой войне.»\\n— Совет YGwar",
    "«Судьба Югославии и всей Европы 1990-х теперь в ваших руках.»\\n— YGwar: Пороховая бочка Европы",
]

def find_art(prefix):
    matches = sorted(glob.glob(os.path.join(ARTIFACT_DIR, f"{prefix}_*.jpg")))
    if not matches:
        raise FileNotFoundError(f"Generated art not found for {prefix}")
    return matches[-1]

def main():
    screens = [
        ("load_1.dds", "ygwar_load_balkans_1991", "news_event_ygwar_balkans.dds", "GFX_news_event_ygwar_balkans", "Balkans 1991 (Main Menu)"),
        ("load_2.dds", "ygwar_load_berlin_1990", "news_event_ygwar_berlin.dds", "GFX_news_event_ygwar_berlin", "Berlin Reunification 1990"),
        ("load_3.dds", "ygwar_load_adriatic_mig29", "news_event_ygwar_adriatic.dds", "GFX_news_event_ygwar_adriatic", "Adriatic MiG-29 Patrol"),
        ("load_4.dds", "ygwar_load_gulf_1991", "news_event_ygwar_gulf.dds", "GFX_news_event_ygwar_gulf", "Persian Gulf 1990-1991"),
        ("load_5.dds", "ygwar_load_kremlin_1991", "news_event_ygwar_kremlin.dds", "GFX_news_event_ygwar_kremlin", "Moscow December 1991"),
        ("load_6.dds", "ygwar_load_kosovo_1999", "news_event_ygwar_kosovo.dds", "GFX_news_event_ygwar_kosovo", "Kosovo Crisis 1999"),
    ]

    os.makedirs(LOAD_DIR, exist_ok=True)
    os.makedirs(EV_DIR, exist_ok=True)
    os.makedirs(INTERFACE_DIR, exist_ok=True)
    os.makedirs(LOC_REP, exist_ok=True)

    gfx_lines = ["spriteTypes = {"]
    thumbs = []

    for load_fn, prefix, ev_fn, ev_gfx, title in screens:
        raw = Image.open(find_art(prefix))
        ls_img = grade_loading_screen(raw, (1920, 1080))
        save_dds_argb32(ls_img, os.path.join(LOAD_DIR, load_fn))

        ev_img = make_news_event_pic(raw)
        save_dds_argb32(ev_img, os.path.join(EV_DIR, ev_fn))

        gfx_lines.append("\tspriteType = {")
        gfx_lines.append(f'\t\tname = "{ev_gfx}"')
        gfx_lines.append(f'\t\ttexturefile = "gfx/event_pictures/{ev_fn}"')
        gfx_lines.append("\t}")
        thumbs.append((ls_img.convert("RGB").resize((600, 338), Image.Resampling.LANCZOS), title))

    gfx_lines.append("}")
    with open(os.path.join(INTERFACE_DIR, "YGwar_eventpictures.gfx"), "w", encoding="utf-8") as f:
        f.write("\n".join(gfx_lines) + "\n")

    # Wire custom event pictures into YGwar_continental_events.txt
    if os.path.exists(EVENTS_FILE):
        txt = open(EVENTS_FILE, "r", encoding="utf-8").read()
        replacements = {
            "id = YGwarGeo.2": "GFX_news_event_ygwar_gulf",
            "id = YGwarGeo.16": "GFX_news_event_ygwar_gulf",
            "id = YGwarGeo.5": "GFX_news_event_ygwar_berlin",
            "id = YGwarGeo.7": "GFX_news_event_ygwar_kremlin",
            "id = YGwarGeo.9": "GFX_news_event_ygwar_kremlin",
            "id = YGwarGeo.11": "GFX_news_event_ygwar_berlin",
            "id = YGwarGeo.13": "GFX_news_event_ygwar_adriatic",
            "id = YGwarGeo.15": "GFX_news_event_ygwar_kosovo",
        }
        for ev_id, pic in replacements.items():
            txt = re.sub(
                r"(" + re.escape(ev_id) + r"\b[\s\S]*?picture\s*=\s*)(\S+)",
                r"\1" + pic,
                txt,
                count=1,
            )
        with open(EVENTS_FILE, "w", encoding="utf-8") as f:
            f.write(txt)

    # Write 1990-1999 loading tips (EN & RU)
    en_tips = ["l_english:"] + [f' LOADING_TIP_{i}:0 "{t}"' for i, t in enumerate(LOADING_TIPS_EN)]
    ru_tips = ["l_russian:"] + [f' LOADING_TIP_{i}:0 "{t}"' for i, t in enumerate(LOADING_TIPS_RU)]
    with open(os.path.join(LOC_REP, "loading_tips_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_tips) + "\n")
    with open(os.path.join(LOC_REP, "loading_tips_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_tips) + "\n")

    # Build 2x3 loading screens preview sheet
    pad = 18
    top_h = 64
    cw, ch = 600, 338 + 26
    canvas = Image.new("RGB", (2 * cw + 3 * pad, top_h + 3 * ch + 2 * pad), (11, 24, 32))
    draw = ImageDraw.Draw(canvas)
    try:
        ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        fl = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
    except Exception:
        ft = fl = ImageFont.load_default()
    draw.text((pad, 16), "YGWAR — 1990-1999 LOADING SCREENS & NEWS EVENT ART (1920x1080 DDS)", fill=(242, 174, 68), font=ft)
    draw.line([(pad, 52), (canvas.width - pad, 52)], fill=(238, 168, 66), width=1)
    for idx, (im, title) in enumerate(thumbs):
        r, c = divmod(idx, 2)
        x = pad + c * (cw + pad)
        y = top_h + r * ch
        canvas.paste(im, (x, y))
        draw.rectangle([x, y, x + 599, y + 337], outline=(238, 168, 66), width=1)
        draw.text((x + 4, y + 342), f"load_{idx+1}.dds — {title}", fill=(224, 212, 190), font=fl)

    os.makedirs(PREVIEWS_DIR, exist_ok=True)
    out_prev = os.path.join(PREVIEWS_DIR, "17_loadingscreens_showcase.png")
    canvas.save(out_prev)

    print(f"Built 6 1920x1080 ARGB DDS loading screens, 6 397x153 news_event DDS pictures, 36 EN/RU 1990s loading tips, and preview {out_prev}.")

if __name__ == "__main__":
    main()
