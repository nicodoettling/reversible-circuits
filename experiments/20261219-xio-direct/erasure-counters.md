# Q59. An almost fully revealing starting comparison can suffice

20 December 2026. **Author proof, conditional reduction.** This
strengthens the sufficient specification of [Q55](counter-recursion.md)
in one direction at the expense of higher average accuracy. It
does not construct the required leaf publisher. Only a numerical
average error and a gap in the specified **full publication**
comparison are traded; this is not about identification of a
mode from an individual record.

## 1. Sufficient tradeoff

Use Q55's notation, shared public banks, residue outputs and cost
model. Write a0=ceil(sqrt(n)), delta0=2^(-a0). Fix any rational
xi>0. Choose an integer h>=6 such that h/(h-3)<1+xi, and put

    k=2^h,    s=ceil(a0/(h-3))+1,    d*=d+1+s,   B=ceil(n^(4/3)).
    D_i=4^i D,    H_i=H_d 2^((i-d)B)     for d<i<=d*.
    E*=C 2^floor(29 n^2/4).

The new sufficient task is the same as Q55 Section 1 but at d*
with width D_(d*) and box H_(d*), and the following two rates:

* At a uniform address on independent uniform A,y,u,a,
  Pr[circular error > E*] <= delta0^(1+xi).
* At all enlarged nonuniform poly(N) sizes on the supplied data
  A,theta,e,u,y=A theta+e, the gap for issuing (u,0) versus
  (u-theta,1) is <=1-delta0.

Here and below the issuer has bounded poly(N) time, price
L^(1-gamma) 2^o(n) for a fixed gamma>0, with fixed schedules
and total reading. The box exponent above n^4 is 7n^2+o(n^2),
since s B=O(n^(11/6)). In particular H_(d*)<=E*, and all
boxes divide q eventually. We obtain the original Q55 rates
at d and thus its implication for [Q18](plain-linear.md).
For example h=6, xi=2 works. No assumption of the stated
rates is proposed as a cryptographic premise.

## 2. A constant-size layer with real carry

Use K>=2 counters of J0>=1 bits each, M=2^J0. Both dimensions are
fixed constants. For parent mode a, take K-1 independent uniform
residues modulo M and let the last complete their sum to a
modulo M. Use standard representatives r_c, bits b_cj, and
publish

    w=(sum_c r_c-a)/M,        r0=u_private - sum_(c,j) u_cj.

Here 0<=w<=K-1. Retain the **actual** carry throughout. Use one
fresh lift, flag f, private mask u_cj, and shift V per bit with
(55.2)-(55.4) including the public preprocessing, **without**
repetition. Sum the corrected values with A r0 - w M y.
If the next layer has radius E_next and mean failure probability
p_next, this layer has

    E_parent=K J0 (E_next + H_next),    p_parent<=K J0 p_next.    (59.1)

Indeed (55.4) sums to the desired target with just the stated
perturbations. Under the ordinary law each child label and
column are independent uniform, since 2^j divides H_next and
the low digits of the box fill evenly. This holds conditional on
each bit and flag value; the child mode is fair by the flag.
The private vector is independent uniform by V, and the shifted
address is uniform independently in the single-child marginal.
Take a union bound, with no independence of errors required.

For comparison use Q55 Section 4 with the new indices. Write
u_private=u-a theta, u_cj=v_cj-b_cj 2^j theta. Then the only
dependence of the residual on counter data is

    r0=u-sum v_cj+w M theta.

As before, use fresh independent child boxes, paying at most
L M 2^(-B) per bit and per side. In particular with signs
k_f=(-1)^f and child values theta',e',v' supplied, reconstruct

    rho=theta'-k_f 2^j U theta,   h_box=e'-k_f 2^j P e,
    V=v'-U v_cj+f 2^j U theta.

These public fields, the parent fields, and the rest of the
observation can all be generated without any counter bit given
w and the child records (including their own descendant banks).
The child input inside each record is (v'-b' theta',b') for
b'=b_cj XOR f. Root A is uniform. Given A the edges (P,S,A')
are independent as in Q54, with reverse draw P,S freely and
A=P^(-1) A'U. For given A' and child mode, the channel supplying
theta',e',v',y', bank and list uses only this label and fresh
coins. This is exactly the star in [Q58](erasure-comparison.md);
(58.1) holds with rho there at most 2^(-D_i). The lift fields
are in the edge context, not in the child's individual gap.

