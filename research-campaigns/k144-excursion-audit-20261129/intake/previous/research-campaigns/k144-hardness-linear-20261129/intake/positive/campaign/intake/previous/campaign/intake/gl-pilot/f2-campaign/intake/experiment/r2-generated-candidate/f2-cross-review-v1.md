# Exact-version cross-review of F2

2026-11-14, r2-generated-candidate. This is a nonblind same-model cross-review,
not external or statistically independent certification. The reviewer read
the full current F2 proof, sampler and checker, the full F1 initialization
proof/code, and the imported check_v1.py reference routines. The exact raw
pair/kernel records and run metadata were inspected; not every individual
seeded diagnostic row of the 12,935-line results file was inspected.

**Verdict:** retain the exact pair primitive, functional sampler, uniform
reversibility proof, randomness bounds, and conditional GAP-F2 implication.
No blocking mathematical or implementation defect was found in those claims.
Irreducibility, the proposed gap bound, convergence at the frozen schedule,
and unconditional F security remain unresolved. Tiny connectivity does not
resolve any of them.

No new mathematical computation was launched for this review. The review
uses direct proof reconstruction, code inspection and explicitly identified
existing exact records. No reservation was requested or consumed.

## Inputs and exact bindings

All paths below are relative to
experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/.
The supplied freeze-v2.sha256 was verified successfully before this review.

| Input | SHA256 |
| --- | --- |
| candidate_v2.py | eb7659eca38610035c1edc59ac96b7cca00b185d540e3100f45b1ae29d9749f1 |
| proof-v2.md | aaa35c78c8c6db1217ccdf5711225b0810f622fa0c3a4593cf03d556fc2369e2 |
| check_v2.py | 800b6ebe21454a27385fc9afd9cabe0fc3817ec5181e51ba611ddb842bf42735 |
| results-v2.json | e891dd88e0389fc669c01ec6b2c08e4bba2baa398b182806691c078989f9c789 |
| freeze-v2.sha256 | bc0555a7f76f16b7e236aefbcc09ff38576aeea5a5aeda182a5dbc2b040972db |
| candidate_v1.py | 8d04486721dc632b751db673fb767dbd467139c0f919c41b060793043dab6ed3 |
| proof-v1.md | 116d802b978f2da730cdbb84c33686d25999127b1f4d9ce0afc6f12a89c537d1 |
| check_v1.py | 78165b31638bfcb4e46fd1595d9a204587d8a01e527783e244723e2f5393c0ef |

The result metadata binds candidate_v2.py to the same hash above. It records
Python3.12.3, standard library only, execution commit
a089f590b6a5ab79526c682190678fe7c61768b3 and2.3274964611046016seconds.
The author freeze omits results and F1 dependencies, so this review binds
those explicitly rather than silently extending the author's hash manifest.

## 1. Fixed target, initialization and functionality

The public library remains all uniquely labeled GL_d(F_2) transvections,
independent of sampler randomness. Ordered-symbol counting is the target;
matrix rows are encoded by bit masks, and multiply(A,B) applies B first.
The admitted requests are d>=2, m=0,2 or even m>=2d+6. Other feasible lengths
are unsupported. In particular d>=3 odd identity words exist but are not
part of the frozen Sample guarantee. No ideal bridge oracle enters Sample.

I reconstructed the F1 factorization dependency. With F=Fix(g), neither a
nor ga belongs to F when ga!=a. Their two nonzero quotient classes in V/F
are equal or independent over F_2, so the specified functional c with
c(F)=0 and c(a)=c(ga)=1 exists. The transvection with u=ga+a fixes F and
sends ga to a. Therefore tg acquires a new fixed vector, while rank-one
perturbation bounds the rank drop by1. The decrease is exactly1. Code
factor() left-multiplies these gates and stores them in the correct product
order: t_l...t_1 g=I implies g=t_1...t_l.

F1's completion, optional odd triple and doubled padding therefore give a
valid length-m identity. At d=2 the factor length has the even parity needed
to avoid the unsupported triple. Every F2 step preserves length and product,
so the rejection of F1's distribution does not undermine its use as a valid
starting state. The conditional mixing calculation below is worst-case in
the initial law and does not assume that F1 is already close to uniform.

## 2. Rank-zero, rank-one and rank-two pair fibers

For A=I+u c and B=I+v e,

    AB-I = [u v] [c+c(v)e ; e].

The row operation (c,e)->(c+c(v)e,e) is invertible, so the right factor has
the same row space and rank as [c;e]. If both factors have rank2, the left
factor is injective and the right factor surjective onto F_2^2; their product
has rank2. This supplies the complete case split, rather than only examples.

Rank0: involutivity forces B=A. The exact fiber is all s doubled symbols,
and candidate_v1.symbol is counting-uniform because its hyperplane encoding
is a bijection onto the nonzero vectors annihilating the chosen nonzero u.

