# Boolean obfuscation with every Toffoli gate exposed

**Verdict — keep the conditional reduction for review. Reject short masks, even for arbitrarily long individual scrambles. Full-scale security remains unresolved.**

[Proof and construction](proof.pdf) · [LaTeX](proof.tex) · [Order of tests](plan.md) · [All files](changed-files.md)

The output is the ordered list of ordinary positive Toffolis including every
padding gate. The observer knows both input circuits, the layout and the
boundaries, and can compute on the strings arbitrarily in polynomial time.
Products act rightmost first on every assignment. There is no noise.

## Two precise questions that suffice

Let d be the size of the Toffoli alphabet. At each attempt hold with
probability 1/2. Otherwise choose a uniform nonwrapping window of four
and redraw it uniformly at its old product, including self. Use no thinning
or burn-in. Let K denote this kernel and Rᵢ the nonlazy redraw at position i.

Take even n ≥ 26, L = n⁴, r = L+1, M = 2L+5, t = r³ and T = M³.
Both tests start from a word of independent uniform letters. Each releases
one complete executable output. All other coins remain private.

- **A.** At length r compare the old first letter paired with the output
  after t attempts to an independent letter paired with that output.
- **B.** At length M reveal the entire old word X and a random window i.
  Compare outputs after T attempts from X or from Rᵢ(X).

The sample in B computes precisely the same permutation in both worlds.
A includes the question of hiding the permuted key itself. Neither test
involves a chosen circuit pair. The common iid distribution is stationary,
even though an actual walk stays in a product fiber.

The compiler draws independent iid length-L masks at the internal cuts.
Add two equal guard gates at each end. For each slot, independently
scramble the left mask inverse, the letter with four padding gates,
and the right mask. Concatenate the outputs. The two exterior masks are
identities. The algorithm runs on a single input. See pages 1–5 for the
precise string operations and the same-mask correlation argument.

If the test gaps are bounded by α and β against polynomial-size nonuniform
adversaries, the gap for every selected four-gate edit is at most

    5 d α + d⁵ (M−3) (15 + 20 t/(L−2)) β.

