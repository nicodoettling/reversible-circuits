# Mixing-section revision

Verdict: **keep**, subject to coordinator integration and a full-document build.
This is an editorial revision of existing results, not an independent proof
certification or a new mixing theorem.

## Deliverables

Proposed replacements are in `proposed/`:

- `dense_local_mixing.tex`: short proof overview; explicit deck, square,
  fallback, common-instruction, density, core, hybrid, root, and connector
  definitions; shorter proof sentences.
- `refreshed_square_mixing.tex`: shorter description of fresh-label averaging
  and whole-experiment conditioning. Its scope now points to the separate
  rare-cap slow-band result, avoiding a misleading purely historical frontier.
- `endpoint_buffer_routes.tex`: explicit word-product notation, endpoint law,
  correction buffers, and joint demand. The local-implementation limitation
  remains explicit.
- `theoretical_status.tex`: paper-style structural results and conditional
  reductions. Projection, fiber averages, all three Poincare assumptions,
  and length-weighted comparison congestion are now defined by formulas.
- `expander_gate_sets.tex`: a separate benchmark with an explicit lazy-walk
  convention and an explicit accuracy parameter.
- `experimental_additions.tex`: implementation-check coverage and both
  finite projection-conductance values, extracted from theoretical_status.

All original theorem labels and tagged displayed estimates are retained.
All five sections retain their original scope, exceptional cases and open
problems. The revisions concern explicit transpositions, not compact NCT.

## Clarifications that need review

1. The generic spectral mixing bound now explicitly assumes uniform
   stationarity. The original sentence omitted this necessary hypothesis.
2. The canonical-route congestion sentence now assumes that a constant
   fraction of stationary all-pairs demand crosses the canonical state.
   Merely positive demand would not imply the original claimed scale.
3. The expander benchmark now makes the underlying unconditioned walk lazy.
   Its fixed-length target still uses only the stated generator alphabet.
   This avoids an unstated periodicity assumption or a silent target change.
4. The conditional large-block theorem now specifies a half-lazy uniform
   nonwrapping window kernel. Its path congestion formula makes the original
   comparison premise explicit, including repeated edge traversals.
5. The old phrase about a `fresh-square certificate for support expansion`
   was an undefined run-level summary, with no theorem or proof in the assigned
   section. I omitted that phrase while preserving the separately proved
   fresh-square progress lemma and all formal results. Restore a precise
   statement elsewhere only if its source and hypotheses are available.

These are scope/definition repairs. No theorem exponents were strengthened.

## Integration requirements

- Add `sec:conditional-block-sampling` to the revised conditional sampling
  section; the proposed structural section refers to it.
- Shared preliminaries should define stationary flow, Dirichlet form, gap,
  conductance, and total-variation mixing time. The assigned sections define
  their own additional local notation.
- Integrate the experimental additions into the separate supplement. They
  should not remain in the main theory text.
- The comparison objects called `experiments` in the dense and endpoint proofs
  are random-variable constructions, not empirical experiment results. They
  must remain in the proofs.

## Checks

`checks.json` records preservation of all original labels and every tagged
math display. A standalone harness (`check-main.tex`) compiled with pdflatex
successfully: 14 pages, no overfull boxes, no TeX errors. External manuscript
references are intentionally unresolved in this standalone harness.

Command:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=notes/20261207-crypto-revision/roles/mixing notes/20261207-crypto-revision/roles/mixing/check-main.tex
```

Generated build files were removed after recording the result. No scientific
experiments were rerun because no sampler logic or theorem parameters changed.

Kassabov's primary abstract records were checked at
<https://arxiv.org/abs/math/0503204> and
<https://arxiv.org/abs/math/0505624>. They support only the bounded-degree
expander existence claim used in the benchmark; no bridge theorem is attributed
to them.

## File ownership and status

Only this worker's role directory was edited: checkpoint.md, report.md,
checks.json, check-main.tex, and the six proposed TeX files above.
A final `git status --short` also showed coordinator edits under
papers/transposition_identity_samplers and preexisting untracked crypto
research directories. Those were not changed by this worker.
