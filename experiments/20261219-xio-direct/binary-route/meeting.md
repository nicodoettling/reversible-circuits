# Meeting by contraction of intermediate coordinate spaces

20 December 2026. **Keep, partial.** [December B](../plan.md),
N=2^n, any fixed polynomial bound s on positive same-wire
NOT/CNOT/two-control Toffoli words (distinct wires, unordered
controls, rightmost acts first). Compare complete words, not
uniformity on a fiber. This note uses no external premise or
intermediate scalar compiler. Sections 1-3 are direct
[Q39](../meeting-lists.md) maps. Section 4 gives a second sufficient
case including an endpoint-only search. Section 5 reviews
[Q38](../rescale.md).

## 1. The states: remove an entire affine group at every cut

Use chronological order when indexing stages. On X={0,1}^n
let I=span(1,x_1,...,x_n) over F2. For a permutation U write

    [U] = span(1,U_1,...,U_n)  in  F2^X,     m=n+1.

These are tables, not descriptions. A frame is such a space.
Test one by taking a fixed ordered basis modulo 1, using fixed
representatives, and checking that the tuple of values is bijective.
Write L_V for this permutation for frame V. Two permutations have
the same frame exactly when they differ by an invertible affine
change on the output, since both coordinate tuples are bases modulo
1. Use a canonical row basis to store every space.

For T=s(n), initialize by computing the prefix frames V_0,...,V_T
after successive Toffolis, repeating the last frame for padding.
All affine gates between them are absorbed automatically. Keep
the endpoint table P too. The endpoints of the frame path are
I and [P]. There is no stored circuit or affine change. Let G have
an edge between frames if one can pass from one to the other by
affine changes and one Toffoli; allow holding. The following
**entire neighborhood** can be listed from a given frame V:

    z -> z + v (a(z)b(z)),      z=L_V(x),                         (1)

where a,b are affine functions with independent linear parts,
v is a nonzero binary vector killed by both linear parts. Take
the resulting frame and include V. There are <4 N^3 choices
before ties. Indeed in a change of affine coordinates, use a,b
as two coordinates and the direction v as a third coordinate
direction; extend the linear parts to a basis of the annihilator
of v and use one more form taking v to 1. This realizes (1).
Conjugating an ordinary Toffoli gives just these choices; the
other outer affine change does not affect the frame. The graph
is undirected. No enumeration of affine bases is used.

**Projection and closure.** For now allow as states *all* these
length T paths for the given P. For each edge compile
L_(V_{i+1}) L_(V_i)^(-1) by the first successful (1) and the
affine correction, computable by elimination. Include L_(V_0)
first and P L_(V_T)^(-1) last; these are affine. All choices use
the stored state alone. By binary elimination, row exchanges by
three additions and bias flips, the total price is O((T+1)n^2).
The ideal product telescopes exactly to P. No spare wire, parity
repair or guess of an initialized state is involved. For n<3
omit (1). The state uses poly(n,T) N bits; all work here is
poly(N,T). Pad as in Q39: for any fixed rational 0<epsilon<1
the bound B=2^floor((1-epsilon)n) suffices eventually; use B+6
with the two padding identities at release. For the finite prefix
use Q39's conventions including canonical enumeration, n=0 empty
and n=1 shortest with its parity exception. All subsequent
procedures restore the same endpoint and graph syntax, including
on rejected instructions. Thus closure does not require the
printed O(T n^2) word to pass the source size bound again.

## 2. A path menu: charge simultaneous width, not number of choices

Fix integer constants C,d>=1, W=N^C. An instruction can choose
any member of a public poly(N,T) list of **guards**. A guard may
specify allowed frames at each layer and allowed transitions
there by poly(N,T) tests depending on P, positions and the two
named frames only. Also allow pinning any prescribed layers
to their values in the *current* path. For example choose one
of polynomially many periodic pin patterns, or a subset of a
public set of O(n) cuts. The pin **values** do not cost advice.
On an incompatible input path stay put. One may impose a fixed
common local guard throughout a restricted state domain, provided
initialization and every output respect it.

Use this deterministic update on a compatible path x:

1. In layer i put the single vertex x_i. Always use the fixed
   ends, guard and pin values. Whenever adding vertices include
   **all** permitted edges between consecutive current layers.
