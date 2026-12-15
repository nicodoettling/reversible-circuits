# Run manifest

- Starting repository commit: 4e17869 (see raw environment records for full hash).
- User authorized research continuation toward prescribed-word synchronization, then explicitly requested committing and pushing the result on December 15, 2026 (Europe/Berlin).
- Earlier work was interrupted; the current bounded continuation began at 22:59 UTC December 14. A one-hour no-improvement cutoff was set. A factor-N improvement was obtained before that cutoff.
- Active roles: coordinator, fixed_gate_proof, switching_words, forest. Inherited model/configuration; initial children were analytic and tool-less; the final transfer reviewer directly inspected the inherited source. Coordinator owns all durable edits.
- Python 3.14.4, standard library only. No packages installed. All computations are reproducible from this directory and the retained project helpers.
- Deterministic exact commands: python3 -B experiments/20261214-143553-fixed-word-coupling/verify_fixed_gate.py; verify_marked_forest.py; verify_preparation.py (same directory prefix for each).
- Switching diagnostic: python3 -B experiments/20261214-143553-fixed-word-coupling/switching_probe.py. N=6,12,24,48; seeds 20261214,20261215,20261216; 40 trials per schedule/initial condition/seed; cap 10N^3. Seven prescribed schedules, independent of instruction randomness.
- Manuscript build: latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex in papers/transposition_identity_samplers; copy resulting main.pdf to identity_transposition_samplers.pdf.
- Map checks: manage.py validate, check-freshness, render --check; unittest discovery in notes/project-map. Existing nine unrelated source-fingerprint discrepancies and wider inventory drift are retained, not bulk refreshed.
- No sampler transition logic changed. Exact preparation and auxiliary coupling checks are appropriate validation. Monte Carlo schedules do not establish asymptotic mixing.
