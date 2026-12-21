# Public signals by matching restrictions, without a given trace

2026-12-20, role 1, checkout 146675c. [Checkpoint](transport-checkpoint.md),
[Q135](../flat-vote.md), [unmasked criterion](q135-unmasked.md).
**Keep: unconditional discovery and approximation lemmas. Unresolved:
coverage at the required budget for every short input.** No assumption
on the distribution of short spellings. No internal wire values are
inputs. This differs from [the earlier reader](q135-reader.md): there
is no proposed list containing the actual nodes of a computation.

The basic public signal is a *list of entire continuation tables*.
An edge matches two lists after allowing a different XOR translation
of each entry. The best correspondences need not be the same at
different cuts, even for the same hidden state. Only the matching
between consecutive public tables is printed. The row-vector cost of
an error is one regardless of how many slots it affects.

## 1. Parameters and result for an arbitrary table

Use the [December plan](../plan.md), positive n-wire NOT/CNOT/Toffoli,
rightmost gate first, N=2^n, any fixed polynomial bound including
the three extra gates of Q135. Fix a rational 0<beta<=1/64 and put

    r=floor(beta n),  J=2^r,  k=floor(n/2)-2r,  m=k-r,
    d=floor(r/4096),  rho=2^(-d),  L=2^(k-3r).

Given the common permutation table P and any affine injection F
of k bits into n, put X(u)[j]=P(F(u,j))[1], using the first bit.
Here u has m bits and each row is in G=F2^J. Use the actual uniform
F and independent uniform M in Q135. The following path optimization
is **independent of M**. It has a computable parameter E_D(X) in
[0,1] for every X, defined below, using a public integer budget D.

For any fixed rational 0<gamma<1/4 and

    D=floor(2^(k-3r-gamma r)),

the bounded poly(N) construction gives a Q135 answer of price <=L
eventually. Its expected absolute uniform sign correlation conditional
on F, averaging over M, is at least

    (1-E_D(X))/3.                                               (1)

In particular E_F[1-E_D(X)] >= 3 rho suffices. For an actual mask
one can also run the search on the *scalar* table M dot X. That
version guarantees at least max(0,1-2 E_D(M dot X))/3 for that mask,
including on any compact mask family. Use the better actual score
with fixed ties. These are discovery bounds, not a transfer proof
for a changed mask law. For the unmasked criterion (U) we get

    p >= 1-E_D(X),   price <= poly(n) (1+J D).                  (2)

To meet its forward price 2^(k-4.01r), use e.g. D=2^floor(k-5.02r).
The direct masked compilation in (1) saves both the cost of printing
all J entries of a shift and the cost of rereading all slots.
In every case the full answer and blanks are functions of public
data, hence identical in law with both equivalent spellings given,
also for unequal lengths and any number of fresh calls. Reading P
from either source costs bounded poly(N,s(n)) time.

## 2. Public dictionary and optimization

Take X, zero, and every restriction of X obtained by setting any
subset of u to constants, pulled back to all u by ignoring the
fixed positions. Include substitutions of coordinates by another
coordinate or an affine XOR as follows: before restricting, or
after it, one may compose a bounded number of maps each replacing
one coordinate by an arbitrary affine form. There are only
3^m 2^O(m) choices. Also allowed are all these operations on the
tables obtained by replacing P by P^t for |t|<=N, with P^0 the
identity, or by any other explicit poly(N) list of endpoint
computations. Section 5 adds a dictionary built by aligning
differences. Include all basic vertices even if some extension
fails. No closure under an unbounded number of operations is
assumed. Vertex tables are used at compile time only.

For one edge choose disjoint subsets S,H of the m coordinates.
Write u=(a,h,v) on S,H and the rest. The choice may change freely
at the next edge. Let W=2^|S|. An admissible action on a table B is

    (T B)(a,h,v) = b_h(a) + B(pi_h(a),h,v),                      (3)

where each pi_h is a permutation of W labels, and b_h(a) is an
arbitrary G-vector. Its charge is 2^(|S|+|H|). The distance between
two tables is the fraction of unequal **rows**, denoted by dist.
Actions are isometries, form a group for fixed S,H, and have a
bounded implementation given their tables (Section 3).

