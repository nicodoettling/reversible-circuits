# Learning a conditional reader from the actual Q121 table

Role 2 on 146675c with direct drafts.
[Slot implementation and Q182 review](slot-dag.md),
[Q121](../universal-graph.md), [plan](../plan.md).
**New table-only algorithm, with a universal score guarantee in
terms of approximation on slices. No all-source lower bound
on that score.** The compiler is not given a spelling of a
decision graph, reference tables, row alignments, a short
circuit for a field sum, or a proposed partition. Even a
completely different best partition at every depth is allowed.
No cryptographic assumption or comparison is used.

Keep Q121 Sections 1-4's exact law, n positive NCT wires,
N=2^n, 0<alpha<=1/8 fixed rational, c>=1 fixed integer,
k=floor(n/3), H=2^k, rho=(n+1)^(-c) and
L=2^floor((1-alpha)k). At a question (D,T,Z) compute
the actual sign table

    F(u)=(-1)^lambda(Z_0 sum_(X:U(X)=u) E_Z(X,P(X))).

No distributional replacement of this table is used. Work
also on a reversed permutation table when requested. All
procedures below are deterministic with fixed ties and
polynomial in N, with constants allowed to depend on the
chosen parameters. They apply pointwise to every F. In
particular they can be scored and selected using just
the question and permutation table.

## 1. Conditional compression at a hierarchy of cuts

Choose cuts 0=d_0<d_1<...<d_p<k on the k row coordinates,
and integer budgets r_j>=1. Allow a common reversible input
permutation of poly(n) price, e.g. change of binary basis.
Read F in those coordinates. At cut j write an address as
(x,v) of lengths d_j,k-d_j. Put F_x(v)=F(x,v).
Use a polynomial-in-N list of suffix moves at each cut,

    (g A)(v)=s_g(v) A(pi_g(v)),    A a sign table,

where pi_g permutes the suffix and s_g is a sign. Require
the moves, inverses and the composition of two with one
inverted to have controlled reversible implementations of
poly(n) price using at most O(1) extra clean bits, besides
the argument and an accumulator for the sign. Include the
identity and global sign toggles. One example allows **all**
translations of the suffix and all affine binary sign
characters, together with a poly(N)-sized menu of invertible
affine coordinate maps. A product group is not necessary:
take all pair quotients of the original list as the fitting
list. In the proof arbitrary center functions need not be
computable or printed as given.

For j<p let D_j be the best uniform error of an oracle
compression of F at that cut. Namely choose r_j arbitrary
suffix sign tables C_l and give each x an independent
choice of l and a move g from the original list. Measure

    D_j = min E_x dist(F_x, g_x C_{l(x)}),                      (1)

where dist is the uniform fraction of unequal entries.
At the last cut let

    A_p = max E_x <F_x, g_x C_{l(x)}> = 1-2D_p,               (2)

using the **normalized** real inner product of sign tables.
A_p is nonnegative. It is not required that the downstream
choices in any two of these optimizations agree. In particular
there need not exist any one small graph realizing them.

Take m=4(n+1)^2, W_0=1 and W_j=m r_j. Define the following
additive price:

    B = sum_{j=1}^p W_{j-1} 2^(d_j-d_{j-1})
                          + W_p 2^(k-d_p).                    (3)

Use only choices satisfying B<=2^((1-alpha-beta)k) for some
fixed rational beta>0. Polynomial prefactors can be absorbed
by slightly reducing beta. For all sufficiently large n there
is a direct conditional response costing <=L whose signed
correlation, after orienting if necessary, is at least

    max(0, (1-exp(-m)) A_p^2 - 8 sum_{j<p} D_j
                                      - 4(p-1) exp(-m)).        (4)

Moreover when all D_j=0 the reader can be taken exact. The
algorithm never needs to know any D_j or A_p. The guarantee
covers a weak **last** cut with no small-error requirement
at that cut. A single cut has no accumulated D_j loss.
Multiple cuts can have much higher intermediate widths
than are affordable as separate full reference banks.
Section 5 gives an example of parameters.

## 2. Selecting the states from actual rows

