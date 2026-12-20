# A single random rewrite inside a public identity

**Verdict — keep for proof review.** [The ten-page argument](proof.pdf) reduces
general Boolean iO to one quantitative local hiding assumption.
It constructs a path for a particular compiler. Security of the proposed
walk is **unresolved**. The argument does not require the separate
arbitrary-identity-source hypothesis of the
[earlier study](../20261217-140925-compact-bridges/report.md).

## The one assumption to test

Here is a sufficient parameter choice from §2. Use even n at least 26,
κ = n⁴ and all ordinary positive Toffolis on n wires. Words act rightmost
first. The target distribution is the finite-time output of Scr on the
given word, including its whole gate list. No stationary law is assumed.

1. Fix any two public words P,Q with combined length κ−8. The adversary can
   choose them. Their product need not be identity.
2. Draw a public uniform eight-gate identity H. Privately pick a uniform
   start among the five four-gate windows of H and uniformly resample that
   window at its old product. Denote the result by H′. Staying put is allowed.
3. Give the adversary P,Q,H and one full executable word. The two laws for
   this word are Scr(P H Q) and Scr(P H′ Q). Use fresh secret coins, and
   allow arbitrary polynomial auxiliary data independent of these coins and
   the hidden update. The adversary does not see H′ or the selected start.
4. **Conjectured.** For some fixed 0 < α < 1, every nonuniform polynomial-size
   test has advantage at most 2^(−κ^α) for all sufficiently large n, uniformly
   in P,Q. The advantage is the absolute difference of acceptance probabilities.

The concrete Scr appends κ copies of T(1,2→3) and takes (2κ)³ steps. Hold
with probability 1/2. Otherwise choose a uniform nonwrapping window of length
four in the entire word and resample uniformly at its old product, including
the original choice. Enumerating possible blocks and checking the joint
support of at most 24 wires takes polynomial time. For strict polynomial time
the proposed implementation caps each uniform-integer draw at κ² attempts
and holds on exhaustion. The schedule is a test proposal. It was not inferred
from simulation. The general reduction also applies to a different specified
efficient randomizer with exact all-state correctness and the same guarantee.

**Why H is public.** If H is hidden, the two distributions coincide even
for the identity randomizer. With H public a nonuniform distinguisher can
condition its output on any subset of the polynomial-size set of eight-gate
identities. For a fixed output test f measuring acceptance from each start,
choose a threshold of f. Symmetry cancels contributions inside the threshold
set. Every crossing contributes with the same sign. Every legal transition
has probability at least 1/(5d³), where d is the alphabet size. There are at
most d⁷ identities. Thus each particular edge costs at most 5d¹⁰ times the
assumed advantage. This use of advice is explicit.

**How eight slots suffice.** Each eight-gate identity reduces in at most 11
four-gate moves to the fixed buffer G of eight equal gates. Any two such
identities are at distance at most 22. Move G through any context one
position at a time by temporarily making all eight gates equal to the gate
being crossed. For a desired four-gate replacement U → V, use

    U G  →  U U⁻¹ V  →  G V.

Each arrow changes one eight-gate identity. Return G to the end. The
additional cost is O(κ d¹⁰) in advantage per arbitrary four-gate change.
Compile the active word at κ−8 gates and reserve G before applying Scr.

## Why this path addresses the PRP analogy

