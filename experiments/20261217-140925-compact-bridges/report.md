# Compact identity words at one truth-table length

17 December 2026 · [Proof and conventions](proof.pdf) · [LaTeX](proof.tex) · [Sampler](sampler.py) · [Checks](check.py) · [Exact records](results.jsonl)

**Verdict — keep** the one-turn constructions and the restricted literal Toffoli sampler. **Reject** worst-start mixing by short contiguous replacements for the full Toffoli and NCT alphabets, even at exactly `m = 2^n` and within positive spin. Direct polynomial sampling for all ordinary placements at this length is **unresolved**. The two computational tests below are **conjectured**, with no security claim.

These are single-session author proofs with finite checks. No independent proof certification or priority claim. All targets are uniform ordered lists of distinct-alphabet symbols, with repetitions allowed and rightmost-first evaluation on every input. An instruction counts once even when lowered to many elementary gates. No initialized workspace.

## The exact draws

For a degree N = 2^n, n at least 4, let P increment an n-bit integer modulo N. Choose as the alphabet all 12 gates hP where h is an odd permutation of labels 0,1,2,3. They are even on N labels and generate the alternating group. Pick a fair bit, then independently choose a permutation a_i of 0,1,2 with the prescribed alternating parity, starting with that bit. Emit

    g_i = a_i^{-1} P a_{i+1},   a_N = a_0.

Telescoping gives identity. The key step of Theorem 1 is the converse. Complementary intervals of a closed circuit force a unique permutation at each cut. Hence these are **all** the identity words, with no counting bias. There are exactly 2 times 3^N. The starting parity is a cut variable. It should not be identified with the canonical spin of some NCT implementation.

With all 24 permutations h, the parity constraint disappears and the group is S_N. A second version rotates the n wires by one and applies an arbitrary three-bit gate on positions 0,1,2. At length n for n at least 9 it gives 24^n identity words over a generating set for A_N. The respective one-turn lengths matter. Uniform sampling at those lengths does not imply a polynomial test for general compact NCT equivalence.

In the last two models, a half-lazy uniformly chosen cyclic adjacent pair resampling mixes to TV error epsilon in O(m log(m/epsilon)) steps from every start. The 12-letter version adds a one-place left rotation with probability 1/4 and gives pair steps probability 1/4. The rotation can change every displayed position. The reference Python list uses linear work to rotate. A circular offset suffices in an indexed implementation. Omitting the seam would fix a boundary variable. See proof §2 for the exact fibers, bounds and compilation.

For literal Toffoli gates the two-target model allows target 1 or 2, shared control 0 and any other distinct second control. It has 2n−4 possible gates. A six-valued linear map and a four-bin histogram suffice for completion counts at all lengths. The method is polynomial in n and m with a substantial table. It cannot change a read-only wire.

## Sampler audit

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| 12-letter draw and pair plus rotation | Uniform length N | Yes | Different alphabet, crosses both parity classes | Half-word census through N=16 and all pair fibers at N=16 | keep |
| 24-letter draw and wire version | Uniform lengths N and n respectively | Yes | Different alphabets, cyclic pairs connect | All literal pair products at N=16, all 576 wire gauge pairs | keep |
| Two-target Toffoli | Full restricted identity law at any feasible m | Yes | Different alphabet, direct | Full truth-table DP at n=4,5,6 | keep |
| Distinct products of two swaps | Uniform paired-letter identity words | Yes | Uses global transposition source, all literal outputs covered | Source and target census at (3,4), (4,4), (4,6) in source units | keep conditional cost |
| Full Toffoli or NCT heat bath | Uniform fixed-length identities | Yes | Different alphabet, isolated words within positive spin | Cycle powers, detour junctions, exact lengths | reject worst-start guarantee |

