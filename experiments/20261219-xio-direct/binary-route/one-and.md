# One AND: mixed terms and a noisy alternative

20 December 2026. [Checkpoint](one-and-checkpoint.md).
[Q81 Section 2](../single-squares.md), [Q80](../quadratic-blocks.md),
[December B](../plan.md). **Keep, partial.** Binary arithmetic,
N=2^n, rightmost first. No additional premise. The first construction
gets both properties exactly on a restricted set of changes. The
second gets unrestricted utility and a comparison of the tags only.

## 1. An exact whole-word issuer for correlated changes

Write T=CS=M^(23/24+o(1)), and write L,R for the T-bit lists.
In an M-vector expression read the left list at (z,x), the right
at (z,y); products are pointwise. Write

    Y = mu W + H u + L R.

Fix public binary matrices P,Q of size T by a, on the two lists
respectively, independent of the private choices. Allow simultaneous
changes (P t,Q t) for any a-vector t. Independent changes are included
by padding opposite column sets with zeros. Suppose the following
public expressions are given in a dictionary J of w address columns:

    P_i Q_j + P_j Q_i = J b_ij,            i<j,                 (1)

where subscripts mean columns. All data are constructible in bounded
poly(N) time. Empty widths are legal. One may simply list all nonzero
polar products as J, with unit coefficients. No smallness condition
on the lists themselves is needed beyond their Q81 sizes.

**Proved.** There is an issuer of summed options

    poly(n) (1+D+T+a+w)                                         (2)

correct at every address on every input. Its entire program laws
coincide for every two equal-Y inputs with the indicated change,
even given both inputs, H,W and the bank. In particular it has
Q81's utility with d=1. For a fixed power saving in (2) the
comparison restriction, not the price or accuracy, is the issue.

**Construction.** Sample a fresh uniform a-vector s and form tags

    U=L+P s,        V=R+Q s.

For these tags define the linear map on free coefficients

    F(c,d,l,g) = c W + H d + V (P l) + U (Q l)
                    + sum_i l_i P_i Q_i + J g.

The final two terms account for the diagonal and off-diagonal terms
of the product. In fact for the known vector

    v=(mu,u,s,sum_(i<j) s_i s_j b_ij)

we have U V + F(v)=Y, since s_i^2=s_i. Sample a uniform offset
in ker F by homogeneous binary elimination on the explicit columns
and fair independent coordinates in a basis. Use only U,V and v
plus that offset as the description for the deterministic reader;
no separate s, pivot choices or original coefficients appear.
All these operations have worst-case poly(N) cost. There is no
search for another opening. The reader need not enforce the
quadratic constraints on the masked coefficients.

**Comparison.** Couple s to s+t on the other side. The two tag
pairs are equal. Given these tags the printed coefficients are
uniform on the same affine coset, because their two starting
vectors have the same image Y+UV. This remains true if a tag
pair has many preimages: each preimage yields that same uniform
law. Thus the compiled words agree in law, including all unused
positions. The coupling is a proof only; neither issuer gets t.

**Physical cost.** The bank contains public address tests only.
Use scans of T private bits per tag via projected point tests,
and dot products with the public P,Q,H,J, diagonal and W columns.
Multiply each completed sum by its tag once, not once per
coefficient. U,V are private response data, not public coins.
Use [the whole-product rule](shares.md#6-literal-price-and-remaining-step)
of Q80 Section 1: a long XOR uses controlled double transpositions
and two conjugate copies for a cycle; each AND here costs a constant
number of whole copies. There are a constant number of layers.
This gives (2) counting all alternatives and uniform padding, with
identity or the designated cycle on all five states.

## 2. Concrete regimes

* With separate p and q columns one can use a=p+q, w=pq. For
  instance allow arbitrary left changes (p=T) and up to M^(1/48)
  prescribed independent right directions. The exponent is at
  most 47/48+o(1), including simultaneous changes. With q=0
  there are no mixed columns.
* Partition the squares into g=ceil(M^(1/3)) public classes.
  Replicate one arbitrary S-vector of *changes* per class on
  each side, optionally with fixed coordinate permutations
  different at every square. The starting lists need not be
  replicated. Each individual square has both full projections;
  all squares can change simultaneously, subject to the class
  correlations and legal final lists. Here p=q=gS and
  pq=M^(3/4+o(1)), so (2) costs M^(23/24+o(1)).
* Further, on two disjoint sets of squares allow arbitrary
  independent left-only and right-only changes, respectively,
  using the class rule on the remainder. The additional a is
  at most T; no mixed columns are added, by disjoint support.
  Thus even two linear-in-T widths can fit together.

These are not guarantees for Q81's independently capped E' against
arbitrary E. For instance taking independent coordinate directions
on both sides in every square puts every cell indicator in (1);
the dictionary in this proof then needs width M. One cannot choose
the classes after receiving the two lists.

## 3. Unrestricted utility with product error

For a different issuer let k'=2^(2 floor(b/96)), p=(k')^(-1/2).
Take independent fair T by k' matrices P,Q as bank coins, fresh
uniform vectors s,t and fresh iid rate-p noises e,f on the two
lists. Use tags and formal expressions

    U=L+P s+e,      V=R+Q t+f,       X=U+P s,       Z=V+Q t.

Read mu W + H u + L Z + X R + X Z. This is exactly Y+e f since
(L+X)(R+Z)=e f. Implement it by the same uniform homogeneous
offset rule, with constant UV and free linear coefficients for

    mu,u,L,R,s,t, L tensor t, R tensor s, s tensor t.

In order, after the W,H terms the corresponding expressions are
L V, U R, V(P s), U(Q t), L(Q t), R(P s), (P s)(Q t).
The last three use the free lifted arrays, not products of the
new coefficients. For L tensor t, scan the T entries for each
fixed column j, multiply by Q_j once, then XOR; likewise for
R tensor s. The last array uses the public column products.
This costs

    poly(n) (1+D+T k'+(k')^2) = M^(47/48+o(1))

options on every tape, with the same bank and whole-word conventions
as above. Every fixed cell has independent e,f bits, regardless of
the private data. Thus even conditional on A,G,Y in Q81's utility
experiment the mean sign equals (-1)^Y_m (1-2p^2). This meets,
for example, d=1/2 for all large n. No independence across cells
is used.

**Conditional tag comparison only.** By the ordinary binary
comparison of [Q8 Section 1](../sparse-transfer.md) at dimension
k' and T samples, gap eta at enlarged nonuniform poly(N) sizes,
the pair of tags together with P,Q costs at most 2 eta to replace
by independent uniform strings on either side. Each replacement
is just a known translation; the other matrix and its response
are sampled independently. Both Q81 inputs and their public
context may be fixed first. T is polynomial in k', and the
additional exponent relating N and k' is constant in Q81's range.
This argument costs at most 4 eta between the two tag laws.

**First open step.** Compare the *joint* response after the
homogeneous offset, for Q81's full pair law. Given matching tags
and matching product errors, the same-image proof in Section 1
would give identical conditional whole words. But the product
error uses those very tag coins. The ordinary replacements above
do not supply it for issuing the rest of the response. The
one-cell sign estimate is not a bound for this joint comparison.
No auxiliary comparison premise is used or proposed, and no
unrestricted Q81 publisher follows here.
