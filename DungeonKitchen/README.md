# Lecture template: DungeonKitchen (field-kitchen journal theme)

A warm, hand-inked look inspired by fantasy dungeon-cooking manga: an
adventurer's cookbook kept on the way down. Field-journal paper with burnt
edges and a bowl stain, wobbling ink lines, recipe cards with a tab, speech
bubbles, a chalkboard for commands, rubber stamps for results, a five-axis
balance chart, pages counted as dungeon floors (B3F) and stone-wall section
dividers. All drawings (pot over a fire, flame, stairs) are original TikZ;
no third-party artwork, character or name is used.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL): Alegreya (titles), Alegreya Sans
(text), Comic Neue (hand lettering: tabs, notes, bubbles). Mono is DejaVu
Sans Mono.

## Start a deck

1. Copy the folder, then in `presentation.tex` set the footer hooks, the
   kicker and the title block, and replace the example slides. `make check`
   after each change.
2. Each figure: numbers in `data/<name>.csv`, a function in
   `scripts/make_figures.py` (drawn in matplotlib's sketch mode), its name in
   `PLOTS` in the `Makefile`.
3. Graphviz sources go in `diagrams/*.dot`; they are rendered to `build/`.

## Hooks

| Hook | Default |
|---|---|
| `\dkfooterdeck` | `Deck name` (footer left) |
| `\dkfooterclass` | `field notes, not for the guild` (footer centre) |
| `\dkkicker` | `From the field kitchen` (hand-lettered line above the title) |
| `\dktitlesize` | `\fontsize{28}{32}`; shrink for a long title |
| `\dkmargin` | 11 mm side margin |

## Theme vocabulary

| Element | Use |
|---|---|
| `\dksection{2}{Title}{sub-line}` | section divider: floor B2F on a stone wall, stairs and torch; opens a beamer `\section` |
| `\dkclosing{Line}{sub-line}` | closing slide with the pot |
| `recipe` env, `[tab colour]{Title}` | card with an inked edge and a tab (`dktomato` default, `dkherb`, `dkochre`, `dkslime`, `dksepia`); an empty title drops the tab |
| `\ingredient{name}{quantity}` | a line of an ingredient list, dotted leaders |
| `\dkstat{label}{n}` | a rating out of five as inked dots (`\dkstat[3]{..}{..}` for another scale) |
| `bubble` env, `[left]` or `[right]` | speech bubble in hand lettering, tail on that side |
| `slate` env, `[label]` | chalkboard for commands; verbatim body, frame needs `[fragile]` |
| `\dkbalance[radius]{v1,..,v5}{l1,..,l5}` | five-axis balance chart, values 0 to 1 |
| `\dkstamp[colour]{TEXT}` | rubber stamp; `\tasty \cooked \raw \poison` are passed, done, not started, failed |
| `\dkfig[h]{file}` | figure bounded on both axes |
| `\dkrows`, `\colhead{}`, `\code{}` | alternating table rows, hand-lettered heads, mono names |
| `\hl \herb \broth \slime \dimtext` | tomato, green, ochre, blue, dim text |
| `\bignum[colour]{N}` | stat number in Alegreya Black |
| `\scribble{text}` | hand-lettered blue note |
| `\dkpot[scale]`, `\dkflame[scale]` | the drawings inline; in TikZ: `\pic[scale=0.35] at (x,y) {dkpot};` (also `dkflame`, `dkstairs`) |
| `\dkbrush[width]` | the tomato brush stroke under titles |
| `ink`, `thinink`, `inkarrow` TikZ styles | wobbling hand-inked lines for your own drawings |
| `\dksym{→}` | arrows and signs the text faces lack (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ★ ☆` are mapped already |

Colours: `dkpaper dkcard dkkraft dkink dksepia dkdim dktomato dkherb dkochre
dkslime dkstone dkslate dkchalk`.

## Pitfalls

- The `ink` style wobbles a path with random steps; on very small or thin
  closed shapes (a tiny ellipse, a node circle) it breaks the shape or stops
  the build with `Dimension too large`. Draw those with plain `draw=`.
- The wobble is seeded (`\pgfmathsetseed{1983}` at the start of the
  document), so every build draws the same lines.
- The `slate` body is a listing: start it at column one, in a `[fragile]`
  frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `dkstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
