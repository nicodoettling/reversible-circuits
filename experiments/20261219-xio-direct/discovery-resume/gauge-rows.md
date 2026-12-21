# Finding checksum words by solving both sides of the address graph

21 December 2026 on 146675c with direct drafts.
[Q209](../anchor-checksum.md), [audit](q209-audit.md),
[checkpoint](gauge-rows-checkpoint.md), [contract](../plan.md).
**Unconditional algorithm and partial coverage theorem; unrestricted
coverage unresolved.** Only constructive synthesis from the table.

The algorithm below produces actual controls and thus all checksum
answers at once when it succeeds. It does not evaluate moments of
the number of matches. It searches for a way of making a pair of
symbolic computations meet. Neither a putative intermediate state,
nor the meeting points, nor the directions on which to specialize
the controls are inputs. It uses both the two-bit gauge and the
fact that we have the exact endpoint for **every** address.

## 1. Removing a cancellation in the actual schedule

Use N=2^n, n>=4, a fixed polynomial source bound h>=1, Q209's
positive NOT, CNOT and two-control Toffoli with distinct wires
and unordered controls. Execution order below, rightmost gate
first in products. Fix anchor x and work in difference coordinates,
with endpoint E(d)=P(x+d)+P(x). Over the binary field the update is

    y_c += y_a y_b + u y_b + v y_a.                         (G1)

For two consecutive identical mandatory gates the action depends
only on the two XORs of their control pairs. In particular with
unweighted controls, for **every** endpoint statistic, even an
arbitrary function of all N outputs, its sum against a character
is zero unless the masks on each such pair are equal. Flip
corresponding bits in both letters to pair off the terms.

In fact in the Q209 schedule use a spare b for each switched
CNOT(a;c) inside the optional Toffoli(a,b;t). Number the
positions starting at zero. For field argument T, all the
character masks of (209.7) that survive must annihilate

    (1+T^2) T^j,  (1+T^2) T^(j+1)                          (G2)

for every j starting a mandatory pair (the exponent j here is
the **bit** index). At the consecutive run of standalone CNOT
switches, j advances by four. If T is nonzero and not 1, has
full binary degree log2 q, and that run contains at least log2 q
switches, these vectors span the whole field: T^4 has the same
degree by Frobenius, and we just scaled its consecutive powers
by a nonzero constant. The run can start anywhere. Such a run
is available by grouping the alphabet by gate size, eventually
for every q=poly(N). For this statement the in-gadget spare is
immaterial. This is a reason to take a section before summing.

More precisely, for this order, without isolation or other
control-dependent weights, **all** the endpoint-only features
of (209.9) on these T are supported at a=0, regardless of how
many powers or entries are used. The normalized projection
in (209.8) is at most 1/sqrt(q), or zero after removing the
constant in checksum-histogram coordinates. The exceptional
arguments in degree s=log2 q>=2 number <2 sqrt(q), by summing
2^j over possible proper subfield degrees j<=s/2. Indeed the
degree divides s by the tower law and a subfield of size 2^j
consists of roots of X^(2^j)-X. Thus the mean projection length
is at most 3/sqrt(q), below the Q209 soft threshold
sqrt(128 l B/q). This statement concerns this particular
unweighted calculation, **not** arbitrary answers, cost levels
or the quotient below. Subtracting the mean over a instead
of removing the a=0 entry merely changes the surviving line to
the centered point mass, giving projection at most 1/sqrt(q-1)
for nonconstant characters and zero for the constant one.

Here is an explicit smaller section which keeps every promised
table. Put x=0 or try all x. For an original gate, follow its
actual anchor in the existence proof. A NOT induces no change
on differences, a CNOT is a linear shear, a Toffoli has form
(G1) with its actual anchor controls. In each original slot,
visit every target c once in a fixed order. Allow the shift

    y_c += sum_a L_a y_a + sum_{a<b} Q_ab y_a y_b            (G3)

with no c among a,b. At most one target and one quadratic
are needed in that slot in the existence proof. Every choice
of the coefficients prints a genuine word. The gauge change
by an address whose current state is z fixes Q and adds
sum_{b != a} Q_{min(a,b),max(a,b)} z_b to L_a.

For a **linear section back to the original Q209 bits**, order
the alphabet by target if using (G3), or put each separate
original switch in its original place with its own local
coefficients. In a CNOT switch set one (G1) pair to zero and
the other to make the desired linear increment. In the
six-gate switch, set the two CNOT switches to add Q_ab y_a
to the spare, with the two Toffolis into c unshifted. Their
net increment is Q_ab y_a y_b, with the spare restored. This
uses only zeros and copies of coefficient bits. For an
order-independent simple choice use just the
standalone linear and the pure quadratic switches as above:
in the single-active-original-gate witness, all nonzero
increments in a slot have the same target and commute.
This last section works even for the grouped-by-size order
in (G2). Search on the underlying mandatory gates with
these linear constraints; no need to evaluate cubic expressions
in (G3). Also try the full free space. On success use the
literal controls of the selected section for F_b.