Fix the flags and consider each possible w separately. A parent
test defines a test of the star with this fixed w; extend the
formula for r0 to all bit vectors, consistent or not. By Q58,
if the child gap is at most beta we can compare this test on
the two mode distributions using just w and independent erasures
of the K J0 bits, with reveal probability beta. Flip revealed
bits according to the fixed flags. There is one function per w
working for **all** bit vectors, so averaging over their genuine
joint distribution with w costs only eps per side. We never
condition the gap guarantee on a carry or on a particular
parent. Average the flags back.

## 3. What the carry discloses

Fix a mask of revealed positions. Suppose every bit position j
has at least one blank among its K copies. Select one blank
per position by the mask alone. Give the observer **all** the
other bits as well. In either mode the other bits are jointly
independent fair: for any such assignment, the selected bits
form one binary number uniquely completing the total modulo M.
Let R be the weighted sum of the others. Then

    w=ceil((R-a)/M).

Couple the other bits identically. The two carries differ just
when R=1 modulo M. Since K>=2, the others contain another full
independent set of bits, one per position, so R is uniform
modulo M. This gives distance 1/M with the extra disclosure,
hence at most 1/M without it. It also covers J0=1 and R=0.
For all other masks charge one. Consequently the parent gap is

    <= 1-(1-1/M)(1-beta^K)^J0 + 2 eps + 2 K J0 L M 2^(-B)       (59.2)
    <= 1/M + J0 beta^K         + 2 eps + 2 K J0 L M 2^(-B).

The same estimates would not follow just from indistinguishability
of a reader's separate row values. Q58 applies to the whole list.

## 4. Setting the layers

Use eps=delta0/128 at each of the added layers. The last two
terms together in (59.2) are eventually <=delta0/8, uniformly
for the fixed choices below. The Q58 requirement on label mixing
holds since D=N^Omega(1). Start at d* and go up s times with
K=k, J0=1. If the current gap is at most 1-delta, for
delta0<=delta<=1/k the next complement is at least

    (1-(1-delta)^k)/2 - delta0/8 >= k delta/8.

This uses 1-exp(-x)>=x/2 on [0,1]. At delta>=1/k the same
estimate at 1/k preserves at least 1/k by monotonicity and k>=8.
Thus a certified complement min(1/k,(k/8)^j delta0) holds
after j layers, reaching 1/k by s. This statement concerns an
upper bound on gaps, not a way of measuring the actual gap.

At the last added layer (parent index d), choose a fixed J0
with 2^(-J0)<=1/(128 C0), and then a fixed K>=2 with
J0(1-1/k)^K<=1/(128 C0). By the second line of (59.2) the
gap at d is <=1/(16 C0) eventually. By (59.1) the failure
probability is at most

    K J0 k^s delta0^(1+xi)
        <= K J0 k^2 delta0^(1+xi-h/(h-3)) = o(1).

The accumulated radius is at most 2 K J0 (2k)^s E* < E_d
eventually. These are precisely sufficient for Q55.

A Q58 descent multiplies the size plus auxiliary cost by at most
2^O(sqrt(n)), with constants depending on the fixed layer
dimensions. Across O(sqrt(n)) layers this is poly(N); the size
is multiplied, **not raised to a power** at each descent.
This composes with the Q55 proof budgets for each requested
exponent of negligible gap. Actual generation uses no estimates,
conditional trials or erasure tests. The extra tree size and
width factors are 2^O(sqrt(n)), with added arithmetic depth
O(sqrt(n) log n). As in Q55 Section 7 compute all residual dot
products in parallel, permute public rows in advance, and reuse
the same public trees at the specified indices. Price remains

    2^o(n) ( L^(1-gamma) + L^(1/4) ).

The constants here can be very large; the statement is
asymptotic. Q55's separate outer dependencies and all-tape
verification are unchanged.

**Unresolved.** It remains to construct a short publisher with
both rates from Section 1. A procedure that merely sometimes
withholds needed data and loses utility on all those same
calls is not supplied by the tradeoff. This result is a
sufficient specification, not a solution of comparison B.