**Direct connection to the transposition paper.** The [December 11 proof](../20261211-component-escape/proof.md) establishes pair connectivity over distinct products of two swaps, and notes that projection weights the words unequally. The new correction keeps each projected letter with probability two divided by its number of decompositions, restarting on any rejection. The acceptance probability is at least inverse polynomial when m=N is even. Proof §4 gives the high-moment estimate using the standard tableau eigenvalues in [Pelecanos, Spilecki and Wright, §2.4.3, Theorem 2.36](https://people.eecs.berkeley.edu/~jswright/papers/debiased-keyl.pdf). Its expected bit bound uses the [Section 36 source sampler](../20261216-224903-all-length/report.md), whose author proof awaits independent review. This auxiliary alphabet has exponentially many choices in n. The 12-letter and two-target results are independent of Section 36.

## What spin and the frozen examples imply

The supplied *Exactly Two Classes of Reversible Identity Circuits*, revised November 14, 2026, has SHA-256 `dc8de51c963188e17e5ebc3f5170ac802d60b8cd16efc86e8da9502540c03bd8`. Lemma 2.1, Theorem 3.1, Theorem 4.1 and §§10–12 distinguish proper-wire invariance, unrestricted-length classification, peak size, and computation of the sign. We use the local sections and double-transposition square. No classification of fixed-length components is assumed. The polynomial peak bound at logarithmic width alone gives no time or flow estimate.

The [earlier cycle obstruction](../20261210-toffoli-local-moves/proof.md) applied at multiples of a cycle length. The [positive-sector follow-up](../20261211-toffoli-spin-sectors/proof.md) used squaring. Here one extra vertex allows a detour and three forward identity blocks with lengths covering **every** integer m above an explicit O(n^6) bound. All short windows, even at the joins, are rigid paths. With d the largest power of two at most n−3, widths below d fail. For example n=18, m=262144, d=8 admits a frozen positive-spin word assembled from 456 blocks of length 504 and 16 of length 2020. All the displayed frozen words omit a wire, so each can be deleted in a single unrestricted proper-wire move.

**Proved typical behavior.** With high probability at m=N a uniform full Toffoli or NCT identity has order at least N/n^3 disjoint doubled gates. Each can slide by width-three moves. The proof in §7.1 applies a trace bound to the probability generating function of the number of such pairs. Inserting a uniform square at an aligned random slot into a uniform (N−2)-word gives vanishing TV error for one extension. This leaves the shorter draw and accumulation of error unresolved. A useful next task is to bound the congestion of simulations that borrow these pairs while tracking their original positions.

## Computational iO

An always-correct sampler covering every identity by a polynomial certificate of its execution would put the general identity language in NP. Polynomial statistical overlap via efficiently checked local paths has the same consequence. The compact barrier needs its coverage and certificate hypotheses. At m=N the whole truth table is polynomial in m.

The all-state [Boolean compiler](../../papers/transposition_identity_samplers/sections/cryptographic_hiding.tex) with a spectator wire fixes a common lift for equivalent inputs. For two padded implementations A and D, first conjecture computational hiding of A^{-1}D versus A^{-1}A after an inner random walk when they are identities. Separately conjecture that a longer padded walk hides one certified local replacement at any product. Proof §6 specifies the scales, full-description game, padding, auxiliary data and polynomial hybrid. The first premise carries the hard equivalence promise. The second can be tested using freely generated legal edges. Neither follows from uniform transposition sampling. The reduction avoids the split premise attacked in [Zhandry, 2026/3120](https://opencryptology.org/2026/3120). The game and schedule are proposals, with no computational experiment or secure regime asserted.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Separate check in this session | Action |
|---|---|---|---|---|---|
| One-turn bijection and rapid walks | proved | Stated alphabet, cyclic seam and lengths | §2 | Direct endpoint counts and complete pair fibers for labels, literal wire evaluation | keep |
| Exact two-target sampler | proved | Restricted placements | §3 | Independent DP on permutations | keep |
| Exact correction and polynomial overhead | proved | Uniform transposition input, m=N even for overhead | §4 | Exhaustive corrected preimages | keep |
| End-to-end paired algorithm | conditional | Section 36 source cost and law | §4 | Small source totals, sample evaluation | await review |
| All-window mixing through d−1 at m=N | refuted | Worst start, n sufficiently large | Theorem 3 | Binary matrices and short complete NCT fibers | reject |
| Typical supply and one-step extension | proved | Uniform full target, as stated | §§5,7 | Exact insertion masses on three tiny fibers | keep |
| General full Toffoli direct sampling | unresolved | m=N in polynomial output time | §§5,7 | Frozen counterexamples concern local moves only | open |
| General iO implication | conditional | Both computational tests | Proposition 4 | Algebraic proof only | test assumptions separately |

The historical AGENTS and GOAL_SPEC snapshots predate later scoped transposition fast and slow results. The [project map](../../PROJECT_MAP.md) and source sections were used for current status. The new study is separate from ongoing manuscript edits. No catalogue acceptance, inventory refresh, HANDOFF change or independent referee verdict is implied.

## Reproduction and limitations

Run from the repository root with Python 3.14.4, standard library only. Starting commit `f6918c46e048339aa330fb67e978da69df5bcb6e`. Seeds 71, 991 and 1543 are deterministic test inputs. Omit the seed for fresh draws.

```sh
cd experiments/20261217-140925-compact-bridges
python3 -B sampler.py alternating 4 --lower --seed 71
python3 -B sampler.py symmetric 4 --seed 71
python3 -B sampler.py wires 9 --seed 71
python3 -B sampler.py two-target 5 --seed 71
python3 -B sampler.py pairs 3 --seed 71
```

The first two word formats are image lists of h, with the increment implicit. The wire version lists eight images with the rotation implicit. For two-target and lowered NCT gates the target is first and wire zero is the low bit. Paired gates list only moved label-image pairs. All lists use rightmost-first evaluation. The optional paired sampler imports the existing Section 36 code. The other generators have no project dependencies.

```sh
python3 -B experiments/20261217-140925-compact-bridges/check.py > experiments/20261217-140925-compact-bridges/results.jsonl
```

All 40 records passed, including metadata. The independent census gives 86,093,442 alternating words at N=16. Counts at N=4,6 refute dropping the size hypothesis. N=8 agrees but is outside the stated bound. An initial affine-chart gate-order error in the lowering routine was corrected before the final run. All 12 gates then passed all-input checks for each width 4 through 8. The cyclic tests use 100 attempted updates per sample to check functionality, with no burn-in, thinning or mixing inference. The two-target census includes lengths 0 through 10 and N. At the three transposition source cases the totals are 27, 120 and 3936, with 4, 13 and 17 weighted support profiles. The code checks per-slot frequencies, multiplicities, prefix and window types, adjacent repeats and corrected masses. Exact rejection acceptance is 4/9, 2/5 and 12/41. Literal square insertion has nonzero bias at tiny sizes. The full n=3 Toffoli m=8 TV error is 42/155. All reproducibility hashes are in the first record. Build proof.tex twice with pdflatex. The [file inventory](changed-files.md) separates this study from other work in the checkout.
