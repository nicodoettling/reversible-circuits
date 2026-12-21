# Coupled scalar discovery by implicit graph equations

21 December 2026, 146675c with the experiment delta.
[Checkpoint](implicit-checkpoint.md), [Q150 audit](q150-audit.md),
[previous scalar fit](branch-layer.md). **New sufficient interface,
unconditional chart and learning algorithms. The unrestricted
dictionary step is open.** No premise. This is not a rank
bound on the endpoint, its table of signs or a path law.

## 1. Statement

[December B](../plan.md), positive n-wire NOT/CNOT/Toffoli
with distinct wires, rightmost gate first, N=2^n, any fixed
polynomial source bound s. Use x for the input and y for the
output of P. The pairs below are proposed pairs, not promised
edges. Fix rational 0<alpha<=1/16 and write

    l=floor(alpha n),    b=floor(alpha n/32),   m=n-b,
    h=floor((m-1)/2),    M=2^b,                  L=2^floor(alpha n/4).

In each copy of the n-space fix binary linear coordinates

    x=(x0,c),   y=(y0,d),       |c|=|d|=l.

The two projections must satisfy the following public condition:
each value of (x0,y0) occurs on **at most two** graph edges.
Section 2 constructs such projections for every permutation.

For orientation X use scalar equations over the binary field

    E_j(x,y) = e_j(x,y0) + sum_i d_i a_ji(x,y0) = 0.             (I)

For orientation Y the coefficients may instead depend on
the whole y and x0, with c the linear variables. The two
lists need not be reversals, or even have the same false
positives. In each orientation require:

1. All N true pairs obey the list.
2. The number of false pairs obeying **all** the equations
   is <=N 2^(-l/2).
3. There are poly(n) equations. The coefficients in (I)
   can be computed by Boolean logic of polylog(n) depth
   over polynomially many affine bits and bits from
   positive words on the respective sides, or XORs of
   such terms. In the XOR case use only a constant number
   of layers of unbounded XOR separated by Boolean logic
   as above. Sum the literal term prices, counting the
   copies before expansion of this shallow logic: allow
   at most L 2^o(n), with a word charged length plus one.
   The y-side probes must be independent of d everywhere
   in orientation X, and the x-side probes independent
   of c everywhere in orientation Y. The full side has
   no such condition. The independence is checked on
   tables. In particular these may be deep n-wire words.

Use the quantitative version of item 3 in which the sum of
all input prices after duplicating through ordinary binary
logic and compiling the XORs is <=L 2^o(n). Polylog depth
means bounded fan-in AND, NOT, etc. before the large XORs;
an exponential number of monomials is charged, not free.
The dictionaries of Section 3 satisfy this bound.

**Result.** Given public lists passing this finite test, there
is a deterministic bounded poly(N,s) compilation with eventual
length 2^floor((1-alpha/256)n) on the same wires. For table-only
list discovery the entire word is identical on equivalent
spellings, including unequal lengths and polynomially many
fresh calls given both sources. Verify all images, use the
public maximum with s(n)+6 for n>=2, padding identities of
lengths two and five and canonical finite startup as in
[Q32](../fixed-subcubes.md); n=0 empty, n=1 parity convention.
Use verified padded source on failure without comparison
claim. This concerns P, not uniformity on a fiber.

**Difference from a forward predictor.** A row of (I) can
depend nonlinearly on a proposed output of length n-l as
well as on the input. The test only has to solve a small
linear system **given both**. An attempt to invert an
arbitrary learned map y -> common labels is not part of
the algorithm. The labels can instead be mixed functions
of both records. Nor does the proof enumerate all y for
each completion of x; it saves l bits on that product.

## 2. Selecting the two omitted blocks

Choose independent binary (n-l)-by-n random linear maps
on the two sides. A union bound over nonzero linear
combinations of their rows gives probability <2^(1-l)
that at least one has deficient rank. For three distinct
edges the two differences from the first input are
independent over F2; so are the two output differences.
The probability of a common projected pair is 2^(-4(n-l)).
The expected ordered triple count is <=2^(4l-n). Thus
the sum of this count and the two counts of nontrivial
row dependences has mean <1 eventually. Fix the bits by
conditional expectations, counting all events by ranks
of affine systems in the remaining bits. This is polynomial
time in N. Complete the rows to invertible coordinates.
Also try other projections, retaining only those meeting
the same check. This lemma is simultaneous for the whole
graph, not a random-location condition on a probe.

