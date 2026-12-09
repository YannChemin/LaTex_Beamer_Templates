#!/usr/bin/env python3
"""Draw the deck's data figures in the DungeonKitchen style (build/*.pdf).

Template example: one horizontal bar chart from data/example.csv, drawn with
matplotlib's sketch mode so it looks inked by hand like the rest of the
theme. In a real deck each figure gets its own function and its own CSV in
data/, so every number on a slide traces to a file.

    python3 -I scripts/make_figures.py

SPDX-License-Identifier: Unlicense
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
# The theme colours (beamerthemedungeonkitchen.sty).
INK, SEPIA, DIM, CARD = "#3A2A1C", "#7A5230", "#8C7A63", "#FBF5E6"
TOMATO, HERB, OCHRE, SLIME = "#C2412D", "#4E8A3A", "#D0912F", "#3F84A8"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in (ROOT / "fonts").glob("*.otf"):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "Comic Neue", "font.size": 14, "font.weight": "bold",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": INK, "axes.labelcolor": SEPIA, "text.color": INK,
        "xtick.color": SEPIA, "ytick.color": INK, "axes.linewidth": 1.4,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
        "path.sketch": (1.0, 60.0, 2.0),
    })


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": SEPIA, "key": TOMATO, "pass": HERB, "water": SLIME}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        ax.barh(i, v, height=0.6, color=col[r["group"]], alpha=0.75,
                edgecolor=INK, linewidth=1.3)
        ax.text(v + 1.0, i, f"{v:g}", va="center", color=INK, fontsize=13)
    ax.set_yticks(range(len(data)), [r["item"] for r in data])
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("portions")
    fig.savefig(OUT / "example_bars.pdf")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    style()
    example_bars()
    print("figures written to build/")


if __name__ == "__main__":
    main()
