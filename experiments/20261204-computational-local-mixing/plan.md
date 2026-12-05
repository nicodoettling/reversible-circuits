# Computational assumptions from local circuit mixing

Date: 2026-12-04. Starting commit:
`b96b214f636af3e865bf3eb3bbf44859205d1a13`.

The user requests a natural computational assumption tied to local rewrites,
with polynomial compact size, rather than another statistical obstruction.
This explicitly supersedes the older mixing-only run scope. Preserve the two
preceding uncommitted audits. No commit/push is requested in this turn.

Target: a public nonlinear code on literal gate coordinates, obtained by a
public invertible realization of the existing compact heat bath. Compare a
noisy codeword with an independent uniform gate list, conditional on the public
encoding program. This is a sampler-defined pair of laws, not global identity
uniformity. Full circuit descriptions and the encoding program are public.

Freeze positive-control distinct NCT gates, rightmost-first composition,
half-laziness, feasible nonwrapping window lengths {2,3,4,5}. Nominal family:
n>=4, m=2n^2, T=m^2, t=floor(m/16). This is a falsifiable starting family,
not an asserted secure parameter recommendation. New operation: cyclic rank
shift within each exact same-product block fiber. It is a bijection for each
fixed public shift, and its average is the original heat bath with the exact
common-multiple offset law. Dyadic offsets give a quantified approximation.

Three independent roles:

- candidate: robust proof-search refinement, hidden-point alternative, and
  independent audit of the public-code reduction;
- decision: formalize the public-code law, attacks and finite bijection checks;
- search: attack literal transposition compactifications and the old history
  assumption, retaining distinctions from NCT.

Each role owns only its directory and writes plan, checkpoint and report.
Coordinator checks final reports, reruns decisive checks, and records a claim
ledger. All computations use Python standard library and fixed seeds. Exact
finite tests verify formulas and code, not asymptotic cryptographic security.

Expected failure modes: public inversion without noise; small-noise exhaustive
repair; insufficient error propagation; semantic/prefix/syntax leakage;
algebraic decoding; assuming a marginal mixing theorem survives disclosure of
the random program; confusing explicit point transpositions with compact NCT.
Stop after a precise candidate with checked reductions and known exclusions;
do not manufacture evidence of security from failure to find an attack.
