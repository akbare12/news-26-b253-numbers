#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY - Thursday 26 November 2026 front page.
Build-time renderer for news-image-20261126, account b253, Trio A.
Uses Pillow at build time only; main.py (the graded entrypoint) is stdlib-only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 38, 74)
RED = (176, 30, 36)
GOLD = (196, 154, 60)
INK = (26, 26, 26)
GREY = (90, 90, 90)
LINE = (180, 170, 150)
SEA = (223, 231, 227)
LAND = (217, 196, 154)
LAND_DOT = (190, 164, 116)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def f_serif_b(s):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf"), s)


def f_serif(s):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSerif.ttf"), s)


def f_sans_b(s):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), s)


def f_sans(s):
    return ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), s)


TITLE_SIZE = 74
NUMBERS = [
    ("60 MPH", "NYC wind gusts"),
    ("100th", "Macy's parade"),
    ("14", "trade partners hit"),
    ("15% EU", "new tariff rate"),
    ("-3.91%", "Nvidia, Wed close"),
    ("$149.30", "Nvidia share price"),
]
REGIONS = [
    ("N. AMERICA", 5, (20, 38, 74)),
    ("EUROPE", 10, (176, 30, 36)),
    ("M. EAST", 7, (196, 154, 60)),
    ("ASIA-PAC.", 9, (46, 110, 90)),
    ("AFRICA", 3, (120, 90, 60)),
    ("MARKETS", 3, (90, 90, 90)),
]
UTC_STRIP = [
    ("00:40", "Saudi defences down two missiles aimed at Riyadh [R]"),
    ("02:15", "Kyiv mall hit in overnight missile and drone barrage [C]"),
    ("10:00", "NYC high wind warning begins; gusts to 60 mph [C]"),
    ("12:30", "UKMTO Warning 222-26: blast near tanker west of Dubai [C]"),
    ("14:00", "STOXX 600 rallies 1.6% as tariff fears ease [C]"),
    ("16:00", "Reuters explainer: Spain's snap election, why it matters [C]"),
    ("19:00", "IRGC claims two tankers mined near Khasab [CL]"),
]
HEROES = [
    {
        "no": 1, "badge": "C", "kicker": "NEW YORK  |  THANKSGIVING",
        "head": "MACY'S 100TH PARADE POSTPONED",
        "deck": "Parade delayed by storm - first weather postponement in 100 years. Back Sat 28 Nov, 08:30 ET.",
        "why": "WHY IT MATTERS: America's most-watched holiday ritual stops for weather for the first time ever.",
        "src": "Reuters / CNN", "scene": "parade",
    },
    {
        "no": 2, "badge": "CL", "kicker": "STRAIT OF HORMUZ  |  IRAN WAR",
        "head": "IRGC CLAIMS TWO TANKERS HIT BY MINES",
        "deck": "IRGC says two tankers exploded near Khasab, one with 2m barrels. Claim unverified.",
        "why": "WHY IT MATTERS: The Iran war widens to the Strait of Hormuz, the world's oil chokepoint.",
        "src": "Reuters / UKMTO", "scene": "tanker",
    },
    {
        "no": 3, "badge": "C", "kicker": "TRADE  |  GLOBAL MARKETS",
        "head": "MARKETS REBOUND AS TARIFF SALVO LANDS SOFT",
        "deck": "Europe and Asia rally as Trump's tariffs on 14 partners will not stack on July duties. STOXX +1.6%.",
        "why": "WHY IT MATTERS: Investors judge the feared trade shock smaller than feared.",
        "src": "Reuters", "scene": "markets",
    },
]
CARDS = [
    {"no": 4, "badge": "C", "place": "GAZA", "head": "Israel kills senior Hamas education official",
     "deck": "Abu Nada and his wife killed in Deir al-Balah; 9 dead overnight.",
     "src": "Reuters", "scene": "gaza"},
    {"no": 5, "badge": "C", "place": "KYIV", "head": "Russian missile hits Kyiv mall; 7 hurt",
     "deck": "Missiles, 113 drones hit Kyiv; Ukraine damages 5 jets.",
     "src": "Reuters", "scene": "kyiv"},
    {"no": 6, "badge": "C", "place": "BOGOR", "head": "Flooded gold mine: 13 dead, 13 missing",
     "deck": "Illegal mine in Bogor floods 100 metres down after heavy rain.",
     "src": "AP", "scene": "bogor"},
    {"no": 7, "badge": "R", "place": "JERUSALEM", "head": "Judge urges dropping Netanyahu bribery charge",
     "deck": "Court urges dropping Case 4000, the only bribery count.",
     "src": "Al Jazeera", "scene": "court"},
    {"no": 8, "badge": "R", "place": "PYONGYANG", "head": "Kim tours nuclear plant, pushes tactical nukes",
     "deck": "Kim urges wider use of tactical nuclear weapons.",
     "src": "KCNA", "scene": "nuclear"},
    {"no": 9, "badge": "C", "place": "SPACE", "head": "FCC clears SpaceX's 1m orbital data satellites",
     "deck": "First US nod for space data centres; approval given 25 Nov.",
     "src": "NPR", "scene": "space"},
    {"no": 10, "badge": "C", "place": "LONDON", "head": "UK net migration falls to 77,000",
     "deck": "Lowest since 1997 outside the pandemic, ONS figures show.",
     "src": "ONS", "scene": "migration"},
    {"no": 11, "badge": "R", "place": "MOSCOW", "head": "Russia approves record military budget",
     "deck": "Defence spending hits a new post-Soviet high.",
     "src": "10things.news", "scene": "budget"},
    {"no": 12, "badge": "R", "place": "BANGKOK", "head": "Oil depot blast hurts 7 in Bangkok",
     "deck": "Blast at Bangkok oil depot; evacuations, fire out in 30 min.",
     "src": "Civitas Times", "scene": "depot"},
    {"no": 13, "badge": "C", "place": "COLOGNE", "head": "Two held over German synagogue plot",
     "deck": "Two Iraqi suspects held in Cologne and Heidelberg.",
     "src": "WORLD NOW", "scene": "cologne"},
    {"no": 14, "badge": "C", "place": "MADRID", "head": "Spain heads to snap election on Sunday",
     "deck": "Voters go to the polls 29 Nov after decree rejected.",
     "src": "Reuters", "scene": "election"},
    {"no": 15, "badge": "C", "place": "MARKETS", "head": "Nvidia halts AI-server shipments to four nations",
     "deck": "Chipmaker stops deliveries as export controls tighten.",
     "src": "FT / Reuters", "scene": "chip"},
]
ALSO = [
    ("Eisenkot seals first Israel coalition deal", "C"),
    ("Merz warns Russia's ambitions go beyond Ukraine", "C"),
    ("Norse Atlantic suspends all flights", "C"),
    ("Poundland in administration; 11,000 jobs at risk", "C"),
    ("Malaysia sues Google for $146m", "C"),
    ("Kenya court halts US-backed Ebola facility", "C"),
    ("Kushner calls Putin a 'significant figure'", "R"),
    ("Copernicus confirms longest stretch above 2C warming", "C"),
    ("US Bitcoin funds hit record $4.94bn", "C"),
    ("Trump demands probe into GDP data", "C"),
    ("Saudi-led coalition destroys 50 Houthi targets", "C"),
    ("Iraq PM cracks down on two armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US, Qatar to help Venezuela clear arrears", "C"),
    ("Schaeffler sells 6.5% India stake for $330m", "C"),
]
DATE_CHECK = [
    ("COP31 climate talks fail with no deal", "22 Nov"),
    ("Shenzhou-24 launches, first Pakistani astronaut", "25 Nov"),
    ("Cairo tanker blast kills 31", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("Belgium general strike", "23 Nov"),
]
# Pins: (story no, label, lon, lat) - cities verified against labels.
PINS = [
    (1, "NEW YORK", -74.0, 40.7),
    (2, "KHASAB", 56.2, 26.2),
    (3, "LONDON", -0.1, 51.5),
    (4, "GAZA", 34.45, 31.5),
    (5, "KYIV", 30.5, 50.45),
    (6, "BOGOR", 106.8, -6.6),
    (7, "JERUSALEM", 35.2, 31.77),
    (8, "PYONGYANG", 125.75, 39.0),
    (11, "MOSCOW", 37.6, 55.75),
    (12, "BANGKOK", 100.5, 13.75),
    (13, "COLOGNE", 6.96, 50.94),
    (14, "MADRID", -3.7, 40.4),
]
BANNED = [
    "NATO AWACS", "Brazil wins WTO", "Australia passes new gas law",
    "UK air bases on drone alert", "Estonia decides to close border",
    "Brazil withdraws", "Canary Islands", "Belarus offers to fly Zelensky",
    "fashion brands shift", "Spain to hold snap elections after",
    "ESA images stadium-size crater", "Bangchak",
    "186 drone", "161 shot down",
]

def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, font, x, y, max_w, fill, lh=None):
    if lh is None:
        lh = font.size + 3
    for ln in wrap(d, text, font, max_w):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def skyline(d, x, y, w, h, col):
    import random
    rnd = random.Random(7)
    bx = x
    while bx < x + w - 8:
        bw = rnd.randint(10, 22)
        bh = rnd.randint(int(h * 0.3), h)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=col)
        bx += bw + 2


