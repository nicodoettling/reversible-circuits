# A single layout-free graph hash for Q118

20 December 2026. **Proved transfer, not a construction of the
responder.** [December B](../plan.md), positive n-wire NOT/CNOT/Toffoli
with distinct wires, rightmost acts first, fixed polynomial bound s(n).
The following modification of [Q118](../graph-parity.md) keeps exactly
its row count and response length. There is no position variable, no
chart in the query, no chosen filter and no conditional utility request.
The only probability of success required is for one random question
on the given forward word. The construction also removes the training
loop. It uses [Q117](../compact-parity.md) as a decoder with a separate
abstention flag, not as a signed predictor on every cell.

## 1. Task and conclusion

Use positive integer c, rational 0<alpha<=1/4, and

    N=2^n,  k=floor(n/2),  H=2^k,  L=2^floor((1-alpha) k),
    rho=(n+1)^(-c),  beta=rho/2,  a=floor(alpha n/16),
    d=floor(alpha n/10000),  b=floor(d/16),  m=n-b,  w=k+2a.

Sample a uniform full-row-rank binary k by n matrix U, an independent
uniform k-bit t, and use the hash

    u = U x + V y + t,        y=P(x).                              (G1)

**V=0 suffices.** More generally choose in advance any independent
public sampler of a k by n binary V of rank at most 4a, in bounded
poly(N) time, e.g. uniform of a prescribed such rank with the usual
negligible rejection cutoff. The following implication is separate for
each such law: the responder only needs its average for that law. This
allows dense mixed rows but does not assert unrestricted rank on both
sides simultaneously.

Set R=2n, and q a power of two polynomial in n with
q>=2^22 (R+1) beta^(-4). Use K=GF(q) with fixed basis and a fixed
nonzero binary linear form lambda as in Q118. Independently sample
R uniform field vectors Z_j of length 2n+1. Define the question to
be (U,V,t,Z), with target

    lambda(F_u(Z)),     F_u(Z) = sum_(x satisfying G1)
                                 product_(j=1)^R Z_j . (1,x,P(x)). (G2)

Here each dot product is one factor; bits are embedded in K. The
question has O_c(n^2 log n) bits, reducible to O_c(n^2) in Section 6.

As in Q118 request a bit of an ordinary positive n-wire word of length
<=L or blank, in bounded poly(N,s) work. For **every** source require
expected absolute signed correlation >=rho on one such random question,
including response coins; the score uses all uniform n-bit inputs
(u,unused) and blank scores zero. Require negligible-in-N comparison of
the joint random question and entire response for equivalent sources,
given both, uniformly for nonuniform poly(N) tests. Table-only production
suffices for equality. No orientations or layouts are conditions of this
task. We apply the same algorithm to the reversed word when appropriate;
it is itself an eligible forward source and equivalent words reverse
to equivalent words.

**Implication.** These conditions suffice for comparison B with Q118's
eventual length 2^floor((1-alpha/10^6)n), bounded poly(N,s) work, all
tapes correct on the original wires and negligible-in-N gap including
polynomially many fresh complete outputs. All other ingredients below
are unconditional. In particular neither an algorithm meeting these
conditions nor the implication from Q118's original responder to this
different question distribution is assumed.

## 2. Two common random blocks, not one condition per position

Use the P7 routing as implemented in [Q109 Sections 3-4](
../weak-reversible.md) and [Q106 Sections 4-5](../bank-charts.md).
Draw **independent uniform affine bijections** A,B on the two sides,
writing the main coordinates first, m on each side. Draw V_0,V_1
independently from the chosen law. Use the last w main bits of A on
the forward side and the first w main bits of B on the reverse side.
These are called the blocks. Write D for the w-row linear part of
the relevant block and (X,Y)=(x,y) or (y,x) in its orientation.
In each trial independently take

    U=G D,        G uniform full-row-rank k by w,                 (G3)

with fresh t and V fixed at the orientation's V_i. Block biases are
known constants and are not part of D. The marginal U is uniform
full-row-rank by invariance under invertible changes of n input bits.

Call a side good if, conditional on its chart and V_i, the expected
score under (G3), t, fresh Z and response coins is >=beta. These
are analytic events, not tests required of the compiler. Each has
probability >=rho/2 by boundedness, and the two events are independent:
each involves only its own chart and V_i, the two words being fixed.