2. Between any two present vertices at layers i<j with j-i<=d,
   add all vertices on all permitted paths between them. Iterate
   to closure. If a layer would exceed W, return x. Otherwise
   output the lexicographically first complete guarded path in
   the final diagram, using suffix reachability and a forward
   greedy choice. Output just this path and P, not the diagram,
   instruction, pins, or update history.

One can add the following inference in the same closure loop.
For a current vertex U at time i, list all vertices in the
radius d ball about U by (1). For a whole interval take these
unions layer by layer and add vertices lying on a permitted
interval path between present end vertices, determined by
forward and backward reachability **within those lists**.
One can use every interval, including [0,T]. No independent
choices for its interior layers need be encoded. All inferences
are monotone as sets grow. There are <=(T+1)W strict vertex
additions before overflow. Each constant ball has size at most
(1+4 N^3)^d, and all path and adjacency searches on the listed
vertices are bounded poly(N,T), even on failure. Importantly,
one does not search for an arbitrary short word for P.

**Meeting theorem (proved).** For each P consider the full path
domain of Section 1 or a fixed locally guarded subdomain. Suppose
for every pair x,y in it some public command has these properties:

* Both paths satisfy the guard and have identical values at its
  pinned layers.
* There is a chain between the paths, respecting these same
  restrictions, replacing arbitrary intervals of <=d steps with
  the same ends. With the ball inference, also allow replacement
  of **arbitrarily long** intervals with the same ends whenever
  corresponding old and new frames are at graph distance <=d
  at each interior cut.
* The uncapped closure from x has at most W vertices in each
  layer. This counts all vertices produced by the inferences,
  including recombinations. A sufficient bound is W on the number
  of frames at each layer of all compatible complete paths.

Then Q39 holds with O(n)-bit instructions. Indeed from any path
in the chain the closure contains the next one's vertices, and
also conversely by reversal. Monotonicity then gives equality of
the two uncapped closures. Neither side overflows. They print
the same full state. The sufficient width bound follows since
an inserted path can be extended using an old prefix and an
old suffix; by induction all current vertices have such extensions.
When using pins they must agree on every application of this
argument to that pair, not across unrelated pairs. All outputs,
including those of other commands, stay in the declared path
domain. Q39's independent uniform instructions with N^(C'+1)
iterations for a C'n-bit menu yield failure <=exp(-N), with
the polynomial fresh-call factor. This is a sufficient condition
on the full domain. No claim that bounded per-cut changes alone
imply the width bound is made.

## 3. Removing the width requirement in one regime

The following simpler update **does not saturate**. For a command
as above list only the radius d ball at each current layer,
intersect with the restrictions, and return the first complete
path. For a pair with common guard and pin values it suffices that
the **least** complete path subject to those restrictions, in the
unbounded graph, lie within d of both paths at every layer.
There need be no bound at all on how many other frames occur.
The algorithm does not have to certify this condition. It returns
a permitted path on every tape, and equals that least path on
each side under the stated condition.

Here is an explicit application with independent choices inside
many intervals and no condition about least paths. Fix any
polynomially long public sequence of affine frame checkpoints,
with gaps at most 2d+1, in the following sense: just their
**times** are public, and the agreed frames at these times may
be arbitrary and computed from the current input. For each P
fix *any* common values for them, not necessarily obtainable
from P alone. Take the domain of all paths through these values.
At each interior time every path in the domain is within d of
one of its two checkpoints, and within 2d of the other path
there. The ball command of radius 2d pinning those times gives
the same state for the whole domain. This permits arbitrary
affine changes of basis at every step, a polynomial number of
unrelated local choices, and unequal positive word lengths. It
is a statement about supplied descriptions, **not** all spellings
of those endpoints. In particular identity padding by arbitrary
nonlinear loops need not preserve these checkpoints.

A more global variant does not even require regularly shared
frames. Given a fixed common chart path U (in the proof only),
allow all supplied paths of radius d per layer around it. Suppose
U is the least path in a common public guard. Use radius d and
that guard; all inputs map to U, which is itself in the domain.
Other commands must be disabled for this narrower domain. This
illustrates why the full-domain formulation above uses guard
membership for outputs, not just endpoint verification.

