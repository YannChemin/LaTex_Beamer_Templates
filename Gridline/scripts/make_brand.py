#!/usr/bin/env python3
"""Build the brand assets of the Gridline deck (fonts and grounds).

The Gridline look: an almost black ground, thin cyan light-lines with a soft glow,
a perspective grid floor under a single horizon, orange reserved for the
human side and the guardrails, concentric light discs as emblems.

- fonts: Orbitron (variable, wght 400-900) cut into static Bold and Black
  instances (XeTeX only reads a variable font's default instance), plus
  Rajdhani SemiBold/Bold. All SIL OFL. The fonts are already in fonts/;
  they are only re-cut when a folder holding Orbitron-VariableFont_wght.ttf
  (or static Orbitron-Bold/Black), Rajdhani-SemiBold/Bold and the two OFL
  texts is passed as the first argument (Google Fonts has both families).
- grounds: 1920 x 1080 PNGs: bg_slide (quiet grid), bg_section (grid floor
  and a disc), bg_title (deep grid floor, horizon glow); disc.png (emblem).

    python3 -I scripts/make_brand.py [FONTS_DIR]

SPDX-License-Identifier: Unlicense
"""

import math
import shutil
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]

VOID = (2, 5, 10)
CYAN = (111, 243, 255)
DEEP = (11, 110, 131)
ORANGE = (255, 122, 26)
W, H = 1920, 1080


def fonts(src):
    out = ROOT / "fonts"
    out.mkdir(exist_ok=True)
    var = src / "Orbitron-VariableFont_wght.ttf"
    if var.exists():
        for weight, name in ((700, "Bold"), (900, "Black")):
            font = TTFont(var)
            instantiateVariableFont(font, {"wght": weight}, inplace=True)
            # Own names per instance, or fontconfig cannot tell them apart.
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
    else:
        for name in ("Orbitron-Bold.ttf", "Orbitron-Black.ttf"):
            shutil.copy2(src / name, out / name)
    for name in ("Rajdhani-SemiBold.ttf", "Rajdhani-Bold.ttf",
                 "OFL-Orbitron.txt", "OFL-Rajdhani.txt"):
        shutil.copy2(src / name, out / name)


def glow(size, centre, rx, ry, colour, strength, blur):
    layer = Image.new("RGB", size, (0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = centre
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry),
              fill=tuple(int(c * strength) for c in colour))
    return layer.filter(ImageFilter.GaussianBlur(blur))


def lightline(img, xy, colour, width, halo):
    """A light-line: a blurred wide copy under a thin bright one."""
    halo_layer = Image.new("RGB", img.size, (0, 0, 0))
    ImageDraw.Draw(halo_layer).line(xy, fill=tuple(int(c * 0.55) for c in colour),
                                    width=width * 5)
    img.paste(ImageChops.add(img, halo_layer.filter(ImageFilter.GaussianBlur(halo))))
    ImageDraw.Draw(img).line(xy, fill=colour, width=width)


def flat_grid(img, step, alpha):
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, step):
        d.line((x, 0, x, H), fill=DEEP + (alpha,), width=1)
    for y in range(0, H, step):
        d.line((0, y, W, y), fill=DEEP + (alpha,), width=1)


def floor(img, horizon, alpha_max, vx=W // 2):
    """Perspective grid from the horizon down to the bottom edge."""
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(-30, 31):
        d.line((vx + i * 10, horizon, vx + i * 150, H), fill=CYAN + (alpha_max // 2,), width=2)
    y, step = horizon + 4, 5.0
    while y < H:
        a = min(alpha_max, 18 + int((y - horizon) * alpha_max / (H - horizon)))
        d.line((0, y, W, y), fill=CYAN + (a,), width=2)
        step *= 1.28
        y += int(step)
    # The floor fades into the horizon.
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for k in range(60):
        fd.line((0, horizon + k, W, horizon + k), fill=int(255 * (1 - k / 60)))
    img.paste(Image.new("RGB", (W, H), VOID), (0, 0), fade.filter(ImageFilter.GaussianBlur(6)))
    lightline(img, (0, horizon, W, horizon), CYAN, 2, 10)


def disc(size=900, rings=((0.98, 6), (0.86, 3), (0.62, 10), (0.50, 2), (0.30, 4))):
    """Concentric light rings with gaps, on transparency."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    halo = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    c = size / 2
    for k, (r, w) in enumerate(rings):
        rad = r * c - 10
        box = (c - rad, c - rad, c + rad, c + rad)
        gaps = [(20, 70), (200, 250)] if k % 2 == 0 else [(110, 140), (290, 320)]
        start = 0
        for g0, g1 in gaps + [(360, 360)]:
            for layer, width, col in ((halo, w * 4, CYAN + (90,)), (img, w, CYAN + (255,))):
                ImageDraw.Draw(layer).arc(box, start, g0, fill=col, width=width)
            start = g1
    halo = halo.filter(ImageFilter.GaussianBlur(10))
    return Image.alpha_composite(halo, img)


def backgrounds():
    fig = ROOT / "figures"
    fig.mkdir(exist_ok=True)
    # Content: very faint square grid, cool glow at the top, vignette.
    slide = Image.new("RGB", (W, H), VOID)
    slide = ImageChops.add(slide, glow((W, H), (W // 2, -200), 1200, 420, DEEP, 0.55, 160))
    flat_grid(slide, 64, 22)
    slide.save(fig / "bg_slide.png", optimize=True)

    # Section: floor in the lower half, a disc rising on the right.
    sect = Image.new("RGB", (W, H), VOID)
    sect = ImageChops.add(sect, glow((W, H), (W * 3 // 4, H // 2), 700, 300, DEEP, 0.7, 140))
    floor(sect, int(H * 0.62), 150, vx=W * 3 // 4)
    d = disc(640).resize((520, 520))
    sect.paste(d, (W - 760, 70), d)
    sect.save(fig / "bg_section.png", optimize=True)

    # Title: deep floor, bright horizon, orange counter-glow far left.
    title = Image.new("RGB", (W, H), VOID)
    title = ImageChops.add(title, glow((W, H), (W // 2, int(H * 0.6)), 1100, 160, CYAN, 0.22, 90))
    title = ImageChops.add(title, glow((W, H), (-150, int(H * 0.6)), 420, 120, ORANGE, 0.20, 90))
    floor(title, int(H * 0.6), 190)
    title.save(fig / "bg_title.png", optimize=True)

    disc().save(fig / "disc.png", optimize=True)


def main():
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
        if not src.exists():
            sys.exit(f"missing font source: {src}")
        fonts(src)
    backgrounds()
    print("brand assets written to fonts/ and figures/")


if __name__ == "__main__":
    main()
