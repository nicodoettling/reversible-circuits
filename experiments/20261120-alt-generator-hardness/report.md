# Report: alternative-generator hardness run

2026-11-20.  Stopped by the user after unit U1 of `plan.md`.

**Verdict for the run objective (GOAL_SPEC.md, H1-H4): inconclusive.**  Only
the calibration unit ran.  No alternative library was examined, no candidate
was built and no assumption was proposed.

**Verdict for U1: keep.**  It establishes a statistical control and two
general lemmas that frame the later units.  All three were proved by Fable 5.2
authors and certified in their exact versions by Opus 5.5 reviewers, with
coordinator reruns of the decisive checks.  Same-model review is correlated
evidence; nothing here is external certification.  Exact statements and
statuses are in `claim-ledger.md`.

## Results

**Transposition control (rows `U1-A`, `U1-A-S`).**  Let `m >= 2` be even,
`N >= m`, `rho = 2m(m-2)/(3(N-m+1))`, and let `D(N,m)` be uniform on the
words made of `m/2` distinct, pairwise disjoint transpositions, each used
twice.  Then

```text
rho/(1+rho) <= TV(U(N,m), D(N,m))                 for all N >= m,
TV(U(N,m), D(N,m)) <= rho < (2/3) m^2/N            for N >= 4m^2 (2/3 optimal),
lim_{N -> oo} N * TV(U(N,m), D(N,m)) = 2m(m-2)/3   for fixed m.
```

`D` has an exact sampler with expected cost about `lambda * m` fair bits.  No
exact fair-bit sampler for `D` has a bounded worst case when `N >= 3`, but a
truncated variant runs in worst-case polynomial time, always outputs an
identity word, and adds error `(3m/2)(17/32)^r`.  So for `m <= lambda^a`, the
uniform identity-word law is within `1.5 lambda^(2a) 2^(-lambda)` of a law
samplable in time `poly(m, lambda)`.  The transposition model at
`m = poly(lambda)` is therefore class SAMPLABLE: a control under decision (3),
not a hardness-grounded result.  The bound is explicit for every `N`, unlike
the sparse-sampler record S-SPARSE, whose bound is vacuous below about
`N = 2^160`.

**Locality (row `U1-B`).**  The identity-word law up to length `m` is
determined by the relations of length at most `m`; the rooted, labeled,
undirected ball of radius `r` determines the identity words up to length
`2r+1`, and this is optimal.  Comparison principle (B6): if `G` is a marked
quotient of an explicitly understood group `Gamma` and no nontrivial kernel
element has length at most `m`, the laws agree up to length `m`; in general
their total-variation distance is the mass of kernel words.

**Sampler implies finder (row `U1-C`).**  Fix a public library, a declared
trivial set `T` of identity words (for example those implied by the
construction's known relators) and `delta`, the uniform mass outside `T`.  Any
sampler whose output passes the single test "is the word in `T`" with
advantage `a` outputs identity words outside `T` with probability at least
`delta - a - f`, where `f` is its error.  If `T` is decidable in
`poly(lambda)` and finding identity words outside `T` is hard for uniform
adversaries, every uniform sampler is distinguished.  Against nonuniform
adversaries that hardness assumption is false whenever `delta > 0`.

## Coordinator's reading for the next units

This is the coordinator's synthesis of `U1-B` and `U1-C`, not a separately
reviewed claim.  For a fixed library and `m = poly(lambda)`, let `Gamma` be
the group defined by the relators the library's construction makes public,
and `delta(m)` the uniform mass of identity words that are nontrivial in
`Gamma`.

1. If `delta(m)` is negligible, the target law is within `delta(m)` of the
   identity-word law of `Gamma`, a question about `Gamma` alone.  That is the
   transposition case (`delta ~ m(m-2)/(3N)`).
2. If `delta(m)` is not negligible and triviality in `Gamma` is decidable
   efficiently, any good sampler finds new short relations at rate about
   `delta(m)`.  An F-sampler can then not be grounded on the hardness of
   finding short relations; any assumption must concern the distribution of
   the relations, not their existence.
3. If triviality in `Gamma` is not efficiently decidable at length `m`, C2
   does not apply.  Whether hardness can come from there is open (row
   `U1-C-open`).

Contract K escapes case 2 because the sampler holds a secret.  Under
decision (1), K is attempted only after a reviewed lemma obstructs F for that
library; whether C2 together with a computed non-negligible `delta(m)` counts
as such a lemma is for the user to decide.

## Sampler table

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
| --- | --- | --- | --- | --- | --- |
| `D(N,m)`, exact doubled-disjoint-matching sampler (`roles/u1-author-a/sampler_d.py`) | `U(N,m)`, transpositions, `N >= 4m^2` | yes, every output, including the truncated variant | not applicable: a direct sampler, not a chain; its support is a union of Hurwitz orbits that carries all but at most `(2/3)m^2/N` of the target mass | exact TV tables by three implementations; proofs reviewed | keep, as a control |

## Libraries

| model | length regime | class | sampler or candidate | attacks | residual assumption | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| all transpositions of `S_N` (control) | even `m`, `N >= 4m^2`; includes `m = poly(lambda)` | SAMPLABLE | `D(N,m)`, error `< (2/3)m^2/N` | none needed | none | control |
| Kassabov generators for `S_N` or `A_N` | not started | | | | | |
| all 3-bit reversible gates on `n` wires | not started | | | | | |
| `PSL_2(F_q)` on the projective line (comparison track) | not started | | | | | |

## First missing step

U2: an explicit Kassabov generating set, with admissible `N`, its theorem and
hypotheses, and a decision on whether each generator can be evaluated and
inverted on `log N`-bit point labels in `poly(log N)` time.  After that, the
first missing lemma is U3's: for that library and `m = poly(lambda)`,
determine `delta(m)` for the relators its construction declares, or show that
the marked quotient has no kernel element of length at most `m`.

## Reproduction

Python 3.14.4, standard library, scripts run as `python3 -B`.  Commands,
parameters and outputs of the coordinator checks are in `results.jsonl`.
Each role directory holds its own scripts and JSON; the exact tables print
with `python3 -B roles/u1-exact-reference/make_tables.py {e1,e2,e2s,e3,e4,e5,e5ab}`.
No seeds are involved except in the sampler's Monte Carlo diagnostics, which
record theirs.
