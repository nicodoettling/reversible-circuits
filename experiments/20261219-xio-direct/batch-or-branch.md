# Q125. Every bounded-degree sweep in hidden affine bases

20 December 2026. **Author proof of a restricted unconditional
construction.** [December B](plan.md), [two-list join, Q124](
one-sided-sweep.md), [degree flags](review-q9-q11/from-source.md),
[omission and triangular rules, Q123](omit-coordinates.md).
No favorable coefficient distribution, shallow ends, visible
order, matching of input and output labels, or supplied set
of candidate bases is required.

## 1. Statement

Let N=2^n, fix any polynomial source bound s and integer D>=2.
Use positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost symbol acts first). Consider endpoints admitting a
representation in **some** affine input and output coordinates
X and Y, each an invertible affine relabeling on its own side,

    Y_i = X_i + Q_i(Y_1,...,Y_(i-1), X_(i+1),...,X_n),
    i=1,...,n,     deg Q_i <= D.                                 (125.1)

Use squarefree degree over F2. These are current-wire updates
in chronological order. Zero updates are allowed. The Q_i may
be dense and may use all the indicated controls. In particular
this includes any quadratic sweep after independent arbitrary
affine changes at the two ends. For fixed D such sweeps have
polynomial-size gate implementations eventually, by one
controlled addition per monomial with a spare bit for D>2.

**Theorem.** A deterministic bounded poly(N,s) compiler gives
identical complete words for every pair of descriptions of
such an endpoint, including unequal lengths. The eventual
public length is 2^floor((1-2^(-26))n). The same n wires are
used and every output gives the right permutation on every
input. The comparison gap is zero for this class, even given
both sources and arbitrarily many complete fresh outputs.
The algorithm needs only the common table on successful
inputs. Outside its tests, only length and correctness hold.

The proof works more generally with the following hypotheses.
Use raw coordinates x and y=P(x). A forward list is an ordered
list of independent linear masks of y, each given on the graph
by a polynomial of degree <=D in x and earlier mask values.
A reverse list interchanges x and y. Suppose:

* there exist forward and reverse lists of length n;
* some two lists have lengths <=ceil(n/2) each, such that
  their combined values separate the N records.

No lists are supplied. For (125.1) take the full two orders
and also the prefix through floor(n/2) and the reverse list
back to the same cut. Their combined values are the actual
register after that prefix, bijective by reversibility. Ignore
the fixed affine constants when naming masks, and include
them when expressing their update rules. In the reverse order
the controls are exactly the same unchanged bits at each step.
The two shorter lists need not be prefixes of the two full
ones for the more general result.

## 2. Finding the next choices

At a forward node let W be the span in the y dual of masks
already chosen. Compute the subspace

    V = {l : l y is expressible on the N records as a degree
             <=D polynomial in x and the chosen values}.

This is linear elimination on a table of monomials (including
1), with a fixed basis and tie rule. Retain expressions.
There are O_D(n^D) monomials. W is contained in V. All masks
here are actual dual vectors, not classes modulo the functions
of x. A mask already readable from x but linearly independent
of W is a valid new mask. For any full forward list, its first
member outside W belongs to V by substitution of linear
combinations for all its predecessors. The same property
holds for an unfinished short list. Thus the algorithm need
not find a particular short list by backtracking through
individual polynomials. A single correct expression for a
representative is enough. All statements also hold in reverse.

Choose a sufficiently large **constant** K depending only on
D, as in Section 4. Start two separate trees, one per direction.
At each node the witnesses are not used; compute V and W.

1. If dim(V/W)>=K, append the first K independent extensions
   from an elimination basis of V/W as a single **batch**.
   Use the expressions in terms of values from before the
   batch. No internal dependencies. There is only one child.
2. Otherwise branch on every nonzero element of V/W, using
   one fixed representative per element and appending just
   this one mask as a **single**. There are <2^K children.