## 4. Paying once for a direction used at many cuts

Here is a second construction. It can handle a change that appears
in **every** interior layer, without a short local path between
the two representations. It gives a direct criterion on supplied
words. A separate, stronger hypothesis removes dependence on the
supplied spelling.

For a path let D be the sum of all its frame spaces, including
I and [P]. For a subspace U containing 1 put

    B(U) = U + span { f g : f,g in U },

where multiplication is pointwise AND. It suffices to use products
of basis functions. Starting from I, D is generated by successively
adjoining individual products of two elements of the current
span. Indeed a step (1) either adds no direction to the cumulative
span or adds exactly a b: at least one updated coordinate has v
entry one, and subtracting the old affine term gives that product.
This notion of generation is checkable by iterating the span of
all such products that lie in D, enumerating the pairs when
dim D<=C_0 n for a fixed integer C_0. Only single products are
required, not the whole intersection B(U) intersect D.

### Rendering a dictionary

Here is one explicit partial renderer R(P,D) that returns a
short positive word or fails. Define forward and backward spaces

    U_0=I,       U_(i+1)=D intersect B(U_i);
    Z_T=[P],     Z_i=D intersect B(Z_(i+1));
    J_i=U_i intersect Z_i.

Every frame path in D obeys V_i subset J_i: a step and its inverse
each take linear combinations of coordinates and products of at
most two, including constants. Thus these are computable bounds
on the *same* intermediate tables, not just on the dimensions of
possible functions. Retain the initial spaces for the width
accounting below. Before testing width also intersect J_i with
the spaces of functions of degree <=i+1 in the input coordinates
and <=T-i+1 in the output coordinates. To see validity, substitute
backwards through i gates in a coordinate polynomial. Affine maps
cannot increase degree; substituting an ordinary Toffoli replaces
only one variable in a square-free monomial by a term of degree
at most two, gaining at most one. For the other side apply this
to the inverse suffix. Boolean multilinear coefficients are
available by evaluating on support subsets and subtracting the
values already assigned at proper subsets. Even direct enumeration
is poly(N). Optionally shrink J_i further by intersecting
with B(J_(i-1)) and B(J_(i+1)) wherever the neighbors exist,
iterating until stable. Use I and [P] at the respective endpoints.
True paths remain by the same argument. In the case T=0 require
I=[P] and implement P by its affine table.

For fixed constants e>=0 and g>=1 use the following width test:
include both endpoints, and all cuts with

    m <= dim J_i <= m+e.

Require consecutive included cuts at most g steps apart. Enumerate
all m-dimensional subspaces of J_i at an included cut by taking
kernels of at most e linear forms in those coordinates, discarding
nonframes and duplicates. Use only the prescribed frames at the
ends. There are <=2^(e(m+e)) choices at a cut. Between cuts
enumerate all paths of the required length from each listed
left frame by (1), restricting to D at all times. This costs a
factor <=(1+4 N^3)^g per left frame. Retain the successful arcs
and find the first complete path, fixing all ties. Project as
in Section 1. Fail on any unmet test or if no complete path
exists. Thus any witness path inside D meeting the width test
suffices; the renderer never uses it. Its cost is poly(N,T) and
its gate price O((T+1)n^2).

For instance a sufficient profile for the width test at a cut is

    dim U_i + dim Z_i <= dim D + m + e,
    U_i + Z_i = D.

The second assertion holds automatically for D from the given
path, since U_i contains its frames through i and Z_i contains
the rest. A way to check the first is to count directions generated
prematurely from each end: if A_i and B_i are the actual prefix
and suffix sums of frames (both including V_i), the excess above
m before any optional shrinking is exactly

    (dim U_i-dim A_i) + (dim Z_i-dim B_i)
               + (dim(A_i intersect B_i)-m).

This last term counts older directions used again that are not
already carried by the current full register. The estimate uses
no independence claim about arbitrary intermediate Boolean wires.

### A closed list of actual states

Fix C_0,e,g and an integer c>=0. For a table P take as states
**just** (P,D) with I+[P] subset D, dim D<=C_0 n, D generated by
products as above, and R(P,D) successful. These predicates are
decidable in poly(N,T); no description of the generating products
is retained. Projection is R(P,D). Initialize from the cumulative
span of the supplied word when it passes. In particular any
supplied word with the dimension and width bounds passes.

