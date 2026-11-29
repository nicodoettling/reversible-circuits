# R2 final report v1: an exact obstruction to iid seed-bank reuse

2026-11-14. **Candidate verdict: reject. Obstruction disposition: keep pending
coordinator/adversarial review.** Full proof and games are in proof-v1.md;
the result is an author proof with exact finite checks, not external
certification. No claim that all generated-library samplers fail is made.

## Result and mechanism

For d>=3 choose a public random vector/covector pair(a,b) with b(a)=1 and
the succinct transvection library

    L_pk = {I+a c : c(a)=0,c!=0} union {I+u b : b(u)=0,u!=0}.

The two wings are disjoint, each has2^(d-1)-1 symbols, and together generate
all GL_d(F_2). The library law is explicitly generated before any secret
identity seeds. Products act rightmost first. Every length-three identity
word belongs to exactly one of two equally sized families, recognized by
the rank of the span of its image labels: rank1 or rank2.

Setup stores t independent exactly uniform length-three identity seeds.
Sample selects one seed uniformly and refreshes exactly uniformly within
its family. This is the output law of ideal uniform conjugation by the
public-library stabilizer; an explicit direct sampler implements it without
an ideal oracle. The online sampler reuses the same public key and seed bank.

Each SINGLE output is exactly uniform over identity words conditional on
the public key, after averaging over secret setup data. Nevertheless, the
test that two output ranks agree has

    Real acceptance  = 1/2 + 1/(2t),
    Ideal acceptance = 1/2,
    Exact two-output total variation = 1/(2t).

Thus polynomially many iid seeds give a nonnegligible efficient attack,
even though every output has exact length and identity and the one-output
law is perfect. The failure is the setup-induced variance of the retained
family weight, not insufficient scrambling inside a family.

The exact code uses expected polynomial fair-bit time. The proof also gives
a strict bounded-time version: cap rejection sampling, use valid fallback
words, and retain the same family invariant. It has negligible one-output
error and at least1/(2t) two-output advantage. This separation avoids falsely
claiming exact bounded-depth sampling of non-dyadic probabilities.

## Explicit limits and exceptions

The admitted request lengths are0,2,3. Length0 gives the empty word; length2
is a uniform doubled symbol; length1 is infeasible. Lengths above3 are
unsupported, not classified. At d=2, odd identity lengths are infeasible for
this two-generator library; d>=3 has the displayed length-three relations.
The generated library is a K alternative and differs from the fixed full
transvection S_d library. No F claim or all-length sampler is obtained.

A deliberately balanced bank with exactly half the seeds in each family,
or a fresh fair family choice per call, gives exact independent ideal words
under the same perfect refresh. This proved exception rules out any broad
interpretation as an impossibility theorem for setup-generated sampling.
The report does not retune the rejected historical t<=M-n abelian claim.

Named remaining obligation for an invariant-preserving setup route:
K-INVARIANT-CALIBRATION. Under exact within-class refresh and the correct
single-output class mean, every efficient class bit must have negligible
secret-key-induced class-weight variance. The same-class test has excess
twice that variance. Here the variance is exactly1/(4t), so this necessary
obligation fails. No cryptographic assumption is needed or can defeat the
exhibited attack. For longer words, an actual mechanism that calibrates or
changes all exposed invariant weights remains unresolved.

## Evidence and reproducibility

One coordinator-reserved bounded job R2-CHECK1 completed with exit0 and
confirmed-helper cleanup semantics. It used a120second ceiling,1GiB
per-process ceiling, at most20,160 group states, and0.460seconds script time.
The exact command, stdout and provenance are in job-receipt-v1.json.

The checker verified:

- All11,475 ordered transvection pairs at d=2,3,4 satisfy the rank-one product
  classification; unique labels and involution identities also pass.
- All28 admissible public keys at d=3 have12 identity triples,6 in each
  family. Canonical d=4 and d=5 keys have84 and420 triples respectively.
- Literal generated-group orders are6,168,20,160 at d=2,3,4, matching GL_d.
- Exact enumeration of all seed-family banks through t=8 gives the stated
 1/(2t) advantage. A literal144-pair word game at d=3,t=1 gives TV1/2.
- The d=2 return counts for lengths0 through6 are1,0,2,0,6,0,22.
- 1,350 sampled correctness checks across deterministic seeds17,29,43 and
  d=3,4,8 pass identity, prescribed length and library membership. These
  checks support implementation correctness, not asymptotic security.
- The cached-prefix CP-1 countermodel retains21/2000>1/100 and posterior
  incidence21/221<1/10. The proof conditions on the entire seed bank before
  multiplying probabilities and then integrates, so does not reuse the
  rejected marginal-product step.

All51 raw records and12,334 counted assertions passed. Python3.12.3;
standard library only. Plan-start commit001efa21065729c8ce5a723ec1b2fc74964b01cb;
actual execution commit a089f590b6a5ab79526c682190678fe7c61768b3, advanced by
the coordinator. Code defaults to SystemRandom for algorithms; seeded Random
is used only in reproducible correctness diagnostics.

## Claim ledger for synthesis

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Transverse star library is nonabelian and generates GL_d | proved(author) | d>=2,b(a)=1 | proof-v1 Section2; finite group enumeration | coordinator review pending | keep |
| Triple fibers split exactly into equal rank1/rank2 families | proved(author) | d>=3, stated library | proof-v1 Section3; full pair classification and all d3 keys | coordinator review pending | keep |
| Candidate one-output law is exactly ideal | proved(author) | iid exact seed law, exact branch refresh, expected-time randomness | proof-v1 Sections4-5; exact bank enumeration | coordinator review pending | keep with hypotheses |
| Candidate repeated-sample security | refuted | polynomial iid seed bank; q=2 suffices | explicit polynomial rank test; exact TV1/(2t) | independent review pending | reject candidate |
| Strict bounded-time truncation restores security | refuted | valid family-preserving fallbacks | proof-v1 Section6 | independent review pending | reject claim |
| Balanced bank with perfect refresh gives all-q ideal law | proved(author) | equal family counts, exact refresh | proof-v1 Section7 | independent review pending | retain exception |
| General generated-library impossibility or longer-word security | unresolved | outside this mechanism | explicit scope limits | none | no inference |

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| iid seed bank plus exact family refresh | K, same-pk repeated U_pk,3 | yes | can move among conjugate subgroups within a rank family; cannot change selected seed rank | complete triple references; two-output TV1/(2t) | reject |

## Deliverables and closure

Worker-created files: plan-v1.md; checkpoint-v1.md; checkpoint-v2.md;
check_candidate_v1.py; proof-v1.md; results-v1.json; job-receipt-v1.json;
report-v1.md; freeze-v1.sha256. The coordinator-created task-v1.md was read
without modification. checkpoint-v2.md corrects the initial checkpoint's
approximate timestamp while preserving the original artifact.

All work is in the owned role directory. No mathematical job remains active
or reserved. No package installation, configuration change, separate CLI
research session, descendant agent, staging, commit, push or external message
was performed. Only coordinator messages were sent, preserving r3's blind
phase. Project-wide existing changes were left untouched. Final adoption
requires coordinator inspection and review of the exact proof version.
