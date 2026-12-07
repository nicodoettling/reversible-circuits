LATEXMK ?= latexmk

.PHONY: all
all: main.pdf experiments.pdf identity_transposition_samplers.pdf

main.pdf: main.tex preamble.tex $(wildcard sections/*.tex)
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
	cp build/main.pdf main.pdf

experiments.pdf: experiments.tex preamble.tex $(wildcard sections/*.tex)
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=build experiments.tex
	cp build/experiments.pdf experiments.pdf

identity_transposition_samplers.pdf: main.pdf
	cp main.pdf identity_transposition_samplers.pdf
