# Q181 audit and a parity synthesis without truncation

Role 2 on 146675c with direct drafts.
[Checkpoint](corrected-checkpoint.md), [Q181](../corrected-read.md),
[ordered flags](../discovery-resume/visit-module.md),
[Q178](../span-noise.md), [Q167](../direct-cross.md),
[contract](../plan.md). **Partial.** Sections 1-2 of Q181
check out as stated. I get a different use of even a single
successful forward relation: a common synthesis depending only
on the truth table and the **public** reading columns. This
changes both the success event and the comparison. One can
also correct on overlapping parts with unrelated powers and
with no good global list. The necessary coverage of unrestricted
inputs is still open. No additional premise is made.

B is for every fixed polynomial source bound on n wires, positive
NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), bounded poly(N=2^n) generation, exact same
permutation on every tape, same n wires, one common public
length Theta(N^(1-eps)), constant eps>0. Compare all public
data and the whole words given both equivalent inputs even
of unequal lengths under nonuniform poly(N) tests and poly(N)
fresh calls with negligible-in-N gap.

## 1. Audit of the supplied-coefficient rule

Use the Q181 parameters: n/4<=h<=n-3, M=2^h, scalar depth
floor(n/ceil(log2(n+2))^6), d=n^c for fixed integer c>=3,
l0=2 ceil(n^4/2), Z=2^l0, ell the largest odd integer at most
floor(l0/6), q=2^ell, m0=(d+1)ell, B=2^(n^2). Let Y be the
public binary M by w reading matrix, w<=2^floor(h/8), with
literal bit cost <=2^(h/4+o(n)) per column. Put U=col_R(Y).
All addresses have the same ordering on the two sides. Public
preprocessing can use the common truth table f, not a private
description-dependent choice of Y outside the ordinary track
changes. A dummy track needs only a public evaluation rule.

Write D=sum_a c_a h_a-sum_b u_b d_b for the actual integer
combination of forward witnesses in (181.1). On (181.2),

    Y D - Y t = S f + q b                                      (1)

over the integers, for some b. The sign of b is immaterial.
Here Y t is integral even though t need not be. If S is nonzero
mod q, nu=v_2(S)<ell. With m=2^(ell-1-nu) the product m S is
an odd multiple of q/2, including for negative S. Subtracting
floor(m t) in coefficient space therefore leaves the lift
Y(m t-floor(m t)), not m Y(t-floor(t)). This lift is integral,
is in U, and lies in [0,w] entrywise. Thus (181.3)-(181.4)
hold, and no coefficient height enters the read bound.

For the specified list the determinant exchange really tests
the full integral-pair criterion. Start with any integer
matrix whose columns are a rational basis of the homogeneous
solution space on (c,u), with t eliminated. If its column
rank is r>0 and the chosen r-row restriction is A, interpolation
of another row y uses y A^(-1). A reduced even denominator
means negative 2-valuation, and replacing that pivot row
multiplies the determinant by precisely this coefficient.
The absolute determinant can grow; the **integer valuation**
strictly decreases, and all minors remain minors of the fixed
original matrix. At termination normalization gives an
identity on the pivot rows and only odd denominators on the
other rows. Any integral solution has integral normalized
coordinates, its pivot entries. If every separately odd-cleared
column has signal zero mod q, multiplication by the product of
the clearing factors shows the same for every integral
solution. The zero space gives no nonzero signal. Redundant
columns, t nonunique and S<0 do not change this argument.
The equations and all minor bit bounds are polynomial in N
for the prescribed lists.

For the original Q181 issuance, on a two-genuine double success
the difference of the two integer errors is in U and has norm
<=2w, as used in Q178 (178.2). At failure the ordinary high
block is correct on every tape and does not have to satisfy
this span condition. Hence (181.5) follows including the union
failure probability, without conditioning either ordinary
challenge on success. Use a single deterministic pivot rule
and the actual same public Y on this comparison. The cap and
two-position public evaluation cost are necessary even if one
selected relation happens to be very short.

## 2. A transfer to one public parity condition

Define, for this fixed layout,

    L(Y)=U intersect Z^M,           C(Y)={z mod 2 : z in L(Y)}.

The following is about supplied identities and public integer
columns, not any procedure to obtain a hidden track key or
its errors. By (1), **any** valid signal certificate implies

    f mod 2 in C(Y).                                             (2)

In fact

    z=(Y D-Y t)/2^nu = (S/2^nu) f + 2^(ell-nu) b               (3)

is an integer vector in U with the required parity. No power
of an error operator, and no spanning assertion for the other
signals or for the other genuine position, enters (3).

Here is a converse with its exact scope. Given (2) and the
usual forward top-column identity Y h_top=(q/2) f+g mod q,
choose such a z. Then

    q b = Y h_top - (q/2) z - g

