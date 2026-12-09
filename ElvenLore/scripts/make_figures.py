#!/usr/bin/env python3
"""Draw the deck's data figures in the ElvenLore style (build/*.pdf).

Template example: one horizontal bar chart from data/example.csv, slender
bars with rounded ends. In a real deck each figure gets its own function and its
own CSV in data/, so every number on a slide traces to a file.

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
# The theme colours (beamerthemeelvenlore.sty).
INK, SAGE, LEAF, GOLD, PALE = "#22403D", "#7E9C84", "#4E7A5A", "#B8913F", "#E4CF94"
ROSE, DUSK, MIST, DIM = "#A8604A", "#46648A", "#E6E7DD", "#7D8478"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in list((ROOT / "fonts").glob("*.ttf")) + list((ROOT / "fonts").glob("*.otf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "Cormorant Garamond", "font.size": 14, "font.weight": "semibold",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": SAGE, "axes.labelcolor": DIM, "text.color": INK,
        "xtick.color": DIM, "ytick.color": INK, "axes.grid": True,
        "grid.color": MIST, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": SAGE, "key": GOLD, "work": DUSK, "alert": ROSE}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        ax.barh(i, v, height=0.42, color=col[r["group"]], alpha=0.92)
        ax.plot([v], [i], marker="o", ms=7, color=col[r["group"]])
        ax.text(v + 2.0, i, f"{v:g}", va="center", color=col[r["group"]],
                fontfamily="Federant", fontsize=14)
    ax.set_yticks(range(len(data)), [r["item"] for r in data])
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("trees")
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
