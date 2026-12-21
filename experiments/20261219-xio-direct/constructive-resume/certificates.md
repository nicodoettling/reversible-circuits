# Issuing one-sided certificates, then deleting decided addresses

21 December 2026, Role 2 on 146675c with the direct drafts.
[Plan](../plan.md), [checkpoint](certificate-checkpoint.md),
[leaf](four-stream.md), [two-hole proof](report.md). Author
proof. **Keep the comparison and the partial utility theorem.
Unrestricted B unresolved.** Separate [Q144 review](local-winners-audit.md).

I change both the data and the proof. There is no ciphertext
decryption sign to publish, no choice between two published
decryption keys, and no comparison of a noisy quantity together
with its error. The issuer solves zero constraints on the answer
table. All its choices, even which cells are repaired in the
clear, can be made from data already available on **both** sides
of an ordinary comparison. The proof of comparison below applies
on unrestricted inputs at the specified short price. The missing
estimate is on how many bits the certificates decide. I give
a nontrivial extra sufficient test using only *pairs of input
positions*, as well as an exact description of the stopping
sets for the algorithm. Neither is assumed.

**Preferred implementation: the fair variant in Section 2.**
It makes the pre-overflow comparison unconditional, with zero
gap for all keys and all tapes coupled identically. The masked
law is useful for proving coverage, not required for issuance.

Target: for every fixed polynomial source bound s(n), N=2^n,
positive NOT/CNOT/Toffoli on n wires, distinct wires, unordered
controls, rightmost acts first. Exact on every bounded fair tape,
same wires, time poly(N,s), public length Theta(N^(1-eps)), no
setup. Comparison of both entire outputs, including public data,
given both equivalent inputs even at unequal lengths, nonuniform
poly(N) tests and poly(N) fresh calls, negligible in N uniformly
over pairs. Not a uniform word law. This note addresses one
missing constructive part, not the whole theorem.

## 1. Parameters and masked algorithms

Use [the leaf](four-stream.md) with n/4<=h<=n-3,
a=floor(h/2), b=h-a, I=2^a, J=2^b, r=2^floor(b/4),
w=2^floor(b/2), L the least power of two >=J n^2, E=2^o(n)
the frame power of two, M=E L, u=4 E w. Thus a slot has u
input bits and M answer bits. Write F for the XOR of the
product of the first two streams and the last two streams,
over the binary field. Each stream concatenates E independent
length-L evaluations R on w bits apiece. Fix t>=1 bounding
the locality of the composed generator R, set D=4t. For
each m write J_m for the **set** of distinct input positions
read at m, in increasing order, of size <=D. Fold any repeated
positions into the truth table f_m on that set. All positions,
arities and truth tables are public and depend on no keys.

Use

    k=2^(2 floor(b/(256(D+1)))),    p=k^(-1/2),
    T=4(n+1),                       H=2^floor(b/4).

The construction uses T independent projections and at most
n rounds of deletion. H is the number of blocks of addresses,
not a new batch of rows. Fix any publicly computable map
c:[M]->[H], for example the first log2 H bits. It may depend
on the entire public template, but here take it before the
random draws. Use fixed padding for every slot and every step.

In a real call let S be the concatenation of the r given
u-bit strings. Put Y_i=F(S_i). In a simulated call replace
the selected slot by an independent uniform u-bit string d;
use this modified concatenation as S. Set Y_i to the true
answers on the companions and to the supplied M-bit string on
the target. This includes arbitrary supplied strings. Draw U
uniform on M bits in Real. In Sim use U=Y_target+F(d).
Addition throughout is XOR.

For each projection l sample independently

    A_l : r u by k iid fair bits,       x_l : k iid fair bits,
    e_l : r u independent rate-p bits,
    B_l = S + A_l x_l + e_l.                                    (1)