## 2. Two symbolic sweeps

Let S be any publicly prescribed affine space of the l=2m
controls, including either choice above. Use ordinary affine
coordinates on S. For each d in a set D start a forward sweep
from d and a backward sweep from E(d). A state is n affine
forms on S. A backward step uses exactly (G1), since neither
control wire is the target. For a state with control readings
p,q the only candidate nonlinear expression is

    J=(p+u)(q+v)+uv.

For affine forms write a bar for their linear parts. The
polar matrix on the direction space of S is

    C=(pbar+ubar) wedge (qbar+vbar) + ubar wedge vbar,        (G4)
    a wedge b = a^t b + b^t a        (row covectors).

It is alternating of rank 0, 2 or 4. In binary coordinates
squares are linear. Thus the step is affine **exactly** at
rank zero. In particular one need not specialize both free
bits when the anchor and address products have equal nonzero
polar forms. At rank zero compute J from its value at the
origin and on unit vectors. Execute such steps from either
side until the sweeps meet or both fronts have nonzero rank.
At a meeting add the n affine equalities of the two states.
Discard an inconsistent system; after a strict restriction
restart. Old affine steps stay affine under restriction.

There is a further public simplification when just one gate
remains. Equate all n-1 unaffected wires first. For the last
equation J=change, a rank-two quadratic has the form AB+L
for independent linear forms A,B and affine L (factor its
polar matrix by choosing a symplectic pair, then subtract
AB). When L depends only on A,B, complete the product by
shifting A and B. If the result must equal one, **both**
shifted forms must be one. More generally one can impose
all affine implications of this last equation by evaluating
at most 2^5 patterns: the four forms in J and the proposed
change. Keep their realizable satisfying patterns, take the
affine hull and pull it back, rejecting an empty list.
This is the exact affine hull for this equation because
all points in any pattern's fiber behave identically.
If the hull did not reduce dimension and the equation was
not identically true, leave the gate unresolved. These
rules do not assume the existence of a genuine path.

## 3. Finding an unknown restriction without guessing its directions

Take a fixed integer k>=0. Suppose there is one b* in S
correct on D and an **unknown** affine W inside S containing
b*, codimension <=k in S. For each d separately allow an
**unknown** cut j_d from 0 to m inclusive. Require only that
on W all forward states through j_d and all backward states
down to j_d be affine functions of the controls. The states
from the two ends need **not** agree on W. The only required
agreement is at b*. No size bound on the actual number of
controls varying on W, or on its number of linear dependencies
in the original free alphabet if S already imposes them.

**Claim.** In 2^(3k) poly(N,m) bounded time find a word
agreeing on D under this hypothesis. In fact return a union
of affine solution sets containing every such b*. All returned
points agree on D even if the hypothesis fails.

Run Section 2 to closure. If everything met, output this
current affine set. Otherwise choose **any** stalled d and
branch on one of its two stalled steps, trying both sides.
For that step take a basis of the row space R of (G4), rank
r. Branch on all 2^r evaluations of those basis forms, not
on all possible input trajectories. Restrict the controls
accordingly and repeat. Debit r/2 units of budget. Do not
enter a child with negative budget.

Proof. On a branch containing b* replace W by its intersection
with the current space S' and let U be its direction space.
Restrictions never increase its relative codimension. With
steps 1,...,f finished from the left and g+1,...,m from the
right, f<g, either f<j_d or g>j_d. On the corresponding
side the prescribed next state is affine on the restricted W,
so C vanishes as a bilinear form on U times U. This is true
even if the other side has passed its assigned cut. Hence

    dim(R intersect Ann(U)) >= r/2.                         (G5)

Indeed C maps U into R intersect Ann(U). The dimension of
C(U) is dim U minus dim(U intersect ker C). In the
nondegenerate r-dimensional quotient by ker C the image
of U is isotropic and so has dimension at most r/2. Equivalently
the restrictions of the covectors in R to U have dimension
at most r/2, proving (G5). Fixing the basis values to those
of b* shrinks S' by r dimensions but W by at most r/2.
This pays the debit. At zero remaining budget an unresolved
address is impossible on this branch. All terminal affine
sets are sound by equality at the meeting states and
invertibility, independently of the proof branch.

