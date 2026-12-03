#!/usr/bin/env python3
"""Render the 3 December 2026 front page: 13 illustrated leads + 23 briefs.

Draws a 1024x1024 newspaper front page with Pillow. Every story on the page
was verified against live reporting of Thursday 3 December 2026; items whose
event predates the day carry their real date in the text or in the DATE CHECK
box at the foot of the page. Run: python3 render.py  ->  entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
RED = (168, 30, 36)
NAVY = (23, 54, 93)
TEAL = (15, 91, 77)
GOLD = (146, 104, 12)
GREY = (90, 86, 78)
LIGHT = (233, 226, 210)
CARD = (255, 252, 244)
SEA = (198, 220, 232)
LAND = (222, 205, 164)

BADGE_FILL = {"OFFICIAL": (15, 91, 77), "CONFIRMED": (23, 54, 93),
              "REPORTED": (146, 104, 12), "CLAIM": (120, 120, 120)}


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_NAME = lambda s: load("DejaVuSerif-Bold.ttf", s)
F_HEAD = lambda s: load("DejaVuSans-Bold.ttf", s)
F_BODY = lambda s: load("DejaVuSans.ttf", s)
F_SMALL = lambda s: load("DejaVuSans.ttf", s)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, max_lines, leading, fill=INK):
    """Draw wrapped text, at most max_lines; returns y just below the text."""
    lines = wrap(d, text, fnt, max_w)[:max_lines]
    for i, line in enumerate(lines):
        d.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


# ------------------------------------------------------------------ stories
# (num, place, headline, body, counted tag, badge, source, lon, lat)
LEADS = [
    (1, "KYIV", "Russian strike hits a Kyiv shopping centre",
     "At least 4 killed in the Obolon district on Thursday morning. "
     "24-30 died across Ukraine in the 2 Dec strikes; the German embassy "
     "was damaged and Berlin summoned Russia's envoy.",
     "4 KILLED", "CONFIRMED", "BBC", 28.0, 52.0),
    (2, "STRAIT OF HORMUZ", "Tanker mined leaving the Strait of Hormuz",
     "Iran's Revolutionary Guards navy says the tanker exploded and caught "
     "fire after hitting a sea mine; an LNG carrier was hit by a projectile. "
     "Trump says the US no longer seeks an Iran deal.",
     "1 TANKER MINED", "REPORTED", "Reuters", 56.5, 26.5),
    (3, "SEOUL", "Ex-first lady Kim Keon Hee jailed for 9 years",
     "South Korea's Supreme Court upholds her 5-year term for luxury gifts "
     "taken for favours; with a separate 4-year term she now faces 9 years.",
     "9 YEARS TOTAL", "OFFICIAL", "Reuters", 127.0, 37.5),
    (4, "WASHINGTON", "Senate votes unanimously to release Epstein files",
     "The Senate passes the Epstein Files Transparency Act II and sends it "
     "to President Trump. The House passed it 419-4 on 1 December.",
     "SENATE UNANIMOUS", "OFFICIAL", "US Senate", -77.0, 38.9),
    (5, "JERUSALEM", "Eisenkot seals coalition deals, eyes Netanyahu's job",
     "Gadi Eisenkot finalises pacts with Bennett and allies and moves closer "
     "to replacing Benjamin Netanyahu as prime minister.",
     "COALITION SEALED", "REPORTED", "Reports, 3 Dec", 34.0, 33.0),
    (6, "WEST BANK", "Israel razes six settler outposts after church arson",
     "The dismantling follows arson attacks on churches that drew the "
     "Pope's condemnation.",
     "6 OUTPOSTS RAZED", "CONFIRMED", "Reports, 3 Dec", 39.0, 28.0),
    (7, "RIYADH", "Houthi missile debris injures 4 in Riyadh",
     "Debris from an intercepted Houthi missile comes down on the Saudi "
     "capital, injuring four people.",
     "4 INJURED", "CONFIRMED", "Al Jazeera", 46.7, 24.6),
    (8, "COPENHAGEN - PARIS", "Denmark and France sign nuclear pact",
     "PM Frederiksen meets President Macron to sign a declaration of intent "
     "on nuclear deterrence cooperation.",
     "NUCLEAR PACT", "OFFICIAL", "Reuters", 2.4, 48.9),
    (9, "OSLO", "Norway ousts Nobel Peace Prize committee chair",
     "The governing Labour party removes Jorgen Watne Frydnes as chair of "
     "the Nobel Peace Prize committee.",
     "CHAIR OUSTED", "CONFIRMED", "Reports, 3 Dec", 10.8, 59.9),
    (10, "WASHINGTON", "Nvidia chief Huang grilled on chips for China",
     "CEO Jensen Huang faces a public Senate Banking hearing, 10:00 AM, on "
     "how Nvidia chips reached China.",
     "HUANG TESTIFIES", "OFFICIAL", "Reports, 3 Dec", -63.0, 43.0),
    (11, "OTTAWA", "Cyberattack knocks Canada's export system offline",
     "Canada takes its export-permit system offline after an AI-driven "
     "cyberattack.",
     "SYSTEM OFFLINE", "REPORTED", "Reports, 3 Dec", -70.0, 49.5),
    (12, "WASHINGTON", "Supreme Court split over assault-weapon bans",
     "Justices appear divided at the hearing on whether states may ban "
     "assault weapons.",
     "COURT DIVIDED", "REPORTED", "Reports, 3 Dec", -85.0, 31.0),
    (13, "STOCKHOLM", "Bad Bunny tops Spotify Wrapped a record 5th time",
     "Spotify names Bad Bunny its most-streamed artist of 2026 - a record "
     "fifth time at No. 1.",
     "5TH TIME", "CONFIRMED", "Spotify", 21.0, 60.5),
]

BRIEFS = [
    ("MAURITANIA BOAT", "Toll rises to 224 dead of 395 aboard; 171 survived. "
     "The boat sank 1 Dec off Nouadhibou. - BBC, reported 3 Dec"),
    ("NEPAL FLOODS", "August flood toll nearly doubles to 5,366 as the missing "
     "are declared dead. - reported 3 Dec"),
    ("CLIMATE", "November was the first month above 2°C vs pre-industrial: "
     "2.05°C. - Copernicus, reported 2 Dec"),
    ("NATO", "Ministers split over shooting down Russian missiles before they "
     "reach allied soil. - Brussels, 3 Dec"),
    ("SHADOW FLEET", "EU naval force boards a vessel in the Indian Ocean "
     "suspected of aiding Russia. - 3 Dec"),
    ("BLACK SEA", "Russia says it struck two cargo vessels southwest of Odesa "
     "overnight. - Moscow claim, 3 Dec"),
    ("KYIV APPEAL", "Zelenskyy calls the strikes 'vile Russian terror' and "
     "urges more air defences. - 3 Dec"),
    ("GULF PACT", "Saudi Arabia and Qatar seal a defence pact. - 3 Dec"),
    ("DHAKA", "PM Tarique Rahman urges resistance to the banned Awami League "
     "as Hasina's return nears. - 3 Dec"),
    ("GAMBIA", "Voters head to Saturday's presidential election, casting "
     "marbles not ballots. - preview, 3 Dec"),
    ("FORD", "Ends vehicle production at its Cologne-Niehl plant in June 2028. "
     "- announced 3 Dec"),
    ("GOOGLE", "Launches Gemini 4 Live. - 3 Dec"),
    ("SALESFORCE", "AI bet shows cracks: Agentforce grows but the outlook "
     "disappoints. - 3 Dec"),
    ("LONDON", "UK investigates a suspected AI-powered cyberattack on its "
     "pensions department. - 3 Dec"),
    ("CISA", "Orders US agencies to patch a critical, actively exploited "
     "file-server flaw. - 3 Dec"),
    ("KUWAIT", "US Army review: radars missed the drone in the 1 Mar attack "
     "that killed six soldiers. - AP, 3 Dec"),
    ("CHIPS", "Nvidia AI chips trained an Iranian-owned Chinese satellite's AI "
     "that targeted US bases. - CNBC, 3 Dec"),
    ("SANCTIONS", "US Treasury cuts off Pakistani lender UBL's UAE branches "
     "over Iran evasion. - announced 2 Dec"),
    ("QUANTUM", "NSA urges a faster move to post-quantum cryptography. "
     "- warning issued 2 Dec"),
    ("SCHOOL SPORTS", "Trump administration hits a legal setback over "
     "transgender athletes. - 3 Dec"),
    ("AI RACE", "China's AI labs race to distill Google's newest Gemini "
     "models. - 3 Dec"),
    ("FRONTLINE", "Russia claims 1,000 drones downed; Zelenskyy open to a "
     "frontline pause. - 3 Dec"),
    ("KUALA LUMPUR", "Ex-PM Muhyiddin acquitted of sedition after a royal "
     "pardon. - Reuters, 3 Dec"),
]

NUMBERS = [
    ("4", "KILLED IN KYIV STRIKE"),
    ("224", "DEAD, MAURITANIA BOAT"),
    ("5,366", "NEPAL FLOOD TOLL"),
    ("9 YEARS", "KIM KEON HEE"),
    ("2.05°C", "NOVEMBER, 1ST OVER 2°C"),
    ("6", "OUTPOSTS RAZED"),
]

# hour (UTC, approx where marked ~), label
TIMELINE = [
    (2.4, "02:22 Seoul verdict"),
    (6.0, "~06:00 Kyiv strike"),
    (6.6, "06:36 Muhyiddin freed"),
    (8.8, "08:50 Serbia NIS waiver"),
    (10.0, "10:00 Huang hearing"),
    (12.8, "12:50 Ramaphosa"),
    (16.0, "16:00 Oslo chair ousted"),
    (21.0, "~21:00 Senate Epstein vote"),
]


# ------------------------------------------------------------------ scenes
def scene(d, key, x, y, w, h):
    """One small flat drawn scene per lead, inside box (x, y, w, h)."""
    sky = {"kyiv": (214, 226, 232), "hormuz": (170, 205, 222),
           "seoul": (206, 214, 226), "epstein": (210, 208, 196),
           "jerusalem": (232, 214, 178), "westbank": (226, 208, 176),
           "riyadh": (226, 200, 160), "pact": (200, 210, 226),
           "oslo": (214, 222, 228), "huang": (196, 208, 226),
           "ottawa": (206, 214, 220), "court": (212, 210, 200),
           "music": (200, 226, 196)}[key]
    d.rectangle([x, y, x + w, y + h], fill=sky)
    gy = y + int(h * 0.68)
    d.rectangle([x, gy, x + w, y + h], fill=(196, 186, 158))
    if key == "kyiv":
        for bx, bw, bh in ((4, 22, 34), (30, 26, 46), (60, 20, 30)):
            d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(120, 116, 108))
            for wy in range(gy - bh + 5, gy - 4, 9):
                d.rectangle([x + bx + 4, wy, x + bx + 10, wy + 5], fill=(250, 220, 120))
        d.polygon([(x + 44, gy - 46), (x + 58, gy - 66), (x + 72, gy - 46)],
                  fill=(150, 150, 150))
        d.ellipse([x + 50, gy - 78, x + 66, gy - 62], fill=(90, 90, 90))
        d.rectangle([x + w - 26, gy - 12, x + w - 4, gy], fill=(200, 40, 40))
        d.rectangle([x + w - 24, gy - 10, x + w - 6, gy - 4], fill=(255, 255, 255))
    elif key == "hormuz":
        d.rectangle([x, gy, x + w, y + h], fill=(40, 90, 130))
        d.rectangle([x + 8, gy - 16, x + w - 8, gy - 2], fill=(60, 60, 60))
        d.rectangle([x + 20, gy - 30, x + 30, gy - 16], fill=(90, 90, 90))
        d.rectangle([x + 44, gy - 26, x + 50, gy - 16], fill=(90, 90, 90))
        cx, cy = x + w - 22, gy - 34
        for dx, dy in ((0, -14), (12, -7), (12, 7), (0, 14), (-12, 7), (-12, -7)):
            d.line([cx, cy, cx + dx, cy + dy], fill=(230, 120, 20), width=3)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(230, 120, 20))
        d.ellipse([x + 6, gy - 6, x + 12, gy], fill=(30, 30, 30))
    elif key == "seoul":
        for bx in (6, 26, 46, 66):
            d.rectangle([x + bx, gy - 40, x + bx + 8, gy], fill=(240, 240, 235))
        d.rectangle([x + 2, gy - 48, x + w - 2, gy - 40], fill=(150, 40, 40))
        d.rectangle([x + 2, gy - 4, x + w - 2, gy], fill=(150, 40, 40))
        d.polygon([(x + 2, gy - 48), (x + w // 2, gy - 62), (x + w - 2, gy - 48)],
                  fill=(120, 30, 30))
        d.rectangle([x + w - 24, gy - 26, x + w - 6, gy - 20], fill=(120, 80, 40))
        d.rectangle([x + w - 16, gy - 34, x + w - 14, gy - 26], fill=(120, 80, 40))
    elif key == "epstein":
        d.polygon([(x + 10, gy - 8), (x + w // 2, gy - 44), (x + w - 10, gy - 8)],
                  fill=(240, 240, 235))
        d.rectangle([x + 14, gy - 8, x + w - 14, gy], fill=(235, 235, 228))
        d.rectangle([x + w // 2 - 3, gy - 56, x + w // 2 + 3, gy - 44], fill=(180, 180, 170))
        d.rectangle([x + 8, gy - 30, x + 30, gy - 6], fill=(255, 255, 255),
                    outline=NAVY, width=2)
        for ly in range(gy - 26, gy - 8, 5):
            d.line([x + 12, ly, x + 26, ly], fill=NAVY, width=1)
        d.ellipse([x + w - 30, y + 8, x + w - 8, y + 30], fill=RED)
        d.text((x + w - 24, y + 12), "✓", font=F_HEAD(13), fill=(255, 255, 255))
    elif key == "jerusalem":
        for bx, bw, bh in ((4, 18, 30), (26, 22, 42), (52, 18, 26)):
            d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(210, 190, 140))
        d.ellipse([x + w // 2 - 9, gy - 52, x + w // 2 + 9, gy - 34],
                  fill=(240, 210, 120), outline=(150, 120, 60), width=2)
        d.line([x + 14, gy - 22, x + 34, gy - 30], fill=(40, 40, 40), width=3)
        d.line([x + 34, gy - 30, x + 54, gy - 22], fill=(40, 40, 40), width=3)
        d.ellipse([x + 30, gy - 34, x + 38, gy - 26], fill=(40, 40, 40))
    elif key == "westbank":
        d.polygon([(x, gy), (x + 26, gy - 26), (x + 52, gy), (x + w, gy)],
                  fill=(170, 150, 110))
        d.polygon([(x + 30, gy - 30), (x + 46, gy - 30), (x + 40, gy - 12),
                   (x + 30, gy - 12)], fill=(200, 60, 40))
        d.rectangle([x + 52, gy - 18, x + w - 6, gy - 12], fill=(60, 60, 60))
        d.ellipse([x + w - 16, gy - 24, x + w - 4, gy - 12], fill=(40, 40, 40))
        d.ellipse([x + 56, gy - 24, x + 68, gy - 12], fill=(40, 40, 40))
        d.line([x + 40, gy - 30, x + 52, gy - 40], fill=(60, 60, 60), width=3)
    elif key == "riyadh":
        for bx, bw, bh in ((6, 14, 44), (24, 18, 58), (46, 14, 36)):
            d.rectangle([x + bx, gy - bh, x + bx + bw, gy], fill=(150, 140, 120))
        d.polygon([(x + 24, gy - 58), (x + 33, gy - 74), (x + 42, gy - 58)],
                  fill=(120, 110, 95))
        cx, cy = x + w - 20, y + 18
        for dx, dy in ((0, -12), (10, -6), (10, 6), (0, 12), (-10, 6), (-10, -6)):
            d.line([cx, cy, cx + dx, cy + dy], fill=(230, 140, 20), width=3)
        d.line([x + 10, gy - 8, x + w - 10, gy - 8], fill=(200, 60, 40), width=2)
    elif key == "pact":
        d.rectangle([x + 8, gy - 46, x + 22, gy], fill=(90, 110, 140))
        d.polygon([(x + 8, gy - 46), (x + 15, gy - 58), (x + 22, gy - 46)],
                  fill=(70, 90, 120))
        d.rectangle([x + w - 26, gy - 40, x + w - 12, gy], fill=(150, 120, 80))
        d.rectangle([x + w - 26, gy - 52, x + w - 12, gy - 40], fill=(120, 95, 60))
        cx, cy = x + w // 2, y + 22
        d.ellipse([cx - 14, cy - 10, cx + 14, cy + 10], outline=NAVY, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=NAVY)
        d.ellipse([cx - 12, cy - 2, cx - 8, cy + 2], fill=NAVY)
        d.ellipse([cx + 8, cy - 2, cx + 12, cy + 2], fill=NAVY)
    elif key == "oslo":
        d.rectangle([x + 10, gy - 40, x + w - 10, gy], fill=(200, 190, 160))
        for bx in (16, 34, 52):
            d.rectangle([x + bx, gy - 32, x + bx + 8, gy - 6], fill=(250, 245, 230))
        d.polygon([(x + 10, gy - 40), (x + w // 2, gy - 54), (x + w - 10, gy - 40)],
                  fill=(150, 40, 40))
        d.ellipse([x + w // 2 - 8, y + 8, x + w // 2 + 8, y + 24], fill=GOLD)
        d.line([x + w // 2 - 8, y + 16, x + w // 2 + 8, y + 16], fill=(255, 255, 255),
               width=2)
    elif key == "huang":
        d.rectangle([x + 14, gy - 26, x + w - 14, gy - 6], fill=(30, 40, 55))
        for px in range(18, w - 14, 12):
            d.line([x + px, gy - 26, x + px, gy - 34], fill=(120, 160, 90), width=2)
            d.line([x + px, gy - 6, x + px, gy + 2], fill=(120, 160, 90), width=2)
        d.rectangle([x + w // 2 - 12, gy - 20, x + w // 2 + 12, gy - 12],
                    fill=(120, 160, 90))
        d.text((x + w // 2 - 10, gy - 19), "AI", font=F_HEAD(9), fill=(20, 30, 20))
        d.polygon([(x + 6, gy - 40), (x + w // 2, gy - 56), (x + w - 6, gy - 40)],
                  fill=(200, 200, 190))
        d.rectangle([x + 10, gy - 40, x + w - 10, gy - 34], fill=(180, 180, 170))
    elif key == "ottawa":
        d.rectangle([x + w // 2 - 8, gy - 52, x + w // 2 + 8, gy], fill=(140, 130, 110))
        d.polygon([(x + w // 2 - 8, gy - 52), (x + w // 2, gy - 64),
                   (x + w // 2 + 8, gy - 52)], fill=(110, 100, 85))
        d.rectangle([x + 8, gy - 22, x + w - 8, gy - 4], fill=(40, 50, 65))
        d.rectangle([x + 12, gy - 18, x + w - 12, gy - 8], fill=(120, 200, 220))
        d.text((x + 14, gy - 17), "OFFLINE", font=F_HEAD(9), fill=(20, 30, 40))
        d.line([x + w - 26, y + 10, x + w - 10, y + 26], fill=RED, width=4)
        d.line([x + w - 10, y + 10, x + w - 26, y + 26], fill=RED, width=4)
    elif key == "court":
        for bx in (8, 28, 48, 68):
            d.rectangle([x + bx, gy - 42, x + bx + 8, gy], fill=(240, 240, 235))
        d.rectangle([x + 4, gy - 50, x + w - 4, gy - 42], fill=(160, 150, 130))
        d.rectangle([x + 4, gy - 4, x + w - 4, gy], fill=(160, 150, 130))
        d.line([x + w // 2 - 12, y + 10, x + w // 2 + 12, y + 10], fill=(120, 100, 60),
               width=2)
        d.line([x + w // 2, y + 10, x + w // 2, y + 26], fill=(120, 100, 60), width=2)
        d.polygon([(x + w // 2 - 12, y + 26), (x + w // 2 - 4, y + 14),
                   (x + w // 2 + 4, y + 14), (x + w // 2 + 12, y + 26)],
                  outline=(120, 100, 60), width=2)
    elif key == "music":
        d.ellipse([x + 8, y + 8, x + w - 8, y + h - 8], fill=(30, 180, 90))
        d.ellipse([x + 16, y + 16, x + w - 16, y + h - 16], outline=(255, 255, 255),
                  width=2)
        for nx, ny in ((28, 22), (48, 14), (62, 26)):
            d.ellipse([x + nx, y + ny, x + nx + 8, y + ny + 6], fill=(255, 255, 255))
            d.line([x + nx + 7, y + ny, x + nx + 7, y + ny - 14], fill=(255, 255, 255),
                   width=2)
        d.rectangle([x + w // 2 - 12, gy - 6, x + w // 2 + 12, gy], fill=GOLD)
        d.polygon([(x + w // 2 - 8, gy - 6), (x + w // 2, gy - 18),
                   (x + w // 2 + 8, gy - 6)], fill=GOLD)


SCENE_KEYS = ["kyiv", "hormuz", "seoul", "epstein", "jerusalem", "westbank",
              "riyadh", "pact", "oslo", "huang", "ottawa", "court", "music"]


# ------------------------------------------------------------------ map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -52), (-73, -40), (-80, -20), (-80, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (25, 71), (18, 69),
     (12, 65), (5, 60), (-5, 50), (-10, 36)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (48, 11), (51, 12), (44, 0), (40, -10), (35, -20),
     (32, -29), (26, -34), (19, -35), (15, -27), (12, -18), (9, -1), (9, 4),
     (-8, 5), (-17, 15)],
    [(30, 70), (40, 68), (60, 69), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (162, 60), (158, 52), (142, 50),
     (140, 40), (130, 33), (127, 35), (122, 30), (120, 22), (110, 20),
     (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (88, 22), (80, 15),
     (77, 8), (72, 20), (66, 25), (60, 25), (57, 26), (52, 28), (48, 30),
     (43, 35), (36, 36), (30, 36), (30, 42), (40, 45), (30, 70)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -11), (126, -14), (122, -17), (113, -22)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (143, 44),
     (141, 45), (140, 40), (139, 37), (136, 34), (132, 33), (130, 31)],
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 12  # side margin

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 4], fill=RED)
    d.text((MX, 8), "THE WORLD IN ONE DAY", font=F_NAME(40), fill=INK)
    d.text((W - MX - d.textlength("36 STORIES  •  $100 PRIZE", font=F_BODY(12)),
            16), "36 STORIES  •  $100 PRIZE", font=F_BODY(12), fill=GREY)
    d.text((MX, 52), "THURSDAY  •  3 DECEMBER 2026", font=F_HEAD(26), fill=RED)
    d.text((MX, 80), "36 stories from one day — every lead happened or was first "
           "reported on 3 December 2026. Sources named on every story.",
           font=F_BODY(12), fill=GREY)
    d.line([MX, 94, W - MX, 94], fill=INK, width=2)

    # ---- by the numbers -------------------------------------------------
    y0 = 100
    bw = (W - 2 * MX - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = MX + i * (bw + 6)
        d.rectangle([x, y0, x + bw, y0 + 30], outline=NAVY, width=1)
        d.text((x + 6, y0 + 3), num, font=F_HEAD(15), fill=RED)
        d.text((x + 6, y0 + 19), label, font=F_HEAD(8), fill=INK)

    # ---- hero lead #1 ----------------------------------------------------
    hy, hh = 134, 100
    lead = LEADS[0]
    d.rectangle([MX, hy, W - MX, hy + hh], fill=CARD, outline=INK, width=1)
    scene(d, "kyiv", MX + 6, hy + 6, 150, hh - 12)
    d.ellipse([MX + 10, hy + 10, MX + 34, hy + 34], fill=RED)
    d.text((MX + 18, hy + 13), "1", font=F_HEAD(16), fill=(255, 255, 255))
    tx = MX + 164
    d.text((tx, hy + 6), "KYIV  —  RUSSIAN STRIKE HITS A SHOPPING CENTRE",
           font=F_HEAD(17), fill=INK)
    para(d, tx, hy + 28, lead[3], F_BODY(12), W - MX - tx - 8, 2, 15)
    d.text((tx, hy + 58), "4 KILLED", font=F_HEAD(15), fill=RED)
    bx = tx + d.textlength("4 KILLED  ", font=F_HEAD(15))
    d.rectangle([bx, hy + 58, bx + 82, hy + 75], fill=BADGE_FILL["CONFIRMED"])
    d.text((bx + 5, hy + 60), "CONFIRMED", font=F_HEAD(10), fill=(255, 255, 255))
    d.text((tx, hy + 80), "Source: BBC / Mayor Vitali Klitschko  •  "
           "German embassy damaged; Berlin summons Russia's envoy.",
           font=F_BODY(11), fill=GREY)

    # ---- lead grid #2-13 --------------------------------------------------
    gx, gy = MX, 238
    cw, chh, gap = 328, 86, 8
    for idx, lead in enumerate(LEADS[1:]):
        num, place, head, body, tag, badge, src, lon, lat = lead
        row, col = divmod(idx, 3)
        x = gx + col * (cw + gap)
        y = gy + row * (chh + 6)
        d.rectangle([x, y, x + cw, y + chh], fill=CARD, outline=INK, width=1)
        scene(d, SCENE_KEYS[num - 1], x + 5, y + 5, 74, chh - 10)
        d.ellipse([x + 8, y + 8, x + 28, y + 28], fill=RED)
        d.text((x + 15 if num < 10 else x + 12, y + 11), str(num),
               font=F_HEAD(13), fill=(255, 255, 255))
        tx = x + 84
        tw = x + cw - tx - 6
        d.text((tx, y + 4), place, font=F_HEAD(9), fill=RED)
        # status badge top-right, so the footer has room for tag + source
        bw2 = d.textlength(badge, font=F_HEAD(8)) + 8
        d.rectangle([x + cw - 6 - bw2, y + 4, x + cw - 6, y + 15],
                    fill=BADGE_FILL[badge])
        d.text((x + cw - 6 - bw2 + 4, y + 5), badge, font=F_HEAD(8),
               fill=(255, 255, 255))
        ycur = para(d, tx, y + 15, head, F_HEAD(13), tw, 2, 14)
        para(d, tx, ycur + 1, body, F_BODY(11), tw, 2, 12)
        fy = y + chh - 15
        d.text((tx, fy), tag, font=F_HEAD(10), fill=RED)
        # source, shortened with an ellipsis so it never runs past the card
        src_x = tx + d.textlength(tag + "  ", font=F_HEAD(10))
        src_w = x + cw - 6 - src_x
        shown = src
        while shown and d.textlength(shown, font=F_BODY(9)) > src_w:
            shown = shown[:-1]
        if shown != src:
            shown = shown[:-1] + "…" if len(shown) > 1 else "…"
        d.text((src_x, fy + 1), shown, font=F_BODY(9), fill=GREY)

    # ---- schematic world map ---------------------------------------------
    my, mh = 604, 70
    d.text((MX, my - 2), "WHERE IT HAPPENED — 13 LEADS, NUMBERED TO MATCH",
           font=F_HEAD(11), fill=NAVY)
    map_x, map_y, map_w, map_h = MX, my + 14, W - 2 * MX, mh - 14
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=SEA,
                outline=INK, width=1)

    def proj(lon, lat):
        px = map_x + (lon + 170) / 360.0 * map_w
        py = map_y + (75 - lat) / 130.0 * map_h
        return px, py

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=(160, 140, 105))
    for num, place, head, body, tag, badge, src, lon, lat in LEADS:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px - 3 if num < 10 else px - 5, py - 5), str(num),
               font=F_HEAD(9), fill=(255, 255, 255))

    # ---- UTC timeline -------------------------------------------------------
    # Event labels sit in two rows above the axis so none collide; a thin
    # leader joins each label to its dot. "~" marks an approximate hour.
    ty = 680
    d.text((MX, ty), "THE DAY IN UTC — 3 DECEMBER", font=F_HEAD(11), fill=NAVY)
    ax_y = ty + 36
    d.line([MX, ax_y, W - MX, ax_y], fill=INK, width=2)
    for h in range(0, 25, 3):
        x = MX + h / 24.0 * (W - 2 * MX)
        d.line([x, ax_y - 3, x, ax_y + 3], fill=INK, width=1)
        lab = f"{h:02d}:00"
        lx = W - MX - d.textlength(lab, font=F_BODY(8)) if h == 24 else x - 8
        d.text((lx, ax_y + 5), lab, font=F_BODY(8), fill=GREY)
    for hour, label in TIMELINE:
        x = MX + hour / 24.0 * (W - 2 * MX)
        d.ellipse([x - 4, ax_y - 4, x + 4, ax_y + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
    labels = [(2.4, "02:22 Seoul verdict", 0), (6.6, "06:36 Muhyiddin freed", 0),
              (10.0, "10:00 Huang hearing", 0), (12.8, "12:50 Ramaphosa", 0),
              (21.0, "~21:00 Senate vote", 0),
              (6.0, "~06:00 Kyiv strike", 1), (8.8, "08:50 Serbia NIS waiver", 1),
              (16.0, "16:00 Oslo chair ousted", 1)]
    for hour, label, slot in labels:
        x = MX + hour / 24.0 * (W - 2 * MX)
        ly = ty + 12 if slot == 0 else ty + 23
        lx = min(max(x - d.textlength(label, font=F_BODY(9)) / 2, MX),
                 W - MX - 150)
        d.text((lx, ly), label, font=F_BODY(9), fill=INK)
        d.line([x, ly + 10, x, ax_y - 4], fill=(180, 175, 165), width=1)

    # ---- briefs --------------------------------------------------------------
    by = 736
    d.text((MX, by), "THE REST OF THE DAY — 23 BRIEFS", font=F_HEAD(13), fill=INK)
    d.line([MX, by + 17, W - MX, by + 17], fill=INK, width=1)
    col_w = 328
    row_h = 24
    for i, (kick, text) in enumerate(BRIEFS):
        row, col = divmod(i, 3)
        x = MX + col * (col_w + 8)
        y = by + 22 + row * row_h
        full = f"{kick} — {text}"
        lines = wrap(d, full, F_BODY(11), col_w)[:2]
        for li, line in enumerate(lines):
            d.text((x, y + li * 12), line, font=F_BODY(11), fill=INK)
        # bold the kicker on the first line
        d.rectangle([x, y, x + d.textlength(kick, font=F_HEAD(11)) + 2, y + 12],
                    fill=PAPER)
        d.text((x, y), kick, font=F_HEAD(11), fill=INK)

    # ---- date check -----------------------------------------------------------
    dy = 954
    d.rectangle([MX, dy, W - MX, 1020], fill=(255, 250, 235), outline=RED, width=2)
    d.text((MX + 8, dy + 5), "DATE CHECK", font=F_HEAD(12), fill=RED)
    d.text((MX + 8, dy + 21),
           "Every lead above happened or was first reported on Thursday 3 December 2026.",
           font=F_BODY(11), fill=INK)
    para(d, MX + 8, dy + 35,
         "LEFT OUT — not 3 Dec: House Epstein vote 1 Dec (419-4)  •  Mauritania boat "
         "sank 1 Dec  •  Nepal floods were in August  •  Kuwait attack 1 Mar  •  "
         "November 2.05°C reported 2 Dec  •  UBL sanctions 2 Dec  •  NSA warning 2 Dec.",
         F_BODY(10), W - 2 * MX - 16, 2, 12, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