The only first-stage fields are the arrays A_l,B_l and U.
This is the **flattened** mask: one secret for the entire input
array per projection. In contrast with [shares](../binary-route/shares.md)
Section 2, the variables in a public polynomial below do not
depend on the address. It would be wrong to use that section's
separate hidden column per input position in the price here.
There is not even an encrypted slot marker. U is an optional
basis function for every row, not gated by a secret bit.

Finish by the deterministic rule of Sections 3-4 on these
fields, Y and the public bounds, using neither S nor the
projection coins. Output the prescribed programs, including all
actions, table choices, constants, and U. The comparison even
allows retaining all first-stage fields. No Y is separately
released. The algorithms use only bounded fair bits: p is dyadic
and all generator calls have fixed lengths.

## 2. Whole-publication comparison (proved)

Use exactly the ordinary comparisons of [Q8 Section 1](
../sparse-transfer.md) and [Q9 Section 2](../common-affine.md):

* Binary decision LPN at dimension k, rate 1/sqrt(k), r u
  samples, uniform matrix, independent uniform secret, iid
  Bernoulli errors versus independent fair responses. Write
  eps_L for the gap at the enlarged nonuniform sizes.
* Uniformly constructible Boolean local generator with fixed
  polynomial stretch as in [Jain, Lin and Sahai, Definition
  3.3](https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14).
  Use eta_R for the sum of the ordinary Boolean gaps through the
  fixed composition to length L, including truncation. For
  stretch >=w^(1+tau), use a fixed number j with (1+tau)^j>5
  as in the leaf. The only fresh generator call replaced below
  is used solely through its output.