At each nonfinal cut use the actual rows F_y as candidate
centers. For a set S of rows the reward is the mean over
x of the best agreement fraction with a moved F_y, y in S,
using the fitting list. Take the empty reward to be zero.
All distances and maximizers are calculable by direct table
scans. Greedily add a row of greatest marginal gain up to
m r_j times, retaining all if there are fewer candidates.
All frozen ties may use the underlying input order.

For any fixed oracle class of (1) with center C, orient the
rows by g_x^(-1). A member y approximates any x in the class
with error at most dist(F_x,g_x C)+dist(F_y,g_y C) by the
move g_x g_y^(-1). Choose y of least error in the class.
Averaging proves that r_j actual centers suffice for mean
error <=2D_j. For the greedy bound, fixing the current best
score at each x, the increase offered by a union of new rows
is at most the sum of their individual increases: it is a
maximum of nonnegative improvements. Thus a step closes at
least 1/r_j of the remaining positive gap to the best r_j
centers. This also covers r_j=1, no gain, empty oracle
classes and exact ties. The resulting deterministic map
x -> (l_j(x), g_{j,x}) satisfies

    E_x dist(F_x,g_{j,x} C_{l_j(x)}) <= 2D_j+exp(-m),          (5)

now using actual centers and actual fitted moves. Abandon
unused centers. If D_j=0 one can alternatively cover by
the same argument: exp(-m)<1/H, while nonzero error has
mass at least 1/H, so (5) has zero error.

At the last cut use correlation instead of agreement, allowing
sign negation. Individual rewards are nonnegative by that
option. For an oracle class orient its rows as B_x=g_x^(-1)F_x
and write b for their mean. Then

    E_{x,y} <B_x,B_y> = ||b||_2^2 >= <b,C>^2,

where x,y are independent uniform in that class. As each
relative move is allowed, some actual center is at least this
good on that class. By convexity after mixing the classes,
r_p actual centers suffice for reward >=A_p^2. The same
greedy argument gives >=(1-exp(-m)) A_p^2. This does not
use an alignment uniform across all x. A final residual table
for a state may be replaced by the best entrywise signs on
its aligned assigned class, though the proof needs only the
chosen center. As before, zero oracle error gives zero actual
error by discreteness.

## 3. Coupling stages without storing the original prefix

Fixed cut maps on **all** prefixes are used in training only.
Printing them all could cost 2^d_p. Instead do the following
calculation on paper, and then choose representatives
deterministically.

At cut 1 route by the first d_1 bits. On entering cut j with
prefix x and suffix v, pay the sign of g_{j,x} into the
accumulator and replace the suffix by pi_{j,x}(v). The state
is l=l_j(x). At a nonfinal state (j,l) choose a single
prefix y assigned to it, independently uniformly, once for
the whole state. Convert the normalized suffix back via
pi_{j,y}^(-1), and pay the corresponding sign for this
inverse move. Use **y** as the prefix for the next stage.
It is a constant at that state, not a string the physical
computation needs to overwrite on the input. Read the next
chunk of the transformed suffix and use y followed by that
chunk as the new prefix argument for the next cut map. At
the last state use its center lookup on the normalized suffix
with the accumulated sign.

Under a uniform address, averaging over these independent
choices, the prefix and suffix entering each cut are joint
uniform. Indeed, given prefix x the normalized suffix is
uniform, independent of x. The state probability is the
size of its assigned class divided by 2^d_j. Its chosen y
is uniform in that class, independent of the normalized
suffix and the previous choices. Undoing y's permutation
keeps the suffix conditionally uniform. This proves the
induction; it is not a claim for a fixed representative at
each state. The accumulated sign need not be independent.

The mismatch between the actual sign before this substitution
and the sign at the representative, with both sign adjustments
included, has probability at most

    2 E_x dist(F_x,g_{j,x} C_{l_j(x)})

by comparison on the same normalized suffix with the same
center. Summing these probabilities and adding the final
error is valid without independence of mismatches. Each unit
of error probability costs two in correlation, proving (4).
Crucially this argument counts error on the **original**
question, not on successive distributions of guessed values.
No error is multiplied by a state's fan-in or by an inverse
occupancy.

