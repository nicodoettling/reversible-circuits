# Sparse-band extension audit

Date: 2026-12-15. Owner: sparse_band. Commit: ae4bfc43122cb495b03c754588730fa61727cf97.

Target: global uniform identity words Omega(N,m), products rightmost first. Primary kernel: the half-lazy exact same-product {3,4,5} heat bath specified in GOAL_SPEC.md, with valid lengths equally weighted and nonwrapping windows uniformly selected. Structural cap claims apply to all bounded-slot stationary kernels when stated.

Objective: extend worst-case slow mixing beyond m <= epsilon N, or establish a precise limitation of capped-component / reservoir switching. Current accepted lower bound is exp(c N/sqrt(m)) throughout C N^(2/3) log^(4/3) N <= m <= epsilon N. Current dense sufficient length is C N^4 log N.

Routes:
1. Audit unused-label and doubled-edge reference switching, including exact feasibility beyond linear m.
2. Use exact assembly weights and component-merger switching to test boundary mass under the cap, targeting m/N -> infinity below N log N.
3. If a new trap survives, prove its stationary conditional boundary estimate; reachable paths alone do not suffice.

Known exclusions: frozen dense core plus doubled-edge reservoir has a polynomial triple portal. Every union of support profiles has conductance bounded below at m >= C N log N. No reuse of either invalid embedding or a profile cut above that range.

Failure modes: cap empty; reference comparison class empty; high-genus weight dominates; stationary boundary layer large; conflation of pointwise reachable move and average stationary flow.

Proof and finite checks: establish analytic claims first, then exact identity-word enumeration only for named finite tests. Boundary cases m odd, m=0, m=2, N=2 and near-minimal connected components will be recorded. Python 3.14.4, standard library only; deterministic exact checks need no seed.

Read: PROJECT_MAP.md, HANDOFF.md relevant dated entries, GOAL_SPEC.md, project skill and sampling/experiments references, rare_cap_mixing.tex, conductance_obstruction.tex, prior sparse-extension proof/report.
