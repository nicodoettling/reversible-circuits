# Q50 review and a fixed binary leaf

20 December 2026. **Keep, conditional.** [Checkpoint](xor-checkpoint.md).
I find no blocking gap in [Q50](../xor-recursion.md). Below is a
simpler sufficient target for [Q48](../xor-translation.md) and a
proof. There is **no short private leaf constructed here**. This
is a reduction, not a new assumption. Use [December B](../plan.md)
and the Q48 scalar interface, not uniform sampling. The generator
input is only the ordinary local generator of Q9 as in Q48; no
related-input property or other cryptographic result is invoked.

## 1. Leaf specification

Keep Q48 notation, in particular N=2^n, n/4<=h<=n-3, I,J,M,k,
the public local garbling F(v) and generator R(u) with ordinary gap
eta at the enlarged sizes. Let d>=1 bound the binary degrees of
both F and R, including Q48's garbling degree. Put

    P0 = 2^(d+1)-1,
    m = least multiple of 3 with P=2^m-1 >= max(14,3 P0),
    L odd with exp(-L/8) <= 1/(4P),     C = 64 L (P+1)^2.

All are fixed constants. Use the same binary function at every level:

    s = (v,u_1,u_2,u_3,c),      c a bit,
    G(s) = F(v) + R(u_1) + R(u_2) + R(u_3),
    H_U(s) = G(s) + c U.                                          (1)

The additions are XOR, including the scalar multiple of the
public M-bit column U. The unmasked core has constant locality,
no field lift, no level-dependent template and one more pad than
(48.3). The input has |z|+4k+1 bits, with |z|=2^o(n). Replacing
just one fresh R proves the ordinary generator comparison for any
fixed U. Calling the binary formula on known inputs costs k poly(n)
letters as in Q48; this alone gives only utility.

Seek a bounded leaf Pub(U,W,s,a) in the Q48 five-state format,
price <=2^o(n) M^(1-gamma) for fixed gamma>0, with common padding
and permitted column preprocessing. These two **averaged** conditions
suffice:

* Utility: U,W independent uniform M-bit columns and s an independent
  uniform key. At each fixed address, the ordinary (a=0) reading
  differs from H_U(s) with probability <=1/(4P).
* Comparison: U uniform, s,t independent uniform keys independent
  of U, W=H_U(s)+H_U(t). Given U,s,t,W compare the entire programs
  Pub(U,W,s,0) and Pub(U,W,t,1). Gap <=1/(16C) eventually at
  every nonuniform poly(N) size suffices.

In particular there is **no worst-case auxiliary column** in these
two requirements. No marked utility is needed. The comparison is
for one fixed nonlinear core plus one linear term, not for a
growing number of public offsets. The larger P relative to a
small-field Shamir rule is the cost of using binary shares.

## 2. A closed binary sharing rule

At a node the existing columns U,W and the key and mode s,a are
fixed. The node's table is

    T = H_U(s)+aW.

In each independent copy make P children with public U_i and keys
s_i as follows. In a binary cube of dimension l, sharing a vector
x means choosing l independent uniform vectors r_j of its length
and taking x+sum_j i_j r_j at all nonzero binary points i. Two
different points give independent uniform shares for every x
by their linear independence. A polynomial of degree <l in
these point bits sums over the nonzero points to its value at
zero, since every monomial sums to zero over the full cube.

1. Share v on the m-cube over all children. The F contributions
   sum to F(v).
2. Number the children cyclically from 0 to P-1 in a fixed order.
   The first 3 P0 positions form three consecutive groups of P0.
   In group j share u_j on a (d+1)-cube, using the resulting
   share as the first pad seed of each child there. The three
   contributions sum to the original three R pads.
3. Use an ordinary cycle through all P children. The remaining
   P-3 P0 positions are even in number; pair them consecutively
   in order and **duplicate** that cycle edge for each pair.
   Give every edge instance its own independent k-bit seed, used
   at both ends. This fills exactly the remaining pad slots
   (two or three at each child). Fix an order in each key.
   These contributions cancel exactly. The underlying adjacency
   is still that of one cycle.
4. Partition the P positions into sevens, possible since 7 divides
   2^m-1. On the first group share c and U independently on
   a three-cube. On the second share a and W. On all remaining
   groups share zero and the zero column in the same way. The
   bit and column at each vertex are its c_i and U_i. The product
   of the two shares has degree <=2 on the three-cube. Thus
   sum_i c_i U_i = c U + a W. Only the column sharing is public,
   using randomness independent of all private coins. It depends
   on the existing columns, **not** on either coefficient bit.

