#!/usr/bin/env python3
"""Draw the DungeonKitchen grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: warm field-journal paper, fibres, burnt edges, a faint ring
  stain left by a bowl;
- bg_title.png: the same paper, warmer, with the glow of a cooking fire;
- bg_section.png: a dungeon wall of stone blocks lit by a torch.

The fonts in fonts/ are copied as they are (Alegreya, Alegreya Sans, Comic
Neue; SIL OFL), so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(1983)
Y, X = np.mgrid[0:H, 0:W]


def smooth_noise(scale, blur):
    """Low-frequency noise in [-1, 1], from blurred random pixels."""
    small = RNG.normal(0, 1, (H // scale + 2, W // scale + 2))
    im = Image.fromarray(((small + 3) * 42).clip(0, 255).astype(np.uint8))
    im = im.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, dtype=float)
    return (a - a.mean()) / (a.std() + 1e-6) / 3


def edge_burn(strength):
    """0 in the middle of the page, rising towards the edges."""
    dx = np.minimum(X, W - 1 - X) / (W * 0.5)
    dy = np.minimum(Y, H - 1 - Y) / (H * 0.5)
    d = np.minimum(dx * 5.0, dy * 4.0).clip(0, 1)
    return strength * (1 - d) ** 3


def paper(base, warmth=0.0, glow_at=None):
    img = np.empty((H, W, 3))
    blot = smooth_noise(24, 18)
    fibre = smooth_noise(2, 0.6)
    burn = edge_burn(0.42) * (1 + 0.4 * smooth_noise(30, 25))
    for c in range(3):
        img[..., c] = base[c] * (1 + 0.035 * blot + 0.02 * fibre) * (1 - burn * (0.55 + 0.25 * c))
    if glow_at is not None:
        gx, gy, r = glow_at
        g = np.exp(-(((X - gx) / r) ** 2 + ((Y - gy) / (0.8 * r)) ** 2))
        img += g[..., None] * np.array([26, 8, -18]) * (1 + warmth)
    return img


def ring_stain(img, cx, cy, r, w=7, a=0.09):
    d = np.hypot(X - cx, Y - cy)
    ring = np.exp(-(((d - r) / w) ** 2)) * (1 + 0.5 * smooth_noise(16, 10))
    img *= 1 - a * ring.clip(0, 2)[..., None] * np.array([0.6, 0.9, 1.3])
    return img


def save(img, name):
    Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB").save(OUT / name, optimize=True)


def slide():
    img = paper((243, 231, 205))
    img = ring_stain(img, W - 150, 150, 105)
    save(img, "bg_slide.png")


def title():
    img = paper((245, 230, 200), warmth=0.4, glow_at=(1450, 640, 520))
    img = ring_stain(img, 200, H - 170, 120, a=0.07)
    save(img, "bg_title.png")


def section():
    img = np.zeros((H, W, 3))
    im = Image.new("RGB", (W, H), (28, 24, 21))
    d = ImageDraw.Draw(im)
    bh, bw = 92, 190
    for row in range(H // bh + 1):
        off = (row % 2) * bw // 2
        for col in range(-1, W // bw + 2):
            x0, y0 = col * bw - off, row * bh
            j = RNG.normal(0, 7)
            tone = (int(70 + j), int(63 + j), int(56 + j * 0.8))
            d.rounded_rectangle((x0 + 4, y0 + 4, x0 + bw - 4, y0 + bh - 4), radius=10, fill=tone)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    img = np.asarray(im, dtype=float)
    img *= (1 + 0.12 * smooth_noise(6, 2))[..., None]
    torch = np.exp(-(((X - 330) / 620) ** 2 + ((Y - 380) / 520) ** 2))
    dark = 0.35 + 0.9 * torch
    img = img * dark[..., None] + torch[..., None] * np.array([70, 32, 0])
    img *= (1 - edge_burn(0.8))[..., None]
    save(img, "bg_section.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
