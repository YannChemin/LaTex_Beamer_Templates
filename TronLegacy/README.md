# Lecture template: TronLegacy (Gridline theme)

A dark, glowing light-line look in the spirit of light-cycle science-fiction
films: an almost black ground with a faint grid and a perspective floor, thin
cyan lines with a soft glow, orange for the human side. The theme file is
`beamerthemegridline.sty`.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds; FONTS_SRC=dir also re-cuts the fonts
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz, Python 3 with matplotlib (and PIL
plus fontTools for `make brand`).

## Start a deck

1. Copy the folder: `cp -r TronLegacy ~/talks/YYYYMMDD_topic`.
2. In `presentation.tex`, set `\gridfooterdeck`, `\gridfooterclass`, the title
   block, then replace the example slides. `make check` after each change.
3. Put each figure's numbers in `data/<name>.csv` and draw it with its own
   function in `scripts/make_figures.py`; add it to `PLOTS` in the `Makefile`.
4. Graphviz sources go in `diagrams/*.dot`; they are rendered to `build/`.
5. Delete the example files you no longer use (`data/example.csv`,
   `diagrams/flow.dot`, `example_bars()`).

## Files

| Path | Role |
|---|---|
| `presentation.tex` | example deck: every slide type of the theme once |
| `beamerthemegridline.sty` | the theme |
| `scripts/make_figures.py` | data figures in the theme colours (`build/*.pdf`) |
| `scripts/make_brand.py` | Orbitron static instances, Rajdhani, grounds and disc in `figures/` |
| `diagrams/fonts.conf` | lets Graphviz use the bundled fonts (`FONTCONFIG_FILE`, set by the Makefile) |
| `fonts/` | Orbitron (Bold, Black) and Rajdhani (SemiBold, Bold), SIL OFL |
| `figures/` | `bg_slide`, `bg_section`, `bg_title` grounds and the `disc` emblem |

## Theme vocabulary

| Element | Use |
|---|---|
| `\gridsection{NN}{Title}{subtitle}` | section divider (also opens a beamer `\section`) |
| `\gridclosing{LINE}{next step}` | closing slide |
| `card` env, `[accent]{TITLE}` | rounded card; accents `gcyan` (default), `ggreen`, `gorange`, `gamber`, `gwhite` |
| `terminal` env, `[host]` | commands; break lines with `\\`, escape `\_ \% \# \textasciitilde` |
| `\gridfig[h]{file}` | figure bounded on both axes (h = fraction of text height) |
| `\gridrows`, `\colhead{}` | alternating table rows, Orbitron column heads |
| `\hl \cy \ora \gr \dimtext` | white, cyan, orange, green, dim text (safe in upper-case titles) |
| `\bignum[colour]{N}` | stat-tile number |
| `\human \agent \machine \gate` | role chips |
| TikZ `light`, `lightarrow`, `lightbox`, `step` | light-line drawing styles, each taking an accent |
| `\code{}` | inline code (not in titles) |

Colour rule: cyan is the system, **orange is the human side and the
guardrails**, green a passed check, amber a warning.

Pitfalls: frame and section titles go through `\MakeUppercase` in Orbitron,
so no `\code{}` and no `·` in them; Orbitron has no `·` either, so use
`\gsym{·}` in card titles. A French deck loads `babel` before the theme and
`\usetikzlibrary{babel}` after it.
