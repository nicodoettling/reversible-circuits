# Forgetting choices during exact synthesis

21 December 2026 on 146675c with direct drafts.
[Q212](../coupled-blocks.md), [assignment sets](assignment-sets.md),
[Q211](../binary-transport.md). **Unconditional algorithms,
open general resource bound.** Same positive synthesis task,
schedule, variables, verification and physical limits as
Sections 1 and 5 of the assignment-sets note.

Here is a different way to use the coupled subgroup without
ever tabulating all the prefix actions at a physical cut.
It can also work without forming the assignment diagrams.
The key is to forget decisions as soon as the remaining
endpoint requirements cannot see them. The forgotten values
are recovered at the end, not assumed to be arbitrary then.

## 1. Two sides of each constraint

Write the requirements as sets E_1,...,E_t in L. Ordinarily
E_j is T(l)x_j=P(x_j), or use any partition of all the
points into batches and require every row of a batch.
Membership on a *given* l is by computing the actual action.
For each j use two public subgroups of L satisfying

    A_j E_j = E_j,         E_j B_j = E_j.

They need not be maximal or normal. Section 3 computes
them without knowing any solution. Set

    U_j = intersection_{i<=j} A_i,
    K_j = intersection_{i>j}  B_i,                           (R1)

with empty intersection L. Thus U decreases, K increases.
Keep Y_0=L, then update

    Y_j = (Y_(j-1) intersect E_j) K_j
        = (intersection_{i<=j} E_i) K_j.                    (R2)

The second equality follows because K_(j-1) is contained in
B_j and K_j. Hence the final state is L or empty according
as there is a solution or not. Every Y_j is a union of
double cosets U_j a K_j; both actions are needed in general.

For literal extraction choose any element of a nonempty
Y_t. Given an element l in Y_j choose a predecessor
in Y_(j-1) intersect E_j intersect l K_j. Repeat to j=1,
carrying the predecessor in place of l. Each replacement
preserves **every** already restored later requirement by
the definition of K_j. The final l realizes the whole table.
The following two implementations supply the predecessors.

### Diagram implementation

Choose the index-two chain in [Section 2](assignment-sets.md)
to include every K_j, in decreasing order. Right saturation
of a diagram by K_j is then just truncation at that level:
every nonempty prefix p there is replaced by the full
**left coset** p K_j. Redirect nonempty suffixes to the
universal node at that depth and reduce again. This would
not implement saturation on the other side. Save the
pre-truncation diagram. To enter l K_j follow the unique
occupied coset at each preceding binary level containing
l, pulling l back by the inverse edge labels. At the K_j
level take any continuation in the saved diagram.
This keeps the two charges of Section 3 of assignment
sets, but applies them only to the constraints still live.

To refine H>=B inside a finite 2-group into index-two
steps, a proper subgroup B is contained in an index-two
subgroup of H. Indeed take a central order-two element z.
If <z>B=H, B itself has index two; otherwise apply
induction in H/<z> to the proper image of B. To find the
step, lift the generators of H with the independent markers
of Q212 Section 3. Intersect the lift with the product of
B and unrestricted markers. Its tag projection is the
subspace of all tags of B. By existence of the binary
quotient a nonzero linear functional kills that subspace.
Conversely any such nonzero functional kills the tag kernel
and descends to a nonzero homomorphism on H. Intersect with
its tag kernel hyperplane and project to get the required
subgroup. Repeat; there are at most log2 |L| steps overall.

## 2. A direct solver without diagrams

Start with the single double coset for Y_0. At update j
refine the left subgroup from U_(j-1) to U_j by the chain
above while leaving K_(j-1) fixed. At an index-two step
H -> H' with t0 in H outside H', the state H a K splits
into at most two states

    H' a K,      H' t0 a K.

An outside representative t0 is available among generators.
Two double cosets H' a K and H' b K are identical iff
H' intersects b K a^(-1), tested as in (S5). Thus count
only distinct states. After refinement, for each state
U_j a K_(j-1) evaluate **just T(a)** on the current rows:
the test is constant on this entire double coset. Delete
failures, then replace K_(j-1) by K_j, identifying equal
states again. Save one pre-enlargement a per retained
state. These operations are exactly (R2).

For backward recovery from l in U_j a K_j solve for
u in U_j intersect l K_j a^(-1) by the same coset
operation. Then u a belongs to the saved predecessor
and to l K_j. It would be incorrect simply to substitute
a, since its **left** factor could change later tests.

The maximum number charged at a round is

    # { U_j a K_(j-1) : a in Y_(j-1) }.                     (R3)

