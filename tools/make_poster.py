#!/usr/bin/env python3
"""Draw the '20 November 2026 world news in one image' poster with PIL.

Run locally (PIL is only a build-time tool; the submitted program main.py
uses the standard library alone and copies the finished entry.png).
Output: ../entry.png  (1024x1024, PNG, well under 1 MiB)
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 22, 33)
MUTED = (92, 96, 108)
RULE = (18, 22, 33)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 12], fill=(178, 34, 44))
d.text((48, 30), "THE WORLD IN ONE IMAGE", font=font(BOLD, 30), fill=(178, 34, 44))
date_txt = "20 NOVEMBER 2026"
d.text((46, 62), date_txt, font=font(SERIF_B, 74), fill=INK)
d.text((48, 148), "FRIDAY  •  THE DAY'S BIGGEST STORIES, ON ONE PAGE",
       font=font(BOLD, 25), fill=MUTED)
d.line([48, 192, W - 48, 192], fill=RULE, width=5)
d.line([48, 202, W - 48, 202], fill=RULE, width=2)

# ---------- panels ----------
# (accent, kicker, headline, body, icon)
PANELS = [
    ((178, 34, 44), "DIPLOMACY • SHENZHEN",
     "Trump, Xi & Putin issue peace pledge",
     "First three-way summit in Shenzhen. US & China: humans must oversee military AI.", "summit"),
    ((38, 64, 128), "WAR • UKRAINE",
     "Russia's huge strike hits Kyiv",
     "400+ drones & 110 missiles hit bridges & power; 8 killed, missiles fall in Poland.", "missile"),
    ((96, 52, 138), "JUSTICE • THE HAGUE",
     "ICJ: Myanmar committed genocide",
     "First genocide finding against a state, over the Rohingya. Myanmar rejects the ruling.", "scales"),
    ((26, 110, 66), "CLIMATE • COP31, ANTALYA",
     "COP31 talks stall over fossil fuels",
     "Draft deal in Antalya drops the fossil-fuel phase-out; activists denounce it.", "leaf"),
    ((30, 90, 160), "EUROPE • BRUSSELS",
     "UK & EU agree Brexit reset deal",
     "Summit deal on food trade, youth mobility and linked carbon markets.", "flags"),
    ((196, 108, 20), "MIDDLE EAST • HORMUZ",
     "Tankers burn near Strait of Hormuz",
     "US blockade of Iranian shipping holds; Tehran threatens Gulf oil facilities.", "tanker"),
    ((10, 120, 130), "TECH & MARKETS",
     "Anthropic's IPO is biggest ever",
     "AI company's $81 billion listing is the largest IPO on record.", "chart"),
    ((128, 70, 40), "AMERICAS • HAITI",
     "Haiti police kill 34 gang suspects",
     "National police report the toll from a major anti-gang security operation.", "shield"),
]

GX, GY = 48, 216          # grid origin
GW, GH = 456, 164         # panel size
GAP = 14

for i, (accent, kicker, head, body, icon) in enumerate(PANELS):
    col, row = i % 2, i // 2
    x0 = GX + col * (GW + GAP)
    y0 = GY + row * (GH + GAP)
    x1, y1 = x0 + GW, y0 + GH
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(255, 255, 255),
                        outline=(205, 200, 188), width=2)
    d.rounded_rectangle([x0, y0, x0 + 14, y1], radius=6, fill=accent)
    tx = x0 + 30
    d.text((tx, y0 + 14), kicker, font=font(BOLD, 19), fill=accent)
    hl = wrap(d, head, font(BOLD, 26), GW - 118)
    hy = y0 + 40
    for ln in hl[:2]:
        d.text((tx, hy), ln, font=font(BOLD, 26), fill=INK)
        hy += 30
    bl = wrap(d, body, font(REG, 19), GW - 48)
    by = hy + 6
    for ln in bl[:3]:
        d.text((tx, by), ln, font=font(REG, 19), fill=(52, 56, 68))
        by += 24
    # small icon, top-right
    cx, cy = x1 - 44, y0 + 42
    if icon == "summit":
        for dx, c in [(-16, (178, 34, 44)), (0, (230, 180, 30)), (16, (38, 64, 128))]:
            d.ellipse([cx + dx - 10, cy - 10, cx + dx + 10, cy + 10], fill=c)
    elif icon == "missile":
        d.polygon([(cx - 6, cy + 16), (cx + 14, cy - 16), (cx + 18, cy - 4), (cx + 2, cy + 20)], fill=accent)
        d.line([cx - 18, cy + 18, cx - 6, cy + 8], fill=accent, width=5)
    elif icon == "scales":
        d.line([cx, cy - 16, cx, cy + 14], fill=accent, width=5)
        d.line([cx - 16, cy - 10, cx + 16, cy - 10], fill=accent, width=4)
        d.polygon([(cx - 16, cy - 10), (cx - 24, cy + 4), (cx - 8, cy + 4)], fill=accent)
        d.polygon([(cx + 16, cy - 10), (cx + 8, cy + 4), (cx + 24, cy + 4)], fill=accent)
    elif icon == "leaf":
        d.ellipse([cx - 16, cy - 14, cx + 16, cy + 14], fill=accent)
        d.line([cx - 12, cy + 12, cx + 14, cy - 12], fill=(255, 255, 255), width=3)
    elif icon == "flags":
        d.rectangle([cx - 18, cy - 12, cx - 2, cy + 12], fill=(30, 90, 160))
        d.rectangle([cx + 2, cy - 12, cx + 18, cy + 12], fill=(230, 180, 30))
    elif icon == "tanker":
        d.polygon([(cx - 20, cy + 4), (cx + 20, cy + 4), (cx + 13, cy + 15), (cx - 13, cy + 15)], fill=accent)
        d.rectangle([cx - 10, cy - 8, cx + 8, cy + 4], fill=accent)
        d.polygon([(cx, cy - 22), (cx - 6, cy - 10), (cx + 6, cy - 10)], fill=(200, 60, 30))
    elif icon == "chart":
        for j, hh in enumerate([10, 18, 27]):
            d.rectangle([cx - 18 + j * 13, cy + 16 - hh, cx - 9 + j * 13, cy + 16], fill=accent)
        d.line([cx - 20, cy + 12, cx + 18, cy - 14], fill=(178, 34, 44), width=4)
    elif icon == "shield":
        d.polygon([(cx, cy - 18), (cx + 15, cy - 11), (cx + 15, cy + 4),
                   (cx, cy + 19), (cx - 15, cy + 4), (cx - 15, cy - 11)], fill=accent)
        d.text((cx - 6, cy - 11), "!", font=font(BOLD, 22), fill=(255, 255, 255))

# ---------- footer ticker ----------
fy = GY + 4 * (GH + GAP) - GAP + 14
d.line([48, fy, W - 48, fy], fill=RULE, width=3)
ticker = ("ALSO THAT DAY:  Microsoft 365 outage disrupts services worldwide  •  "
          "US measles cases near 6,000  •  Saudi intercepts Houthi attack on Riyadh")
tl = wrap(d, ticker, font(BOLD, 19), W - 96)
ty = fy + 12
for ln in tl[:2]:
    d.text((48, ty), ln, font=font(BOLD, 19), fill=INK)
    ty += 26

img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
