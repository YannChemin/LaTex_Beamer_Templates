#!/usr/bin/env python3
"""Draw the JaegerLore grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: dark steel plating, seams and rivets, a faint HUD grid,
  cold light from above;
- bg_title.png: a hangar bay open on a stormy night sea: rain, floodlight
  beams, hazard-striped door jambs, deck markings, and a giant machine
  standing in silhouette, its chest reactor glowing;
- bg_section.png: a red desert at dusk, mesas and dust haze, the hulk of a
  fallen machine half buried in the sand.

Drawn at twice the size and reduced, for smooth edges. The fonts in fonts/
(Saira Stencil One, Barlow Condensed, Share Tech Mono; SIL OFL) are
bundled as they are, so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
S = 2
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(2013)


def noise(w, h, scale, blur):
    small = RNG.normal(0, 1, (h // scale + 2, w // scale + 2))
    im = Image.fromarray(((small + 3) * 42).clip(0, 255).astype(np.uint8))
    im = im.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, dtype=float)
    return (a - a.mean()) / (a.std() + 1e-6) / 3


def to_image(arr):
    return Image.fromarray(np.asarray(arr).clip(0, 255).astype(np.uint8), "RGB")


def vignette(arr, k):
    h, w = arr.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    v = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)) / math.sqrt(2)
    return arr * (1 - k * v ** 2)[..., None]


def slide():
    base = np.array([20, 28, 34])
    y = np.mgrid[0:H, 0:W][0] / H
    img = base * (1.25 - 0.35 * y)[..., None] * (1 + 0.06 * noise(W, H, 24, 16) + 0.03 * noise(W, H, 2, 0.6))[..., None]
    im = to_image(img)
    d = ImageDraw.Draw(im)
    # Plates: a staggered grid of seams with rivets along them.
    rows = [0, 270, 540, 810, 1080]
    for r, y0 in enumerate(rows[:-1]):
        y1 = rows[r + 1]
        d.line((0, y0, W, y0), fill=(10, 14, 18), width=3)
        d.line((0, y0 + 3, W, y0 + 3), fill=(40, 52, 60), width=1)
        off = 0 if r % 2 else 240
        for x in range(off, W + 480, 480):
            d.line((x, y0, x, y1), fill=(10, 14, 18), width=3)
            d.line((x + 3, y0, x + 3, y1), fill=(40, 52, 60), width=1)
            for yy in (y0 + 18, y1 - 18):
                for xx in (x + 18, x - 18):
                    d.ellipse((xx - 4, yy - 4, xx + 4, yy + 4), fill=(46, 58, 66))
                    d.ellipse((xx - 2, yy - 3, xx + 1, yy), fill=(70, 84, 92))
    # A faint HUD grid.
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill=(26, 40, 48), width=1)
    for yy in range(0, H, 60):
        d.line((0, yy, W, yy), fill=(26, 40, 48), width=1)
    arr = np.asarray(im, dtype=float)
    base2 = np.array([18, 26, 32])
    arr = base2 + (arr - base2) * 0.55
    to_image(vignette(arr, 0.5)).save(OUT / "bg_slide.png", optimize=True)


def machine(d, cx, base_y, hgt, fill, glow_col):
    """A giant machine in silhouette, built of blocks: no particular design."""
    u = hgt / 10
    P = lambda pts: [(cx + x * u, base_y - y * u) for x, y in pts]
    # Legs.
    for s in (-1, 1):
        d.polygon(P([(s * 0.5, 0), (s * 1.8, 0), (s * 1.7, 1.2), (s * 1.5, 1.4), (s * 1.6, 3.6), (s * 0.6, 3.6), (s * 0.7, 1.4), (s * 0.4, 1.2)]), fill=fill)
        d.polygon(P([(s * 0.5, 3.6), (s * 1.7, 3.6), (s * 1.5, 4.9), (s * 0.4, 4.9)]), fill=fill)
    # Hips, waist, chest.
    d.polygon(P([(-1.9, 4.6), (1.9, 4.6), (1.6, 5.3), (-1.6, 5.3)]), fill=fill)
    d.polygon(P([(-1.0, 5.2), (1.0, 5.2), (1.2, 6.0), (-1.2, 6.0)]), fill=fill)
    d.polygon(P([(-2.2, 5.9), (2.2, 5.9), (2.6, 7.6), (1.9, 8.2), (-1.9, 8.2), (-2.6, 7.6)]), fill=fill)
    # Shoulders and arms.
    for s in (-1, 1):
        d.polygon(P([(s * 2.0, 7.2), (s * 3.6, 7.6), (s * 3.9, 8.5), (s * 2.6, 8.7), (s * 1.9, 8.2)]), fill=fill)
        d.polygon(P([(s * 2.9, 7.6), (s * 3.7, 7.6), (s * 3.6, 5.6), (s * 3.0, 5.6)]), fill=fill)
        d.polygon(P([(s * 2.85, 5.7), (s * 3.75, 5.7), (s * 3.9, 3.9), (s * 2.9, 3.9)]), fill=fill)
        d.polygon(P([(s * 2.8, 3.9), (s * 4.0, 3.9), (s * 3.8, 3.1), (s * 3.0, 3.1)]), fill=fill)
    # Head, low between the shoulders, with a visor slit.
    d.polygon(P([(-0.6, 8.1), (0.6, 8.1), (0.5, 8.9), (-0.5, 8.9)]), fill=fill)
    d.rectangle(P([(-0.4, 8.55), (0.4, 8.45)])[0] + P([(0.4, 8.45)])[0], fill=(120, 220, 240))
    # The reactor in the chest.
    rx, ry = cx, base_y - 7.1 * u
    for k, a in ((1.0, 60), (0.75, 140), (0.5, 230)):
        r = 0.55 * u * k
        d.ellipse((rx - r, ry - r, rx + r, ry + r), fill=tuple(int(c * a / 255) + int(f * (1 - a / 255)) for c, f in zip(glow_col, fill)))
    return rx, ry


def title():
    w, h = W * S, H * S
    yy, xx = np.mgrid[0:h, 0:w]
    # The night beyond the bay: storm clouds over a dark sea.
    sky = np.array([18, 30, 44]) + np.array([20, 34, 46]) * (yy / h)[..., None]
    sky = sky * (1 + 0.25 * noise(w, h, 60, 40) + 0.08 * noise(w, h, 12, 6))[..., None]
    horizon = h * 0.58
    sea = (yy > horizon)
    sky = np.where(sea[..., None], np.array([10, 24, 34]) * (1 + 0.2 * noise(w, h, 8, 3))[..., None], sky)
    img = to_image(sky)
    d = ImageDraw.Draw(img)
    # The giant, standing on the bay apron, back-lit.
    rx, ry = machine(d, w * 0.70, h * 0.98, h * 0.92, (12, 16, 20), (255, 150, 60))
    # Bay door jambs with hazard stripes, and the lintel.
    for x0, x1 in ((0, w * 0.06), (w * 0.94, w)):
        d.rectangle((x0, 0, x1, h), fill=(30, 36, 40))
    d.rectangle((0, 0, w, h * 0.07), fill=(30, 36, 40))
    for x0, x1 in ((w * 0.06 - 26 * S, w * 0.06), (w * 0.94, w * 0.94 + 26 * S)):
        for k in range(-2, int(h / (40 * S)) + 2):
            y0 = k * 40 * S
            d.polygon([(x0, y0), (x1, y0 - 26 * S), (x1, y0 - 6 * S), (x0, y0 + 20 * S)], fill=(214, 168, 40))
    d.rectangle((0, h * 0.07, w, h * 0.07 + 22 * S), fill=(214, 168, 40))
    for k in range(0, int(w / (40 * S)) + 2):
        x0 = k * 40 * S
        d.polygon([(x0, h * 0.07), (x0 + 20 * S, h * 0.07), (x0 + 42 * S, h * 0.07 + 22 * S), (x0 + 22 * S, h * 0.07 + 22 * S)], fill=(20, 20, 20))
    # Deck: a dark floor with yellow guide lines converging to the bay.
    floor_y = h * 0.86
    d.rectangle((0, floor_y, w, h), fill=(16, 20, 24))
    for f in (-0.5, -0.2, 0.2, 0.5):
        d.line((w / 2 + f * w * 0.25, floor_y, w / 2 + f * w * 1.4, h), fill=(150, 120, 34), width=5 * S)
    arr = np.asarray(img, dtype=float)
    # Floodlight beams from the lintel, and the reactor glow.
    for bx, ang in ((w * 0.2, 0.25), (w * 0.45, -0.1), (w * 0.88, -0.3)):
        dx = xx - (bx + (yy - h * 0.09) * ang)
        beam = np.exp(-(dx / (40 * S + 0.18 * (yy - h * 0.09).clip(0))) ** 2) * (yy > h * 0.09) * np.exp(-yy / (h * 0.9))
        arr += beam[..., None] * np.array([90, 120, 130]) * 0.55
    g = np.exp(-(((xx - rx) / (110 * S)) ** 2 + ((yy - ry) / (110 * S)) ** 2))
    arr += g[..., None] * np.array([255, 140, 50]) * 0.7
    # Rain: thin slanted streaks.
    rain = Image.new("L", (w, h), 0)
    rd = ImageDraw.Draw(rain)
    for _ in range(2600):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        ln = RNG.uniform(20, 60) * S
        rd.line((x, y, x - 0.25 * ln, y + ln), fill=int(RNG.uniform(30, 90)), width=S)
    rain = np.asarray(rain.filter(ImageFilter.GaussianBlur(0.6 * S)), dtype=float) / 255
    arr += rain[..., None] * np.array([150, 180, 200])
    img = to_image(vignette(arr, 0.5)).resize((W, H), Image.LANCZOS)
    img.save(OUT / "bg_title.png", optimize=True)


def section():
    w, h = W * S, H * S
    yy, xx = np.mgrid[0:h, 0:w]
    t = (yy / h)[..., None]
    top, mid, low = np.array([46, 30, 44]), np.array([170, 72, 40]), np.array([236, 150, 70])
    sky = np.where(t < 0.5, top + (mid - top) * (t / 0.5), mid + (low - mid) * ((t - 0.5) / 0.12).clip(0, 1))
    sun = np.exp(-(((xx - w * 0.30) / (160 * S)) ** 2 + ((yy - h * 0.60) / (160 * S)) ** 2))
    sky = sky + sun[..., None] * np.array([90, 60, 20])
    img = to_image(sky * (1 + 0.04 * noise(w, h, 40, 30))[..., None])
    d = ImageDraw.Draw(img)
    # Mesas on the horizon.
    hz = h * 0.62
    for x0, x1, top_y in ((w * 0.05, w * 0.22, hz - 90 * S), (w * 0.55, w * 0.68, hz - 60 * S), (w * 0.8, w * 0.98, hz - 110 * S)):
        d.polygon([(x0 - 40 * S, hz), (x0, top_y), (x1, top_y), (x1 + 50 * S, hz)], fill=(84, 38, 30))
    # Dunes and the plain.
    d.rectangle((0, hz, w, h), fill=(150, 70, 38))
    for k in range(4):
        y0 = hz + (k + 1) * 0.09 * h
        pts = [(x, y0 + 26 * S * math.sin(x / (300 * S) + k * 1.7)) for x in np.linspace(0, w, 60)]
        d.polygon(pts + [(w, h), (0, h)], fill=(int(150 - 22 * k), int(70 - 9 * k), int(38 - 4 * k)))
    # A fallen machine: its head half buried, a hand reaching out of the sand.
    hull = (54, 30, 28)
    hx, hy = w * 0.27, hz + 0.17 * h
    d.polygon([(hx - 170 * S, hy), (hx - 140 * S, hy - 170 * S), (hx - 60 * S, hy - 215 * S),
               (hx + 90 * S, hy - 205 * S), (hx + 160 * S, hy - 140 * S), (hx + 180 * S, hy)], fill=hull)
    d.polygon([(hx - 120 * S, hy - 120 * S), (hx + 140 * S, hy - 110 * S), (hx + 135 * S, hy - 92 * S), (hx - 118 * S, hy - 100 * S)],
              fill=(120, 80, 60))
    d.line((hx - 60 * S, hy - 215 * S, hx - 40 * S, hy - 290 * S), fill=hull, width=10 * S)
    d.polygon([(hx - 260 * S, hy + 26 * S), (hx + 280 * S, hy + 26 * S), (hx + 220 * S, hy - 12 * S), (hx - 200 * S, hy - 16 * S)], fill=(142, 66, 37))
    gx, gy = w * 0.62, hz + 0.22 * h
    d.polygon([(gx - 70 * S, gy), (gx - 60 * S, gy - 130 * S), (gx + 70 * S, gy - 150 * S), (gx + 90 * S, gy)], fill=hull)
    for k, (dx, ln, lean) in enumerate(((-55, 150, -0.25), (-15, 190, -0.08), (25, 180, 0.08), (62, 140, 0.25))):
        bx, by = gx + dx * S, gy - 135 * S - 4 * k * S
        mx, my = bx + lean * ln * 0.5 * S, by - ln * 0.55 * S
        tx, ty = mx + lean * ln * 1.2 * S + 12 * S, my - ln * 0.4 * S
        d.line((bx, by, mx, my), fill=hull, width=26 * S)
        d.line((mx, my, tx, ty), fill=hull, width=22 * S)
        d.ellipse((mx - 14 * S, my - 14 * S, mx + 14 * S, my + 14 * S), fill=(70, 40, 34))
    d.polygon([(gx - 140 * S, gy + 24 * S), (gx + 170 * S, gy + 24 * S), (gx + 120 * S, gy - 8 * S), (gx - 100 * S, gy - 10 * S)], fill=(128, 58, 34))
    arr = np.asarray(img.filter(ImageFilter.GaussianBlur(1.2 * S)), dtype=float)
    haze = np.exp(-((yy - hz) / (0.08 * h)) ** 2)
    arr = arr + haze[..., None] * (np.array([230, 140, 80]) - arr) * 0.45
    arr *= (1 + 0.05 * noise(w, h, 3, 1))[..., None]
    img = to_image(vignette(arr, 0.55)).resize((W, H), Image.LANCZOS)
    img.save(OUT / "bg_section.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
