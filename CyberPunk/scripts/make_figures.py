#!/usr/bin/env python3
"""Draw the deck's data figures in the neon city style (build/*.pdf).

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
# The theme colours (beamerthemecyberpunk.sty).
YELLOW, CYAN, MAGENTA, GREEN = "#FCEE0A", "#00F0FF", "#FF2A6D", "#39FF88"
TEXT, DIM, PANEL = "#E6F1FF", "#7A86A8", "#10121C"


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
        "axes.edgecolor": DIM, "axes.labelcolor": TEXT, "text.color": TEXT,
        "xtick.color": DIM, "ytick.color": DIM, "axes.grid": True,
        "grid.color": DIM, "grid.alpha": 0.25, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def neonbarh(ax, y, w, colour, height=0.6):
    """Square neon bars: a dark panel body with a bright hairline."""
    ax.barh(y, w, height=height, color=colour, alpha=0.22, edgecolor=colour,
            linewidth=1.2)


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": CYAN, "alert": MAGENTA, "pass": GREEN, "key": YELLOW}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        neonbarh(ax, i, v, col[r["group"]])
        ax.text(v + 0.8, i, f"{v:g}", va="center", color=TEXT,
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