Rank1: either u=v or c=e. For a fixed nonidentity transvection h=I+w f,
the resulting two wings in proof-v2.md each contain2^(d-1)-2 choices. They
are disjoint, since sharing both image and covector would give A=B and h=I.
The exclusions c=0,f and u=0,w are necessary and present. Choosing a fair
wing and a uniform allowed vector therefore samples the complete fiber
uniformly. The code's nonzero_perp inserts the omitted pivot coordinate and
solves its parity; this is a genuine bijection onto the nonzero hyperplane.
Rejecting the one forbidden nonzero vector has acceptance at least2/3 for
d>=3. At d=2 the fiber is empty, and an actual two-factor input cannot
reach that branch.

Rank2: every true first factor has u in im(h-I) and c in row(h-I). These
spaces each have exactly three nonzero vectors. Enumerating their nine
possible pairs therefore includes every possible first factor. Filtering
c(u)=0 and requiring A h to be a nontrivial transvection is sufficient,
because A^2=I gives A(Ah)=h. The code uses A h, not h A, consistently with
the product convention. Unique labels prevent duplicate first factors.
The existing pair guarantees a nonempty retained list. RREF places the two
nonzero row-basis vectors first, and the code constructs the column basis
by rank-independent insertion; both uses agree with the proof.

Hand boundary checks: at d=3, h=(w,f)=(1,2) has common-image choices4,6 and
common-covector choices4,5, giving exactly4 ordered pairs. At d=2, an order3
element in the embedded GL2 has the usual3 ordered two-transvection
factorizations, contained among the nine rank2 candidates. Identity has s
doubled choices. These checks match the complete classification and do not
substitute for its dimension-independent proof.

The helper pair_fiber_description is not advertised as a total routine on
arbitrary singular matrices: it can reject a singular rank-one input. The
actual sampler always supplies a product of two invertible transvections,
so this is not a domain defect in the stated primitive.

## 3. Transport, inverse order and the exact kernel

The code's gate conjugation is

    (u,c) -> (u+e(u)v, c+c(v)e)

for conjugation by (v,e), which follows directly from B(I+uc)B=I+(Bu)(cB).
It preserves valid nonzero transvection labels. The right Hurwitz update
(A,B)->(B,BAB) has inverse (A,B)->(ABA,A), exactly as implemented.

For i<j, transport applies updates at j-1 down through i+1. This moves the
original jth gate to i+1. inverse_transport applies inverse updates at i+1
up through j-1, reversing their composition order. The transported state is
stored in a new list. A strict-randomness exception during refresh therefore
does not leave the outer current word partially mutated.

The position procedure first selects a uniform ordered pair of distinct
indices and sorts it. Every unordered pair has exactly two preimages, hence
probability1/choose(m,2). The laziness bit gives the stated half-hold kernel.
There is no cyclic seam, wraparound or boundary ambiguity.

On the uniform global bridge fiber, exact adjacent pair refresh has equal
forward and reverse probabilities1/|F2(h)| within every conditional fiber.
It is a self-adjoint projection. Deterministic Hurwitz transport is a
permutation of the same global fiber, so transporting, refreshing and inverse
transporting conjugates this projection by a uniform-measure-preserving
bijection. The resulting K_ij is reversible. Taking their uniform mixture
and adding the half hold yields the displayed stationary, reversible kernel.
This argument does not require irreducibility and does not establish it.

The explicit subgroup-crossing example in proof-v2.md is also correct:
(6,6) and (7,6) are valid transvections with product(1,6), equal to the
product of(1,2) and(1,4). The new image line span(6) was absent from the old
four-element common-image subgroup. This proves a possible orbit change;
it supplies no quantitative conductance or gap estimate.

## 4. Expected randomness and strict truncation

The exact primitive samples integers by rejection from the least sufficient
number of fair bits. Conditional on acceptance this is uniform; success is
at least1/2. The outer rank-one exclusion has rejection at most1/3. Uniform
GL rejection has success greater than1/4. All are bounded uniformly away
from zero, so the claimed expected bit bounds are polynomial. The rank2
branch enumerates at most9 candidates, regardless of d. Gaussian elimination
and direct matrix multiplication fit the conservative O(d^4) per-refresh
bit bound, and transport uses a polynomial number of label operations.

For strict mode let L=d^2. On any execution before the first truncation,
there are at most2m+3 initial integer-rejection invocations. Each F2 step
uses two index invocations and at most L nested hyperplane invocations in
the rank-one case; other cases use at most two refresh invocations. Thus
T(L+6)+2m+3 safely bounds the invocations accessible to the strict execution.
Each such invocation has conditional truncation probability at most2^(-L).
There are at most T rank-one exclusion loops, each with failure at most
(1/3)^L, and one initialization GL loop with failure at most(3/4)^L.

