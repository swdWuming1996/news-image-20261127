#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news poster (1024x1024 PNG).

Fresh artwork for make.fun news-image-20261127. Stories verified by web
search on 2026-11-27 (see README.md for sources). Run: python3 draw_poster.py
Writes entry.png next to this script.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

# Palette
NAVY   = (10, 14, 38)      # deep ink background
NAVY2  = (16, 22, 54)      # panel navy
RED    = (230, 46, 62)     # alert red
AMBER  = (255, 176, 32)    # amber
CREAM  = (255, 246, 228)   # near-white text
MUTED  = (176, 186, 214)   # muted blue-grey
CYAN   = (46, 196, 230)
GREEN  = (52, 211, 153)
MAGENTA= (232, 84, 190)
ORANGE = (255, 122, 26)
VIOLET = (150, 120, 255)

FONT_DIR = "/usr/share/fonts/truetype/noto/"
def F(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

BLACK   = "NotoSans-Black.ttf"
XBOLD   = "NotoSans-ExtraBold.ttf"
BOLD    = "NotoSans-Bold.ttf"
REG     = "NotoSans-Regular.ttf"

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img, "RGBA")

# ---- background: diagonal rays + giant ghost "27" (on RGBA overlay) ------
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
cx, cy = 512, 430
for i in range(12):
    a = math.radians(i * 30 - 75)
    od.polygon([(cx, cy), (cx + math.cos(a - 0.06) * 1400, cy + math.sin(a - 0.06) * 1400),
                (cx + math.cos(a) * 1400, cy + math.sin(a) * 1400)], fill=(255, 255, 255, 5))
ghost = F(BLACK, 560)
od.text((512, 470), "27", font=ghost, fill=(255, 255, 255, 9), anchor="mm")
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

def text_fit(draw, text, font_name, size, max_w, min_size=10):
    """Largest font size <= size whose width fits max_w."""
    s = size
    while s > min_size:
        f = F(font_name, s)
        if draw.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    return F(font_name, min_size)

def wrap(draw, text, font, max_w):
    """Greedy word wrap to max pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

# hazard stripes along very top and bottom edges
for x in range(-40, W + 40, 48):
    d.polygon([(x, 0), (x + 24, 0), (x + 48, 14), (x + 24, 14)], fill=AMBER)
    d.polygon([(x, H), (x + 24, H), (x + 48, H - 14), (x + 24, H - 14)], fill=AMBER)

# ---- masthead --------------------------------------------------------------
d.rectangle([0, 14, W, 58], fill=RED)
kick = F(BOLD, 25)
d.text((512, 36), "THE WORLD IN ONE DAY  •  SIX STORIES THAT MOVED THE PLANET",
       font=kick, fill=CREAM, anchor="mm")

date_f = text_fit(d, "FRIDAY 27 NOVEMBER 2026", BLACK, 74, 960)
d.text((512, 116), "FRIDAY 27 NOVEMBER 2026", font=date_f, fill=CREAM, anchor="mm")
d.rectangle([32, 158, W - 32, 166], fill=AMBER)

# ---- lead story: drones over Kuwait ---------------------------------------
LX, LY, LW, LH = 32, 182, 960, 300
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=22, fill=(122, 16, 28))
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=22, outline=AMBER, width=4)

# explosion starburst, right side
bx, by, R = 830, 320, 108
pts = []
for i in range(28):
    ang = math.radians(i * (360 / 28))
    r = R if i % 2 == 0 else R * 0.52
    pts.append((bx + math.cos(ang) * r, by + math.sin(ang) * r))
d.polygon(pts, fill=AMBER)
pts2 = []
for i in range(20):
    ang = math.radians(i * 18 + 9)
    r = R * 0.62 if i % 2 == 0 else R * 0.34
    pts2.append((bx + math.cos(ang) * r, by + math.sin(ang) * r))
d.polygon(pts2, fill=(255, 214, 90))

# quadcopter drone silhouette flying in front of the burst
dx, dy = 795, 245
INK = (18, 10, 16)
for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    rx, ry = dx + sx * 62, dy + sy * 32
    d.line([dx + sx * 30, dy + sy * 8, rx, ry], fill=INK, width=11)
    d.ellipse([rx - 26, ry - 8, rx + 26, ry + 8], fill=INK)
d.rounded_rectangle([dx - 40, dy - 17, dx + 40, dy + 17], radius=13, fill=INK)
d.ellipse([dx - 13, dy - 7, dx + 13, dy + 7], fill=RED)

# lead text (left of burst)
d.text((LX + 28, LY + 22), "LEAD STORY", font=F(BOLD, 24), fill=AMBER)
lead_h = text_fit(d, "DRONES OVER KUWAIT", BLACK, 78, 560)
d.text((LX + 26, LY + 96), "DRONES OVER", font=lead_h, fill=CREAM, anchor="lm")
d.text((LX + 26, LY + 176), "KUWAIT", font=lead_h, fill=CREAM, anchor="lm")
sub_f = F(REG, 26)
for j, line in enumerate(wrap(d, "2 Italian technicians killed in an Iranian drone strike — Tehran denies any role.", sub_f, 560)):
    d.text((LX + 28, LY + 216 + j * 34), line, font=sub_f, fill=(255, 214, 200))

# ---- story tiles -----------------------------------------------------------
def tile(x, y, w, h, num, color, head, sub):
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=NAVY2)
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, outline=(255, 255, 255, 60), width=2)
    d.rounded_rectangle([x, y, x + w, y + 10], radius=5, fill=color)
    d.text((x + 18, y + 30), num, font=F(BLACK, 30), fill=color)
    hf = text_fit(d, head, BLACK, 33, w - 36)
    lines = wrap(d, head, hf, w - 36)
    yy = y + 66
    for ln in lines[:2]:
        d.text((x + 18, yy), ln, font=hf, fill=CREAM)
        yy += 40
    sf = F(REG, 21)
    for ln in wrap(d, sub, sf, w - 36)[:3]:
        d.text((x + 18, yy + 4), ln, font=sf, fill=MUTED)
        yy += 27

# row 1: two wide tiles
tile(32, 506, 470, 218, "01", CYAN,
     "TRUMP TO PUTIN: PULL BACK",
     "Trump says he told Putin to end all military aggression in Europe, hoping for a quick Ukraine deal.")
tile(522, 506, 470, 218, "02", GREEN,
     "GAZA STRIKES KILL 10",
     "Hamas weighs a response after strikes kill a deputy minister on a third night of attacks.")

# row 2: three tiles
tile(32, 744, 309, 216, "03", ORANGE,
     "PARADE GROUNDED",
     "100th Macy's parade postponed for the first time ever — now Saturday.")
tile(358, 744, 309, 216, "04", MAGENTA,
     "UK MIGRATION PLUNGES",
     "Net migration falls to 77,000, the lowest since 1997.")
tile(684, 744, 308, 216, "05", VIOLET,
     "CHESS: DEADLOCK",
     "Gukesh and Sindarov draw a marathon Game 3 of the World Championship.")

# ---- footer ----------------------------------------------------------------
d.rectangle([0, 978, W, H], fill=(6, 9, 26))
d.text((512, 990), "SOURCES: REUTERS  •  BBC  •  CNN  •  USA TODAY  •  UK ONS  •  INDIA TODAY",
       font=F(BOLD, 19), fill=MUTED, anchor="mm")

img.save(OUT, "PNG", optimize=True)
print("saved", OUT)
