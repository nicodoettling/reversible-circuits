# Escaping component obstructions without adding circuit slots

Date: 2026-12-11. Verdict: **proof-progress; revise-local-chain**.

Three proved results answer different versions of the user's question:

- The alphabet B_N=T_N T_N (I, all basis-state three-cycles, and all double
  transpositions) generates A_N and has a connected two-gate heat-bath graph
  at every fixed circuit length m. The proof lifts paths to 2m transpositions
  and projects them back. A B_N gate has O(n)-bit description and an O(n^2)
  NCT implementation using the earlier construction, but is global on wires.
  This preserves m macro gates, not a literal m-Toffoli target.
- For any finite alphabet with an idle and Cayley diameter D, windows of
  size D+1 connect every fixed-length product fiber. The sweep creates an
  idle within each window, without adding positions. Kassabov expansion
  gives D=O(N log N). This is an existence/connectivity result, not an
  efficient block-sampling or bridge-mixing theorem.
- Bounded-cardinality Kassabov alphabets do not fix constant windows even
  for almost-all coverage throughout polynomial-N lengths. With symmetric
  generators and I, at m=ceil(N^4) the largest component has uniform mass
  tending to zero, for every fixed b. Indeed any fixed number of components
  has vanishing mass. Matching finite short-relation tables yield hidden
  finite-group labels; a diameter bound balances them. The m=Theta(N) and
  growing-window regimes remain unresolved.

The previously explicit A3 rigid components have exponentially small total
mass, even within positive Spin. This leaves a giant-component question
within a Spin sector open; counting the earlier components alone does not
answer it. The Kassabov obstruction uses a separate bounded-alphabet argument.

Full statements and proofs: [proof.md](proof.md).
Claim statuses and dependencies: [claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses former components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Full A3 fixed-b bath | Uniform fixed-length A3 bridge | Yes | Prior support/Spin obstructions remain | Prior full-fiber checks; new count bound only | Sector giant unresolved |
| Kassabov fixed-b bath | Uniform literal expander-alphabet bridge | Yes | Hidden short-table labels remain | Analytic theorem; cyclic toy checks invariant mechanism | Reject uniform giant/constant-component promise at all polynomial-N lengths |
| Diameter-plus-one bath | Uniform fixed-length bridge over any I-containing alphabet | Yes | Connects every component | All endpoint cyclic sweep checks and threshold counterexample | Keep growing-window theorem |
| B_N pair bath | Uniform fixed-length distinct-B_N bridge | Yes | Full connectivity, not a Hurwitz-only orbit sampler | Complete small graphs, including B5,m4 | Keep positive global-gate model |

## Verification

Commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Python 3.12.3, standard library only. Exact deterministic enumeration; no
random seeds, burn-in, or sampled trajectories. Command:

```sh
python3 -B experiments/20261211-component-escape/check.py
```

All assertions passed. [results.json](results.json) records the script hash,
parameters, and machine-readable outputs.

- Original transposition pair checks: S3,m4 has 27 identity words; S4,m4
  has 120; S4,m6 has 3936. Each full graph is connected. Empty, odd-length,
  and N=2 boundaries were also checked.
- B4,m4 has 1728 states; B5,m4 has 28416; B6,m3 has 2996. Each full
  two-gate graph is connected, as are all other listed boundary cases.
- C5 with {0,+1,-1} at m=10 has five components for b=2 and one for b=3.
  Its length-two equality table matches C7's, verifying the auxiliary-label
  mechanism on complete finite tables.
- C7,m7 has three components for b=3 and one for b=4. This tests the sharp
  general D+1 example.
- The diameter sweep was checked on all 3280 words of lengths 0 through 7
  for each of C5 and C7, including every endpoint and intermediate move.
- B5 gate lift multiplicities are ten for I, three for each of its twenty
  three-cycles, and two for each of its fifteen double transpositions.
  Thus path projection does not preserve the uniform word law.

Three roles wrote checkpoints and reports. The coordinator inspected all
reports, reconstructed the principal proofs, verified Kassabov's exact
source statements, and ran the checks. The roles did not claim independent
numerical runs. This is correlated internal audit, not external certification.

The new results are recorded as standalone experiment evidence. Existing
source files and manuscript were preserved; no HANDOFF, map, skill, or
catalogue baseline was edited. Map integration remains pending under the
normal evidence-review protocol. Historical unresolved classifications are
not used as premises of the new self-contained connectivity proof.

## Changed-file manifest

All thirteen files are new under experiments/20261211-component-escape/:

- plan.md
- check.py
- results.json
- proof.md
- claim_ledger.md
- report.md
- roles/diameter/checkpoint.md
- roles/diameter/report.md
- roles/kassabov/plan.md
- roles/kassabov/checkpoint.md
- roles/kassabov/report.md
- roles/mass/checkpoint.md
- roles/mass/report.md

The seven pre-existing untracked experiment directories were preserved.
No tracked file changed; no commit or push was performed.
