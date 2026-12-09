# Lecture template -- Lisieux look (abbey stone, cloister and climbing roses beamer theme).
# Same layout as the other Lecture templates.
#
#   make            data figures, diagrams, then presentation.pdf
#   make check      no frame overflows its page, no overfull line
#   make brand      redraw the grounds in figures/ (scripts/make_brand.py)
#   make clean | distclean
#
# Engine: XeLaTeX (fontspec; IM FELL French Canon, Pinyon Script and EB Garamond bundled in fonts/).
# Diagrams: Graphviz with the bundled fonts through diagrams/fonts.conf.
# SPDX-License-Identifier: Unlicense

DECK     := presentation
LATEXMK  := latexmk
LMKFLAGS := -xelatex -interaction=nonstopmode -halt-on-error -quiet
DOTS     := $(wildcard diagrams/*.dot)
DIAGRAMS := $(patsubst diagrams/%.dot,build/%.pdf,$(DOTS))
PLOTS    := build/example_bars.pdf
export FONTCONFIG_FILE := $(CURDIR)/diagrams/fonts.conf

.PHONY: all check brand clean distclean
all: $(DECK).pdf

$(DECK).pdf: $(DECK).tex beamerthemelisieux.sty $(DIAGRAMS) $(PLOTS)
	$(LATEXMK) $(LMKFLAGS) $<

$(PLOTS) &: scripts/make_figures.py $(wildcard data/*.csv) | build
	python3 -I scripts/make_figures.py

build/%.pdf: diagrams/%.dot diagrams/fonts.conf | build
	dot -Tpdf $< -o $@

# Not a dependency of the deck: the grounds in figures/ are already in place.
# Needs numpy and Pillow.
brand:
	python3 -I scripts/make_brand.py

build:
	mkdir -p build

# An overfull \vbox means a frame runs under the footer; an overfull \hbox
# means a line or table runs past the margin.
check: all
	@v=$$(grep -c 'Overfull .vbox' $(DECK).log || true); \
	 h=$$(grep -c 'Overfull .hbox' $(DECK).log || true); \
	 echo "$(DECK): $$v frame(s) overflowing, $$h overfull line(s)"; \
	 [ "$$v" -eq 0 -a "$$h" -eq 0 ]

clean:
	$(LATEXMK) -quiet -c $(DECK).tex
distclean: clean
	$(LATEXMK) -quiet -C $(DECK).tex
	rm -rf build
