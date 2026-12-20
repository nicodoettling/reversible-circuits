# A uniform affine-subspace query and additive pads

20 December 2026. **Keep, proved reduction; issuer unresolved.**
[Checkpoint](publish-checkpoint.md). [December comparison B](../plan.md)
via [Q48](../xor-translation.md) and the nonneighbor argument of
[the binary leaf](../binary-route/xor-leaf.md). Rightmost acts first.
No new assumption, hidden data, tests or hardness claims. The generator
input is the same ordinary local Boolean generator as in Q48. The array
and outer inputs remain separate.

I did not construct the required private short publisher. I do get
one universal payload in place of the local formula, auxiliary public
mode and three pads in the binary leaf. Its **entire public query
matrix is uniformly random** in the weak task, independent of all
private bits. It has no garbling-dependent selectors. Extra public
matrix controls need not cost any of the issuer's saving. Section 5
separates a one-pad payload task from a pure additive task.

## 1. Sufficient task

Take n/4<=h<=n-3 and, changing Q48's split, b=floor(2h/5),
a=h-b, I=2^a, J=2^b, M=JE with the usual public E=2^o(n).
Take k=2^floor(b/2); k=N^Omega(1) and M<=k^O(1) eventually.
All Q48 garbling and ordinary generator arguments work unchanged:
|z|=2^o(n) and the number of row bits is still O(n). Let R be
the k-to-M pad generator and H0 the top Q48 generator (48.3).
Choose a fixed d>=1 bounding the *number* of selected private
bits per address of R and H0. Put K=d(4k+1), since H0's input
length |z|+3k is <=4k eventually.

For a public binary K by M matrix Y with columns y_j (here j
indexes the entire address including the record offset), define

    G_Y(X,p,q)_j = [X y_j = 1_d] + R(p)_j + R(q)_j,               (A)

where X is d by K binary, 1_d is the all-ones column, and all
sums and products in the predicate are over F2. The predicate
is a product of d inner products, not one inner product of length
K^d. Do not require X to have full rank.

Use the Q48 syntax, bounded poly(N) generation, length at most
M^(1-gamma) 2^o(n) for a fixed gamma>0, fixed padding and one-bit
controls. Besides j,W_j and the local R controls allow the K bits
of y_j, with row-dependent choices. Use the Q47 whole-product
reading convention. For independent uniform Y and uniform
s=(X,p,q) the two requirements are:

1. With W independently uniform the ordinary Pub(Y,W,s,0)
   reads G_Y(s)_j at each fixed j with error <=1/(4P).
2. With t an independent uniform key, W=G_Y(s)+G_Y(t), compare
   Pub(Y,W,s,0) and Pub(Y,W,t,1) given Y,s,t,W. Require gap
   <=1/(16C) eventually at every nonuniform poly(N) size.

These are joint experiments, not bounds on fixed individual keys
or fixed Y. Constants P,C are below. No marked utility is needed.
This is a construction target, not a premise on (A). For any
fixed Y the fresh-key ordinary generator comparison costs at most
eta, the ordinary gap of R, by replacing just R(p). The clear
evaluation is short: for an inner product concatenate the choices
of a fixed even involution over the selected public bits, giving
that involution to the parity power, then convert the reading by
Q47 Section 3. Combine d tests and the two ordinary seed lookups
at k poly(n) total cost. This does not give the second property.

## 2. Additive decomposition, including the public data

At an internal node the requested bit table T is either H0(s)+aW
at the root or G_Y(s)+aW subsequently; here a denotes the mode.
It is a sum of a **fixed** number B of terms

    [X_h y_hj = 1_d] ,                   h=1,...,B.              (B)

Each X_h is private, each full matrix Y_h is public and depends
only on the public node parameters, never on a private key or mode.
The children use the same K, not an increasing tensor dimension.

* Carry an existing subspace term verbatim. Encode aW by using
  the private bit a on the first row testing W, and the other
  rows testing a fixed one against one.
