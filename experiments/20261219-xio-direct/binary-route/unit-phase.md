# Unit phase from a single mode on filtered public rows

20 December 2026. [December B](../plan.md), [Q91](../unit-phase.md)
Section 1. **Keep, conditional constructive reduction, not a full
issuer.** There is no new primitive premise. The remaining call
has just one ordinary matrix product, **no mode or extra public
column**, and a constant comparison budget. The two keys are
fresh random vectors. Only the law used for printing the public
rows in the comparison changes. The filtering is in the proof;
the issuer receives no second key.

I give the simplest version first. Section 5 allows *any fixed
positive advantage* in predicting the ordinary leading bit,
with a fixed odd multiplier in the filter instead. The signed
weight in the [checkpoint](unit-phase-checkpoint.md) is not
needed for either version.

## 1. Sufficient task

Use N=2^n, n/4<=h<=n-3 and Q91's I=2^floor(h/2), d=n^C,
ell=2 ceil(n^4/2), q=2^ell, p=2^floor(ell/4), M=q/p,
B=2^(n^2). All matrix arithmetic is modulo q. Put

    t=ceil(n^(3/2)),   R=2 ceil(log2(n+2)),
    D_i=4^(i+1)d,      D=D_R,                  L=I/4,
    H_i=M 2^(4t(i+1)),                      0<=i<=R.

Use the large branch where L is integral and H_R/q<=2^(-n^2).
In particular D=poly(n). Let chi(z)=exp(2 pi i z/q),
C(z)=1[z mod q in [0,q/4) union [3q/4,q)]. Thus the filter
tests equality of the first two bits, with half-open endpoints.

Seek a bounded poly(N) issuer **F(A;v)** on L public rows of
width D and a private D-column. Write F_i in {+1,-1} for its
sign. Use Q91's fixed one-bit schedule, including arbitrary
allowed common preprocessing of A, and L^(1-gamma) 2^o(n)
letters for some fixed gamma>0. Normalize by the fixed
whole-product test if needed. No row-selection information or
auxiliary bit is given to F.

* **Utility:** on independent uniform A,v, uniform i and fresh coins,
  require E F_i Im chi(A_i v) >= 1/8. For example, ordinary
  leading-bit success >=3/4 suffices: for v with any odd entry
  the mean absolute sine is (2/q) cot(pi/q), tending to 2/pi;
  the exceptional probability is 2^(-D) and each error costs <=2.
* **Comparison:** draw v0,v1 independently uniformly. For their
  given difference w=v0-v1 with an odd entry, independently sample
  each public row A_i uniformly subject to C(A_i w)=1. Use
  ordinary uniform A in the exceptional all-even case. Compare
  the **same algorithm** F(A;v0) and F(A;v1), retaining both
  keys, A and the entire publications. Require gap at most
  1/(32 C1) eventually at all enlarged nonuniform poly(N) sizes,
  with C1 from [Q56 Section 1](../counter-bit.md) for tau=1/128:

      K = least power of two >= 2^40/tau^2,   C1=2^100 K^2.

For a supplied w with an odd coordinate exactly half the possible
rows pass. Independent bounded rejection on fresh uniform rows
with n^2 attempts and a fixed default changes the ideal law by
<=L 2^(-n^2). This just generates the public comparison experiment
from the supplied keys. No test on an unknown parameter is used.

## 2. A mode-free leaf of the counter recursion

At level R of Q56 with I addresses, write A0,y for the public
matrix and column, u,a for the private vector and bit. Take the
first L indices i for which C(y_i)=1, in order. Call F on the
selected A0 rows, with v=u, irrespective of a. Use its signs
there and +1 elsewhere. If fewer than L indices pass, use the
constant answer everywhere and a padded dummy. The active-row
flag, rank of a selected address, restricted matrix and F's
public inputs pulled back to the original addresses are common
preprocessing. Use an arbitrary fixed address on unused rows
before the final multiplexer.

**Utility.** On uniform A0,y,u,a the count is binomial(I,1/2);
the shortfall probability is <=exp(-I/8) by the bounded-variable
tail bound. Conditional on the entire filter pattern and success,
the restricted matrix and v have the exact ordinary law. The
selected y entries are independent uniform on the half-circle,
independent of the entire F input. The first moment there is

    E chi(y_i) = (2/q)(cot(pi/q) - i).

