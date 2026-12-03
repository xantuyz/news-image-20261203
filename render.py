#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261203.

Build-time only. Draws a 1024x1024 front-page image summarising the world
news of Thursday 3 December 2026 (early edition). PIL is used here only;
the graded entrypoint (main.py) never imports PIL.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

TEAL_DARK = (11, 43, 51)      # #0B2B33
TEAL = (14, 58, 68)           # #0E3A44
TEAL_PANEL = (17, 66, 77)
AMBER = (232, 163, 61)        # #E8A33D
CREAM = (245, 239, 227)       # #F5EFE3
CREAM_DIM = (214, 206, 190)
WHITE = (255, 255, 255)
SKY = (126, 180, 196)
RED = (198, 74, 54)
GREEN = (94, 158, 110)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy wrap into lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt_path, size, max_w, max_lines):
    """Shrink font until text wraps into at most max_lines."""
    while size > 18:
        fnt = font(fnt_path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 2
    fnt = font(fnt_path, size)
    return fnt, wrap(draw, text, fnt, max_w)


def chip(draw, x, y, label, fg=TEAL_DARK, bg=AMBER):
    fnt = font(FONT_BOLD, 20)
    tw = draw.textlength(label, font=fnt)
    pad = 10
    draw.rounded_rectangle([x, y, x + tw + 2 * pad, y + 30], radius=6, fill=bg)
    draw.text((x + pad, y + 4), label, font=fnt, fill=fg)
    return x + tw + 2 * pad


def draw_globe_thermo(draw, cx, cy, r):
    """Globe with a rising amber thermometer column through it."""
    # globe
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(23, 84, 98),
                 outline=CREAM, width=4)
    # abstract land blobs (cream, low detail)
    draw.ellipse([cx - r + 18, cy - r + 30, cx - r + 78, cy - r + 78], fill=CREAM)
    draw.ellipse([cx + 8, cy + 6, cx + r - 14, cy + r - 34], fill=CREAM)
    draw.ellipse([cx - r + 34, cy + r - 62, cx - r + 84, cy + r - 18], fill=CREAM)
    # thermometer tube rising through the globe
    tw = 34
    tx0, tx1 = cx - tw // 2, cx + tw // 2
    top = cy - r - 58
    bot = cy + r - 8
    draw.rounded_rectangle([tx0, top, tx1, bot], radius=17, fill=(8, 32, 40),
                           outline=CREAM, width=3)
    # amber mercury, high column
    fill_top = top + 34
    draw.rounded_rectangle([tx0 + 5, fill_top, tx1 - 5, bot - 4], radius=12, fill=AMBER)
    # bulb
    draw.ellipse([cx - 34, bot - 22, cx + 34, bot + 46], fill=AMBER,
                 outline=CREAM, width=3)
    # tick marks
    for i in range(5):
        yy = top + 22 + i * 26
        draw.line([tx1 + 2, yy, tx1 + 16, yy], fill=CREAM, width=3)


def draw_shop_fire(draw, x, y, w, h):
    """Burning shopfront: broken roofline, amber flame held inside."""
    draw.rectangle([x, y + 34, x + w, y + h], fill=(31, 74, 86), outline=CREAM, width=3)
    # broken roof
    draw.polygon([(x - 6, y + 38), (x + w * 0.42, y + 4), (x + w * 0.62, y + 26),
                  (x + w, y + 10), (x + w + 6, y + 38)], fill=(58, 44, 40))
    # door + window
    draw.rectangle([x + 14, y + h - 62, x + 58, y + h - 6], fill=(8, 32, 40),
                   outline=CREAM, width=2)
    draw.rectangle([x + w - 66, y + 52, x + w - 14, y + h - 62], fill=(8, 32, 40),
                   outline=CREAM, width=2)
    # flame (amber, contained)
    fx = x + w // 2
    draw.polygon([(fx - 26, y + h - 6), (fx - 8, y + 66), (fx, y + 44),
                  (fx + 10, y + 70), (fx + 26, y + h - 6)], fill=AMBER)
    draw.polygon([(fx - 12, y + h - 6), (fx, y + 82), (fx + 12, y + h - 6)],
                 fill=(244, 214, 140))
    # smoke
    for i, (sx, sy, sr) in enumerate([(x + 30, y - 6, 8), (x + 52, y - 18, 11),
                                     (x + 78, y - 8, 7)]):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(160, 160, 150))


