# Hardness audit: noisy public local-rewrite code

Date: 2026-12-05. **Verdict: reject the tested finite parameters as secure
examples; retain a concrete unresolved asymptotic attack obligation.** A
literal gate-count test distinguishes the actual proposed planted distribution
from its null with 79.59%, 95.51%, and 99.22% balanced heldout accuracy at
n=4,5,6. The test ignores the public program and does not evaluate the circuit.
This is unfavorable evidence for the frozen assumption, not a proof that its
growing-parameter version is false. No secure replacement is established.

## Exact experiment under attack

The definition is frozen in the [preceding report](../20261204-computational-local-mixing/report.md).
Let S_n be the distinct positive-control NOT/CNOT/Toffoli gate alphabet on
n>=4 wires, with unordered Toffoli controls, size

    d=(n^3-n^2+2n)/2, h=n^2, m=2h, T=m^2, t=floor(m/16).

Products act rightmost first. The public program R has T independent steps.
Each holds with probability 1/2; otherwise it chooses r uniformly from
{2,3,4,5}, a uniform nonwrapping window of length r, and a uniform b-bit
offset, where b=n+ceil(log2 T)+ceil(log2(d^5))+40. Inside the complete
lexicographically ordered same-product fiber, it shifts the current rank by
that offset modulo the fiber size. The resulting map Phi_R is a public
semantic-preserving bijection on gate lists. These are the specified dyadic
offsets, not an exact-LCM or fixed-128-bit replacement distribution.

Planted: choose C uniformly from S_n^h, form W=Phi_R(C reverse(C)), choose
exactly t distinct positions uniformly, and replace their symbols by
independent uniform gates (coincidences allowed), obtaining Y. Null: draw the
same R law and an independent uniform gate list U in S_n^m. The full pair
(R,Y) or (R,U) is public. Conditional on R, the clean target is uniform on
the encoded palindrome code, not uniform on all identity circuits. No
assumption about the hidden rewrite history replaces this interface.

The formal computational conjecture quantifies uniform classical PPT in n.
Our exact finite encoder uses 2^n permutation tables, while the principal
distinguisher below is polynomial in the compact description. Sampling for
experiments uses recorded Python pseudorandom seeds; the formal law uses
independent uniform randomness.

## Main attack: count odd gate multiplicities

Define O(Y) to be the number of literal gate symbols occurring an odd number
of times. Count with a dictionary and accept planted when O(Y) is below the
fixed threshold. This needs O(m) dictionary operations, with O(log n)-bit
gate labels. It does not need R, a decoder, a truth table, or an identity test.

A palindrome has O=0: every gate occurrence is paired. Commuting gates and
changing a square aa into bb preserve this property. General same-product
local moves can change it, so it is **not an exact invariant**. Nevertheless,
the actual full kernel leaves a large bias in the tested samples. Replacing
t symbols changes O by at most 2t. Thus the noise need not erase the paired
structure that survives rewriting.

Thresholds were selected on separate training examples, then fixed before
test generation. After the initial tests identified this feature, fresh
confirmation used two new seed groups without refitting. Each example has
its own independently generated public program. The primary confirmation is:

| n | m | T | t | fixed rule | correct / balanced heldout | accuracy; Wilson 95% interval |
|---|---:|---:|---:|---|---|---|
| 4 | 32 | 1024 | 2 | O<=10 | 815/1024 | 79.59%; 77.01–81.95% |
| 5 | 50 | 2500 | 3 | O<=16 | 489/512 | 95.51%; 93.35–96.99% |
| 6 | 72 | 5184 | 4 | O<=22 | 127/128 | 99.22%; 95.71–99.86% |

The equal-prior chance baseline is 50%. The n=6 sample is smaller, and three
small dimensions do not establish an asymptotic scaling trend. The earlier
pilot and weaker n=4 confirmation are both retained in the raw evidence.
Means of clean O were 6.438, 8.617, and 8.938; noisy planted means were
8.039, 11.750, and 14.406. Corresponding exact null means are 12.693,
23.185, and 37.458.

