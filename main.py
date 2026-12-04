#!/usr/bin/env python3
"""news-image-20261203 — "THE DAY OF FIRSTS".

Renders a 1024x1024 broadsheet summarising Thursday 3 December 2026's
world news: 45 stories, 11 regions, 13 illustrated, UTC timeline, numbers
band, record-book spine, locator map, register, DATE CHECK.

Sandbox rules (synthesis principle 14 / mistakes 65, 104, 117, 118):
- DejaVu fonts ONLY, every load verified to exist, fallback to
  ImageFont.load_default().
- Pillow import guarded (HAVE_PIL); the whole render guarded; on ANY
  failure copy the bundled entry.png beside this script to OUTPUT and
  exit 0.
- Writes to OUTPUT only (MAKEFUN_OUTPUT_DIR or ./output), never beside
  the script.
- Every scene is drawn onto its own tile with coordinates relative to
  the tile height (mistakes 102, 118); PIL has no clipping.
- All display text is measured against its column before rendering;
  the fit script (/tmp/fit.py, run during the build) enforces it.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
W, H = 1024, 1024

try:
    from PIL import Image, ImageDraw, ImageFont
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False

# ---------------------------------------------------------------- colours
CREAM = (247, 242, 231)
PAPER = (252, 249, 240)
INK = (28, 28, 28)
MUTED = (90, 86, 76)
RED = (179, 38, 30)
RED_DK = (140, 28, 22)
BLUE = (31, 78, 121)
GREY = (120, 116, 108)
LINE = (200, 192, 172)
OCEAN = (214, 230, 238)
LAND = (232, 224, 196)
LAND_LINE = (168, 158, 128)
GOLD = (212, 160, 32)
GREEN = (46, 110, 62)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    """Load a DejaVu font; fall back to the default bitmap font."""
    if HAVE_PIL:
        try:
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
        except Exception:
            pass
        try:
            return ImageFont.load_default()
        except Exception:
            return None
    return None


def wrap(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines = []
    for para in str(text).split("\n"):
        cur = ""
        for wd in para.split(" "):
            trial = (cur + " " + wd).strip()
            if fnt is None or fnt.getlength(trial) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
    return lines


def text_lines(drw, x, y, lines, fnt, fill, spacing=2, max_lines=None):
    """Draw lines top-left at (x, y); returns the y after the last line."""
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = (fnt.size if fnt is not None else 10) + spacing
    for ln in lines:
        drw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def load_data():
    with open(os.path.join(HERE, "news.json"), "r", encoding="utf-8") as fh:
        return json.load(fh)


TAG_FILL = {"OFFICIAL": BLUE, "REPORTED": (85, 85, 85), "CLAIM": RED}
TAG_SHORT = {"OFFICIAL": "OFF", "REPORTED": "REP", "CLAIM": "CLM"}

# ---------------------------------------------------------------- scenes
# Every scene draws onto its own tile; ALL coordinates are fractions of
# the tile width/height, so the same code works at lead height (118 px)
# and card height (44 px). No absolute Y anywhere (mistake 118).


def _tile(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def _person(drw, x, y, s, shirt, pants=(40, 40, 40)):
    """A small standing figure; (x, y) is the head centre, s the scale."""
    drw.ellipse([x - s * 0.28, y - s * 0.28, x + s * 0.28, y + s * 0.28],
                fill=(232, 196, 160))
    drw.rectangle([x - s * 0.30, y + s * 0.30, x + s * 0.30, y + s * 1.15],
                  fill=shirt)
    drw.rectangle([x - s * 0.22, y + s * 1.15, x + s * 0.22, y + s * 1.9],
                  fill=pants)


def _flame(drw, x, y, s):
    drw.polygon([(x - s, y), (x - s * 0.55, y - s * 1.3),
                 (x - s * 0.1, y - s * 0.5), (x + s * 0.4, y - s * 1.5),
                 (x + s * 0.7, y - s * 0.4), (x + s, y)],
                fill=(240, 120, 20))
    drw.polygon([(x - s * 0.5, y), (x - s * 0.2, y - s * 0.7),
                 (x + s * 0.2, y - s * 0.9), (x + s * 0.5, y)],
                fill=(250, 200, 40))


def _smoke(drw, x, y, s):
    for dx, dy, r in ((-0.9, 0.2, 0.55), (0, -0.5, 0.7), (0.9, 0.1, 0.5),
                      (0.3, -1.1, 0.6)):
        drw.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                     x + dx * s + r * s, y + dy * s + r * s],
                    fill=(150, 148, 142))


def _flag(drw, x, y, w, h, stripes):
    for i, c in enumerate(stripes):
        drw.rectangle([x, y + i * h / len(stripes),
                       x + w, y + (i + 1) * h / len(stripes)], fill=c)
    drw.line([x, y, x, y + h * 1.9], fill=(90, 80, 60), width=1)


def scene_papua(w, h):
    img, d = _tile(w, h, (168, 205, 230))
    d.ellipse([w * 0.82, h * 0.04, w * 0.95, h * 0.22], fill=(255, 226, 120))
    d.rectangle([0, h * 0.62, w, h], fill=(120, 118, 112))
    d.rectangle([0, h * 0.62, w, h * 0.68], fill=(230, 225, 205))
    for i, x0 in enumerate((0.03, 0.36, 0.68)):
        d.rectangle([w * x0, h * 0.34, w * (x0 + 0.28), h * 0.66],
                    fill=(196, 96, 60) if i != 1 else (150, 70, 55))
        d.rectangle([w * (x0 + 0.03), h * 0.42, w * (x0 + 0.25), h * 0.58],
                    fill=(90, 60, 45))
        _flame(d, w * (x0 + 0.14), h * 0.42, h * 0.10)
        _smoke(d, w * (x0 + 0.14), h * 0.22, h * 0.09)
    _person(d, w * 0.30, h * 0.74, h * 0.07, (200, 60, 50))
    _person(d, w * 0.55, h * 0.78, h * 0.06, (60, 90, 160))
    for i in range(3):
        _person(d, w * (0.86 + i * 0.05), h * 0.72, h * 0.07, (30, 60, 140))
    return img


def scene_kyiv(w, h):
    img, d = _tile(w, h, (150, 195, 225))
    d.ellipse([w * 0.08, h * 0.05, w * 0.20, h * 0.21], fill=(255, 228, 130))
    d.rectangle([w * 0.18, h * 0.30, w * 0.82, h * 0.78], fill=(210, 205, 190))
    d.rectangle([w * 0.18, h * 0.30, w * 0.82, h * 0.40], fill=(120, 70, 60))
    for r in range(2):
        for c in range(5):
            d.rectangle([w * (0.22 + c * 0.115), h * (0.46 + r * 0.14),
                         w * (0.31 + c * 0.115), h * (0.56 + r * 0.14)],
                        fill=(140, 180, 210))
    d.polygon([(w * 0.55, h * 0.40), (w * 0.62, h * 0.30),
               (w * 0.68, h * 0.40)], fill=(60, 60, 60))
    _smoke(d, w * 0.60, h * 0.18, h * 0.10)
    _smoke(d, w * 0.30, h * 0.24, h * 0.08)
    d.rectangle([0, h * 0.78, w, h], fill=(140, 135, 125))
    d.rectangle([w * 0.30, h * 0.82, w * 0.55, h * 0.87], fill=(220, 220, 210))
    _person(d, w * 0.28, h * 0.82, h * 0.06, (220, 120, 40))
    _person(d, w * 0.57, h * 0.82, h * 0.06, (40, 90, 160))
    for i in range(3):
        d.polygon([(w * (0.72 + i * 0.06), h * 0.86),
                   (w * (0.75 + i * 0.06), h * 0.80),
                   (w * (0.78 + i * 0.06), h * 0.86)],
                  fill=(170, 210, 235))
    return img


def scene_bitcoin(w, h):
    img, d = _tile(w, h, (250, 235, 200))
    d.rectangle([0, h * 0.66, w, h], fill=(120, 100, 80))
    for i in range(3):
        d.rectangle([w * (0.05 + i * 0.33), h * 0.70, w * (0.30 + i * 0.33),
                     h * 0.86], fill=(70, 70, 80))
        d.rectangle([w * (0.08 + i * 0.33), h * 0.60, w * (0.27 + i * 0.33),
                     h * 0.70], fill=(200, 50, 40))
    cx, cy, r = w * 0.50, h * 0.38, h * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 178, 44))
    d.ellipse([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8],
              fill=(245, 200, 70))
    bf = font(SANS_B, max(8, int(h * 0.42)))
    d.text((cx, cy - h * 0.20), "B", font=bf, fill=(150, 100, 10),
           anchor="mm")
    d.line([(cx - r * 0.1, cy - r), (cx + r * 0.25, cy - r * 0.2),
            (cx - r * 0.15, cy + r * 0.3), (cx + r * 0.3, cy + r * 0.8)],
           fill=(90, 60, 10), width=max(2, int(h * 0.03)))
    d.rectangle([w * 0.885, h * 0.08, w * 0.915, h * 0.26], fill=(200, 50, 40))
    d.polygon([(w * 0.86, h * 0.26), (w * 0.94, h * 0.26),
               (w * 0.90, h * 0.38)], fill=(200, 50, 40))
    _person(d, w * 0.12, h * 0.60, h * 0.07, (40, 80, 140))
    _person(d, w * 0.88, h * 0.60, h * 0.07, (140, 40, 60))
    return img


def scene_india(w, h):
    img, d = _tile(w, h, (240, 232, 205))
    d.rectangle([0, h * 0.10, w, h * 0.34], fill=(60, 110, 70))
    d.rectangle([w * 0.32, h * 0.14, w * 0.68, h * 0.30], fill=(40, 40, 45))
    bf = font(SANS_B, max(7, int(h * 0.13)))
    d.text((w * 0.50, h * 0.22), "177–65", font=bf, fill=(255, 220, 100),
           anchor="mm")
    for r in range(3):
        for c in range(7):
            x = w * (0.12 + c * 0.11) + (r - 1) * w * 0.02
            y = h * (0.44 + r * 0.14)
            d.rectangle([x, y, x + w * 0.07, y + h * 0.10],
                        fill=(40, 120, 60))
    _flag(d, w * 0.06, h * 0.55, w * 0.09, h * 0.16,
          [(255, 153, 51), (255, 255, 255), (19, 136, 8)])
    _flag(d, w * 0.85, h * 0.55, w * 0.09, h * 0.16,
          [(255, 153, 51), (255, 255, 255), (19, 136, 8)])
    d.rectangle([0, h * 0.86, w, h], fill=(150, 120, 80))
    return img


def scene_ethiopia(w, h):
    img, d = _tile(w, h, (245, 235, 200))
    d.rectangle([0, 0, w, h * 0.30], fill=(120, 90, 60))
    d.rectangle([w * 0.35, h * 0.55, w * 0.65, h * 0.82], fill=(90, 60, 40))
    _person(d, w * 0.50, h * 0.52, h * 0.10, (40, 60, 90))
    d.line([(w * 0.50, h * 0.42), (w * 0.50, h * 0.55)], fill=(60, 50, 40),
           width=max(1, int(h * 0.02)))
    for i in range(6):
        x = w * (0.10 + i * 0.15)
        _person(d, x, h * 0.78, h * 0.06, (60, 120, 70))
        d.line([(x - w * 0.03, h * 0.72), (x - w * 0.05, h * 0.62)],
               fill=(232, 196, 160), width=max(1, int(h * 0.02)))
    _flag(d, w * 0.05, h * 0.30, w * 0.08, h * 0.14,
          [(0, 122, 54), (252, 209, 22), (218, 18, 27)])
    _flag(d, w * 0.87, h * 0.30, w * 0.08, h * 0.14,
          [(0, 122, 54), (252, 209, 22), (218, 18, 27)])
    d.rectangle([0, h * 0.88, w, h], fill=(140, 110, 70))
    return img


def scene_huang(w, h):
    img, d = _tile(w, h, (235, 225, 200))
    d.rectangle([0, 0, w, h * 0.34], fill=(110, 90, 70))
    d.rectangle([w * 0.10, h * 0.34, w * 0.90, h * 0.42], fill=(90, 70, 55))
    for i in range(4):
        d.rectangle([w * (0.16 + i * 0.19), h * 0.26, w * (0.28 + i * 0.19),
                     h * 0.34], fill=(240, 235, 220))
    d.rectangle([w * 0.30, h * 0.55, w * 0.70, h * 0.80], fill=(120, 85, 60))
    d.rectangle([w * 0.32, h * 0.55, w * 0.68, h * 0.60], fill=(250, 245, 230))
    _person(d, w * 0.50, h * 0.50, h * 0.09, (30, 30, 35))
    d.line([(w * 0.42, h * 0.58), (w * 0.42, h * 0.50)], fill=(40, 40, 40),
           width=max(1, int(h * 0.02)))
    d.ellipse([w * 0.40, h * 0.47, w * 0.44, h * 0.51], fill=(40, 40, 40))
    d.line([(w * 0.58, h * 0.58), (w * 0.58, h * 0.50)], fill=(40, 40, 40),
           width=max(1, int(h * 0.02)))
    d.ellipse([w * 0.56, h * 0.47, w * 0.60, h * 0.51], fill=(40, 40, 40))
    _flag(d, w * 0.06, h * 0.55, w * 0.08, h * 0.14,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    _flag(d, w * 0.86, h * 0.55, w * 0.08, h * 0.14,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    return img


def scene_elnino(w, h):
    img, d = _tile(w, h, (60, 140, 200))
    d.ellipse([w * 0.80, h * 0.05, w * 0.94, h * 0.24], fill=(255, 226, 120))
    for i in range(4):
        y0 = h * (0.30 + i * 0.16)
        d.arc([w * 0.05, y0 - h * 0.10, w * 0.95, y0 + h * 0.22],
              200, 340, fill=(240, 90, 40), width=max(3, int(h * 0.06)))
    d.ellipse([w * 0.55, h * 0.55, w * 0.75, h * 0.85], fill=(240, 90, 40))
    d.rectangle([w * 0.63, h * 0.30, w * 0.67, h * 0.70], fill=(240, 240, 240))
    d.ellipse([w * 0.58, h * 0.66, w * 0.72, h * 0.84], fill=(220, 40, 30))
    for i in range(3):
        d.arc([w * 0.05, h * (0.82 + i * 0.05), w * 0.95, h * (0.95 + i * 0.05)],
              180, 360, fill=(230, 240, 250), width=max(1, int(h * 0.02)))
    return img


def scene_hormuz(w, h):
    img, d = _tile(w, h, (90, 170, 215))
    d.ellipse([w * 0.82, h * 0.05, w * 0.95, h * 0.22], fill=(255, 228, 130))
    d.rectangle([w * 0.08, h * 0.52, w * 0.72, h * 0.68], fill=(40, 40, 48))
    d.rectangle([w * 0.08, h * 0.52, w * 0.72, h * 0.56], fill=(200, 60, 40))
    d.rectangle([w * 0.55, h * 0.38, w * 0.66, h * 0.52], fill=(230, 230, 225))
    _flame(d, w * 0.40, h * 0.52, h * 0.12)
    _smoke(d, w * 0.40, h * 0.30, h * 0.10)
    d.ellipse([w * 0.80, h * 0.70, w * 0.92, h * 0.86], fill=(30, 30, 35))
    for a in range(0, 360, 45):
        import math
        x1 = w * 0.86 + math.cos(math.radians(a)) * w * 0.05
        y1 = h * 0.78 + math.sin(math.radians(a)) * h * 0.08
        x2 = w * 0.86 + math.cos(math.radians(a)) * w * 0.08
        y2 = h * 0.78 + math.sin(math.radians(a)) * h * 0.13
        d.line([(x1, y1), (x2, y2)], fill=(30, 30, 35), width=1)
    for i in range(3):
        d.arc([w * 0.02, h * (0.86 + i * 0.04), w * 0.98, h * (0.98 + i * 0.04)],
              180, 360, fill=(220, 235, 245), width=max(1, int(h * 0.02)))
    return img


def scene_signing(w, h):
    img, d = _tile(w, h, (245, 230, 190))
    d.rectangle([0, 0, w, h * 0.30], fill=(140, 110, 70))
    d.rectangle([w * 0.20, h * 0.62, w * 0.80, h * 0.88], fill=(110, 75, 50))
    d.rectangle([w * 0.24, h * 0.62, w * 0.76, h * 0.68], fill=(240, 235, 220))
    d.rectangle([w * 0.38, h * 0.56, w * 0.62, h * 0.63], fill=(255, 255, 255))
    d.line([(w * 0.40, h * 0.58), (w * 0.60, h * 0.58)], fill=(60, 60, 60),
           width=1)
    d.line([(w * 0.40, h * 0.61), (w * 0.58, h * 0.61)], fill=(60, 60, 60),
           width=1)
    _person(d, w * 0.50, h * 0.44, h * 0.10, (30, 40, 70))
    _flag(d, w * 0.05, h * 0.40, w * 0.08, h * 0.16,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    _flag(d, w * 0.87, h * 0.40, w * 0.08, h * 0.16,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    d.rectangle([w * 0.66, h * 0.58, w * 0.70, h * 0.62], fill=(30, 30, 30))
    return img


def scene_pardons(w, h):
    img, d = _tile(w, h, (240, 232, 205))
    d.rectangle([0, h * 0.80, w, h], fill=(110, 75, 50))
    for i in range(3):
        y0 = h * (0.30 + i * 0.14)
        d.rectangle([w * (0.18 + i * 0.06), y0, w * (0.78 - i * 0.04),
                     y0 + h * 0.12], fill=(252, 248, 235))
        d.rectangle([w * (0.18 + i * 0.06), y0, w * (0.78 - i * 0.04),
                     y0 + h * 0.02], fill=(200, 190, 160))
    d.ellipse([w * 0.42, h * 0.34, w * 0.58, h * 0.56], fill=(212, 160, 32))
    d.ellipse([w * 0.46, h * 0.40, w * 0.54, h * 0.50], fill=(240, 200, 80))
    d.line([(w * 0.62, h * 0.60), (w * 0.78, h * 0.78)], fill=(30, 30, 30),
           width=max(2, int(h * 0.03)))
    _flag(d, w * 0.05, h * 0.30, w * 0.08, h * 0.16,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    _flag(d, w * 0.87, h * 0.30, w * 0.08, h * 0.16,
          [(180, 40, 40), (255, 255, 255), (40, 60, 140)])
    return img


def scene_knesset(w, h):
    img, d = _tile(w, h, (235, 230, 210))
    d.rectangle([w * 0.30, h * 0.08, w * 0.70, h * 0.26], fill=(40, 40, 45))
    bf = font(SANS_B, max(7, int(h * 0.11)))
    d.text((w * 0.50, h * 0.17), "62 / 120", font=bf, fill=(255, 220, 100),
           anchor="mm")
    for r in range(3):
        for c in range(8):
            x = w * (0.10 + c * 0.10) + (r - 1) * w * 0.015
            y = h * (0.38 + r * 0.14)
            d.rectangle([x, y, x + w * 0.06, y + h * 0.10],
                        fill=(60, 90, 150) if (r + c) % 3 else (150, 60, 60))
    _flag(d, w * 0.05, h * 0.45, w * 0.08, h * 0.16,
          [(255, 255, 255), (0, 56, 184)])
    _flag(d, w * 0.87, h * 0.45, w * 0.08, h * 0.16,
          [(255, 255, 255), (0, 56, 184)])
    d.rectangle([0, h * 0.86, w, h], fill=(150, 120, 80))
    return img


def scene_cyber(w, h):
    img, d = _tile(w, h, (240, 238, 210))
    d.rectangle([0, h * 0.70, w, h], fill=(60, 70, 80))
    for i in range(3):
        d.rectangle([w * (0.08 + i * 0.20), h * 0.42, w * (0.22 + i * 0.20),
                     h * 0.72], fill=(40, 45, 55))
        for r in range(3):
            d.rectangle([w * (0.10 + i * 0.20), h * (0.46 + r * 0.08),
                         w * (0.20 + i * 0.20), h * (0.50 + r * 0.08)],
                        fill=(80, 200, 120) if r != 1 else (60, 140, 200))
    d.polygon([(w * 0.50, h * 0.06), (w * 0.74, h * 0.16), (w * 0.74, h * 0.38),
               (w * 0.50, h * 0.55), (w * 0.26, h * 0.38), (w * 0.26, h * 0.16)],
              fill=(46, 140, 70))
    d.polygon([(w * 0.50, h * 0.14), (w * 0.66, h * 0.21), (w * 0.66, h * 0.36),
               (w * 0.50, h * 0.47), (w * 0.34, h * 0.36), (w * 0.34, h * 0.21)],
              fill=(120, 220, 140))
    d.polygon([(w * 0.10, h * 0.30), (w * 0.16, h * 0.30), (w * 0.16, h * 0.16),
               (w * 0.10, h * 0.24)], fill=(30, 160, 70))
    d.polygon([(w * 0.84, h * 0.30), (w * 0.90, h * 0.30), (w * 0.90, h * 0.16),
               (w * 0.84, h * 0.24)], fill=(30, 160, 70))
    _person(d, w * 0.12, h * 0.62, h * 0.07, (40, 120, 70))
    _person(d, w * 0.88, h * 0.62, h * 0.07, (180, 60, 40))
    return img


def scene_nobel(w, h):
    img, d = _tile(w, h, (245, 238, 215))
    d.rectangle([0, 0, w, h * 0.30], fill=(150, 120, 80))
    d.rectangle([w * 0.15, h * 0.55, w * 0.85, h * 0.72], fill=(110, 75, 50))
    d.rectangle([w * 0.15, h * 0.55, w * 0.85, h * 0.60], fill=(240, 235, 220))
    d.rectangle([w * 0.44, h * 0.30, w * 0.56, h * 0.55], fill=(120, 70, 50))
    d.rectangle([w * 0.40, h * 0.26, w * 0.60, h * 0.32], fill=(150, 90, 60))
    d.ellipse([w * 0.62, h * 0.62, w * 0.72, h * 0.72], fill=(212, 160, 32))
    d.ellipse([w * 0.65, h * 0.65, w * 0.69, h * 0.69], fill=(245, 210, 110))
    for i in range(3):
        d.rectangle([w * (0.22 + i * 0.06), h * 0.62, w * (0.26 + i * 0.06),
                     h * 0.70], fill=(255, 255, 255))
    _flag(d, w * 0.05, h * 0.35, w * 0.08, h * 0.16,
          [(200, 30, 30), (255, 255, 255), (30, 60, 160)])
    _flag(d, w * 0.87, h * 0.35, w * 0.08, h * 0.16,
          [(200, 30, 30), (255, 255, 255), (30, 60, 160)])
    return img


SCENES = {
    "P37": scene_papua,
    "P01": scene_kyiv,
    "P52": scene_bitcoin,
    "P39": scene_india,
    "P41": scene_ethiopia,
    "P15": scene_huang,
    "P53": scene_elnino,
    "P09": scene_hormuz,
    "P16": scene_signing,
    "P17": scene_pardons,
    "P10": scene_knesset,
    "P19": scene_cyber,
    "P02": scene_nobel,
}

# ---------------------------------------------------------------- map data
# Simplified continent outlines in (lon, lat); drawn with the same
# projection as the pins, so pins always land on the right landmass.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 72), (-100, 73),
     (-90, 74), (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 44),
     (-70, 42), (-75, 35), (-80, 32), (-81, 25), (-85, 29), (-90, 21),
     (-96, 16), (-92, 15), (-86, 12), (-83, 9), (-79, 9), (-82, 14),
     (-88, 15), (-95, 18), (-97, 22), (-105, 20), (-110, 23), (-115, 29),
     (-120, 34), (-125, 40), (-125, 49), (-130, 55), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-79, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-52, 4),
     (-50, 0), (-44, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28),
     (-55, -35), (-62, -41), (-65, -45), (-68, -50), (-70, -54), (-73, -50),
     (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-75, -15),
     (-80, -6), (-81, -1), (-79, 5)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 76),
     (-40, 80), (-55, 76), (-60, 70)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (0, 51),
     (3, 53), (8, 55), (8, 58), (5, 60), (10, 62), (12, 58), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (25, 71),
     (30, 70), (35, 68), (40, 68), (45, 66), (40, 62), (35, 58), (30, 55),
     (28, 50), (25, 46), (23, 40), (22, 37), (19, 40), (15, 44), (12, 44),
     (8, 44), (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 20), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, 6), (14, 8),
     (18, 12), (22, 15), (25, 18), (30, 20), (32, 25), (34, 28), (35, 31),
     (32, 31), (25, 32), (20, 32), (15, 32), (11, 34), (10, 37), (5, 37),
     (0, 36)],
    [(30, 36), (35, 36), (36, 33), (40, 32), (44, 30), (48, 29), (52, 27),
     (56, 26), (58, 25), (60, 25), (62, 25), (66, 25), (68, 22), (70, 20),
     (72, 20), (75, 18), (77, 15), (80, 13), (80, 10), (77, 8), (80, 7),
     (83, 10), (86, 12), (88, 15), (90, 18), (92, 21), (94, 17), (96, 16),
     (98, 14), (100, 12), (100, 8), (103, 7), (104, 9), (106, 10),
     (108, 12), (109, 15), (106, 20), (108, 21), (110, 20), (114, 22),
     (118, 24), (120, 28), (122, 30), (120, 33), (122, 35), (124, 38),
     (126, 40), (128, 38), (130, 42), (132, 43), (135, 44), (138, 46),
     (140, 48), (142, 50), (142, 55), (140, 60), (140, 65), (140, 70),
     (150, 70), (160, 70), (170, 67), (178, 65), (178, 62), (170, 60),
     (162, 60), (158, 55), (156, 52), (150, 59), (142, 59), (140, 55),
     (135, 50), (130, 45), (127, 40), (122, 38), (120, 35), (115, 32),
     (110, 30), (105, 25), (100, 22), (95, 20), (90, 22), (85, 25),
     (80, 28), (75, 30), (70, 32), (65, 35), (60, 38), (55, 40), (50, 42),
     (45, 40), (40, 38), (35, 36)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -9),
     (142, -8), (136, -6), (131, -3)],
]
# Small islands drawn as ellipses in (lon, lat, rx_deg, ry_deg).
ISLANDS = [(-2, 54, 2.5, 2.0), (139, 37, 2.5, 4.0), (172, -41, 2.0, 3.5),
           (104, -2, 3.0, 2.0), (120, -3, 4.0, 2.0)]

MAP_X, MAP_Y, MAP_W, MAP_H = 708, 282, 304, 170
# The five US-east-coast pins (3, 6, 9, 10, 12) cannot live on the world
# map: DC and New York are 3.6 px apart at this scale, and a 17 px
# separation is ~20 degrees of longitude — any triangle arrangement puts
# pins in the wrong state or the ocean (correction 1). They are plotted
# in a detail inset below the map instead, each on US land, with leader
# lines to its true spot. The world map carries the other 8 pins plus
# one dot at the shared DC/NY true spot, labelled DETAIL.
PIN_OFFSETS = {}
# Detail inset (below the map, beside the legend): lon -86..-64,
# lat 28..47. Inset pin positions, computed from the true spots:
#   DC (-77.04, 38.90) -> (747.5, 507.8); NY (-74.01, 40.71) -> (760.1, 501.2)
#   DC pins 6/9/10: triangle radius 10 around DC spot;
#   NY pins 3/12: 18 px apart, north of NY spot (Maine / upstate NY).
INSET_X, INSET_Y, INSET_W, INSET_H = 708, 456, 96, 96
INSET_PINS = {
    6: (747.5, 497.8), 9: (756.2, 512.8), 10: (738.8, 512.8),
    3: (768.0, 480.0), 12: (750.0, 480.0),
}
INSET_TRUE = {6: (747.5, 507.8), 9: (747.5, 507.8), 10: (747.5, 507.8),
              3: (760.1, 501.2), 12: (760.1, 501.2)}
INSET_COAST = [(-86, 28), (-81, 28), (-80, 32), (-76, 35), (-74, 39),
               (-70, 41), (-68, 44), (-64, 45), (-64, 47), (-86, 47)]


def proj(lon, lat):
    x = MAP_X + (lon + 170.0) / 360.0 * MAP_W
    y = MAP_Y + (80.0 - lat) / 135.0 * MAP_H
    return x, y


def pin_xy(pin):
    x, y = proj(pin["lon"], pin["lat"])
    dx, dy = PIN_OFFSETS.get(pin["n"], (0, 0))
    return x + dx, y + dy


def inset_xy(lon, lat):
    x = 710 + (lon + 86.0) / 22.0 * 92.0
    y = 478 + (47.0 - lat) / 19.0 * 70.0
    return x, y


# ---------------------------------------------------------------- zones
def draw_masthead(drw, d):
    f_date = font(SERIF_B, 40)
    f_title = font(SANS_B, 18)
    f_spec = font(SANS_B, 12)
    f_sub = font(SANS_B, 13)
    drw.text((W // 2, 8), d["date"], font=f_date, fill=INK, anchor="ma")
    drw.text((W // 2, 54), d["concept"], font=f_title, fill=RED, anchor="ma")
    drw.text((W // 2, 80), d["spec_strip"], font=f_spec, fill=INK,
             anchor="ma")
    drw.text((W // 2, 98), d["subhead"], font=f_sub, fill=RED, anchor="ma")
    drw.line([(12, 114), (W - 12, 114)], fill=RED, width=2)


def draw_numbers(drw, d):
    f_num = font(SANS_B, 26)
    f_lab = font(SANS, 9)
    col_w = (W - 24) / 6.0
    for i, item in enumerate(d["numbers"]):
        cx = 12 + col_w * (i + 0.5)
        drw.text((cx, 124), item["figure"], font=f_num, fill=RED,
                 anchor="ma")
        lines = wrap(item["label"], f_lab, col_w - 12)
        y = 154
        for ln in lines[:2]:
            drw.text((cx, y), ln, font=f_lab, fill=INK, anchor="ma")
            y += 11
    drw.line([(12, 180), (W - 12, 180)], fill=LINE, width=1)


def draw_timeline(drw, d):
    f_head = font(SANS_B, 11)
    f_time = font(SANS_B, 11)
    f_ev = font(SANS, 9)
    drw.text((12, 184), "THE DAY IN UTC — FIRST REPORTS", font=f_head,
             fill=INK)
    line_y = 216
    drw.line([(40, line_y), (984, line_y)], fill=INK, width=2)
    t0, t1 = 169, 1386  # 02:49 .. 23:06 in minutes

    def tx(minutes):
        return 40 + (minutes - t0) / float(t1 - t0) * 944.0

    def mins(hhmm):
        h, m = hhmm.split(":")
        return int(h) * 60 + int(m)

    # time labels above the line; the 02:49/03:18 pair is nudged apart
    # with leader lines (mistake 34).
    label_cx = {0: 28, 1: 76}
    ev_cx = {0: 56, 1: 62, 5: 940}
    ev_row = {1: 233}
    for i, item in enumerate(d["timeline"]):
        x = tx(mins(item["time"]))
        cx = label_cx.get(i, x)
        drw.text((cx, 200), item["time"], font=f_time, fill=RED,
                 anchor="ma")
        if cx != x:
            drw.line([(cx, 212), (x, line_y - 3)], fill=RED, width=1)
        drw.ellipse([x - 4, line_y - 4, x + 4, line_y + 4], fill=RED)
        ecx = ev_cx.get(i, x)
        ey = ev_row.get(i, 220)
        drw.text((ecx, ey), item["label"], font=f_ev, fill=INK,
                 anchor="ma")
        if ecx != x:
            drw.line([(ecx, ey - 1), (x, line_y + 4)], fill=GREY, width=1)


def draw_chips(drw, d):
    f_chip = font(SANS_B, 10)
    if f_chip is not None and sum(
            f_chip.getlength("%s %d" % (r["name"], r["count"]))
            for r in d["regions"]) + 11 * 22 > 1000:
        f_chip = font(SANS_B, 9)
    parts = []
    total = 0
    for r in d["regions"]:
        txt = "%s %d" % (r["name"], r["count"])
        parts.append((txt, f_chip.getlength(txt)))
        total += f_chip.getlength(txt) + 16
    total += 10 * 6
    x = (W - total) / 2.0
    y = 244
    for txt, tw in parts:
        drw.rounded_rectangle([x, y, x + tw + 16, y + 20], radius=4,
                              outline=RED, width=1, fill=(255, 255, 255))
        drw.text((x + 8, y + 4), txt, font=f_chip, fill=RED)
        x += tw + 16 + 6


def draw_spine(drw, d):
    x0, x1 = 612, 700
    f_head = font(SANS_B, 8)
    f_t = font(SANS_B, 9)
    f_v = font(SANS, 9)
    drw.text(((x0 + x1) / 2, 272), "THE RECORD BOOK", font=f_head,
             fill=RED, anchor="ma")
    drw.line([(x0 + 8, 288), (x1 - 8, 288)], fill=RED, width=1)
    y = 296
    for rec in d["records"]:
        for ln in wrap(rec["title"], f_t, x1 - x0 - 8):
            drw.text(((x0 + x1) / 2, y), ln, font=f_t, fill=RED,
                     anchor="ma")
            y += 11
        for ln in wrap(rec["value"], f_v, x1 - x0 - 8):
            drw.text(((x0 + x1) / 2, y), ln, font=f_v, fill=INK,
                     anchor="ma")
            y += 11
        y += 4
    assert y <= 552, "record-book spine overflows zone (y=%d)" % y
    return y


def draw_map(drw, d):
    f_head = font(SANS_B, 10)
    f_leg = font(SANS, 8)
    f_num = font(SANS_B, 8)
    f_small = font(SANS, 8)
    drw.text((MAP_X, 268), "WHERE IT HAPPENED — 13 PINS", font=f_head,
             fill=INK)
    drw.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H],
                  fill=OCEAN, outline=LINE, width=1)
    for lon in range(-150, 181, 30):
        gx, _ = proj(lon, 80)
        drw.line([(gx, MAP_Y), (gx, MAP_Y + MAP_H)], fill=(200, 220, 230),
                 width=1)
    for lat in (-30, 0, 30, 60):
        _, gy = proj(0, lat)
        drw.line([(MAP_X, gy), (MAP_X + MAP_W, gy)], fill=(200, 220, 230),
                 width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        drw.polygon(pts, fill=LAND, outline=LAND_LINE)
    for lon, lat, rx, ry in ISLANDS:
        cx, cy = proj(lon, lat)
        rxp = rx / 360.0 * MAP_W
        ryp = ry / 135.0 * MAP_H
        drw.ellipse([cx - rxp, cy - ryp, cx + rxp, cy + ryp], fill=LAND,
                    outline=LAND_LINE)
    # world-map pins: all except the five US-east-coast pins, which live
    # in the detail inset (see header note above).
    for pin in d["map_pins"]:
        if pin["n"] in INSET_PINS:
            continue
        px, py = pin_xy(pin)
        drw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                    outline=(255, 255, 255), width=1)
        drw.text((px, py - 4), str(pin["n"]), font=f_num,
                 fill=(255, 255, 255), anchor="ma")
    # one dot at the shared DC/NY true spot, pointing at the inset.
    dx, dy = proj(-75.5, 39.8)
    drw.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=RED,
                outline=(255, 255, 255), width=1)
    drw.text((dx + 7, dy - 4), "DETAIL", font=f_small, fill=RED)
    # detail inset: USA east coast, pins 3/6/9/10/12 on US land.
    drw.rectangle([INSET_X, INSET_Y, INSET_X + INSET_W, INSET_Y + INSET_H],
                  fill=(235, 240, 244), outline=INK, width=1)
    drw.text((INSET_X + 48, INSET_Y + 2), "USA EAST COAST", font=f_small,
             fill=INK, anchor="ma")
    drw.text((INSET_X + 48, INSET_Y + 11), "PINS 3 · 6 · 9 · 10 · 12",
             font=f_small, fill=INK, anchor="ma")
    coast = [inset_xy(lon, lat) for lon, lat in INSET_COAST]
    drw.polygon(coast, fill=LAND, outline=LAND_LINE)
    for n, (px, py) in INSET_PINS.items():
        tx, ty = INSET_TRUE[n]
        drw.line([(px, py), (tx, ty)], fill=GREY, width=1)
    for n, (px, py) in INSET_PINS.items():
        drw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                    outline=(255, 255, 255), width=1)
        drw.text((px, py - 4), str(n), font=f_num, fill=(255, 255, 255),
                 anchor="ma")
    # legend: two columns beside the inset.
    left = d["map_pins"][:7]
    right = d["map_pins"][7:]
    for col, pins in ((812, left), (912, right)):
        yy = 460
        for pin in pins:
            drw.text((col, yy), "%d %s" % (pin["n"], pin["place"]),
                     font=f_leg, fill=INK)
            yy += 9

def draw_leads(img, drw, d):
    f_head = font(SANS_B, 14)
    f_sum = font(SANS, 9)
    f_why_lab = font(SANS_B, 9)
    f_why = font(SANS, 9)
    f_meta = font(SANS, 9)
    f_tag = font(SANS_B, 9)
    for i, lead in enumerate(d["leads"]):
        x = 12 + i * 200
        w = 192
        scene = SCENES[lead["pool"]](w, 96)
        img.paste(scene, (x, 268))
        y = 268 + 96 + 6
        y = text_lines(drw, x, y, wrap(lead["headline"], f_head, w),
                       f_head, INK, spacing=2, max_lines=3)
        y += 4
        y = text_lines(drw, x, y, wrap(lead["page_text"], f_sum, w),
                       f_sum, INK, spacing=2, max_lines=5)
        y += 4
        drw.text((x, y), "WHY IT MATTERS", font=f_why_lab, fill=RED)
        y += 12
        y = text_lines(drw, x, y, wrap(lead["page_why"], f_why, w),
                       f_why, INK, spacing=2, max_lines=3)
        y += 4
        tag = lead["tag"]
        drw.text((x, y), tag, font=f_tag, fill=TAG_FILL[tag])
        tw = f_tag.getlength(tag)
        drw.text((x + tw + 4, y),
                 " · " + " · ".join(lead["sources"]), font=f_meta,
                 fill=MUTED)
        assert y + 12 <= 552, "lead %s overflows zone" % lead["pool"]


def draw_cards(img, drw, d):
    f_head = font(SANS_B, 10)
    f_sum = font(SANS, 9)
    f_src = font(SANS, 8)
    f_tag = font(SANS_B, 8)
    for i, card in enumerate(d["cards"]):
        row, col = divmod(i, 5)
        x = 12 + col * 201
        y0 = 552 + row * 120
        w = 193
        scene = SCENES[card["pool"]](w, 38)
        img.paste(scene, (x, y0))
        y = y0 + 38 + 3
        y = text_lines(drw, x, y, wrap(card["headline"], f_head, w - 8),
                       f_head, INK, spacing=2, max_lines=3)
        y += 2
        y = text_lines(drw, x, y, wrap(card["summary"], f_sum, w - 8),
                       f_sum, INK, spacing=2, max_lines=2)
        y += 2
        tag = card["tag"]
        drw.text((x, y), tag, font=f_tag, fill=TAG_FILL[tag])
        tw = f_tag.getlength(tag)
        src = " · " + " · ".join(card["sources"])
        drw.text((x + tw + 4, y), src, font=f_src, fill=MUTED)
        assert y + 11 <= y0 + 114, "card %s overflows row" % card["pool"]


def draw_register(drw, d):
    f_num = font(SANS_B, 9)
    f_chip = font(SANS_B, 8)
    f_head = font(SANS, 9)
    f_src = font(SANS, 9)
    cols = [(12, 0), (349, 11), (686, 22)]
    for cx, start in cols:
        y = 786
        for item in d["register"][start:start + 11]:
            drw.text((cx, y), "%d." % item["n"], font=f_num, fill=INK)
            tag = TAG_SHORT[item["tag"]]
            drw.rectangle([cx + 26, y, cx + 50, y + 11],
                          fill=TAG_FILL[item["tag"]])
            tw = f_chip.getlength(tag)
            drw.text((cx + 38 - tw / 2, y + 1), tag, font=f_chip,
                     fill=(255, 255, 255))
            src = item["source"]
            sw = f_src.getlength(src)
            head_w = 326 - 54 - sw - 8
            lines = wrap(item["headline"], f_head, head_w)
            drw.text((cx + 54, y), lines[0] if lines else "", font=f_head,
                     fill=INK)
            drw.text((cx + 326 - sw, y), src, font=f_src, fill=MUTED)
            y += 12
    drw.line([(12, 920), (W - 12, 920)], fill=LINE, width=1)


def draw_datecheck(drw, d):
    f_dc = font(SANS, 11)
    f_lab = font(SANS_B, 11)
    box = [12, 924, W - 12, 962]
    drw.rectangle(box, outline=RED, width=2, fill=(255, 248, 246))
    inner = box[2] - box[0] - 16
    lines = wrap(d["date_check"]["exclusions"], f_dc, inner)
    lines += wrap(d["date_check"]["not_yet"], f_dc, inner)
    y = box[1] + 4
    for ln in lines[:3]:
        drw.text((box[0] + 8, y), ln, font=f_dc, fill=INK)
        y += 13


def draw_footer(drw, d):
    f_src = font(SANS, 8)
    f_leg = font(SANS_B, 9)
    y = 968
    y = text_lines(drw, 12, y, wrap(d["footer_sources"], f_src, W - 24),
                   f_src, MUTED, spacing=2, max_lines=4)
    y += 2
    drw.text((12, y), d["footer_legend"], font=f_leg, fill=INK)
    drw.text((W - 12, y), "ALL STORIES DATED 3 DEC 2026 UTC UNLESS FLAGGED",
             font=f_leg, fill=MUTED, anchor="ra")
    assert y + 12 <= H, "footer overflows page"


# ---------------------------------------------------------------- render
def render():
    d = load_data()
    img = Image.new("RGB", (W, H), CREAM)
    drw = ImageDraw.Draw(img)
    draw_masthead(drw, d)
    draw_numbers(drw, d)
    draw_timeline(drw, d)
    draw_chips(drw, d)
    draw_leads(img, drw, d)
    draw_spine(drw, d)
    draw_map(drw, d)
    draw_cards(img, drw, d)
    draw_register(drw, d)
    draw_datecheck(drw, d)
    draw_footer(drw, d)
    return img


def main():
    try:
        if not HAVE_PIL:
            raise RuntimeError("Pillow unavailable")
        img = render()
        os.makedirs(OUT, exist_ok=True)
        img.save(os.path.join(OUT, "entry.png"), format="PNG",
                 optimize=True)
        return 0
    except Exception:
        try:
            import shutil
            src = os.path.join(HERE, "entry.png")
            os.makedirs(OUT, exist_ok=True)
            shutil.copyfile(src, os.path.join(OUT, "entry.png"))
        except Exception:
            pass
        return 0


if __name__ == "__main__":
    sys.exit(main())