Stop at ceil(n/2) singles, or after the total number u of
batched masks reaches n/8, or on having no extension. At the
second stop n/8<=u<n/8+K. Keep also intermediate nodes,
including the root. The number of nodes is <=(n+1)2^(K n)
per tree, polynomial in N. The constant is not intended for
practical implementation.

On a branch following a hidden short list, at every single
step choose the coset of the first list member not in W.
This increases the length of the list prefix in the new span
by at least one, since the representative differs by an old
combination. A batch cannot decrease that length. Before
the whole list is included a zero-dimensional stop is
impossible. Thus either a node with u>=n/8 exists in one of
the trees, or each tree contains a node whose span includes
its whole required short list. In the latter case the two
spans together separate the records. The algorithm tests
separation by a scan on each candidate pair. This is the
branching argument; it would not work by treating all
elements of V instead of V/W as distinct choices.

## 3. If both short lists can be covered

For the forward list found at one node write A for the
matrix of all chosen y masks; for the reverse list write B
for the x masks. Use the two ambient lists

    S=(x,Ay),       H=(Bx,y).

Each has at most n+5n/8+K+2 coordinates. On either list,
membership is exactly the conjunction of the defining
equations of all appended masks, on **formal** coordinates.
For each fixed full input side these equations are triangular
and force all the other entries, even if the hidden list was
only contained in the span. Thus each membership test has
polynomial whole-product price by bounded degree, balanced
AND and linear-price XOR. The labels (Bx,Ay) have no
coincident distinct records and are affine on both lists.
Use the join and length calculation of Section 6 below.

## 4. Literal cost of all the batches

Suppose instead a forward node reaches the batch threshold;
reverse the roles if needed. Let p be its number of singles.
Write v for the vector of their values. Temporarily treat
v as an independent argument together with x. We can compute
the u batch values by using just the batch rules and
substituting any earlier singles from v. In particular the
singles can have complicated sequential dependence; **we
do not expand their definitions**. On a true record these
computations return all the correct values by induction.

Here is a price bound on the actual expanded whole-product
programs. Let L_j be a bound for one bit in batch j,
starting with j=1. Use [the row note Section 5](
binary-route/row-route.md) for whole-product arithmetic.
A bounded number of AND/NOT operations costs a constant
depending on that number in repetitions of each argument.
An XOR of any number costs a fixed constant times the sum
of their prices plus the same order of constant operations.
A polynomial of bounded degree on x,v therefore costs
poly_D(n), also after affine substitutions.

In a rule for batch j, group monomials by the subset of
old **batch variables** that they use. The coefficient of
each subset is a polynomial on x,v. Expand the resulting
multilinear expression by factoring out the latest old
variable first, recursively, like a descending Horner rule.
More explicitly, a node with later chosen subset R of size
<D has the form

    coefficient(R) XOR
       XOR_(i earlier than every index of R) z_i F_(R union {i}),

where z_i is the earlier batch bit with that index; the root
allows every old index. Stop at |R|=D. This produces each
monomial of batch variables exactly once, with its coefficient.
A path has at most D multiplications and D+1 XOR operations
regardless of the number of earlier bits. This form is
important: a designated z_i is used once per subset of at
most D-1 **later** indices and not once per arbitrary set
of earlier indices. The nonrecursive coefficient cost is
bounded by a polynomial even after all the repetitions.

For any bit in batch j-h there are at most K h later old
indices. Hence for a fixed constant C_D>=1 independent of
K and a polynomial A_D(n), the literal cost is bounded by

    L_j <= A_D(n) + C_D K^D sum_(h=1)^(j-1) h^(D-1) L_(j-h).     (125.2)

Indeed there are K such bits per batch and at most
sum_(a<D) binom(K h,a) <= D (K h)^(D-1) subsets per bit.
The AND and XOR conversion constants to depth D are absorbed
in C_D. An explicit loose choice is C_D=D 1024^(2D+2):
for AND a commutator uses two copies per argument; for XOR
a prescribed 5-cycle can supply a triple with two copies,
a double swap with four and the final cycle from two copies
of the product. All relabelings are fixed. Polynomial
additive costs for constants and affine literals are absorbed
in A_D, not multiplied into C_D at each step.