The null acceptance probabilities can be calculated exactly, removing Monte
Carlo uncertainty on that side. The planted side still requires sampling:

| n | planted accepted in confirmation | exact null acceptance | estimated acceptance gap |
|---|---|---:|---:|
| 4 | 440/512 = 85.94% | 25.2816412% | 0.60656 |
| 5 | 239/256 = 93.36% | 3.5368317% | 0.89823 |
| 6 | 63/64 = 98.44% | 0.0383748% | 0.98399 |

Acceptance gap is the cryptographic distinguishing-advantage convention
used here; it differs from classification accuracy. The latter table uses
an exact null baseline, whereas the first uses the saved balanced test set.
[null-results.json](null-results.json) includes planted confidence intervals,
exact integer counts, and accuracy estimates with the exact null substituted.

## Proved asymptotic criterion; the first missing lemma

For every word and every allowed noise outcome,

    O(Y) <= O(W)+2t.

For a uniform gate list U,

    E O(U) = (d/2)(1-(1-2/d)^m) >= m-m(m-1)/d = m-O(n).

The formula follows by summing odd-occupancy probabilities. For the lower
bound, m-O(U) is at most twice the number of equal-symbol pairs. Changing
one input symbol changes O by at most two, so bounded differences implies,
for every fixed epsilon>0 and all sufficiently large n,

    Pr[O(U)<=(1-epsilon)m] <= exp(-epsilon^2 m/8).

Consequently, if

    p_n=Pr[O(Phi_R(C reverse(C))) <= (7/8-epsilon)m]

is nonnegligible for some fixed epsilon>0, the efficient threshold test
O(Y)<=(1-epsilon)m has advantage at least

    p_n-exp(-epsilon^2 m/8).

**Status: proved conditional attack.** Security therefore requires the clean
rewrite to eliminate this large odd-count deficit, with negligible exceptions.
Meeting this necessary condition would not establish security.

**First unproved lemma:** p_n is nonnegligible at the frozen T=m^2 as n grows.
The finite evidence does not prove that lemma. In particular, estimating rare
local relations under iid windows does not bound their frequency along the
nonstationary planted chain. Transition diagnostics also show many parity
changes cancel; counting parity-changing steps alone gives a weak bound.
The complete argument and boundary scope are in the
[theory report](roles/theory/report.md).

For exact finite calibration, appending one random gate takes an odd count q
to q+1 with probability (d-q)/d and to q-1 with probability q/d. The integer
recurrence starts at q=0 and has total mass d^m. Two independently written
implementations agree. Exhaustive small-word comparison checked 6,681 words.

The theory role also proved a separate null semantic baseline:
Pr[U(0)=0]=(1-n/d)^m+O(1/n) -> exp(-4). Its proof uses the reversible Hamming
weight birth-death chain and a return-probability bound, without assuming
trajectories remain sparse. A scalar full-state recurrence independently
matches its finite values at n=4,5,6. A contrasting asymptotic planted bound
is unresolved; this lemma alone supplies no second break.

## More updates and other attacks

A separately labeled variant probe keeps n=5,m=50,t=3 and the frozen cutoff
O<=16, while increasing T and recomputing b. It changes no other law:

| program length | planted acceptance | Wilson 95% interval | exact null acceptance |
|---|---|---|---:|
| 4m^2=10,000 | 11/16 = 68.75% | 44.40–85.84% | 3.5368% |
| 16m^2=40,000 | 9/16 = 56.25% | 33.18–76.90% | 3.5368% |

Leakage remains substantial in both small probes. Sixteen examples per variant
do not establish a decay law, stationarity, or failure of every polynomial
choice of T. See the [runtime probe](roles/decoder/runtime-probe.md).

A separate semantic meet-in-the-middle decoder recovered a valid nearby
public codeword in all 11 sampled cases: three at n=4,t=2 and eight at
n=5,t=3. Each witness was checked by public inverse palindrome membership,
re-encoding, distance, and independently evaluated identity. Its defect
identity is proved in the [decoder report](roles/decoder/report.md).
The full-table implementation is exponential in n, and a general repair
search costs roughly (md)^ceil(t/2). Fixed-error recovery is an expected
boundary weakness and does not establish growing-noise inversion.

