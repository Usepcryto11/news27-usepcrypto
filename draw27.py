#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news infographic (1024x1024, real text only)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 246, 240)
NAVY = (20, 38, 74)
NAVY_LIGHT = (38, 60, 105)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
GREY = (90, 90, 90)
RULE = (200, 196, 186)

f_title = ImageFont.truetype(BOLD, 46)
f_date = ImageFont.truetype(BOLD, 23)
f_kicker = ImageFont.truetype(BOLD, 15)
f_head = ImageFont.truetype(BOLD, 21)
f_body = ImageFont.truetype(REG, 17)
f_foot_head = ImageFont.truetype(BOLD, 15)
f_foot = ImageFont.truetype(REG, 15)


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("01", "BIGGEST PRISONER SWAP COMING",
     "US envoy Jared Kushner says the largest Russia-Ukraine prisoner swap of "
     "the war will happen \u201cshortly\u201d, before the holidays. Kyiv: a first stage "
     "of 1,000\u20131,500 each side in late November or early December."),
    ("02", "ZELENSKYY WARNS OF GRID ATTACK",
     "President Zelenskyy warns Russia could launch another major attack on "
     "Ukraine\u2019s power grid and essential services."),
    ("03", "MACY\u2019S PARADE POSTPONED",
     "The 100th Macy\u2019s Thanksgiving Day Parade moves to Saturday 28 November "
     "as a nor\u2019easter hits \u2014 the first weather postponement in its "
     "100-year history. Gusts of 50\u201360 mph; Philadelphia\u2019s parade is cancelled."),
    ("04", "EU SPLIT ON UKRAINE CASH",
     "EU leaders are split over financing Ukraine next year; a \u20ac45 billion "
     "bloc-backed loan is on the table as \u20ac1.7 trillion budget talks continue."),
    ("05", "GAZA STRIKES KILL 7",
     "Israeli strikes and artillery kill seven Palestinians in Gaza City, "
     "including the deputy education minister. Israel\u2019s Katz threatens an "
     "operation that could displace one million people."),
    ("06", "IRAQ SHUTS KURDISH BORDER",
     "The Iraqi government begins shutting down Kurdish-controlled border points."),
    ("07", "KIM EXPANDS NUKES",
     "Kim Jong Un reveals expanded use of North Korea\u2019s nuclear arsenal."),
    ("08", "CALIFORNIA WAVES",
     "Exceptional tides and waves nearly nine metres high strike the "
     "California shore."),
]

FOOTER = [
    "Serbia sets 27 December for early presidential elections.",
    "London Tube drivers begin eight consecutive days of winter strikes.",
    "Vietnam races to finish a US trade deal as 35% tariffs loom; Brazil condemns Trump\u2019s tariffs.",
    "Steelers release QB Aaron Rodgers after ten starts; Mason Rudolph to start vs Denver.",
    "Hong Kong marks one year since the devastating high-rise fire; Thai refinery blast injures 7.",
    "Black Friday: shoppers chase essentials as November discounts deepen.",
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 20), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255),
       anchor="ma")
d.text((W // 2, 74), "FRIDAY, 27 NOVEMBER 2026", font=f_date, fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 122], fill=GOLD)

# ---- Stories: 2 columns x 4 rows ----
top, bottom = 138, 858
col_w = (W - 2 * MARGIN - 28) // 2
row_h = (bottom - top) // 4
for i, (num, head, body) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x0 = MARGIN + col * (col_w + 28)
    y0 = top + row * row_h
    # red rule + number kicker
    d.rectangle([x0, y0, x0 + 46, y0 + 3], fill=RED)
    d.text((x0 + 56, y0 - 2), num, font=f_kicker, fill=RED)
    # headline
    head_lines = wrap(d, head, f_head, col_w)
    hy = y0 + 22
    for line in head_lines:
        d.text((x0, hy), line, font=f_head, fill=NAVY)
        hy += 26
    # summary
    by = hy + 6
    for line in wrap(d, body, f_body, col_w):
        d.text((x0, by), line, font=f_body, fill=INK)
        by += 22

# ---- Footer strip ----
d.rectangle([0, 872, W, H], fill=NAVY)
d.text((MARGIN, 884), "ALSO TODAY", font=f_foot_head, fill=GOLD)
fy = 908
for item in FOOTER:
    d.rectangle([MARGIN, fy + 5, MARGIN + 6, fy + 11], fill=GOLD)
    d.text((MARGIN + 16, fy), item, font=f_foot, fill=(235, 235, 235))
    fy += 19

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
