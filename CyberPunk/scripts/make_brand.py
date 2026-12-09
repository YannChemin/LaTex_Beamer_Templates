#!/usr/bin/env python3
"""Build the brand assets of the CyberPunk (neon city) deck template.

- backgrounds: 16:9 PNGs at 1920 x 1080 with the neon city ground: void,
  cyan and magenta glows, CRT scanlines; the title ground adds a neon grid
  floor.
- logo: a placeholder brand, figures/logo_disc.png (four band arcs round a
  ring) and figures/wordmark_white.png ("BRAND" in Orbitron Black). Replace
  both with your own (a transparent emblem and a white wordmark) and renew
  \\cplogo and \\cpwordmark in the deck, or change WORDMARK below.
- fonts (only when a folder is given): Orbitron (variable, wght 400-900) is
  cut into static Bold and Black instances, because XeTeX only reads a
  variable font's default instance; Rajdhani SemiBold and Bold are copied as
  they are. Both are SIL OFL and on Google Fonts. The folder must hold
  Orbitron-VariableFont_wght.ttf, Rajdhani-SemiBold.ttf, Rajdhani-Bold.ttf,
  OFL-Orbitron.txt and OFL-Rajdhani.txt.

    python3 -I scripts/make_brand.py [FONTS_DIR]

SPDX-License-Identifier: Unlicense
"""

import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WORDMARK = "BRAND"

VOID = (7, 8, 14)
CYAN = (0, 240, 255)
MAGENTA = (255, 42, 109)
YELLOW = (252, 238, 10)
GREEN = (57, 255, 136)
DIM = (122, 134, 168)
W, H = 1920, 1080


def fonts(src):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont

    out = ROOT / "fonts"
    out.mkdir(exist_ok=True)
    for weight, name in ((700, "Bold"), (900, "Black")):
        font = TTFont(src / "Orbitron-VariableFont_wght.ttf")
        instantiateVariableFont(font, {"wght": weight}, inplace=True)
        # The instance keeps the default's "Regular" names; give each its
        # own, or fontconfig (Graphviz) cannot tell Bold from Black.
        font["OS/2"].usWeightClass = weight
        names = font["name"]
        for rec in list(names.names):
            if rec.nameID in (1, 2, 3, 4, 6, 16, 17, 25):
                names.removeNames(nameID=rec.nameID)
        names.setName("Orbitron", 1, 3, 1, 0x409)
        names.setName(name, 2, 3, 1, 0x409)
        names.setName(f"Orbitron {name}", 4, 3, 1, 0x409)
        names.setName(f"Orbitron-{name}", 6, 3, 1, 0x409)
        font.save(out / f"Orbitron-{name}.ttf")
    for name in ("Rajdhani-SemiBold.ttf", "Rajdhani-Bold.ttf",
                 "OFL-Orbitron.txt", "OFL-Rajdhani.txt"):
        shutil.copy2(src / name, out / name)


def logo():
    """A placeholder emblem and wordmark, on transparency."""
    size = 600
    disc = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(disc)
    box = (30, 30, size - 30, size - 30)
    for (a0, a1), col in zip(((200, 290), (295, 385), (30, 100), (105, 195)),
                             (GREEN, YELLOW, DIM, CYAN)):
        d.arc(box, a0, a1, fill=col + (255,), width=46)
    d.ellipse((190, 190, size - 190, size - 190), outline=(230, 241, 255, 255), width=22)
    disc.save(ROOT / "figures/logo_disc.png", optimize=True)

    font = ImageFont.truetype(str(ROOT / "fonts/Orbitron-Black.ttf"), 120)
    l, t, r, b = font.getbbox(WORDMARK)
    mark = Image.new("RGBA", (r - l + 20, b - t + 20), (0, 0, 0, 0))
    ImageDraw.Draw(mark).text((10 - l, 10 - t), WORDMARK, font=font, fill=(255, 255, 255, 255))
    mark.save(ROOT / "figures/wordmark_white.png", optimize=True)


def glow(size, centre, radius, colour, strength):
    layer = Image.new("RGB", size, (0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = centre
    d.ellipse((cx - radius, cy - radius * 0.6, cx + radius, cy + radius * 0.6),
              fill=tuple(int(c * strength) for c in colour))
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.45))


def scanlines(img, alpha=7):
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(0, img.height, 4):
        d.line((0, y, img.width, y), fill=(255, 255, 255, alpha))


def ground(glows):
    base = Image.new("RGB", (W, H), VOID)
    for g in glows:
        base = ImageChops.add(base, g)
    return base


def backgrounds():
    fig = ROOT / "figures"
    # Content slides: quiet, so tables stay legible.
    slide = ground([glow((W, H), (0, -60), 700, CYAN, 0.10),
                    glow((W, H), (W, -60), 700, MAGENTA, 0.10)])
    scanlines(slide, 6)
    slide.save(fig / "bg_slide.png", optimize=True)

    # Section dividers: stronger magenta from the right.
    sect = ground([glow((W, H), (W + 100, H // 2), 700, MAGENTA, 0.16),
                   glow((W, H), (-100, H), 700, CYAN, 0.14)])
    scanlines(sect, 8)
    sect.save(fig / "bg_section.png", optimize=True)

    # Title: neon grid floor under a magenta horizon.
    title = ground([glow((W, H), (W // 2, int(H * 0.66)), 760, MAGENTA, 0.20),
                    glow((W, H), (0, 0), 700, CYAN, 0.14)])
    d = ImageDraw.Draw(title, "RGBA")
    horizon, vx = int(H * 0.66), W // 2
    for i in range(-24, 25):
        x0 = vx + i * 160
        d.line((vx + i * 8, horizon, x0, H), fill=CYAN + (70,), width=2)
    y, step = horizon, 6
    while y < H:
        d.line((0, y, W, y), fill=CYAN + (min(90, 25 + (y - horizon) // 4),),
               width=2)
        step *= 1.32
        y += int(step)
    d.line((0, horizon, W, horizon), fill=MAGENTA + (200,), width=3)
    scanlines(title, 8)
    title.save(fig / "bg_title.png", optimize=True)


def main():
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
        if not src.exists():
            sys.exit(f"missing font source: {src}")
        fonts(src)
    logo()
    backgrounds()
    print("brand assets written to figures/")


if __name__ == "__main__":
    main()