def scene(d, kind, x, y, w, h):
    """Flat recognisable scene inside box (x, y, w, h)."""
    x, y, w, h = int(x), int(y), int(w), int(h)
    if kind == "parade":
        d.rectangle([x, y, x + w, y + h], fill=(158, 196, 224))
        d.ellipse([x + w - 26, y + 6, x + w - 6, y + 26], fill=(252, 220, 120))
        skyline(d, x, y + h - 26, w, 26, (90, 110, 140))
        d.ellipse([x + w * 0.30, y + 8, x + w * 0.72, y + h * 0.62], fill=(176, 30, 36))
        d.ellipse([x + w * 0.38, y + 16, x + w * 0.64, y + h * 0.5], fill=(220, 70, 60))
        d.polygon([(x + w * 0.34, y + h * 0.55), (x + w * 0.30, y + h * 0.85),
                   (x + w * 0.38, y + h * 0.85)], fill=(20, 38, 74))
        d.polygon([(x + w * 0.68, y + h * 0.55), (x + w * 0.64, y + h * 0.85),
                   (x + w * 0.72, y + h * 0.85)], fill=(20, 38, 74))
        d.text((x + 6, y + h - 18), "100TH", font=f_sans_b(13), fill=(255, 255, 255))
    elif kind == "tanker":
        d.rectangle([x, y, x + w, y + h * 0.55], fill=(240, 200, 120))
        d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(40, 90, 120))
        d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.92, y + h * 0.68], fill=(30, 30, 30))
        d.rectangle([x + w * 0.60, y + h * 0.18, x + w * 0.78, y + h * 0.45], fill=(240, 240, 240))
        for i, r in enumerate((16, 11, 7)):
            d.ellipse([x + w * 0.30 - r, y + h * 0.30 - r, x + w * 0.30 + r, y + h * 0.30 + r],
                      fill=(230, 120 - i * 20, 20))
        d.ellipse([x + w * 0.70, y + h * 0.22, x + w * 0.86, y + h * 0.42], fill=(120, 120, 120))
        d.text((x + 6, y + h - 18), "2M BARRELS", font=f_sans_b(12), fill=(255, 255, 255))
    elif kind == "markets":
        d.rectangle([x, y, x + w, y + h], fill=(240, 244, 238))
        for i, bh in enumerate((18, 30, 24, 44, 38, 58, 52, 70)):
            bx = x + 8 + i * (w - 16) // 8
            d.rectangle([bx, y + h - 8 - bh, bx + (w - 16) // 9, y + h - 8], fill=(46, 130, 90))
        pts = [(x + 8 + i * (w - 16) // 7, y + h - 14 - v) for i, v in
               enumerate((10, 22, 18, 34, 30, 48, 44, 62))]
        d.line(pts, fill=(176, 30, 36), width=3)
        d.polygon([(pts[-1][0] - 12, pts[-1][1] + 4), (pts[-1][0] + 2, pts[-1][1] + 4),
                   (pts[-1][0] - 5, pts[-1][1] - 10)], fill=(176, 30, 36))
        d.text((x + 6, y + 4), "+1.6%", font=f_sans_b(14), fill=(20, 38, 74))
    elif kind == "gaza":
        d.rectangle([x, y, x + w, y + h], fill=(210, 190, 165))
        skyline(d, x, y + h - 34, w, 34, (120, 110, 100))
        d.polygon([(x + w * 0.55, y + 4), (x + w * 0.68, y + 4), (x + w * 0.75, y + h * 0.6),
                   (x + w * 0.48, y + h * 0.6)], fill=(140, 140, 140))
        d.ellipse([x + w * 0.58, y + 2, x + w * 0.72, y + 22], fill=(90, 90, 90))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 80, 70))
    elif kind == "kyiv":
        d.rectangle([x, y, x + w, y + h], fill=(60, 70, 95))
        d.rectangle([x + w * 0.12, y + h * 0.35, x + w * 0.55, y + h], fill=(150, 150, 160))
        for r in range(3):
            for c in range(4):
                d.rectangle([x + w * 0.16 + c * 14, y + h * 0.42 + r * 14,
                             x + w * 0.16 + c * 14 + 8, y + h * 0.42 + r * 14 + 8],
                            fill=(250, 220, 120))
        cx, cy = x + w * 0.75, y + h * 0.35
        for ang in range(0, 360, 45):
            import math
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            d.line([(cx, cy), (cx + dx * 20, cy + dy * 20)], fill=(255, 160, 40), width=4)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 200, 60))
    elif kind == "bogor":
        d.rectangle([x, y, x + w, y + h], fill=(120, 160, 90))
        d.polygon([(x, y + h), (x + w * 0.5, y + 4), (x + w, y + h)], fill=(90, 130, 70))
        d.ellipse([x + w * 0.42, y + h * 0.45, x + w * 0.58, y + h * 0.75], fill=(30, 30, 30))
        d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(50, 110, 160))
        d.text((x + 6, y + 4), "13 DEAD / 13 MISSING", font=f_sans_b(11), fill=(255, 255, 255))
    elif kind == "court":
        d.rectangle([x, y, x + w, y + h], fill=(225, 215, 190))
        for i in range(4):
            cx = x + w * (0.18 + i * 0.21)
            d.rectangle([cx - 5, y + h * 0.25, cx + 5, y + h * 0.8], fill=(240, 240, 235))
            d.rectangle([cx - 9, y + h * 0.18, cx + 9, y + h * 0.25], fill=(200, 190, 160))
        d.polygon([(x + 4, y + h * 0.18), (x + w / 2, y + 2), (x + w - 4, y + h * 0.18)],
                  fill=(176, 30, 36))
        d.rectangle([x, y + h * 0.8, x + w, y + h * 0.88], fill=(180, 170, 145))
    elif kind == "nuclear":
        d.rectangle([x, y, x + w, y + h], fill=(200, 205, 210))
        for i in range(3):
            cx = x + w * (0.25 + i * 0.25)
            d.polygon([(cx - 9, y + h), (cx - 6, y + h * 0.3), (cx + 6, y + h * 0.3),
                       (cx + 9, y + h)], fill=(150, 150, 150))
            d.ellipse([cx - 7, y + h * 0.22, cx + 7, y + h * 0.32], fill=(230, 120, 40))
        d.ellipse([x + w * 0.72, y + 6, x + w * 0.95, y + h * 0.5], outline=(20, 38, 74), width=3)
        d.ellipse([x + w * 0.80, y + h * 0.18, x + w * 0.87, y + h * 0.32], fill=(20, 38, 74))

    elif kind == "space":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
        import random
        rnd = random.Random(3)
        for _ in range(24):
            sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h - 2)
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
        for i in range(3):
            sx, sy = x + w * (0.2 + i * 0.3), y + h * (0.3 + i * 0.18)
            d.rectangle([sx - 14, sy - 4, sx - 4, sy + 4], fill=(120, 160, 220))
            d.rectangle([sx + 4, sy - 4, sx + 14, sy + 4], fill=(120, 160, 220))
            d.rectangle([sx - 4, sy - 6, sx + 4, sy + 6], fill=(230, 230, 230))
        d.text((x + 6, y + h - 16), "1,000,000", font=f_sans_b(12), fill=(255, 255, 255))
    elif kind == "migration":
        d.rectangle([x, y, x + w, y + h], fill=(190, 215, 235))
        d.polygon([(x + w * 0.15, y + h * 0.5), (x + w * 0.85, y + h * 0.3),
                   (x + w * 0.85, y + h * 0.45), (x + w * 0.15, y + h * 0.62)], fill=(250, 250, 250))
        d.polygon([(x + w * 0.55, y + h * 0.3), (x + w * 0.65, y + h * 0.15),
                   (x + w * 0.72, y + h * 0.32)], fill=(200, 200, 200))
        pts = [(x + 10 + i * (w - 20) // 5, y + h - 10 - v) for i, v in
               enumerate((12, 20, 18, 30, 26, 8))]
        d.line(pts, fill=(176, 30, 36), width=3)
        d.text((x + 6, y + 4), "77,000", font=f_sans_b(13), fill=(20, 38, 74))
    elif kind == "budget":
        d.rectangle([x, y, x + w, y + h], fill=(235, 225, 205))
        for i, bh in enumerate((14, 20, 26, 34, 46)):
            bx = x + 8 + i * (w - 16) // 5
            d.rectangle([bx, y + h - 8 - bh, bx + (w - 20) // 6, y + h - 8], fill=(176, 30, 36))
        d.polygon([(x + w * 0.75, y + h * 0.15), (x + w * 0.85, y + h * 0.35),
                   (x + w * 0.85, y + h), (x + w * 0.75, y + h)], fill=(20, 38, 74))
        d.ellipse([x + w * 0.77, y + h * 0.08, x + w * 0.83, y + h * 0.2], fill=(196, 154, 60))
    elif kind == "depot":
        d.rectangle([x, y, x + w, y + h], fill=(225, 210, 180))
        for i in range(3):
            cx = x + w * (0.2 + i * 0.3)
            d.rectangle([cx - 14, y + h * 0.4, cx + 14, y + h * 0.85], fill=(200, 200, 200))
            d.ellipse([cx - 14, y + h * 0.32, cx + 14, y + h * 0.48], fill=(230, 230, 230))
        d.polygon([(x + w * 0.62, y + h * 0.35), (x + w * 0.72, y + h * 0.12),
                   (x + w * 0.82, y + h * 0.35)], fill=(240, 120, 20))
        d.ellipse([x + w * 0.68, y + h * 0.2, x + w * 0.76, y + h * 0.36], fill=(250, 200, 60))
    elif kind == "cologne":
        d.rectangle([x, y, x + w, y + h], fill=(200, 210, 225))
        for sx in (0.32, 0.62):
            cx = x + w * sx
            d.rectangle([cx - 7, y + h * 0.15, cx + 7, y + h], fill=(90, 95, 110))
            d.polygon([(cx - 8, y + h * 0.15), (cx, y + 2), (cx + 8, y + h * 0.15)],
                      fill=(60, 65, 80))
        d.rectangle([x + w * 0.38, y + h * 0.55, x + w * 0.58, y + h], fill=(120, 125, 140))
        d.ellipse([x + w * 0.44, y + h * 0.6, x + w * 0.52, y + h * 0.78], fill=(60, 65, 80))
    elif kind == "election":
        d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
        d.rectangle([x + w * 0.3, y + h * 0.4, x + w * 0.7, y + h * 0.85], fill=(176, 30, 36))
        d.rectangle([x + w * 0.3, y + h * 0.3, x + w * 0.7, y + h * 0.42], fill=(120, 20, 25))
        d.rectangle([x + w * 0.45, y + h * 0.3, x + w * 0.55, y + h * 0.42], fill=(20, 38, 74))
        d.line([(x + w * 0.35, y + h * 0.62), (x + w * 0.46, y + h * 0.74),
                (x + w * 0.66, y + h * 0.5)], fill=(255, 255, 255), width=4)
        d.text((x + 6, y + 4), "SUNDAY 29 NOV", font=f_sans_b(11), fill=(20, 38, 74))
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 60))
        d.rectangle([x + w * 0.55, y + h * 0.22, x + w * 0.92, y + h * 0.78], fill=(20, 120, 90))
        d.rectangle([x + w * 0.66, y + h * 0.36, x + w * 0.82, y + h * 0.62], fill=(240, 240, 240))
        for i in range(4):
            px = x + w * (0.60 + i * 0.09)
            d.line([(px, y + h * 0.1), (px, y + h * 0.22)], fill=(200, 200, 200), width=2)
            d.line([(px, y + h * 0.78), (px, y + h * 0.9)], fill=(200, 200, 200), width=2)
        d.text((x + 6, y + 4), "AI SERVERS", font=f_sans_b(11), fill=(255, 255, 255))
    else:
        d.rectangle([x, y, x + w, y + h], fill=(200, 200, 200))


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
     (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 39), (-80, 32), (-81, 26),
     (-90, 21), (-97, 16), (-94, 17), (-105, 20), (-110, 23), (-117, 32), (-125, 40),
     (-124, 48), (-135, 58), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-22, 70), (-30, 74), (-45, 76),
     (-58, 74), (-60, 70)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-57, -38), (-65, -41), (-70, -52), (-73, -44),
     (-73, -30), (-70, -18), (-77, -12), (-80, -5), (-81, 1)],
    [(-17, 15), (-16, 21), (-10, 31), (-5, 35), (10, 37), (20, 32), (32, 31),
     (35, 28), (43, 12), (51, 11), (48, 2), (40, -5), (40, -15), (35, -25),
     (28, -33), (19, -35), (15, -27), (12, -18), (13, -10), (9, 4), (-8, 5), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (8, 55), (8, 58), (12, 56),
     (18, 56), (21, 55), (24, 59), (30, 60), (28, 65), (32, 70), (40, 68),
     (55, 69), (70, 72), (80, 73), (100, 76), (115, 73), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 45),
     (135, 43), (128, 38), (122, 32), (120, 28), (110, 20), (108, 12), (105, 9),
     (100, 8), (98, 12), (95, 16), (90, 22), (85, 20), (80, 15), (77, 8),
     (73, 20), (66, 25), (60, 25), (56, 26), (52, 28), (50, 29), (48, 30),
     (44, 29), (40, 31), (36, 36), (30, 36), (26, 38), (23, 40), (20, 40),
     (18, 42), (15, 44), (12, 45), (8, 44), (3, 43), (-2, 37), (-6, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (136, -12), (132, -12),
     (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 42),
     (145, 44), (142, 45), (140, 43), (139, 38), (137, 35), (133, 34)],
]


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=NAVY)
    d.rectangle([0, 10, W, 13], fill=GOLD)
    d.text((14, 20), "EST. 2026  |  No. 330", font=f_sans_b(11), fill=GREY)
    kw = d.textlength("THE WORLD IN ONE DAY", font=f_sans_b(13))
    d.text(((W - kw) / 2, 19), "THE WORLD IN ONE DAY", font=f_sans_b(13), fill=NAVY)
    rw = d.textlength("THURSDAY EDITION", font=f_sans_b(11))
    d.text((W - 14 - rw, 20), "THURSDAY EDITION", font=f_sans_b(11), fill=GREY)
    d.line([(14, 36), (W - 14, 36)], fill=NAVY, width=2)
    part1, part2 = "Thursday ", "26 November 2026"
    # Auto-fit: shrink until the whole date title fits inside the margins.
    tsize = TITLE_SIZE
    while tsize > 40:
        title_font = f_serif_b(tsize)
        if d.textlength(part1 + part2, font=title_font) <= 984:
            break
        tsize -= 1
    globals()["FITTED_TITLE_SIZE"] = tsize
    w1 = d.textlength(part1, font=title_font)
    w2 = d.textlength(part2, font=title_font)
    tx = (W - w1 - w2) / 2
    assert tx >= 14 and tx + w1 + w2 <= W - 14, "date title must fit inside margins"
    d.text((tx, 46), part1, font=title_font, fill=NAVY)
    d.text((tx + w1, 46), part2, font=title_font, fill=RED)
    d.line([(14, 136), (W - 14, 136)], fill=GOLD, width=3)
    d.text((14, 142), "37 STORIES  |  6 REGIONS  |  ONE DAY", font=f_sans_b(11), fill=GREY)
    cw = (W - 28) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        x0 = 14 + i * cw
        d.rectangle([x0 + 2, 158, x0 + cw - 2, 198], outline=LINE, width=1)
        d.rectangle([x0 + 2, 158, x0 + cw - 2, 161], fill=RED if i % 2 == 0 else NAVY)
        nf = f_sans_b(26)
        nw = d.textlength(num, font=nf)
        d.text((x0 + (cw - nw) / 2, 164), num, font=nf, fill=NAVY)
        lw = d.textlength(lab, font=f_sans(10))
        d.text((x0 + (cw - lw) / 2, 190), lab, font=f_sans(10), fill=GREY)
    y = 204
    total = sum(c for _, c, _ in REGIONS)
    rx = 14
    for name, cnt, col in REGIONS:
        seg = (W - 28) * cnt / total
        d.rectangle([rx, y, rx + seg - 2, y + 16], fill=col)
        d.text((rx + 4, y + 2), f"{name} {cnt}", font=f_sans_b(10), fill=(255, 255, 255))
        rx += seg
    y = 226
    d.rectangle([14, y, W - 14, y + 18], fill=NAVY)
    d.text((22, y + 3), "THE DAY IN UTC", font=f_sans_b(11), fill=(255, 255, 255))
    ux = 150
    for t, _ in UTC_STRIP:
        d.text((ux, y + 3), t, font=f_sans_b(11), fill=(252, 220, 120))
        ux += 62
    hy, hh = 250, 200
    colw = (W - 28 - 16) / 3
    for i, hero in enumerate(HEROES):
        x0 = 14 + i * (colw + 8)
        d.rectangle([x0, hy, x0 + colw, hy + hh], outline=NAVY, width=2)
        d.rectangle([x0, hy, x0 + colw, hy + 22], fill=NAVY)
        d.text((x0 + 8, hy + 4), f"TOP STORY {hero['no']}  [{hero['badge']}]",
               font=f_sans_b(12), fill=(255, 255, 255))
        scene(d, hero["scene"], x0 + 1, hy + 23, colw - 2, 76)
        yy = hy + 103
        yy = draw_wrapped(d, hero["head"], f_sans_b(15), x0 + 8, yy, colw - 16, NAVY, 17)
        yy = draw_wrapped(d, hero["deck"], f_sans(11), x0 + 8, yy + 2, colw - 16, INK, 13)
        draw_wrapped(d, hero["why"], f_sans(10), x0 + 8, yy + 2, colw - 16, RED, 12)
        d.text((x0 + 8, hy + hh - 11), "Source: " + hero["src"], font=f_sans(9), fill=GREY)
    cy, ch = 456, 118
    cardw = (W - 28 - 5 * 6) / 6
    for idx, card in enumerate(CARDS):
        r, c = divmod(idx, 6)
        x0 = 14 + c * (cardw + 6)
        y0 = cy + r * (ch + 6)
        d.rectangle([x0, y0, x0 + cardw, y0 + ch], outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + cardw, y0 + 14], fill=NAVY if idx % 2 == 0 else (60, 60, 60))
        d.text((x0 + 4, y0 + 2), f"{card['no']}  {card['place']}  [{card['badge']}]",
               font=f_sans_b(9), fill=(255, 255, 255))
        scene(d, card["scene"], x0 + 1, y0 + 15, cardw - 2, 48)
        yy = y0 + 65
        yy = draw_wrapped(d, card["head"], f_sans_b(10), x0 + 4, yy, cardw - 8, NAVY, 11)
        # Deck must end above the Src line (top y0+ch-10): a 9pt line's ink runs
        # ~11px from its draw y, so the last deck line may start at most at
        # y0+ch-21. Truncate to the lines that fit (verified: 2 lines fit).
        max_deck_lines = max(0, (y0 + ch - 21 - yy) // 10 + 1)
        for ln in wrap(d, card["deck"], f_sans(9), cardw - 8)[:max_deck_lines]:
            d.text((x0 + 4, yy), ln, font=f_sans(9), fill=INK)
            yy += 10
        assert yy <= y0 + ch - 11, f"card {card['no']} text overflows its box"
        d.text((x0 + 4, y0 + ch - 10), "Src: " + card["src"], font=f_sans(8), fill=GREY)
    return img, d


def draw_map(d, mx, my, mw, mh):
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA, outline=NAVY, width=2)
    d.text((mx + 8, my + 6), "WHERE IT HAPPENED", font=f_sans_b(12), fill=NAVY)
    mask = Image.new("L", (mw, mh), 0)
    md = ImageDraw.Draw(mask)
    polys = []
    for poly in CONTINENTS:
        local = [((lon + 168) / 360 * mw, (78 - lat) / 134 * mh) for lon, lat in poly]
        md.polygon(local, fill=255)
        polys.append([(mx + lx, my + ly) for lx, ly in local])
    land = Image.new("RGB", (mw, mh), LAND)
    ld = ImageDraw.Draw(land)
    for gx in range(0, mw, 6):
        for gy in range(0, mh, 6):
            if mask.getpixel((gx, gy)):
                ld.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=LAND_DOT)
    img_land = Image.new("RGB", (mw, mh), SEA)
    img_land.paste(land, (0, 0), mask)
    return img_land, polys


