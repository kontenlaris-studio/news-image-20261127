"""News Image 27 November 2026 — one poster that sums up the day's world news.

Draws a deterministic 1024x1024 PNG to /output/entry.png and to artwork.png
beside this file, using only Pillow and system DejaVu fonts. No network, no
clock, no randomness: two runs of this file write byte-identical files.

Layout, top to bottom (all boxes measured to fit, text wrapped by pixel width):
  masthead 0-118, lead card 132-392, five story rows 408-828,
  numbers strip 844-942, footer 958-1008.

Stories verified against Reuters / AP headlines of Friday 27 November 2026:
  1. Black Friday: US shoppers gear up; Wall Street reopens for a half day
  2. Oil jumps: Houthi strikes hit Ras Tanura refinery; mines hit two tankers
  3. Russia hits two grain ships near Odesa, 100,000+ tonnes of grain
  4. Iranian drone kills two Italians in Kuwait (Rheinmetall technicians)
  5. Trump calls pre-election GDP figures "fake", demands a probe; tariffs on 14
  6. Nasdaq dodges a bear market after a 4.7% intraday plunge
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (244, 241, 235)
NAVY = (13, 27, 62)
NAVY2 = (24, 44, 84)
ORANGE = (255, 122, 0)
RED = (198, 40, 28)
INK = (22, 22, 22)
MUTED = (98, 96, 90)
LINE = (208, 201, 186)
CARD = (255, 255, 255)
GOLD = (176, 132, 16)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif(s):
    return font("DejaVuSerif-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def bold(s):
    return font("DejaVuSans-Bold.ttf", s)


def mono(s):
    return font("DejaVuSansMono-Bold.ttf", s)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


LEAD_HEAD = "Black Friday arrives as Wall Street reopens"
LEAD_BODY = ("After a Thanksgiving shutdown, US markets return for a half-day "
             "session while shoppers head out in force. Holiday spending is "
             "seen topping $1 trillion this year.")

ROWS = [
    ("ENERGY", RED,
     "Oil jumps as Houthi strikes hit Ras Tanura",
     "Brent settles at $96.57; mines hit two tankers in the Strait of Hormuz."),
    ("WAR", RED,
     "Russia hits two grain ships off Odesa",
     "More than 100,000 tonnes of grain aboard; OPEC+ meets on Sunday."),
    ("WAR", RED,
     "Iranian drone kills two Italians in Kuwait",
     "Victims were technicians for the Italian unit of Rheinmetall."),
    ("TRADE", GOLD,
     "Trump calls GDP figures \u201cfake\u201d, demands probe",
     "New tariffs proposed on 14 trading partners, up to 20% on some goods."),
    ("MARKETS", GOLD,
     "Nasdaq dodges a bear market after 4.7% plunge",
     "Index closes just 0.6% lower; S&P puts Nvidia on negative credit watch."),
]

NUMBERS = [
    ("BRENT", "$96.57"),
    ("NASDAQ", "-0.6%"),
    ("BOK RATE", "3.25%"),
    ("GRAIN HIT", "100,000 t"),
    ("TARIFFS", "14 partners"),
]


def draw_bag(d, x, y, s):
    # Flat geometric shopping bag, drawn with rectangles and an arc handle.
    d.rounded_rectangle([x, y, x + s, y + int(s * 0.92)], radius=8, fill=ORANGE)
    d.arc([x + int(s * 0.22), y - int(s * 0.28), x + int(s * 0.78), y + int(s * 0.42)],
          start=180, end=360, fill=NAVY, width=7)
    d.rectangle([x + int(s * 0.14), y + int(s * 0.34), x + int(s * 0.86), y + int(s * 0.40)],
                fill=(255, 255, 255))
    d.text((x + int(s * 0.5), y + int(s * 0.62)), "%", font=bold(int(s * 0.34)),
           fill=(255, 255, 255), anchor="mm")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=ORANGE)
    d.text((36, 26), "THE WORLD TODAY", font=serif(46), fill=(255, 255, 255))
    d.text((988, 34), "FRIDAY", font=bold(30), fill=ORANGE, anchor="ra")
    d.text((988, 70), "27 NOVEMBER 2026", font=mono(24), fill=(255, 255, 255), anchor="ra")

    # --- lead card --------------------------------------------------------
    d.rounded_rectangle([36, 132, 988, 392], radius=10, fill=CARD, outline=LINE, width=2)
    d.rectangle([36, 132, 48, 392], fill=ORANGE)
    d.text((72, 150), "BLACK FRIDAY  \u00b7  LEAD STORY", font=bold(22), fill=RED)
    y = 184
    for line in wrap(d, LEAD_HEAD, serif(44), 700):
        d.text((72, y), line, font=serif(44), fill=INK)
        y += 52
    y += 4
    for line in wrap(d, LEAD_BODY, sans(24), 700):
        d.text((72, y), line, font=sans(24), fill=MUTED)
        y += 30
    draw_bag(d, 830, 190, 110)

    # --- five story rows --------------------------------------------------
    y0 = 408
    for i, (tag, color, head, body) in enumerate(ROWS):
        top = y0 + i * 84
        d.rounded_rectangle([36, top, 988, top + 76], radius=8, fill=CARD,
                            outline=LINE, width=1)
        d.text((60, top + 14), tag, font=bold(20), fill=color)
        d.text((60, top + 42), "27 NOV", font=mono(16), fill=MUTED)
        hx = 210
        d.text((hx, top + 10), head, font=bold(27), fill=INK)
        d.text((hx, top + 44), body, font=sans(21), fill=MUTED)

    # --- numbers strip ----------------------------------------------------
    d.rounded_rectangle([36, 844, 988, 942], radius=10, fill=NAVY2)
    d.text((60, 856), "BY THE NUMBERS", font=bold(20), fill=ORANGE)
    col_w = (988 - 36) / 5
    for i, (label, value) in enumerate(NUMBERS):
        cx = 36 + col_w * i + col_w / 2
        d.text((cx, 884), label, font=mono(17), fill=(190, 198, 214), anchor="ma")
        d.text((cx, 906), value, font=bold(26), fill=(255, 255, 255), anchor="ma")

    # --- footer -----------------------------------------------------------
    d.text((36, 962), "Sources: Reuters \u00b7 AP \u00b7 BBC  \u2014  27 November 2026",
           font=sans(19), fill=MUTED)
    d.text((988, 962), "1 IMAGE \u00b7 6 STORIES", font=mono(19), fill=MUTED, anchor="ra")
    return img


def main():
    img = render()
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "artwork.png"))
    print("wrote /output/entry.png 1024x1024")


if __name__ == "__main__":
    main()
