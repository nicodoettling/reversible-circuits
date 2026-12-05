# Empirical role plan

Target laws: exact K^T(W_b) for explicitly equivalent fixed-length NCT words;
complete descriptions are exposed. K is half lazy, then uniform feasible
r in {2,3,4,5}, uniform nonwrapping window and uniform exact product fiber.
Rightmost-first evaluation. This tests specified schedules, not the existence
of any polynomial schedule and not general canonical compiler coverage.

Use n=3 with complete enumeration of all block fibers for efficient exact
sampling. Independently validate the existing MITM cardinalities against every
nonempty enumerated fiber, and sample replacement endpoint preservation. Tests
use m=16 or 32, times 0,m,m^2,4m^2, three fixed independent seeds, and disjoint
training/test trajectories. Features are gate counts, quarter-position gate
counts, gate type counts, adjacent repeats and low-degree syntax statistics.
Fit a threshold stump and a standardized nearest-centroid rule only on training
samples. Report both held-out accuracies and Wilson intervals; no held-out
feature selection. Save all words so other attacks can reproduce the data.

Chosen pairs: identity made from one repeated involution versus another;
a nonidentity two-gate prefix followed by alternate repeated-involution padding.
Both labels have the same exact endpoint. Simple endpoint sign/cycle/fixed-point
attacks therefore have no distinguishing information. Full truth tables are
exponential-wire finite diagnostics. n=3 is below the asymptotic n>=4 regime
of H and supplies no direct evidence for that separate assumption.

All code is stdlib-only; no installs, Git mutations, or shared-file edits.
Record Python, command, parent commit, SHA256 and all seeds. Run a small n=4
pilot if the exact MITM runtime permits. Stop after bounded checks rather than
inferring security from unsuccessful syntax classifiers.
