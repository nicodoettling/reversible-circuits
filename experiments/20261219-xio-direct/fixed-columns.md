# Q102. A fixed number of auxiliary columns in the direct comparison

20 December 2026. **Author proof of a quantitative transfer.**
[Plan](plan.md), [Q101](direct-small.md), [Q99](slot-batching.md).
The unresolved comparison can be taken on a projection of
(101.1) with a **constant** number of columns of L, independent
of n and of all formula and modulus parameters. In particular
this does not introduce a different distribution of the hidden
multipliers or disclose them separately. Only the subsequent
issuer, its proof and its charges change.

The point is that one does not need a large supply of independent
hidden multipliers to get *both* translations of a fresh sum.
A fixed supply suffices because the precision available to
fresh coefficients grows. This section proves an elementary fact
about independent integers in two boxes; there is no invocation
of an assumption, or computational search for representations.
The conclusion is not an upper bound on the joint gap.

## 1. Statement

Use the group of residues modulo Q and the parameters, box
conventions and raw comparisons of Q101. Write

    H0=B^4,   D=p^2,   R=2^floor(ell/4),   U=p^(1/2),
    b=12,     m1=1536,    l*=2 (b+1) 64 + m1 = 3200.

Here H0 is a **width**, not the matrix H in (101.1). R is
only used for counting; the row coefficient matrix in Q101
is unrelated. All logarithms in this note are in bits.

Let v_j=h_j+p z_j be precisely the independent draws of
(101.1), h_j of width H0, z_j of width D. There is an event
of probability >=3/4 over l* columns on which a fresh column
alpha of U-boxes satisfies, simultaneously for d=1,p,

    TV(v alpha, v alpha+d) <= 2 l* R H0 / U.                     (102.1)

The assertion holds for all sufficiently large n. For r
independent groups of l* columns the failure probability is
at most 4^(-r) with **no** change to the right side: use one
successful group, and convolve with the other independent sums.
It is enough to condition on the numerical generating values
for this argument. No visible event or advice is required by
generation or reading.

## 2. A diffuse sum on one axis

First, a fact about independent integer-valued X_1,...,X_b
supported in [-W,W], each atom <=10/W. With r_j independent
uniform on {0,...,R-1} and independent of X, put Y=sum r_j X_j.
Assume R>=2 and R^(b-1)>=W>=R. Then

    H(Y | X) >= log(W R) - 80.                                  (102.2)

Here and below conditional entropy averages over the conditioning
variable. To see the claim, take independent r,r' and write
a=r-r'. Its largest atom is at most R^(-b). The zero vector
contributes R^(-b)<=1/(W R) to the collision probability of
two independent sums at the same X.

For nonzero a, put A=max |a_i| and g0=gcd(|a_i|). Omit one
index j with |a_j|=A. For sum a_i X_i to vanish, the other
entries must give zero modulo A, and the last X_j is then
prescribed. For each of the others each residue modulo A
has probability at most (2 W/A+1)10/W<=30/A. Of all residue
tuples the fraction giving zero is g0/A: the image of the sum
map is the multiples of g0 modulo A and all fibers have equal
size. This includes A=1. Independence gives the upper bound

    (10/W) 30^(b-1) g0/A.

To average g0/A, count integer directions a/g0 by their
maximum absolute coordinate t. There are at most
2 b (3 t)^(b-1) possibilities (choose a maximal position,
its sign and the other coordinates), and at most R/t
positive multiples each. Ignoring the primitivity restriction
only increases the count. Hence

    E[1[a!=0] g0/A]
      <= 2 b 3^(b-1) R^(1-b) sum_{t=1}^{R-1} t^(b-3)
      <= 2 b 3^(b-1)/R.

So the averaged collision probability is at most
(1+20 b 90^(b-1))/(W R) < 2^80/(W R) for b=12.
For each fixed X, entropy is at least minus log collision
probability by Jensen. Apply Jensen again across X to get
(102.2). All these counts concern scalar integer sums.

## 3. Simultaneous entropy for the two boxes

Use the first 2(b+1)64 positions as b+1 collections of 64
disjoint pairs. Call a pair of h entries good if

    |h_1| >= H0/8,       gcd(|h_1|,|h_2|)=1.

Each pair is good with probability at least 0.09 eventually.
Indeed the first condition fails on at most 1/4 of the box.
If the first holds but the second fails, both entries have a
common divisor in 2,...,H0/2. Union bound using the fraction
<=1/j+1/H0 for divisibility by j. The sum of the squares is
at most sum_{j>=2} 1/j^2 + O(log(H0)/H0) < 0.66 eventually
(sum through 10 and integrate the remaining tail). The
probability some collection has no good pair is at most
13 (0.91)^64 < 13/256 since (0.91)^8<1/2.

On success fix the h's in these collections and use their
first good pairs, leaving the independent z's untouched. The
following random coefficients only certify an overlap. Take
the first b selected pairs with coefficient pairs
(h_2 r,-h_1 r) for independent r uniform in {0,...,R-1}.
These contribute zero to the h sum. They contribute r X
to the z sum, where X=h_2 z_1-h_1 z_2 is in [-W,W] for
W=H0 D. Every atom of X has mass <=10/W eventually: for
fixed X the possible z_1 form a single residue class modulo
|h_1|, and then z_2 is determined. Thus there are at most
D/|h_1|+1 possible pairs among D^2. The b values X are
independent at this conditioning point. Since R^11>=H0 D
eventually, (102.2) applies.

