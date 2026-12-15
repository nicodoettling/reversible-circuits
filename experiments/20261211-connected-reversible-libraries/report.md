# Universal connectivity remains open; a concrete enriched model survives

Date: 2026-12-11. **Verdict: keep the full three-wire alphabet as a candidate;
do not promote global connectivity.** The user's clarification requires
generation of S_(2^n) or A_(2^n). The connected restricted examples found
here do not satisfy that requirement.

The strongest universal candidate studied is A_3(n), all distinct reversible
permutations supported on at most three wires, with one idle symbol I.
It generates exactly A_(2^n) for n>=4. Each gate has at most eight ordinary
NCT gates in an exact three-bit implementation, as certified by complete
BFS over S_8. Gate arity stays three, but gates need not have order two.
Circuit length is fixed in the new primitive alphabet; this does not assert
fixed NCT length or uniform NCT words after compilation.

**New proved local result:** every word of length m>=2 has a nontrivial
two-gate same-product replacement. For overlapping gate supports, insert
and absorb NOT X on a shared wire: (g,h)->(gX,Xh). Disjoint gates commute;
idle cases have explicit moves. Thus the previous frozen Toffoli circuits
are no longer isolated. This does not show that they connect to the all-idle
word, or that the remaining number of components is bounded.

A separate general lemma proves identity-fiber connectivity at m<=2b for
any inverse-closed alphabet with I and windows through b. For the requested
growing lengths, the first unresolved sufficient lemma is the ability to
create an idle from every identity word without adding slots. After that,
idles can be parked and induction applied. A complete presentation allowing
intermediate growth does not establish this property.

Full mathematical statements and proofs: [proof.md](proof.md).
Assumptions and statuses: [claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Full <=3-wire reversible alphabet | Uniform fixed-length identity words generating A_(2^n) | Yes | Not the relevant classification; component bound unresolved | S_8 synthesis; legal local escapes; no-isolated-state proof | keep, connectivity unresolved |
| Fixed-common-control Fredkin | Uniform fixed-length identities in S_(n-1) | Yes | Inherits transposition square-refresh connectivity | All-input three-NCT decomposition | keep as benchmark; reject as full-generation solution |
| NOT_1 and adjacent wire SWAPs | Uniform fixed-length B_n identities | Yes | Different group; Tits plus square storage gives connectivity | Source theorem and algebraic length accounting | keep as benchmark; reject as full-generation solution |

## Verification

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Python 3.12.3, standard library only. Deterministic exhaustive checks, no
random seed, burn-in, thinning or trajectory inference. Command:

```sh
python3 -B experiments/20261211-connected-reversible-libraries/check.py
```

All assertions passed. The S_8 shortest NCT-length histogram is:

| Length | Number of permutations |
|---:|---:|
| 0 | 1 |
| 1 | 12 |
| 2 | 102 |
| 3 | 625 |
| 4 | 2,780 |
| 5 | 8,921 |
| 6 | 17,049 |
| 7 | 10,253 |
| 8 | 577 |

The checker verifies the generic pair rule on every pair from NCT plus I
for n=3,4,5 (169, 841, and 3136 pairs respectively). It independently
computes each replacement's minimal support and tests product equality.
It also verifies the explicit Toffoli-path escape and the Fredkin formula
on every input. These subset checks validate algebra; the all-alphabet
theorem has a separate proof. No asymptotic connectivity is inferred from
finite enumeration. Raw data and script hash: [results.json](results.json).

Three analytic workers reviewed the Coxeter benchmark, universal candidate,
and nonlinear benchmark. Their supplied final arguments were inspected by
the coordinator and transcribed into role reports. Tools were unavailable
to workers; separate halfway files and independently executed runs are not
claimed. Reviews are correlated internal reviews, not external certification.

The named sources are Shende et al., Theorem 12 (generation), and Reading,
Theorem 10-4.1 (Coxeter nonincreasing reduction). Their relevant hypotheses
and conclusions were checked. A search hit arXiv:2607.19059 is withdrawn
and was excluded from the dependency list. No universal bounded-window
connectivity theorem was verified in this bounded investigation.

## Changed-file manifest

All changes are new files in experiments/20261211-connected-reversible-libraries/:

- plan.md
- check.py
- results.json
- proof.md
- claim_ledger.md
- report.md
- roles/coxeter/report.md
- roles/universal/report.md
- roles/nonlinear/report.md

The four preceding untracked experiment directories were preserved. No
manuscript, HANDOFF, map, or skill file changed; no map baseline was refreshed.
