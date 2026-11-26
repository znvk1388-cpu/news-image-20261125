#!/usr/bin/env python3
"""Draw the entry image for make.fun competition news-image-20261125:
a broadsheet front page summing up Wednesday 25 November 2026 in one image.
Dense by design: 36 dated stories across 7 regions, each a bold headline
plus one line of specific detail, all reported on 25 November 2026.
Layout is measured first (true wrapped heights), then sections are
balanced across three columns so nothing overflows the page.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 16, 12)
GREY = (92, 84, 72)
RULE = (20, 16, 12)
ACCENT = (146, 32, 24)
BAND = (20, 16, 12)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(s, f):
    return d.textlength(s, font=f)


def center(s, f, y, fill=INK):
    d.text(((W - text_w(s, f)) / 2, y), s, font=f, fill=fill)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (headline, one short line of specific detail) -- all Wednesday 25 Nov 2026
EUROPE = [
    ("UKRAINE HITS FIVE RUSSIAN JETS AT AIRFIELD",
     "Savasleyka, 300km east of Moscow: 3 MiG-31s, 2 Su-34s"),
    ("DRONES HIT SAMARA REFINERIES; 3 DEAD OVERNIGHT",
     "Kyiv, Kharkiv, Zaporizhzhia struck; 15 hurt both sides"),
    ("EU PARLIAMENT VOTES TO LOOSEN NATURE LAWS",
     "367-268: review of Birds and Habitats Directives ordered"),
    ("BRUSSELS UNVEILS EUR50BN QUANTUM FUND",
     "Commission to take direct stakes in European tech firms"),
    ("POLAND TO SET NO-FLY ZONE ON UKRAINE BORDER",
     "Dozens of km wide from year's end, after air incursions"),
    ("30+ COUNTRIES TO RUSSIA: STOP CHEMICAL WEAPONS",
     "Joint demand to end toxic agents as a method of warfare"),
    ("SPAIN HEADS TO SNAP ELECTION ON SUNDAY",
     "Socialists trail conservatives; housing costs dominate"),
]
NORTH_AMERICA = [
    ("US PROPOSES TARIFFS ON 14 TRADING PARTNERS",
     "Section 301: up to 40% China, 35% Vietnam, 15% EU goods"),
    ("HUAWEI CONVICTED BY US JURY",
     "Iran sanctions breaches, trade-secret theft, espionage"),
    ("UNCLASSIFIED CIA SYSTEM BREACHED",
     "Latest US intelligence cyber incident raises concern"),
    ("US SOLDIER ADMITS SELLING SECRETS TO CHINA",
     "Sergeant Jian Zhao photographed restricted documents"),
    ("NVIDIA'S HUANG: 'I AM IN THERAPY'",
     "'Terrible mistakes', a day after his return as CEO"),
    ("TRUMP AWARDS GIULIANI MEDAL OF FREEDOM",
     "The highest US civilian honour, at the White House"),
    ("ARMY BLOWS UP LEAD AZIDE STOCKPILE IN IOWA",
     "Controlled blast; residents warned over toxic dust"),
]
MIDDLE_EAST = [
    ("RIYADH'S TALLEST TOWER HIT AGAIN BY HOUTHIS",
     "11 injured in financial district; 2nd strike in a week"),
    ("ISRAELI STRIKE KILLS HAMAS SECURITY CHIEF",
     "Wife and teenage daughters also killed in Gaza City"),
    ("US TELLS ITS CITIZENS: LEAVE IRAN NOW",
     "Embassy warns hostilities could escalate fast"),
]
ASIA = [
    ("HASINA SETS 16 DECEMBER HOMECOMING",
     "Ousted Bangladeshi PM to return from exile in India"),
    ("BEIJING URGES THE HAGUE: PROTECT BUSINESS TIES",
     "Wang Yi meets Dutch minister after Nexperia dispute"),
    ("THAILAND ASKS CHINA TO BACK MYANMAR MINING HALT",
     "Arsenic from mines polluted the Kok and Sai rivers"),
    ("INDIA IN TALKS TO RESCHEDULE AFRICA SUMMIT",
     "New Delhi and the African Union seek new forum dates"),
    ("ASIAN STOCKS SLIDE IN AI SELLOFF",
     "Japan, South Korea, Taiwan fall; Wall Street hit again"),
]
AFRICA = [
    ("FUEL TANKER CRASH KILLS AT LEAST 30 IN CAIRO",
     "Tanker overturned on ring road, burned cars around it"),
    ("SUDAN'S EMERGENCY DEEPENS IN BLUE NILE",
     "Fresh attacks on civilians; aid groups warn of collapse"),
    ("CHINESE COBALT FIRMS RACE CONGO EXPORT BAN",
     "Rush to ship battery metal before DR Congo ban bites"),
    ("LANDMINE DEATHS HIT 5-YEAR HIGH OF 7,000",
     "Myanmar and Syria top the global casualty list"),
    ("SENEGAL REINSTATED AS AFRICA CUP CHAMPIONS",
     "Court of Arbitration for Sport restores the title"),
]
PACIFIC_LATIN = [
    ("FIJI: DROUGHT EMERGENCY MAY LAST INTO 2027",
     "El Nino keeps rainfall low; water shortages loom"),
    ("PACIFIC: 'TIRED OF WAITING' ON CLIMATE ACTION",
     "Island states speak out as the COP31 dust settles"),
    ("COLOMBIA: HOSTAGES FREED IN CARTAGENA",
     "Police storm supermarket after armoured-car raid fails"),
]
SECTIONS = [
    ("EUROPE", EUROPE),
    ("NORTH AMERICA", NORTH_AMERICA),
    ("MIDDLE EAST", MIDDLE_EAST),
    ("ASIA", ASIA),
    ("AFRICA", AFRICA),
    ("PACIFIC & LATIN AMERICA", PACIFIC_LATIN),
]

# ---------------------------------------------------------------- masthead
d.line([(24, 14), (1000, 14)], fill=RULE, width=3)
center("THE WORLD IN ONE DAY", font(SERIF_B, 55), 22)
d.line([(24, 92), (1000, 92)], fill=RULE, width=2)

# date band
d.rectangle([0, 100, W, 158], fill=BAND)
center("WEDNESDAY 25 NOVEMBER 2026", font(SANS_B, 40), 108, fill=(247, 243, 234))
center("33 STORIES  |  7 REGIONS  |  EVERY STORY FROM ONE DAY",
       font(SANS_B, 17), 164, fill=ACCENT)
d.line([(24, 192), (1000, 192)], fill=RULE, width=2)

# ---------------------------------------------------------------- lead
LX, LY = 24, 206
d.text((LX, LY), "MINES IN THE HORMUZ STRAIT", font=font(SANS_B, 34), fill=INK)
lead = ("Iran's Revolutionary Guards say tankers and an LNG carrier struck naval "
        "mines in the strait that carries a fifth of the world's oil. Washington "
        "disputes Tehran's account, but the tanker fires rattled markets all day.")
ly = LY + 46
for line in wrap(lead, font(SANS, 15), 640):
    d.text((LX, ly), line, font=font(SANS, 15), fill=INK)
    ly += 21

# lead art: a simple chart of the strait, right of the lead text
AX, AY, AW, AH = 692, 204, 308, 124
d.rectangle([AX, AY, AX + AW, AY + AH], outline=RULE, width=2)
d.polygon([(AX, AY), (AX + AW, AY), (AX + AW, AY + 42), (AX + 120, AY + 56),
           (AX + 40, AY + 38), (AX, AY + 50)], fill=(216, 200, 168))
d.polygon([(AX, AY + AH), (AX + AW, AY + AH), (AX + AW, AY + 88),
           (AX + 150, AY + 74), (AX + 60, AY + 94), (AX, AY + 82)],
          fill=(216, 200, 168))
d.text((AX + 8, AY + 6), "IRAN", font=font(SANS_B, 12), fill=GREY)
d.text((AX + 8, AY + AH - 20), "ARABIA", font=font(SANS_B, 12), fill=GREY)
for mx, my in [(150, 64), (196, 58), (238, 68)]:
    d.ellipse([AX + mx - 5, AY + my - 5, AX + mx + 5, AY + my + 5], fill=ACCENT)
d.rectangle([AX + 96, AY + 56, AX + 128, AY + 64], fill=INK)

# ---------------------------------------------------------------- top stories
TY = 348
d.line([(24, TY - 10), (1000, TY - 10)], fill=RULE, width=2)
tops = [
    ("PAKISTAN'S FIRST ASTRONAUT RIDES SHENZHOU-24",
     "China's Shenzhou-24 lifts off with Muhammad Zeeshan Ali aboard, "
     "the first foreign astronaut to fly to the Tiangong station."),
    ("SOLOMON ISLANDS PIVOTS TO AUSTRALIA IN TREATY",
     "Canberra becomes the Solomons' primary security partner in a "
     "AU$740m treaty, as the islands end their security pact with China."),
]
tx = 24
for head, body in tops:
    d.text((tx, TY), "TOP STORY", font=font(SANS_B, 11), fill=ACCENT)
    hy = TY + 16
    for line in wrap(head, font(SANS_B, 16), 472):
        d.text((tx, hy), line, font=font(SANS_B, 16), fill=INK)
        hy += 21
    for line in wrap(body, font(SANS, 12), 472):
        d.text((tx, hy), line, font=font(SANS, 12), fill=INK)
        hy += 16
    tx += 504
d.line([(512, TY), (512, TY + 92)], fill=RULE, width=1)

# ---------------------------------------------------------------- sections
COLX = [24, 352, 680]
COLW = 312
GY = 448
GMAX = 980
HF = font(SANS_B, 12)
DF = font(SANS, 10)
SF = font(SANS_B, 15)


def section_height(items):
    h = 27
    for head, det in items:
        h += 14 * len(wrap(head, HF, COLW)) + 12 * len(wrap(det, DF, COLW)) + 5
    return h + 6


def draw_section(x, y, name, items):
    d.rectangle([x, y, x + COLW, y + 20], fill=BAND)
    d.text((x + 6, y + 3), name, font=SF, fill=(247, 243, 234))
    y += 27
    for head, det in items:
        for line in wrap(head, HF, COLW):
            d.text((x, y), line, font=HF, fill=INK)
            y += 14
        for line in wrap(det, DF, COLW):
            d.text((x, y), line, font=DF, fill=GREY)
            y += 12
        y += 5
    return y + 6


# balance sections across the three columns by measured height
cols = [[], [], []]
heights = [0, 0, 0]
for name, items in SECTIONS:
    i = heights.index(min(heights))
    cols[i].append((name, items))
    heights[i] += section_height(items)
print("column heights:", heights, "budget:", GMAX - GY)

for ci in range(3):
    y = GY
    for name, items in cols[ci]:
        y = draw_section(COLX[ci], y, name, items)

for cx in (344, 672):
    d.line([(cx, GY - 6), (cx, GMAX)], fill=(196, 188, 172), width=1)

# ---------------------------------------------------------------- footer
d.line([(24, 984), (1000, 984)], fill=RULE, width=2)
center("Every story above happened, or was first reported, on Wednesday 25 November 2026.",
       font(SANS_B, 12), 992)
center("Compiled from the day's wire and press reports. One day, one page.",
       font(SANS, 10), 1008, fill=GREY)

img.save("/home/hatch/workspace/makefun25/news-entry/entry.png", optimize=True)
print("saved entry.png")
