# A computational assumption from noisy reversible encoders

Date: 2026-12-04. **Verdict: keep a precisely specified nonlinear decoding
conjecture; promote the exact LPN baseline and elementary attack identities.**
No new cryptographic security theorem or parameter recommendation is claimed.
The user's full-description interface is retained for every published circuit.

## 1. Concrete proposed assumption

Let n>=4 be the security parameter and wire count, k=floor(n/4), eta=1/16.
Draw a public n^3-gate circuit U: independently choose each gate type
NOT/CNOT/Toffoli with probability 1/3, then choose its valid placement
uniformly, with unordered Toffoli controls. A listed circuit is applied in
listed chronological order; algebraic products below act rightmost first.
There are no ancillas or discarded outputs.

Choose secret s uniformly in {0,1}^k and independent output error bits
e_i~Bernoulli(eta). Define the public code

    C_U = { U(s,0^(n-k)) : s in {0,1}^k }.

The two experiments expose

    real:    (U, y=U(s,0^(n-k)) XOR e),
    random:  (U, u),  u uniform in {0,1}^n independently of U.

**Conjecture (unvalidated):** every classical probabilistic polynomial-time
adversary has negligible distinguishing advantage in n. This specifies an
ensemble and an average-case decision problem, not a claim about all public
circuits. Quantum security would be a separate stronger assumption.

If the challenge must itself be a complete circuit description, publish the
canonical NOT circuit T_y:x->x XOR y, with NOTs listed in increasing wire
order. It is efficiently interconvertible with y; the same encoding is used
for u. Thus this definition uses no hidden compiler, oracle restriction or
secret factorization transcript. It changes the target from an identity-word
distribution to noisy codewords of a public compact reversible encoder.

For multiple samples under the same U, use a fresh independent s and e each
time. One-sample indistinguishability implies security of polynomially many
such samples by an ordinary hybrid, since both kinds of extra samples are
efficiently simulable given U. Repeated noise on the *same* codeword is a
different, broken game: O(log n) samples and coordinatewise majority recover
the codeword with high probability, and U^-1 then recovers s.

The choice n^3 fixes a testable hypothesis; it is not derived from our
transposition mixing threshold. The first unproved statement is exactly the
displayed indistinguishability conjecture. Immediate attack obligations are
inverse-circuit tests, low-degree constraints, weakly mixed coordinates,
factor-graph/SAT decoding, and error-support/meet-in-the-middle search. We
have not run a security benchmark or eliminated those attacks.

## 2. Why LPN is a genuine baseline

**Proved equivalence.** Replace U by a uniform invertible binary matrix B,
published with a fixed efficient CNOT decomposition. Its first k columns
form a uniform full-column-rank A, and the received vector is

    y = A s XOR e.

Conditional on A, the remaining columns of B are a uniform completion that
can be sampled efficiently without s or e. Conversely A can be read from B.
The decision experiment is therefore exactly full-rank decisional LPN.
Removing rank conditioning changes the law by less than 2^(k-n), since a
union bound over nonzero v gives Pr[Av=0 for some v] < 2^(k-n).

This establishes a familiar hard-assumption benchmark with full public
circuits. It does **not** reduce standard LPN to the different random-NCT
ensemble in Section 1. Hardness of one subfamily does not establish average-case
hardness of another distribution. The CNOT encoding viewpoint is also explicit
in Poremba--Quek--Shor, *The Learning Stabilizers with Noise Problem*, ITCS 2026,
Section 2.1, equations (1)--(2); its quantum results are not imported here.

There is a nonlinear variant whose hardness *does* follow directly from LPN:
for any public efficiently invertible NCT circuit V independent of s,e,
publish (A,V,V(As XOR e)) versus (A,V,V(u)). Applying V or V^-1 gives exact
reductions in both directions. Here the noise is inserted after linear
encoding and before V. It becomes correlated and potentially input-dependent
in output coordinates. It is not the independent output-noise conjecture of
Section 1, and its security adds nothing beyond ordinary LPN.

**Proved nonvacuity of the new conjecture.** For every reversible U, set
t=floor(5n/64). The real output is within distance t of C_U with probability
1-exp(-Omega(n)), by a binomial tail bound. A uniform output has this property
with probability at most

    2^(k-n) sum_{j=0}^t binom(n,j)
      <= 2^(-n(1-k/n-h_2(5/64))) = exp(-Omega(n)).

