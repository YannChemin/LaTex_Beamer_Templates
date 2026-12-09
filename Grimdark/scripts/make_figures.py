#!/usr/bin/env python3
"""Draw the deck's data figures in the Grimdark style (build/*.pdf).

Template example: one horizontal bar chart from data/example.csv. In a real
deck each figure gets its own function and its own CSV in data/, so every
number on a slide traces to a file.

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
# The theme colours (beamerthemegrimdark.sty).
GOLD, BRIGHT, BRONZE, STEEL = "#C9A33A", "#EBCB73", "#8A6A2C", "#3A4049"
BLUE, RED, GREEN, BONE, DIM = "#22448F", "#B3221E", "#74D86E", "#E6DCC3", "#948D7C"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in list((ROOT / "fonts").glob("*.ttf")) + list((ROOT / "fonts").glob("*.otf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "EB Garamond", "font.size": 14, "font.weight": "medium",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": BRONZE, "axes.labelcolor": BONE, "text.color": BONE,
        "xtick.color": DIM, "ytick.color": BONE, "axes.grid": True,
        "grid.color": STEEL, "grid.alpha": 0.8, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def platebarh(ax, y, w, colour, height=0.62):
    """Horizontal bars as plates: a solid body with a gold edge."""
    ax.barh(y, w, height=height, color=colour, alpha=0.85, edgecolor=GOLD, linewidth=1.0)


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": BLUE, "key": GOLD, "pass": GREEN, "alert": RED}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        platebarh(ax, i, v, col[r["group"]])
        ax.text(v + 0.8, i, f"{v:g}", va="center", color=BRIGHT,
                fontfamily="Cinzel", fontweight="bold", fontsize=10)
    ax.set_yticks(range(len(data)), [r["item"] for r in data])
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("value (units)", fontstyle="italic")
    ax.grid(axis="y", visible=False)
    ax.set_axisbelow(True)
    fig.savefig(OUT / "example_bars.pdf")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    style()
    example_bars()
    print("figures written to build/")


if __name__ == "__main__":
    main()