Indeed sum the geometric progression on [-q/4,q/4). If the
ordinary sine mean of F is c, the mean against the sine of
A0_i u+a y_i, averaged over the selected addresses, is at least

    c (1+(2/q) cot(pi/q))/2 - 1/q.

Only the selected-address average of F is used; selecting the
first L is therefore fine. Off that set the constant sign has
zero sine correlation for u with an odd entry by the independent
unused uniform rows, losing at most 2^(-D) overall. Thus after
the L/I=1/4 factor the full correlation exceeds tau eventually.

**Whole comparison.** Here y=A0 theta+e with e in H_R-boxes,
v0=u, v1=u-theta. The two endpoints are independent uniform
before A0 is drawn. Except with probability 2^(-D), theta has
an odd entry. Conditional on such a theta, A0_i theta is uniform.
In the routing only, use C(A0_i theta) instead of C(y_i). By
two endpoint strips a joint change costs at most

    eps = 2^(-D) + I (2 H_R+4)/q

per side, even retaining the original A0,y,e and all other data.
On the modified law the I flags are fair independent conditional
on the keys. On success the selected rows are exactly the rows
of the Section 1 comparison.

To supply the entire comparison context given that call and
its keys, draw the flags first. Return a constant test on an
all-even difference or shortfall (the latter publication is
common). Place the supplied rows in their prescribed positions;
generate every other row independently by its own pass/fail
rule, **including any later passing rows**. Draw e independently,
set y=A0 theta+e, and use the modified routing to generate
all pullbacks, slots and auxiliary fields. The sign of the
challenge is never needed. This is the joint law, not an
application of a marginal gap after conditioning on a bank.
Bounded row draws cost at most I 2^(-n^2) per side. The total
leaf gap is at most

    1/(32 C1) + 2 eps + 2 I 2^(-n^2) <= 1/(16 C1)

eventually. The fixed extra address multiplexer costs a constant
number of copies of F; no I-row table is printed privately.

## 3. Quantitative use of Q54-Q56

Use [Q56 Sections 2-3](../counter-bit.md) at the **single**
modulus q, dimension D_i, I addresses and widths H_i above.
The internal inputs used are its sine estimator, the signed
two-counter calculation of [Q55 Sections 4-6](../counter-recursion.md)
and [Q54](../counter-product.md)'s two-record and projection
bounds. These are constructive lemmas, not security assumptions.
Here are the parameter checks for this use outside their original
exponential-width setting:

* For j<t, 2^j divides H_(i+1); each translated column plus its
  fresh box is uniform on the ordinary law. The rotation error
  is <=2 pi H_R/q. The box change in each comparison costs
  <=I 2^(-3t), and the counter-wrap modifications cost O(2^(-t)).
* The rank and variance terms are bounded by 2^(1-2D_i) up to
  the constants in Q56; the two-record label parameter is at
  most 2^(-2D_i). Since C is sufficiently large, D_i>=4 n^C
  absorbs all polynomial losses in the term 2^(-t/2).
  No need for D_i=N^Omega(1) here: the task budgets are
  nonuniform poly(N), not polynomial in D_i.
* With K(j+1)^6 repetitions Q56 preserves sine mean >=tau and
  gives parent gap <=C1(b^2+Q^(-1/2)+2^(-t/2)) from a child
  gap b, with its alternative linear polynomial loss. For a
  requested exponent c0 take the deepest ceil(log2((c0+4)n))
  layers with a_j=2^(-2^j)/(4 C1), Q_j=ceil((4 C1/a_j)^2)
  as in Q55. The starting gap is <=a_0. Each of the three
  terms including its prefactor is <=a_j/4 eventually, and
  sum log Q_j=O_c0(n). The remaining linear losses multiply to
  2^O(log^2 n). This uses only polynomially enlarged test sizes.

Consequently one has a top call on I rows and 4d columns with
uniform-input sine mean >=tau and negligible comparison gap b0
on (v,0) versus (v-theta,1) for y=A theta+H_0-box noise,
including the whole public bank. Repetitions and arithmetical
widths per layer are polynomial in n. The total tree has
2^O(log^2 n) nodes, retaining the length saving.

## 4. One more layer for both Q91 moves