The simultaneous good event survives the P7 chart tests. In Q109's
unconditioned matrix calculation the sum W0 of squared dyadic
discrepancies has expectation <=(m+1)(b+1)N. Conditioning the two
matrices on invertibility costs <=16. Require

    W0 <= 4096 rho^(-2) (m+1)(b+1)N.

The failure mass is <=rho^2/256. The expected forbidden tuple count
after conditioning is at most
16 m N 2^(-(ceil(b/2)-1) ceil(10^7/alpha)), exponentially small.
Require zero such tuples. This gives the same constant occupancy and
poly(n) N/2^(b/2) total discrepancy plus deletions by Q109 (the extra
rho^(-1) is polynomial). Thus with probability >=rho^2/8 eventually
both sides are good and the checkable chart tests pass. No independence
between quality and discrepancy is needed.

## 3. Complete an address and keep each trial on the same cells

An endpoint address h is the m main bits of one side. A transition
address consists of j main bits in the output prefix and m-1-j in the
input suffix. Use the longer side, breaking ties deterministically,
and its block. Let z=|h|. At least min(w,floor((m-1)/2)) of the
chosen block's coordinates already occur in h.

Work on the ambient 2n independent binary coordinates (X,Y), not on
a hypothetical linear graph of P. Form a list W of the w coordinates
DX and p=rank(V_i) independent rows of V_i applied to Y. This list
has rank w+p, and (G1) is a rank-k affine function of W. Extend the
address h by e, choosing a maximal independent addition from W, so
W is affine in (h,e). The number l of added bits satisfies

    l <= w-floor((m-1)/2)+p <= 6a + b/2 + 2.                     (G4)

All choices here precede the trials. The augmented cells might live
on more than n bits. They are never used as one physical register.

For each constant l-bit branch label c0 set e=c0+J h for a **fixed**
binary matrix J making W surjective as a function of h on each branch.
Indeed by a change of basis within W, write its rows as the l added
rows e and w+p-l independent rows in the span of h, ignoring biases.
Complete the latter by l independent forms J h; this is possible since
w+p<=z eventually. This shear is fixed for the position, not selected
anew for different G. For fixed h, varying c0 lists every e exactly
once. For fixed c0, the map h -> u now has rank k for every trial.
Complete it by linear coordinates i to an affine bijection h -> (u,i)
of z bits (the completion can depend on G). This is why the extra
branches need not violate Q108's injection requirement.

For any Q118 literal filter C define the cell bit

    g(h,c0) = XOR of C over graph records with
                   this address h and e+J h=c0.

Summing over c0 gives exactly the desired original parity. For a fixed
branch and a fixed slot value i0, the conditions e+J h=c0, i=i0 and
C are all binary affine equalities on (X,Y). Reduce them to <=2n
independent ones, or use a zero factor for inconsistency. Encode each
test L(X,Y)=v as the field-affine factor 1+L(X,Y)+v, padding by ones.
This specifies a point I in the parameter space of (G2) such that

    F_u(I) = g(h,c0)  whenever h has coordinates (u,i0) on this branch.

This identity precedes lambda. It holds because the row u together
with the branch and i0 pins exactly the desired address. In reverse
orientation original input coordinates are coordinates of Y. No
label or factor describing the layout is sent to the responder.

## 4. Threshold the nonabstentions, repair only occupied cells

Fix passing charts with both sides good, a position, and C. For each
trial take G,t and a uniform anchor Z independently. Keep the table
F_u(Z). For every branch and slot run Q118's line on its point I with
parameters s!=0, multiplying the **entire first factor vector** by
each nonzero scalar after forming I+s(Z-I). This scales (G2) once.
Conditional on the charts,G,t, every specified transformed coefficient
array is uniform, even though I can depend on G,t. All requests are
made also at anchor equality. Use fresh response and suffix-shift
coins for each one, uniform orientation and fair constants for blank
readings. On a given branch probe at (u,(i,0^(n-z))+shift) with i
**varying**, and gate by i=i0. This is an affine injection even after
the required external specializations.