* For H0 or R use the binary multilinear truth table of each
  coordinate in its d or fewer specified input bits. There are
  at most 2^d monomial positions, allowing absent terms. For
  each position use d disjoint blocks of 4k+1 coordinates.
  Row l of X_h stores
  the full private input on block l with one appended constant
  one and is zero elsewhere. In that block the public y_hj is
  a unit vector selecting the l-th factor, or the constant-one
  position for a missing factor. Use a zero block for an absent
  monomial. This is exactly the product, including repeated
  factors, empty products and public truth coefficients.

All unused coordinates are zero **before** sharing.
B=2^(d+1)+2 suffices for both cases; pad by fixed zero terms.
Subsequent internal X's need no block structure, which is why
the carry instruction matters. The artificial block arrangement
is never required of a key in the averaged leaf experiment.

Let m=2d+1, Q=2^m-1, P=B Q. Make one group of Q children per
term. For each of X_h and Y_h independently take its binary
cube sharing on the nonzero m-bit points: at i give its value
plus the sum of i_l times m independent uniform matrices of
the same shape. Public sharing matrices are sampled once for
all compiler rows; private slopes are fresh per row. Use fresh,
independent slopes even for two terms with the same X_h. The
product predicate of the shared matrices has degree <=2d<m
in i, so its XOR over the group equals (B) exactly. This uses
the degree in the **index of the sharing**, not the rank of Y.

Arrange all P children on one cycle. Each edge has an independent
uniform k-bit seed, used at both ends in the two pad positions
of (A). These terms cancel identically. Thus the XOR of all
child tables is T on every tape. Each child has uniform Y and
independent uniform key. Two distinct cube points give independent
uniform matrices by rank two, even at fixed parent matrices.
Only adjacent vertices share an edge key. In particular two
nonneighbors have independent *complete* comparison inputs,
including their public query matrices before conditioning on the
rest. These remain true statements in the first layer despite
the sparse structure of (B).

## 3. Comparison and rates

Use odd constant L with exp(-L/8)<=1/(4P), and
C=64L(P+1)^2. In each of L independent copies each child gets
a fresh uniform public W_i shared over all compiler rows, and
uses the next publisher in ordinary mode. Return majority of
the L child XORs at the address. As in the binary leaf, conditional
on any fixed parent input a single XOR errs with probability
<=1/4 by the union bound. Independent copies restore the required
error, without any joint correctness condition on a child.

For completeness the comparison works on any fixed equal parent
tables with the **same** public parameters. Name the true child
tables T_i. In one copy program W_i=T_i+G_(Y_i)(t_i) for fresh
independent t_i, with cost P eta per side. The ordinary child
needs no t_i. Regenerate all descendants and other rows under the
actual shared columns. Write R_i,S_i for ordinary and marked
record laws, respectively, including their public banks, with
the sampled sharing held fixed. Expand R_i=S_i+(R_i-S_i) in
order, stopping as in the binary leaf at two nonadjacent selected
differences and keeping the unvisited suffix intact.

Completed terms expose no key, one key or two adjacent keys.
After revealing all public Y_i their private law is independent
of the parent input: at most two evaluations of each private
cube are requested, and any common seed is given once. The
remaining vertices are connected. In the marked records there
replace a spanning tree's edge streams by uniform M-bit strings
at cost <=(P-1) eta. No original seed on that tree is needed.
The unexposed T_i now split T plus the exposed tables uniformly
by connected incidence, so the two sides have a common law.

Stopped terms retain a nonadjacent pair of differences. These
two challenges include their own uniform Y_i, s_i,t_i and W_i.
To simulate all remaining records at either parent, solve the
one- or two-evaluation linear system for the private **and public**
slopes in every touched group, taking all free coefficients
uniform. Fix the two disjoint incident seed sets and sample
the rest normally. This conditional sampler does not use either
challenge sign. In particular, conditioning first on all public
matrices in this part would be unjustified. Other rows reuse the
same sampled matrices and the actual W_i's. Their private slopes
and edges are independent of these two row keys.

