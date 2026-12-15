# Compact heat-bath component counts

Date: 2026-12-13. Verdict: **promote the scoped obstruction; revise the local
chain for any global worst-case sampler target**. These are internally
audited proofs with exact finite checks, not independent human certification.

For every fixed maximum window size b>=2, ordinary Toffoli and NCT identity
circuits have exp(Theta_b(n log n)) communicating components at explicit
linear lengths m=Theta_b(n). Let d=b+1, r_d be the controlled-cycle order,
L_d=d r_d and q=floor(n/(d+1)). At m=qL_d the lower bound is (qd)!.
The matching order in the exponent follows from the elementary total-word
upper bound. Every constructed component consists exactly of interleavings
of disjoint controlled-cycle modules. With pair moves its size is
m!/(L_d!)^q. This is not an exact formula for the total component count.

For windows through five, r_6=21 and L_6=126. Thus n>=7q and m=126q give
at least (6q)! components. At n=7,m=126, at least 720 words are individually
frozen. A separate construction provides exp(Omega(log²n)) isolated states
at lengths O(n log²n). All these statements remain valid with an idle
symbol adjoined to the elementary alphabet.

Allowing every gate on at most a fixed a>=3 wires still leaves at least
binom(n,(a-1)(b+1))+1 components at multiples of a fixed template length.
These multiples include linear-length families. The invariant is the
ordered support sequence of fully dependent gates; their components have
2^(m-1) words. For a=3 this recovers the earlier result without invoking
Spin. The full two-wire alphabet is not settled by this argument.

If every permutation of all n bits is a primitive gate, pair moves connect
the identity fiber in one component: (a,b)->(I,ab). Generic such gates have
exponentially large descriptions. For other specified compact libraries of
all-wire gates, a general component classification remains unresolved.

Full conventions, proofs, exceptions, and the first unresolved classification
step are in [proof.md](proof.md); status reconciliation is in
[claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| NCT/Toffoli fixed-b bath | Global uniform length-m identities | Yes | Not the relevant classification; many closed module components | Full disjoint-path fibers, all 720 witnesses | reject global irreducibility |
| Full fixed-arity a>=3 bath | Same target in its alphabet | Yes | Ordered-support components persist | A3 complete component and arity 3..6 dependency checks | reject global irreducibility |
| Bath on a constructed component | Uniform in that component | Yes | Restricted target | Exact shuffle/gauge description | keep classification; no general mixing claim |
| Full-group alphabet pair bath | Uniform group-valued identity words | Yes | One component | All 216 S3 length-four identity words normalize | keep as noncompact comparison |

## Verification

Command: `python3 -B experiments/20261213-compact-components-audit/check.py`.
Python 3.14.4, standard library, deterministic, seed null. All assertions
passed in the final run. [results.json](results.json) contains raw results,
precise parameters, versions and source hashes.

- Recomputed cycle orders for 2..12 data wires and selected complete
  single-path NCT fibers, including CNOT length-five fibers.
- Counted complete ambient NCT fibers for two disjoint paths on six, seven,
  and eight wires. Their sizes were exactly 2, 3, and 6, the predicted
  numbers of order-preserving interleavings.
- Evaluated all 720 seven-wire cycle relabelings; every order was 21 and
  every identity word had length 126. Controlled length-five uniqueness
  is analytic; it was not exhaustively enumerated in this run.
- Recomputed all eight relevant five-wire A3 pair fibers and the complete
  2048-state length-12 component. Every state is identity, retains its
  supports, and excludes the all-idle word.
- Checked fixed-arity path dependency sets for arities 3..6 and the
  full-group pair normalization on every S3 length-four identity word.

No production sampler changed, so the transposition S3/S4 sampler-validation
suite was not applicable. The S3 check here uses the entire group alphabet,
not the transposition alphabet; no conflation is intended.

## Review and limitations

The three workers had no filesystem/execution tools. They reviewed supplied
proof excerpts; the coordinator inspected the actual source artifacts and
ran the checks. The new module proof received a second analytic review.
The initial A3 closure objection and arity-two failure are retained in the
role reports and ledger. This is correlated internal review.

All lower bounds are at specified length families. They do not prove
disconnectedness at every m, classify all components, or rule out direct
sampling. Inserting extra idle slots is not covered by the rigidity proof.
Functional compilation between alphabets alone does not transfer their
literal-word uniform laws or equal-length transition graphs.

## Changed files

All new files are under this experiment directory and are individually
listed in [changed_files.txt](changed_files.txt). The nine untracked
experiment directories present before this task are also listed there and
were preserved. No tracked file changed. These results have not been
integrated into the project map; no baseline or proof hash was refreshed.