Retained negative findings:

- NOT-only and CNOT-only parity tests were inconclusive in fresh confirmation;
  they do not justify substituting a simpler invariant for the actual attack.
- Removing a true error need not reduce inverse-palindrome mismatch; wrong
  changes sometimes improve it more. The proposed monotone greedy objective
  is refuted on explicit saved examples.
- Inverse-word odd counts and mirror matches were weaker than direct odd
  counts in these runs. Endpoint-cycle tests use full truth tables here;
  their finite success is not a compact polynomial-time attack.
- No growing-n lower bound on the planted odd-count event or zero-fixed
  probability was obtained. No average-case reduction from LPN was obtained.

## Relation to planted assumptions and local mixing

This is a planted code problem: W lies in a public image of a low-rate
palindrome code, and noise hides exact membership. Its security must therefore
survive inexpensive tests of the code's residual structure. Our attack finds
such a test before attempting recovery of the planted source. The large
information-theoretic distance established previously does not prevent it.

There is a relevant earlier warning in Canetti et al., *Towards
General-Purpose Program Obfuscation via Local Mixing*, Section 1.1.4,
printed page 8: most short random gates commute, making many short local
replacements little more than reorderings. That observation motivates testing
residual syntax. It is not a theorem about this noisy repeated program and is
not used as a proof dependency. See the [primary paper, January 2024 version](https://opencryptology.org/2024/006/versions/20240114T061341Z.pdf).

The dense all-transposition mixing result remains in its explicit-state
parameterization. It gives no security guarantee for this polynomial-wire
NCT code or for the joint law with R public. The present attack concerns the
exact new computational proposal, not the earlier statistical equivalence
obstruction.

## Audit, reproducibility, and decision

Source commit b96b214f636af3e865bf3eb3bbf44859205d1a13; Python 3.12.3,
standard library only. Each role has a plan, halfway checkpoint, final report,
scripts and raw JSON/JSONL. Exact generation commands, seeds, program hashes,
parameters and runtimes are retained in the role summaries. All evidence is
in this directory; no old temporary-run directory is a dependency.

The empirical implementation checked complete fibers for 1,360 n=2 words of
lengths 2–5, and all length-2/3 words at n=4,5,6 (22,736; 169,400; 893,952).
Longer sampled fibers, complete-program round trips, and all clean identity
endpoints were checked. n=2 is diagnostic only; the assumption fixes n>=4,
even m=2n^2 and growing t. Odd m, m=0 and m=2 are outside this family and
are not claimed secure; no-noise and fixed-error boundaries remain easy.

The coordinator read all reports and implementations, rederived the null and
conditional-attack proofs, independently recounted every saved sample and
evaluated saved endpoints and diagnostic local identities with scalar gates.
The endpoint audit made 128,768 scalar evaluations; detailed counts and
fingerprints are in [audit-results.json](audit-results.json). Twelve complete
confirmation samples and one program per longer-T variant were replayed;
replay shares the original encoder, a limitation explicitly recorded in
[replay-results.json](replay-results.json). The decoder audit regenerated all
11 public programs and witnesses and made 608 independent semantic checks.

Useful coordinator commands:

```sh
python3 -B experiments/20261205-public-rewrite-code-attack/audit.py
python3 -B experiments/20261205-public-rewrite-code-attack/null_statistics.py
python3 -B experiments/20261205-public-rewrite-code-attack/replay.py
python3 -B experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py
```

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| public cyclic-rank encoder | encoded palindrome code conditional on R | yes, all saved clean words | not the target/model | fiber, inverse, scalar endpoint, count-law checks | construction retained; finite computational leakage |

The [claim ledger](claim-ledger.md) separates proved null/conditional results,
finite attacks, failed heuristics and unresolved asymptotic security. The
construction and conditional OWF implication remain valid, but this pass
does not supply a defensible secure regime for their cryptographic use.