## 3. Discovering implicit tests from the graph

For each orientation supply a public menu of scalar
**atoms** of the allowed affine-in-the-block form. For
example take functions on x given by actual short words
and functions on y0 given by different short words, their
mixed products, and copies multiplied by a d_i. Use both
orientations separately. Impose the stated total price on
the menu, with polynomial repetition allowed. Nothing
requires every pairwise product; charge all included ones.

There is a deterministic algorithm returning <=2n+1 learned
equations with exactly the same common zero set as **all**
linear combinations of atoms which vanish on true pairs.
Form the matrix of atom values on the N edges. Find its
binary kernel. Each coefficient vector therein is a
valid equation. A pair is forced to survive iff its
atom vector lies in the row span, as is checked by
elimination. Over all other pairs a uniform equation
from the kernel is one with probability 1/2 at each.
Fix its basis coefficients in order, preserving at least
the expected number of separations among currently surviving
nonforced pairs. The conditional probability is either
one half or an already fixed bit. Iterate on the survivors;
after 2n+1 equations there are none. Empty kernel and
empty survivor sets require no special randomness.
This discovers the strongest simultaneous zero test for
that atom space, not a random equation that must predict
P on its own. Score the actual false pairs by enumeration.

One can use **different menus** and pool their selected
equations. More generally, first consider any polynomial-in-N
family of menus of bounded total individual price. Compute
the set of false pairs each can separate. Starting with
all false pairs, take a menu covering the most still
unseparated pairs per unit of price, using its compressed
list. If the union covers them all and a subfamily of
price B suffices, the greedy price is <=(1+ln(N^2)) B:
with j pairs left, some member of that subfamily covers
at least j/B per unit price, and sum unit charges by
the harmonic bound. Recompress the selected menus' union
by the kernel procedure. Use this rule to cover all
**separable** pairs if some are forced in every menu.
Compute and charge the actual union, not the full family
examined offline. All families, membership tests and
ties must have bounded polynomial computation.

### A joint word-based search, not a supplied intermediate bit

Here is a concrete all-input way to obtain large menus of
actual nonlinear probes. For each of T=max(1,s(n)) cuts
consider all positive prefixes with blanks and all inverse
suffixes. In orientation X use prefixes on x. On the other
side use programs on y0 alone (or arbitrary public words
verified independent of d), and vice versa for orientation
Y. A whole exponential family of possible equalities
between a feature of x and one of y0, even up to an
unknown linear correction in d, can be searched without
enumerating the descriptions:

* For one wire take the binary span of the functions
  attainable by the prefix program. Compute a basis of
  actual words by propagating the span of permutation
  matrices through all choices of each letter, using
  elimination after each step. Appending a fixed letter
  is a common linear map, so this preserves the exact
  span. Project to the desired wire at the end and
  eliminate again. Do the same for functions on the
  other side. Costs are polynomial in N,s even when
  the basis is too expensive to print.
* Include the union of the two collections of bits as
  atoms, with the linear variables. Mixed products from
  independent programs can be spanned by taking the
  products of the two bases. For shared choices use
  synchronized tensors of a fixed number of trajectories.
  The resulting kernel learns relations even if **no**
  individual basis pair agrees. In this calculation
  use the bits as F2-valued functions, not the sign
  vectors used in [the real regression](branch-layer.md).
* Try the spans also under arbitrary public partial slots
  from [Q150](../branch-capacity.md). There is no need to
  preserve probabilities of paths discarded in the span
  propagation. Check the actual support price of learned
  equations, not the dimension of every initial space.
  For instance, for a given false pair solve for a kernel
  vector taking value one there, try pivot orders deleting
  expensive coordinates first and dropping unneeded terms
  while feasible. The resulting valid equations themselves
  are menus of one. Pool with the preceding rule. These
  steps are constructive but do not assert minimum support.

This method has a genuine short witness **before price is
imposed**. At the full cut, all bits of the true P are in
the forward propagated span and all inverse bits in the other.
The equations comparing each of those bits to the proposed
output bits fit (I), with the omitted d only linear. The
same holds at the opposite end for the inverse. If using the
actual hidden words as atoms, 2n equations suffice in total
with zero false pairs, at polynomial price, for **any**
projections. Taking a basis preserves their functions but
not the number of terms in their expressions. The interior
cuts instead support relations between two nonlinear
representations. Neither a large correlation under the
uniform word law nor a small rank of the full space is
used by the successful test. A guarantee on the discovery
price does not follow from the witness argument.