def draw_embassy(draw, x, y, w, h):
    """Embassy facade, standing, one cracked window, German tricolour accent."""
    draw.rectangle([x, y + 22, x + w, y + h], fill=(31, 74, 86), outline=CREAM, width=3)
    # roofline
    draw.rectangle([x - 4, y + 14, x + w + 4, y + 26], fill=AMBER)
    # windows: 3 columns x 2 rows; middle top cracked
    for r in range(2):
        for c in range(3):
            wx = x + 16 + c * 52
            wy = y + 40 + r * 56
            draw.rectangle([wx, wy, wx + 34, wy + 38], fill=(8, 32, 40),
                           outline=CREAM, width=2)
            if r == 0 and c == 1:
                draw.line([wx, wy, wx + 34, wy + 38], fill=CREAM, width=2)
                draw.line([wx + 34, wy, wx, wy + 38], fill=CREAM, width=2)
                draw.line([wx + 17, wy, wx + 10, wy + 38], fill=CREAM, width=2)
    # plaque
    draw.rectangle([x + 6, y + h - 30, x + w - 6, y + h - 8], fill=AMBER)
    fnt = font(FONT_BOLD, 12)
    label = "GERMAN EMBASSY"
    tw = draw.textlength(label, font=fnt)
    draw.text((x + (w - tw) / 2, y + h - 29), label, font=fnt, fill=TEAL_DARK)
    # flag accent: black-red-gold stripes
    for i, col in enumerate([(20, 20, 20), (198, 40, 40), (232, 180, 40)]):
        draw.rectangle([x + w - 30, y - 12 + i * 5, x + w - 8, y - 8 + i * 5], fill=col)


