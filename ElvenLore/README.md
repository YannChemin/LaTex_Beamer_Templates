# Lecture template: ElvenLore (the valley at twilight, Art Nouveau)

A quiet, luminous look inspired by the elven refuges of fantasy cinema, with
Art Nouveau as its second voice: ivory vellum and deep green ink, sage and
leaf green, autumn gold, a dusk-blue sky; flowing whiplash curves, vines and
falling leaves, arched panels, halo discs and starlight. The emblem (a
pointed arch with stars, two vines curling up its sides, standing on a halo)
and every other ornament are original TikZ geometry; no film artwork,
script, emblem or name is used.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL, from Google Fonts): Federant (Art
Nouveau titles, numbers), Elsie (kicker, numerals, initials), Cormorant
Garamond SemiBold/Bold and italics (text, small-capital labels; static
instances cut from the variable font). Mono is DejaVu Sans Mono.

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
| `\elfooterdeck` | `Deck name` (Elsie, footer left) |
| `\elfooterclass` | `set down by lamplight, for the council` (footer centre, italic) |
| `\elkicker` | `A tale of the valley` (Elsie line above the title) |
| `\eltitlesize` | `\fontsize{26}{30}`; shrink for a long title |
| `\elmargin` | 12 mm side margin |

## Theme vocabulary

| Element | Use |
|---|---|
| title page | twilight valley; the title on an arched ivory panel at left, the emblem in the sky's halo at right |
| `\elsection{ii}{Title}{sub-line}` | section divider on evening green: emblem, numeral, title, rule; opens a beamer `\section` |
| `\elclosing{Line}{sub-line}` | closing slide in the valley |
| `folio` env, `[accent]{Title}` | ivory panel with an arched top, a double edge and the title in small capitals between two leaves; accents `elleaf` (default), `elgold`, `eldusk`, `elrose`, `elsage`; an empty title is allowed |
| `lay` env | the one message, centred italic on a pale gold band, a vine curling in from each end |
| `starglass` env, `[label]` | command box, silver on night blue; verbatim body, frame needs `[fragile]` |
| `\elstars{label}{n}` | a rating out of five as sparkles (`\elstars[3]{..}{..}` for another scale) |
| `\eltag[text]{fill}{text}`, `\eltagline{colour}{text}` | rounded tags in small capitals |
| `\evergreen \blossoming \fading \seedling \withered` | ready-made tags: done, in progress, a warning, not started, failed |
| `\elfig[h]{file}` | figure bounded on both axes |
| `\elrows`, `\colhead{}`, `\code{}` | alternating table rows, small-capital heads, mono names |
| `\hl \leaf \dusk \rose \dimtext` | gold, leaf green, dusk blue, copper-rose, grey-green |
| `\bignum[colour]{N}` | stat number in Federant |
| `\elinitial{E}very ...` | an ornamental initial in Elsie |
| `\elemblem[scale]`, `\elleaf[colour]`, `\elsparkle[colour]` | ornaments inline; in TikZ: `\pic[scale=0.3,rotate=70] at (x,y) {elleafpic};` (also `elemblem`, `elhalo`, `elsparkle`) |
| `\elrule[width]` | the whiplash rule under titles |
| `\nouveau`, `\elsie`, `\ellabel` | the font switches |
| `\elsym{→}` | arrows and signs the text faces lack (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ❧` are mapped already |

Colours: `elpaper elcard elmist elink elsage elleaf elgold elpale elrose
eldusk elnight elsilver eldim`.

## Pitfalls

- A TikZ `scale` is a factor, not a length: `scale=0.3` draws a leaf 3 mm
  long (the pics are drawn in centimetres). `scale=3mm` makes it about 8.5
  times larger.
- Inside a picture whose x unit is stretched (`x=\linewidth`), give the pics
  `x=1cm`, or the leaves stretch with it (see `\elrule`).
- Spaced small capitals (`\ellabel`) lose their word spaces inside a TikZ
  node with `text width`: put the text in a `\parbox` inside the node (as
  `\elpanel` does).
- The `starglass` body is a listing: start it at column one, in a
  `[fragile]` frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `elstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