## 4. Charts with an invisible block on the shorter side

The [Q32](../fixed-subcubes.md) sweep needs new charts;
its original visible-subspace argument is **not** enough.
Write a=A x and v=D y for the input and output charts,
with m main bits followed by b slot bits. Put S_X=ker(x0)
and S_Y=ker(y0) in the sense of the two projections of
Section 2. Require

    A S_X in V_X = first h main positions,
    D S_Y in V_Y = last h main positions,

where this notation refers to the linear parts and coordinate
subspaces. Relative to bases starting with the kernels, take
those l columns iid uniform in the indicated V, the remaining
columns uniform in the entire n-space and independent biases.
As in Q32 both maps are invertible with probability >=1/32
eventually: each restricted list has failure probability
<=2^(l-h), then the completion probability is >=1/4 per side.
Do the following estimates **before** conditioning.

At boundary i=0,...,m the address is v[1..i],a[i+1..m].
At step i to i+1 the common address is v[1..i],a[i+2..m].
Use Q32's same tag of length q=b+ceil(b/2), made from the
two slot strings, and coarse value of length b. Write
k0=ceil(256/alpha).

**Balance.** For a bucket and an aligned dyadic interval of
u coarse values, each record qualifies with probability
p=u/N by the biases. For two distinct records with both
differences outside the respective kernels the joint
probability is p^2. For exactly one kernel difference it
is at most p 2^(-h). For example if the input difference
is in S_X and the output difference outside S_Y, there
are i unrestricted output bits and max(0,h-i) restricted
input bits in V_X in the bucket. The opposite orientation
costs m-i plus max(0,i-(m-h)). There are <=2N 2^l such
ordered pairs. **Both** differences may be invisible at
the middle. But there are <=N such ordered pairs by the
coarse multiplicity condition; upper bound them simply by p.
Thus E(count-u)^2 <=2u+2u 2^(l-h)<=3u eventually.
The expected sum W of the Q32 squared discrepancies is
<=W0=3(m+1)(b+1)N including the whole intervals.

**Ties.** At a step, count ordered tuples of k0+1 records
sharing the whole tag and common address, with the k0
differences to the first record independent on each full
side, and **also independent as joint vectors (x0,y0)**.
For a fixed prefix of a tuple expose the two linear maps
on its previous differences. A fresh difference outside
the kernel plus the previous span on its own side has
uniform full-space image given these exposures (translate
by any linear map vanishing on the kernel and previous
span). Call such a side free. On either side, even if not
free, the full-side independence still allows translations
by V on the new vector. Thus imposing specified image bits
inside V costs the full number of those bits. The two
conditional map laws remain independent given their actual
exposed values.

There are <=N choices free on both sides, each paying
2^(-(m-1+q)). There are <=2 times 2^(l+k0) choices not free
on at least one side. If exactly one is free the overlap
calculation above still gives at least h-1 bits in total.
For **neither free**, joint projected independence does
not by itself suffice: the two separate linear combinations
of earlier differences could be different. To exclude
this case strengthen the tuple selection as follows. Require
at each extension that at least one of x0,y0 be outside
its own previous affine span. Use the resulting ordered
tuples only. Greedy selection from a tied pile is still
possible: with j earlier differences the two projected
affine spans contain at most 2^(2j) pairs and at most
2^(2j+1) records, by Section 2. The two full affine spans
exclude at most another 2^(j+1) records. Thus a pile
larger than 2^(2k0+3) supplies such a tuple. This selection
condition depends only on the fixed graph, not the maps.
The expected number Z of these tuples is at most

    m N [ 2^(1-ceil(b/2)) + 2^(2+l+k0-h) ]^k0 = o(1).

Here k0 b/2 >=4n-O_alpha(1) and h-l is linear. Expose
whole columns by conditional expectations for

    [either map singular] + W/(128 W0) + Z

as in Q32. Expose the restricted columns first. The singular
term uses the independent-column completion count; each
indicator in the other terms is tested by rank of linear
equations in the unknown entries. This costs poly(N,s)
at fixed alpha and gives invertible charts with W<=128W0
and tie bound 2^(2k0+3). The larger constant affects only
polynomial overhead in n at fixed alpha.

## 5. Evaluating a parity of record predicates

