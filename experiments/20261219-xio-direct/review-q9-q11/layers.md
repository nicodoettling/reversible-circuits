# Q22 audit and a strict extension by column differences

2026-12-20. **Keep. Proved here at internal scope, unconditional and
restricted.** I find no blocking error in [Q22](../threshold-layers.md)
(SHA-256 `b0a7518735a5866dd935363f260480a98a712b3e0da4d40ead4b1d2562bff84d`).
Sections 2-6 give a larger affirmative class for [December B](../plan.md).
In particular one can put **arbitrary binary quadratic phases inside
each threshold, at the original Q22 parameters**. The procedure never
needs a presentation of these phases. Higher fixed degrees work with
adjusted constants. All data are the known permutation table, public
dimensions and deterministic choices. This is not a uniform bridge law.

## 1. Audit of the draft

* **Q22:57-112.** For a true witness the capped distribution gives
  the exceptional set mass <=1/(8W), so the signed mean is >=3/4.
  Complement closure converts absolute mass to positive correlation.
  The logarithmic drift uses natural logs and
  log(1+eta)>=eta-eta^2/2. With the stated eta the negative term
  is -1/(16W^2) and the allowance is 1/(64W^2). The bound through
  the prospective N/2-th retirement rules it out. A live tie is
  charged at T/2 updates. Declines of other bits cause no problem:
  the true span only grows and the tests in one layer all use the
  same previously retained basis.
* **Lines 116-153, 177-185.** Only basis insertions cost exceptional
  sets, since the vote labels use the true basis during construction.
  The log of the union bound is n-ceil(rho n)+3w+O(log n), as
  required. The carry-save recurrence in [Q10](../point-slot.md)
  Section 5 with O(log T)-bit counters leaves O(log log(T+2))
  extra depth. The bound 1024(w+l) covers 4^depth, parity wiring and
  additive constants, giving rho n/64 over the stack. The stated
  denominator at line 180 is for **unnormalized** weights. For p
  divide the scaled integer numerators by their sum, of the same
  bit-length order. Do not iterate the normalized fractions as
  unscaled weights.
* **Lines 143-175.** For each stage and direction use the same h
  variable coordinates across the bank and include all tests on
  the remaining specified bits. Thus one actual error is repaired
  once per bank and coordinate even when errors are concentrated.
  The deterministic routing dependencies are [PS](pooled-slices.md)
  Section 5 and [Q2](../local-graphs.md) Section 4, using only
  publisher/charts-v1.md Sections 3-7 in the uncommitted
  campaign/xio-pairing-free-20261219 at base 1172f72 pinned in PS.
  With the stated tuple parameter d the exponent d(l_tag-b-1)
  is at least (200/96)n-O_rho(1). The smallest saving before lower
  orders is b/2=rho n/96-O(1), strictly above rho n/200.
* **Lines 189-258.** The indicator expansion has mass at most one
  even with redundant equations. For an integer score >=t indicating
  bit one, use 2(t-score)-1 for the sign convention. In the triangular
  example use the actual transformed coordinates after modification:
  off the changed inputs the equations still hold, and the changed
  outputs form the same exceptional count for the inverse. This
  E-change statement is for the originally exact example, not E
  additional errors on top of E existing ones. In the register
  example the two supports meet only at 1111, and the unused swaps
  cancel in the commutator. Three-bit register flips act identically
  for all settings of the two borrowed register bits.

## 2. Wider theorem

Use the Q22 spaces V,V0, true basis updates, E, W=2^w, l, h, rho
and both orientations. Fix an integer k>=2 and put

    s_k = 1/(2^k-1),     chi = min(rho,s_k/2),
    D(w+l) <= chi n / 2^(k+14).                                    (L1)

In (22.2) allow the dictionary of signs

    (-1)^(g(x)+Q(x)),      g in V0,    deg_F2 Q <= k,               (L2)

with **any** multilinear Q of the original input in that orientation.
Each summand may have a different Q. Keep the same total absolute
mass W, margin one, and E exceptions per adjoined bit. For example,
subject to the mass budget, integer-weight thresholds
can now use indicators of simultaneous equations g_i(x)=Q_i(x):
their signed indicator expansion only sums polynomials over F2,
so no degree increase occurs. Degree here does not refer to an
arbitrary polynomial in the previously adjoined nonlinear bits.