Use Q117 Sections 2-3 with degree R and beta replacing rho. At the
final decoder keep three outcomes 0,1,abstain; in particular abstain
at anchor equality. Write W1=floor(beta q/64). Two facts are needed:

1. At every **fixed cell**, the probability of a wrong nonabstention
   is <=W1/(q-1)<=beta/32, without any accuracy hypothesis there.
2. On a line where the mean of the oriented signs against the true
   readings is >=beta/2, the correct nonabstention fails at at most
   W1 of the q-1 possible anchor locations.

Indeed fix G,t and this cell, then the normalized line direction and
the reindexed data for this slot alone. Before revealing the reference
value, the location is uniform nonzero: the actual point and scalar
determine each query and orientation, and fresh tapes and translations
are invariant under reindexing. Do not condition on other slots or
the reference. Q117's minimum-weight polynomial has <=W1/R polynomial
roots of degree <=R. If the true polynomial is absent, any accepted
root must meet it at the reference, at <=W1 locations altogether.
If present, the simple-root check precludes a wrong answer. High mean
forces presence, with at most W1 derivative exceptions. The mean is
fixed before the location is revealed. These arguments also work for
a constant curve, and use no independence across cells.

Let E=N/2^a. Take **any** E distinct cells whose true bit is one.
If there are fewer, no coverage argument is needed. Choose one
contributing record per cell, necessarily distinct, hence with
distinct X in this orientation. Under a uniform choice among them,
DX has maximum mass <=2^(n-w)/E=2^(a-w). Let p be the row masses
after hashing these records by (G1),(G3). Then

    E_(G,t) ||p-uniform||_1 <= 2 sqrt(2^(k+a-w)) = 2^(1-a/2).

For unconditioned iid G, pairs with distinct DX collide with probability
exactly 2^-k, regardless of V_i Y. The mass of pairs with equal DX
is at most 2^(a-w). Expand the squared deviation and use
Cauchy-Schwarz as in Q116 (116.2). Conditioning G to have full rank
costs at most two eventually. Every contributor in a cell has the same
row since W is fixed by that cell. **There is no 2^l loss.**

For fixed G,t the expected line mean before dropping anchor equality
depends only on u, since at each s and scalar the transformed question
has uniform coefficients and the shift randomizes all ignored bits.
Its uniform-row average, averaged over G,t, is the side score >=beta.
Consequently the mean over the selected E cells and all trial coins
is >=7 beta/8 eventually. Dropping anchor equality costs at most
q^(-R(2n+1)). By boundedness the probability of a nondegenerate line
with mean >=beta/2 is >=beta/4. Fact 2 implies average probability of
returning 1 on this set at least beta/4-beta/32>beta/8. Thus **fewer
than E true one cells** have return-1 probability below beta/8. This
last deduction uses the arbitrary set of E, not a fixed average over
all occupied cells.

Take ceil(2^14 (n+1)^2/beta^2) fresh independent trials and output one
at a cell iff the fraction returning 1 is >=beta/16. Fact 1 bounds the
mean at every zero by beta/32. Hoeffding at each fixed cell and a union
bound over all cells and requested filters show, except with negligible
probability, no false positives and fewer than E missed ones per filter.
This works for exponentially many empty cells. Common trial randomness
across cells is harmless. XOR over branches, check against the actual
address table and repair discrepancies by their h equalities once,
**after** summation. Fail the attempt if the bound is exceeded. These
checks give exact parities on any passing attempt, even on bad charts.

## 5. Price, sampling and comparison

On each branch the slot multiplexers cost 2^(z-k) times the raw
Q108 bit price at eta=alpha/16. Use Q117's polylogarithmic-depth
decoder and threshold above the multiplexers. The reference table
has H entries, the slot data 2^(z-k); each is a linear-price lookup
up to polynomial factors. Use a linear-price XOR across branches.
Thus the literal price per corrected parity is bounded by

    2^o(n) [ 2^l ( 2^(z-k) 2^(alpha n/16)(L+1)
                           + 2^k + 2^(z-k) ) + E ]
       <= N^(1-alpha/32) eventually.

