# Q131. No shared cut is needed between two triangular lists

20 December 2026. **Restricted unconditional construction.**
[Path sums, Q129](path-products.md), [two-list join, Q124](
one-sided-sweep.md), [direction model, Q128](direction-sweeps.md).
The clocked version below also removes the shared-cut condition
from Q128 Section 5 without reducing its numerical heavy-step
allowance.

## 1. Statement

Use N=2^n, any fixed polynomial source bound s, and positive n-wire
NOT/CNOT/Toffoli words (distinct wires, rightmost acts first).
Write y=P(x). A forward list consists of independent linear masks
of y, each given on the records as a degree <=D polynomial in x
and its predecessors. The reverse definition interchanges x,y.
Neither formulas nor masks are given. All degrees use squarefree
polynomials over F2. Use u=floor(n/4) and r=floor(n/2).

**Fixed-degree theorem.** For any fixed D>=2 it suffices that

1. the graph in (x,y) is the common zero set of degree <=D
   equations;
2. a forward list of length u exists;
3. a reverse list of length r exists.

In particular, two full degree-D lists always suffice. One full
list already implies the first condition by triangularity. The
short lists need not come from a single ordering or representation.
No low-depth bound, joint coincidence test or successful branching
search for a particular cut is assumed.

**Compiler conclusion.** There is deterministic bounded poly(N,s)
compilation on the same wires with exact correctness on every input
and eventual public length 2^floor((1-epsilon)n), epsilon>0 depending
only on D. All spellings of every qualifying endpoint give identical
complete words, including unequal lengths. This is gap zero for
comparison B even given both sources and any number of fresh calls.
Outside the class only length and correctness hold. The roles of
the two sides may be reversed. Sections 3-5 give another theorem
with a small growing degree budget and epsilon=2^(-26).

## 2. Fixed-degree proof

Compute a basis for degree-D graph equations by linear elimination
and check their common zero set on all formal pairs. Find the two
lists greedily: at each step take any new opposite mask expressible
in the stipulated degree using the current list, keeping the
polynomial. This cannot stall before the promised length: in a
witness list take its first member not in the current span. All
earlier members have linear representations using the current
masks and substitution does not increase degree. This argument
does not say that the two greedily recovered lists share a cut.

Apply Q129 with any fixed 1+x_D<c<2 to the u forward masks. Their
total literal price on affine substitutions of x is poly(n)c^u.
Choose rational 0<lambda<(1-log2(c))/4. This supplies condition 2
of Q124 with gamma=1/4. The graph test and the reverse list test
cost poly(n) by checking the equations simultaneously on proposed
values. In particular there is **no recursive evaluation of the
reverse rules**. Apply Q124 with sigma=min(lambda/2,1/8) and
epsilon=sigma/2^19. In its physical application use the existing
pile bits as in Q129 Section 4. Each input variable is a function
of the unchanged address bits after fixing the enumerated bits.
The larger constant bank is needed only inside individual forward
readers, and these return the required whole products on every
slot before the outer tests are composed. Use the same polynomial
time scans, deterministic choices, verification, startup, finite
conventions, fallback and padding as Q124.

**Two-pass example.** In independent hidden affine input and output
coordinates X,Y let

    F_i(X) = X_i + f_i(X_(i+1),...,X_n),
    G_i(Y) = Y_i + g_i(Y_1,...,Y_(i-1)),

of degrees <=D. Let L be any invertible affine map of the entire
register. Take the endpoint defined by G(Y)=L(F(X)). This is a
forward pass F in increasing order, then L, then the inverse pass
for G, again in increasing order. The latter uses already updated
controls. Both passes may update every bit. Solving the displayed
relation chronologically for Y gives a forward list of degree
<=D; solving F(X)=L^(-1)(G(Y)) in descending order gives a
reverse one. Removing the fixed constants from masks just changes
the rules' constant terms and affine substitutions. The two
passes need not agree on any coordinate basis at their junction.
This application is not the assertion that two arbitrary passes
have these two low-degree descriptions.

## 3. Clocked theorem

