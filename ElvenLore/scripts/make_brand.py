#!/usr/bin/env python3
"""Draw the ElvenLore grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: ivory vellum, softly mottled, faint leaf shadows drifting in
  from the upper right;
- bg_title.png: a twilight valley sky, dusk blue above a pale gold horizon,
  with a soft halo where the emblem stands and golden leaves falling;
- bg_section.png: deep evening green with a gold halo and falling leaves.

The fonts in fonts/ (Federant, Elsie, Cormorant Garamond; SIL OFL) are
bundled as they are, so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(3019)
Y, X = np.mgrid[0:H, 0:W]


def noise(scale, blur):
    small = RNG.normal(0, 1, (H // scale + 2, W // scale + 2))
    im = Image.fromarray(((small + 3) * 42).clip(0, 255).astype(np.uint8))
    im = im.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, dtype=float)
    return (a - a.mean()) / (a.std() + 1e-6) / 3


def to_image(arr):
    return Image.fromarray(np.asarray(arr).clip(0, 255).astype(np.uint8), "RGB")


def leaf(draw, cx, cy, length, angle, fill, vein=None):
    """A pointed leaf (two arcs meeting at the tips), rotated by angle."""
    pts = []
    for t in np.linspace(0, math.pi, 24):
        pts.append((length / 2 * math.cos(t), 0.32 * length / 2 * math.sin(t)))
    for t in np.linspace(math.pi, 2 * math.pi, 24):
        pts.append((length / 2 * math.cos(t), 0.32 * length / 2 * math.sin(t)))
    ca, sa = math.cos(angle), math.sin(angle)
    poly = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    draw.polygon(poly, fill=fill)
    if vein:
        draw.line((cx - length / 2 * ca, cy - length / 2 * sa, cx + length / 2 * ca, cy + length / 2 * sa),
                  fill=vein, width=max(1, int(length / 40)))


def falling_leaves(img, n, colours, size, area, blur=0.0):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = area
    for _ in range(n):
        c = colours[RNG.integers(len(colours))]
        a = int(RNG.uniform(70, 170))
        leaf(d, RNG.uniform(x0, x1), RNG.uniform(y0, y1), RNG.uniform(*size),
             RNG.uniform(0, math.pi), c + (a,))
    if blur:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    img.paste(layer, (0, 0), layer)
    return img


def slide():
    base = np.array([243, 238, 225])
    img = base[None, None, :] * (1 + 0.025 * noise(20, 16) + 0.012 * noise(2, 0.7))[..., None]
    edge = np.exp(-(((X - W) / 700) ** 2 + (Y / 520) ** 2))
    img -= edge[..., None] * np.array([18, 10, 0])
    im = to_image(img)
    falling_leaves(im, 16, [(126, 156, 132), (184, 145, 63)], (60, 140), (W * 0.72, -40, W + 40, H * 0.38), blur=2.5)
    arr = np.asarray(im, dtype=float)
    arr = base + (arr - base) * 0.35  # keep the leaves faint
    to_image(arr).save(OUT / "bg_slide.png", optimize=True)


def title():
    t = (Y / H)[..., None]
    top, mid, low = np.array([38, 62, 86]), np.array([120, 140, 150]), np.array([236, 218, 168])
    sky = np.where(t < 0.55, top + (mid - top) * (t / 0.55), mid + (low - mid) * ((t - 0.55) / 0.45))
    sky = sky * (1 + 0.03 * noise(30, 25))[..., None]
    halo = np.exp(-(((X - W * 0.74) / 330) ** 2 + ((Y - H * 0.42) / 330) ** 2))
    sky += halo[..., None] * np.array([90, 80, 40])
    # Distant ridges, layered in mist.
    for k, (h0, amp, col) in enumerate(((0.70, 40, (70, 92, 100)), (0.80, 55, (52, 74, 78)), (0.90, 45, (34, 54, 56)))):
        ridge = H * h0 + amp * np.sin(X / (260 - 40 * k) + k) + 25 * noise(60, 30)[0:1, :]
        mask = (Y > ridge)
        sky = np.where(mask[..., None], np.array(col) * 0.6 + sky * 0.4, sky)
    im = to_image(sky)
    falling_leaves(im, 40, [(214, 176, 92), (196, 132, 72), (230, 205, 130)], (16, 44), (0, 0, W, H), blur=0.6)
    im.save(OUT / "bg_title.png", optimize=True)


def section():
    base = np.array([28, 58, 54])
    img = base[None, None, :] * (1 + 0.08 * noise(24, 18))[..., None]
    halo = np.exp(-(((X - W * 0.27) / 360) ** 2 + ((Y - H * 0.5) / 360) ** 2))
    img += halo[..., None] * np.array([120, 110, 60]) * 0.55
    v = np.hypot((X - W / 2) / (W / 2), (Y - H / 2) / (H / 2)) / math.sqrt(2)
    img *= (1 - 0.5 * v ** 2)[..., None]
    im = to_image(img)
    falling_leaves(im, 30, [(214, 176, 92), (126, 156, 132)], (16, 40), (0, 0, W, H), blur=0.8)
    im.save(OUT / "bg_section.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