Derandomize with conditional expectations of agreement with
the known whole F. To evaluate one such expectation, for
each input propagate probabilities of states, current suffix
and accumulated sign through the layers. At an unfixed
state average over the prefixes in its assigned class. One
trajectory visits at most one node per layer, hence has not
previously used that state's random choice. This computes
the correct marginal even though the same random choices
would be shared by different inputs. Average the marginals
over the input table, fix one state's prefix to a maximizing
choice and continue. All probability denominators divide a
product of the class sizes over all unfixed states, times H
for the mean. These have polynomial bit length. There are
only polynomially many states, suffix strings, candidates
and steps in N. No stochastic existence argument is needed
for the actual compiler.

## 4. Paying once for each edge

Use Section 3 of [the slot construction](slot-dag.md).
There is a root, a vertex per used state at each cut, and
two output sinks. At the root and internal states print
all the outgoing chunk edges, with equality predicates
on the current argument. Given the state, the previous
representative is a constant; given also the chunk, the
next x, its move and its next state can all be computed
at generation. The **edge** after its guard has been
unprepared applies g's argument permutation and sign for
that x and then, except at the last cut, those for the
inverse move of its destination representative y. It does
so on the remaining suffix, using that edge block before
joining it to the destination. For a sign depending on
the argument, pay it on the input of the corresponding
move, not on its output. The current prefix bits are
never used as though they had been rewritten to y.

At a last state use one edge per possible final suffix,
with its stored center sign. Toggle the designated bit
by the accumulated sign and the final negative sign
(equivalently use two sink intervals). There are exactly
2^k syntactic paths if all edges are retained, since the
branch arities multiply to that number. The signed bit
does not branch. A k-bit rank thus suffices, with constant
additional scratch and restored spares. For large n this
fits s>=2k-b-1. The whole cost, including the inverse
calculation, commutator and requested coordinate changes,
is poly(n) B, not the cost of all cut maps. In particular
the sign and permutation steps for any one path may
depend on the contents of all of its previous chunks
through the reached states.

For the initial common input permutation take controlled
implementations as above with the same scratch bounds, or
just use any fixed invertible affine coordinate change.
We may try poly(N) such choices, schedules, and lists
generated deterministically from the table and question.
Use deterministic uniform enumerators with fixed polynomial
bounds throughout, and fixed rational beta in (3) for
**exponent slack**, unrelated to Q121's beta=rho/4. All
cost assertions are eventual; blank is available otherwise.

## 5. Fitting a much larger family of moves

