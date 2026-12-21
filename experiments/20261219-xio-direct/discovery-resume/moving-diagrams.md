# Reparse at every state, not just once per verifier

21 December 2026 on 146675c with the experiment delta.
[First construction](failure-diagram.md), [checkpoint](
failure-diagram-checkpoint.md), [pooled price](pooled-search.md),
[contract](../plan.md). **Unconditional bounded algorithm
and certificate alternative. Universal success unresolved.**
The algorithm can use unrelated decompositions on the
two sides of a transition. It can carry the actual order
of a noncommuting word without imposing that order on
the learned diagrams. No syntactic information from the
input spelling is used.

## 1. Statement

Use N=2^n, a fixed polynomial source bound s(n), and
T=max(1,s(n)) independent slot choices including blanks,
as in the first construction. More generally the slots
can be an arbitrary product of explicit finite alphabets
of total size polynomial in N,s, with a public bounded
decoder into legal responses. Use the genuine full
length-T word alphabet for the unrestricted application.

Take a polynomial-size deterministic branching program
which can revisit slots. Each layer reads one specified
slot, and each state and read letter specify the next
state. Constant transitions are allowed. The verifier
must accept at least one word. Accepting any one is
enough. Let p_(j,b)(w) be the zero-one indicator of
state b after layer j on word w. Use a final transition
to one acceptance bit if needed.

For **each scalar intermediate state** separately, give
a polynomial menu of slot sets and binary splits admitting
at least one parse as in the first construction. No
interval condition, no supplied choice of parse. For
example, partition the times into at most n consecutive
macroblocks. Allow all unions of whole blocks and all
intervals within a block. All disjoint binary splits
of whole blocks into groups cost at most 3^n choices,
plus polynomial work within blocks. This includes all
orders of the blocks without enumerating their joint
assignments. The menus may also depend on the public
table and current question prices.

Fix a polynomial cap D>=1 in N,s. In bounded polynomial
time in N,s,D and menu sizes, with probability at least
1-2^(-n^2) the algorithm returns either:

1. An actual accepted word; or
2. **One intermediate state** and a polynomial list of
   cuts hitting every allowed parse for that state. At
   each listed cut I there is a nonsingular (D+1)-square
   minor over Q, with rows assignments on I and columns
   assignments outside I tagged by one of **just**
   (1,p_(j,b)). Every combined word in the entire
   square is rejected by the full verifier.

Both kinds of output can be checked deterministically.
Otherwise return undecided. In particular it suffices
that each scalar state separately have some parse with
no such minors. No promise on the final acceptance bit's
rank is needed. The probability bound is on the whole
search and concerns exact polynomial identities, not the
fraction of accepted words. No random assignment need
have a noticeable chance of being accepted.

## 2. Formal change of tree

For any scalar table f on the slots, define

    Phi(f) = sum_w f(w) product_t X_(t,w_t).

Distinct words give distinct monomials. For a tree
diagram for f, replace each leaf t by the sum of its
letter vectors weighted by X_(t,a). Bilinearity and
disjoint children give exactly Phi(f) at the root.
For f times a function of one letter, multiply that
leaf's summands by the corresponding scalar values.
These operations are valid for charts of **any**
shapes, evaluated separately and added afterwards.
This last operation is linear: it does not purport
to implement a pointwise product of unrelated trees.

For a nonzero polynomial of total degree <=T, evaluation
at independent uniform integers in [0,H) misses with
probability <=T/H. Indeed, expand in the last variable
of degree d. The leading coefficient fails with
probability <=(T-d)/H by induction, then at most d
roots remain. A nonzero value yields an actual word:
replace a slot's vector of weights by each unit
vector in turn and keep a nonzero value. Such a choice
exists by linearity in that slot. Repeat to the end.
In particular there is no union bound over candidate
words. Use degree equal to the actual number of slots
if using a different decoder.

Suppose all previous state diagrams are correct. For
the state b of layer j reading slot t, form the sum

    F_b = sum_c p_(j-1,c) [transition_j(c,w_t)=b].              (M1)

It is the new zero-one indicator even as a rational
sum, by determinism. The initial states are constants.
The evaluation just given computes Phi(F_b) from the
old diagrams and the transition table. Test a new
candidate h, on an **independently chosen tree**, by
evaluating Phi(F_b)-Phi(h), and test the constant
coordinate the same way. On a nonzero value find a
word as above. If accepted, stop. Else it is a
counterexample for the two-coordinate table (1,F_b).
All membership queries are answered by actually
running the verifier, again stopping on acceptance.

