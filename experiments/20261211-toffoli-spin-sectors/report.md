# Result: a spin class can contain many frozen components

Date: 2026-12-11. **Verdict: reject spin conditioning as a general repair of
the fixed-length local chain; promote the positive-sector obstruction.**

For any specified central double cover and fixed lifts of the elementary
gates, squaring an identity circuit gives spin +1. Cyclic rotations preserve
the lift sign. Applying these elementary identities to the preceding
Toffoli directed-cycle construction proves disconnectedness inside the
positive-spin sector itself.

More strongly, all ordered cycles on d=n-1 labeled data wires, with one
common control, have the same order r. Their identity words V^(2r) give
d! distinct positive-spin absorbing states at the same even length
M=2dr<2d^2 N, whenever b<=n-2. Every positive integer repetition retains
these properties. Thus constant or O(log n) contiguous windows cannot
guarantee worst-case mixing within this sector at all sufficiently large
polynomial-in-N lengths.

On seven wires the earlier exact order check gives r=21. The new algebraic
corollary is at least 720 isolated positive-spin words of length 252 for
all windows of at most five gates. No numerical spin evaluator is used.

Precise target, conventions, theorem, proof, boundary checks, and limits:
[proof.md](proof.md). Status/assumption audit: [claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Same-lift contiguous Toffoli/NCT heat bath | Uniform fixed-length positive-spin identity words | Yes | Not the relevant classification; many singleton components remain | Exact central algebra plus inherited frozen-word proof and finite order checks | reject as a worst-case mixer |

This does not settle the negative-spin sector, typical-start mixing, or
efficient direct sampling. It also does not establish that arbitrary
chosen gate lifts are conserved by the original unconditioned kernel.
If they are not, the explicitly defined same-lift bath still has the
proved obstruction. Restricting to an actual communicating component is
a different target; finite convergence then follows, but a polynomial
gap remains an additional mathematical obligation.

There is also a checked algebraic qualification to the all-wires premise:
at n=4, TT <-> CC for T=Toffoli(0,1 -> 2) and C=CNOT(0 -> 2) leaves wire 3
untouched but flips the standard Spin sign. Their lift squares are -1 and
+1 respectively, independently of lift-sign choices. This refutes the
unqualified full-NCT statement; large-n and pure-Toffoli compatibility are
separate questions and remain unresolved here.

## Evidence and scope

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
This is a proof-only follow-up: no new numerical run, seed, burn-in,
trajectory, or sampler implementation. The prior exact construction checks
were read as dependencies; their fingerprints are retained in the ledger.

The coordinator reviewed the existing map, local-hiding Schur branch,
prior frozen proof, and a targeted external source: Fried, *Alternating
groups and moduli space lifting invariants*, section 1.1.4 and Theorem 1.3.
The source's odd-order factors and Hurwitz/Nielsen-class hypotheses do not
supply a Toffoli component-classification theorem. No external theorem is
needed for the central squaring/rotation calculation.

Separate analytic workers audited the central algebra, sector kernel, and
spin-compatibility caveats. Their reports are under roles/. Review remains
correlated internal review. Numerical verification by workers is not claimed.

No manuscript, HANDOFF, skill, map, or preceding experiment was changed.
No map inventory baseline was refreshed. The three pre-existing untracked
December 10 experiment directories were preserved.

## Changed-file manifest

All changes are new files in experiments/20261211-toffoli-spin-sectors/:

- plan.md
- proof.md
- claim_ledger.md
- report.md
- roles/algebra/report.md
- roles/spin/report.md
- roles/sector/report.md
