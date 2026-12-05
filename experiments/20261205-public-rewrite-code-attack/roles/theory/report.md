# Theoretical hardness audit of the public noisy local-rewrite code

Date: 2026-12-05. **Verdict: inconclusive for asymptotic security; keep two
explicit attack tests and their proved null laws.** The odd-multiplicity
condition below is a stringent necessary condition for the frozen assumption.
No iid-window estimate is promoted to a bound on the planted chain.

## Model and scope

Use the frozen distinct NOT/CNOT/Toffoli alphabet on n>=4 wires, with
`d=(n^3-n^2+2n)/2`, `m=2n^2`, `T=m^2`, and `t=floor(m/16)`.
Products act rightmost first. The public program applies the specified
half-lazy `{2,3,4,5}` nonwrapping local cyclic same-product fiber shifts.
Conditional on R, the clean target is uniform on the image of palindromes
under the bijection Phi_R. The null is an iid uniform length-m gate word,
independent of R. Noise changes at most t gate positions. The lemmas below do
not approximate this noise by a different noise model.

## 1. Odd gate multiplicities: proved necessary condition

Let O(w) count alphabet symbols appearing an odd number of times in a word w.
It is computed in O(m) dictionary operations. Every initial palindrome has
O=0. One substitution changes O by at most 2, so deterministically

    O(Y) <= O(W) + 2t.

For U uniform in S_n^m,

    E O(U) = (d/2) [1 - (1-2/d)^m] >= m - m(m-1)/d.

The exact mean follows by summing the odd-occupancy probability of each
symbol. For the lower bound, a symbol appearing k times contributes
`k-(k mod 2) <= k(k-1)` to m-O; the expected number of equal-label pairs
is m(m-1)/(2d). Under the frozen scaling, the mean deficit is O(n), whereas
m=Theta(n^2).

Changing one independent coordinate of U changes O by at most 2. Bounded
differences therefore gives, for any fixed epsilon>0 and all sufficiently
large n,

    Pr[O(U) <= (1-epsilon)m] <= exp(-epsilon^2 m/8).

Indeed E O >= (1-epsilon/2)m eventually, and the bounded-differences
denominator is sum_i 2^2=4m.

**Conditional attack theorem.** If, for some constant epsilon>0,

    p_n = Pr_{R,C}[O(Phi_R(CC^-1)) <= (7/8-epsilon)m]

is nonnegligible, the test accepting planted exactly when
`O(Y)<=(1-epsilon)m` has distinguishing advantage at least

    p_n - exp(-epsilon^2 m/8).

Proof: 2t<=m/8, so the clean event implies acceptance after every allowed
noise realization. The null bound was just proved. The attack ignores R and
uses neither exponential truth tables nor any unproved literature theorem.

Consequently, security requires that for every fixed epsilon>0 the probability
of having fewer than `(7/8-epsilon)m` odd labels is negligible. Merely showing
that some parity-changing local moves occur is insufficient: their XOR
defects can cancel. Absence of an exact additive invariant is also
insufficient. This necessary condition is **not** proved to fail at growing n.

The first unproved statement needed for an asymptotic break is precisely the
nonnegligible lower bound on p_n at the frozen T=m^2. The coordinator's finite
observations test this statement but cannot establish it asymptotically.

## 2. Exact finite null baseline

The odd-count process for an iid gate list is a birth-death chain. Starting
at q=0, appending a gate changes q to q+1 with probability (d-q)/d and to
q-1 with probability q/d. The attached script counts words using integer
arithmetic, with total denominator d^m; it does not enumerate planted states
or import sampler code.

| n | m | threshold q | Pr[O(U)<=q] | E O(U) |
|---|---:|---:|---:|---:|
| 4 | 32 | 10 | 0.2528164121473062 | 12.693172792204304 |
| 5 | 50 | 16 | 0.035368316702690986 | 23.18489170888474 |
| 6 | 72 | 22 | 0.00038374762817171705 | 37.458123654500135 |
| 6 | 72 | 24 | 0.0019452789656585672 | 37.458123654500135 |
| 7 | 98 | 32 | 0.0000065653751952817805 | 55.613894654044344 |
| 8 | 128 | 44 | 0.00000003508116492499 | 77.70351333526547 |

The first three thresholds match the trained cutoffs in the coordinator's
empirical audit and were independently recomputed. The n=6 threshold 24 was
an earlier diagnostic, not the trained cutoff (which was 22). The n=7 and
n=8 rows are null baselines only, with no associated planted experiment here.
The exact numerators and denominators are in
`null-odd-count.json`.