From (P,D), allow <=c steps each adjoining one product of any two
current linear combinations. Then allow taking the simultaneous
kernel of <=c arbitrary linear forms on the resulting space. Keep
the resulting dictionary only if it passes the state tests;
otherwise stay put. Fixed reduced bases specify all choices.
The cost of instructions is at most

    3 c (C_0 n+c) + O_c(1) bits.

Every instruction is closed, including failed guesses; no need to
recover a witness path for the old D from a rendered word.

**Meeting proof.** Whenever two states D,E have

    dim(D+E) - min(dim D, dim E) <= c,                              (2)

one can go from D to E in one instruction, while E stays put.
Follow a product generation of E starting with D. At a dependent
step skip the product; both operands remain available in the
current span for all later products. At most c independent steps
give D+E. Now E is a subspace of codimension <=c. Take its defining
forms. These instructions exist even if no directions of a
particular basis of D are common with the chosen basis of E.
Intermediate products and the larger sum are not issued states.

Consequently (2) for every pair in the stated fiber suffices for
Q39. Even a hub E in this fiber satisfying (2) with every member
suffices: both instructions go to E. A weaker requirement is a
possibly different intermediate E for each pair, within (2) of
both. This gives a concrete test in **rank distance**, not number
of gate disagreements or the number of cuts at which an action
changes. The total dimension can be linear above m. Hypotheses on
the full fiber matter: bounding just the distance of the two
supplied spans would not imply it.

**A domain not requiring any diameter hypothesis.** Fix any
allowed reference D_* for P (in the domain definition only).
Allow any successful generated D at distance (2) <=c from D_*
for which D_* is the least successful generated dictionary in
the whole fiber, in a fixed ordering. Use one deterministic
command enumerating the above list and choosing its least member.
It maps the entire domain to D_* including D_* itself. More
generally select the least over the list whenever it is known
to contain the global least. There is no assumption that the
published or initialized state stores that least dictionary.
This version is again only a condition on which spellings can
be supplied. In the diameter and common-intermediate versions
the ordinary Q39 repeated random commands suffice.

**Endpoint-only variant.** Suppose some path for P has dictionary
D meeting the width test with

    dim D - dim(I+[P]) <= c.

Start at I+[P] and enumerate the <=c product adjunctions alone.
The same skip argument reaches D. The width test and successful
rendering can be checked directly, so the first success gives
a single deterministic word from the endpoint alone. In this
variant **every** input spelling computing that endpoint is allowed,
even if its own cumulative span has dimension much larger. One can
try all T<=s(n) separately, so a short witnessing path need not be
extended by holds that change a width test. There is no bound on
the number of affine changes or a restriction to coordinate
controls. This does not claim that all short words have only
constantly many extra directions.

### A two-sided degree guarantee with no supplied witnesses

Let r_f(j) be the binary rank of the coefficient vectors of the
n forward output bits on monomials of degree **strictly above j**
in x. Similarly let r_b use the inverse outputs as functions
of the final address. These ranks do not depend on affine changes
of either coordinate system: linear combinations and constants
give the same span modulo degree <=j for j>=1, and an affine
change of variables and its inverse preserve that filtration.

**Proved.** Suppose some spelling uses T<=s(n) Toffolis with
arbitrary affine changes. Fix integer constants e>=0 and g>=1.
Include cuts 0,T and enough other cuts for gaps <=g. Require,
on all included cuts **including zero**,

    r_f(i+1) + r_b(T-i+1) >= T-e.                                (3)

Then there is a deterministic table-only word of O((T+1)n^2)
gates, found within poly(N,s) work. In particular **all** given
spellings of this endpoint, regardless of their individual ranks
of intermediate signals, get the identical state. One can try T
in increasing order, taking every cut passing (3).

