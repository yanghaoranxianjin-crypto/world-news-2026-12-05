#!/usr/bin/env python3
"""Compose the make.fun news-image entry at the gate's size limits.

Renders a 1024x1024 poster (the competition gate accepts a whole PNG or
JPEG of at most 1 MiB and 1024x1024 px) summarising the world news of
Friday, December 5, 2026: twelve stories, five continents, every picture
labelled with its continent, a short headline and its news source.

Reads news.json + assets/*.png, writes entry.png next to this script.
If the plain PNG exceeds 1 MiB it falls back to a 256-colour palette PNG.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576

W = H = 1024
MARGIN = 30
GAP = 12
COLS = 4
BG = (9, 12, 17)
PANEL = (17, 22, 30)
WHITE = (238, 242, 246)
GRAY = (148, 160, 175)
GREEN = (43, 255, 158)

CONTINENT_COLORS = {
    "ASIA": (255, 180, 84),
    "EUROPE": (108, 178, 255),
    "AFRICA": (123, 228, 149),
    "SOUTH AMERICA": (255, 138, 123),
    "NORTH AMERICA": (195, 155, 255),
    "OCEANIA": (111, 227, 216),
}

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def crop_to(img, tw, th):
    scale = max(tw / img.width, th / img.height)
    img = img.resize((int(img.width * scale) + 1, int(img.height * scale) + 1))
    x = (img.width - tw) // 2
    y = (img.height - th) // 2
    return img.crop((x, y, x + tw, y + th))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def build():
    with open(os.path.join(HERE, "news.json"), encoding="utf-8") as fh:
        stories = json.load(fh)
    assert len(stories) >= 10, "need at least 10 labelled news pictures"

    tile_w = (W - 2 * MARGIN - (COLS - 1) * GAP) // COLS
    tag_f = font(F_MONO_B, 15)
    head_f = font(F_SANS_B, 19)
    src_f = font(F_SANS, 12)

    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    label_h = 0
    wrapped = []
    for s in stories:
        lines = wrap(probe, s["short"], head_f, tile_w - 16)
        wrapped.append(lines)
        label_h = max(label_h, 8 + 20 + len(lines) * 24 + 18 + 6)

    header_h = 168
    footer_h = 54
    rows = (len(stories) + COLS - 1) // COLS
    row_h = (H - header_h - footer_h - (rows - 1) * GAP) // rows
    img_h = row_h - label_h

    canvas = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    d.text((MARGIN, 22), "MAKE.FUN · NEWS-IMAGE BOUNTY", font=font(F_MONO_B, 19), fill=GREEN)
    d.text((MARGIN, 48), "THE WORLD IN A DAY", font=font(F_SERIF_B, 62), fill=WHITE)
    d.text((MARGIN, 126), "Friday, December 5, 2026 — twelve stories, five continents",
           font=font(F_SANS, 22), fill=GRAY)
    d.line([(MARGIN, header_h - 10), (W - MARGIN, header_h - 10)], fill=(38, 48, 62), width=2)

    for i, s in enumerate(stories):
        r, c = divmod(i, COLS)
        x = MARGIN + c * (tile_w + GAP)
        y = header_h + r * (row_h + GAP)
        tile = Image.open(os.path.join(ASSETS, s["file"])).convert("RGB")
        canvas.paste(crop_to(tile, tile_w, img_h), (x, y))
        d.rectangle([x, y + img_h, x + tile_w, y + img_h + label_h], fill=PANEL)
        ty = y + img_h + 8
        d.text((x + 8, ty), s["continent"], font=tag_f, fill=CONTINENT_COLORS.get(s["continent"], GREEN))
        ty += 22
        for ln in wrapped[i]:
            d.text((x + 8, ty), ln, font=head_f, fill=WHITE)
            ty += 24
        d.text((x + 8, y + img_h + label_h - 20), "Src: " + s["source"], font=src_f, fill=GRAY)

    fy = H - footer_h + 10
    d.line([(MARGIN, fy - 8), (W - MARGIN, fy - 8)], fill=(38, 48, 62), width=2)
    d.text((MARGIN, fy), "Stories as reported Dec 5, 2026, sources labelled per story. Pictures: original AI illustrations.",
           font=font(F_SANS, 13), fill=GRAY)
    d.text((MARGIN, fy + 18), "Full headlines and source list: see news.json / README.md in this repo.",
           font=font(F_SANS, 13), fill=GRAY)

    canvas.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    if size > MAX_BYTES:
        canvas.quantize(colors=256, dither=Image.Dither.FLOYDSTEINBERG).save(OUT, optimize=True)
        size = os.path.getsize(OUT)
    print("saved", OUT, canvas.size, size, "bytes")
    return size


if __name__ == "__main__":
    build()
