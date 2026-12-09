#!/usr/bin/env python3
"""Draw the Lisieux grounds into figures/ (1920 x 1080 PNG).

- bg_slide.png: pale limestone ashlar, coursed blocks with soft mortar
  joints, warm light from the upper left;
- bg_title.png: a cloister walk at dawn: a round-arched arcade on slender
  columns, the garth and a pink sky seen through it, roses climbing the
  piers;
- bg_section.png: Carmelite brown stone with a glowing rose window.

Drawn at twice the size and reduced, for smooth edges. The fonts in fonts/
(IM FELL French Canon, Pinyon Script, EB Garamond; SIL OFL) are bundled as
they are, so this script only draws the grounds.

SPDX-License-Identifier: Unlicense
"""

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
S = 2  # supersampling
OUT = Path(__file__).resolve().parent.parent / "figures"
RNG = np.random.default_rng(1873)


def noise(w, h, scale, blur):
    small = RNG.normal(0, 1, (h // scale + 2, w // scale + 2))
    im = Image.fromarray(((small + 3) * 42).clip(0, 255).astype(np.uint8))
    im = im.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im, dtype=float)
    return (a - a.mean()) / (a.std() + 1e-6) / 3


def to_image(arr):
    return Image.fromarray(np.asarray(arr).clip(0, 255).astype(np.uint8), "RGB")


def ashlar(w, h, base, course, joint, contrast, seed_shift=0):
    """Coursed limestone: blocks of varying tone with darker joints."""
    img = np.zeros((h, w, 3)) + base
    img *= (1 + 0.035 * noise(w, h, 18, 10) + 0.02 * noise(w, h, 3, 1))[..., None]
    y = 0
    row = seed_shift
    while y < h:
        x = -RNG.uniform(0, course * 2.2) if row % 2 else -RNG.uniform(0, course)
        while x < w:
            bw = course * RNG.uniform(1.6, 2.8)
            tone = 1 + contrast * RNG.normal(0, 1)
            x0, x1 = int(max(x, 0)), int(min(x + bw, w))
            img[y:y + course, x0:x1] *= tone
            img[y:y + course, x0:min(x0 + joint, w)] *= 0.82
            x += bw
        img[y:min(y + joint, h), :] *= 0.82
        y += course
        row += 1
    return img


def slide():
    img = ashlar(W, H, np.array([236, 229, 214]), 96, 2, 0.018)
    yy, xx = np.mgrid[0:H, 0:W]
    light = 1 + 0.05 * np.exp(-((xx / W) ** 2 + (yy / H) ** 2) * 1.5) - 0.06 * (yy / H) ** 2
    img *= light[..., None]
    base = np.array([240, 233, 219])
    img = base + (img - base) * 0.55  # keep the masonry quiet under text
    to_image(img).save(OUT / "bg_slide.png", optimize=True)


def rose(d, cx, cy, r, col, leaf=(86, 116, 72)):
    """A small rose: a disc with spiral petal arcs, two leaves."""
    for a in (-0.6, 2.4):
        lx, ly = cx + 1.5 * r * math.cos(a), cy + 1.5 * r * math.sin(a)
        d.ellipse((lx - r * 0.7, ly - r * 0.4, lx + r * 0.7, ly + r * 0.4), fill=leaf)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    dark = tuple(int(c * 0.7) for c in col)
    for k in range(3):
        rr = r * (0.8 - 0.25 * k)
        d.arc((cx - rr, cy - rr, cx + rr, cy + rr), 200 + 60 * k, 380 + 60 * k, fill=dark, width=max(1, int(r / 5)))


def title():
    w, h = W * S, H * S
    yy = np.mgrid[0:h, 0:w][0] / h
    sky_top, sky_low = np.array([206, 196, 214]), np.array([246, 214, 196])
    sky = sky_top + (sky_low - sky_top) * (yy[..., None] / 0.62).clip(0, 1)
    img = to_image(sky * (1 + 0.02 * noise(w, h, 40, 30))[..., None])
    d = ImageDraw.Draw(img)
    # The garth: a lawn, box hedges and a far wall of the cloister.
    d.rectangle((0, int(h * 0.50), w, int(h * 0.60)), fill=(196, 178, 152))
    for k in range(0, w, 80 * S):
        d.rectangle((k, int(h * 0.50), k + 6 * S, int(h * 0.60)), fill=(176, 158, 132))
    d.rectangle((0, int(h * 0.60), w, h), fill=(122, 150, 104))
    for k in range(9):
        cx = w * (k + 0.5) / 9
        d.ellipse((cx - 70 * S, h * 0.61, cx + 70 * S, h * 0.67), fill=(84, 112, 72))
    img = img.filter(ImageFilter.GaussianBlur(3 * S))  # the garth is out of focus
    d = ImageDraw.Draw(img)
    # The arcade in front: a wall pierced by round arches on columns.
    stone = ashlar(w, h, np.array([214, 202, 182]), 70 * S, 2 * S, 0.02)
    mask = Image.new("L", (w, h), 255)
    md = ImageDraw.Draw(mask)
    n, top, sill = 5, h * 0.20, h * 0.86
    span = w / n
    col_w = span * 0.12
    for i in range(n):
        x0, x1 = i * span + col_w / 2, (i + 1) * span - col_w / 2
        r = (x1 - x0) / 2
        md.rectangle((x0, top + r, x1, sill), fill=0)
        md.ellipse((x0, top, x1, top + 2 * r), fill=0)
    stone_im = to_image(stone)
    img = Image.composite(stone_im, img, mask)
    d = ImageDraw.Draw(img)
    for i in range(n):
        x0, x1 = i * span + col_w / 2, (i + 1) * span - col_w / 2
        r = (x1 - x0) / 2
        # Voussoirs: radial joints around each arch, and a moulding.
        cx, cy = (x0 + x1) / 2, top + r
        for a in np.linspace(math.pi, 2 * math.pi, 15):
            d.line((cx + r * math.cos(a), cy + r * math.sin(a),
                    cx + (r + 44 * S) * math.cos(a), cy + (r + 44 * S) * math.sin(a)),
                   fill=(176, 162, 140), width=2 * S)
        d.arc((cx - r - 44 * S, cy - r - 44 * S, cx + r + 44 * S, cy + r + 44 * S), 180, 360,
              fill=(170, 154, 130), width=3 * S)
        # Columns in the openings' jambs, with capitals and bases.
        for x in (x0, x1):
            d.rectangle((x - 12 * S, cy, x + 12 * S, sill), fill=(198, 186, 166))
            d.rectangle((x - 22 * S, cy - 4 * S, x + 22 * S, cy + 14 * S), fill=(184, 170, 148))
            d.rectangle((x - 20 * S, sill - 16 * S, x + 20 * S, sill), fill=(184, 170, 148))
    # Low parapet and the walk.
    d.rectangle((0, sill, w, h), fill=(186, 172, 150))
    d.line((0, sill, w, sill), fill=(150, 136, 116), width=3 * S)
    # Roses climbing the piers: a stem wandering up, flowers along it.
    for i in range(n + 1):
        x = i * span
        stem = []
        y = sill
        xx = x + RNG.uniform(-10, 10) * S
        while y > top + RNG.uniform(0, 0.15) * h:
            stem.append((xx, y))
            y -= 22 * S
            xx += RNG.uniform(-12, 12) * S
            xx = min(max(xx, x - 60 * S), x + 60 * S)
        d.line(stem, fill=(78, 98, 62), width=4 * S)
        for (sx, sy) in stem[2::2]:
            col = [(214, 112, 132), (232, 160, 170), (196, 72, 96), (240, 196, 196)][RNG.integers(4)]
            rose(d, sx + RNG.uniform(-26, 26) * S, sy + RNG.uniform(-12, 12) * S, RNG.uniform(10, 17) * S, col)
    for i in (0, 1, 3, 4):
        x0, x1 = i * span + col_w / 2, (i + 1) * span - col_w / 2
        r = (x1 - x0) / 2 + 22 * S
        cx, cy = (x0 + x1) / 2, top + (x1 - x0) / 2
        side = (math.pi, math.pi * 1.45) if i < 2 else (math.pi * 1.55, math.pi * 2)
        pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(*side, 9)]
        d.line(pts, fill=(78, 98, 62), width=4 * S)
        for (sx, sy) in pts[::2]:
            col = [(214, 112, 132), (232, 160, 170), (196, 72, 96), (240, 196, 196)][RNG.integers(4)]
            rose(d, sx, sy, RNG.uniform(11, 17) * S, col)
    img = img.resize((W, H), Image.LANCZOS)
    arr = np.asarray(img, dtype=float)
    yv, xv = np.mgrid[0:H, 0:W]
    v = np.hypot((xv - W / 2) / (W / 2), (yv - H / 2) / (H / 2)) / math.sqrt(2)
    arr *= (1 - 0.25 * v ** 2)[..., None]
    to_image(arr).save(OUT / "bg_title.png", optimize=True)


