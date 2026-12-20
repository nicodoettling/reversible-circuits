# Q113. Disambiguating lists by binary folds

20 December 2026. **Author proof of a transfer, missing generator.**
[December B](plan.md), [fixed lists](list-reduction.md), [exact
probes](exact-probes.md), [sorted assembly](sorted-mixture.md).
Unlike the [trajectory transfer](binary-route/trajectory.md) there
is no call on an exponentially long product of independent affine
maps. Instead we ask for lists on very particular **parities** of
the original output table. The index of a parity is short, but we
do NOT claim that it has a short reversible circuit. This trades
the kind of query, not just its length.

## 1. Sufficient algorithmic task

Fix any polynomial s(n), rational 0<alpha<=1/4 and N=2^n. Put

    h=floor(alpha n/8),   d=ceil(log2(n+2)),
    Q=2^floor(alpha n/(10000 d)),     E=N^(1-alpha).

The source is an arbitrary positive NOT/CNOT/Toffoli word of
length <=s on n wires, distinct wires, rightmost gate first.
Its permutation P gives F_0(x)=P(x). Write x=(u,i_1,...,i_h),
with u of length n-h and all i's single bits. For l=1,...,h
use public binary n by n matrices M_l and define n-bit vectors

    F_l(x) = F_(l-1)(x with i_l=0)
             + M_l F_(l-1)(x with i_l=1).                        (113.1)

All vector operations are over F2. F_l is independent of the
first l slot bits. Equivalently it is the sum over their fillings
of P on that filling, multiplied on the left by the product of
the M_j's at filled ones, largest j leftmost. Thus O(n^3) extra
bits specify any query. It can be evaluated at *all* addresses in
poly(N,s) work. Only F_0 must be a permutation.

Seek a bounded poly(N,s) procedure given the original spelling
and any matrix prefix through l, returning at most Q readings,
such that, at all but <=E addresses x, the list contains F_l(x).
Each reading at level zero is one positive n-wire word of length
<=N^(1-alpha), applied to x. At a positive level it can instead
be the XOR of up to poly(n) such word outputs, with public affine
output maps and constants. In particular there is no balancing
condition on a folded bit. Reading programs are the same for all
addresses. Repetitions are harmless. Pad a nonempty menu by copies.
Require success at least N^(-C), C fixed, for every query; check
coverage by table and replace failures including empty menus by
a common blank.

For equivalent source spellings, even of different lengths, require
negligible-in-N comparison of the **entire returned menu or blank**
given both spellings and the matrix prefix, uniformly for all
nonuniform poly(N) tests. Use fresh calls. A table-only algorithm
has gap zero. This is a task, not a new assumption. In particular
the definition does not let the procedure print the supplied
spelling just because it is short.

**Transfer.** Such a procedure gives comparison B for this s:
poly(N,s) computation, exact same-wire functionality everywhere
on every tape, eventual common length 2^floor((1-epsilon)n) and
negligible-in-N complete-word comparison given both inputs and
poly(N) fresh calls. One can take epsilon=alpha/1000000. If
successful menus are deterministic functions of the table and
query, the construction with always successful deterministic
calls gives *identical words*. The allowed list size eventually
exceeds every fixed polynomial in n.

## 2. Choose the next fold *after* obtaining its children

Write S_l(x) for the distinct readings in the menu at level l.
Obtain the level-zero menu. After obtaining level l-1 and before
calling for level l, choose M_l for these particular child lists.
At an address x write x_0,x_1 for the two settings of i_l.
On the product

    S_(l-1)(x_0) times S_(l-1)(x_1)