All groups and all distinct sharings have independent randomness.
Consequently Y_i=H_(U_i)(s_i) satisfy sum_i Y_i=T exactly. Each
(U_i,s_i) has the independent uniform law. **Two nonneighbors**
have independent such records even given the entire parent input,
including U,W. Two neighbors still have a common law independent
of the private parent data, but share one or two pad seeds. Even
given the full child column array, the private singleton or adjacent
pair law does not depend on the parent key or mode. It is important
not to assert the two-column uniform law after conditioning on
that array.

Each child gets a fresh independent public column W_i and uses
the next publisher in ordinary mode. Take XOR over children, then
majority of L copies. For any fixed parent input, at a fixed
address the copy's error is <=P/(4P)=1/4 by the marginal laws.
The conditional independence of the L copies gives error
<=exp(-L/8). This even handles either fixed mode at an internal
node. Across all compiler rows make the same public choices at
each node: the shared U_i are computed once from the shared U,W,
and the fresh W_i are shared too. No independence across rows
or across addresses is used.

## 3. Comparison: stop at a nonedge

Compare fixed parent inputs with common U,W and identical T.
Use one copy at a time; the other copies can be generated with
their prescribed input. First program each W_i=Y_i+H_(U_i)(t_i)
for an independent fresh key t_i. This costs <=P eta per side
since the ordinary branch needs no t_i, and the fresh generator
comparison holds for fixed U_i. Include all the public columns,
their preprocessing and the descendant random choices actually
released. An upper-level comparison may also regenerate every
other compiler row using those same columns.

Conditional on the current sampled sharing, let R_i be the
ordinary child publication at this programmed column, S_i the
marked publication using t_i, and Delta_i=R_i-S_i. Include the
programmed column in each record. The S_i channel depends on
the original key only via Y_i and U_i. Distinct child channels
use independent fresh coins and t_i given the sharing. Expand
the product of R_i as S_i+Delta_i in vertex order, **stopping
at the first two nonadjacent difference positions**. Leave the
unvisited suffix as R_i, without an absolute-value expansion.
This is a proof identity, not a signed sampling algorithm.

**Completed terms.** The difference positions are empty, a
singleton, or one adjacent pair. Expand these differences into
ordinary probabilities, at most 1+2P+4P unsigned terms in all.
In each, expose their private keys in the proof. The public
columns and those keys have identical law for both parent
inputs. The complement remains connected after deleting a
singleton or an adjacent pair. On a fixed spanning tree there
replace R on the edge seeds with independent uniform strings,
one comparison per edge. Neither endpoint key is needed outside
its Y, since both use S. With non-tree randomness fixed, incidence
on the tree gives the uniform split subject only to the hidden
sum T plus the exposed Y's. This follows by stripping leaves.
Thus each unsigned term now has a common simulation, with cost
<=2(P-1) eta before summation. The deletions need not work for
arbitrary pairs: **nonadjacent pairs already stopped**.

**Stopped terms.** Before the last difference the selected set
was a singleton or an edge, because the cycle has no triangles.
There are at most binom(P,2) stopped pairs and P^2 stopped
triples. Retain one nonadjacent pair of differences, expanding
the third if present in just two ways. Their independent records
have exactly the next comparison law (including uniform U_i).
For the surrounding context, condition the cube sharings on
the supplied one or two evaluations in each group by binary
elimination: the indicated rows have full rank, so sample the
remaining free coefficients independently. This includes the
public column sharing. Fix the two disjoint sets of incident
seeds, generate all other seeds and t's, and generate the rest
of the transcript. No supplied selector sign is used. Importantly,
in the two-record estimate this conditional sampler runs **inside
the test** on its two input records. One does not fix a shared
array of U_i's as advice before invoking the averaged comparison.

