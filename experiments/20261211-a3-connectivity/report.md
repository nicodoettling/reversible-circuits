# Full connectivity is refuted by a canonical Spin invariant

Date: 2026-12-11. **Verdict: obstruction-progress; revise-local-chain target
to a separately stated Spin-sector question.** The proof is internally
audited and supported by exact finite checks; independent human or formal
certification remains absent.

For A_3(n), all distinct reversible gates on at most three wires with one
idle symbol, the user's full connectivity conjecture is false. For b>=2
and n>6b, the exact fixed-length contiguous b-window heat bath preserves a
canonical sign sigma in {+1,-1}. Both signs occur at a common length

    m_0(n)=2F(n-3)<=9(n-3)^2/4,

and at every larger length by padding with I. Consequently the graph is
disconnected throughout that range, including m=N or larger polynomial-in-N
lengths. The conclusion is at least two components, not exactly two.

The new technical step is compatibility of gate lifts. The Spin cover
splits uniquely over each proper-wire alternating subgroup, using the even
number of spectator copies. Defining a three-wire gate's lift through a
four-wire superset and comparing through five-wire unions makes that lift
independent of choices for n>=6. Every proper-wire identity relation then
lifts to +1. An old and replacement b-gate block together use at most 6b
wires, proving invariance for every heat-bath edge when n>6b.

The negative witness uses an explicit borrowed-wire recursion to implement
a double transposition in O(n^2) ordinary Toffolis. Its square is an
identity circuit with negative lift, while the same-length all-idle circuit
has positive lift. No initialized auxiliary wire or literature synthesis
bound is needed. The strongest checked concrete instance is n=13,b=2,
m=224: all 8192 inputs of the 112-gate square root were verified.

The earlier no-isolated-states theorem remains valid. The prior universal
idle-creation lemma is refuted: a shortest negative identity word cannot
contain, or reach, an idle. The earlier factorial freezing proof for NCT
does not automatically apply to this larger alphabet. Neither within-sector
connectivity nor an upper bound on the number of components is established.

Full statements and proofs: [proof.md](proof.md).
Claim statuses: [claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Exact b-window A_3(n) heat bath | Global uniform fixed-length identity words | Yes | Not the relevant classification; canonical Spin is invariant at n>6b | Explicit opposite-spin endpoints; recursion and Clifford checks | reject global irreducibility |
| Same bath restricted to one Spin fiber | Uniform within that fiber | Yes | Component classification unresolved | No within-sector enumeration or gap estimate | unresolved |

## Verification

Commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Python 3.12.3, standard library only. Exact deterministic calculations;
random seed, burn-in and trajectory length are not applicable. Command:

```sh
python3 -B experiments/20261211-a3-connectivity/check.py
```

All assertions passed. Raw output and script hash: [results.json](results.json).

- Borrowed-wire synthesis checked on every input for n=4,...,13 and n=16,
  including preservation of the borrowed bit, exactly two transposed pairs,
  and identity after squaring. Small n=4,5 are synthesis checks only; the
  canonical-lift theorem assumes n>=6 and the move theorem assumes n>6b.
- Balanced recurrence and its closed form/bound checked for q=1,...,10000.
- In an exact rational Clifford algebra, all 144 products in a repeated A4
  section and 96 projection identities checked; three nested-section
  comparisons passed.
- Double-transposition lift square -1 and four-transposition lift square +1
  checked exactly, retaining the earlier small-n caveat.
- Three choices of four-wire superset give the same Toffoli lift at n=6;
  that lift squares to +1.

These are checks of constructions and algebra. The asymptotic result comes
from the proof, not finite graph enumeration. No full graph, large-word
Spin multiplication, or within-sector mixing experiment was run.

Three analytic workers reviewed the construction and obstruction. Tools
were unavailable to them, so the coordinator transcribed their final
reports into the role directories; no independent worker numerical runs
or halfway checkpoint files are claimed. The coordinator reconstructed
the proofs and executed the exact checks. The initial O(N) witness was
replaced by the independently audited balanced O(n^2) witness.

The standard Spin facts were checked in Varadarajan, section 5.3 (Theorems
5.3.4, 5.3.7 and Proposition 5.3.5). Perfectness was checked in Chambert-Loir,
Proposition 2.2, although the proof needs only the elementary absence of
characters A_d->{+1,-1}, supplied in proof.md. No source was used as a
black-box circuit-connectivity theorem.

## Changed-file manifest

All nine files are new under experiments/20261211-a3-connectivity/:

- plan.md
- check.py
- results.json
- proof.md
- claim_ledger.md
- report.md
- roles/obstruction/report.md
- roles/constructive/report.md
- roles/dense/report.md

The five pre-existing untracked experiment directories were preserved.
No tracked file, manuscript, HANDOFF, map, or skill file changed. This new
evidence awaits separate project-map integration; no baseline or source
fingerprint was refreshed to hide a pending update.
