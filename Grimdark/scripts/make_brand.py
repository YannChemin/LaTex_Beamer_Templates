#!/usr/bin/env python3
"""Draw the Grimdark grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: brushed gunmetal plate, panel seams, rivets, vignette;
- bg_title.png: dark nave with a pointed-arch window and light shafts;
- bg_section.png: deep blue-black with a glow behind the emblem.

The fonts in fonts/ are copied as they are from TeX Live (Cinzel, EB
Garamond, Missaali; SIL OFL), so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(40000)


def vignette(strength):
    """Radial darkening, 1 in the centre and 1 - strength in the corners."""
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / np.sqrt(2)
    return 1.0 - strength * np.clip(r, 0, 1) ** 1.6


def brushed(base, amount):
    """A flat colour with horizontal brush streaks and fine grain."""
    streak = RNG.normal(0, 1, (H, 1)) * 0.6 + RNG.normal(0, 1, (H, W)) * 0.4
    streak = np.array(
        Image.fromarray(((streak + 3) * 40).clip(0, 255).astype(np.uint8)).filter(
            ImageFilter.BoxBlur(3)
        ),
        dtype=float,
    )
    streak = (streak / 120.0 - 1.0) * amount
    img = np.empty((H, W, 3))
    for c in range(3):
        img[..., c] = base[c] * (1 + streak)
    return img


def to_image(arr):
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB")


def rivet(draw, x, y, r=7):
    draw.ellipse((x - r, y - r, x + r, y + r), fill=(22, 24, 28))
    draw.ellipse((x - r + 2, y - r + 2, x + r - 2, y + r - 2), fill=(58, 60, 64))
    draw.ellipse((x - r + 3, y - r + 3, x - 1, y - 1), fill=(96, 98, 102))


def slide():
    img = brushed((17, 19, 23), 0.35) * vignette(0.55)[..., None]
    im = to_image(img)
    d = ImageDraw.Draw(im)
    # Panel seams: a dark groove with a lit lower lip.
    for y in (H - 70,):
        d.line((0, y, W, y), fill=(6, 7, 9), width=3)
        d.line((0, y + 2, W, y + 2), fill=(40, 42, 46), width=1)
    for x, y in ((28, 28), (W - 28, 28), (28, H - 40), (W - 28, H - 40)):
        rivet(d, x, y)
    im.save(OUT / "bg_slide.png", optimize=True)


def title():
    y, x = np.mgrid[0:H, 0:W]
    base = brushed((12, 13, 17), 0.25)
    # Light shafts falling from the upper right.
    shaft = np.zeros((H, W))
    for x0, w, a in ((1250, 120, 0.5), (1420, 70, 0.35), (1560, 160, 0.3)):
        xc = x0 - (y * 0.45)
        shaft += a * np.exp(-(((x - xc) / w) ** 2)) * (1 - y / H) ** 0.7
    glow = np.exp(-(((x - 1420) / 420) ** 2 + ((y - 420) / 380) ** 2))
    img = base * vignette(0.7)[..., None]
    gold = np.array([200, 160, 70])
    img += (shaft[..., None] * 0.35 + glow[..., None] * 0.22) * gold
    im = to_image(img)
    # A pointed-arch window, traced in dim gold, with mullions.
    d = ImageDraw.Draw(im, "RGBA")
    cx, top, half, base_y = 1420, 140, 230, 1000
    spring = top + 300
    for k, col in ((0, (210, 170, 80, 150)), (18, (210, 170, 80, 70))):
        hw = half - k
        r = 2 * hw
        d.arc((cx - hw, spring - r, cx - hw + 2 * r, spring + r), 180, 240, fill=col, width=5)
        d.arc((cx + hw - 2 * r, spring - r, cx + hw, spring + r), 300, 360, fill=col, width=5)
        d.line((cx - hw, spring, cx - hw, base_y), fill=col, width=5)
        d.line((cx + hw, spring, cx + hw, base_y), fill=col, width=5)
    for xm in (cx - half / 3, cx + half / 3):
        d.line((xm, spring + 40, xm, base_y), fill=(210, 170, 80, 60), width=3)
    d.ellipse((cx - 70, spring - 130, cx + 70, spring + 10), outline=(210, 170, 80, 90), width=4)
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    im.save(OUT / "bg_title.png", optimize=True)


def section():
    y, x = np.mgrid[0:H, 0:W]
    base = brushed((10, 16, 32), 0.3) * vignette(0.6)[..., None]
    glow = np.exp(-(((x - 520) / 420) ** 2 + ((y - 540) / 360) ** 2))
    base += glow[..., None] * np.array([60, 80, 140]) * 0.6
    im = to_image(base)
    d = ImageDraw.Draw(im)
    for xx, yy in ((28, 28), (W - 28, 28), (28, H - 28), (W - 28, H - 28)):
        rivet(d, xx, yy)
    im.save(OUT / "bg_section.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
