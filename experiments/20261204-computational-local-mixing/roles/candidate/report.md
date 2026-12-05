# Candidate and reduction audit

**Verdict: keep the public noisy gate-list encoder as a concrete computational
candidate; promote only the reductions and scope corrections below.** No secure
parameter regime is proved. This is an analytic audit, not a new experiment.

The compact model uses the distinct positive-control NOT/CNOT/Toffoli alphabet
S_n, n>=4, d=(n^3-n^2+2n)/2, rightmost-first products, and the half-lazy exact
same-product bath with nonwrapping window lengths {2,3,4,5}. All laws below
are explicitly sampler-defined. Time is polynomial in n and the displayed
compact parameters, never in the full permutation degree 2^n.

## 1. Public reversible gate-list encoding

Let m=2h. The initial code is B={CC^-1:C in S_n^h}, with exactly d^h words.
Let R describe a public sequence of reversible local maps on gate lists. Each
map selects a window and adds a public offset to the lexicographic rank within
that window's same-product fiber, modulo the fiber size. Holds are allowed.
The public map Phi_R and its inverse are polynomial-time computable by the
same fixed-window enumeration used for the original bath. Every Phi_R is a
bijection of S_n^m and preserves complete circuit functionality.

The decision worker specifies offsets uniformly modulo
LCM(1,...,d^5); this gives exactly uniform offsets modulo every possible fiber
size, hence the correct heat-bath marginal when R is averaged. Although the
integer is large, its bit length is polynomial in d^5, so this statement is
asymptotically polynomial in n. It is not a practical-efficiency claim.

Publish R and corrupt exactly t marked positions of Phi_R(CC^-1), selecting
their replacements independently uniformly in S_n. Replacements may coincide,
so the actual Hamming distance is at most t. Compare this with an independent
uniform word U in S_n^m, with the same public R distribution.

### Proved: noisy-volume soundness and the decision-to-search implication

For every fixed R the image code has exactly d^h words. Consequently,

    Pr_U[dist(U,Phi_R(B)) <= t]
      <= d^{-h} sum_{j=0}^t binom(m,j)(d-1)^j.

This union bound is valid regardless of minimum distance, codeword overlap,
or mixing. At t=floor(m/16), its right side is at most

    (t+1) 2^m d^{-7m/16},

which is negligible for the growing polynomial schedules in this run. If a
polynomial algorithm decodes planted inputs with probability epsilon by
returning any C whose encoded palindrome is within distance t, running that
algorithm and verifying its output distinguishes with probability gap at
least epsilon minus this negligible volume bound. Thus the proposed decisional
assumption implies hardness of finding any near codeword. Recovering the
original C is unnecessary.

### Proved: near-codeword decoding and sampler-map inversion

Use the tagged, fixed-length-tape sampler convention from the existing
history-search formalization. Its output is (R,Y). Any preimage recovers an
accepted nearby codeword. Conversely, from any C with distance at most t,
choose a size-t superset of the discrepancy locations and set each marked
replacement equal to Y there. Coincident replacements at the extra locations
give a supported exact-t corruption tape. Encode the public R and C as well.
This constructs a sampler preimage in polynomial time. Negligible truncation
error is treated exactly as in the earlier formalization.

Therefore the decision candidate implies a concrete candidate one-way
function. The reduction is to noisy codeword search, not to the existing
unknown-program history search assumption H. No implication between them has
been proved.

### Why this is more closely tied to the local moves

Here local rewrites determine the embedding of the palindrome code into gate
coordinates. Noise is applied in those coordinates *after* encoding. Changing
the rewrite program changes the decoding problem. This addresses the previous
objection to a random circuit evaluated on hidden inputs, whose equivalent
descriptions have the same encoded subspace or codebook.

There is an exact linear benchmark. Replace the alphabet by a finite field
F_q and replace Phi_R by a uniformly random public invertible linear map on
F_q^m. The palindrome subspace has dimension h, and its image is a uniform
linear h-dimensional code. The resulting distribution is a noisy linear
codeword distribution. This establishes the structural LPN/coding analogy;
it is not a reduction from the actual nonlinear NCT instance to LPN.

### Limits and attacks that remain mandatory

* With t=0, apply Phi_R^-1 and read the palindrome. Noise is essential.
* After any inverse local update, the support of a discrepancy can grow by at
  most r-1<=4 positions. Thus a t-corrupted codeword has inverse image within
  t+4T of the palindrome code. Under the null, the inverse image is exactly
  uniform and its number of mismatched mirror pairs is
  Binomial(h,1-1/d). This gives a short-program distinguisher; it does not
  establish anything at T=m^2.
* Pure commutation or wire-permutation encoders preserve easy multiset or
  distance structure. Full same-product baths must actually destroy those
  structures; the previously checked absence of global additive invariants
  does not prove that sufficient changes occur at a proposed schedule.
* An attacker can invert the public program, optimize corruption positions,
  or use the entire program as a constraint system. No generic polynomial
  algorithm is supplied by reversibility alone, but no security against these
  methods has been established.
* Averaging over R gives the original bath's one-word marginal. Security
  concerns the joint law (R,Y), with R revealed. A marginal mixing theorem
  does not prove this security statement. Different reversible realizations
  of the same heat bath can have different propagation of errors; the chosen
  cyclic-rank implementation must be frozen and attacked.

