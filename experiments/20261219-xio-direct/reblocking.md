# Q36. Rebuild between rounds; a nonexpansion criterion

20 December 2026. **Author proof of a general reduction. Missing
kernel.** [Q35](local-matrix.md) and [comparison B](plan.md).
We can get negligible statistical change even from an inverse
polynomial **whole-root** change if the short output stays in
a reusable size range. For a concrete candidate this leads to
a local transportation inequality with right side **one**, not
strictly less than one. There is no global diameter hypothesis,
no uniformity target for intermediate words and no need to identify
their stationary law.

## 1. Why the size of the next input matters

Let h be the scalar address length, n/4<=h<=n-3 and N=2^n as
in Q35. Form the same initial short five-state list P computing
identity or Z on all states. Its length is at most 2^u for a
public u=o(n), independent of the particular spelling. Increase
u to cover polylogarithms as specified below. Assume a bounded
poly(N) transformation with the following properties for the
schedule below:

* Given any two same-length programs representing the same bit by
  this convention, one transformation on either returns another
  such program for the same bit, **on every tape**, of a new
  public length with logarithm <=C u, for some fixed C>=2.
* The total variation of the two complete output laws is <=N^(-1)
  uniformly for these input pairs. Other fixed inverse powers work.
  Use fresh coins each time.

Let u0 bound the initial log length and satisfy u0>=log2(n+2)^6.
Use the largest r such that C^r u0<=sqrt(n u0). Eventually r tends
to infinity, r=O(log n), and the log lengths remain o(n). Use
public integer upper bounds, increasing C for rounding. This works
uniformly in h by taking the maximum initial bound. A transformation
for one fixed initial size without the specified larger sizes is
not sufficient.

Starting at any two roots for the same bit, couple each round
identically on identical inputs and by a maximal coupling otherwise.
Such a coupling exists by matching the common masses first and
coupling the remainders; **the algorithm does not compute it**.
The probability of disagreement after r rounds is at most N^(-r),
negligible in N. Every pair of intermediate programs has the same
specified functionality. Equivalently this is contraction on each
fiber of the bit function, not amplification by releasing independent
observations. Only the last program is published. With both sources
given, a polynomial number of fresh calls contributes its factor
by coupling. The final length can be padded to 2^floor(h/2) for
large n, for example. All work is bounded polynomial in N and the
source size. This gives SC; as in Q35, [array](binary-route/array.md)
and [outer](review-q9-q11/outer.md) are separate dependencies in the
application to the original n-wire problem.

## 2. A one-step sufficient condition for that transformation

Use Q35 to put length 2^u (or shorter, with public padding)
programs into fixed length M matrix layouts using its X_01 marker.
One may take log2 M=O(u) with u0 as above. The Q35 paths have
length <=N^2 eventually, uniformly over the round schedule. Let
the state graph have these layouts of M slots as vertices, all
(35.1) moves as undirected edges. Extra edges preserving the product
at every address are allowed. Each edge has length one; use graph
distance d within components. The **only** diameter statement is
the bound between initial layouts in this round. The graph can
have much larger components or many disconnected components.

Seek a kernel K staying inside components, samplable at bounded
poly(N) cost, with p>=N^(-a) for some fixed positive integer a,
uniformly at all sizes in the schedule. Require

    K(x,x)>=p,    K(x,y)>=p for all edges x~y,
    for every x~y there is a coupling of K(x),K(y)
       with E d(X',Y') <= 1 .                                    (36.1)

These are local inequalities, not a conjectured mixing rate.
Exact sampling may be replaced by a per-call negligible TV
approximation, still preserving products on every tape. One may
also take weighted averages of updates before finding the couplings.
The couplings themselves need not be implemented.

**Claim.** (36.1) suffices for Section 1. No assertion that a
particular kernel on the full Q35 graph meets it is made.

### Obtaining variance without strict contraction