For each ordered vertex pair A,B and S,H find the exact minimum
dist(A,T B). For each h and each pair a,a' take the histogram of

    A(a,h,v) + B(a',h,v)  over v.

Choose a modal vector as b on this pair. Give the pair cost the
number of nonmodal occurrences, i.e. the number of v minus the
largest frequency. Take a minimum-cost perfect matching of the W
rows to the W columns independently at each h. These minima add;
divide by 2^m. A histogram has at most 2^m observed keys of length
J. In particular there is no enumeration of 2^J possibilities.

For completeness, start with an empty matching and augment by a
shortest path from a free left vertex to a free right vertex, with
unused edges directed right and matched edges directed left at
negative cost. A minimum matching of its cardinality has no negative
alternating cycle and no improving exchange of the same size.
The difference with any matching one larger decomposes into paths
and cycles; removing one augmenting component leaves a same-size
exchange of nonnegative cost on the other components. Thus shortest
augmentation preserves optimality. Relax directed edges for up to
2W-1 steps for shortest simple paths and use fixed ties. All sizes
and integer costs are polynomial in N.

Let E_D be the least sum of edge distances from X to zero under
total charge <=D, clipped at one, with one for no path. Compute by
dynamic programming on remaining charge, using the previous values
at strictly smaller charges. Retain the actual matching and shifts.
All edge errors have the same denominator. D<=poly(N), so even a
direct implementation on every pair and all 3^m choices of S,H
takes bounded poly(N) work. Fix all ties publicly. A shortest route
is not required to be monotone in the variables it sets or reads.

For a path A_0=X,...,A_t=0 and its actions T_i, repeated triangle
inequalities and isometry give

    dist(X, T_1 ... T_t 0) <= sum_i dist(A_(i-1), T_i A_i).     (4)

Equivalently, on uniform u the moving state is still uniform at
each step. Errors need not be independent. No coherence of the
chosen matchings with hidden internal names is used. Even when
E_D=1, use zero as a default answer. One may scan the actual product
for better scores, including a different modal error as in (U).

## 3. Printing without an initialized state

Put Y=T_1 ... T_t 0. Start with the actual uniform u, not a clean
state label. At each step add the requested shift bit to a dirty
target, then permute S controlled by H. Reverse the permutations
alone at the end. As an action on bits this is exactly

    (u,i,z0,z') -> (u,i,z0 + Y(u)[i],z')

for the unmasked word, interpreting z0 as one bit of z. Use its
designated bit XOR that input bit, as allowed in (U). This works
on every z and the *same* z across slots. The shift is a lookup
on S,H,i. For a masked query store instead M dot b_h(a) per entry
and implement z0 += M dot Y(u), independent of i. The projection
commutes with (3), regardless of the path. This replaces J times
as many literal shift entries by one per state and control.

At fixed h each permutation needs <=W transpositions by cycle
decomposition. Implement a transposition by going out and back
along a bit path, not repeating the last edge. Each edge flip is
controlled on h and the other state bits. Lookup entries similarly
use a bit flip on equality, using NOT conjugations for zeros.
One spare exists since m+r=k<n-1 eventually. Many controls cost
poly(n) with a dirty spare: split the controls nearly in half,
toggle a spare by the first part, toggle the target by that spare
and the rest, repeat both. The initial spare cancels and is restored.
Split with the larger part first for odd counts; above two controls
the two subcounts decrease and a spare is available for each
subcall. This gives logarithmic depth of recursion at branching
four. Thus the literal prices are as in (2) and poly(n)(1+D) for
the masked toggle. Empty S or H is allowed.

The last toggle alone is **not** a Q135 output bit. For clarity,
apply the pairing construction of [the unmasked note](q135-unmasked.md)
Section 2 to this *single already projected word*, without its loop
over j. Let g(u),h(u) be signs of M dot X and M dot Y, C=E gh and
b=E g. For each nonzero direction pair up u and u+v by one linear
coordinate. Use that coordinate and three spare z bits (including
the toggle target) as the four local bits. Pin the coordinate to
either endpoint and the three extra bits to zero for the two Q134
calls. This is an affine injection of the other bits; the two
conditional triples give h at both endpoints. When the two signs
are opposite leave or flip the coordinate to give the right h;
when equal swap it with a uniform local spare. These are even
permutations of 16 labels controlled by external bits alone.
The mean output sign at u is (h(u)-h(u+v))/2. Averaging the signed
score over directions gives

    2^m (C - b E h) / (2(2^m-1)).

Try all directions and also the constant formula of score |b|.
The best absolute score is >=|C|/3. Here, as in Q135, either
format is allowed per answer. Only the selected candidate is
printed. By [Q134](../component-probes.md) the cost is
(1+D) 2^o(n), fitting L by the gamma r slack. For independent
uniform M, E_M C is exactly the fraction of matching rows by
character cancellation. This proves (1); (2) follows from (4).
For a scalar search, C is one minus twice the mismatch fraction.
Use cost caps and verify; finite startup may return blank.

## 4. Recovering unknown computations from restrictions alone

The following approximation theorem explains why the public
dictionary can work even if **none of the hidden suffix tables
occurs in it**. Fix a state subset S only in this proof. Let x
be the remaining raw bits. Suppose that for some t>=1

    Y = U_1 ... U_t 0,          dist(X,Y)=delta,                 (5)

where each U_i is (3) on the same S and arbitrary raw subset B_i.
The relabelings and vector shifts are unrestricted tables; there
is no prescribed order, and a raw variable may recur arbitrarily.
For each used raw variable mark its interval from first to last
use, including gaps. Write H_i for the set of intervals covering
step i. Then

    D >= sum_i 2^(|S|+|H_i|)   implies   E_D <= (2t-1) delta.    (6)

In particular there is no loss for exact hidden representations.
The interval charge is a **sufficient** price, not a restriction
on the paths of Section 2. Formula size, polynomial degree, and
matrix rank of the individual transition tables do not enter.

Proof. At cut i let L_i be the controls already used for the last
time, and C_i the controls used both before (or at) i and after i.
For 0<i<t, anchor all of L_i to one assignment and leave the
other bits live. Choose an assignment with restricted discrepancy
between X and Y at most delta; this exists by averaging separately
at each cut. The restricted table A_i of X is in the public list.
Denote the corresponding restriction of Y by Z_i. Put

    A_0=X, Z_0=Y, A_t=Z_t=0.

Writing V_i=U_(i+1)...U_t 0, we have Z_i=G_i V_i. Indeed V_i
ignores L_i, while the entire anchored prefix is a single
permutation and vector translation of the state controlled by
C_i alone. Call this action G_i. At both ends take G_0=G_t=I,
using the artificial terminal zero. Thus

    Z_(i-1) = (G_(i-1) U_i G_i^(-1)) Z_i.

The parenthesized action uses at most H_i since it contains
C_(i-1), B_i and C_i. Different anchors at adjacent cuts cause no
problem. The best matching on A_(i-1),A_i is no worse, in error,
than using this action on them. Its error is therefore <=
dist(A_(i-1),Z_(i-1))+dist(A_i,Z_i). Summing proves (6).
This argument never searches the hidden orders or even the vectors
of anchor choices simultaneously. Linear raw terms that disappear
when a control is set to zero are not required.

**Sharp special case.** For two stages, suppose the first reads
a single private binary control x and shared controls c, and the
second reads c and all remaining controls y. At each c take the
two lists X(a,0,c,*) and X(a,1,c,*), viewed up to permutations
and translations of each entry. In the quotient Hamming metric
their distance is precisely the matching error between the
lists. A two-stage fit uses one central list at this c and two
actions on it. Its mean error is at least half the distance by
the triangle inequality. Taking the x=0 list itself as center
attains this: the second layer can print its table as the final
shift and the first matches the other list. Thus the anchor is
globally optimal even for a completely arbitrary X, for this
prescribed model and split. With more first private controls a
best single anchor is within a factor two by averaging pairs.

**Example of the gain.** For Q135, let |S|=floor(n/8). Allow
poly(n) successive arbitrary permutations of those states with
arbitrary J-bit shifts per label, with simultaneous raw intervals
covering at most floor(n/5) bits per step. No values of those
states are given. The charge is poly(n) 2^(.325n), below even
2^(k-5.02r) at beta=1/64. This is a sufficient property of the
flat rows, not a statement that all restrictions of a small word
inherit it. Formula expansion of the successive hidden state
updates is not used.

## 5. Repeated controls and a second extracted dictionary

The interval charge can be wasteful. For single bits a,x,y
with fixed state a and one control per edge, X(a,x,y)=xy has
no exact first edge to a different *literal restriction* vertex.
All these vertices ignore a, and the difference from each other
restriction depends on both x,y. Nevertheless there is a path

    xy   ->   (x+a)y   ->   ay   ->   0.

Use the shift ay, the permutation a -> a+x, and the shift ay,
respectively. This illustrates both the failure of restrictions
alone and the value of substituting one live coordinate into
another. The assertion is for this fixed state, not for all S.

Here is a different way to extract a genuinely missing middle
table from **differences**. Partition u=(a,x,y) in all ways.
Suppose the observed row vectors admit the hidden representation

    X(a,x,y) = h_a(y) + g_(pi_x(a))(y),                         (7)

with arbitrary permutations pi_x of the labels a. Neither list of
profiles h_a,g_b nor the permutations are given. The shifts on y
occur on opposite sides of the permutation controlled by x.
Calling every control live at the middle would cost 2^m. The
following exact discovery instead charges just

    2 * 2^(|a|+|y|) + 2^(|a|+|x|).

It works also for scalar answers. Regard profiles as vectors over
all y and slots. For each a take the *set* R_a of observed profiles
X(a,x,*) over x, suppressing duplicates. For two labels a,b compute
the histogram of r+s over R_a times R_b. Join them when exactly
one difference occurs >=3 times; label that link by the difference.
Propagate offsets along a spanning tree from one root with offset
zero and check consistency. If connected, write the resulting
profiles as h'_a. Check whether at every x the **multiset**

    { X(a,x,*) + h'_a : all a }

is identical to the one at x=0. If so, pair equal entries with
fixed ties to get pi'_x, and use that list at x=0 for g'. This
recovers (7) with primes. Include the two vertex tables
X+h' and g' in the graph. The three edges are then the shift h',
the permutation pi'_x and the shift g'. Failed tests add nothing.
All histograms, checks and all partitions cost poly(N).

**Sufficient condition for recovery.** Let the distinct g profiles
have pairwise different sums on different unordered pairs of
distinct profiles. Suppose the graph on a linking labels whose
sets of reachable g profiles share at least three members is
connected. Then the procedure succeeds. A nonzero translation of
the profile set overlaps it in at most two elements, since any
third would give another unordered pair with the same sum.
Consequently the only possible histogram label of multiplicity
>=3 is h_a+h_b, and it occurs exactly on the asserted links.
The propagated offsets equal h_a up to a common profile. Thus the
multiset check passes by bijectivity of each pi_x. No single state
needs to see all profiles, and no small-rank property is required.
On inputs lacking this condition the multiset test still certifies
every accepted decomposition. Equal repeated profiles require the
multiset check, not just equality of sets.

## 6. What arbitrary shortness actually gives

There is a way to see the unresolved step without postulating
any special form of a hidden program. Work now on the **full**
n-bit domain and with the n-bit *permutation table* as payload.
Use the same matching algorithm but **forbid shifts**: the pair
cost is just the count of unequal entries, and all edges only
permute their inputs. Use P and id as endpoints and the analogous
public lists of powers, restrictions and substitutions. For this
variant even internal vertices need not be bijections. On an
exact path to id they necessarily are. The edge price is unchanged.

Every spelling of length q gives a hidden zero-error path from
P to id of charge <=8q: successively remove the first gate in
execution order, leaving the suffix permutation. The empty
spelling needs no steps. These suffixes are **not** given to
the search. Knowing there is a path on arbitrary vertices says
nothing yet about a path through public ones.

A more forgiving sufficient condition can be stated for every
spelling, using no exact intermediate identities. Take integers
g>=1, a>=0 with w=2a+3g<=n-1. Let q>0. Suppose there are
checkpoints including both ends at spacings <=g such that at
each internal checkpoint its suffix permutation agrees except
on a fraction <=e of inputs with some public vertex after a
permutation on **any** a or fewer input coordinates. The vertex,
support and local permutation may all vary. End discrepancies
are zero. With t intervals, the public search at charge t 2^w
has error <=2(t-1)e. Indeed each connecting interval of gates
acts on at most 3g wires. Compose it with the two coordinate
renamings, one inverted. This is a permutation on their union
of size <=w, among the choices of the matching algorithm with
no controls. Each edge error is at most the sum at its two ends
by isometry. The composition of the resulting public edge actions
is an actual n-wire permutation within the stated error of P.
This proof permits **unknown arbitrary bijections**, not only
affine changes on the a wires. It does not enumerate them.

For example choose g=floor(n/10), a=floor(n/5), e=2^(-n/4).
For polynomial q and sufficiently large n, a public path under
these bounds yields a deterministic common permutation word of
price poly(n,q) 2^(.7n) before correction. Every printed factor
is even on n bits since w<n and the same permutation acts on
each of an even number of complementary settings. The input
is even for n>=4. Correct the even residual on at most
2(t-1)e N points in poly(n) gates per point: decompose cycles
into transpositions, pair those into at most two triples each,
and use the local triple construction of [Q24 Section 1](
../orbit-copies.md). Pad as in Q32. One can search using the
*public bound* for q and select only by table and path costs,
checking the true error rather than knowing the checkpoints.
This observation is for direct comparison B on qualifying
endpoints, **not** a conversion of that n-wire word into a
Q135 reader on a pinned flat. The latter would need an extra
argument about the n-k ignored wires.

In particular, failure of that public charge and error test
implies a run of g consecutive internal cuts missing this entire
approximate public neighborhood in **every** bounded spelling:
otherwise mark all near cuts including the ends, whose gaps would
be <=g. This is just the contrapositive of the covering lemma.
It is not a claim that a failing example exists. In the test use
the public upper bound s>=1 in place of t in **both** bounds
s 2^w and 2(s-1)e. The individual clipping and n>=4 conventions
are harmless asymptotically.

### Extracting a suffix up to a local permutation from P alone

The following extra dictionary discharges the public-neighborhood
condition at certain cuts. It applies even with noisy factorizations
and does **not** assume any vertex values are known. Compare with
[Q107](../observable-cuts.md), where the input to the reconstruction
is a sequence of dependency bounds. Here the local choices are
independent across cuts; we never enumerate sequences of partitions.

Partition all n coordinates into L,A,R in all possible ways, with
|A|<=a. For every b on R and c on L form

    C(b,c) = { w on L,A : P_L(w,b)=c }.

Take W=2^|A|. Truncate C or pad from its complement to W distinct
members deterministically. Number them by A-labels in fixed order,
say w_j. Put the following table in the public list:

    Z(y_L,j,y_R) = (y_L, P_(A,R)(w_j,y_R)).                     (8)

No inverse of Z is needed, even if it is singular. This costs
poly(N) including all choices of L,A,R,b,c.

Suppose P is within normalized Hamming distance delta of

    P* = V U,   U acts on L,A only,   V acts on A,R only,

where U and V are arbitrary bijections on their respective blocks,
leaving the other block's exclusive coordinates fixed and not
reading them. **Some** table (8) agrees with V up to a permutation
of just the A input labels except on a fraction <=3 delta.
No hypothesis of uniformly spread errors is needed.

Indeed the true fiber C*(c) is independent of b, has size W,
and is naturally bijective with A by w -> U_A(w). For uniform
b,c,

    E |C(b,c) symmetric-difference C*(c)| / W <= 2 delta.

At given b, each wrongly routed w contributes twice to the sum
over c, and averaging b gives the bound. After padding or truncating,
at most this symmetric-difference count of true members are missing:
truncation can discard at most the initial number of extra members.
For each retained true w match its actual public index j to U_A(w);
extend arbitrarily to a permutation of all W labels. **Do not**
claim that the two sorted orders are close. On matched members,
an error in (8) requires disagreement of P and P* at (w,y_R).
Charging even the lost members in that last discrepancy count
gives average at most delta over c,w in C*(c),y_R, since these
sample the full input uniformly. Add the losses and fix b,c.
For delta=0, any choices recover V in this sense.

In particular, at a cut of any spelling write P=Q B for its
actual suffix and prefix. If B agrees with such a U except on
e_1 mass and Q with such a V except on e_2 mass, then
delta<=e_1+e_2 by bijectivity and the public distance to Q up
to a local permutation is <=3e_1+4e_2. Both errors can be zero
when at most a wires occur on both sides: put the shared wires
in A, prefix-only in L, suffix-only in R and distribute untouched
wires arbitrarily. No such split is needed away from the sparse
checkpoints. The conclusion also holds for semantic, approximate
splits even when the literal spelling touches all the wires.
For the earlier numerical example e_1,e_2<=2^(-n/4)/7 suffice
at the designated cuts. Constants, empty blocks and W=1 use the
same argument. This is a way of obtaining useful public states,
not a claim that those cuts exist in general.

**First gap.** For Section 1 one needs E_F[1-E_D(X)]>=3 rho or
an adequate actual modal score of the generated readers. For
the full-domain version one needs enough suffixes near public
vertices, or another reason a short public path exists. A
polynomial gate bound by itself provides the cheap **hidden**
path, not a bound on the intervals in (6), the alignments in
(7), or the distances to the public list. In particular,
full input reuse can make the interval charge 2^m, already
larger than the Q135 budget. No extraction theorem covering all
short spellings has been proved here.

## 7. Exact checks

At 146675c with the role files, Python 3.14.4, standard library,
no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_transport.py

[Script](check_transport.py), [output](transport-results.json).
For two states, two binary controls and two-bit row vectors,
enumerated every hidden two-stage table (7,168 distinct), then
computed minimum whole-row Hamming distances from all 65,536
tables by multi-source traversal. The anchor method attained the
minimum in every case. The four blocked literal restrictions and
the three-edge shear were checked separately. For the alignment
identity, 3,840 tests on five labels, each seeing only four
profiles, passed, and an ambiguous translation example was
rejected. The five-label test is of the combinatorial identity
only. For (8), using one bit per block, checked all 576 pairs
of local permutations and 16,128 single transposition perturbations,
including 18,432 fiber-size adjustments. None of the finite checks
implies general coverage.
