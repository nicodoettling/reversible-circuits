# Bounded local-rewrite search and its sampler map

Status: **definitions and elementary equivalence proved; hardness conjectured
and unvalidated.** Parameters are frozen in plan.md. This note does not assume
that the compact chain mixes or that its component is the whole identity fiber.

## The public relation

The security parameter is the wire count n>=4. Let S_n be the distinct NCT
alphabet, m=2n^2, h=n^2, T=m^2, and t=floor(m/16). Encode each gate by an
index in [d], d=(n^3-n^2+2n)/2. Use rightmost-first composition. Let B_m be
the literal length-m palindrome set. All its members compute identity.

A local instruction is a hold or (i,r,v), with r in {2,3,4,5}, a valid
nonwrapping window starting at i, and v in S_n^r having the same product as
the current block. The published sampler chooses these instructions using
the exact half-lazy heat-bath law in plan.md. Legal certificates need not
have the probabilities of the actual sampled instructions.

For an observed length-m word Y and budget t_0, define

    R_n,t_0(Y; B,H)=1

if B is in B_m, H is a legal history of at most T local instructions, and
its endpoint W satisfies d_H(W,Y)<=t_0. The clean relation has t_0=0.
Lengths and alphabet membership are part of verification. No shorter empty
identity circuit or unrelated semantic proof is an accepted certificate.

The clean distribution samples B uniformly and W from K^T(B,.). The noisy
distribution then samples a uniform t-subset of positions and independently
replaces its gates by uniform S_n instructions. Replacements can coincide.
The attacker receives n and the complete W or Y, not the sampled B,H or
fault locations. Public algorithms, schedules and the alphabet are known.

**Frozen clean assumption candidate:** for every classical probabilistic
polynomial-time A, Pr[R_n,0(W;A(n,W))=1] is negligible in n.

**Frozen noisy assumption candidate:** the analogous probability for
R_n,t(Y;A(n,Y)) is negligible. These are separate candidates; no equivalence
or monotonic improvement from adding noise is asserted.

The probability includes all sampler and attacker randomness. Negligible
means that for every positive constant c it is at most n^-c for all
sufficiently large n. There is no claim against quantum adversaries or
nonuniform circuits without changing these quantifiers explicitly.

## Polynomial verification and sampling

Each old/new r-gate pair touches at most 6r<=30 distinct wires, so its
equality can be decided on that constant-sized truth table. There is no
need to evaluate all 2^n inputs of the full circuit. Verification costs
poly(n,m,T), with a large fixed constant. Enumerating all d^r replacements
and testing this equality constructs a complete ordered fiber in polynomial
time in n for fixed r<=5. This is a conservative complexity statement,
not an efficient practical sampler claim.

Uniform choice from a nonempty fiber of size M<=d^5 can be performed exactly
with rejection sampling using ceil(log_2 M) bits per attempt. Exact sampling
has expected-polynomial runtime. There are polynomially many uniform draws
for seed gates, windows, fibers and optional corruption. A conservative bound
on their number is Q=h+4T+2t+1. A fixed-length sampler tape can allocate
R=n+ceil(log_2 Q)+40 attempts to each draw; the union bound gives total
failure probability at most Q 2^-R <= 2^(-n-40). This keeps the approximation
small even at the finite test sizes. Draws with M=1 require no bits. Reserve fixed maximum-sized
slots, ignore unused bits and use the minimum needed prefix in each attempt.

Corruption positions can be chosen by a partial Fisher-Yates shuffle, giving
a uniform t-subset and a polynomial-time encoding of any desired ordered
list of t distinct positions. Each replacement is drawn uniformly from S_n.

## Equivalence with inversion of an explicit sampler map

Let F_n be the deterministic map from a uniformly random fixed-length tape
to the preceding sampler output. On success it outputs (1,Y); on exhaustion
of any rejection budget it outputs a distinct fixed abort value (0,0...0).
The leading tag is essential: an abort tape cannot be a preimage of a valid
challenge. Choose a polynomial output padding convention. The input length
is polynomial in n; the description of F_n is public and polynomial-time
computable by the preceding fiber-enumeration algorithm.

**Proved:** an inverter for F_n with nonnegligible success gives a successful
algorithm for the corresponding bounded-history relation, and conversely,
up to the negligible sampler-truncation error.

Forward direction: on a successful tagged challenge, a valid preimage tape
replays to a palindrome, legal history and, in the noisy case, a corruption
of at most t coordinates. Reading these instructions yields an accepted
relation witness. Abort challenges have negligible measure. Couple the
truncated and exact generators until the first exhausted draw; their output
distributions differ by at most that negligible probability.

Reverse direction: given any accepted (B,H), pad H with holds to length T.
For each nontrivial local instruction enumerate the current block's complete
fiber, locate the desired replacement's rank, and encode that rank as the
first accepted draw in its reserved tape slot. Encode each seed gate, length,
window and laziness choice likewise. Every legal transition has positive
kernel probability, so this always has a supported encoding. All unused
attempt slots can contain zeros.

In the noisy case let W be the certificate endpoint. Choose any size-t
superset of the coordinates where W differs from Y. At each selected
coordinate encode Y's gate, including at the extra positions where it agrees
with W. Thus a distance-at-most-t witness always extends to an exactly-t-marked
corruption tape. Encode its partial-shuffle choices and replacement indices.
The resulting tape maps exactly to (1,Y) in polynomial time.

Consequently this is a concrete family of candidate one-way functions whose
inversion relation explicitly includes our local rewrites. The equivalence
does not prove that the functions are one-way. Recovering the original tape
is unnecessary throughout. Highly improbable but valid alternative tapes
count as successful inversions, which is why the easy noise and routing
attacks must be retained.

## Relation to the research results

Forward rapid mixing alone supplies no conditioned history for a particular
input. A bounded constructive route to any palindrome does supply a witness.
No congestion bound is needed to break this search problem; the runtime and
certificate length are the relevant quantities. Conversely, an inability
to prove mixing supplies no evidence for computational hardness.

All clean outputs compute identity, so sign, cycle type, fixed points and
any semantic character of the complete clean permutation are identical.
Those invariants may help repair noisy outputs, but semantic identity of a
repair does not supply the required local history. Syntax and short relation
structure are therefore central attack surfaces.

Boundary cases outside the frozen schedule remain instructive: m=0 is
trivial; m=2 is already a doubled gate; constant m or constant T admits
polynomial enumeration; t>=m/2 permits zero-step palindrome repair. The
new attack pass checks stronger nearby-noise and constructive-routing
exclusions separately. No global NCT word problem or coNP-hardness theorem
is imported as average-case security evidence.
