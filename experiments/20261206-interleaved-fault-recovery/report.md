# Public-program interleaved-fault recovery: current finding

Date: 2026-12-06. **Verdict: keep as a precise, unvalidated growing-budget
assumption. Constant budgets and commuting-coordinate programs are easy.**
No proof or substantial positive evidence of cryptographic hardness is supplied.

## Formal assumption

Fix the security parameter n, a public source family B_n with efficiently
verifiable source witnesses, and a distribution of complete public programs
R=(Phi_1,...,Phi_T). Each instruction is an efficiently invertible local
same-product rewrite, defined even on faulty circuits. Sample B from the
specified source distribution, then t distinct space-time slots uniformly
strictly between instructions, with independent uniform replacement gates.
Marked replacements may be no-ops. Reveal the full R, final literal word Y,
source-family description and budget t; hide B and the fault records.

The conjecture is that for every PPT algorithm A,

    Pr[ A(R,Y,desc(B_n),t) returns (B',E') with
        B' in B_n, E' admissible, |E'|<=t,
        Exec(R,B',E')=Y ] = negligible(n).

Any valid explanation wins. The program must be the published R, and the final
gate list must equal Y literally. Neither recovery of the original history nor
mere semantic equivalence is required. The probability is over the frozen
generator and adversary randomness. The target is this sampler-defined law.

Our concrete candidate uses positive NCT gates, a uniform source
B=C reverse(C), m=2n^2, T=m^2 and t=floor(m/16), with the existing half-holding
public cyclic-rank window program of lengths {2,3,4,5}. Products act rightmost
first. [proof.md](proof.md) supplies the exact offset law, verifier, boundaries
and proofs. This is a new sparse-fault search assumption, not a consequence
of local-walk mixing or an established LPN reduction.

## What we established

1. **Proved:** zero faults are solved by inverse execution. A fixed number t
   of faults is solved by enumerating slots and old symbols in time at most
   poly(n,m,T)(t+1)(((T-1)m)d)^t. Thus “bounded” cannot mean a constant in this
   invertible, recognizable-source model. A growing t only escapes this attack.
2. **Proved:** when legal rewrites only permute commuting gates, inverse
   permutation and mirror-pair repair recover any valid explanation for every
   growing budget. Injecting faults during the walk is not sufficient by itself.
3. **Proved identity and exact counterexamples:** conjugating an internal fault
   through the remaining program need not leave it local. One internal fault
   can reach words outside the one-terminal-edit neighborhood of the entire
   clean code. The earlier terminal-noise model cannot simply be substituted.
4. **Proved:** for L=(T-1)m, the uniform fraction of endpoints with a witness is
   at most d^(-m/2) sum_{j<=t} binom(L,j)(d-1)^j. For the frozen growing schedule
   it is negligible. This makes a decision-to-search implication possible if
   a stronger joint-law hiding assumption were justified; scarcity is not
   computational hardness.
5. **Conditional theorem:** this average-case any-witness assumption implies
   one-way functions through the generator's random-tape map. Its security
   premise remains unresolved.

## Experiments and their limits

| Test | Result | Interpretation |
|---|---|---|
| Complete n=2,m=4,T=32 spaces, three programs | 768 endpoint certificates; maximum minimum fault count 2 | Exact small-state recovery, not a cryptographic regime |
| One internal fault versus one terminal edit | 72,65,72 endpoints outside the terminal radius-one code neighborhood | Exact separation of the two error models |
| Direct enumeration cross-check | 7936 one-marked-fault histories per program; all radius-one sets agree with DP | Checks the DP fault-time/boundary convention |
| Separate meet-in-the-middle cost check | Nine targets agree with forward DP | Confirms minima at both zero/nonzero costs |
| Complete <=1 semantic decoder | All 768 tiny endpoints classified correctly; two new n=4/5 one-fault inputs recovered | Checks both success and absence of a <=1 witness |
| Pre-existing one-fault certificates | Four recovered witnesses replayed read-only | Prior boundary results retained, not counted as new samples |
| Actual candidate n=4,t=2 and n=5,t=3 | Zero/one-fault decoder recovered 0/9 | Limited attack outside its guaranteed scope; **no hardness evidence** |
| Commuting benchmark with 16 planted faults | All three recovered, using 12,11,13 faults | Any valid history suffices; original recovery unnecessary |
| Linear specialization | 3376 exact syndrome/replay checks | Verifies algebra, not a reduction from random-code hardness |
| Volume bounds | Exact fraction inequalities pass for n=4,5,6,10,20 | Checks the bound; no security inference |

The two new one-fault instances produce 18/32 and 45/50 incorrect symbols
after naive inverse execution, yet both are efficiently recovered by the
complete one-fault search. This directly illustrates why error diffusion alone
is weak evidence. Sign, cycle counts, fixed and moved points, two low-dimensional
characters, literal wire support, multiplicities and inverse syntax are saved.
None of these statistics is misreported as an any-witness solver.

The finite backend uses full 2^n permutation tables. The asymptotic efficiency
argument instead uses fixed-window active-wire verification. No sampler logic
was changed, and the S3/S4 transposition-bath smoke tests would test a different
model. No large-budget solver was implemented; nine failures of a <=1 solver
are explicitly not evidence for the conjecture. The identity-source property
does not imply an identity endpoint after faults.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Interleaved NCT faults | Specified joint (R,Y) law | Clean source/program yes; faulty endpoint not required | Not applicable to this gate-description search problem | Full tiny spaces, literal replay, independent scalar evaluation | Keep unresolved |
| Commuting coordinate program | Same any-witness task in a separate easy family | Clean identity yes | Not applicable | Three recovered histories plus proof | Reject hardness |

## Reproducibility and repository disposition

Commands (standard library only, Python version and commit in results.jsonl):

```sh
python3 -B experiments/20261206-interleaved-fault-recovery/check.py
python3 -B experiments/20261206-interleaved-fault-recovery/audit.py
git diff --check
git status --short --untracked-files=all
```

All computational assertions passed. The audit separately replayed 770 new
recovery certificates and four pre-existing ones. New results and the rejection
of easy variants are recorded in [claim-ledger.md](claim-ledger.md). This is an
author audit, not independent human or formal certification.

Only these eight new files were created in this directory:

- plan.md
- proof.md
- check.py
- results.jsonl
- audit.py
- audit-results.json
- claim-ledger.md
- report.md

The six files already untracked under `../20261206-noisy-history-assumptions/`
were preserved byte-for-byte: plan.md, proof.md, check.py, audit.py, results.jsonl,
and roles/theory/plan.md. No manuscript, HANDOFF, skill or existing map record
was edited. The earlier note already formalized A6 and the fixed-t/OWF facts;
this audit extends and tests it, without claiming those facts are new.

At entry, map validation (85 records/467 pinned sources), deterministic views
and 25 map tests passed. Freshness already failed on those six pre-existing
untracked files. This new experiment is also not yet indexed; no discovery
baseline or source fingerprint has been silently accepted. A future map
integration must retain the growing-budget claim as unresolved and review the
prior note separately, including its unrelated trajectory-observation material.

Most valuable next review: audit the any-witness relation and attack the full
growing fault budget. Run classification: obstruction-progress; mixing-project
decision: no-decision. No commit, push or follow-on campaign was performed.