Write Z=[L0 | y] and x=(u,z). Generate two independent uniform
t-bit integers, with bits c_j indexed here by j=(b,r),
b in {1,p}, 0<=r<t and weights mu_j=b 2^r. Draw independent
uniform d-columns u_j. Release just the residuals

    u_* = u - sum_j u_j,              z_* = z - sum_j mu_j c_j

and the following trials. For each j take n^8 independent
repetitions of Q56's lifted estimator, with 2^r replaced by
mu_j. Explicitly, let P be a uniform XOR permutation of rows,
s a fair sign, f a fair bit, k=(-1)^f, U=[Id;S] with S uniform
3d by d, X uniform I by 3d, rho a uniform 4d-column and h0 an
independent H_0-box column. Use common preprocessing

    A=[P L0-X S | X],             A U=P L0,
    Y=s k mu_j P y + A rho + h0.

With fresh uniform 4d-column V per private use, release V and
the Section 3 call on A,Y with

    c'=c_j XOR f,               v'=s U u_j + V - c' rho.

Do not expose the counters or the call keys. For original i set
w_j=(L0 u_j+mu_j c_j y)_i and e0=(A V)_(P i)-f s mu_j y_i.
The call's true phase at P i has argument

    s w_j + e0 + c' h0_(P i).

**Reading.** For its returned sign F use the unit vector
sqrt(-1) s F chi(-s e0). Average separately for each j.
As in Q56, after division by chi(w_j), averaging over V removes
the dependence on u_j; averaging over the two signs gives the
sine moment and over f and P gives the required uniform mode
and address. The discarded rotation costs <=2 pi H_0/q.
For fixed P,s,f the base [P L0 | s k mu_j P y + h0] is
uniform: every mu_j divides H_0. Thus the Q54 last projection
bound applies. For alpha=1/(1024 t) the conditional mean after
division is within tau alpha/32 of the global sine mean except
on parent probability <=8 2^(1-2d)(128/(tau alpha))^2 per
bit and mode. This is over the ordinary parent, not conditioned
on a comparison.

The Q56 dyadic grid estimator with target alpha and n^8 trials
then has angular error <=alpha in turns except with probability
<=4 exp(-n^8 tau^2 alpha^2/1024) plus that parent exception.
Sum angles and add the phase of L0_i u_*+y_i z_*. By the
residual identity the total is within 2t alpha=1/512 turns
of Z_i x except with negligible probability by union bound.
Take the leading half-turn bit. At uniform x with an odd entry
the original phase is uniform, so disagreement costs at most
4/512+4/q plus the estimation exceptions and 2^(-(d+1)).
In particular Q91 (91.1) holds with delta=1/2 eventually.

**Comparison.** At the Q91 change x -> x+b(theta;-1),
decrement the b counter modulo 2^t, preserving its law.
Charge the single wrap 2^(-t). Off wrap, denoting bit
changes by Delta_j, sum mu_j Delta_j=-b. Translate

    u'_j = u_j - Delta_j mu_j theta.

Both released residuals agree exactly. In one trial put

    theta' = s k mu_j U theta + rho,
    e' = s k mu_j P(eta - M e_a) + h0,      Y=A theta'+e'.

The shift of h0 has a lift of size <=2^(t+1) M: for b=p
the marked term is zero modulo q and p B<M eventually.
For the other counter use 2^r M directly. Replace e' by
independent H_0-boxes, computing h0 by subtraction even on
the extra endpoints. This costs <=2 I 2^(-3t) per trial.

For the full embedding use neutral uniform g_j=u_j+c_j mu_j theta.
The two trial keys are indexed by their own modes as

    v0 - c' theta',       v0=s U g_j+V-s f mu_j U theta.

Given a child comparison, choose P,S,s,f freely, set
L0=P^(-1) A U, X to the last 3d columns of A, sample the
outer theta,eta,x, counters and g_j directly, and obtain
rho,V,h0 from the three translation equations. Conditional
on P,S the map (L0,X) to A is bijective. Conditional on the
outer data theta',v0 are independent uniform by the two fresh
translations. The challenge bank is used unchanged, and all
siblings and the two residuals can now be generated without
the challenged mode. Reverse the comparison for a reverse flip.
Telescope the complete lists, leaving unchanged trials fixed.
A sufficient Q91 bound is

    beta <= 2^(-t) + 2t n^8 (b0 + 4 I 2^(-3t)).

It is negligible uniformly in the chosen row and both steps.

