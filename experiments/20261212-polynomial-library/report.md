# Polynomial choices: a narrower open target and an algebraic candidate

Date: 2026-12-12. Verdict: **proof-progress on necessary conditions and
algebraic construction; requested practical component theorem unresolved**.
Decision: **no-decision** on adopting a new sampler library.

The user confirmed that poly(n) distinct gate choices and poly(n) Toffoli
implementation cost are acceptable, including gates acting on all wires.
The earlier NCT, full-three-wire, and constant-cardinality expander
obstructions do not establish impossibility for this larger class.

The positive result is algebraic: the checked Guralnick--Kantor--Kassabov--
Lubotzky total-length O(log N) presentation, with evaluated relator prefixes
added as gates, gives an O(n)-element alphabet generating A_(2^n). Its full
pair-relation group is exactly A_(2^n), so no extra multiplicative
group-valued label distinguishes fixed-length identity words. The proof
accounts for inverses, identity, and duplicate permutation values.

Two essential requirements remain unproved: a derivation that never needs
more than the existing m slots, and polynomial elementary implementations
of the source presentation's base generators. Prefix gates inherit
polynomial cost only if those base implementations are supplied. Therefore
this is not a claimed example with O(1) components.

The necessary-condition result is quantitative. If H_b is the group
defined by all correct short equal-length equations, K=ker(H_b->G), and D
is the base Cayley diameter, then

    #components(Omega_m) >= min(|K|, floor(m/(2D+1))+1).

Consequently a constant component bound in long polynomial-N regimes with
polynomial D requires bounded K. Unlike a bare padding argument, this
supplies explicit witness lengths. It remains a necessary condition only.

The cardinality objection is valid for sparse basis-state gates: a
transposition-only generating set needs at least N-1 members, and any
universal subset of the connected alphabet B_N=T_N T_N needs at least
ceil((N-1)/2). Exponentially many basis states must be moved by some
generators of a polynomial-size library; this need not require large
elementary cost, as ordinary Toffoli illustrates.

Statements, proofs, exceptions, and missing lemmas: [proof.md](proof.md).
Statuses and dependencies: [claim_ledger.md](claim_ledger.md).

## Verification

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
This was analytic research and source inspection; no numerical experiment,
random seed, burn-in, sampler code, package installation, or benchmark was
used. Each of three roles wrote a checkpoint and final report. The
coordinator inspected them and reconstructed the principal deductions.
Boundary cases m=0,1,2, odd lengths with I, trivial groups, inverse symbols,
and duplicate prefixes were checked analytically.

Primary source: https://arxiv.org/html/math/0602508v2 , Theorem A,
Corollary 3.23, the literal-length definition, and the coordinate-conjugator
issue in Remark 3.14. The separate Computational Approach formulas were
not used; the presentations role records their later correction.

No manuscript, HANDOFF, map, catalogue baseline, skill, or previous
experiment was changed. The new evidence remains pending separate map
integration. Existing untracked work was preserved.

## Changed-file manifest

Eleven new files under experiments/20261212-polynomial-library/:

- plan.md
- proof.md
- claim_ledger.md
- report.md
- roles/constructive/checkpoint.md
- roles/constructive/report.md
- roles/limits/plan.md
- roles/limits/checkpoint.md
- roles/limits/report.md
- roles/presentations/checkpoint.md
- roles/presentations/report.md