Use Section 3 of the first construction for this
two-coordinate interpolation, including its
nonrecursive search for a defective substitution,
its Schur complement update and its parse restarts.
It only needs actual rejected membership queries and
the counterexample just implemented. If every legal
parse is eliminated, report the indicated state and
minors. Otherwise retain just its new diagram on a
passing identity check. Continue to the next state.
For the **final** acceptance output evaluate (M1)
directly against zero. Find a nonzero word, which
is accepted. In the absence of earlier mistakes the
nonempty promise guarantees a nonzero polynomial.
One slot can be handled by enumeration.

Let L be a public polynomial bound on all scalar
identity trials. For example for T>=2 use ten times
one plus the number of states times (1+maximum menu
set count) times (1+2 T (D+1)), with a final test
included. There is one restart per forbidden set,
and at most 2 T D rank increases before a restart.
Use a power of two H>=2^(n^2) T L and independent
fresh weights at each trial. Up to the first erroneous
zero, the conditional error estimate applies; summing
gives the claimed bound. On a failed internal
invariant, exhausted cap or invalid final record,
return undecided. This includes a nonzero test
word inconsistent with the actual computation after
an earlier missed identity. Always verify the actual
accepted word or the claimed minor arrays and parse
coverage before returning. There is no unbounded
retry. Persistent diagrams are rebuilt from true
zero-one samples, **not** from expressions for
previous states. Their exact bit bounds follow from
the minor bounds in the first construction. A formal
evaluation adds O(T log H) bits to the monomial size,
plus polynomial bits for summing the terms. The
previous layer is used in (M1) only one level deep.

This is also an algorithm for several separately
computed terminal outputs whose **sum** is nonzero
only on acceptable words and is not identically zero:
evaluate their formal sum, without learning it.
If a state is identically zero on every rejection,
the rank argument still applies: an erroneous
zero candidate either leads to a true acceptance
or to the stated identity-test error.

## 3. Two unrestricted verifiers

**Exact.** For each x in a fixed order initialize the
running state to x. Apply the T slots in chronological
execution order (the rightmost gate acts first in
functional notation). Compare to P(x), keeping an
absorbing rejection on any mismatch. This has width
at most N+O(1) and O(N(T+1)) layers with deterministic
transitions. In (M1) the application of each gate
is a permutation of the N live states. No product
of transition matrices in the wrong order, no
testing all N inputs in parallel in the state.
One can vary the order of x. The full short-word
promise gives acceptance on at least one path.

**Pooled.** Use the price C with sum of absolute
entries one, b=2 mu-nu/(128r)>0, e=1/(256r),
K0=K/(2 ceil(sqrt(n+1))) with
K=2^floor((1-3 eta)n/2), fixed rational
0<eta<=1/32 and r the first power of two >=n+1.
Here mu,nu are the true and wrong question masses.
At b<=0 use the previous empty rule. Choose a time
cut and h<=floor(eta n/16) state bits. A word Q
pulls these labels back to the original inputs
forming cells A with d_A=2^(-h) by bijectivity.
Allow h=0. Write

    c_A = sum_(x in A) C_(x,Q(x)),
    R(Q) = K0 sqrt(2^h sum_A (c_A)_+^2).

We only need R(Q)>=2(b+e), not an exact maximizer.
Directly storing all rational price sums in a
branching program could require too many states.
Use instead a power of two G, the smallest at
least max(1,8 K0 N 2^h/e), and set

    B_xy = trunc(G C_xy)                    toward zero.

Let R' denote R computed with B/G. For every path
the sum of absolute changes in c_A is <=N/G.
The positive part is nonexpanding coordinatewise
and Euclidean distance is at most the 1-norm. Hence

    |R'-R| <= K0 sqrt(2^h) N/G <= e/8.

Accept for R'>=2(b+e)+e/4 by comparing squares.
Every acceptance passes the original test. For a
true short spelling all true contributions are
nonnegative with sum mu; Cauchy-Schwarz gives
R>=K0 mu. Since b>0 implies mu>1/(256r+1),
e<2 mu, b<=2 mu, and K0 grows, this word passes
the rounded test eventually.

Loop over cells and within a cell loop over all
x. Compute Q(x) and a single bit for whether the
chosen state label held at the cut. For a hit add
B_(x,Q(x)) to a signed counter. At the end of
the cell add the square of the positive part of
that counter to an accumulator and clear the
counter. At any time its magnitude is <=G and
the accumulator <=G^2 since the total absolute
integer weight used across all cells is <=G.
The loops are public, so O(N (G+1)^3) states per
layer suffice, with O(2^h N(T+1)) layers. Constant
transitions may use precomputed tables; all sizes
are polynomial in N,s. The word is the same on
every pass. Refit the score with the **original**
price using pooled search Section 4. Only the word
and legal cut flags go to the transfer; no diagram
or verifier fields enter the printed answer.