Set g=floor(n/2^22). Require exact degree-g closure of the graph
and a reverse list of length r of degree <=g. Suppose a forward
list of length u can be built by the following search. At step
j guess a nondecreasing integer timestamp t_j in [0,g]. With
the earlier masks z_1,...,z_(j-1), allow exactly the monomials
in X=x and these earlier bits satisfying

    total degree <=g,
    degree on z_i,...,z_(j-1) <= 4+t_j-t_i    for all i<j.       (131.1)

Choose the first eligible independent mask of y with a fixed
expression by elimination. Explore all clocks, **not all mask
choices**. The hypothesis here is success of this deterministic
test; Section 5 gives a sufficient gate condition. Merely having
some ordered list of this kind need not justify a greedy rule.
There are at most binom(u+g,g) complete clock choices. The graph
and reverse lists are obtained by elimination as before. Full
degree-g equations can be reduced to <=2n+1 equations as in
[the row note Section 2](binary-route/row-route.md); each new
equation halves the number of remaining false rows by conditional
expectation. For the reverse list use its r triangular equations.
Since

    sum_(a<=g) binom(2n,a) <= (2 e n/g)^g <= 2^(n/10000)

eventually, both membership tests have price poly(n)2^(n/1000),
including affine substitutions.

**Claim.** These conditions suffice for the compiler conclusion
with epsilon=2^(-26). It remains to obtain a sufficiently cheap
forward reader. The proof uses a window of fixed length k=4096,
a constant bank as large as needed, and c=15/8.

## 4. A price bound using the elapsed time between masks

Let L_j be the bank-letter price of the conditional transvection
for z_j on any specified pair as in Q129. Use its graph construction
on the preceding min(k,j-1) masks as local variables, with the
rule for z_j as readout. Write m=max(0,j-k-1) for the length of
the older prefix. Each requested edge weight is a coefficient
polynomial on X,z_1,...,z_m. It is a restriction of a **single**
rule obtained by grouping all its terms with a specified local
support. There is no substitution into that polynomial yet.
The total and suffix caps (131.1) for it hold with the later
time t_j and with the suffix ending at m, since removing local
variables cannot increase the old degree.

For each edge expand this coefficient by descending Horner as
in [Q127 Section 4](timed-sweeps.md), omitting subtrees without
monomials. Raw coefficients of old-variable monomials are
polynomials on X. Use transvection XOR by concatenation and AND
by the two-condition commutator with one intermediate bank bit.
Each multiplication duplicates its two operands twice, regardless
of their own complexity; it requires three distinct coordinates
and each operand can reuse the bank. For old z_i put d_i=4+t_j-t_i.
It can occur with each subset of <d_i later old variables at most
once before these repetitions. Each such path has <=d_i products
above z_i. The number of copies of its word is at most

    2^d_i sum_(a<d_i) binom(m-i,a) <= 2^(6d_i+(m-i)/16),           (131.2)

by evaluating the binomial generating function at 1/32. All
other terms per edge cost <=poly(n)2^(n/1000) by the preceding
entropy estimate, balanced raw monomial products and at most
2^g repetitions. The term also covers unit and zero edges.
Crucially we pay for substituted copies of the old programs,
not for new launches of a computation with the full old
coefficient degree on each layer.

Claim by induction that, for A=poly(n)2^(n/1000) with a large
enough constant,

    L_j <= A c^j 2^(4k t_j).                                     (131.3)

The absolute number of graph edges in a window is bounded by
a constant, even at maximal local degree: at most
(k+2)4^k by taking <=2^k vertices per layer and <=2^k edges
per vertex. Include the four copies of the edge sequence and
all additive terms in half the allowance by enlarging A. If
m=0, no old substitutions remain.

For m>0 put Delta=t_j-t_(j-k). Substituting (131.3) into
(131.2) and dividing by A c^j 2^(4k t_j), the ratio per edge
from all old substitutions is at most

    2^24 c^(-k-1) 2^(-(4k-6)Delta)
        times sum_(h>=0) (2^(1/16)/c)^h
      <= 2^26 c^(-k) 2^(-(4k-6)Delta).

Here h=m-i, and t_i<=t_(j-k). For Delta>=1 the product of
this bound with 4(k+2)4^k is <1/2. For Delta=0 every rule in
the window and the readout have local degree <=4 by (131.1)
at i=j-k (or zero local dependence for that first rule).
By Q129 Section 3 with x=33/40, x^3(1+x)>1, the edge count
is at most

    (k+2) (40/33)^4 (73/40)^k (k+1)^4.

