# Lecture template: Grimdark (gothic power-armour theme)

A gothic science-fiction look inspired by grimdark armoured-crusader
imagery: brushed gunmetal plates with rivets, gold trim, chapter blue and
blood red, Roman capitals for titles, a book face for the text and a
blackletter kicker. All ornaments (emblem, wax seal, scroll, plates) are
original TikZ drawings; no third-party artwork, logo or name is used.

    make            # data figures, diagrams, then presentation.pdf
    make check      # gate: 0 frames overflowing, 0 overfull lines
    make brand      # redraw the grounds in figures/ (numpy, Pillow)
    make clean      # remove LaTeX auxiliary files
    make distclean  # also remove the PDF and build/

Needs XeLaTeX + beamer, latexmk, Graphviz and Python 3 with matplotlib.
Fonts are bundled in `fonts/` (SIL OFL, copied from TeX Live): Cinzel
(titles, tags, numbers), EB Garamond (text), Missaali (blackletter kicker and
initials). Mono is DejaVu Sans Mono.

## Start a deck

1. Copy the folder: `cp -r Grimdark ~/talks/YYYYMMDD_topic`.
2. In `presentation.tex`, set the footer hooks, the kicker and the title
   block, then replace the example slides. `make check` after each change.
3. Each figure: numbers in `data/<name>.csv`, a function in
   `scripts/make_figures.py`, its name in `PLOTS` in the `Makefile`.
4. Graphviz sources go in `diagrams/*.dot`; they are rendered to `build/`.

## Hooks

| Hook | Default |
|---|---|
| `\gdfooterdeck` | `DECK NAME` (gold, footer left) |
| `\gdfooterclass` | `FOR THE BRIEFING ROOM ONLY` (red, footer centre) |
| `\gdkicker` | `Briefing` (blackletter line above the title) |
| `\gdtitlesize` | `\fontsize{24}{29}`; shrink for a long title |
| `\gdmargin`, `\gdchamfer` | 10 mm side margin, 2.2 mm plate chamfer |

## Theme vocabulary

| Element | Use |
|---|---|
| `\gdsection{II}{Title}{sub-line}` | section divider: emblem, Roman numeral, title; opens a beamer `\section` |
| `\gdclosing{Line}{sub-line}` | closing slide |
| `plate` env, `[band colour]{Title}` | armour plate, chamfered, gold edge, title band (default `gdblue`; e.g. `gdgreen!45!black`, `gdred!70!black`, `gdnavy`, `gdbronze!60!black`); an empty title drops the band |
| `sealedplate` env | the same plate with a wax seal on its upper right corner; one per slide at most |
| `scroll` env, `[source]` | parchment scroll for the key message, source in small capitals |
| `cogitator` env, `[label]` | green phosphor command box; verbatim body, frame needs `[fragile]` |
| `\gdfig[h]{file}` | figure bounded on both axes |
| `\gdrows`, `\colhead{}`, `\code{}` | alternating table rows, Cinzel heads, mono names |
| `\gdtag{colour}{TEXT}`, `\gdtagline{colour}{TEXT}` | chamfered tags, filled or outlined |
| `\sanctioned \pending \purged \servitor \commander` | ready-made tags: passed, waiting, failed, machine step, human decision |
| `\hl \gold \blood \gr \dimtext` | bright gold, gold, red, green, dim text |
| `\bignum[colour]{N}` | stat number in Cinzel Black |
| `\gdinitial{A}` | blackletter red initial for an opening paragraph |
| `\gdemblem[scale]`, `\gdseal[scale]` | the emblem and the seal inline; in TikZ: `\pic[scale=0.4] at (x,y) {gdseal};` |
| `\gdlozenge[colour]{size}`, `\gdrule[width]` | the bullet mark and the gold title rule |
| `\gdsym{→}` | arrows and signs EB Garamond lacks (DejaVu Sans); `→ ← ↔ ✓ ✗ ⚠ × ≥ ≤ ✠` are mapped already |

Colours: `gdvoid gdplate gdsteel gdgold gdbright gdbronze gdblue gdnavy
gdred gdwax gdbone gdparch gdink gddim gdgreen gdamber`.

## Pitfalls

- Cinzel has no lower case (its lower case are small capitals): write titles
  in title case; `\MakeUppercase` is not needed.
- The `cogitator` body is a listing: start it at column one, in a
  `[fragile]` frame.
- `step` is a TikZ key already: name your own TikZ styles with a prefix
  (the example uses `gdstep`).
- The title, divider and closing slides are `noframenumbering`; the footer
  counts content slides only.

SPDX-License-Identifier: Unlicense (fonts: SIL OFL, see `fonts/OFL-*.txt`).