The middle letter can be moved five times using A. During the proof the
same intermediate word occurs twice, once in reverse. Conditional resampling
and reversal at stationarity simulate this exact dependence. B pays for
these simulations and fifteen local edits. No independent-key heuristic
is used. The result is a different proposal from split circuit pseudorandomness,
whose failure is documented by [Zhandry](https://opencryptology.org/2026/3120).
That result gives no certification of A or B.

The [compiled Boolean path theorem](../20261218-110716-four-gate-hybrids/proof.pdf)
is an author argument pending independent review. It costs another 2^k
times a polynomial for k inputs. If both tests have gaps at most 2^(−n^γ)
for some γ in (0,1), polynomially increasing n absorbs this loss. The
unconditional upper bound on B is √(2M log(d)/(T+1)) from information
dissipation. It can reach any fixed inverse polynomial by increasing T
polynomially. That upper bound does not suffice for the exponential path.

## Actual Boolean releases and attack

The two [first](world0.txt) and [second](world1.txt) releases use 26 wires
and L=22. Each line contains two zero-based control indices then the
target index. Read lines in reverse to evaluate. Use x on wires 0–2,
work wires 3–4 initially zero, and wires 5,6,7 set to one. Initialize
all other wires to zero and read wire 9. Both return the conjunction
of the three input bits. Each has 3,038 gates. These seeded examples
are intentionally small and insecure.

The original 58-letter Boolean lifts differ first at a gate g versus h,
corresponding to the two associations of three-input AND. At the end
of the affected factor, the masks telescope. Cutting after gate 1,323
and cancelling the public prefix recovers S versus ghS, with S a random
mask. A single evaluation at a random member of a known two-point
pair gives the following gaps, computed via integer state counts.

| Mask length | Exact prefix gap, rounded |
|---:|---:|
| 12 | 0.927865 |
| 22 | 0.872821 |
| 128 | 0.485831 |
| 512 | 0.106456 |

This is a full-exposure adversary because the input-output behavior of the
complete obfuscation gives no such cut. Page 9 proves a lower bound that
excludes L=O(n² log n) for negligible security whatever T. It does not
exclude L=n⁴ at the required smaller exponents. A separate gate-presence
test on one 49-letter factor hit 509 versus 4 times in 512 samples per
world, a 0.98633 gap. This estimate uses fresh seeds. [Boolean trials](boolean.jsonl)
· [Two full release checks](boolean_checks.jsonl) · [Prefix computations](prefix.jsonl).

The [matched test](matched_checks.jsonl) used a paired construction
specific to those two circuits. It makes the joint law of every complete
factor function identical, by inserting uniform powers of their prefix
differences in the masks. For the one measured factor the two functions
agree sample by sample. Presence gaps fell to 0 and 0.00195 with a
simultaneous 95% half-width of 0.13084. This is inconclusive. The
diagnostic needs the circuit pair and cannot serve as a one-input compiler.

## Modifications and their limits

- **Exactly hide small sets of factors.** Encode each gate selector in a
  fixed catalogue as the XOR of b shares before compiling. Any b−1
  adaptively inspected complete factors have identical joint string laws.
  This even hides their internal gates. An observer can still read b
  specified factors and XOR their gate-presence predictions. At b=8
  the plug-in gap was 0.98448, with a 95% lower bound of 0.48349.
  This number comes from an exact product formula applied to the
  [measured single-bit rates](share_checks.jsonl), not directly from
  simulating the long catalogue. Cutting after an entire catalogue
  entry retains the prefix attack for every b.
- **Protect complete-factor evaluations.** Independently wrap each inner
  boundary in a new mask and re-scramble each enlarged factor before release.
  With the [prior oracle-secure masks](../20261218-132009-single-toffoli-keys/proof.pdf)
  this protects all adaptive evaluations of complete factors and their
  products conditionally on a low-depth PRF and the prior proof. It is
  postprocessing, so the two-test implication is retained. It still
  needs security against arbitrary internal cuts and syntax analysis.
  Only the small exact mask-law calculation was run for this modification.

## Finite stationary tests

The [eight raw batches](trials.jsonl) use n=26 and full cubic duration
for reduced lengths only. Sample averages are signed gaps. A uses the
exact independent baseline. In the front test, noncommuting letters
block a gate from moving left by commutations. If b gates block the
specified one, the baseline is (1−(1−(b+1)/d)^r)/(b+1).

| Test | L=12, 512 draws | L=22, 256 draws |
|---|---:|---:|
| A, gate present | 0.99833 | 0.99706 |
| A, can commute to front | 0.99924 | 0.99915 |
| B, conditional relay | 0.02148 | 0.00781 |
| B, conditional braid | −0.02734 | −0.00391 |
| Chosen relay, four factors | 0.98242 | 0.95313 |
| Chosen relay, first affected factor | 0.99219 | 0.98438 |

For B, the relay stratum consists of either orientation of a four-letter
relay on five distinct wires. It has probability (n)₅/d⁴. Given this
product the sampler has exactly 6(n−4) outputs, all these relays. By
exchangeability a fresh independent local draw paired with the old output
gives the second marginal. We score presence of either gate of the public
block. The second stratum is ABA or BAB with one shared control and
exchanged second control and target, followed by any disjoint gate.
Its probability is (n)₆/(2d⁴). Conditional on this stratum the initial
orientation is fair. The test asks whether the number of copies of the
first ordered gate has the same parity in the old and released words.
After resampling the null rate is 1/2 since the original orientation is
independent of the redraw at its common product. Both tests reject off
their stratum. Actual public gaps multiply by the corresponding small
probabilities. The [summary](results.jsonl) includes simultaneous 95%
independent Hoeffding intervals for all twelve comparisons. Both B probes
are inconclusive. No security conclusion follows from them.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Separate check | Action |
|---|---|---|---|---|---|
| Two single-output tests suffice | Proved implication | A and B with stated overhead | Pages 1–5 | [Exhaustive small routes](checks.jsonl) and 40,158 projection entries | Keep |
| Boolean iO | Conditional | Prior path plus exponentially small gaps | Page 6 | Dirty-state lift and sample evaluation | Review |
| Short times for A | Refuted for stated range | Earlier [parity census](../20261218-113701-public-identity-test/proof.pdf) | Page 7 | Small empirical tests scoped separately | Reject |
| B information bound | Proved | Stationary initialization | Page 8 | Three-wire exact kernel | Keep |
| Short iid masks | Refuted | Visible factor boundaries | Page 9 | Exact propagation and Boolean releases | Reject |
| Presence detects pure syntax after matching | Inconclusive | Matched mask instrument | Page 10 | Two spellings | Open |
| Limited inspection suffices for full privacy | Refuted | Catalogue construction | Page 11 | [Share laws](share_checks.jsonl) and prefix attack | Reject |
| A and B at full scales | Unresolved | All sufficiently large n | No full-scale runs | No secure regime inferred | Open |

The whole Boolean pair and each B comparison agree on sign, cycles,
fixed points, support and every endpoint character. Such invariants of
a partial computation can vary. The prefix attack needs no history
reconstruction. Direct meet-in-the-middle search over general histories
still has exponential cost, with no claim that faster algorithms are
excluded. These are author arguments pending independent review.

## Reproduce

From the experiment directory at f6918c46e048339aa330fb67e978da69df5bcb6e,
use Python 3.14.4, g++ 15.2.0, C++20 and TeX Live 2025. No Python
dependencies outside the standard library. The C++ probes use the
[existing audited sampler](../20261218-113701-public-identity-test/report.md)
and mt19937_64 with rejection for integer draws. These seeds are for
diagnostics only. Complete walks check 16 deterministic states in
addition to exact local preservation. Both saved output lists were
also checked on 16,384 assignments each.

```sh
python3 -B check.py > checks.jsonl
bash run.sh
bash boolean.sh
python3 -B prefix.py > prefix.jsonl
bash matched.sh
bash share.sh
bash build.sh
```

The plan records the order of selection and seeds. The three follow-ups
use fresh seeds after the initial relay observations. They have separate
confidence statements. The same code supports only the stated reduced
examples. The displayed Boolean lifts already have the same length.
The general proof uses the earlier common padding construction.
No tracked project source, sampler or manuscript was modified.