Put S_D=sum_(h>=1) h^(D-1) 2^(-(h-1)), finite and bounded
by 2^D (D-1)! using the binomial series. Let

    B=max(2, 2 C_D K^D 2^D (D-1)!).

Choose K so large that log2 B <= K/4, using integer power
comparisons. Induction in (125.2) gives L_j<=2 A_D(n) B^j:
the discounted coefficient sum is <=1/2. With j<=u/K the
price of the entire recovered vector including polynomial
overheads is <=poly_D(n) 2^(u/4). There is no assumption of
circuit fan-out, a clean scratch wire, or a program for any
single whose defining equation was skipped.

## 5. If one tree produced many batched masks

Write the independent chosen masks, reordered, as the p
singles V and the u batched masks Z. Complete (V,Z) on y
with an arbitrary basis extension C of length l=n-p-u.
Here p<=ceil(n/2) and l>=3n/8-K-1. Set C'=C+TZ with a
binary l by u matrix T still to be selected. Use

    S=(x,Vy,C'y),          H=(Bx,y),

where B contains r=floor(7n/8) reverse masks from greedy
extension by Section 2. This long reverse list need not
belong to any successful node in the other tree. A full
list ensures the greedy extension never stalls. Use also
any full greedy forward list for a polynomial-size test
of the whole graph on (x,y), by checking all its equations.
If a required list cannot be constructed, this branch fails.

The S test computes the missing Zy by Section 4 on x,Vy,
reconstitutes y by linear combinations using C'y, and
applies the whole graph test. If accepted, the recovered
y is really P(x) and has precisely the proposed labels;
conversely the genuine labels always pass. This uses
poly_D(n) 2^(u/4) literal gates including all substitutions.
It is essential to retain the singles unchanged, not mix the
missing batch variables into them. Membership in H just
checks its triangular rules in parallel.

The common affine label is (Bx,Vy,C'y). For distinct records
with equal Bx and Vy, if the difference in Zy is zero then
the label separates them for every T. Otherwise collision
has probability 2^(-l) for independent fair entries of T.
There are at most N 2^(n-r) ordered pairs agreeing on Bx.
The expected number of coincident pairs is thus at most

    N 2^(n-r-l) <= N 2^(-n/4+K+2).

Choose T by conditional expectation on the actual table,
as in Q124 Section 2. No hidden coordinates or enumeration
of all T are used. A reverse batch success is handled by the
same procedure on the inverse table, followed by inversion
of the resulting word.

## 6. Join and conclusion

Use [Q124 Section 3](one-sided-sweep.md) with
b=floor(n/2^20), M=2^b. In both cases the common affine
labels have <=N/M^3 coincident ordered pairs eventually.
Within either ambient cube of dimension n+a the membership
test has price poly_D(n) 2^e with

    a+e <= 5n/8+K+2                       in Section 3,
    a+e <= max(n-3u/4, floor(7n/8))       in Section 5.

Thus a+e<=29n/32 eventually. The actual row parity test
uses 2^(a+b+1) affine candidates and the full join costs

    poly_D(n) (2^(29n/32+8201b) + N/sqrt(M))

including ranks, collisions, overflow, and final exact even
repair. This fits the announced length with exponential
slack. If a candidate membership calculation uses an
expression on a longer list, each free label is first
substituted by the corresponding affine function of the
unchanged physical bits, as in Q124. No list is stored
as extra wires. All choices, searches and successful
verification use only P. Use the same startup, maximum
with s(n)+6 for n>=2, zero- and one-wire conventions,
verification, deterministic padding and failure rule as
Q124 with this new length. This proves Section 1 subject
to the cited internal routing lemmas.

**Scope.** The full result for (125.1) removes the depth
condition on the ends and the hidden-coordinate dictionary
requirement in Q123 for this class. It does not show that
every polynomial-size word has the required two triangular
lists or a separating pair of short prefixes. In particular
a gate-by-gate expansion with repeated writes can lose the
availability of earlier intermediate values as endpoint
masks. There is no unrestricted comparison B claim.

## 7. Disjoint blocks of any width

The second review pointed out that it is unnecessary to find
a hidden cut exactly at the middle. Here is the full variant.
Use the same bases at both ends. Partition the wires into
ordered, disjoint target blocks, of arbitrary positive sizes.
At step j apply **any** bijection of block j conditional on
the other current bits; no other bit is changed at that step.
Require all new coordinate functions, and all old coordinate
functions under the inverse step, to have binary degree <=D
in the current full register. The condition is on the net
step in each direction; it need not be implemented internally
by just one gate. In particular every bit updated in a block
is a polynomial in the raw input and the preceding blocks'
outputs, without needing its own block's new bits. In reverse
the analogous statement holds. This supplies both full lists.

Use the same trees with the single cutoff raised to ceil(5n/8)
on each side and the same batch cutoff n/8. If there is a
block boundary after between 3n/8 and 5n/8 updates counted
by **bits**, the prefix and reverse suffix at that cut provide
the two separating lists of length <=ceil(5n/8). Otherwise a
single block starts after fewer than 3n/8 bits and ends after
more than 5n/8 bits. Follow the true forward list, breaking
ties inside a block by any order. If the batch threshold
has not yet been reached, by the first time the entire
preceding prefix lies in W, fewer than 3n/8 singles have
been taken. All the large block's new values are now eligible.
Their rank modulo W is at least the block width minus the
total number of batched masks so far: the prefix and block
coordinates are independent, and singles to this point
number no more than the prefix size. Appending a batch can
reduce this rank by at most K and cannot make an eligible
mask ineligible. Hence the batch threshold is forced,
since the width exceeds n/4 and K is constant. This does
not split the large block into individually reversible steps.

For the narrow join each list now has length <=3n/4+K+2.
For the batch join l>=n/4-K-1 and the expected collision
count is <=N 2^(-n/8+K+2). These changes preserve every
bound used in Section 6. Thus the same compiler and length
apply to the entire disjoint-block family. As always any
qualifying endpoint must have a legal input spelling; there
is no requirement to print an odd intermediate permutation
when using this proof.

More generally either list bound in the second hypothesis of
Section 1 may be raised to ceil(5n/8), and it suffices to
separate all but N/M^3 **ordered pairs**. For example, take
any hidden sequence of bijective fixed-degree updates with
fixed-degree inverses whose intermediate bits are all affine
in (x,y). Suppose at some cut, the span of all bits used
through that cut together with the starting frame has at
most ceil(5n/8) additional dimensions beyond that frame.
Require the analogous property from the other end through
that same cut. In each bound count also the common affine
directions of the two ends modulo constants as detailed below
(or require compatible mask choices within budget).
There is no bound on the number of repeated
updates respecting these conditions. To obtain forward masks
in the proof, subtract from each intermediate bit its affine
x part, leaving a y mask. Append only independent new masks.
Each has degree <=D in x and earlier retained masks by using
the net update and the available affine reconstructions of
the previous frame. Append all remaining output directions
by continuing this traversal to the end, including any needed
linear combinations. The reverse traversal does the same.
At the cut every actual register bit is available on either
side's list plus its own starting frame. For separation by
the common label one must use a **common decomposition** of
each cut bit into x and y parts in these two traversals.
Choose that decomposition once in the proof, using it at the
cut from both directions. If multiple decompositions are
possible, the following detail prevents a dimension error.

Let d0 be the dimension modulo constants of the intersection
of the endpoint frames. Those shared affine masks can be
appended on both sides at the beginning. All traversal
decompositions then work modulo this common subspace.
The short-list length bound just proved therefore needs
the two stated extra dimension bounds **plus d0** to fit
ceil(5n/8), unless the representations can already be chosen
consistently within budget. The dimension bounds here
concern the entire cumulative span, not just the current
register. They do not follow from the number of wires alone.