On the last selected pair take **two** independent coefficients
uniform in {0,...,R-1}. The h sum from these has every atom
at most 10/(H0 R) by the same count, since R>=H0 eventually.
Call the resulting two integer sums over all selected pairs
Y0=(Yh,Yz); set unused coefficients to zero. At fixed h,z the
first coordinate uses only the last pair. In the entropy of
the second given the first, further condition on the last
pair's two coefficients. The other b coefficients are still
independent. Averaging over z, the entropy of their sum
conditional on z is exactly the entropy conditional on X
in (102.2), because its law depends on z only through X.
Thus at the fixed successful h values,

    E_z H(Y0 | fixed columns) >= log(H0 R)+log(W R)-84.           (102.3)

The entropy is over the auxiliary counting coefficients, not
over the published data. This separation is needed in the
next step.

## 4. A common list for both displacements

On the last m1 positions draw independent fair bits c_j,
independent of all earlier coefficients. Put

    Y = Y0 + sum_j c_j (h_j,z_j)

as a pair of ordinary integers. For all columns and all draws
the support fits inside a rectangle of side counts at most
8 H0 R and 64 W R eventually. For the first coordinate use
only the last selected pair and the fair bits; for the second
use b products of size <=W R, the last pair and the fair bits.
Here R>=m1 eventually.

At fixed columns call fair position j essential if the two
conditional supports for that bit are disjoint, allowing
all the earlier coefficients to vary. If t positions are
essential, the t independent bits are functions of Y, so

    t <= I((c_j)_j ; Y) = H(Y)-H(Y0).

The equality holds because fixing the fair bits translates
the independent background. By (102.3) and the rectangle,
the mean number of essential positions is at most 93, hence
at most 100. This uses the conditional mean, not a purported
pointwise bound on the background.

Choose an independent uniform fair position j. Flip the low
bit of its h box index or of its z box index. Each operation
preserves the joint distribution including the successful
pair choices. The probability that j is essential in the
original list or either of these two modifications is at
most 300/m1. Otherwise, in each list there is a difference
of two coefficient patterns with entry +1 at j and total
integer pair zero. Subtract the modified difference from the
original one, **evaluating both on the original list**. Since
the j entry of the modified difference was +1, this gives
the signed unit displacement of exactly the flipped coordinate.
Each coefficient used has magnitude at most 2 R H0: in the
paired positions the fixed h multipliers have size <=H0/2,
the last pair uses the two short intervals, and each fair
difference has magnitude at most one. Change signs as needed.

Consequently, except on mass <=13/256+300/m1=63/256<1/4, the original
list has bounded differences for both (1,0) and (0,1).
Indeed success for even one j suffices, so failure for the
list implies failure for the random j. Applying (x,y) -> x+p y
gives 1 and p without any carry estimate. Translation of the
**fresh** U-box coefficients by either fixed difference costs
at most 2 l* R H0/U in variation. This proves (102.1) before
reduction modulo Q, hence also afterwards. The actual issuer
does not draw the witnesses, paired coefficients or fair bits
of this argument.

## 5. Handoff to the spelling switch

Use (101.1) **unchanged** except for keeping l=r l* columns,
with r=1 for the fixed-column result. The public row expansion
and (101.3)-(101.4) are unchanged; in particular its T remains
B^8. In (101.6) use fresh U-box coefficients instead of T-boxes
for alpha, and change only the fresh final F-box width to
Fnew=2^floor(15 ell/4). Do not change H of width p^3. To avoid
overloading r write r0=d ell for the binary raw source length.

Use lambda=1/4 and t0=4 n^2 independent banks. As before all
P contributions cancel, and (101.7) has error at most

    M B^2 + r0 D p + t0 [
       l U (M H0 + 2 zmax g (H0+p D) + k zmax p^3)
       + k zmax Fnew ] < Q/4.

Indeed division by Q leaves at most poly(n) 2^O(n^2) p^(-1/4)
for fixed r. The bound also holds when r=poly(n). In particular
these wider expansion boxes cost no correctness event. The
calculation is exact for every tape. At a fixed marked bank
with (102.1) use the identical P translation, removal of
H alpha and substitution of Y_a for X_a Araw as in Q101.
The two-sided cost replacing (101.8) is

    b_raw + 2 [ k J l p^3 U/Fnew + 2 I r0 zmax g/D
                  + J (B^2+r0+3) 2 l* R H0/U ].                  (102.4)

All added terms are negligible in N. The good-label exception
is <=1/4. The Q99 deterministic-view argument now gives, for
each fixed inverse power z=N^(-c) once (102.4)<=z/8, either
a one-row gap <=max(z,(1-lambda/8)^t0) or a test of the
single small joint record with gap at least

    1-lambda/2 - 1/4 - delta - exp(-n^2/32) - 1/N,               (102.5)

where delta is (101.3). This exceeds 1/2 eventually. Thus
**a proved upper bound by 1/2** on the joint gap at every
enlarged nonuniform poly(N) size would suffice. There is no
requirement that consecutive columns be indistinguishable
given the preceding ones. There is also no proof of the
upper bound in this note. With t0 polynomial in n the
Q99 Section 3 five-state length bound is 2^(h/2+o(n)).
Finite fallback, address checks, bounded generation, I
spelling changes and poly(N) fresh calls are as in Q101.

Alternatively take r=ceil(n/4096)+2, lambda=2^(-ceil(n/4096))
and t0=n^2/lambda. The exception 4^(-r) is <lambda/8.
With this substitution (102.5) exceeds 1-lambda eventually.
The same calculations then give the previous Q101 sufficient
rate and length bound using only **linear in n** auxiliary
columns. The number of groups need not be rounded to a
power of two; the issuer simply uses all their entries.

**Scope.** These are two explicit alternatives on projections
of the old law, not interchangeable gap estimates. Both
retain the complete joint record including the still dependent
auxiliary columns. They solve neither the missing primitive
comparison nor the full same-wire problem.