For clarity, let b0 be the next gap and Q>=1 the proof sample
count. Generate each record with a fair choice sign. A two-factor
product of signed differences against a Boolean test is twice
the correlation of its signed version with the product of signs.
For each fixed first record the signed expectation over the
second with its sign has magnitude <=b0. Estimate this number
using Q fresh signed second records and contexts; expected absolute
error is <=1/sqrt(Q). Clip to [-b0,b0]. After dividing by b0
this is a bounded test on the first record; equivalently average
threshold tests on the integer count and hardwire their thresholds
and tapes. This avoids real constants in the circuits; b0=0 follows
by the zero bound on the conditional expectation. Hence
4(b0^2+2/sqrt(Q)) is a conservative per-term bound. The fixed
first record can be hardwired in a second-record test; the two
conditional laws used above hold for all valid records. This is
not multiplication of marginal gaps on overlapping keys.

In sum, per copy the bound is at most

    2P eta + 2(P-1)(1+6P) eta
      + 8 (binom(P,2)+2P^2) (b0^2+2/sqrt(Q)).

After L copies this is <=C(eta+b0^2+Q^(-1/2)). The direct telescope
instead gives <=C(eta+b0): switch each child individually with
the one-record conditional sampler, then use a spanning tree.
This proves both recurrences of Q50 with the new constant C.

## 4. Review of Q50 and transfer of the costs

**Audit.** In Q50 as written, m divisible by four ensures that
5 divides P; B>=3 ensures every part survives two deletions.
The five-part cycle has no triangle, so the third difference
always supplies the required nonedge. Quadratic evaluation at
two distinct nonzero field points has determinant r s (s-r)
on the two nonconstant coefficients. The lifted field degree
2d<=P-1 suffices. Each multiplication of field coordinates
is binary bilinear, hence iteration multiplies the monomial
count by at most a fixed factor per level without increasing
the degree. The key length and per-position descriptions stay
k poly(n) and poly(n) respectively. Use independently sampled
edge instances, even when two vertices have a common incident
seed; that seed enters the exposed data only once.

The original third-difference count gives per copy at most

    2P eta + 2(P-1)(1+2P+4 binom(P,2)) eta
      + 16 binom(P,3) (b0^2+2/sqrt(Q)).

This fits 128(P+1)^3. It relies on the **tree** replacement,
not charging PB edges for every low term. The original graph
can also just be a cycle with two pad slots and the nonedge
stopping rule of Section 3, keeping the field lift if desired.
This reduces its coefficient to 64 L (P+1)^2. No appeal to
independence of an entire cycle or to a positive simulator for
a truncated signed expansion is necessary.

**Budgets.** With either recurrence take D=2 ceil(log2(n+2)).
The number of nodes is poly(n) for fixed L,P. All ordinary
auxiliary work including the public conditional sampling above
fits one polynomial A(N), independent of Q. A nested test of size
S uses Q direct copies of the given circuit and context plus
counts, bounded by c0(Q+1)^2(S+A). There is no powering of S.
For desired N^(-c) use j0=ceil(log2((c+4)n)) deepest steps
with a_j=2^(-2^j)/(4C) and Q_j=ceil((4C/a_j)^2). Indeed
1/(16C)<=a_0, C a_(j-1)^2=a_j/4, C/sqrt(Q_j)<=a_j/4.
Also C eta<=a_(j0)/4 eventually: 2^j0<2(c+4)n and the total
budget multiplier has logarithm O(D+sum_j log(Q_j+1))=O_c(n).
Thus only fixed polynomial sizes are used for each c. The other
levels use the linear bound and lose at most poly(n), giving
negligibility, without c entering the algorithm. These are the
Q50 costs, checked also for the binary version.

At the top use U=R(0^k), set c=1 and the third pad seed to 0^k.
These two identical public terms cancel, giving exactly Q48's
H_0. The amplified comparison and utility hold at **fixed**
parent data, so these constants require no property of the
leaf on atypical keys. Take W to be Q48's requested column.
The two translation inputs have identical T. Since P>=P0 the
utility bound suffices at the outer call as well. The O(D) Boolean
depth above leaf readings, total number of column controls,
packing and verification are as in Q50: the extra multiplier is
poly(n), giving 2^(h-gamma b+o(n)) before padding, any fixed
SC saving below gamma/2. All constants are asymptotic; use Q48
and its Q45 finite conventions. The remaining array and outer
dependencies are unchanged.

**Unresolved.** The binary target (1) retains just one private
coefficient of a uniform public column in addition to the issue
mode. It does not require a growing field, graph or coefficient
list, and its tolerance is constant. The ordinary short evaluation
does not give the comparison and I do not have a proof of both
leaf properties. This is not a solution of (48.1) or of the
unrestricted compiler.