The exponent is positive because k/n<=1/4 and h_2(5/64)<3/4. Thus the two
distributions are statistically far for every U: the conjecture concerns
efficiently recognizing a neighborhood of a succinctly described code.
Exhaustive search over secrets or small errors recognizes it; the displayed
ball bound neither proves hard search nor guarantees unique decoding.

Boundary failures are explicit: eta=0 permits the zero-suffix test on
U^-1(y); eta=1/2 makes y exactly uniform; k=0 gives a known noisy center;
constant error count permits polynomial error-support enumeration; U=id
leaves biased padded bits. The n^3 random ensemble must survive substantive
analysis rather than merely avoid these boundary examples.

## 3. A direct identity-circuit interpretation: LPN fault syndromes

**Proved reduction, with a precise interface.** Let H be a public random
full-row-rank q-by-r binary matrix, q=r-k. Distinguish z=He for independent
Bernoulli errors from uniform z in {0,1}^q. This is equivalent to full-rank
LPN. One direction takes H with ker H=im A and maps y to Hy. In the reverse
direction, take a uniform basis A of ker H and lift z to a uniformly chosen
point R_H z+A t in its coset. The full proof, rank caveat and low-weight
uniqueness bound are in [the LPN report](roles/lpn/report.md).

For nonzero column h_j choose a public CNOT circuit P_j with P_j e_1=h_j.
The nominal loop P_j I P_j^-1 is identity, while a hidden NOT fault gives

    P_j X_1^(e_j) P_j^-1 = T_(e_j h_j).

A sequence of these identity loops has effective faulty transformation
T_(He). Its size is O(qr); a random H has no zero column except with negligible
probability when q and r-k grow linearly in r. Zero columns require separately
ignored fault slots or this conditioning.

This is a meaningful error-based identity-circuit problem: infer hidden local
faults from their accumulated effect. The complete **nominal skeleton** and
the complete **canonical endpoint T_z** are public. The literal faulty
concatenation is not the challenge, because it would list which slots contain
the NOT faults and reveal e. This interface is explicit, rather than a claim
that arbitrary faulty gate descriptions hide their own errors.

Finding any e' with He'=z is easy by elimination. The recovery problem must
require a sufficiently low-weight error or the planted message. Likewise,
conditioning these loops to end at identity changes the iid error law. This
baseline supplies no pseudorandom literal identity-word sampler.

## 4. Noise does not automatically repair the planted-word assumption

The [noise audit](roles/noise/report.md) establishes the following scoped
negative findings, independently checked in the coordinator synthesis.

**Local bias survives.** Independently replace each gate by a uniform gate
with probability rho. If two source laws differ by Delta in their probability
of first/last equality, their noisy laws differ by exactly
(1-rho)^2 Delta. Thus the prior advantage >=53/220 at
T<=(m-4)/4 survives any fixed rho<1 as a constant advantage. The same noise
channel must be applied to both worlds. Output bit-flip eta and gate-replacement
rho are different noise parameters and different experiments.

**Any-tape recovery becomes trivial with unrestricted faults.** Given a
target word, choose any easy seed/history and explain every output gate as
a replacement. This rare tape is still a valid preimage. A hard corruption
budget avoids that specific attack, but at budget t>=m/2 an even-length word
is always within budget of the palindrome formed by mirroring its first half.
The smaller-budget relation remains unresolved; adding noise enlarges the
set of acceptable preimages rather than necessarily making search harder.

**Identity alone is not a good-distance code.** For any involution alphabet
with at least two gates, even-length identity words have minimum Hamming
distance two: aa and bb can replace one another. Near a word of doubled
pairs, a linear error radius contains exponentially many identity words.
Message recovery therefore needs a specified code/source and a distance or
list guarantee, not just the constraint that the product is id.

**Sparse transposition faults remain visible semantically.** For g_i clean,
h_i=e_i g_i faulty and prefixes P_i=g_1...g_(i-1), exact telescoping gives

    (h_1...h_m)(g_1...g_m)^-1 = product_i P_i e_i P_i^-1.

t transposition replacements of an identity word therefore move at most 4t
points. Subsequent product-preserving rewrites keep that endpoint statistic.
It distinguishes from a near-uniform endpoint at t=o(N), but not automatically
from another equally corrupted identity source. The bound does not transfer
to compact NCT faults: a single NOT already moves all 2^n inputs.

## 5. The precise FFT/butterfly connection