Indeed the witnessing path adds at most one direction per step,
so its D has dimension <=m+T. At zero r_b(T+1)=0 by substitution.
Thus dim(I+[P])=m+r_f(1)>=m+T-e. The product adjunction search
above needs at most e choices. On D take the linear test recording
the high-degree coefficients in both coordinate systems, with
cutoffs i+1 and T-i+1. Its rank is at least the **sum** in (3):
on [P] one gets the forward rank with zero inverse coordinates,
and on I the inverse rank with zero forward coordinates. Thus its
kernel has dimension <=m+e, and contains V_i. This proves the
required width and the theorem. A maximum degree on just one
bit would not justify (3).

For example use wires z_0,...,z_(T+1) with T=n-2 and run

    y_i = z_i + y_(i-1) z_(i+1),      i=1,...,T,
    y_0=z_0,    y_(T+1)=z_(T+1).

The top monomial of y_i is z_0 z_2 ... z_(i+1), of degree i+1.
In reverse z_i=y_i+y_(i-1) z_(i+1) recursively has top monomial
y_(i-1) ... y_(T-1) y_(T+1) of degree T-i+2. Induction gives
these terms with coefficient one; distinct degrees imply the
respective high parts above either cutoff are independent.
Thus the two ranks are T-i and i. Arbitrary affine changes at
both ends preserve (3), and there is no assumption on finding
an ordering of the wires or on the input spelling. Both maximum
degrees are n-1. More generally the proof allows a bounded
deficit in the two ranks, even if the missing degrees differ
by cut. This is a gate-count and rank application, not an
unqualified result for large T.

**Limits and boundary checks.** Holding at every step gives D=I
and renders every affine endpoint. If e=0 there is only one possible
frame at a cut of dimension m; if dim J_i<m a true path cannot pass.
A full variable alphabet permits a product followed by its inverse,
so intermediate span dimensions cannot be bounded just by the
distance between endpoint spaces. Late stabilization U_i=Z_i=D
over a long middle interval can make the width test fail. Constant
d in Section 2 does not let us enumerate paths of unbounded length
without a width or least-path argument. For arbitrary polynomial
source words the missing step is a bound ensuring a common small
diagram or comparable renderable dictionaries on the closed state
space. No such general bound is proved.

## 5. Q38 proof review

**No blocking gap found.** Fix the two sources, any public
auxiliary input and the final tester. Use nonempty bounded fibers
(empty fibers give no comparison). The suffix experiment in
Section 2 must take fresh independent tapes, including for the
final tester if randomized. With j the ceiling of
log2(16(r+1)N^k), the dyadic tau satisfies the strict lower and
weak upper bounds, including an exact power of two. Outward
rounding has cost <=2 tau in width. If the rounded endpoints
agree the suffix is constant. Otherwise, in unscaled units the
mean absolute error of the frequency is <=tau/2, projection into
the interval is nonexpanding toward the true mean, and grid
rounding loses <=(u-l)tau. The acceptance probability one is
implementable by accepting all grid points. The resulting <=2 tau
error holds for every valid next state. There is no simultaneous
accuracy event or union bound over the fiber.

After applying (38.1) the two errors cost at most 4 tau, and
the width enlargement costs at most 2 tau since epsilon_i<=1.
Iterating gives (38.2) with 6r tau < (3/8) N^(-k), so eventual
product <=N^(-k)/2 is enough. For r=0 this product requirement
does not hold, as expected. The auxiliary test has m=2^(2j)
copies of the honest suffix plus D and polynomial counting and
grid arithmetic. At fixed k that is polynomial even for polynomial
r. It contains **no** copies of other rescaled tests. Hardwiring
the two O(j)-bit extrema and fixing the auxiliary coins separately
are legitimate with uniform nonuniform bounds. One enlarged size
bound covers every stage, including the case where the stage and
fiber that maximize the gap vary with n. In repeated calls enlarge
the final tester first to include the other fresh simulations,
then apply the same bound and telescope.

For Section 3, H=D n with a fixed positive integer D>4/c gives
N^2 2^(-cH)<=N^(-2), and efficient specialization fits the enlarged
test budget. This uses the padded h-bit paths, not all 2^H leaves.
For Section 4 the product bound is (1-N^(-a))^(N^(a+1))<=exp(-N).
Only the final state may be released, and the updates cannot
retain source-specific history outside the compared states.
No actual local or whole-fiber computational bound is supplied by
the rescaling argument itself.