Thus [the two-record calculation](../binary-route/xor-leaf.md)
Section 3 applies verbatim. There are <=1+6P completed unsigned
terms and <=binom(P,2)+2P^2 stopped terms after expanding at
most one other difference. With Q' suffix samples the new gap
is <=C(eta+beta^2+1/sqrt(Q')), or <=C(eta+beta) by a direct
telescope. Use 2 ceil(log2(n+2)) layers. Starting at 1/(16C),
for any desired exponent c take the deepest ceil(log2((c+4)n))
steps with a_j=2^(-2^j)/(4C), Q'_j=ceil((4C/a_j)^2). The three
quadratic-bound terms are each <=a_j/4 eventually at these
steps. Remaining steps lose only poly(n) by the linear estimate.
The sum of log(Q'_j+1) is O_c(n); each estimate copies only its
parent test and the ordinary conditional simulation. The number
of real nodes is poly(n) as both P and L are constants. Hence
auxiliary sizes remain poly(N) for each c. The compiler does
not use c. This gives Q48's needed comparison and utility,
since P>=2^(d+1)-1 and the Q48 programmed inputs have identical
tables. No signed expansion over all levels simultaneously is
used.

## 4. Paying for the dense public columns

This is necessary: Q48's poly(n) allowance does not include K
arbitrary input choices per address. There are at most
K 2^o(n) controls at a packed position, even including the
separate banks over the poly(n) nodes. At a fixed garbling
offset the control flags are J-entry column tables. For each
control, possible branch and A5 value use Q45's row predicate
and its separate column test. For a row predicate concatenate
equality programs **only for rows where it holds**. Over all
predicates each row occurs twice, once per branch, independent
of K. Therefore the cost of the row tests together is
I poly(n), not I K. The column cost is J K 2^o(n). Combining
by fixed commutators and products of cycles preserves this sum.
Pad once at a public cap for the entire position. Variable counts
are deterministic postprocessing of the already compared lists;
no private spelling or unused key is consulted in this packing.

Now J K=O(2^(3b/2))=O(I). After all controls, address offsets,
recursive XOR and majority, and final SC decoding, the length is

    2^o(n) (I+J K) M^(1-gamma) = 2^(h-gamma b+o(n)).

Thus any fixed SC saving <2 gamma/5 works. Exhaustive check,
same-length fallback and the ordinary finite prefix are as in
Q48. The fresh-call and array/outer qualifications remain. All
banks, including every public slope matrix, cost bounded poly(N)
generation. This calculation also works for other tasks with
many public controls and privately selected one-bit instructions.

## 5. Optional separation of the two kinds of additive work

There is a second trade. The only required generators can instead
be the two distinct types

    [X y_j=1_d] + R(p)_j,           R(p)_j + R(q)_j + R(r)_j .     (C)

The second type has **no query matrix** and no payload. Use the
same independent uniform challenge conventions, W and ordinary
mode rule as for (A) for each type. Choose B>=3*2^d+2 to allow
all three R terms in a parent to be expanded by (B). Take P=2BQ
total vertices and reset L,C accordingly.

Keep the BQ payload nodes as leaves, each joined to its own
relay. Put the relays on a cycle. Every graph edge has one
ordinary independent seed at both ends; relay outputs are just
the three incident streams added. All masks still cancel. The
graph has no triangles, and any nonneighbor pair has independent
keys with the same conditional sampler as before. If a pair
contains different types use each type's own bound in the
two-record signed estimate.

For a completed term expose the selected vertices **and the leaves
of any selected relays**. This enlarged set contains at most two
payload vertices, including if two consecutive relays were selected.
Their private cube shares therefore have the common law; the
additional vertices with marked calls are simulatable from the
same data. The complement is connected: the surviving relay cycle
or path has all its remaining leaves attached. All unexposed calls
are marked, so the same spanning-tree replacement works. There
are P edges and no triangles, so the counts in Section 3 still
apply. This proves the claimed separate interface without a
joint comparison on the two types.

**Remaining obligation.** (A), or both cases of (C), still need
actual short algorithms with the stated joint comparisons. The
linear test for each of the d coordinates has an explicit short
whole-product implementation, but that is only evaluation. I
have no privacy argument for printing those tests directly. The
new step is the additive decomposition into fully uniform public
queries, closure and printed cost, not a completed compiler.
