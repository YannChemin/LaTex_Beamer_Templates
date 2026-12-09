# Lecture template: Lisieux (abbey stone, cloister, climbing roses)

A gentle look in loving homage to Thérèse of Lisieux, the Little Flower, who
promised to let fall a shower of roses: pale limestone masonry, the brown
and cream of a Carmelite habit, roses from blush to crimson, leaf green and
a touch of gold. A cloister walk at dawn with roses climbing its piers opens
and closes the deck; section dividers glow with a rose window; roses climb
the corner of every slide and their petals drift across the page. The
rose, leaf, petal, cross and the niche emblem are original TikZ; the
grounds are drawn by `scripts/make_brand.py`.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL): IM FELL French Canon and its small
capitals (titles, numbers, labels; the Fell types, cut in the 17th century),
Pinyon Script (kicker, closing, epigraphs), EB Garamond (text). Mono is
DejaVu Sans Mono.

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
| `\lxfooterdeck` | `Deck name` (small capitals, footer left) |
| `\lxfooterclass` | `written in the cloister, offered with love` (footer centre) |
| `\lxkicker` | `The little way` (script line above the title) |
| `\lxtitlesize` | `\fontsize{26}{30}`; shrink for a long title |
| `\lxmargin` | 12 mm side margin |

## Theme vocabulary

| Element | Use |
|---|---|
| title page | the cloister at dawn, the title on a cream panel with a round-arched top and a small cross |
| `\lxsection{II}{Title}{sub-line}` | section divider: the rose window on the left, numeral, title, rule and a script line on the right; opens a beamer `\section` |
| `\lxclosing{Merci.}{sub-line}` | closing slide in the cloister, petals falling |
| `niche` env, `[accent]{Title}` | cream panel with rounded shoulders, a double edge, a rose at its crown, the title in spaced small capitals between two leaves; accents `lxhabit` (default), `lxrose`, `lxleaf`, `lxsky`, `lxcrimson`; an empty title is allowed |
| `petals` env | the one message, centred italic on a blush band between double rules, roses at both ends |
| `scriptorium` env, `[label]` | command box, cream on Carmelite brown; verbatim body, frame needs `[fragile]` |
| `\lxroses{label}{n}` | a rating out of five as roses (`\lxroses[3]{..}{..}` for another scale) |
| `\lxtag[text]{fill}{text}`, `\lxtagline{colour}{text}` | soft pills in small capitals |
| `\bloomed \inbud \thorn \sown \fallen` | ready-made tags: done, in progress, a warning, not started, failed |
| `\lxquote{text}{source}` | an epigraph in script |
| `\lxinitial{E}very ...` | a crimson lettrine |
| `\lxfig[h]{file}` | figure bounded on both axes |
| `\lxrows`, `\colhead{}`, `\code{}` | alternating table rows, small-capital heads, mono names |
| `\hl \habit \leaf \sky \crimson \dimtext` | rose, brown, green, dawn blue, crimson, stone grey |
| `\bignum[colour]{N}` | stat number in IM FELL |
| `\lxemblem[scale]`, `\lxrose[colour]` | ornaments inline; in TikZ: `\pic[scale=0.2] at (x,y) {lxrosepic};` (also `lxemblem`, `lxleafpic`, `lxpetal`, `lxcross`) |
| `\lxrule[width]` | the rose stem rule under titles |
| `\fell`, `\fellsc`, `\lxlabel`, `\lxscript` | the font switches |
| `\lxsym{→}` | arrows and signs the text faces lack (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ✠` are mapped already |

Colours: `lxstone lxcard lxmist lxink lxhabit lxcream lxrose lxblush
lxcrimson lxleaf lxgold lxsky lxdim`.

## Pitfalls

- A TikZ `scale` is a factor, not a length: the pics are drawn in
  centimetres, so `scale=0.2` gives a rose 4 mm across.
- Inside a picture whose x unit is stretched (`x=\linewidth`), give the pics
  `x=1cm`, or they stretch with it (see `\lxrule`).
- Spaced small capitals (`\lxlabel`) lose their word spaces inside a TikZ
  node with `text width`: put the text in a `\parbox` inside the node (as
  `\lxpanel` does).
- The `scriptorium` body is a listing: start it at column one, in a
  `[fragile]` frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `lxstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