**Price.** The top layer uses only polynomially many calls,
poly(n)-bit residue arithmetic and polynomial grids. Carry-save
trees, parallel comparisons and balanced sums take O(log n)
depth above the independent trial products as in Q56. No serial
phase unwrapping is needed. Rank routing at the bottom, row
renamings and descendant tables are precomputed from Z and
independent public tapes; a scheduled instruction uses one
pulled-back bit, common to all columns. Residuals, V and all
other private choices are literal fixed-slot options. Including
whole-product copies and inverses, the per-query cost is

    2^O(log^2 n) (L^(1-gamma) 2^o(n) + poly(n)).

This fits Q91 with any fixed smaller saving, and its Section 5
charges poly(n)(I+J) per scheduled instruction. All samplers
are bounded poly(N); use fixed tie rules, default products and
the existing finite cutoff. No stage needs an inconsistent-row
interpretation for correctness.

## 5. Variant: arbitrarily small fixed top-bit advantage

Here is an optional modification of **only** Sections 1-2.
Suppose the ordinary requirement is merely

    E F_i (-1)^top(A_i v) >= epsilon

for a fixed explicit epsilon>0. Choose a fixed K0 large enough
that sqrt(2/K0)<epsilon/8. Use the positive odd integers j<=K0
and a fixed odd multiple D0 of all of them, strictly larger
than K0, e.g. three times their product with an extra odd
factor if necessary. In the **single** comparison law use
C(D0 A_i w)=1 instead of C(A_i w)=1. It is still a half-row
filter. Set W0=sum_j 1/j and use any fixed dyadic
0<tau<=epsilon/(128 W0), recalculating K,C1 accordingly.

For clarity, on the q-grid the discrete sine expansion of the
half-turn sign taken at the midpoints z+1/2 has coefficients

    a_j = 4/(q sin(pi j/q)),        j odd, 1<=j<q/2.

Sum the geometric series on the first half, subtract its
translate on the second and pair the two conjugate frequencies.
There is no constant or Nyquist term for q divisible by four.
These midpoint sines are orthogonal with squared mean 1/2,
and a_j<=2/j. Omitting frequencies above K0 costs at most
sqrt(2/K0) in L2. For the fixed retained frequencies replacing
the midpoint by z and a_j by 4/(pi j) costs o(1) uniformly.
The ordinary A_i v is uniform except when v has no odd entry;
on that exception the fixed truncated sum is bounded. Hence
for c_j=E F_i Im chi(j A_i v),

    sum_j c_j/j >= pi epsilon/8

eventually, by Cauchy-Schwarz, with no premise on the signs
of individual harmonics.

Choose j publicly with probabilities (1/j)/W0, to n^2 bits
precision. Use the filter C((D0/j)y_i) on the parent and
call F on j^(-1)u, with inverse modulo q. In the comparison,
the leaf keys are v0=j^(-1)u, v1=j^(-1)(u-theta). Thus the
unperturbed filter is exactly C(D0 A0_i(v0-v1)) for **every**
j. The noise is multiplied only by the small integer D0/j;
it is never multiplied by a modular inverse. The Section 2
simulation chooses j independently, sets u=j v0 and
theta=j(v0-v1), and pays at most D0 times the strip term.

On the ordinary side the unmarked sine contribution averages
to at least pi epsilon/(8 W0) before the mode and routing
factors. For a=1 the residual first moment on a selected row
is O(D0/q): for h0=D0/j>1 odd, sum chi(h0^(-1) z) on
[-q/4,q/4). The nonzero least absolute representative of
h0^(-1) has magnitude >=(q-1)/h0 since h0>1. The geometric
sum divided by q/2 is therefore O(h0/q), using
sin(pi x)>=2x for 0<=x<=1/2. This bound holds regardless
of the returned sign given the restricted matrix and key.
After the factors 1/2 and 1/4 the result exceeds the stated
tau eventually. All other steps and prices are unchanged.

## 6. Binary public rows instead

The following combines the filter with the soft version of
[the Q56 review, Sections 3-5](../review-q9-q11/counter-bit.md).
The binary rounding and square-wave integral there are prior
work. The mode-free, no-offset interface and conditional row
simulation are the additional steps here.