**Claim.** The Q22 conclusion holds with eventual length
2^floor((1-chi/200)n). At k=2 this is exactly the original parameter
and length regime, with a strictly larger class (Section 7).
There is a bounded deterministic table-only procedure; comparison
is identical words on all qualifying pairs, including repeated calls.
The dictionaries (L2) need not be enumerated. The key is to make
a short vote with a smaller, but still affordable, correlation.

## 3. A constructive lemma on a known sign table

For b<=n, take any known sign table f on b bits and any rational
probability weights p there. Fix 0<gamma<=1, dyadic. Define

    e_1(gamma)=gamma,
    theta=gamma^2/32,
    e_k(gamma)=(gamma/2) theta e_(k-1)(theta).

If some degree <=k sign has p-correlation >=gamma with f, we can
construct a sign program with correlation >=e_k(gamma). It need
not be a polynomial sign. Even without the premise always output
a program of nonnegative correlation. Use the fixed five-cycle for
bit one (sign -1), identity for zero, on every state, rightmost
first. Length is at most

    poly_k(n) gamma^(-(2^k-2)) 2^((1-s_k)b).                       (L3)

Work is polynomial in 2^n, 1/gamma and the bit lengths for fixed k.
At k=1 take the best affine sign by enumeration. Otherwise let
q=floor(s_k b), write the address as a row x on b-q bits and a
column y on q bits, and denote their counts by X,Y. Drop zero-mass
rows from the selection calculation; set p_x=sum_y p(x,y) and
r_xy=p(x,y)/p_x on the others.

**Choosing a group.** While assigned rows have mass <gamma/2, let
S be the remaining positive-mass rows. For analysis only write
z_xy=f(x,y)(-1)^Q(x,y) for a witnessing Q and B_x=sum_y r_xy z_xy.
The remaining signed sum is >=gamma/2 since removal loses at most
the removed mass. Cauchy-Schwarz gives

    sum_{x in S} p_x B_x^2 >= gamma^2/4.

For each anchor column u and 0<t<=1 consider the row set
I={x in S: r_xu>=t}. Write p(I)=sum_{x in I} p_x and

    A(u,t) = sum_{x in I} p_x z_xu B_x.

Summing integrals over t and then u gives sum p_x B_x^2 for A,
and sum_{x in S} p_x<=1 for p(I). Indeed row x is included for a
length r_xu of thresholds at u. Put v=gamma^2/16. Intervals with
p(I)<v/Y contribute at most v to the first integral in total;
those with A<v p(I) contribute at most v more. Since 2v<gamma^2/4,
there is an interval with

    p(I)>=v/Y,         A(u,t)>=v p(I).                             (L4)

The sets are enumerated by the finitely many positive r_xu, with
ties included. The algorithm never needs A, B or the witness.

**Certifying a group.** For each proposed u,I of sufficient mass,
and separately at each y of positive mass on I, call the degree
k-1 procedure at theta on x with labels f(x,u)f(x,y) and weights
p(x,y) restricted to I and normalized. Ignore zero-weight labels
and use constant answers on empty columns. The relevant comparison
sign has exponent Q(x,u)+Q(x,y), of degree <=k-1 in x because
the terms independent of the column cancel. For a set meeting
(L4), the weighted average of those correlations across columns
is A/p(I)>=v. Thus columns with correlation >=v/2=theta have
at least theta of the mass in I. The other recursive outputs have
nonnegative correlation. Multiplying the result on each column
by f(x,u) gives a program on I of conditional correlation at least
theta e_(k-1)(theta).

Check this last inequality directly on f and take the first passing
group, removing all its rows. After at most Y/v groups their total
mass is >=gamma/2 under the premise. Use a best constant on the
remainder. If a search fails simply use a best constant globally.
The proved correlation follows by adding over the disjoint groups.
No inference about the polynomial producing the correlation is used.