In orientation X, for each fixed x,y0 solve the public system
(I) in d. Propose its unique solution, or nothing if it
is inconsistent or not unique. This gives a **fixed graph
of proposals**, not assumed functional in x. Put
E=N 2^(-l/2). Its symmetric difference from the true graph
has size <=2E. Every false proposal was a false zero, and
every lost true edge had another solution at the same x,y0.
That solution was a false zero and different lost true edges
use different pairs (x,y0). The analogous statement holds
separately for Y. Find these sparse differences offline.

At step i with i<=h use orientation X. The i visible v
coordinates depend only on y0 by the placement of V_Y.
They are independent affine forms on y0 since D is
invertible. Complete them to coordinates of y0. The
other m-1-i supplied bits are affine coordinates of x.
Enumerate the remaining bits of x and y0, a total of

    2^((n-(m-1-i))+(n-l-i)) = 2^(n+b+1-l)

choices. The following XOR rule, extending [Q140 Section 2](
../return-path.md), is important. For each fixed guess
the maps to the two probe inputs must each be injective
on the m-1 external bits:

* Put the i supplied v bits padded with zeros into the
  missing x coordinates by XOR with their guess. They
  fit since there are b+1+i such coordinates.
* Spread the m-1-i supplied a bits into the n-l-i free
  y0 coordinates and l dummy d coordinates. XOR into the
  former's guess and place any remaining bits directly
  in the latter (pad by zeros). They fit since n-i is
  at least m-1-i. Transform back through the fixed
  coordinate maps. The dummy bits are not the solution d.

Each probe sees a genuine affine injection even on false
pairs, and for fixed context every (x,y0) completion
still occurs once. The probes on y ignore the dummy bits
on every input. Apply [Q134](../component-probes.md) to
the individual probes, not to an address containing the
computed solution. Then solve the binary system in d,
including the uniqueness and consistency flags, by the
binary rank logic in [Q117 Section 5](../compact-parity.md):
test full column rank, augmented rank and feasibility of
each prescribed coordinate. The poly(n) by poly(n)
systems take polylog(n) Boolean depth. Ordinary affine
logic on the actual solved pair gives every remaining
chart test, tag, deletion condition, projection or literal
requested by Q32. No probe needs a noninjective call.

For i>h the shorter a part has length <=h. V_X is then
invisible, so exchange the roles. At an endpoint sort
the actual slot and any counter pins are specialized, so
one entire side is given on an injective affine context.
Guess the n-l coarse bits of the opposite side by the
same XOR completion with the supplied free context, using
the l dummy bits for any overflow. Use X at the input
end and Y at the output end. This costs <=2^(n-l) choices.
The b+1 local bits at a step and the remaining slot bits
at either sort eventually give the constant bank needed
for triple operations.

XOR the proposed record tests using one common double swap
and a final conversion. **Before** any singleton test correct
this parity once: for each edge of the symmetric difference,
toggle its fixed predicate gated by equality of the supplied
address pieces to that edge's charts. It occurs precisely
once in matching contexts, independently of the varying
guess which produced it. At a sort, to read a specified
bit of the opposite endpoint, use the same corrected
parity with that bit as the predicate. There is exactly
one correct record on the specified side. This charges
the exceptional pairs once, outside the completion loop.
Do not invoke tie bounds for the proposal graph.

## 6. Price

Q134 supplies (word length plus one) times 2^o(n) per probe;
balanced Boolean logic and system solving above the probes
cost 2^o(n) duplication by the triple commutator rule. The
XORs cost linear total price. Thus every corrected label
query costs at most

    2^o(n) [ 2^(n+b+1-l) L + N 2^(-l/2) ].

Use the deterministic sweep of Q32 Sections 3-4 on the
**true** records with Section 4's charts. Its balance
calculation is unchanged, and the singleton and order
tests still cost poly(n) copies at fixed tie bound. The
two sorts and all tags cost at most 2^(5b+o(n)) times
the label price, plus 2^o(n) N 2^(-b/2) for offsets and
the final sparse even correction. Savings as fractions
of alpha n are at least 3/4-6/32, 1/2-5/32 and 1/64
up to o(1), respectively. All exceed 1/256. These are
charges on literal positive words; chart coordinates and
matrix solves are not additional initialized wires.

**First gap.** Learn inexpensive equations with sufficiently
few false zeros in the two directions on every short endpoint.
Sections 2 and 4 need no assumption on P. Section 3 does
learn all relations in a proposed public space, but there
is no general reason known that the price of a separating
subcollection of public atoms is small. A single true
spelling proves existence before making the atoms public,
not the required discovery or joint comparison. This result
does not assume the success of that step.
