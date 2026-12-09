#!/usr/bin/env python3
"""Draw the DwarvenLore grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: dark stone of great ashlar blocks, a green cast from the
  marble, the warm light of a forge rising from below;
- bg_title.png: a symmetric hall under the mountain: green marble pillars
  with gold capitals receding to a glowing centre, an Art Deco sunburst
  behind, gold floor lines converging;
- bg_section.png: polished dark green marble with gold-lit veins.

The fonts in fonts/ (Marcellus SC, Federo, Josefin Sans, Cabin; SIL OFL)
are bundled as they are, so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(2941)
Y, X = np.mgrid[0:H, 0:W]

STONE = np.array([26, 30, 29])
MARBLE = np.array([24, 54, 48])
GOLD = np.array([214, 172, 82])
FORGE = np.array([224, 122, 46])


def noise(scale, blur):
    """Smooth noise in about [-1, 1]."""
    small = RNG.normal(0, 1, (H // scale + 2, W // scale + 2))
    im = Image.fromarray(((small + 3) * 42).clip(0, 255).astype(np.uint8))
    im = im.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, dtype=float)
    return (a - a.mean()) / (a.std() + 1e-6) / 3


def vignette(strength):
    r = np.hypot((X - W / 2) / (W / 2), (Y - H / 2) / (H / 2)) / math.sqrt(2)
    return 1 - strength * r.clip(0, 1) ** 1.8


def save(img, name):
    Image.fromarray(np.asarray(img).clip(0, 255).astype(np.uint8), "RGB").save(OUT / name, optimize=True)


def slide():
    grain = 1 + 0.10 * noise(10, 4) + 0.05 * noise(2, 0.8)
    img = STONE[None, None, :] * grain[..., None]
    # Ashlar joints: long blocks in courses, offset course by course.
    joints = np.zeros((H, W))
    course = 180
    for row in range(H // course + 1):
        y0 = row * course
        joints[max(0, y0 - 1):y0 + 2, :] = 1
        off = (row % 2) * 260
        for x0 in range(-off, W, 520):
            if 0 <= x0 < W:
                joints[y0:y0 + course, max(0, x0 - 1):x0 + 2] = 1
    joints = np.asarray(Image.fromarray((joints * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), dtype=float) / 255
    img *= (1 - 0.35 * joints)[..., None]
    forge = np.exp(-(((X - W / 2) / 900) ** 2 + ((Y - H * 1.15) / 420) ** 2))
    img += forge[..., None] * FORGE * 0.22
    img *= vignette(0.55)[..., None]
    save(img, "bg_slide.png")


def title():
    vx, vy = W / 2, H * 0.40
    img = STONE[None, None, :] * (1 + 0.06 * noise(8, 3))[..., None] * 0.8
    # Sunburst: alternating wedges round the centre, fading outwards.
    ang = np.arctan2(Y - vy, X - vx)
    wedge = (np.floor((ang + math.pi) / (2 * math.pi) * 48) % 2)
    dist = np.hypot(X - vx, Y - vy)
    img += (wedge * np.exp(-dist / 650))[..., None] * GOLD * 0.10
    img += np.exp(-dist / 260)[..., None] * GOLD * 0.30
    im = Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")
    # Floor lines converging on the centre.
    for k in range(-14, 15):
        d.line((vx + k * 12, H * 0.62, vx + k * 150, H), fill=(214, 172, 82, 50), width=2)
    for y in (0.66, 0.72, 0.80, 0.91):
        d.line((0, H * y, W, H * y), fill=(214, 172, 82, 35), width=2)
    # Pillars, from the back to the front, in mirrored pairs.
    for depth in range(5, -1, -1):
        s = 0.42 + 0.14 * (5 - depth)            # scale grows to the front
        off = 170 + 175 * (5 - depth) ** 1.22    # distance from the axis
        pw, top, bot = 120 * s, vy - 600 * s, H * 0.62 + 130 * s
        shade = 0.45 + 0.11 * (5 - depth)
        for side in (-1, 1):
            cx = vx + side * off
            x0, x1 = cx - pw / 2, cx + pw / 2
            body = tuple(int(c * shade) for c in MARBLE) + (255,)
            d.rectangle((x0, top, x1, bot), fill=body)
            # Fluting and the edge lit by the centre.
            for f in range(1, 4):
                xf = x0 + f * pw / 4
                d.line((xf, top, xf, bot), fill=(0, 0, 0, 60), width=max(1, int(2 * s)))
            lit = x0 if side > 0 else x1
            d.line((lit, top, lit, bot), fill=(214, 172, 82, int(120 * s)), width=max(1, int(3 * s)))
            # Stepped capital and base in gold.
            for k, wext in enumerate((1.0, 0.7, 0.4)):
                h = 14 * s
                ext = wext * 26 * s
                d.rectangle((x0 - ext, top - (k + 1) * h, x1 + ext, top - k * h),
                            fill=(int(170 * shade + 40), int(135 * shade + 30), int(60 * shade + 10), 255))
                d.rectangle((x0 - ext, bot + k * h, x1 + ext, bot + (k + 1) * h),
                            fill=(int(150 * shade + 30), int(120 * shade + 20), int(55 * shade + 10), 255))
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    arr = np.asarray(im, dtype=float) * vignette(0.6)[..., None]
    save(arr, "bg_title.png")


def section():
    # Veins: level lines of a warped field.
    warp = noise(270, 140) * 1.4 + noise(60, 30) * 0.10
    field = X / W * 4.0 + Y / H * 2.2 + warp
    vein = np.exp(-((np.sin(field * math.pi) / 0.07) ** 2))
    vein += 0.5 * np.exp(-((np.sin(field * math.pi * 2.7 + 1) / 0.05) ** 2))
    vein = np.asarray(Image.fromarray((vein.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), dtype=float) / 255
    base = MARBLE[None, None, :] * (0.75 + 0.25 * noise(16, 10))[..., None]
    img = base + vein[..., None] * np.array([120, 112, 70]) * 0.45
    glow = np.exp(-(((X - W * 0.28) / 700) ** 2 + ((Y - H * 0.5) / 520) ** 2))
    img = img * (0.55 + 0.7 * glow)[..., None] + glow[..., None] * GOLD * 0.10
    img *= vignette(0.65)[..., None]
    save(img, "bg_section.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