**Literal cost.** Store the chosen anchor signs as one row lookup,
constant +1 off assigned rows. For each group use one row predicate
and multiply it by the entire column multiplexer of its children.
Put the row predicate **outside** this multiplexer. Group predicates
are XORs of disjoint equalities and their total list size is <=X.
The default constant can use the complementary row set. Disjoint
cases and sign multiplication use linear-cost XOR by the PS
double-swap rule. AND uses a constant number of copies. Hence with
C_k denoting length the price is at most

    poly(n) [ X + (Y^2/v)(1+C_(k-1)(b-q,theta)) ].

Since 2q+(1-s_(k-1))(b-q)<=(1-s_k)b and b-q<=(1-s_k)b+1,
this gives (L3); the inverse-gamma exponent satisfies
B_k=2+2 B_(k-1), B_1=0. The calculation also covers q=0.
Every search, including recursive calls on rejected intervals, is
polynomially bounded because k is fixed, each node has at most X
group selections and XY proposed intervals per selection, and all
conditional weights can be obtained from the supplied integer
numerators by restriction and summation.

## 4. Using the lemma inside Q22

Fix a routing stage, direction and h-variable bank first, by index
and the deterministic charts. Run the majority training on the
**entire N-point table**, with only the following change to its
vote. The restriction of Q to each slice still has degree <=k
because the slice is affine. At the current capped weights p, for
a qualifying f some sign in (L2) has correlation >=3/(4W), by
the same margin argument as Q22. Consequently at least 1/(4W)
of the p-mass is in slices where that sign has conditional
correlation >=gamma=1/(2W).

On each positive-mass slice enumerate g in the true V0, multiply
the target sign by its sign, and apply Section 3 on h bits with
the conditional weights. Multiply the answer by the sign of g
and take the best checked result on that slice. Use a constant
on zero mass. The assembled vote has global correlation at least

    alpha=e_k(1/(2W))/(4W).

Only one old parity and one small program per slice per vote are
retained. In particular neither the number of g tried nor the
cost of the old programs multiplies (L3). If a bit is not promised,
decline it on insufficient measured global correlation. Keep the
Q22 cap m=8 W E, but now take

    eta=alpha/2,       T=32 n / alpha^2.

These are dyadic and T is integral. With A=1+eta(1-alpha)/2 the
logarithmic drift is <=-eta alpha/2+eta^2/4=-3 alpha^2/16.
This again leaves fewer than one active error. For integer J>=0,
writing L_k(J)=-log2 e_k(2^(-J)), we have

    L_k(J)=3J+6+L_(k-1)(2J+5) <= (2^(k+1)-3)(J+5).

So b0=log2(1/alpha)<=2^(k+1)(w+l) eventually. The final union
over retained basis insertions costs at most

    (2n+1)(m(T+1)+1) <= 2^(n-3 rho n/4),

since its log is <=n-rho n+w+2b0+O(log n) and (L1) holds. This
also rules out half-retirement during training. As in Q22 the
promised next space is contained in the actual next space by
monotonicity. Training uses true basis bits; only at emission are
the previous approximations substituted. They agree simultaneously
off the accumulated error sets. No exception bound on a particular
slice is required, and no separate loss per tried polynomial is paid.

## 5. Length and conclusion

For one slice let K be the bound (L3) at b=h, gamma=1/(2W).
If the earlier maximum program length is L, one vote takes
poly(n)(K+L+1), not K L. Using Q22's majority depth, the logarithm
of the multiplicative factor on max(K,L,1) for one layer is at most

    128 log2(T+2)+O_k(log n) <= 2^(k+10)(w+l)

eventually, using log2(T+2)<=6+l+2b0. Thus the log length across
the bank, before repairs, is at most

    n-s_k h + (2^k-2)(w+1) + D 2^(k+10)(w+l) + O_k(log n)
    <= n-s_k h + chi n/8 + O_k(log n).

Because s_k>=2 chi this is below n-chi h with a linear margin.
Final repairs cost poly(n) 2^(n-3 rho n/4) across the partition.
Rebuilding independently for each stage and coordinate costs
only polynomial factors in n. Apply Q22:155-175 with chi replacing
rho, including the two reserves, even residual for n>=4, full
verification, public padding, finite conventions (notably n=1)
and correct direct fallback outside the class. Enumerate permitted
pairs per orientation with fixed ties. All searches and rational
weights cost poly(N,s) at fixed k,rho. The qualifying output word
is entirely semantic, giving comparison gap zero on every such pair.

