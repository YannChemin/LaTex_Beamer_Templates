#!/usr/bin/env python3
"""Draw the deck's data figures in the Gridline style (build/*.pdf).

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
# The theme colours (beamerthemegridline.sty).
CYAN, WHITE, DEEP, TEXT, DIM = "#6FF3FF", "#E6FCFF", "#0B6E83", "#CFEFF7", "#6E8C99"
ORANGE, GREEN, AMBER = "#FF7A1A", "#7CFFB2", "#FFB347"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in (ROOT / "fonts").glob("*.ttf"):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "Rajdhani", "font.size": 13, "font.weight": "semibold",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": DEEP, "axes.labelcolor": TEXT, "text.color": TEXT,
        "xtick.color": DIM, "ytick.color": DIM, "axes.grid": True,
        "grid.color": DEEP, "grid.alpha": 0.35, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def glowbarh(ax, y, w, colour, left=0, height=0.6):
    """Horizontal bars as light: a translucent body and a bright edge."""
    ax.barh(y, w, left=left, height=height, color=colour, alpha=0.16,
            edgecolor=colour, linewidth=1.4)
    ax.barh(y, w, left=left, height=height, fill=False, edgecolor=colour,
            linewidth=4, alpha=0.18)


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": CYAN, "human": ORANGE, "pass": GREEN}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        glowbarh(ax, i, v, col[r["group"]])
        ax.text(v + 0.8, i, f"{v:g}", va="center", color=WHITE,
                fontfamily="Orbitron", fontsize=9)
    ax.set_yticks(range(len(data)), [r["item"] for r in data], fontsize=12)
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("value (units)")
    ax.grid(axis="y", visible=False)
    fig.savefig(OUT / "example_bars.pdf")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    style()
    example_bars()
    print("figures written to build/")


if __name__ == "__main__":
    main()