Intermediate refinements cannot exceed this count because
the partitions refine monotonically. In particular there
is no enumeration of the index of the left restriction or
of all products in a double coset. Using a fixed polynomial
cap on (R3), each step needs polynomial work in the cap,
m,N,t. This procedure does not even need a diagram for
E_j. It is complete without the cap. Empty or infeasible
cosets reject; overflow alone cannot certify infeasibility.

## 3. Compute actual movement groups using the coupled blocks

Here are three ways to get the subgroups for (R1).

**Reachable points.** For block i let H_i' be the projection
of L onto that block, from projecting the generators. For
each required x,y use the layered graph of orbits
z -> r_i H_i' z. Keep positions on paths from x to y and
take their unions at each cut over the batch. The graphs
forget coupling, so include all positions on an actual
solution of the batch. For B_j use the subgroup of L
fixing in each copy i the entry positions of block i.
For A_j fix the exit positions pulled back by r_i^(-1)
instead. These are simultaneous pointwise stabilizers
by naming the indicated points in the color test. A
right or left multiplier, respectively, preserves each
individual trajectory of a hit. Inverses give equality
of the event sets. This computation alone suffices for
the application below.

**Changes that cancel between blocks.** The following
construction need not fix individual interior trajectories.
For A_j seek u in L with relabelings D_0,...,D_m obeying

    r_i u_i l_i D_(i-1) = D_i r_i l_i
                       for every l_i in H_i'.                (R4)

Fix the batch input points under D_0 and its output points
under D_m. Then T(u l) D_0 = D_m T(l), so u preserves
the event. The local rule is equivalent to

    D_(i-1) centralizes H_i',
    D_i = r_i u_i D_(i-1) r_i^(-1).                         (R5)

Choose a public 2-group G_0 for D_0, even trivial. Compute
forward C_(i-1)=centralizer of H_i' inside G_(i-1),
and G_i=r_i (H_i' C_(i-1)) r_i^(-1). Each is a 2-group:
the factors commute elementwise. Obtain the centralizer
by preserving the graphs of the generators of H_i'
under simultaneous point relabeling on the square.
Use individual graph stabilizers in succession.

In the product of L with all the D groups (restrict the
indicated D's to the centralizers), impose all equalities
(R5) simultaneously. The right side in each equality is
a homomorphic image because the two sources commute.
To impose equality of two permutation-valued homomorphisms,
append their actions on two new copies to the generators,
keeping the original faithful action as well. Preserve
the diagonal between those copies in the ordered-pair
action and project back. This gives exactly the equalizer
subgroup. Do this for each equation, with the pointwise
boundary conditions, then project to L. This finds every
u admitting (R4) with D_0 in the chosen G_0, including
the original correlations in u. There is no enumeration
of D paths.

For B_j instead ask for

    r_i l_i u_i^(-1) D_(i-1) = D_i r_i l_i.

This says r_i^(-1) D_i r_i centralizes H_i' and

    D_(i-1) = u_i (r_i^(-1) D_i r_i).

Start at a chosen G_m and generate the groups backwards,
using the same commuting-product and equalizer operations.
The inverse in the multiplier was chosen so that this last
formula is a homomorphism in the indicated variables.
The projected subgroup also works without inversion.
Both methods allow taking the subgroup generated by all
their certified answers on the same side.

**Exact periods when diagrams fit.** For a represented
event the self-translation group is precisely its full
left period group, conjugating by its external shift.
For right periods construct the same event on the variable
l^(-1): the local test l_i x=r_i^(-1)y is equivalently
l_i^(-1) r_i^(-1)y=x, again a single point constraint.
Use (S2) in the same physical order on those sets.
The left periods of this inverse-variable set give the
right periods of the original set. Either computation is
optional and still subject to its own caps.

## 4. Example and scope

In (S6)-(S7) of [assignment sets](assignment-sets.md),
use one batch per address i, in cyclic order starting
at 0. No block changes the address. Both reachable-point
groups contain all translations of variables except
a_i,a_(i+1),z_i. After imposing earlier tests, the only
variables shared by the past **including** test i and the
future **including** test i are among

    a_0, a_i, a_(i+1), z_i.

All the other independent coordinate translations belong
to at least one of U_j and K_(j-1). The group here is
abelian, so the double cosets in (R3) number at most 16,
including the two ends of the order. The direct solver
therefore needs neither a physical interface enumeration
nor a branching guess of the nonlinear row responses.

For general L the subgroup on one side can interact with
the other noncommutatively. The double-coset procedure
above does not replace them by their generated join.
I cannot bound (R3) on the unrestricted schedules: the
reachable sets can fill whole copies and the compensating
equations can leave few usable translations. The advantage
is that an actual word is reconstructed from tests on
whole representatives, with two tractable sources of
group motion even without assignment diagrams. The
same checks, direct Q212 length and fallback as in
assignment sets apply. No general comparison claim.