is an integral multiple of q entrywise. Allowing one freely
chosen lift of the zero witness, take G=-q b with d_G=0.
One has g-G=Y h_top-(q/2)z in U, signal q/2. This is a
legitimate (181.1) with arbitrary supplied lifts, **not**
a representation of -q b by the fixed V5 list. The direct
synthesis below needs neither that extra column nor an opening
of either track. In particular (2) can be used as a sufficient
condition in its own right even if the original list search
finds no relation.

**Public synthesis of a coefficient column.** Select independent
columns B0 of Y spanning U, rank r. Choose r independent rows
and use the Q181 row exchange on B0 to get an interpolation
matrix J with identity on the chosen rows I, all denominators
odd. At rank zero (2) means f=0 and the zero coefficient
suffices. Otherwise take a common positive odd denominator d0.
For any z supplied by (2), J z_I=z. Hence

    z*=d0 J f_I is integral,   z* = f mod 2.                    (4)

Indeed the integer matrix d0 J takes congruent inputs to
congruent outputs and d0 is odd. This argument also proves
that checking the parity of the explicitly constructed z*
at all addresses is sufficient and necessary for (2).
It does not presume that a particular integer vector outside
I is known. Every arithmetic input to (4) is public Y or
the supplied common answers. Choose a rational column a with
Y a=z* using just the selected public minor, padding by zeros.
Print the coefficient column

    H*=floor((q/2) a) mod q.                                   (5)

Its read Y H* has signal (q/2) f and error
-Y((q/2)a-floor((q/2)a)), of lift norm <=w. In contrast with
(181.3) the sign is negative because here the *signal*
rather than the error is rounded down. The open interval
(q/4,3q/4) is exact for large n. No real coefficients or
pivots enter the program. The common denominator can be
taken to divide the absolute determinant of the selected
minor, which is at most r! for binary data. Thus even
though the exact integer lifts may be tall, the generation
has polynomial bit cost. Applying (5) with canonical ties
to the same Y,f returns the identical column. It needs no
Q178 noise.

For a small arithmetic boundary, take the three columns of
the 3 by 3 matrix with zero diagonal and ones off diagonal.
Its determinant is two. The integer column (1,0,0)^tr
is in the saturated image although its parity is not a
binary combination of those columns. Its coefficient
representation is (-1,1,1)^tr/2. Formula (5) works without
requiring an odd denominator on a. The odd denominator in
(4) concerns **row interpolation**, not coefficient synthesis.

## 3. A direct finite-precision visit construction

There is a way to use the supplied powers and (V5) without
any sequence of powers of T. It allows unrelated local mixes
at different addresses, paid for through an explicit public
mask family. The useful freedom is **odd signal parity only
at the chosen precision**, rather than a constant integer
signal before the sum. All the following coefficient choices
are made using one genuine position in the proof. Only the
resulting public layout is needed for (4).

Take all first-block powers of the output and, for each
encrypted occurrence v, the visit matrix of (V2), always
with the root-first left-running convention. Use all powers
of its first block too. Write C_(a,b)(u,v) for the public
(V3) coefficient for visit output power b rather than only
b=0. The visit set is independent of that output power.
Use R_(a,t) of (181.6) and put

    r_t=sum_a e_a R_(a,t),
    D_b=sum_a e_a C_(a,b).

Thus the actual error of output t is F(r_t), and the visit
read at v,b has lift

    2^b rho_v + sum_u rho_u D_b(u,v).                          (6)

Here F is the visit sum in Q181 Section 3, not the public
truth table. These are forward integer equalities by the
path expansion. They use no inverse series.

For a concrete public dictionary P take the constants and
all individual signed bit planes of every scalar component
of the R and C arrays at either position, across all powers.
One can also include additional 2^o(n) public Boolean masks of
bit cost 2^o(n). Give the following columns in Y:

* For each p in P the output digits at every t times p, and
  the visit digits at every v,b times p, on both positions.
* All individual p and p p' for p,p' in P.

The visit part supplies (V5) at low power for the weight
supported on v with value p, and its version (6) at the
other powers. In the proof arbitrary integral combinations
may use

    c_t(z) = sum_p c_(t,p) p(z),
    w_(b,v)(z) = sum_p u_(b,v,p) p(z).

Define the scalar signal and occurrence-indexed discrepancy

    s = sum_t 2^t c_t,
    d = sum_t c_t r_t - sum_b (2^b w_b + D_b w_b).             (7)

Every entry d_v as an address function lies in U exactly,
since all products of mask pairs were paid for. The linear
combination of public-column witnesses, namely the sum of
the masked terminal witnesses minus the masked visit
witnesses, therefore has read

    s f + F(d)    mod q.                                       (8)