For any two vertices x,y in a common component at distance d>0,
glue the edge couplings along a shortest path: sample the first
update and then use the conditional laws of the next updates.
Intermediate marginals agree. The triangle inequality gives an
endpoint coupling of K with expected distance <=d. Use the lazy
implementation: with probability 1/2 hold, otherwise use K.
In the coupling hold both together with probability 1/2 and
use the glued coupling otherwise. Write D'=d(X',Y') for the
resulting distance; E D'<=d still holds. One can also arrange

    Pr[D'=d-1] >= p/2.                                           (36.2)

Use the stronger swap from the [review](binary-route/weighted.md).
Let z be the next vertex from x toward y. On the update half
there is mass at least p/2 with first coordinate z. Match mass
p/2 from those pairs with the same amount of hold mass at (x,y),
splitting atoms if necessary. Replace (z,b),(x,y) by (z,y),(x,b).
The new distances sum to at most (d-1)+(1+d(z,b)) by adjacency
of x and z. Thus the marginals are preserved, the expectation
cannot increase and the first pair has distance d-1. At distance
zero couple identically. No bound on jump length is needed.

### Stopping at a polynomial distance

Repeat using these pairwise couplings. Stop at distance zero or
when the distance reaches or exceeds A=N^4. Starting from d0<=N^2
the probability of hitting the upper barrier by time T is at most
d0/A: the stopped nonnegative distance has nonincreasing expectation,
by conditioning at each step. Put

    V(d)=A^2 - max(A-d,0)^2.

For integer d<A and y>=0 integer,

    V(y)-V(d) <= 2(A-d)(y-d) - [y!=d].

For y<=A this is the quadratic identity with (y-d)^2 >= [y!=d].
For y>A the tangent loss is 2(A-d)(y-d)-(A-d)^2>=1.
The cap keeps V nonnegative even after arbitrary overshoot.
Each active step therefore decreases expected V by at least p/2.
Summing through T steps gives probability of still being active
at most 2 V(d0)/(p T). With T=N^(a+10) the probability of failing
to coalesce is <=N^(-2)+4 N^(-4). The stopping rule is for the
analysis only. Continue both marginals to the public time T even
on upper exit; count that entire event as failure.
This leaves room for twice T negligible TV errors and Section 1's
N^(-1) target. There is no need to estimate the full state count,
to follow an explicitly sampled path, or to run until convergence.

Read the designated bit of the final layout product by a balanced
binary tree of constant-size matrix multipliers on the h input
bits. Each slot is a two-bit lookup; the tree has binary depth
O(log M+1). The five-state expansion as in Q35 costs M^O(1) and
is deterministic. Pad it to one common length. Correctness follows
from preservation of the matrix product. Its logarithmic length
is <=C u for a fixed sufficiently large C. This proves Section 1's
needed transformation under (36.1).

## 3. Concrete local question

For clarity take **only** the edges of (35.1). Pick a neighboring
pair uniformly. On its space of two-slot configurations take the
connected component of the current pair under (35.1) applied just
there, and replace by a uniform member. Include the current pair.
This is computable by enumeration since there are poly(h) slots
(the alphabet constant is large); the two-slot component need
not exhaust a larger product fiber. Three alternatives:

* Enlarge the graph edges to any such two-slot replacement.
  The step support, holding and edge lower bounds now hold,
  with p at least 1/((M-1) times the square of the alphabet size).
  Check (36.1) on the enlarged edge set.
* Use that very same kernel with the original edge set, charging
  distances in that original graph. The original edge lower bound
  still holds, and jumps of more than one edge are allowed.
* On the original graph use only a lazy proposal of a move with
  the identity and all oriented moves having inverse-polynomial
  probabilities, for example uniform on the closed neighborhood
  of the selected pair. Check (36.1) on the original edge set.

For any of these choices, updates at pairs disjoint from the discrepancy
can use identical local randomness and preserve distance <=1.
For the remaining at most three pair positions, condition on
choosing one of those positions uniformly. Try coupling those
two mixtures, using distances **within just the union of those
positions' slots** with the corresponding graph rule. An average
cost at most one suffices. For example in the first version the
central position always permits coalescence; at an interior
discrepancy the other two expected costs need only sum to <=3
if handled separately. There is no requirement to use separate
couplings. All these patch distances are finite on the relevant
pairs, by undoing one update, using the original edge, and doing
the other update. Boundary cases have fewer positions, with
unchanged unit budget per position. This is a finite linear
transportation problem for each patch and h, with poly(h) entries,
using at most four slots. Uniform sampling from finite choices to
negligible error uses the n^2-bit residue convention of Q35.

For the first choice, [Q37](patch-certificate.md) and its
[four-slot obstruction](review-q9-q11/patch.md) now show this
criterion fails, even with general positive clique probabilities.
The proof does not rule out the other metrics,
larger patches, a different proposal, or a wholly different
publication theorem. In particular no extrapolation of finite
checks to all h is allowed. Neither the per-move error 3/h in Q35
nor an empirical spectral estimate verifies this criterion.

## 4. A benchmark and what cannot simply be iterated

For a fixed address subset S, restrict all slots to the finite
group of functions from x_S to G and allow **all** adjacent
factorizations there. Take the uniform same-product pair update
at a uniform position. Within a product fiber, successive prefix
products coordinatize the word bijectively and updating a pair
just refreshes the corresponding interior prefix independently.
For an edge differing in one prefix, identical positions and fresh
prefixes have expected distance 1-1/(M-1). This shows the
inequality at that restricted scope. If S grows, the edge
probability requirement must be reconsidered; direct refreshing
of all prefixes once already gives exact comparison in this
example. The original task has varying pairs of address positions;
using the whole h-bit address for a slot would lose the length bound.

For contrast, grouping b elementary slots into one canonical
block without re-expansion multiplies the support cap by b
in the direct accounting. After t such passes with sizes b_i,
the charged maximum is min(h,2 product_i b_i). With independent
uniform offsets the survival estimate for a single transferred
boundary is 1/product_i b_i. The straightforward guarantee using
a fixed saving on the final support cap only permits product_i b_i
of order h. This is a limitation of that accounting, not an
impossibility for a more efficient representation. The transition
in Section 2 instead keeps slot sizes fixed and rebuilds only
after obtaining an inverse-polynomial bound for entire roots.

## 5. Even a small inverse power per *move* can suffice

Here is a separate application of Section 1, with no Markov
hypothesis. Suppose a public local compiler on H address bits
works for Q35 matrix layouts of logarithmic length v=o(H)
in the ranges below. It runs in 2^O(H) bounded time and gives
a whole-product five-state program for the designated bit, on
every address and tape at least for the Q35 roots. Require

    logarithmic output length <= C0 (v + log2(H+2)^6),
    TV between complete outputs on one move <= 2^(-c H)            (36.4)

for any fixed C0>=1 and c>0. Use fixed length padding and legal
bounded syntax even on nonroots. It is enough on the specific
root layouts and moves below. This is a sufficient construction
task. It uses TV, **not** a per-move inverse-polynomial
computational gap. We have no general issuer satisfying (36.4).

Take H=D n with an integer D>4/c. Append unused address bits to
the h-bit program. Rebuild the Q35 matrix layouts exactly as
in Section 2; enlarge their common length by trailing blanks as
needed for the H-bit version. In particular use v=O(u) with
u>=log2(n+2)^6 as in Section 1. At all rebuilds v=o(H). For the
comparison there is a path using only the h real bits and no
dummy bit. This is a legal path on H bits because the roots
(35.2) have no marker hardwired except the single constant X_01(I).
Use the depth-first marker of h, **not** of H. Blank transport
is still 2^o(n) per logical operation, so the path has length
at most N^2. The local law can therefore be compared on the two
roots at cost

    N^2 2^(-c H) <= N^(-2).

At output set every dummy input to zero, using common deterministic
specialization on the entire list. Functionality is unchanged on
the actual addresses and TV cannot increase. The logarithmic
length is O(u), with a fixed constant for all rebuilds, so this
gives Section 1. The work 2^O(H) remains poly(N). Equivalently
one may take an enlarged public size parameter with H in that
parameter's allowed range, if the local task is parameterized
as in Q35. The algorithm uses no other circuit or public table
of the enlarged dimension.

An alternative genuine output-size saving 2^((1-xi)H) with no
further size control would **not** justify this argument. Nor
does 3/H obey the variation bound. Finally, an inverse-polynomial
computational gap alone cannot be substituted in the maximal
coupling. [Q38](rescale.md) supplies a different proof that
does work for such computational bounds using nonuniform tests.