## 6. Allow an arbitrary selector on a linear number of bits

**Proved strengthening at the same price and parameters.** In each
individual summand of (L2) one can replace g(x) by g_{x|J}(x).
Here J is any subset of at most q=floor(s_k h) input coordinates,
and for **every** assignment j on J the bit g_j can be an arbitrary
member of V0. No joint description of these choices is required.
Their number does not multiply W. The constant bit in V0 in
particular gives arbitrary Boolean tables on the selected inputs.
For k=2, q=floor(h/3), about n/9.

On each slice, try the <=2^n subsets J. The chosen input bits are
affine functions of the h slice coordinates. Take a basis of their
linear parts, extend it to q independent forms and complete to an
invertible coordinate change. Use these q forms as the first peeled
column y in Section 3, calling the remaining variables x. Undoing
this affine change costs poly(n) per instruction. The degree bound
survives. In these coordinates the comparison sign on the slice is

    (-1)^(Q(x,y) + lambda_y . U(x,y)),

where U is the true old basis of <=2n+1 bits, and the dot is binary.
The row-group argument through (L4) applies verbatim using this
whole sign in z. Only the first certification step changes.

For each trial u,I try one vector nu for the entire anchor column.
Separately for each y try every vector mu and multiply the labels
f(x,u)f(x,y) in the recursive call by

    (-1)^(nu . U(x,u) + mu . U(x,y)).

For that fixed nu select the best checked result over mu separately
at each y, counting the two parity factors back in the prediction.
Then check the group as before. At nu=lambda_u and mu=lambda_y the
remaining comparison exponent is Q(x,u)+Q(x,y), so the lower bound
is unchanged. Failed subcalls still have nonnegative measured
correlation by the constant option on the adjusted labels. Only
two vectors at a time are enumerated, never a table of vectors.

The anchor f(x,u)(-1)^(nu . U(x,u)) is precomputed as a **single
row lookup**: each assigned x has just one u and nu. It therefore
uses the true table even if the eventual approximations at (x,u)
are inaccurate. For each basis index i form the coefficient bit

    c_i(x,y) = XOR_I [x in I] mu_(I,y),i,

zero on unassigned rows. Its price is poly(n)(X+Y^2/v) by one
list for each disjoint row set and one Y-column table per group.
XOR the bits c_i(x,y) AND U_i(x,y) into the prediction **after**
assembling the groups. Only the old programs at the current
address are now needed, at poly(n) times their maximum length.
Thus neither a factor Y nor a multiplication by (L3) is incurred
on the old programs. Substitution errors still propagate only on
the original union of exceptional points. Enlarging V0 by earlier
successes preserves this stronger hypothesis as well.

## 7. Scope and examples

**Strictness.** On n wires fix all but the last bit and toggle it
by Q=sum_{i=1}^r x_(2i-1) x_(2i), r=floor((n-1)/2). This uses
r positive Toffolis and is self-inverse. It satisfies (L2) in
one layer at k=2,W=1. In Q22 every non-affine element of V is
Q plus an affine bit. Under uniform x its absolute correlation
with any affine sign is <=2^(-r): each independent pair gives
absolute average 1/2 by summing the four inputs, and remaining
bits contribute at most one. A Q22 first nonlinear addition would
therefore have signed mean <=W 2^(-r), whereas (22.2) gives mean
>=1-(W+1) E/N. These are incompatible eventually at every allowed
parameter pair. Thus even arbitrarily many permitted layers do not
give this example by the original criterion.

**Further sufficient condition.** In Section 3 only the final
affine remainder is used. On a given chart slice, peel k-1 column
blocks of the prescribed recursive sizes. It suffices that every
iterated difference formed by fixing two alternatives in each
peeled block be affine on the remaining row bits. This is closed
under binary sums and includes any sum of functions each missing
one of the peeled blocks, even with large degree on the others.
One may therefore use such phases instead of polynomials provided
this condition holds on all needed banks in both orientations.
Unlike the degree condition it need not survive a change of chart.
If combining this option with Section 6, require it in the actual
slice coordinates after that section's change for the selected J.

No affirmative test here has been shown to pass on every short
NCT endpoint. No external primitive, experiment or new postulate
is used.