Here is a sufficient **local conservation** rule. Choose
any nu in 0,...,ell-1. Let Pnu=2^(nu+1). Require

    s(z)=2^nu mod Pnu for every z.                             (9)

Group occurrences by their actual visit predicates on this
position, identifying a predicate with its complement. Handle
constant predicates separately. For each nonconstant class
choose a representative orientation and require

    sum_{v in class} sign_v d_v(z)=0 mod Pnu    for every z,   (10)

with + for the representative predicate and - for its
complement. The grouping can use the supplied genuine
description's forward Boolean evaluations; it has no effect
on the public dictionary. One can in addition split each
test over a public partition, provided masks for the parts
and the products needed for the following U term are included.

To verify the rule, write rho_v=1-rho for the complemented
members. Their constant terms and the true constant visits
give a single column u in U, a sum of the corresponding d_v.
The rest of F(d) consists of rho times the signed row sums
and is therefore zero mod Pnu. With H the aggregate witness,

    Y H - u = 2^nu f + Pnu t0

over the integers. This proves (2) by division by 2^nu.
Equivalently multiply (8) by 2^(ell-1-nu) and correct u as
in Q181. The proof does **not** insist on producing the same
integer coefficient at each address before that final scaling.
It also does not require the residual multiples of Pnu to be
in U. In particular with w_b=0 for b>0 this uses precisely
low (V5) reads. With only p=1 for the terminal witnesses,
the coefficients c_t themselves are ordinary integers.

All searches (9)-(10) on supplied coefficients can be
performed in polynomial bit work, if desired: treat them
as one linear system over Z/Pnu with one right-hand side.
Choose a nonzero entry of minimum 2-valuation, interchange
it to the corner, normalize its odd part, and subtract
multiples to clear its column and row. The pivot divides
every remaining entry in that block. Continue on the
remaining submatrix, carrying along the right side and
recording the column operations. Each diagonal congruence
then only requires divisibility by its pivot, and each
remaining zero row requires a zero right side. This is
ordinary arithmetic on forward witness lists; in the actual
common synthesis only (4) is necessary. A failure of this
sufficient grouping rule does not imply failure of (2).

The depth d1 in Q167 has d1 log n=o(n), and there are at
most 2^d1 encrypted occurrences. The numbers of planes, of
masks and of columns just specified are all 2^o(n); all
paths use only O(d1+1) binary matrices of dimension m0.
As in Q181 Section 3 a balanced product and parallel sums
give o(n) bit depth on top of the original evaluation.
The additional masks and products therefore keep the
literal cost at 2^o(n) per bit. One can pad to the public
cap independently of either genuine assignment. There is
no claim here that (9)-(10) have a solution in general.

## 4. One-sided forward construction and localized coverage

In this section the only computational estimate used is the
ordinary Q167 input at the enlarged sizes. Write

    Rbase=(d+1)l0+4 n^2,
    A=Ebox(u0 m0,B)
     =eta0 + u0 m0 2^(-2 n^2) + 10 Rbase exp(-pi n^4/2)
                         + u0 m0 Rbase d n^2/B,

where u0 is Q167's fixed description width and eta0 is
the ordinary comparison of the uniform d by Rbase matrix
mod Z with independent uniform secret and integer errors
of weights exp(-pi x^2/d^2), versus independent uniform
responses. Use [tracks (1)](tracks.md) for conversion to q,
binary combinations and box translation, and the same public
message translations as Q167. The arrays marked uniform
below are drawn outright by bounded fair bits.

**One-sided supply.** Consider any family of public layout
algorithms with the Q181 width and bit cost (including the
one above). The following implication is useful. Suppose a
generation proof using at most two independent genuine tracks
of fixed common shape, some or all for the given description,
produces a valid (181.2), (9)-(10), or any proof of (2) with
probability >=p0. One genuine position and a uniform dummy
are enough. No algorithm has to identify a successful genuine
witness on an ordinary input. The public layout rule itself
uses only the given arrays, common table and independent coins.

Generate both arrays **uniformly** and apply just the public
synthesis (4). The probability of a usable layout is at
least p0-2A. To see the forward transfer, the acceptance
predicate on a layout is exactly

    d0 J f_I = f mod 2

with the rank-zero convention. This is a bounded poly(N)
functional check depending only on the supplied arrays and
the common answer table. Each genuine array can be installed
by the one ordinary comparison, independently sampling any
others, applying the known plaintext translations, generating
the full layout and evaluating that predicate. Its expectation
on the genuine law is at least p0 by the algebra above.
The transfer is for this public synthesis success event, not
for a secret-dependent choice of weights or predicates.
No secret, input error, or supplied decomposition is asked
of an ordinary comparison. One can instead run with a genuine
track at issuance and use the same maps in the hybrid.

