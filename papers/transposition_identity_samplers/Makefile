LATEXMK ?= latexmk
PDF_FLAGS = -pdf -interaction=nonstopmode -halt-on-error -outdir=build

# Only the preamble is shared. Include nested inputs of fast_refresh.tex.
SUPPLEMENT = $(addprefix sections/,$(addsuffix .tex,exact_small_cases \
    finite_spectral_evidence scalable_diagnostics experimental_additions \
    cryptographic_experiments internal_sources))
MAIN = $(filter-out $(SUPPLEMENT),$(wildcard sections/*.tex))

.PHONY: all
all: main.pdf experiments.pdf identity_transposition_samplers.pdf

main.pdf: main.tex preamble.tex $(MAIN)
	$(LATEXMK) $(PDF_FLAGS) main.tex
	cp build/main.pdf $@

experiments.pdf: experiments.tex preamble.tex $(SUPPLEMENT)
	$(LATEXMK) $(PDF_FLAGS) experiments.tex
	cp build/experiments.pdf $@

identity_transposition_samplers.pdf: main.pdf
	cp $< $@