Couple the exact and strict algorithms by their fresh random tapes until
the first exceeded cap. Conditional estimates hold for every preceding
transcript; a union bound then gives exactly the author's conservative

    delta2 = [T(d^2+6)+2m+3] 2^(-d^2)
             + (3/4)^(d^2) + T(1/3)^(d^2).

If an inner integer loop fails, the process stops with the previous valid
word; if it succeeds, its accepted hyperplane vector is uniform. There is
no hidden claim that an unconditioned marginal remains independent after
selection. This is not the disallowed CP-1 multiplication of marginal
probabilities. The invocation bound follows the capped path, so the
uncapped path's potentially unbounded number of retries is not improperly
counted as a deterministic polynomial.

Strict fallback always preserves identity and length. It need not preserve
uniform stationarity, and the proof correctly reserves exact stationarity
for the uncapped kernel. For polynomial m, both delta2 and its product with
any polynomial number q of calls are negligible in d. Exact non-dyadic
sampling is stated in expected time, rather than claimed to have bounded
fair-bit depth. No cryptographic entropy claim follows from SystemRandom;
the analysis explicitly uses an ideal fair-bit model.

## 5. GAP-F2 implies the claimed frozen-schedule bound

Assume precisely GAP-F2: on each admitted even m>=2d+6, the displayed lazy
kernel is irreducible and has spectral gap gamma>=1/(dm). Uniformity on
Omega means pi_min=1/|Omega|. For a point-mass start, the centered density
has L2(pi) norm sqrt(|Omega|-1), bounded by sqrt(|Omega|). Reversible lazy
spectral contraction gives

    TV(P^T(x,.),pi) <= (1/2) sqrt(|Omega|) exp(-gamma T).

Convexity gives the same bound for F1's random initial law. Since
s=(2^d-1)(2^(d-1)-1)<2^(2d) and |Omega|<=s^m,

    log sqrt(|Omega|) < md ln2.

The frozen T=d^2 m^2 satisfies gamma T>=dm, so

    TV(Law(W_T),U_d,m) <= (1/2) exp(-(1-ln2)dm).

The constant1-ln2 is positive. The repeated-output claim uses independence
of whole calls, not merely matching one-output marginals under a shared
hidden setup. Product coupling or a telescoping product-law argument gives
q times the single-output bound, plus q delta2 for strict implementations.
The ideal law enters solely as a mathematical comparison measure; no
efficient reduction is required to sample ideal bridge siblings.

For m=0 and2 the exact initial law is uniform and the exact kernel preserves
it, as claimed. The gap implication is a valid sufficient conditional result.
It is not evidence that GAP-F2 holds and does not supply a cryptographic
hardness reduction. Any use of the schedule guarantee must repeat this
unproved dependency explicitly.

## 6. Existing checks, residual claims and disposition

The inspected raw records report complete pair-fiber comparison for d=2,3,4:
9,441,11,025 ordered pairs, with3,120,2,696 reachable endpoints respectively.
Their rank0/rank1/rank2 case counts agree with the proof. Exact tiny kernels
are symmetric and stochastic on GL2,m4(27 words), GL3,m3(84 words), and
GL3,m4(1,953 words), with one component in each finite case. The raw run
binds the frozen candidate hash. These are useful finite checks, not an
asymptotic convergence theorem. I did not rerun them during this cross-review.

Code and proof also correctly distinguish single-position marginal uniformity
from joint word uniformity: conjugation invariance makes each individual
symbol uniform, while F1 already shows this can coexist with a simple
word-level attack. F2's small diagnostic samples cannot establish security.

| Claim | Review disposition | Dependencies and limitations |
| --- | --- | --- |
| Complete succinct pair sampler | retain, proof/code reviewed | fixed full GL transvection labels; expected exact randomness |
| Product and length preservation | retain, proof/code reviewed | admitted lengths and F1 initialization |
| Exact kernel reversibility and uniform stationarity | retain, proof/code reviewed | exact uncapped pair refresh and specified transport |
| Strict approximation bound | retain, proof/code reviewed | fresh fair bits, cap d^2, polynomial m |
| GAP-F2 implies frozen-schedule/repeated-output bound | retain as conditional | GAP-F2 is unresolved |
| Growing-parameter irreducibility or gap | unresolved | finite connectivity does not prove either |
| Unconditional F2 computational/statistical security | unresolved | no proved forgetting bound or named assumption reduction |

No repair is requested for the reviewed F2 claims. The proper project-level
status is a correct implementable stationary candidate with an explicit
unproved mixing obligation. This reviewer recommends keeping that scope and
does not recommend promoting the sampler as secure.