For the first term the log is <=z+l-alpha k+alpha n/16+o(n)
<=n-alpha n/16-b/2+o(n) by (G4); the lookup exponents are
<=n/2+3 alpha n/8+b/2+o(n). All queries are exact under the
affine substitutions of the physical P7 registers, including the
endpoint's three temporarily pinned bits. Q118 Section 3 now applies:
deletion by disjoint first-zero cases, singleton isolation and rank,
the endpoint sorts, transitions, sparse even repair, verification
and padding. In particular the cost with B0=poly(n)N/2^d is at most

    poly(n)(N/2^(b/2) + 2^(5b) B0 + 2^(b+b+ceil(b/2)) B0).

This fits the announced length with slack. Use Q109's startup and
fallback conventions. All record scans, field calculations, training
arrays and literal expansions are bounded poly(N,s) for fixed constants.

Preallocate ceil(32(n+1)^2/rho^2) independent complete attempts.
Given the two good sides and chart tests, the conditional failure
bound above is negligible uniformly; hence one attempt passes with
probability at least rho^2/16 eventually. Take the first passing one.
Sample invertible matrices by n^2 capped attempts with negligible
total exhaustion probability. Use the same convention for full-row-rank
matrices. No conditioning on chart acceptance enters comparison.

For clarity fix the entire request schedule before any acceptance.
List all needed syntactic conjunctions (even all 3^(4n) literal
patterns suffice per position); use the worst branch count in (G4)
and dummy I's for unused branches. Draw responses even for charts
that will not pass. In one fixed switch the side is predetermined.
Use the challenge V for this side. Given the challenge U, sample G
as usual; it remains independent of U by transitivity. For a uniform
linear chart A0 satisfying G pi A0=U, where pi selects the block,
extend G pi to a fixed invertible matrix C0, extend U uniformly to an
invertible matrix C1, and take A0=C0^(-1) C1. Uniform completion uses
the same capped rejection on the remaining rows. Draw its affine
bias, the other chart and the other V independently. Use the supplied
t. Now I at the named position is determined; undo the scalar on
the first factor and the affine change I+s(Z-I) to set the anchor.
The transformed coefficients were uniform even conditional on all
these chart choices, so this is the exact conditional law in the
ideal sampling model. Recompute **all** other correlated questions
and sample other responses from the specified sides on fresh coins.
For a reversed position use the two reversed sources for the challenge.

Everything else including alignment, thresholding, repair lists and
the first passing index is common postprocessing. Use a fixed dummy
on total failure in the comparison, then charge both honest padded
fallback probabilities. There are polynomially many switches, also
after polynomially many independent complete calls.

## 6. Optional O(n^2)-bit question

Here is a separate choice of (G2) retaining Q118's bit-size order.
Let j=ceil(log2(n+2)), and pack (1,x,y) in blocks of j bits in a
fixed basis of F=GF(2^j), padding by zeros. Use K of size q=2^(j l0)
with l0 a fixed integer large enough for q>=2^22(R'+1)beta^(-4),
R'=1+R 2^(j-1). This is polynomial in n. For each of R factors use
one independent uniform K coefficient per block. For packed vector
v replace the factor by

    sum_(d0=0)^(j-1) (Z_i . v)^(2^d0).

Use also a single independent uniform K scalar multiplying the
whole product. At the special point take that scalar equal to one
and the coefficients in F. The displayed sum then equals binary
trace of the dot product. Every binary linear form on the packed
bits is available: the trace polynomial has degree 2^(j-1)<|F|
and is not identically zero, so multiplication by any nonzero
field element followed by trace is a nonzero functional. Counting
dimensions gives the full dual. The added constant bit permits
affine tests. The subfield inside K is the fixed set of the
2^j-power map (size 2^j since j divides j l0); bases can be
chosen by enumeration at polynomial cost.

On arbitrary K coefficients the expression is simply a polynomial
of degree <=R', not a binary trace assertion. Use Q117 with R'
and scale only the extra scalar to implement the forms. Its line
and comparison arguments are unchanged; anchor equality probability
is still negligible. There are O(n^2/j) coefficients of O_c(j) bits.
The degree and q are polynomial, so the literal bound is unchanged.

**Remaining obligation.** Produce a responder for either of the
stated layout-free laws. No success on a fixed position, particular
filter, adversarial input distribution or previously chosen chart is
needed. The transfer does not by itself prove such an algorithm.