Thus a high priceable response can be sought even
without finding an exact word. The first construction
used a polynomial Boolean circuit, for which there
was no width issue but all wires shared one tree.
This construction has a separate chart per state,
even for the many different counter values.

On successful discovery the exact version omits
blanks and pads, or use the pooled version on each
round of [the transfer](pooled-transport.md). Use
the same finite and padding conventions as there,
eventual length 2^floor((1-eta/400)n). On failure
use a padded source; verify the endpoint and budget
before publication on every tape. If the no-minor
condition holds on every needed search, including
adaptive prices, fallback has probability at most
poly(N,s) 2^(-n^2). Couple the public-table searches
with the same fresh bits on equivalent inputs.
Whenever they succeed the full words coincide.
Thus under that **unproved structural condition**
the gap even given both original spellings of
unequal lengths and polynomially many fresh calls
is negligible in N. Without it only all-tape
correctness and bounded time are ensured. The
algorithm itself uses no such condition as input.

## 4. Why separate scalar charts can matter

Here is a public **restricted decoder** illustrating
the distinction, not a claim about the intrinsic
complexity of any endpoint. Put binary slots on an
l by l grid, l even of order n^2, plus a four-way
slot m and a binary slot z. There are four matchings:
horizontal edges starting in odd or even columns,
and vertical edges starting in odd or even rows,
without wrap. Together they partition the grid edges.
Require equality of the two bits on every edge of
matching m, and z=1.

This can be literal endpoint equality. Reserve four
disjoint control banks of size a=floor((n-4)/4),
two borrowed wires, a target and a separate marker.
Use l=2 floor(a^2/2). Within each matching label
the edges by distinct degree-four monomials with
one variable in each bank; at most l^2/2<=a^4
labels are needed. For the selected matching print
the corresponding controlled target toggle for
each endpoint of an edge whose slot bit is one.
For z print the marker NOT iff z=1. The desired
endpoint is the marker NOT alone. The target
toggles add modulo two, and each monomial can be
isolated by setting exactly its four controls to
one. Thus the displayed conditions are exact.
The four-control toggle has constant NCT cost:
toggle a borrowed bit by the first pair, use it
with the last two controls to toggle the target,
undo the borrowed toggle and repeat the three-control
operation. The latter uses the other borrowed bit
by the same construction down to two controls.
Both are restored for every initial value. No mode
selection circuitry is printed; the decoder uses m
when choosing the word. Length is O(n^4).

Read m first. Scan the four edge lists, two slots
per edge, acting only for the chosen mode. Maintain
the mode even on a failed comparison. Read z last,
merging modes only on the final transition. For
fixed m each live-state indicator before z is a
mode indicator times a product of completed pair
equalities and possibly a test of the first letter
of a current pair. The failed indicator is the mode
indicator minus its live part (sum out any saved
letter). Parse matched pairs first, then combine
whole pairs, unmatched letters and the other slots.
On cuts of whole pairs a product factors, and at
a singleton binary slot the row count is two.
Thus each intermediate state's tagged table with
the constant has rank at most three on its own
parse. The four explicit parses give a polynomial
menu. These upper bounds even hold before restricting
to rejected entries.

By contrast, in **any one** common binary parse
there is a node containing between l^2/3 and
2 l^2/3 grid slots: descend a child of weight
>2 l^2/3 while possible, then take the heavier
child. At least l/6 grid edges cross this cut.
Indeed if at least l/6 rows are mixed each has
a crossing, and otherwise there are both a whole
row and an empty row, giving a crossing in every
column. One matching has >=l/24 crossing edges.
Fix m to that matching, z=0, all other vertices
outside the crossing edges to zero. At the state
just before the z test take the indicator of
being live in mode m. Varying the two sides of
the crossing edges independently gives an identity
matrix of order at least 2^(l/24) with **all**
entries rejected. This outruns every polynomial
cap in N,s. It concerns a shared representation
of these verifier states; it does not force any
algorithm to encounter the certificate before
finding an accepted word. This simple endpoint
can itself be printed immediately.

## 5. First remaining gap

The no-minor criterion is sufficient, not necessary.
The promised word alone guarantees a nonzero final
polynomial but does not yet bound the cost of reaching
that polynomial. In the exact scan, for example,
the scalar states can encode agreement on **all**
previously tested addresses. The missing step is to
choose intermediate tests with affordable individual
charts for every promised table, or extract good
responses from their certified rejected rectangles.
No general bound on those charts is proved here.