The rate and uniform-secret syntax are those in Q8, citing
[Low Noise LPN, Definition 1(3)](https://eprint.iacr.org/2015/013.pdf#page=6);
use the ordinary polynomial sample and nonuniform size quantifiers,
not a statement just at one numerical dimension in Q8. Here
r u=2^(3b/4+o(n))<=M and k=2^(b/(128(D+1))+O(1)).
Thus r u and every enlarged poly(N) size are polynomial in k,
and k,w grow as positive fixed powers of N up to rounding.
Only the explicitly quantified gaps are used, not a transfer
from some other noise law or security regime.

For **fixed** original keys and index, the gap given all
original keys and that index, with the actual Y in Sim, is at most

    beta <= 2 T eps_L + E eta_R.                                (2)

Indeed replace B_l on either side by independent fair strings,
one entire vector at a time, adding the chosen S to the ordinary
response. Generate all other copies, the companions, any dummy,
the actual U and the rest of the publication by the stated rules.
No other operation needs the challenge secret or error. This
works even if Y itself is given to the final test. Once all
responses are uniform, d occurs only in U. Replace the last
independent pad of d, block by block, by fair bits. The two
experiments are identical, including every query that the
deterministic rule makes on Y. No conditional comparison on
success, auxiliary assumption about a joint bank, or assumption
on the selected linear systems enters. The test sizes include
bounded generation, elimination, all companion and public data
and the subsequent deterministic processing. If the ordinary
gaps are negligible at those sizes, so is (2).

**Fair variant.** In both algorithms generate Y as before (for
Sim, the supplied table and the answers of the companions).
Discard the modified S, the dummy d and every use of (1). Just
draw A_l,B_l and U as independent fair arrays of their specified
sizes. Equivalently, accept *only* Y and the public dimensions
as inputs. Run exactly the same deletion and certificate printer.
Couple all these fair arrays identically. Whenever the Y's
agree the entire publications are literally equal on this
coupling, including uncovered-address choices, overrides,
unused data and program syntax. This requires neither decision
LPN nor a generator comparison, even for joint publication of
all slots with arbitrary correlations in the answers. It is
also possible to fix the arrays by any deterministic rule on Y
for this conclusion alone, not for the coverage bound below.

For utility alone let P_mask and P_fair denote the probabilities
of exceeding any fixed pre-normalization error count in one real
slot. For each fixed input and slot,

    P_fair <= P_mask + T eps_L.                                 (2a)

Use the Real side of the proof of (2) only, with the bounded
computation of the count as postprocessing, including Y.
U is already uniform. Thus even the masked Sim and the generator
term E eta_R can be omitted from this leaf argument. The
separate higher-level generator uses are unchanged. Formula
(2a) is optional: (5) below with independent fair data is a
direct description of the fair issuer's utility. One cannot
use (1)'s sparse-hit reasoning directly on those fair data.

The proof uses the actual table only **at compilation**. For
example deciding which equations to impose from the simulated
slot's supplied string is legitimate; putting that string in the
word for free is not. In particular (2) also holds for a total
rule that never decides a bit. The reason for the next steps is
utility.

## 3. Public spaces and elimination

For a fixed slot i write a_{m,j} for the indicator that input
position j occurs in J_m, j=1,...,u, and put a_{m,0}=1.
These are **global** functions. For a projection l form the
multilinear polynomial in k Boolean variables z

    P_l(m,z) = f_m( (B_l[i,j]+A_l[i,j,:] z)_(j in J_m) )
             = sum_{|S|<=D} h_{l,S}(m) z_S,                    (3)

where z_S is a squarefree product; i is suppressed. Include
the constant term. At issuer time this is elementary binary
polynomial arithmetic modulo z_j^2=z_j. Let V_i be the span,
as M-vectors, of

    1[c(m)=b0] a_{m,j} h(m)
        for b0 in [H], 0<=j<=u,
        h in {1,U} union {h_{l,S} : l<=T, |S|<=D}.             (4)

Block and feature dependencies, duplicates and zero columns
cause no problem. The whole (4) is public from the first stage.
The product with a_{m,j} is important; Section 5 uses it to
remove the effect of *all* singleton errors on a block at once.

Begin with all addresses live. In one round, for each bit
v=0,1 take the subspace of V_i constrained to be **zero on all
live m with Y_i(m)!=v**. This is just a homogeneous system on
the formal coefficient list. Obtain a basis in a fixed order
by elimination. A live m is covered for v iff evaluation at m
is nonzero on this subspace. This test is performed on the
basis, not by guessing a representation of Y_i. In particular
a live address can never be covered for both bits. Delete every
covered address, recording its bit. Do n rounds, padding after
stabilization.

One need not print the whole basis. For a fixed round and bit
one vector can cover at least half the currently uncovered
coverable addresses: uniform binary basis coefficients yield a
fair bit at each such address. Deterministically fix the
coefficients one by one to maximize conditional expected
count, ties to zero. A coordinate with an unassigned nonzero
coefficient still contributes 1/2, and all others have known
contributions. Repeat on the still uncovered coverable subset.
With ceil(log2(M+1))+1 vectors, padded with zeros, the same
union is obtained on every live address. This is a joint fixed
choice of **coefficients**, not of their M-entry evaluations.

The program tests the OR for each round and bit. Use the first
round having any nonzero, returning its indicated bit. Later
rounds need not vanish on a deleted address. Return zero if no
round applies. The reader need not be given any deletion list
or even the number of nonempty rounds. At the end compute the
list of still-live ones in increasing order and override to one
on up to floor(M^(7/8)) of them, with a fixed padded offset and
live-flag format. This optional last repair is also common
postprocessing in (2). All assigned answers are exact, even on
inconsistent first-stage data.

An exact stopping criterion is useful. Write phi_m for the
column of (4) at m. In one update on live set X the survivors
are precisely

    m in X with phi_m in span{phi_q : q in X, Y_i(q)!=Y_i(m)}.  (5)

This follows by extending a basis of the indicated span by
phi_m when it lies outside and selecting the corresponding
dual functional. A nonempty fixed set therefore has its two
color classes spanning the **same** space. Conversely every
such subset of the original addresses survives every round,
by monotonicity. There is no assumption of convergence in n
rounds. For the actual n-round algorithm the number of errors
is exactly the excess over the repair cap of the surviving
one-count, if positive. This measures a public combinatorial
quantity, not correctness of the private evaluations in (3).

## 4. Paying for the entire program

Put K=sum_{j=0}^D binom(k,j)<=(1+k)^D. There are at most
H(u+1)(2+T K) formal coefficients per vector. It would be
too expensive to charge a fresh u-position lookup **inside**
each j term in (4). Instead for each h first compute

    lambda_h(m)=sum_{b0,j} coeff[b0,j,h] 1[c(m)=b0] a_{m,j}.

Each summand uses one global indicator and a per-slot bit.
Evaluate lambda_h times h once. In particular U occurs in
only one product per vector, outside every long parity.
This also accounts for the zeros and all row-dependent
choices, with a common layout.

Each h_{l,S} costs O_D((u+1) poly(n)) global options as follows.
Take the fixed arity ANF of f_m, whose coefficients and position
selectors are global. Within one ANF monomial choose, for each
affine factor, its constant or one variable from S. Keep choices
whose union of variables is exactly S. There are at most
2^D(D+1)^D choices, covering repeated variables in the product.
Each selected coefficient is B_l[i,j] or A_l[i,j,s] for a
publicly requested input index j, obtainable by a scan of all
u positions with disjoint global tests and row-constant actions.
Use fixed dummy positions for lower arities. These are formal
coefficients of the public polynomial, not evaluations at x_l.

For long binary sums use the whole-product involution conversion
of [shares Section 6](../binary-route/shares.md). Explicitly,
conjugates of a fixed five-cycle generate A5 by simplicity,
so a true cycle and its conjugated copies can implement a fixed
double transposition, and identity stays identity. Concatenate
to add modulo two, and use two conjugated copies of the resulting
involution to get the designated five-cycle. For AND use the
fixed five-cycle commutator with either input false giving
identity; NOT uses inversion and a fixed cycle. Constant levels
therefore cost constant duplication, not a power of k or u.
ORs over the polynomially many vectors, the first-round rule
and fixed-width address comparisons have depth O(log n) over
those products with polynomial duplication. The repair list
uses disjoint equality tests and one parity, not a balanced
commutator OR over its entire length.

Thus the total physical options, including all copies, are

    global <= poly_D(n) [ H(u+1)(2+T K) + M^(7/8) ],
    batch  <= poly_D(n).

Here (1+k)^D<=2^(b/128+O_D(1)), so the first term before
repair is <=2^((3/4+1/128)b+o(n)). The global and batch caps
M^(7/8) 2^o(n), M^(1/8) 2^o(n) of the leaf hold. Even retaining
the explicit first-stage fields costs T r u(k+1)+M bits per
batch. Across all slots each coefficient is charged as an action
choice, not a free preprocessed table. Dense instances of (3)-(5)
are only computed by the issuer. All operations have polynomial
bit cost in N, including recomputing the systems n times. No
basis elements are implicitly read from an external setup.

## 5. A coverage proof, and its limit

On a real endpoint fix **any** input S, not necessarily
independent keys. For a single slot and projection let Z_l be
the set of its input positions hit by e_l. Then

    P_l(m,x_l)=f_m((S_i+e_l[i,:])|_{J_m}).

This identity is used only for existence in a space. For
v=Y_i(m) and a live set X containing m, in its block consider

    W = {q in X : c(q)=c(m), Y_i(q)!=v, P_l(q,x_l)=v}.

Let a_q=(1,1_{J_q}) include the constant coordinate. If
P_l(m,x_l)=v and a_m is outside the span of the a_q for q in W,
the round decides m. Indeed choose lambda with lambda.a_m=1
and lambda.a_q=0 on W. The function

    1[c=c(m)] (lambda.a) (1+v+P_l(.,x_l))                       (6)

lies in (4) and is one at m and zero on every live opposite
address. This is a witness for the proof, **not** a certificate
sent by the printer. For example even if two different
projections have very different wrong cells, the printer uses
only the common zero equations of Section 3.

Here is a sufficient criterion for (6) that eliminates all
singletons at once. If J_m misses Z_l, let lambda.a_q equal

    1 + |J_q intersect Z_l| mod 2.

This is one at m, and zero on every address with an odd number
of hits. An address of W has at least one hit. So the proof
works whenever there is no **positive even** hit count in W.
In particular it works if no pair of distinct hit positions is
ever co-read in the block. The price did not include a table
of all pairs. The constant term in the locator matters even
if the actual key is zero.

Write G_b0 for the graph on the u positions containing the
unordered pairs co-read at least once in block b0. For any set
C of positions, the probability of failing this sufficient
test at m in one projection is at most

    d_m(C)= |J_m union C| p + |edges(G_{c(m)} minus C)| p^2,   (7)

where minus deletes the vertices. Indeed exclude hits on the
union and either endpoint pair simultaneously hit among the
remaining edges. Distinct indices have independent noises.
No independence between addresses is needed. This counts a
pair once, even if it recurs at every address in a block.
One can also replace the last term by exact probabilities of
hits in the known local truth tables in a union bound, using
only *false positives for this bit*. For example, an affine
parity of all positions in J_q cannot be wrong on any positive
even hit count. Such a q may be omitted from that pair graph.

Put d_m=min(1,min_C d_m(C)); the minimum is purely an upper
bound and need not be computed. Since the T projections are
independent conditional on S and c, the probability m survives
even the **first** round is <=d_m^T. For each fixed slot the
probability of any undecided answer outside a chosen exceptional
set B is <=sum_{m notin B} d_m^T. In particular if at most
floor(M^(7/8)) addresses have d_m>1/2, the repair gives an
entirely correct real slot except with probability <=M 2^(-T).
This tends to zero, sufficient for the constant utility target.
The result holds for arbitrary template lists obeying the count;
it is **not** an assertion that the generator has this property.
One may take C empty, or cover many recurring pairs by a few
high-incidence vertices. This is only a sufficient theorem about
the proof at the real endpoint, not a premise on an ordinary
comparison.

A stronger version of (6) gives a way to use information across
rounds. For simultaneous survival through a round, for every
projection l where the prediction at m is right, there must be
an **odd** subset W' of W with

    symmetric difference_{q in W'} J_q = J_m.                   (8)

Indeed this is precisely membership of a_m in the span there.
In addition, if J_m misses Z_l this subset must contain an
address with at least two hits: otherwise each of its members
contributes one hit, but the total number of hits in the subset
is even by (8). All members must themselves have survived the
preceding rounds. Thus one may start with all addresses and
discard whenever (8) fails for any correct projection. This
gives supersets of the actual live sets, by induction. It does
not require (8) for a projection wrong at m. This deletion rule
for analysis uses actual errors and is not run in either issuer.

Two checks on the distinction:

* If a block uses no private input positions, (6) works with the
  constant locator. Repeated occurrences of a position do not
  produce independent hits; the set and folded truth table in
  Section 1 take care of this case.
* On two positions, take one block with sets empty, {1}, {2},
  {1,2}. Use constant one on the empty set and OR on each
  nonempty set. At S_i=00 with both bits hit, all three nonempty
  sets are false positives for bit one. Their augmented
  incidence vectors sum to the empty set's vector. Every
  affine incidence locator vanishing on those three must
  vanish on the desired empty-set address too. This checks
  the limit of **one witness family (6)**. It is not a failure
  theorem about the full space or the printed construction.

With unrestricted incidences I obtain only

    |edges(G_b0)| <= min(binom(u,2), binom(D,2) |c^(-1)(b0)|).

For equal blocks |c^(-1)(b0)|=M/H and (M/H)/k grows as a
positive power. Consequently (7) with these counts does not
give even the needed first-round constant. Nor have I bounded
the iterated (8) sets for arbitrary incidences. To allow larger
locator families one can replace the singleton indicators in
(4) by any fixed list of global functions at the same counted
price. Merely adding the whole pair incidence list would
give up the stated menu bound.

## 6. Handoff and first gap

Let d0=2 max(1,t), B0=2^(2d0+1)-1, P0=5B0,
C0=2^(10 P0+30), and R0=floor(M^(7/8)). The first open
estimate for this particular construction is

    Pr[ number of surviving ones at round n > 2 R0 ]
        <= 1/(16 C0) eventually,                               (9)

for the actual fresh fair call, iid keys and independent
uniform slot of the leaf. The event is defined using (5)
and the actual public space, not the larger witness-only
survivor sets of (8). It has no cryptographic test in its
definition. Showing (9) is a mathematical task, **not an
additional premise**. Section 5 and (2a) give a sufficient case:
M 2^(-T) + T eps_L tends to zero under the ordinary bound,
including the factor E, hence is below the stated constant
eventually. The fixed-degree generator
interface does not supply the required incidence estimate.
In particular I have not obtained (9) for the unrestricted
route.

The threshold 2 R0 includes the **internal**, compared R0
repairs in Section 3. Use a second list of length R0 for
the normalization in [the two-hole proof Section 2](report.md).
With a genuine supplied answer, these additional corrections
are computed by common postprocessing too. On excess replace by
the clear input evaluation in the honest branch as in that proof.
This gives exactness on every tape regardless of (9), but even
the identical coupling **does not** give the comparison of this
clear overflow. The error allowance of that proof needs (9);
beta=0 for the fair variant before that step. The simulations
remain bounded and total on arbitrary
supplied strings; they never need an input spelling of the
selected table.

For clarity, the following is conditional accounting, not an
extra application of (2) to unproved utility. The unchanged
[four-stream](four-stream.md) and [two-hole](report.md) proofs
would give, with the two repair lists and all physical copies,

    scalar length <= 2^o(n) [(I+J) M^(7/8)
                             + (I/r)(r+J) M^(1/8)]
                  <= 2^(h-b/8+o(n)).

The factor E and restriction to the actual frame representatives
are as there; before restriction the **whole** M-bit table
is compared. This leaves xi=1/32 in the scalar estimate.
The separate [array](../binary-route/array.md) and
[outer](../review-q9-q11/outer.md) dependencies, checked at
interface scope in [tracks Section 8](tracks.md), are unchanged.
They include the independent ordinary decision LWE term at
dimension n^c for the fixed sufficiently large c>=3, bit width
ell=2 ceil(n^4/2), modulus 2^ell, (n^c+1)ell+4n^2 samples,
uniform matrix and secret and integer errors proportional to
exp(-pi z^2/n^(2c)), with negligible-in-N gap at enlarged
poly(N) sizes, and the full-permutation shuffle estimate cited
there. Neither is used in Sections 1-5.

The resulting *conditional* saving would be
eps=xi/[144(8+xi)]. Use Lout=2^floor((1-eps)n) symbols, or
floor(Lout/g) symbols with g=2+3 ceil(log2(n+1)) label bits
for a serialized target. Fixed bounds use s(n), not either
actual input length. Verify before release and pad the actual
surplus, eventually at least six, with doubled NOTs after
first using X_a CX_ab X_a CX_ab X_b for odd surplus (a controls).
For fixed small n>=2 use the common shortest representative
with fixed ties, pad to s(n)+6; n=0 empty, n=1 needs endpoint
parity. Small leaf sizes can print the answer table directly.
All generation, verification, instructions and word assembly
use bounded poly(N,s) work and no additional wires. Only a
whole-output comparison including shared data would telescope
over poly(N) fresh calls with both spellings supplied. The
auxiliary records need not be separately transmitted to run
the compiled word.

**Verdict.** This is a joint issuer and simulator with a proved
short complete-view comparison prior to overflow, and an exact
soundness and deletion calculation. It does not show enough
addresses are decided for unrestricted B. No experiment,
security test or additional assumption.