def draw_tent(draw, x, y, w, h):
    """Camping tent marked INE on a tiled floor."""
    # floor tiles
    for i in range(4):
        tx = x + i * (w // 4)
        draw.line([tx, y + h - 26, tx, y + h], fill=(120, 140, 140), width=2)
    draw.line([x, y + h - 26, x + w, y + h - 26], fill=(120, 140, 140), width=2)
    # tent
    draw.polygon([(x + 8, y + h - 26), (x + w // 2, y + 14), (x + w - 8, y + h - 26)],
                 fill=(232, 163, 61), outline=CREAM, width=3)
    draw.polygon([(x + w // 2 - 16, y + h - 26), (x + w // 2, y + h - 62),
                  (x + w // 2 + 16, y + h - 26)], fill=(8, 32, 40))
    fnt = font(FONT_BOLD, 24)
    label = "INE"
    tw = draw.textlength(label, font=fnt)
    draw.text((x + (w - tw) / 2, y + 44), label, font=fnt, fill=TEAL_DARK)


def draw_parliament(draw, x, y, w, h):
    """Simple parliament building with columns and a NEW GOVERNMENT sign."""
    draw.rectangle([x, y + 26, x + w, y + h], fill=(31, 74, 86), outline=CREAM, width=3)
    # pediment
    draw.polygon([(x - 4, y + 30), (x + w // 2, y + 2), (x + w + 4, y + 30)], fill=AMBER)
    # columns
    for i in range(4):
        cx = x + 18 + i * 36
        draw.rectangle([cx, y + 44, cx + 16, y + h - 34], fill=CREAM)
    # sign
    draw.rectangle([x + 6, y + h - 30, x + w - 6, y + h - 8], fill=AMBER)
    fnt = font(FONT_BOLD, 12)
    label = "NEW GOVERNMENT"
    tw = draw.textlength(label, font=fnt)
    draw.text((x + (w - tw) / 2, y + h - 29), label, font=fnt, fill=TEAL_DARK)


def draw_file(draw, x, y, w, h):
    """Closed file folder labelled SENATE PASSED."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(31, 74, 86),
                           outline=CREAM, width=3)
    draw.rectangle([x + 10, y + 8, x + w - 10, y + 22], fill=AMBER)
    for i in range(3):
        yy = y + 62 + i * 12
        draw.line([x + 14, yy, x + w - 14, yy], fill=(150, 165, 165), width=3)


def main():
    img = Image.new("RGB", (W, H), TEAL_DARK)
    d = ImageDraw.Draw(img)

    # ---- Masthead 0-118 ----
    f_mast = font(FONT_BOLD, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=CREAM)
    d.rectangle([64, 104, W - 64, 110], fill=AMBER)

    # ---- Date line 118-150 ----
    d.rectangle([0, 118, W, 150], fill=TEAL)
    f_date = font(FONT_BOLD, 26)
    d.text((32, 120), "THURSDAY, 3 DECEMBER 2026", font=f_date, fill=AMBER)
    f_ed = font(FONT_BOLD, 22)
    ed = "EARLY EDITION"
    d.text((W - 32 - d.textlength(ed, font=f_ed), 122), ed, font=f_ed, fill=CREAM)

    # ---- Lead hero 150-520 ----
    d.rectangle([0, 150, W, 520], fill=TEAL_PANEL)
    draw_globe_thermo(d, 200, 335, 118)
    chip(d, 392, 176, "CLIMATE")
    f_lead, lead_lines = fit_lines(d, "Warmest November on Record",
                                   FONT_BOLD, 54, 600, 2)
    yy = 216
    for ln in lead_lines:
        d.text((392, yy), ln, font=f_lead, fill=CREAM)
        yy += f_lead.size + 6
    f_deck = font(FONT_REG, 27)
    d.text((392, yy + 10), "November 2026 \u2014 2.05\u00b0C above", font=f_deck, fill=CREAM_DIM)
    d.text((392, yy + 44), "pre-industrial levels", font=f_deck, fill=CREAM_DIM)
    f_src = font(FONT_REG, 22)
    d.text((392, yy + 84), "Copernicus data", font=f_src, fill=AMBER)

    # ---- Grid 2x2, 520-884 ----
    cells = [
        ("UNREST", "Papua Unrest Leaves At Least 17 Dead",
         "Indonesia \u2014 Jayapura, Paniai", draw_shop_fire),
        ("CONFLICT", "German Embassy Damaged in Russian Attack",
         "Kyiv, Ukraine", draw_embassy),
        ("POLITICS", "Opposition Camps at INE",
         "Mexico \u2014 INE rules", draw_tent),
        ("INSTITUTIONS", "Eisenkot Nears Deal to Form Government",
         "Israel \u2014 deadline 6 Dec", draw_parliament),
    ]
    gx, gy = 0, 520
    cw, chh = 512, 182
    for i, (cat, head, deck, painter) in enumerate(cells):
        cx = gx + (i % 2) * cw
        cy = gy + (i // 2) * chh
        bg = TEAL if (i % 2 == 0) else TEAL_DARK
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=bg)
        d.rectangle([cx, cy, cx + cw, cy + 2], fill=AMBER)
        if i % 2 == 1:
            d.rectangle([cx, cy, cx + 2, cy + chh], fill=AMBER)
        # illustration left
        painter(d, cx + 18, cy + 22, 148, 138)
        tx = cx + 184
        chip(d, tx, cy + 18, cat)
        f_h, h_lines = fit_lines(d, head, FONT_BOLD, 30, cw - 200, 3)
        yy = cy + 52
        for ln in h_lines:
            d.text((tx, yy), ln, font=f_h, fill=CREAM)
            yy += f_h.size + 2
        f_d = font(FONT_REG, 22)
        d.text((tx, yy + 2), deck, font=f_d, fill=CREAM_DIM)

    # ---- Strip 884-952 ----
    d.rectangle([0, 884, W, 952], fill=TEAL)
    d.rectangle([0, 884, W, 886], fill=AMBER)
    draw_file(d, 32, 896, 120, 44)
    chip(d, 176, 904, "LAW")
    f_strip = font(FONT_BOLD, 25)
    d.text((268, 910), "Senate Passes Epstein Files Bill", font=f_strip, fill=CREAM)
    f_strip2 = font(FONT_REG, 26)
    d.text((268, 906), "", font=f_strip2, fill=CREAM_DIM)
    f_sent = font(FONT_BOLD, 24)
    sent = "Sent to Trump"
    d.text((W - 32 - d.textlength(sent, font=f_sent), 910), sent,
           font=f_sent, fill=AMBER)

    # ---- Footer 952-1024 ----
    d.rectangle([0, 952, W, H], fill=TEAL_DARK)
    f_f = font(FONT_REG, 19)
    d.text((32, 962), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera \u00b7 Copernicus",
           font=f_f, fill=CREAM_DIM)
    d.text((32, 988), "Thursday, 3 December 2026 \u2014 early edition, compiled at 00:14 UTC.",
           font=f_f, fill=CREAM_DIM)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