Put r=D ell and Q the least power of two >=n sqrt(I(r+2)).
Use L=I/4 as above, and write S(z)=(-1)^top(z) at the specified
modulus. A sufficient call has **only** a public binary L by r
matrix X and a private r-vector V mod Q. On independent uniform
data require mean sine correlation >=1/8 at a uniform address
against X_i V/Q in turns. Ordinary leading-bit success >=3/4
again suffices since a nonzero binary row gives a uniform sum.
For comparison draw V0,V1 independently uniformly. Sample each
row independently by proposing fair binary strings z and accepting
with probability

    f(z(V0-V1)/Q),         f(t)=3/4-dist(t,Z) in turns.

Use the first accepted row, with the same bounded-draw convention
as in Section 1. Compare calls on V0,V1 with both supplied,
same gap and price as Section 1. Here log Q=O(n), r=poly(n).

For the Q56 leaf, expand each A0 entry into ell binary digits
with weights 2^j, making I rows X. Independently round each
Q 2^j u_i/q without bias to its neighboring integers, modulo Q,
giving W(u). Round Q y/q to nearest integers yhat with fixed
ties upwards. Take public uniform sigma mod Q and Y=yhat+X sigma.
Pass each row with probability f(Y_i/Q) with independent public
coins. Use the same first-L routing. Draw and release fresh
uniform rho per use. Call the issuer on

    V=rho+W(u)-a sigma

and multiply its sign on a selected row by the sign of
cos(-2 pi X_i rho/Q), with fixed boundary ties. Others give +1.

On honest inputs Y is independent uniform given X,sigma and
the flags are fair independent. Conditional on flags the rows
are still uniform. Change variables from rho to V, then condition
on the public fields, a,V and the issuer coins. The true turn
x=(A0_i u+a y_i)/q is uniform on the q-grid for an odd-entry
row; u was not conditioned away. The cosine argument in turns
is within (r+1)/Q of x-(X_i V+a Y_i)/Q. Integrating
sin(2 pi x) times the sign of cos(2 pi(x-k)) gives
(2/pi) sin(2 pi k). The grid and shift errors cost
<=2 pi/q+8((r+1)/Q+1/q) by the two boundary strips, even
without independent rounding error. The exceptional row costs
O(2^(-D)). On a passing row the conditional first moment of
Y_i/Q is real, tending to 2/pi^2 by integrating 2f times the
cosine. Hence the full correlation is at least
(1+2/pi^2)/(4 pi) times 1/8 minus o(1), above 1/128.

For comparison set W0=W(u), W1=W(u-theta), Delta=W0-W1
with separate rounding tapes. Then V0=rho+W0 and
V1=rho+W1-sigma are independent uniform conditional on the
base data and rounding tapes. Replace the flags by ones of
probability f(X_i(V0-V1)/Q). The circular discrepancy from
Y_i/Q has second moment <=(H_R/(2q)+1/Q)^2+2r/Q^2:
expand both true products and use the centered independent
roundings before conditioning on flags. The square-root
probability distance for each Bernoulli pair is at most
sqrt(2) times the discrepancy since f is 1-Lipschitz and
lies in [1/4,3/4]. By multiplying affinities and Jensen, the
entire change costs at most

    sqrt(2I ((H_R/(2q)+1/Q)^2+2r/Q^2))=o(1)

per side, enough **before** the recursion. For public pass
coins apply the same conditional kernel on both laws: given
the bit draw uniformly in its original Y-threshold interval.

Given the two keys, first sample I independent auxiliary fair
rows and their new flags to generate the pattern alone. This
avoids assuming the pass probability averaged over rows at
fixed keys equals 1/2. Keep the auxiliary rows except that
the first L passing rows are replaced by the supplied rows.
Conditional on the pattern these are precisely independent
accepted rows. Shortfall is a common dummy. Assemble A0 from
the resulting X, draw the parent theta,e,u and both rounding
tapes, and set sigma=V0-V1-Delta, rho=V0-W0. Rebuild Y and
the real conditional coin kernel, keeping the supplied
publication on the selected rows. All rejection steps have
success probability >=1/4; n^2 attempts give negligible total
loss. This regenerates both sides with no issuance sign.
The extra dot and cosine-sign test are polynomial-size
whole-product programs by the same carry-save arithmetic.

**Remaining constructive step.** Issue the short single-mode
program of Section 1 (or its Section 5 variant) with both
properties. The reduction removes the selector and both step
sizes from the last issuer, but does not itself construct that
issuer. No conclusion about any underlying premise is used.