## 2. A more natural formulation of the existing history assumption

Keep the existing source m=2n^2, T=m^2, B uniform among palindromes and
W sampled from K^T(B). Define robust local proof-search hardness as follows:
every PPT algorithm has negligible probability of outputting a palindrome B'
and *any* legal local history from B' to W. Since the algorithm runs in
polynomial time, its output history has polynomial length, but it need not
respect the original cutoff T.

This is stronger than the existing bounded-history assumption. It removes
the possibility that hardness is only an artificial verifier-budget effect.
It is a conjecture, not a result of the transposition mixing theorem.

### Proved: fixed-root equivalence

Every palindrome of length 2h connects to every other in at most h^2 legal
length-two/three moves. Extract middle doubled gates using
(b,a,a)<->(a,a,b), refresh each double, then reverse the target extraction.
Thus any polynomial history ending at any palindrome can be extended in
polynomial time to a fixed public palindrome, and conversely that fixed root
is an admissible palindrome. Robust proof search is therefore equivalent to
finding a local derivation from one publicly known trivial word. It asks for
no recovery of a secret original seed or random tape.

### Proved: closure under further known local rewriting

Suppose W' is obtained from W by a polynomial-time algorithm that records a
polynomial local history J. A solver producing B' -> W' immediately yields
B' -> W by appending reverse(J). Consequently, hardness on a source
distribution implies hardness after such preprocessing, even if J is supplied
to the solver. Additional scrambling can create hardness starting from an easy
distribution; this lemma says it cannot turn an already hard source easy.

Robust hardness implies the previous fixed-budget H and hence its sampler-map
OWF consequence. The converse is not proved. This is planted local proof
search, with the proof system explicitly fixed by the local gate relations.

The public-two-seed hiding game is different. For example, at m=2 the kernel
refreshes the one doubled gate with probability 1/2 per step. After T steps
its initial-seed dependence is at most 2^-T, while every output is itself a
zero-step palindrome witness. Thus hiding can hold statistically without
history hardness. No general implication from the existing frozen H to
public-seed hiding is established either.

## 3. Separate hidden-point candidate

The coordinator also proposed a narrower semantic family. For k input wires,
one output bit y and one arbitrary borrowed bit a, let

    P_s(x,y,a) = (x, y xor [x=s], a),  s uniform in {0,1}^k.

Use the existing all-state borrowed-bit multi-controlled-NOT compiler, surround
it by NOTs on coordinates where s_i=0, add random palindrome padding to a common
public polynomial length, and apply K^T. Given the complete resulting word,
the task is to recover s.

**Proved:** this input-hiding assumption implies a sampler-map OWF. Any
preimage of the exact published description has the same semantic endpoint
P_s; distinct s give distinct endpoints, so inversion recovers s. No converse
and no reduction from either H or the noisy public-program candidate is
proved. This is not a claim of full point-function VBB obfuscation or general
iO, and finding s is weaker than hiding every partial fact about s.

The borrowed bit matters: P_s is two disjoint transpositions on the full
k+2-wire space, so it avoids the odd-permutation obstruction of a single
point-controlled flip on k+1 wires. Sign, cycle type, fixed-point count and
support size are independent of s. Random evaluation alone finds s only with
probability at most q/2^k after q distinct input trials.

The unscrambled compiler reveals s through its NOT controls, and common
length padding does not itself hide that syntax. A full-description attack
can construct a SAT instance for the unique accepting input. No claimed
security against such attacks is supplied here.

The Boolean multilinear polynomial is

    [x=s] = product_i (x_i + 1 + s_i) over F_2.

Its coefficient on product_{j != i} x_j equals 1+s_i. Therefore efficient
extraction of these top-degree coefficients would break the candidate.
However, computing that multilinear representation from an arbitrary NCT
circuit is not justified polynomial. Ordinary arithmetic differentiation,
extension-field PIT or factorization cannot simply be substituted: circuit
equalities are in the Boolean quotient x_i^2=x_i, and need not hold on
extension-field inputs. This is a named attack target, not a proved barrier.

## Claim ledger and dependencies

| Claim | Status | Assumptions | Independent check | Action |
|---|---|---|---|---|
| Public-code volume bound | proved | Phi_R bijective; fixed Hamming budget | Direct union bound, independent of encoder construction | Promote as reduction |
| Decision -> any-seed decoding hardness -> OWF | conditional theorem | New decisional conjecture and exact public encoder | Reconstructed tape inversion with coincident replacements | Promote conditional statement |
| Noise essential; short-program inverse attack | proved | Public bounded-window reversible program | Reconstructed support-growth bound | Retain attack |
| Marginal bath mixing gives joint public-program security | unsupported | Would need additional information | Public R remains in adversary view | Reject inference |
| Robust H fixed-root and preprocessing lemmas | proved | Same involution alphabet and local rules | Explicit root routes and reversal | Keep as natural refinement |
| Robust H, noisy public-program assumption, hidden-point assumption secure | conjectured | Each separately stated | No growing-parameter attack experiment here | Keep open; no security endorsement |

Inputs: the existing local-rewrite-scope report; bounded-history sampler-map
formalization; canonical compiler report and implementation; decision worker's
public encoder definition. The root coordinator must audit these claims
before integration. No manuscript edit, commit or push was performed.