There are three different operations here. A Hurwitz rewrite acts on a
factorization, (a,b)->(b,b^-1 a b), preserving its product. A Fourier
butterfly combines numerical coefficients. A binary XOR butterfly
(u,v)->(u,u XOR v) is a CNOT. In an abelian group Hurwitz reduces to swapping
factors, already disproving a generic identification with FFT butterflies.

The useful algebraic link is **transport of errors and parity checks**:

    e g = g(g^-1 e g),
    CNOT_(a->b) X_a CNOT_(a->b) = X_a X_b.

Thus a local fault can spread through a linear network by XOR operations.
This yields the linear syndrome He above. Independence is not preserved:
a Bernoulli pair (e_a,e_b) becomes (e_a,e_a XOR e_b). Equal clean products
also need not have equal faulty behavior: inserting X_a into the middle of
DD, D=CNOT_(a->b), gives X_a X_b, whereas inserting it into X_b X_b gives
X_a. With Toffoli F_(a,b->c), F X_a F=X_a CNOT_(b->c), already outside
constant translations. A transposition Hurwitz move stays in its alphabet;
single-gate conjugation need not stay in NCT.

There is also an exact Fourier duality. On the 2^n-dimensional function
space, let W be the normalized Walsh transform and U_B|x>=|Bx> for a binary
invertible B. Direct character orthogonality proves

    W U_B W = U_(B^-T).

CNOT reverses control and target in this basis. NOT becomes a diagonal phase;
Toffoli becomes a non-permutation operator. This is a useful dual description,
not an n-bit implementation of the complete 2^n-entry transform.

For binary output noise and any h,

    E[(-1)^(h dot e)] = (1-2eta)^wt(h),
    E[(-1)^(h dot (As+e))] = 1[A^T h=0](1-2eta)^wt(h).

Finding a nonzero dual check h of weight O(log n) therefore gives an efficient
inverse-polynomial distinguisher at constant eta. For a public depth-d network
B of disjoint two-wire linear gates, A=B[I_k;0] has computable dual checks
given by the padded-coordinate rows of B^-1, with weight <=2^d. This excludes
constant depth and 2^d=O(log n), not all depth-log n butterflies. Placing noise
before the entire public padded encoder, y=B((s,0)+e), is broken at every
depth: B^-1 reveals biased padded bits directly.

BKW attacks cancel blocks of LPN sample coefficients by XOR; a combination
of q independent original noise variables has bias (1-2eta)^q. Walsh
butterflies can evaluate the remaining secret-correlation scores together.
The full k-bit table still costs O(k 2^k) arithmetic operations. This is an
attack connection, not a proof of polynomial-time decoding or new hardness.
The [Fourier report](roles/fourier/report.md) gives proofs, reuse/correlation
caveats and primary-source pointers to BKW and Levieil--Fouque.

## 6. What our mixing work contributes

Same-product moves give exact equivalences and a language for moving faults;
the new identities show precisely where linear syndromes cease to suffice.
Endpoint Fourier estimates can track distributional biases. These are useful
tools for attacking or understanding an encoder ensemble.

Our existing fast and slow mixing results do not prove the conjecture:
they concern a different distribution, state space and computational model.
An N log N scale at N=2^n is exponential in n. Slow convergence of a selected
local chain is not hardness against every polynomial-time decoder. Applying
same-function rewrites to a public encoder preserves its codebook; it does
not by itself create a hard code.

**Recommended research object:** the public nonlinear code experiment in
Section 1, with the linear and public-postprocessed LPN variants as controls.
The next substantive step is to try inverse-circuit and low-degree decoding
against that exact ensemble. The smaller-budget noisy-history problem remains
a separate candidate, not an accepted substitute or a derived consequence.

## 7. Evidence and limits

Three workers independently wrote checkpoints and reports. The coordinator
checked the reductions, support/identity/preimage obstructions, Fourier
formulas and boundary cases, retaining all negative findings. Internal reviews
are correlated; no human or formal certification is claimed.

[check.py](check.py) and [results.jsonl](results.jsonl) record six deterministic
checks: 2048 secret/error cases over 64 LPN matrices; 324 S3 fault-transport
instances; 25 equality-channel cases; nine NOT/CNOT Walsh conjugations plus
an explicit Toffoli failure; 64 parity-noise coefficients; 729 palindrome
repair cases. All assertions passed. No sampler logic changed, and no small
test is evidence of security. Numerical parameters and source URLs are pinned
in [run_manifest.json](run_manifest.json); scoped claims are in
[claim_ledger.md](claim_ledger.md).
