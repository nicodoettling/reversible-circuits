# Four alternating factors from the endpoint alone

2026-12-21, role 1, checkout 146675c. [Checkpoint](alternating-checkpoint.md),
[December contract](../plan.md), [cyclic feedback](../binary-route/feedback.md),
[Q26](../two-charts.md). **Keep: unconditional exact recognition
and synthesis at four factors for fixed shared alphabet.** No
nondegeneracy or upper bound on the repetitions of any port value.
The output is in the *same* alternating format; the proof is not
just a small circuit for the endpoint. Polynomially many factors
remain open.

## 1. Statement and interpretation

Write L,A,R for three disjoint banks of n bits in total. For the
combinatorial algorithm use arbitrary nonempty finite alphabets
of sizes m,q,p, respectively, and N=m q p. Fix q independent of
N. U permutes L times A and leaves R alone without reading it.
V permutes A times R and leaves L alone without reading it.
Products act rightmost first. Given a table P, decide and produce

    P = V2 U2 V1 U1                                                (9)

in deterministic bounded poly_q(N) work, including all name choices.
The other starting side follows by interchange; identity layers are
legal. No supplied witness is an input. In particular this solves
three factors as a *rendering* using four, but one need not spend
the extra factor for a strict three-factor question (Section 5).

For comparison B take q=8, m=2^floor((n-3)/2), p=2^ceil((n-3)/2).
Every NCT spelling through any fixed polynomial bound s(n) has an
alternating factorization of length <=3s(n)+1: move its at most
three involved L wires into unused A positions using one U, act
with one V, and undo U. Enough positions remain even if the gate
already uses A. Merge like neighbors; allow boundary identities.
This proves universality of the **long** format, not a four-factor
bound. With both private banks nonempty, each factor prints at
cost poly(n) q max(m,p) using transpositions, bit paths and dirty
spares as in [public transport](public-transport.md) Section 3.
An odd local permutation is legal because it is repeated on all
settings of the omitted bank. Thus (9) gives identical words on
every qualifying endpoint after public verification and padding,
e.g. to 2^floor(3n/4) eventually. Use Q32's max with s+6,
length-two and length-five identities, padded source on failure
outside the class, canonical enumeration before the fixed cutoff,
n=0 empty, n=1 usual parity convention. All-tapes correctness
uses the original wires; no secrecy of the factors is needed.
This is the positive n-wire NOT/CNOT/Toffoli model with distinct
wires, not a law uniform on spellings. Different lengths, both
sources and polynomially many fresh calls give zero gap on the
qualifying tables.

## 2. Hidden coordinates and the smaller groups

View P as records (x,r,l,y), where x is the LA input, r the R
input, l the L output and y the AR output. Write the four hidden
tables using the inverses of the first **two** and the forward
maps of the last two:

    U1^(-1)(i,a)=x(i,a),       V1^(-1)(b,t)=(a_b(t),r_b(t)),
    U2(i,b)=(l_b(i),c_b(i)),   V2(c,t)=y(c,t).

Here i,l in L, r,t in R and a,b,c in A. The exact records are

    (x(i,a_b(t)), r_b(t), l_b(i), y(c_b(i),t))      for all i,b,t. (10)

For each b form the two nonempty sets

    S_b={a_b(t):t in R},      D_b={c_b(i):i in L}.

In the first copy of A glue all members of each S_b together,
taking transitive closure. Call a component I. On the other
side use D_b to obtain components J. Write I(b),J(b) for the
components containing the indicated sets. Bijectivity of V1
gives |{b:I(b)=I}|=|I|, by counting pairs (b,t) and (a,r)
with that membership. The analogous count for J follows from
U2. A single connected component on either side is not assumed.

The hidden groups we need are only

    X_(i,I)={x(i,a):a in I},      Y_(t,J)={y(c,t):c in J}.       (11)

Their sizes are <=q. We do not initially know which X groups for
different I share i, which Y groups share t, or even their I,J.

## 3. Finding (11) by a bounded number of anchors

Try all lists of at most q^2 full x tuples
(x(i,a):a in A), and independently at most q^2 full y tuples
(y(c,t):c in A). They cost at most N^O(q^3) trials, not a list
of all choices of tuples at all i,t. Use at least one of each.

* From the x tuples, for each fixed a,r link together all the
  observed y outputs of P at those x entries in position a and
  input r. Take connected components on the y alphabet.
* From the y tuples, for each fixed c,l link together all the
  observed x outputs of P^(-1) at those y entries in position c
  and output l. Take connected components on the x alphabet.

On true tuples the first links stay inside one Y group since
(a,r) fixes b,t. For every b and every c in D_b include an
i witnessing c_b(i)=c. At most q^2 tuples suffice in total.
For each b,t take (a,r)=V1^(-1)(b,t). The resulting link
includes every y(c,t) with c in D_b. This gives exactly (11)
by transitive closure. The second assertion follows with the
roles reversed: (l,c) fixes i,b and for each b,a in S_b use
one t with a_b(t)=a. No guessed t has to be paired to a guessed
i. Reject groups larger than q. Wrong guesses need only pass
the constructive test below.

## 4. Local port ranks, types and synthesis

For one X group order its members by table order. List the
distinct l values appearing in its records and number them in
order. There are at most q in a true group: they are exactly
the l_b(i) for I(b)=I. Similarly number the r values at a Y
group, exactly r_b(t) for J(b)=J. Reject larger lists. Note
carefully which group owns a port. A label l is local to X,
and r to Y, even though l and y are on the same output side.