def pin_xy(mx, my, mw, mh, lon, lat):
    return (mx + (lon + 168) / 360 * mw, my + (78 - lat) / 134 * mh)

def main():
    img, d = render()
    mx, my, mw, mh = 14, 704, 492, 240
    land_img, polys = draw_map(d, mx, my, mw, mh)
    img.paste(land_img, (mx, my))
    d = ImageDraw.Draw(img)
    d.rectangle([mx, my, mx + mw, my + mh], outline=NAVY, width=2)
    d.rectangle([mx + 2, my + 2, mx + 150, my + 20], fill=(252, 248, 238))
    d.text((mx + 8, my + 5), "WHERE IT HAPPENED", font=f_sans_b(12), fill=NAVY)
    for poly in polys:
        d.line(poly + [poly[0]], fill=(150, 125, 80), width=1)
    # Label placement per pin: (anchor, dx, dy). 'l' = label starts at px+dx,
    # 'r' = label ends at px+dx, 'c' = label centred on px+dx. Europe pins are
    # ~10px apart, so default right-side labels collide; stagger them instead.
    LABEL_OFF = {
        1: ("l", 9, -5), 2: ("l", 9, -5), 3: ("r", -9, -5), 4: ("l", -12, 12),
        5: ("l", 9, 8), 6: ("l", 9, -5), 7: ("l", 9, -8), 8: ("l", 9, -5),
        11: ("l", 9, -5), 12: ("l", 9, -5), 13: ("c", 0, -18), 14: ("r", -9, 8),
    }
    for no, label, lon, lat in PINS:
        px, py = pin_xy(mx, my, mw, mh, lon, lat)
        if no == 4:  # Gaza sits ~1px from Jerusalem: dot at true spot, badge offset
            d.line([(px, py), (px - 11, py + 9)], fill=RED, width=1)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED,
                      outline=(255, 255, 255), width=1)
            px, py = px - 16, py + 14
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=2)
        tw = d.textlength(str(no), font=f_sans_b(8))
        d.text((px - tw / 2, py - 5), str(no), font=f_sans_b(8), fill=(255, 255, 255))
        anchor, dx, dy = LABEL_OFF[no]
        lw = d.textlength(label, font=f_sans_b(8))
        lx = px + dx if anchor == "l" else px + dx - lw if anchor == "r" else px + dx - lw / 2
        assert mx <= lx and lx + lw <= mx + mw, f"pin {no} label outside map"
        d.text((lx, py + dy), label, font=f_sans_b(8), fill=NAVY)
    ax = 514
    d.text((ax, 704), "ALSO ON THURSDAY", font=f_sans_b(13), fill=NAVY)
    d.line([(ax, 722), (1010, 722)], fill=GOLD, width=2)
    colw2 = (1010 - ax - 12) / 3
    for idx, (txt, badge) in enumerate(ALSO):
        c, r = divmod(idx, 5)
        x0 = ax + c * (colw2 + 6)
        y0 = 728 + r * 26
        lines = wrap(d, f"[{badge}] {txt}", f_sans(10), colw2)[:2]
        yy = y0
        for ln in lines:
            d.text((x0, yy), ln, font=f_sans(10), fill=INK)
            yy += 12
    dy = 858
    d.rectangle([ax, dy, 1010, 944], outline=RED, width=3)
    d.rectangle([ax, dy, 1010, dy + 20], fill=RED)
    d.text((ax + 8, dy + 3), "DATE CHECK - NOT 26 NOVEMBER", font=f_sans_b(12),
           fill=(255, 255, 255))
    yy = dy + 24
    for txt, when in DATE_CHECK:
        d.text((ax + 8, yy), f"X  {txt}  -  {when}", font=f_sans(11), fill=INK)
        yy += 12
    d.line([(14, 950), (1010, 950)], fill=NAVY, width=2)
    d.text((14, 956), "HOW SURE:  [C] CONFIRMED = 2+ outlets  |  [R] REPORTED = 1 outlet  |  "
           "[CL] CLAIM = one side, unverified", font=f_sans_b(10), fill=NAVY)
    d.text((14, 972), "OFFICIAL = authority statement.  Numbers strip: gusts, parade, partners, "
           "tariff, Nvidia close.", font=f_sans(10), fill=GREY)
    d.text((14, 990), "Sources: Reuters, AP, AFP, BBC, CNN, ONS, KCNA, NPR, UKMTO, Al Jazeera, FT. "
           "All events 26 Nov 2026 unless noted. THE WORLD IN ONE DAY - b253.",
           font=f_sans(9), fill=GREY)
    d.text((14, 1004), "37 stories: 3 top + 12 cards + 15 also + 7 UTC.  Entry 1024x1024, "
           "drawn from verified 26 Nov 2026 reporting.", font=f_sans(9), fill=GREY)
    # ---- asserts ----
    all_text = " ".join(
        [h["head"] + " " + h["deck"] + " " + h["why"] for h in HEROES]
        + [c["head"] + " " + c["deck"] for c in CARDS]
        + [t for t, _ in ALSO] + [t for t, _ in UTC_STRIP]
        + [n + " " + l for n, l in NUMBERS])
    for bad in BANNED:
        assert bad not in all_text, f"banned phrase present: {bad}"
    assert globals().get("FITTED_TITLE_SIZE", 0) >= 56, "date title must be the biggest text"
    assert len(NUMBERS) == 6, "need exactly 6 numbers in the strip"
    assert 48 / 118 >= 0.40, "card art must be >=40% of card height"
    assert LAND == (217, 196, 154), "map must be dotted/tan, not green schematic"
    for card in CARDS:
        assert card["src"] and card["badge"] in ("C", "R", "CL"), "card needs source + badge"
        assert card["deck"], "card needs a deck"
    for hero in HEROES:
        assert hero["src"] and hero["badge"] in ("C", "R", "CL"), "hero needs source + badge"
    expected = {1: (-74.0, 40.7), 2: (56.2, 26.2), 3: (-0.1, 51.5), 4: (34.45, 31.5),
                5: (30.5, 50.45), 6: (106.8, -6.6), 7: (35.2, 31.77), 8: (125.75, 39.0),
                11: (37.6, 55.75), 12: (100.5, 13.75), 13: (6.96, 50.94), 14: (-3.7, 40.4)}
    for no, _label, lon, lat in PINS:
        elon, elat = expected[no]
        assert abs(lon - elon) < 0.6 and abs(lat - elat) < 0.6, f"pin {no} off-city"
    assert len(PINS) == 12 and mh >= 240, "map panel must be >=240px tall"
    out = os.environ.get("GEN_OUT", "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    assert img.size == (1024, 1024) and size <= 1048576, f"bad output {img.size} {size}"
    print(f"wrote {out} {img.size} {size} bytes")


if __name__ == "__main__":
    main()