[Shmueli and Zhandry, July 2025, Definition 38 and §5](https://opencryptology.org/2025/486/versions/20250716T143701Z.pdf#page=54)
keep intermediate permutations and inverses succinct across a long series
of neighboring swaps. Their Theorem 39 assumes subexponentially secure
one-way functions and iO. It is not a dependency here. An n-wire Toffoli
has exactly 2^(n−3) disjoint point swaps, with small threshold circuits for
prefixes. Changing a named point can be detected by running the circuit.
For executable obfuscation we instead keep the permutation fixed and
change the implementation for one Boolean input at a time.

For a Boolean output C(x), use two selectors s,t and reversible work w.
The lifted output toggles h by i s t [w=0] C(x), with i a separate source.
The remaining wires are restored for every assignment. Splitting on an
input bit gives two smaller domains. At a full assignment, transport the
test for that assignment through each reversible evaluator. The resulting
local proof uses just the common output bit. A depth-first traversal stores
only the pending siblings. Balanced commutators make the tests quadratic
in their number of labels. A five-gate identity and equal pairs absorb all
temporary length changes by literal four-gate moves.

At description bound S and k inputs this gives O(S+1) wires before optional
width padding, O((S+1)³) sufficient peak length before optional length
padding, and at most 2^k poly(S+1,κ) steps at the chosen dimensions.
Each physical rewrite is proper-wire for n ≥ 25. This respects Theorem 3.1
of the supplied *Exactly Two Classes of Reversible Identity Circuits*.
There is no claim of connectivity without added wires for arbitrary
uncompiled words. The supplied PDF has SHA-256
`dc8de51c963188e17e5ebc3f5170ac802d60b8cd16efc86e8da9502540c03bd8`.

The obfuscator compiles just one circuit and calls Scr once. The exponential
path appears only in the proof. Increase n polynomially in S and external
security parameter λ until the circuit and workspace fit and κ^α ≥ 2(k+λ).
The bound 2^k poly(S+1,κ) 2^(−κ^α) is then negligible for polynomial S.
Ordinary negligible advantage alone only supports this calculation for a
polynomial number of hybrids. A statistical version with the stronger
rate would force overlap and hence NP = coNP via polynomial histories.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Separate check in this session | Action |
|---|---|---|---|---|---|
| Compiled equivalents have a polynomial peak path | Proved in author argument | Common bounds, dirty extra wires, all ordinary Toffolis, four slots | Theorem 1, §§4–7 | Gate equalities, all-state Boolean example, literal padding paths | Keep for review |
| Random update of a uniform identity suffices | Proved in author argument | Nonuniform tests and public H | Proposition 3 | Exact three-wire matrix and buffer traces | Keep |
| Boolean iO follows | Conditional | Either quantitative single game suffices | Theorem 2 and Proposition 3 | Checked advantage factors and external scale | Keep conditional |
| Very short walks and one-proposal cubic walks hide every edge | Refuted | Short times or one unconditioned proposal at n = κ | §8, first-letter bound | Use a²b⁶ and b⁸ for the random game | Reject those variants |
| Exact conditional cubic walk is secure | Unresolved | Full-description game in §1 or §2 | No security proof | Identical sign, cycles, support, fixed points and characters are automatic. History search has exponential naive cost. Syntax remains visible. | Test separately |
| Uniform identity sampling or unrestricted path theorem for all raw Toffoli words | Unresolved | Outside the compiler image | No such implication used | Earlier frozen words concern different starts | Leave open |

The first open step is exactly the computational inequality in step 4.
A focused falsification target is to vary the intermediate wire of a
four-gate relay in a fixed long context while releasing the full randomized
description. For the random game keep the eight-slot buffer in this test.
The one-proposal failure at n = κ does not by itself address κ = n⁴.
The earlier historical snapshots in AGENTS and GOAL_SPEC predate the
[project map](../../PROJECT_MAP.md) on transposition samplers. No result on
their mixing is used. This is a separate study, pending independent review.

## Reproduction and limits

Run from the repository root at commit
`f6918c46e048339aa330fb67e978da69df5bcb6e`. Python 3.14.4, standard
library only, deterministic checks, seed null. No sampler trajectories,
burn-in, thinning or changes to the transposition sampler. The first
[raw record](results.jsonl) gives the source hashes. A second execution
produced byte-identical output. Build the note twice with pdfTeX
1.40.28 from TeX Live 2025.

```sh
python3 -B experiments/20261218-110716-four-gate-hybrids/check.py > experiments/20261218-110716-four-gate-hybrids/results.jsonl
cd experiments/20261218-110716-four-gate-hybrids
mkdir -p /tmp/rev-srh-pdf-1218
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=/tmp/rev-srh-pdf-1218 proof.tex
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=/tmp/rev-srh-pdf-1218 proof.tex
```

All 20 records including metadata passed. The graph of relay witnesses for
five-gate identities has diameters 3, 4 and 4 for n = 5,6,7. The checks
include 4,500 ordered pairs of relay witnesses on five and six wires and
120 full contraction traces with 4,202 literal edits in each direction.
The monomial tests cover 3,279 lists of lengths 1 to 7, and all 144
transport instances on the chosen five base wires, including selector
controls. The guarded AND example compares 24 macro states on all 16,384
assignments. The unguarded programs disagree, and an incorrect output
changes 128 states. The free-word check confirms the orientation used in
the rotation calculation. It does not certify the full induction.

The exact three-wire block census gives 675 identities, 22,845 directed
entries including self-loops, and 11,116 threshold crossings for the
chosen test. All normalization paths have length at most 11.
The 676 buffer traces cover all three-wire four-gate equalities and a
six-wire example. Small n is used to check finite algebra only. The code
does not generate the full local derivation between arbitrary compiled
circuits. No security conclusion is drawn from these checks.

[File inventory and previous checkout state](changed-files.md)
