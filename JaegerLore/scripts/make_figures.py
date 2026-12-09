#!/usr/bin/env python3
"""Draw the deck's data figures in the JaegerLore style (build/*.pdf).

Template example: one horizontal bar chart from data/example.csv, bars as
lit segments. In a real deck each figure gets its own function and its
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
# The theme colours (beamerthemejaegerlore.sty).
TEXT, HUD, HAZARD, REACTOR = "#DCE5EB", "#4CCBEA", "#F0BE2C", "#FF8B33"
ALERT, GUN, PLATE, DIM = "#EC4A3C", "#3C4C57", "#22303A", "#7E8E99"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in list((ROOT / "fonts").glob("*.ttf")) + list((ROOT / "fonts").glob("*.otf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "Barlow Condensed", "font.size": 14, "font.weight": "medium",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": GUN, "axes.labelcolor": DIM, "text.color": TEXT,
        "xtick.color": DIM, "ytick.color": TEXT, "axes.grid": True,
        "grid.color": PLATE, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": HUD, "key": HAZARD, "work": REACTOR, "alert": ALERT}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        # Lit segments of two units each, like a power gauge.
        for x0 in range(0, int(v), 2):
            ax.barh(i, min(1.6, v - x0), left=x0, height=0.5, color=col[r["group"]], alpha=0.95)
        ax.text(v + 2.0, i, f"{v:g}", va="center", color=col[r["group"]],
                fontfamily="Share Tech Mono", fontsize=12)
    ax.set_yticks(range(len(data)), [r["item"] for r in data])
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("output, MW")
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
