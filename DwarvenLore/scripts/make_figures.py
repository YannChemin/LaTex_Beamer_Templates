#!/usr/bin/env python3
"""Draw the deck's data figures in the DwarvenLore style (build/*.pdf).

Template example: one horizontal bar chart from data/example.csv, bars as
gold-edged slabs. In a real deck each figure gets its own function and its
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
# The theme colours (beamerthemedwarvenlore.sty).
GOLD, BRIGHT, BRONZE, SLAB = "#D6AC52", "#F0CF7A", "#9A6A34", "#3A4441"
JADE, FORGE, EMBER, TEXT, ASH = "#3E8A78", "#E07A2E", "#C0442A", "#E4DCC8", "#8D877B"


def rows(name):
    """Read a CSV of data/, skipping comment lines."""
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def style():
    for f in list((ROOT / "fonts").glob("*.ttf")) + list((ROOT / "fonts").glob("*.otf")):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({
        "font.family": "Cabin", "font.size": 13, "font.weight": "medium",
        "figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
        "axes.edgecolor": BRONZE, "axes.labelcolor": ASH, "text.color": TEXT,
        "xtick.color": ASH, "ytick.color": TEXT, "axes.grid": True,
        "grid.color": SLAB, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    })


def example_bars():
    data = rows("example.csv")[::-1]
    col = {"base": JADE, "key": GOLD, "work": FORGE, "alert": EMBER}
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i, r in enumerate(data):
        v = float(r["value"])
        ax.barh(i, v, height=0.6, color=col[r["group"]], alpha=0.9,
                edgecolor=BRIGHT, linewidth=0.9)
        ax.text(v + 0.8, i, f"{v:g}", va="center", color=BRIGHT,
                fontfamily="Marcellus SC", fontsize=12)
    ax.set_yticks(range(len(data)), [r["item"] for r in data])
    ax.set_xlim(0, 1.15 * max(float(r["value"]) for r in data))
    ax.set_xlabel("tonnes")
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
