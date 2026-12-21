# Q154: a slope-free auxiliary mask and a five-state implementation

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q154](../sparse-columns.md), [contract](../plan.md),
[leaf](four-stream.md). Author calculation. **Partial.**
The offset DDH change can be made with the aggregate error
in the second plaintext column and **no slope** in the first.
It leaves one mask translation, not two plaintext changes.
An exact removal rule and a restricted statistical version
are below. I cannot yet meet both prices unconditionally.
Section 5 separately prices the reader, for a specific ordinary
multiplicative-group representation and adjusted parameters.

## 1. Inputs and matched field

Use Q154's H,L_i,Y_i,E_i on each projection. In particular
f_m is multilinear on input positions, but the expansion after
B_i-A z has ordinary degree <=D in z, with repeated powers:
K=binom(k+D,D), d=rK. L_i H=Y_i+E_i, and a hit means a
trigger, not necessarily a nonzero value. In a proof conditional
on the genuine masks every E_i is known in the DDH step.

Use exactly ordinary DDH of [Q62 Section 1](../grid-translation.md)
at the chosen public parameters and the decision comparison over
the **same** prime p with k uniform secret coordinates, u samples,
matrix entries uniform, independent triggers of probability
delta=k^(-1/2), uniform replacement values in F_p. The latter
distribution is [LPN over large fields, page 5 of the PDF](
https://arxiv.org/pdf/2008.09317#page=5), transposed, with
exponent 1/2. Only that displayed definition is used. It is
not the binary premise or a theorem relating the two. Here
log2 p is poly(n), at least n^2, thus subexponential in k,
and u is polynomial in k. Carry gaps eps_D and eps_F for
the indicated nonuniform poly(N) sizes including all work,
negligible in N for the conditional use. Require the field
comparison uniformly over the allowed primes, with independent
public metadata fixed as advice if necessary. Neither gap is
for any extra disclosure of a projection secret or support.

## 2. A concrete asymmetric issuer

Drop the projection index for now. Take arbitrary auxiliary
randomness independent of the slope a, the b_i and the two
uniform row masks P,Q. In particular allow an additive
plaintext mask R in F_p^M produced using the genuine private
slot data. The producer for its replacement after omission
is specified separately. Define S=sum_i E_i. Real issues

    [b_i], [c_i], [Z_i]=[L_i + b_i P + c_i Q],  c_i=a b_i,
    C0=P H + R,       C1=Q H + S.                              (D1)

Include A,B as usual. Do not separately retain R, S, L_i,
the slope, the projection witnesses or the source keys.
For now take R=0, or independent uniform coordinates on
a chosen erasure set and zero elsewhere. Read as in (154.2);
the honest exponent is

    Y_i + E_i - b_i (R + a S).                                 (D2)

In particular **one** jointly clean projection with R_m=0
reads every row correctly there. The exposure of arbitrary
field readings on hits is handled by repetition, not by
assuming they are small.

Change only c_t to a b_t+1 including inside [Z_t]. The
DDH reduction uses [a],[b_t],[z] with [c_t]=[z+j] for
j=0,1. It samples all other b_i and computes [a b_i]
from [a]. It knows L,P,Q,R,S and produces both columns
in plaintext. All row elements use powers of group elements
by known scalars. At uniform z the two laws coincide,
including every group and plaintext entry. Cost <=2 eps_D.
Repeat for all projections without ever using scalar a
at the challenge projection.

At the changed tag take W=P+aQ, Q'=Q+L_t. This is a
bijection of two independent uniform rows at fixed private
data, a and b. Now exactly

    Z_i = L_i + b_i W   (i!=t),         Z_t=Q'+b_t W,
    C1 = Q' H - Y_t + S_minus,         S_minus=sum_{i!=t} E_i,
    C0 = (W-a Q')H + a Y_t + R + a E_t.                         (D3)

This separates the only remaining use of the missing private
data into **R+a E_t**. After this point the actual sampler
knows a, since it is no longer implementing the DDH challenge.
For a Sim mask R_minus computable without the t key or t
projection coins replace the last sum by R_minus. Sim uses
(D3) with that replacement, direct independent W,Q', and
the true companion projections. At t use fair B_t. The
ordinary change at t supplies the common A and the response
translated by s_t. Every companion can be generated with
this A and its private coins. S_minus needs none of the t
coins. This works one projection at a time even with joint
postprocessing including verification against all Y.

Let tau be the mean conditional total variation between
the *entire random mask arrays* R+a E_t and R_minus in
the matched generation before erasing t. It is sufficient
to condition on all genuine masks, a,b, inputs and any
shared choices other than the auxiliary mask randomness.
It is also sufficient to exhibit a coupling. The conditional
formula is an analysis tool, not an instruction to Sim.
For m0 projections, with gamma the genuine chance of any
wrong cell after majority and before the exact Real fallback,
the complete leaf gap is at most

    2 m0 eps_D + m0 eps_F + tau + gamma + tau_draw.              (D4)

Only the one-sided genuine fallback is charged. The
comparison includes all retained fields and instructions,
including any result of checking or correcting readings.
As in Q154 use ceil(log2 p)+2n^2 bits reduced modulo p for
each field draw. Over polynomially many uses, including
hybrids implemented with bounded coins, tau_draw is at most
poly(N) 2^(-2n^2).

For contrast, the proposed C0=P H-a S makes the last
sum in (D3) equal to -a S_minus immediately, but the DDH
reduction would then require the plaintext multiple a S.
Adding a coefficient direction D' with D'H=S and changing
P and Q to absorb the columns introduces an offset-dependent
multiple of D' in the encoded t row, as noted in Q154.
I am not using that substitution as a DDH simulation.

## 3. Exact auxiliary masks and the price left to pay

Take an erasure set V in each projection. Draw R uniformly
on the coordinate subspace supported on V. If in the matched
coupling Sim can generate the same sets V without any t coins,
and supp E_t is contained in V in every projection, then
R+a E_t is exactly uniform on the same spaces. No value of
S needs to be simulated at the ordinary step. More generally
pay the probability of unequal sets or uncovered t sites.
For arbitrary (possibly dense) auxiliary linear spaces one
can use exactly the same proof with membership replacing
support containment; utility must then be checked separately.

A direct fully specified pair takes V in Real to be all
addresses with at least one trigger at any slot, and V_minus
in Sim to be the corresponding union at the other slots.
One can also include the same independent preselected erasures
on both sides. Without those, for independent projections and
q=rD delta,

    gamma <= r M 2^m0 q^ceil(m0/2),
    tau <= Pr[at some projection and m only slot t is hit].

The first inequality uses the probability of no joint clean
majority at a fixed address and then a union bound. The
second is valid even when a hit evaluates to zero. A
multiplicity-two coverage rule would suffice but is not
provided by the independent sampling. This is an actual
DDH transition and a one-sided ordinary simulation except
for the displayed joint charge; it is not a new assumption
that the charge is small.

At the other extreme R uniform on all M coordinates gives
tau=0 with genuinely unconditional removal of the projection
dependence at t, but (D2) no longer proves utility. With
no mask at all (D2) proves utility, not the small tau.
These endpoints have the same prices. The masks themselves
are never sent to the reader.

## 4. A less literal erasure rule by quotienting the mask

An additional deterministic variant is to restore a *common
projection of the auxiliary noise* instead of setting its
unprotected entries to zero. Fix any common linear map
B0:F_p^M -> F_p^M, computable from H or other fields that
are **also** available at omission. In Real use R=R0+B0 G
where G is uniform and R0 has the sparse law just described.
In Sim use the same subspace plus the corresponding R0_minus.
When the two erasure sets match, the exact condition becomes

    E_t in im B0 + span{unit_m:m in V}.                        (D5)

For application, restrict im B0 to functions that vanish
except on a set of small incidence or can be handled by the
following deterministic training. For example take a fixed
linear idempotent J on the address vectors with J C=C
for every row C of H, and B0=I-J. Apply J to the first
plaintext column **before release**. This kills B0 G,
and the exact requirement is then agreement of the translated
mask after J. In particular if R0=0 it suffices that J E_t=0.
One computes J by interpolation at a basis of feature columns.
This recovers the basis condition of Q154 in an auxiliary
form; the true added flexibility of (D5) would require a
different subspace compatible with (D2). Setting V small
does not by itself control J R0. I have no general estimate
meeting both costs for this variant.

## 5. Physical price for a modular multiplicative group

This addresses Q154 Section 5 independently of (D5). It
also works for (154.1)-(154.3) themselves. Specify the
ordinary DDH representation more narrowly: prime-order
subgroup of modular units modulo an integer m_G of poly(n)
bits, canonical residues, generator and uniformly bounded
polynomial public parameter lengths as in Q62. Use the
ordinary gap at that representation and size as a black
box. No arbitrary group-operation circuit is claimed to
have this implementation. In particular **do not** use
a pairing. The result is a price for this representation,
not an assertion about sampling or selecting a secure group.

Use [Hesse, Allender and Barrington, Corollary 6.3](
https://people.cs.rutgers.edu/~allender/papers/division.pdf#page=16),
division and iterated binary integer multiplication in FOM.
The iterated multiplication takes n' numbers of n' bits;
pad with ones and zeros in the bit strings as needed. Its
output has at most (n')^2 bits; division may be used at
this larger size to compute the quotient by m_G. Multiplying
back and subtracting gives the remainder. These are uniform
constant-depth polynomial-size threshold circuits for the
bit outputs, with the length variable n' here not necessarily
the wire count. We need **no** modular exponentiation theorem
on long exponents.

For explicit accounting fix any uniform implementations from
that corollary for iterated product followed by reduction,
including bit wiring. Fix integer H0>=1 so that the binary
AND/NOT depth after expansion is <=H0 log2(2s) for padded
input dimension s>=2. Such a constant is independent of the
wire count: for depth L and fan-in <=(2s)^c of the fixed
majority, AND, OR and NOT circuits, a sufficiently loose
choice is H0=1000(L+1)(c+1), increasing c to cover any
finite prefix and the final subtraction. In fact triples
of bits in equal weight columns reduce to a sum bit and
a carry in <=12 binary layers by XOR and majority. Group
whole rows in triples, reducing the row count j to
j-floor(j/3) until two remain in <=4 log2(2j) stages.
A parallel prefix carry and threshold comparison on their
O(log j) bits fit the same order. AND/OR can also be balanced
directly. The arithmetic circuitry is uniformly generated
in poly(s) time. Write C=4H0+20. The following adjustment
leaves ample slack:

    v=floor(b/(4096(C+1)(D+1))),  k=2^(8v),  delta=2^(-4v),
    r=2^(2v),   m0=2 n^2+1,  K=binom(k+D,D),  d=r K.

In particular m0 replaces the earlier exponential projection
count. For (D1) with literal erasures or R=0, q<=D 2^(-2v),
so the displayed gamma estimate is negligible in N. The
same conclusion holds for the direct reader of Q154 with
its individual error bound. Any new column routine must
price its own failure. This does not shrink the ambient
field to a small prime.

Separate the read into two modular products, as follows.

1. For the long row piece compute [Z_i H(m)]. Each scalar
   H_j(m) comes from an expansion of a constant-arity
   product, using the requested ordinary monomial exponents.
   In each affine factor select a constant or one of at
   most D relevant variables and require the **multiplicities**
   to match. Scan u possible positions with fixed global
   address tests and row-constant choices from A,B. Constant
   many operations on poly(n)-bit fields, including reduction
   mod p, have binary depth O_D(log n) above the lookups by
   the same arithmetic result. This portion uses **no batch
   lookup**. Row data may duplicate all A,B blocks at the
   paid locations.
2. In preprocessing, from each *issued group element* of the
   long row compute its powers with exponents 2^j for
   0<=j<ceil(log2 p) by repeated squaring modulo m_G. These
   are deterministic public row constants. Select each
   power or the identity using its corresponding bit of
   H_j(m) (feature and bit indices independent). Compute
   the modular product of d ceil(log2 p) selected residues
   using the preceding circuit with s<=d poly(n). Thus the
   binary depth above the position scans is at most
   H0 log2 d + O_D(log n). This uses no scalar logarithm
   of a group element.
3. Separately compute the powers of the **two tags** using
   their precomputed inverse powers of two and the two
   plaintext field lookups. This product has only poly(n)
   factors. Multiply the long result by it modulo m_G and
   compare the complete residue to the generator. Combining
   the m0 Boolean results by strict majority costs O(log n)
   additional binary depth. In particular no bit of either
   batch table occurs under the long product computation.

By the whole-product five-state conversion of
[certificates Section 4](certificates.md) and [Q94 Section
2](../phase-contrasts.md), binary depth L' costs at most
O(4^L') copies at each leaf level when unfolded, with
constants and inverses accounted for. The global options
and batch options for the full program are therefore

    global  <= poly_D(n)[d^C (u+1) + M^(7/8)],
    batch   <= poly_D(n).

Here global includes the clear choice, all tag and group
bits as row-constant actions, disabled positions and the
leaf normalization list. Polynomial overhead covers m0
copies. The long expansion affects only global actions.
In addition the raw selected bank before deterministic
copies uses

    poly(n) [ u(k+r)+r(d+2)+M ]

bits, including A,B, all plaintext columns, group elements
and ordinary metadata. Any additional retained public
tables would have to be charged. In particular no dense
H table or mask R is printed. The full verification on r M
cells and all other generation uses bounded poly(N) work.

Since log2 d<=(8D+2)v+O_D(1), the first term in the
global count is <=2^(b/2+C(8D+2)v+o(n)), well within
M^(7/8) 2^o(n). As in [omission Section 9](omission.md)
the conditional scalar price including all copies becomes

    2^o(n)[(I+J) M^(7/8) + (I/r)(r+J)] <= 2^(h-v+o(n)).

This allows xi=1/(16384(C+1)(D+1)), with the conditional
outer eps=xi/[144(8+xi)] as in projected masks Section 8.
If the missing leaf estimate were obtained, the subsequent
two-hole and four-stream dependencies, including the ordinary
generator, array, ordinary LWE and analytic shuffle terms,
would still be required. The conditional length and finite
conventions of projected masks Section 8 use the full labels,
even and odd surplus identities, and fresh-call telescope
only after negligible comparison. No implication of those
steps is needed in (D1)-(D5).

**Scope and verdict.** The goal is comparison B for every
fixed polynomial source bound s(n), N=2^n, positive n-wire
NOT/CNOT/Toffoli with distinct wires and unordered controls,
rightmost first. Exact every tape, same n wires, bounded
poly(N,s(n)) time, no setup, length Theta(N^(1-eps)).
Give both equivalent spellings including unequal lengths,
all public fields and poly(N) fresh full words to nonuniform
poly(N) tests, negligible gap uniformly in N. Not a uniform
word law. The auxiliary mask resolves the unknown-scalar
*simulation* of the DDH transition but I have not shown
small tau together with small gamma for unrestricted
templates. At r=1 the sum S_minus is zero; (D3) retains
+a Y_t and +a E_t with these signs. At a=0 the translation
is zero, without needing any division. Repeated features
and constant functions require no interpolation rank
promise. All charges are for complete publications, not
security claims about the individual read tests.