For every pair X,Y take the multiset of records between them,
using local names:

    (member of X, rank of r at Y, rank of l at X, member of Y).

Keep the empty entries too. Each pair has <=q records in a true
solution, one for each b in the corresponding (I,J) cell by
(10). Reject larger entries. This gives a complete bipartite
array over a finite alphabet depending on q alone. Give each
vertex its shape (member count and local port count).

Try all partitions into I and J and maps b -> I(b),J(b) meeting
the counts in Section 2. For a fixed trial the following finite
types suffice:

* At X: I, its shape, a bijection from I to its member indices,
  and for each b with I(b)=I a pair (rank of l_b, c_b in J(b)).
* At Y: J, its shape, a bijection from J to its member indices,
  and for each b with J(b)=J a pair (a_b in I(b), rank of r_b).

Two types determine the whole predicted entry: for every b in
the common cell emit the four indices of (10) in the indicated
orders. These types need not remember the actual large labels,
whose independent enumeration would not be polynomial.

**Allocation.** Merge X vertices having equal shape and identical
rows of the array, and Y vertices having equal shape and identical
columns. A type is confined to one such class on its side. Reject
if there are more classes than types. Enumerate multiplicities
of every allowed type within every class, from zero to the class
size, checking shape, the class totals, and exactly m vertices
of each I and p of each J. Require each pair of types used on
opposite sides to predict the exact entry of their class pair.
Every class pair is constant, by the definitions of the classes.
There are O_q(1) integers, so this is polynomial in N. Assign
the numbers of vertices within each class in fixed order.

**Why local ranks suffice.** For each I independently number its
m X groups by i, and for each J independently number its p Y
groups by t. Use the bijections in the types to fill x(i,a) and
y(c,t). For each i,b read l_b(i),c_b(i) from its unique I(b)
group, using its literal port list to undo the rank. Similarly
read a_b(t),r_b(t) from J(b). This gives all four arrays. In
particular independent numberings cannot cause inconsistent
lookups of one b. For each pair of groups its emitted multiset
agrees exactly with the observed one, so (10) holds as an equality
of **full** record multisets, with the original port values.

The x,y numberings are bijective. If (b,t) -> (a_b(t),r_b(t))
repeated an image, fixing any i would repeat an input in (10),
impossible. The same argument with fixed t shows (i,b) ->
(l_b(i),c_b(i)) is bijective. Thus the unranked arrays really
are the required permutations. Verify the product and keep the
first success. This argument also explains why no extra coloring
constraint across different X groups sharing the same literal l
was silently dropped. Conversely the actual types and counts of
any witness pass a trial. This proves recognition and synthesis,
including q=1, singleton private banks, repeated ports, empty
cells and several b with identical I,J.

## 5. Relation to the earlier joins

For a strict U V U test use the two R registers on a record,
the original one and the one pulled back through P. Retain the
literal R values as vertex colors, and as directed edge colors
all operations setting either register to a specified symbol
on its own side, leaving its other coordinates unchanged. Pull
back the output operations by P. Number the connected colored
types as in Q26: from one root every point is reachable by
directed steps since a change can be undone by setting back
the old symbol. Thus testing all root images and propagating
determines isomorphisms in poly(N) work. This uses full register
values, not just cyclic translation colors.

The test is that each component type occurs a multiple of m
times. Necessity follows in the coordinates after the first U:
the two colored structures on AR repeat once per i in L.
Conversely arrange the components in m identical copies. Each
copy has q p points and is closed under both sets of register
replacements, so consists of q full input rows and q full output
rows, each of length p. Identify all copies to the first, number
the input rows there by a and the output rows there by c. Carry
these names to every copy. The input naming depends only on x
and preserves actual r, and the output naming depends only on
the LA output and preserves actual R output. Thus these are U
changes. Inside the copies the table on AR is identical; this
is the middle V. No separate compatibility of the name choices
is needed. The V U V case exchanges sides.

This strict three-factor rule resembles [feedback](../binary-route/feedback.md)
Section 2, but the group here fixes the other bank pointwise
without reading it. In particular (9) is a three-edge join
between *opposite* sides with a fixed shared size. It does not
solve the four-edge, same-side question for the cyclic model.
Nor does a short arbitrary alternating factorization imply the
Q26 rooted-type saving on P itself.

## 6. Check and first gap

At 146675c with the role files, Python 3.14.4, standard library,
no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_alternating.py

[Script](check_alternating.py), [output](alternating-results.json).
On m=q=p=2 compare the grouping and port-rank test with direct
factorization. Here one can enumerate the 116 normalized templates
from the two interior gates and group orderings instead of the
general type-count solver. The 94 orbits under the two boundary
renamings cover all 40,320 permutations. Nine orbits passed and
the test separately reconstructed all 1,344 positive endpoints,
checking the unranked tables. A first checker version assigned
the groups from a forward probe to the wrong side; the per-table
positive test caught this, and the final version uses forward for
Y, backward for X as in Section 3.

The first missing strict join is five factors: the final U
changes the observed left ports again, so the four-factor anchor
proof no longer directly names the small groups. For rendering
only, the [separate product bound](weighted-support.md) permits
longer sequences, with no bound on local port collisions. Neither
result gives unrestricted comparison B.
