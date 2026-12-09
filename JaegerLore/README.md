# Lecture template: JaegerLore (giant machines, hangar bay, HUD)

A heavy-industry look inspired by giant-machine cinema, with a nod to its
desert-wasteland anime spin-off: night steel and a storm sea, the cyan of a
cockpit display, hazard yellow and black, a glowing orange chest reactor,
alarm red. Stencilled titles, chamfered plates with rivets, HUD brackets and
readouts, segmented power cells and a progress gauge. The title slide looks
out of a hangar bay at a giant machine standing in the rain; section
dividers move to a red desert at dusk where a fallen machine lies half
buried. The machines are generic block silhouettes and every ornament
(reactor emblem, hazard bars, brackets, cells) is original TikZ; no film
machine, logo or name is used.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL, from Google Fonts): Saira Stencil
One (titles, numbers), Barlow Condensed (text, labels), Share Tech Mono
(readouts, code).

## Start a deck

1. Copy the folder, then in `presentation.tex` set the footer hooks, the
   kicker, the readout and the title block, and replace the example slides.
   `make check` after each change.
2. Each figure: numbers in `data/<name>.csv`, a function in
   `scripts/make_figures.py`, its name in `PLOTS` in the `Makefile`.
3. Graphviz sources go in `diagrams/*.dot`; they are rendered to `build/`.

## Hooks

| Hook | Default |
|---|---|
| `\jlfooterdeck` | `DECK NAME` (stencil, hazard yellow, footer left) |
| `\jlfooterclass` | `restricted // briefing material` (footer centre, mono) |
| `\jlkicker` | `Operations briefing` (label above the title) |
| `\jlreadout` | `SYS NOMINAL // LINK 100%` (HUD readout, top right of every slide) |
| `\jltitlesize` | `\fontsize{30}{33}`; shrink for a long title |
| `\jlmargin` | 12 mm side margin |

## Theme vocabulary

| Element | Use |
|---|---|
| title page | the hangar bay at night; the title on a riveted plate with a hazard strip, author, venue and date as readout lines |
| `\jlsection{02}{Title}{sub-line}` | section divider in the desert at dusk: a huge stencilled number, title, hazard bar; opens a beamer `\section` |
| `\jlclosing{Stand down.}{sub-line}` | closing slide back in the hangar |
| `plate` env, `[accent]{Title}` | steel plate with cut corners, rivets, the title in spaced capitals and a serial number; accents `jlhud` (default), `jlgreen`, `jlhazard`, `jlreactor`, `jlalert`; an empty title is allowed |
| `sync` env | the one message between two linked bars, cyan and orange, with their waveforms across the top |
| `console` env, `[label]` | command box, cyan on black with a header strip; verbatim body, frame needs `[fragile]` |
| `\jlcells{label}{n}` | a rating out of five as power cells (`\jlcells[3]{..}{..}` for another scale) |
| `\jltag[text]{fill}{TEXT}`, `\jltagline{colour}{TEXT}` | chamfered tags |
| `\online \charging \overheat \standby \offline` | ready-made tags: done, in progress, a warning, not started, failed |
| `\jlfig[h]{file}` | figure bounded on both axes |
| `\jlrows`, `\colhead{}`, `\code{}` | alternating table rows, spaced capital heads, mono names |
| `\hl \hud \reactor \alarm \dust \dimtext` | hazard yellow, cyan, orange, red, desert dust, grey |
| `\bignum[colour]{N}` | stat number in stencil |
| `\jlemblem[scale]`, `\jlhazard[length]` | the reactor emblem and a hazard bar inline; in TikZ: `\pic[scale=0.4] at (x,y) {jlreactor};` (also `jlemblem`, `jlbracket`, and `jlhazardbar` sized with `x=` length) |
| `\jlrule[width]` | the HUD rule under titles |
| `\stencil`, `\jllabel` | the font switches |
| `\jlsym{→}` | arrows and signs the text faces lack (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ▲` are mapped already |

Colours: `jlnight jlsteel jlplate jlgun jlhud jlhazard jlreactor jlalert
jlgreen jldust jltext jldim`.

## Pitfalls

- Frame titles, section titles and the deck title are set in capitals
  automatically (\MakeUppercase); keep them short.
- A TikZ `scale` is a factor, not a length: the pics are drawn in
  centimetres. Do not nest a pic carrying its own `scale` or `x=` inside
  another pic: the outer scale does not carry through (the emblem draws
  its reactor inline for that reason).
- Spaced capitals (`\jllabel`) lose their word spaces inside a TikZ node
  with `text width`: put the text in a `\parbox` inside the node (as
  `\jlpanel` does).
- The `console` body is a listing: start it at column one, in a
  `[fragile]` frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `jlstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