we want (a,b) -> a+M_l b to be injective. For two distinct pairs
with the same b collision is impossible. Otherwise collision asks
that M_l(b+b')=a+a', which has probability 1/N for uniform M_l,
as its rows are independent linear forms on a nonzero vector.
The sum of collision counts over x therefore has expectation
<=Q^4. Choose M_l deterministically one bit at a time minimizing
that conditional expectation. Each event is a linear system on
the remaining bits; the probabilities are zero or dyadic and can
be evaluated exactly by elimination in polynomial work. Fix all
ties lexicographically. At most Q^4 addresses now have a collision
at this level. No independence of the *parent* list is used.

Keep doing this through level h. Call an address x good if at
every l=1,...,h:

* that product is encoded injectively;
* both children cover their true values at x_0,x_1;

and the root list at x contains F_h(x). There are at most

    e = h Q^4 + (2h+1) E <= N^(1-alpha/2)                       (113.2)

nongood addresses eventually. At any one level x_0 and x_1
together query each address twice over all x, not 2^l times.
The sibling values are evaluated at the actual lower bits of
x, **not** by following whole subtrees with those bits cleared.
Equation (113.1) makes this legal for the true values even
though individual readings can vary with those bits. In
particular no good-block or independent-error promise is used.

## 3. Read one path by Boolean matrix products

Use indices 1,...,Q, retaining duplicates for now. At x make
a Boolean Q by Q matrix R_l, whose row p and column c have a
one precisely when there is an index b of the sibling at
x'=x+e_l (toggle slot bit l) with

    A_(l,p)(x) = A_(l-1,c)(x) + M_l A_(l-1,b)(x')     if i_l=0,
    A_(l,p)(x) = A_(l-1,b)(x') + M_l A_(l-1,c)(x)     if i_l=1.

Here A is the full n-bit reading, not necessarily a permutation.
Use the Boolean product (OR of ANDs)

    R = R_h R_(h-1) ... R_1.                                    (113.3)

Precompute the n-bit **true** root F_h(u) just once per u.
Activate exactly the rows p whose root readings at x equal this
value. Mark every level-zero index reachable in R from an active
row. Select the first marked index, or index 1 if none. This is
a total one-hot selector, including on errors.

For good x a true parent reading has a child continuation by
coverage. Every continuation from it has the correct *value*
at x by injectivity on pairs. Induction down the levels proves
nonempty reachability and equality to P(x) for **every** marked
leaf. No statement about paths from a false row is necessary.
Using OR, rather than parity of paths, handles duplicates.

## 4. Literal cost, including the root

We need the comparison of two selected indices at two specified
original slots as in Q110 Section 2. These slots and the three
temporarily fixed bits give affine injections of the live context.
The sibling toggle is just another affine precomposition at the
leaves of the formula. Thus Q108 at eta=alpha/16 reads each bit
of every supplied word as a conditional triple for cost

    poly(n) 2^(alpha n/16) (N^(1-alpha)+1).

Use the 5-cycle AND/NOT conversion of Q109 Section 3: depth t
costs O(4^t) copies, including repeated uses. Affine maps, XORs
of polynomially many bits, string equalities, and the slot test
need O(log n) depth altogether for a fixed choice of indices.
Existence over a sibling takes <=2 log2 Q+O(1) more by balanced
OR with NOT. Multiply (113.3) by a balanced tree: each layer
adds <=2 log2 Q+O(1) depth and there are <=d layers. Testing
reachability, taking the first index including a default, and
comparing the two results by testing all index pairs add
<=30 log2 Q+O(log n) more. Thus the whole depth above word bits
and separately supplied true root bits is bounded by

    50 d log2 Q + O(log n) <= alpha n/200 + O(log n).

This is why chaining by balanced Boolean products matters.
A sequential choice using the previous index as an address
could instead pay a factor depending on Q at every slot bit.

One true root bit can be supplied for <=poly(n) N/2^h gates:
XOR the equality predicates on u for which that bit is one.
These are tests of the live bits and pinned constants, or their
fixed affine forms. Use balanced conjunctions and the linear
XOR rule of Q109 Section 4. There is **no** prefix consisting
of a candidate word before these table tests. Repetition of the
table through the Boolean formula above is included. Each whole
comparison consequently costs at most

    poly(n) 2^(alpha n/100)
       [2^(alpha n/16) (N^(1-alpha)+1) + N/2^h]
       <= N^(1-alpha/16)

eventually. All overheads are for fixed alpha. The decoder
does not require a separate register for any of the matrices.

Use Q110 Sections 2-3 with beta=alpha/16 in place of its alpha.
Indeed Q<=N^(beta/1000) eventually, (113.2) suffices for its
error requirement, and the leaf word length meets its bound.
The literal comparison price just proved times poly(n)
2^(5 beta n/16) is below its sorting budget N^(1-beta/3)
eventually. The proof uses only that price, not a claim that the
root table is a shallow Boolean function. The resulting exact
word fits the claimed length with slack since beta/20000 is
larger than epsilon. Verify by the table; use deterministic
padding and the finite conventions of Q109 (including n=0,1).
On actual failure use the padded original. No error set is left
uncorrected on any output.

## 5. Comparison and one-draw variant

At every level use at most ceil(16(n+1)^2 N^C) attempts to find
a covered menu. Exhaustion has negligible probability even after
the h+1 levels. All the intermediate choices after each call
use only the common table, earlier compared data and public
parameters. In the hybrid replacing one call, fix the preceding
history as nonuniform advice. The matrix prefix is now the same
and the two original spellings are equivalent. Simulate later
calls on the prescribed side, and use only a fixed dummy upon
exhaustion in this hybrid. Thus the polynomially many switches
cost negligible gap. Charge both honest fallback probabilities
and telescope over polynomially many independent outputs.
The compiler runs in bounded poly(N,s) work: in particular the
matrix search, products, expanded words, and table evaluations
use no search over all possible lists.

It also suffices to obtain **one** reading with whole-reading
comparison per independent draw, with

    Pr[reading(x)=F_l(x)] >= 1/sqrt(Q)

for all but E addresses for every query, including the adaptively
chosen ones. Use Q draws, replace blanks with fixed defaults and
check the resulting menu. The chance of missing any of the promised
addresses is at most N exp(-sqrt(Q)), negligible eventually.
There is no lower bound on the margin over any competing value.
This includes probability 1/poly(n) even with most mass on a
single wrong reading. A guarantee only for F_0 does not cover
these folds.

**First missing step.** Produce comparable readings with those
guarantees on all of (113.1) including the original source.
Small query descriptions do not imply easy synthesis. Nor is
this a result for the Q112 polynomial-length permutation-only
interface: F_l can be constant. An arbitrary shortcut which
iterates (113.1) by reading the actual supplied source gates
still needs its own complete-output comparison proof.