At each split a side of rank r uses 2^r children with
remaining budget reduced by r/2. Relative to 2^(3k) the
two sides combined cost at most 2*2^(-1)=1. Internal
work adds at most a polynomial factor in k<=l (truncate k
to l). At a node at most l strict affine reductions require
restarting. All state sweeps, rank computations, hulls and
systems are over bits and polynomial in N,m. Thus k=O(n)
is admissible with arbitrary fixed constant, without an
m^k or N^k cost. There is no enumeration of the cuts.

## 4. Using the full table before either side gets through

There is a simultaneous public preprocessing step. It does
not require the unknown W. Form the following **single**
binary column as a function of an assignment b:

    1, b, all U_j, all V_j,     0<=j<=m,
    U_j=D_j ... D_1,    V_j=D_(j+1) ... D_m.                 (G6)

Use N by N permutation matrices acting on column point
indicators. Each D is its own inverse. Include any fixed
tensor powers of this entire column through order s>=1.
Compute the binary span of the resulting columns **before**
endpoint restrictions, not a sum over paths modulo two.
Then set the constant to one and impose the linear constraints

    U_j=V_j E   for all j,                                   (G7)

also multiplied by each monomial to degree s-1. Here E is
the public permutation matrix. Intersect and project to b
by elimination. The resulting affine space S0 contains
every exact control from this search alphabet. With s=1
this uses all affine identities of controls, full intermediate
table entries and reverse table entries on the unrestricted
paths, even across incompatible cuts and addresses. It is
not necessarily the hull after selecting exact paths.

To compute the span, initialize all matrices to identity,
future b bits to zero. At slot i, for each fixed candidate
letter, left multiply U_j for j>=i and right multiply V_j
for j<i by D_i. Set the current two bits from the constant.
These are linear maps on (G6); take their tensor powers.
Propagate only a basis under each available letter and reduce
their union to a basis. This preserves the span exactly by
linearity. The section of Section 1 can be processed a whole
switch at a time (boundedly many choices), retaining even
its internal cuts. For a cost-level version use a direct sum
over running costs. The dimension before that sum is
O_s((m N^2)^s). Arbitrary linear constraints on past bits
cannot just be treated as independent letters. One may,
however, condition on k=O(n) linear forms by keeping their
2^k partial syndromes, and impose other known linear
equations afterwards. Thus this can also be used within the
split algorithm, tracking the at most 2k branch evaluations.
Only intersect with implications of the **full** endpoint
when seeking full solutions (or restrict (G7) to the tested
columns when seeking agreement on D alone).

Here are two literal uses:

* Start Section 3 on S0. Codimension is then charged **inside
  S0**. Any number of public affine restrictions obtained by
  meeting at further addresses are free. Alternatively solve
  separately on different panels D with fresh k for each;
  take the affine hull of each returned union and intersect.
  This latter operation preserves a desired b* if it qualifies
  separately on every panel, even with unrelated W's. It need
  not preserve all other exact words, so use a separate trial.
* For any resulting nonempty affine space b0+U, at argument
  T compute the binary image I_T=F_U(T) by elimination. For
  a in its annihilator the sign (-1)^<a,F_b0(T)> is an exact
  response for every retained b. For soft decoding use
  A(T,z)=|I_T|^(-1/2) on F_b0(T)+I_T, zero elsewhere.
  This costs B=1 and gives mean E_T |I_T|^(-1/2) for each
  retained exact b. These scores are computed from the table
  and the linear systems, without a proposed hidden character.
  When Section 3 returns a full verified word just use that
  word, with unit correlation at every argument.

## 5. Checks and limit

For a single gate all incoming readings are constants and
the full table fixes the two bits by the unit inputs on
the control wires, regardless of the starting anchor. With
two consecutive copies the two sweeps meet after one each:
they fix only the XORs, as they must. At rank two in (G4),
the example J=AB shows why requiring **zero** does not
permit fixing both bits. At rank four, J=AB+CD on four
independent forms, an isotropic direction space can have
dimension two, e.g. A=C, B=D. Fixing all four directions
can really cost four branch bits for only two units of
codimension. No simple-root, rank-generic or independence
argument is used.

For D the full domain take the first solution by public
ordering, verify the entire action, and translate by x before
and P(x) after. If always successful this gives identical
answers for equivalent inputs, including unequal source
lengths, with both descriptions given and polynomially many
fresh calls. Use Q209's maximum with floor(sqrt(N)) and
3m+2n+h+6, its 2,5 padding and finite conventions. Outside
success use the padded original for correctness on every
tape, with no claimed comparison there.

**First gap.** I cannot show that a surviving spelling for
every promised P admits total O(n) split cost, even after
the joint span calculation. A long portion in which both
ends produce independent new quadratic terms may exhaust
the budget. Nor do I have the required soft score from
the unbranched affine projection alone. Equation (G2) is
a cancellation to remove, not a statement that taking a
section supplies the missing response. No unrestricted B.