Thus if p0>=N^(-c0) uniformly for a fixed c0>=0 and A is
negligible, it suffices to make ceil(2 n^2 N^c0) independent
uniform attempts. Use the first successful result. For all
large n the failure probability is <=exp(-n^2). Everything
including the choice of successful layout has identical law
on equivalent inputs. This construction needs neither high
probability for a specified relation nor simultaneous success
of two genuine sides. It does require a polynomial lower
bound for success in the specified layout family, **not
proved here**.

**Localization.** A second option gives a concrete sufficient
condition not requiring even a single successful full-domain
relation. Fix a common pool of at most poly(N) cheap Boolean
masks, or generate such masks with each public layout. They
may use its arrays, and may be reselected from the retained
pool in deterministic table order. For each mask restrict
Y and f to the indicated address set before applying (4).
Empty sets need no branch. The issued H* of a successful
local synthesis is only used on that set. One can use
different supplied expressions, powers, precision levels,
or orientations of complements on each such set in the
proof. The address predicate used in the reader, in
contrast, must be public and paid for.

For example, fix

    delta=2^(-floor(h/64)),        S0=2^floor(13h/15).

Suppose for every subset D of >S0 uncovered addresses, a
fresh trial has probability >=N^(-c0) of producing a
successful local relation on some one public mask covering
at least delta |D| of these addresses. Success must be on
the full chosen mask, not just its privately chosen subset.
This hypothesis can be verified in principle by any of the
forward algebraic sufficient conditions, and can be on the
genuine trial law: the previous public transfer with D fixed
applies because all masks in a trial can be scanned in
poly(N) work. The nonuniform bound is uniform over D;
alternatively include D as fixed advice for this calculation.

Start with all addresses. While |D|>S0, try up to
ceil(2 n^2 N^c0) fresh uniform layouts and use the first
publicly successful qualifying mask (with common ties).
Remove its addresses from D. At most

    k=ceil((h+1)/delta)

successful steps suffice by (1-delta)^k M<1. Union bounding
the conditional failure probabilities costs at most
k exp(-n^2) eventually; there is no need to couple the
genuine trials conditioned on earlier choices. A point
of overlap can use the first branch meeting it. On the
remaining <=S0 addresses store the true ones by direct
disjoint tests. All selected layouts and all choices are
functions of common public coins and the table alone.

**Whole price and exactness.** Use Q178 Section 2's bound
poly(n) w^(23/5) 2^(h/4+o(n))<=2^(33h/40+o(n))
per scalar branch, including every coefficient, raw digit
program and read test. Require each qualification mask to
have a literal bit program of length <=2^(h/4+o(n)).
One efficient way to handle overlaps is to keep a running
partition by first match in the **printed** predicates. In
branch j compute the AND of its mask with the complements
of the previous ones by a balanced tree; with five-state
commutators this uses O(k^2) copies of mask programs. The
additional AND with the value costs a constant factor, not
k^2 copies of the expensive value. Convert to a common double
transposition and concatenate disjoint branches, then convert
back to the target cycle as in Q167. Thus the price is at most

    2^o(n) [ k 2^(33h/40) + k^3 2^(h/4) + S0 ]
                                      < 2^floor(7h/8)

eventually. The coefficients in (5) need only ell bits each.
The same bound covers a single successful layout. Width,
depth and bit-program constraints apply to every eligible
layout, including on uniform arrays. If an algorithm exceeds
the agreed layout bounds it cannot count as a success.

On total failure at the cap directly print the supplied
scalar circuit by Q167's five-state translation: depth
O(D+log n) for the common evaluator with the description
hardwired, hence 2^o(n) instructions. This branch is allowed
to depend on the input spelling and is still **exact**.
Use common lengths, padding and the finite startup conventions
of Q167. On the uniform-trial construction couple the entire
tapes for equivalent pairs. Only total failure incurs a gap,
at most k exp(-n^2) in the localized case under the stated
coverage bound. No positions, openings, unprinted truth
tables or layout oracles are needed in the reader. The
comparator can retain both input descriptions throughout.
A polynomial fresh-call hybrid multiplies the actual error.
Q167 Section 5's separate upper transfers would retain
xi0=1/8, alpha=1/65 and eps=1/9360 subject to their own
inputs and this scalar hypothesis.

**First remaining step.** Prove the stated coverage for
unrestricted scalar descriptions at the given width and
bit cost, or provide a different synthesis. Grouping by
visits pays the whole flag error in (6), and no unconditional
bound on how often (10) can be met follows from triangularity
alone in this proof. The public interpolation consequence
of a successful relation does not show existence of one
in any prescribed V5 list. No unrestricted B claim.