def section():
    w, h = W * S, H * S
    img = ashlar(w, h, np.array([92, 66, 48]), 80 * S, 2 * S, 0.03)
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy, R = w * 0.27, h * 0.5, h * 0.34
    glow = np.exp(-(((xx - cx) / (R * 1.6)) ** 2 + ((yy - cy) / (R * 1.6)) ** 2))
    img += glow[..., None] * np.array([80, 50, 30])
    im = to_image(img)
    d = ImageDraw.Draw(im)
    tracery = (70, 52, 40)
    # The rose window: stone disc, then glass drawn on its own layer so it
    # can be mottled and made to glow.
    d.ellipse((cx - R * 1.06, cy - R * 1.06, cx + R * 1.06, cy + R * 1.06), fill=tracery)
    glass = Image.new("RGB", (w, h), (0, 0, 0))
    g = ImageDraw.Draw(glass)
    ruby, sapphire, amber, rosep, green = (178, 40, 64), (52, 74, 150), (224, 160, 64), (214, 104, 128), (70, 120, 90)
    for j in range(24):  # outer ring of oculi
        a = 2 * math.pi * (j + 0.5) / 24
        ox, oy, rr = cx + 0.9 * R * math.cos(a), cy + 0.9 * R * math.sin(a), 0.095 * R
        g.ellipse((ox - rr, oy - rr, ox + rr, oy + rr), fill=(ruby, sapphire, amber)[j % 3])
    for j in range(12):  # petal lancets with pointed heads
        a = 2 * math.pi * j / 12
        hw = math.radians(11.5)
        pts = [(cx + 0.24 * R * math.cos(a + t), cy + 0.24 * R * math.sin(a + t)) for t in np.linspace(-hw, hw, 6)]
        pts += [(cx + 0.62 * R * math.cos(a + hw * 0.9), cy + 0.62 * R * math.sin(a + hw * 0.9)),
                (cx + 0.76 * R * math.cos(a), cy + 0.76 * R * math.sin(a)),
                (cx + 0.62 * R * math.cos(a - hw * 0.9), cy + 0.62 * R * math.sin(a - hw * 0.9))]
        g.polygon(pts, fill=(sapphire, ruby)[j % 2])
        for f, col in ((0.40, rosep), (0.54, amber)):  # small roundels inside each lancet
            mx, my, rr = cx + f * R * math.cos(a), cy + f * R * math.sin(a), 0.045 * R
            g.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=col)
        # Leaf-green trefoils between the lancets' heads.
        b2 = a + math.pi / 12
        for k in range(3):
            c2 = b2 + (k - 1) * 0.07
            rr = 0.04 * R
            mx, my = cx + (0.74 + 0.03 * (k == 1)) * R * math.cos(c2), cy + (0.74 + 0.03 * (k == 1)) * R * math.sin(c2)
            g.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=green)
    g.ellipse((cx - 0.2 * R, cy - 0.2 * R, cx + 0.2 * R, cy + 0.2 * R), fill=amber)
    garr = np.asarray(glass, dtype=float)
    garr *= 0.78 * (1 + 0.22 * noise(w, h, 6, 2) + 0.1 * noise(w, h, 40, 20))[..., None]
    lit = garr.sum(axis=2) > 0
    base_arr = np.asarray(im, dtype=float).copy()
    base_arr[lit] = garr[lit]
    glow = np.asarray(Image.fromarray(garr.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28 * S)), dtype=float)
    base_arr += glow * 0.28
    im = to_image(base_arr)
    d = ImageDraw.Draw(im)
    rose(d, cx, cy, R * 0.1, (178, 40, 64))
    im = im.filter(ImageFilter.GaussianBlur(1.2 * S)).resize((W, H), Image.LANCZOS)
    arr = np.asarray(im, dtype=float)
    yv, xv = np.mgrid[0:H, 0:W]
    v = np.hypot((xv - W / 2) / (W / 2), (yv - H / 2) / (H / 2)) / math.sqrt(2)
    arr *= (1 - 0.45 * v ** 2)[..., None]
    to_image(arr).save(OUT / "bg_section.png", optimize=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    slide()
    title()
    section()
    print("Grounds written to", OUT)