## 3. Evaluation at zero: a proved asymptotic null law

**Lemma.** For an iid uniform NCT word U of length m=2n^2,

    Pr[U(0)=0] = (1-n/d)^m + O(1/n) -> exp(-4).

This calculation is polynomial in n and does not presume that a random
zero-input trajectory stays sparse. In fact its small-weight birth rate is
quadratic in the weight on the n^2 time scale, so such a presumption would
be unjustified.

**Proof.** Write a(k)=1+k+binom(k,2). Given current Hamming weight k, the
numbers of alphabet gates increasing and decreasing the weight are

    B_k = (n-k) a(k),       D_k = k a(k-1).

For each zero target, the active controls can be empty, one of k ones, or
two of k ones. For each one target the same count uses k-1 other ones.
Divide by d to obtain the transition probabilities, with the remaining mass
a hold. This weight chain is reversible for pi(k)=binom(n,k)/2^n, because
`pi(k) B_k = pi(k+1) D_(k+1)`.

At weight zero only NOT gates act, so the event of never leaving zero has
probability `(1-n/d)^m`. Conditional on its first departure, the weight is 1.
For n>=8 let K=floor(n/4)>=2. The gambler's-ruin ratios satisfy

    product_{i=1}^j D_i/B_i = 1 / [binom(n-1,j) a(j)].

The probability from 1 of hitting 0 before K is at most the sum of these
products for 1<=j<K. Since binom(n-1,j)>=n-1 in that range and
`a(j)>=(j(j+1))/2`, the sum is at most 2/(n-1). If weight K is reached first,
reversibility yields for every s>=0

    P^s(K,0) = pi(0) P^s(0,K)/pi(K) <= 1/binom(n,K).

A union bound over the at most m remaining steps gives an additional
`(m+1)/binom(n,K)`, exponentially small in n. Thus the probability of
departing zero and returning by the final time is O(1/n). Finally
`mn/d -> 4` and `m(n/d)^2 -> 0`, proving the limit. The bounded n<8 cases
do not affect the limit and the exact recurrence covers them directly.

The script also records exact finite zero-fixed probabilities using the
integer birth-death recurrence. This supplies a valid baseline for a semantic
distinguisher. **Unresolved:** a contrasting bound on Pr[Y(0)=0] for the
planted, rewritten, corrupted distribution. The local process may create
complicated internal zero trajectories even though its endpoint is identity.

## 4. Rejected shortcuts and remaining obligations

1. **NOT parity is not exact.** The checked older certificate includes the
   length-four equality

       N_0 N_1 T_{2,3->1} C_{1->0}
         = C_{1->0} T_{2,3->0} N_1 T_{2,3->1}.

   The sides contain respectively two and one NOT gates. The certificate is
   in `experiments/20261204-local-hiding-test/roles/invariants/`.
2. Counting the probability of this particular configuration under iid gates
   does not classify all parity-changing relations, and does not bound the
   planted chain's hazard. Its windows are dependent and may favor relators.
3. If R is fixed and U is uniform, every intermediate state in the public
   inverse run is exactly uniform, because all local maps are bijections.
   This is a useful exact null-side fact, but does not transfer to noisy
   planted inputs. It does not by itself prove a public-inversion attack.
4. The number of parity-changing steps overcounts the residual syndrome;
   later moves can cancel earlier changes. The odd-label statistic directly
   tests the residual quantity needed by the attack theorem.

## Reproducibility and claim ledger

Command: `python3 -B experiments/20261205-public-rewrite-code-attack/roles/theory/null_odd_count.py`.
Standard-library Python; exact version, repository commit, and raw integer
counts are recorded in the JSON. No random seed is needed: all recurrences
are deterministic. No sampler logic was changed; therefore no new sampler
validation is claimed or required. Earlier sampler validation is not a
security certificate for this assumption.

| Claim | Status | Assumptions | Evidence | Action |
|---|---|---|---|---|
| Odd-count necessary condition for security | proved | Frozen m,t; iid null | Section 1 | Retain as asymptotic obligation |
| Finite odd-count null probabilities | proved finite count | Distinct alphabet | Exact recurrence and raw JSON | Use for attack calibration |
| Null probability U(0)=0 tends exp(-4) | proved | m=2n^2, uniform NCT | Section 3 birth-death proof | Retain semantic baseline |
| Growing-n odd-count break at T=m^2 | unresolved | Needs nonnegligible p_n | Not supplied by finite data | Do not promote |
| Planted zero-fixed advantage | unresolved | Needs planted trajectory bound | No such bound | Do not promote |