Indeed x^(-3)/(1+x)<1, so the same layer bound applies with
this rational upper approximation. Four times this count
times 2^26 c^(-k) is <1/2 for k=4096. This proves (131.3).
It uses a fixed window **only for graph construction**; the
polynomials may still involve the whole earlier history.

Since (15/8)^12<2^11, the total price for u labels has exponent
at most

    n/1000 + (11/12)n/4 + n/256 <= (1/4-1/64)n

up to polynomial factors. This gives Q124 with gamma=1/4 and
lambda=1/64. The graph test fits lambda n/4 and the reverse
row test now costs poly(n)2^(n/1000) rather than poly(n).
This changes the reverse contribution in Q124 Section 3 from
r to r+n/1000, still less than n-3 lambda n/4. All collision
and padding estimates remain valid. With sigma=1/128 this
proves the clocked claim.

## 5. Application without the rank-overlap condition

Use [Q128 Section 5](direction-sweeps.md), including arbitrary
affine interleaving. In each orientation bound the number H
of charged hidden steps by 4+3H<=g. There is **no condition
on the intersection of prefix and suffix direction spans**
or on the number of light steps. The Q128 proof supplies
full triangular lists of degree <=g, hence graph closure
and the reverse list. In the forward traversal take common
masks first and then the visible steps as there.

At a node, consume actual visible labels already covered by
the chosen span, freezing their affine representations as
soon as consumed. At the first missing one take t_j equal
to three times the number of charged hidden steps consumed
so far. Common labels can be processed at time zero. By
Q128 Section 5 each visible rule has degree <=4 before
eliminating the charged scalars. At the time of insertion
of z_i the older hidden definitions used no labels from i
on, because earlier representations were frozen. Eliminating
the subsequent charged scalars first increases the suffix
degree by at most three per scalar, exactly as in Q127.
Thus the missing mask is eligible under (131.1). Append the
algorithm's choice, not necessarily this mask. No advancement
of the true traversal is required: at the next step the same
true mask, if still missing, is still eligible. Timestamps
are nondecreasing and the full visible basis cannot all have
been covered before u independent choices. Induction therefore
exhibits a successful clock, with no need to identify the
true chronology or the two sides' shared register.

More generally if in each direction the longest chain of
hidden scalar dependencies in Q128 Section 6 has **constant**
length, the full lists have fixed bounded degree and Section
2 applies, even without the charged-count or rank restrictions.
The argument does not bound that chain or the charged count
for general polynomial-size words.

## 6. Additional concrete classes

Two consequences of the reviews use only zero clocks.

* In a hidden affine sweep of single-target additions as in
  Q125, allow all update degrees to be as large as g. For
  the first u updates require only **degree at most four in
  preceding output variables**, counting their factors in each
  monomial, not the untouched inputs. The first missing true
  output mask remains eligible after any greedy choices at
  timestamp zero: linear substitutions for its preceding
  masks preserve this separate degree bound, and raw x
  substitutions introduce no previous-mask factors. The two
  full triangular orders give graph closure and reverse
  verification at degree g. No feedback bound is imposed
  on the other three quarters.
* Write P=S_2 S_1, with each S_i a quadratic sweep and
  arbitrary affine coordinate choices at their ends. Suppose
  the **net** coordinate degrees of S_1 and S_2^(-1) are
  <=floor(g/2). In the forward traversal through S_2 substitute
  the coordinates of S_1(x) for its raw inputs. Every resulting
  rule has degree <=g and degree at most two in the preceding
  masks. In reverse traverse S_1^(-1) with raw inputs supplied
  by S_2^(-1)(y). This gives both full lists and the same
  zero-clock success, allowing a full second pass with
  incompatible bases and no rank-overlap condition. The
  algorithm does not have to find the junction or the inner
  polynomials; the degree bound certifies that elimination
  will find valid rules.

These are sufficient conditions on available representations.
A small number of coordinate polynomials in a representation
does not by itself bound their degrees as functions of the
starting register.
