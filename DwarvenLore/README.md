# Lecture template: DwarvenLore (halls under the mountain, Art Deco)

A monumental look inspired by the dwarven halls of fantasy cinema, with Art
Deco as its second voice: dark stone and green marble, the gold of a hoard,
the orange of a forge; strict symmetry, centred carved titles, sunbursts,
fans, stepped corners and double gold lines. The emblem (a stepped mountain
with a gate under a sunburst, in an octagon), the fan, the ingots and every
other ornament are original TikZ geometry; no film artwork, runes, emblem or
name is used.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL, from Google Fonts and TeX Live):
Marcellus SC (carved titles, numbers), Federo (Deco kicker and footer),
Josefin Sans SemiBold/Bold (labels, tags; static instances cut from the
variable font), Cabin (text). Mono is DejaVu Sans Mono.

## Start a deck

1. Copy the folder, then in `presentation.tex` set the footer hooks, the
   kicker and the title block, and replace the example slides. `make check`
   after each change.
2. Each figure: numbers in `data/<name>.csv`, a function in
   `scripts/make_figures.py`, its name in `PLOTS` in the `Makefile`.
3. Graphviz sources go in `diagrams/*.dot`; they are rendered to `build/`.

## Hooks

| Hook | Default |
|---|---|
| `\dlfooterdeck` | `DECK NAME` (Deco gold, footer left) |
| `\dlfooterclass` | `written in stone, kept in the hall` (footer centre, spaced capitals) |
| `\dlkicker` | `A record of the hall` (Deco line above the title) |
| `\dltitlesize` | `\fontsize{22}{27}`; shrink for a long title |
| `\dlmargin`, `\dlnotch` | 12 mm side margin, 1.6 mm tablet corner notch |

## Theme vocabulary

| Element | Use |
|---|---|
| title page | the pillared hall, the emblem where its lines meet, the title on a stepped plaque |
| `\dlsection{II}{Title}{sub-line}` | section divider on green marble: emblem, numeral, rule, title; opens a beamer `\section` |
| `\dlclosing{Line}{sub-line}` | closing slide in the hall |
| `tablet` env, `[accent]{Title}` | slab with notched Deco corners, double edge, centred spaced title between two lines; accents `dlgold` (default), `dljade`, `dlforge`, `dlember`, `dlash`; an empty title is allowed |
| `keystone` env | the one message, centred between heavy gold rules under a Deco fan |
| `forge` env, `[label]` | command box lit by the forge; verbatim body, frame needs `[fragile]` |
| `\dlingots{label}{n}` | a rating out of five as gold ingots (`\dlingots[3]{..}{..}` for another scale) |
| `\dltag[text]{fill}{TEXT}`, `\dltagline{colour}{TEXT}` | elongated-hexagon tags |
| `\forged \sealed \tempering \unmined \cracked` | ready-made tags: done, approved, in progress, not started, failed |
| `\dlfig[h]{file}` | figure bounded on both axes |
| `\dlrows`, `\colhead{}`, `\code{}` | alternating table rows, spaced Deco heads, mono names |
| `\hl \gold \jade \fire \ember \dimtext` | bright gold, gold, jade, forge orange, ember red, ash |
| `\bignum[colour]{N}` | stat number in Marcellus SC |
| `\dlemblem[scale]`, `\dlfan[scale]` | the emblem and the fan inline; in TikZ: `\pic[scale=0.3] at (x,y) {dlfan};` (also `dlemblem`) |
| `\dlrule[width]` | the centred Deco rule under titles |
| `\inscription`, `\dllabel`, `\carved`, `\deco`, `\josefin` | the font switches |
| `\dlsym{→}` | arrows and signs the text faces lack (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ◆` are mapped already |

Colours: `dliron dlstone dlslab dlmarble dljade dlgold dlbright dlbronze
dlforge dlember dltext dlash`.

## Pitfalls

- Marcellus SC has capitals only (its lower case are small capitals): write
  titles in title case.
- `\inscription` and `\dllabel` space their letters out; inside a TikZ node
  with `text width` their word spaces collapse. Put such text in a
  `\parbox` inside the node instead (as `\dlplaque` does).
- In TikZ, do not put `\ifodd` or other conditionals inside a coordinate or
  a `line width`; compute the value first with `\pgfmathsetmacro`.
- The `forge` body is a listing: start it at column one, in a `[fragile]`
  frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `dlstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