Here is a class where even listing the menu can take far
more than poly(N) work, but optimizing each required pair
and printing the chosen moves are both affordable. At cut
j split the suffix v=(b',t) into h_j block bits and payload
bits. Use the same split for all rows of that cut. Allow

    pi(b',t)=(tau(b'), t+a_{b'}),
    s(b',t)=(-1)^(c_{b'} + w_{b'} . t),                         (6)

with any permutation tau of 2^h_j blocks, *independent*
payload translations a and binary affine sign functions
per block. Here + denotes XOR. This is a group of signed
permutations, so the fitting list is the group itself.
The cases h_j=0 and empty payload are legal.

For a pair of rows and each pair of blocks maximize
the signed sum over the payload by scanning translations
and affine signs. Take these integer maxima as weights of
a square assignment problem. The maximum weight perfect
matching of source to destination blocks gives the exact
best move for this pair since none of the payload choices
on its edges conflict. For Hamming error maximize agreement
counts instead. Retain the winning choices explicitly.

For completeness a polynomial assignment algorithm suffices
with no optimization oracle. Use unit capacities from a
source to the left vertices, through the complete bipartite
graph, then to the sink. Cost is negative weight on a middle
arc and zero otherwise. Start with empty flow. For a minimum
cost integral flow of value d there is no negative cycle
of residual arcs (an occupied arc is traversable backward
at negated cost), since augmenting it would reduce cost at
fixed value. For d below the side size, a cheapest residual
source-sink path exists, and a simple one can be found by
dynamic programming on walks up to the number of vertices
minus one, preferring fewer arcs. Augmenting it is optimal
at d+1: the difference of any value d+1 integral competitor
and the current flow decomposes into such a path and cycles
of nonnegative cost, by following the unit arcs after
cancelling common flow. Use fixed ties. Side sizes, payload
enumerations and integer bit sizes here are polynomial in N.

Apply the sign and translation controlled on the starting
block before permuting the block label. Implement tau by
at most 2^h_j transpositions with the edge membership held
fixed, using Q24 paths with a spare. Its inverse has the
same price. All of Section 4 works replacing B by

    B' = sum_{j=1}^p W_{j-1} 2^(d_j-d_{j-1}+h_j)
                           + W_p 2^(k-d_p).                    (7)

This charges both moves of a nonfinal transition at its
own cut (an absolute constant factor). There is no
exponential in the number of available moves in this
price. For example take alpha=1/16, beta=1/32, p=2, with

    d_1=floor(.70 k),       d_2=floor(.95 k),
    r_1=2^floor(.642 k),    r_2=2^floor(.82 k),
    h_1=h_2=floor(.005 k).

The three terms of (7) have exponents per k at most
.705, .897 and .87 up to o(1), strictly below .90625.
The raw last-prefix array has exponent .95; even r_1 full
first-cut suffix tables would have exponent .942. Both
exceed the .9375 physical exponent. This is a price example,
not an assertion about the quality of these fits.

## 6. A return pass for field symbols

There is a second fit specific to the Q121 multiplier.
At a base question (D,T,Z_1,...,Z_last), with last as
in Q121, form the K-valued table

    G(u) = sum_(X:U(X)=u) E_Z(X,P(X)).

Here K=GF(q), q as in Q121 Section 1, hence q=poly(n).
Use no Z_0 when fitting G. Use (6)'s input permutations
but allow **arbitrary permutations of K at each block**
as output moves:

    (g C)(b',t) = sigma_{b'}( C(tau(b'), t+a_{b'}) ).           (8)

The resulting actions again form a group. For each block
pair and translation form the q by q table of counts by
the center symbol and target symbol at corresponding
payloads. A maximum weight perfect matching now optimizes
the output permutation. Maximize over translations and
then solve the outer assignment of Section 5. This
procedure is exact even when as many as q! output
permutations are available at a single block.

Define D_j by (1) with equality of field elements, and
a_p=1-D_p, the best equality fraction with arbitrary
centers at the last cut. The deterministic reader below
attains a field table G' with

    Pr_u[G'=G] >= max(0, (1-exp(-m)) a_p^2 - 4 sum_{j<p} D_j
                                          - 2(p-1) exp(-m)).   (9)

The early-cut proof is unchanged, since output moves
preserve equality. At the last cut embed each symbol as
a distinct coordinate unit vector in real q-space, taking
the mean of pointwise inner products on suffixes. Each
table has norm one, moves are orthogonal, and the inner
product is equality fraction. Section 2's averaging proof
therefore gives (1-exp(-m)) a_p^2 agreement at this cut.
Each earlier substitution costs twice (5) in disagreement
without the sign conversion factor. Composition of all
earlier output bijections preserves each comparison.
This proves the average assertion in (9).

To derandomize, use a **backward** evaluation of the
distribution of the output symbol for each state and
each suffix at that state, before choosing that state's
representative. Starting with the last centers, compute
the distribution for each possible representative y by
using its inverse input move, the resulting next chunk,
the child move and the child's distribution. Push the
latter through the child's output map on entry and
then through the inverse output map for y. Use the
correct arguments of the two maps from that forward
input calculation. Mix over the still available y or
use the fixed one. Choices downstream are independent
of a state's own representative. Compute expected
agreement at the root on the original table. This
suffices for the same conditional expectation algorithm
as before; no product of permutations is a state of
this dynamic program. The bit bound of Section 3 applies.

**Physical implementation.** Even one general output
permutation need not have an index fitting in the slot.
Instead implement the following reversible computation
before localization:

* Route as in Section 4, using only input transformations,
  not output transformations. On reaching the final
  lookup XOR the center symbol into a separate clean
  log2(q)-bit register, controlled by the edge block
  for that state and final suffix. Leave it out of
  all the forward routing operations.
* Reverse exactly the routing (not the symbol XOR).
  Whenever a block has been separated again on the
  way back, undo its input transformation. **Now**
  apply that move's *forward* output permutation to
  the symbol under the block membership and restored
  input. For an edge doing two moves on the way out,
  process first the inverse-representative move and
  then the entering move on the way back. Each time
  restore just that move's argument before applying
  its output action. The edge remains distinct in rank
  throughout these local operations; the predicate
  inversion and rank unsplitting come later.
* At the root toggle a designated bit by
  lambda(Z_0 times the symbol) using the known constant
  multiplier. This is a linear form or a lookup on q
  symbols. The entire routine is Zc in the localization
  argument, including entry NOTs. Its eventual inverse
  undoes also the extra symbol operations.

Indeed if a move at v has remaining child value C(pi(v)),
the returning register contains precisely that value
just before applying sigma_v, and afterwards holds
(g C)(v). This induction handles arbitrary path-dependent
composition without any composition register. Even on
dirty slots it is a permutation independent of the pile,
as required. The extra symbol register has O(log n)
bits; one output action costs poly(n) 2^h_j by enumerating
the blocks and at most q transpositions per block with
restored spares. Formula (7) with polynomial overhead
still applies. In particular (9) is a construction with
a priced answer, not a correlation attributed to an
unprinted classifier.

Averaging over the independent uniform multiplier,

    E_(Z_0,u) (-1)^lambda(Z_0 (G(u)-G'(u))) = Pr_u[G=G'].       (10)

At a nonzero difference multiplication permutes K, and
a nonzero binary linear form is balanced. Taking absolute
value after averaging over u but before averaging over
Z_0 can only improve this bound. This uses exactly Q121's
law, including Z_0=0. One may maximize actual oriented
bit scores across both methods on each full question:
(10) applies to each field candidate fitted independently
of Z_0, not to an arbitrary Z_0-dependent field fit.
Uninformed agreement 1/q alone is not the requested rho.

## 7. Weak fits at every cut by keeping a tally at generation

Here is a different training rule for (8) and the same
physical price (7). It permits **weak** field prediction
at *every* cut. Its weights are on cells, need not factor,
and are not charged to the physical reader. No membership
in a latent good set is required.

Start with uniform mass on the H original addresses, all
marked. Maintain the actual original table G throughout.
On entering cut j, the current argument consists of a
virtual prefix x (the previous center's prefix, followed
by the next chunk), and the current suffix v. At the
first cut this is just the original split. Let

    nu(x)/V = mass reaching (x,v),    V=2^(k-d_j),
    w(x,v)  = marked mass reaching (x,v),  0<=w(x,v)<=nu(x)/V,
    delta_{j-1} = sum w(x,v),    delta_0=1.

Here nu sums to one. The first equality holds initially
and remains exact **for the full mass**, not just the
marked mass. Make one deterministic choice of a center y
(an actual length-d_j prefix) and move h per x; these
will be described below. Put

    new virtual address = (y,pi_h(v)).

This map may merge prefixes. Since h is fixed for x and
permutes the suffix, the full mass over the new suffix
conditional on y is uniform; splitting off the next
chunk proves the invariant. The marked mass need not
have that property. Retain the mark on an original
address only if already marked and

    G_x(v) = (h G_y)(v).                                        (11)

The comparison is at generation on actual table entries.
The reader always traverses the edge, with no mark bit.
At the last stage read the symbol of the final G_y.
Every original address still marked is correct by composing
(11) in reverse order. Thus achieved agreement is >=delta_p.
In particular, no unmarked address can contribute negative
agreement in the field calculation (10).

For the choices use the weighted maximum-agreement greedy
algorithm of Sections 2,5,6. Maximize retained marked mass,
not a sum of unweighted row scores. For each x,y the two
matchings use w(x,v) on the source cell instead of a unit;
multiplying by H gives integer weights. With m r_j greedy
centers, freeze the maximizing center and move for each x
using fixed ties including on rows of weight zero. This
procedure is entirely deterministic. At subsequent cuts
the fixed prefix for a state is just its center y, with
no inverse-representative move. The maps of prefixes never
entered are not printed.

**Bound for arbitrary marked weights.** Let b_j be the
greatest marked mass predicted by r_j arbitrary centers C
and one (center,move g_x) per row x using (8). This
optimum need not be computed. Then, with gamma=1-exp(-m),

    delta_j >= gamma b_j^2.                                    (12)

To prove this fix a proposed oracle fit. For class l let
nu_l be its full prefix mass and write the marked weights
as fractions of the full mass. Normalize the argument in
each row by g_x. For normalized suffix t put

    v_x = pi_{g_x}^(-1)(t),
    z_x(t) = [V w(x,v_x)/nu(x)]
             * 1{(g_x^(-1) G_x)(t)=C_l(t)},
    Z_l(t) = sum_(x in l) nu(x) z_x(t).

Use zero for null rows and omit null classes. In particular
0<=z_x(t)<=1, and the oracle's predicted mass is
sum_l E_t Z_l(t). In each class pick a reference row y
with probability nu(y)/nu_l and assign every x in that
class move g_x g_y^(-1) to center G_y. At t where x was
counted, it is enough that the normalized symbol of y
also equals C_l(t). This happens with probability at
least Z_l(t)/nu_l, since z_y is bounded by the equality
indicator. The expected retained marked mass is hence

    >= sum_l E_t Z_l(t)^2 / nu_l
    >= (sum_l E_t Z_l(t))^2.

The last step is weighted Cauchy with total class mass
one. Some r_j actual centers achieve this value. Greedy
gets at least gamma times it by the same marginal-gain
argument. This proves (12) even if an earlier choice
concentrates marks on a tiny part of a suffix or if
many physical prefixes now have the same virtual name.

For a concrete consequence, suppose that at each cut
there is a *list* of t_j oracle fits at that cut, each
with r_j centers, covering every cell of G: at least
one list member gives its correct symbol, and the
member may depend on **both** x and v. Neither the lists
nor the correct indices are supplied. Then b_j is at
least delta_{j-1}/t_j. More generally use any distribution
of fits with pointwise success >=a_j, or just one fit
of conditional success >=a_j for the marked weights
actually reached. Iteration gives

    Pr_u[G'=G] >= gamma^(2^p-1)
                     product_{j=1}^p a_j^(2^(p-j+1)),          (13)

using a_j=1/t_j in the list case. Thus for fixed p even
polynomial list lengths can suffice, with the exponent
checked against the c defining q. The lists may change
completely from one cut to the next. The result is not
deduced from weak **uniform** fits at all the cuts: those
could be good on different cells from the ones retained.
One may also use (12) with exceptions: if a list misses
mass e_j under the reached full law nu(x)/V, replace
delta_{j-1} in the list bound for b_j by
max(0,delta_{j-1}-e_j). All of delta_j, the final
agreement, and the sign scores are directly computable.

One can sometimes avoid squaring the incoming mass.
For *any* assignment of the prefixes to r_j classes and
moves, at t let p_{l,t}(a) be the distribution of the
normalized actual value (g_y^(-1) G_y)(t) when y is
drawn with probabilities nu(y)/nu_l in class l. Using
those reference rows gives the sharper guarantee

    delta_j >= gamma sum_(x,v) w(x,v)
            p_{l(x),pi_{g_x}(v)}((g_x^(-1) G_x)(pi_{g_x}(v))). (14)

This is the actual probability of (11) in the averaging
argument, before discarding agreements outside an oracle's
correct set. For instance, if every occupied symbol at
every normalized cell has conditional frequency >=1/t_j,
the field agreement is at least gamma^p / product_j t_j.
This use of frequency is under the reached nu, not
unweighted frequency over all possible prefixes. The
algorithm does not need those classes, moves or frequencies.

## 8. Only partial field information is needed

The alphabet in the fit need not have q symbols. This
matters e.g. if the list at a cut only describes a few
linear statistics of each graph sum. At a fixed base
question choose 1<=d<=log2 q, Q=2^d and enumerate all
ordered linearly independent d-tuples h of binary forms
on K. Apply the field algorithms above to

    G_h(u)=(h_1(G(u)),...,h_d(G(u))) in {0,1}^d.

The output moves now permute Q symbols, and the argument
used only an alphabet with equality. For each h obtain
a candidate C_h *before* using Z_0, with agreement A_h
against G_h. For the actual multiplier, let
L(z)=lambda(Z_0 z). If L=0 return zero. Otherwise try
all h for which L=a . h for a nonzero binary d-vector a
and score the answer a . C_h on the actual question.
The eventual reader prints only the selected candidate.
Even q^d=2^O(log^2 n) costs poly(N) to enumerate.

For uniform h and independent uniform nonzero a, the form
a . h is uniform nonzero by change of basis. Also each
nonzero L occurs equally often in the real law, since
Z_0 maps bijectively to the dual space by nondegeneracy
of the multiplication pairing with lambda. Conditional
on L the best absolute score dominates the mean absolute
score of these eligible choices. On a correct projected
symbol the signed score averaged over a is one, and on
an incorrect one it is -1/(Q-1), by summing a nontrivial
character and omitting zero. Thus at this base question
the mean absolute score over the actual Z_0 is at least

    1/q + (1-1/q) E_h |(Q A_h - 1)/(Q-1)|.                    (15)

For lower bounds on A_h alone take the positive part of
the corresponding expression **inside** the expectation,
instead of the absolute value. No gain from just guessing
one of Q projected symbols is counted. More generally
the averaging proof works for a family of d-tuples whose
uniform nonzero combinations give uniform nonzero forms;
one can take all nonzero field multiples of a fixed tuple.
Indeed for fixed a!=0 the resulting nonzero form ranges
bijectively over the nonzero dual. A family can be
chosen by the base question; the averaging calculation
does not authorize choosing just one favorable subspace
and charging it to all multipliers.

## 9. Scope on actual questions

For example, take Section 5's two-cut budgets and c=7 in
**the question generator itself**. At a base question, if
at both cuts one has covering lists of at most n+1 fits
as in Section 7, (13) gives at least
gamma^3 (n+1)^(-6) expected absolute bit score over the
true Z_0. It would suffice for this property to hold on
a fraction >=2/(n+1) of base questions for each source
and orientation, for large n. No list is part of the
compiler input. This example does **not** follow by
listing all q constant symbols: Q121 has
q>=2^22(R+1)(rho/4)^(-4) with R=1+8n 2^ceil(log2(n+2)),
already far larger than n+1.

Alternatively take the first d with Q>=4(n+1)^6. This
fits below q. If the two lists exist for G_h on a joint
fraction >=2/(n+1) of base questions and h, it already
suffices. On these pairs A_h>=gamma^3 (n+1)^(-6), and
the positive part in (15) is >=(gamma^3-1/4)(n+1)^(-6).
Twice this coefficient times (1-1/q) exceeds one
eventually. Thus this variant need only cover about
6 log2(n+1) simultaneous output bits, even though
log2 q=30 log2(n+1)+O(1) here.

In terms of the graph itself, a sufficient way to get
one of those covers at a cut is to assign each prefix x
a menu of triples (reference bank index, input move,
output move), one per list member. A bank entry can be
any table of sums of contributions, e.g. over the fibers
of another row of the graph. For every v it suffices
that **one** menu entry carries the sum at the indicated
reference cell to

    sum_{X: U(X)=(x,v)} E_Z(X,P(X)).

Each member may use up to r_j entries shared over x.
Only the aggregate equality is needed; no agreement of
individual summands, no consistent choice of member
through the levels, and no small decoder for the correct
member at a cell is needed. The compiler actually forms
the graph sums by the Q121 scan. It never uses the cost
of a source spelling as the price of evaluating them.

The algorithms give deterministic table-only candidates
on *every* source and a computable lower bound by scoring
the actual answers, using blank if needed. The full
reader description consists of the charged fixed guards,
transition data and terminal table, with controlled
implementations as above. No classification table,
training weights or conditional expectation program
is consulted at run time. Use the same physical
construction for each requested i0 and pile cycle.
The generated data, ties and layouts are functions only
of the permutation and public question. Thus equivalent
inputs including unequal lengths have identical full
response data.

**First open step.** For some fixed admissible alpha,c
and schedules satisfying the physical bound, show that
the average of the best computed absolute bit scores
reaches rho on the Q121 law for *every* polynomially
short NCT source, hence also the inverse sources. A
bound via (4), (9), (12)-(15), or the population of
base questions above would suffice but is not necessary.
I have not proved any of these all-source bounds. With
that step, the earlier Q121 transfer including its finite
conventions would give B with eps=alpha/10^6 and identical
complete words. This note does not give unrestricted B.
