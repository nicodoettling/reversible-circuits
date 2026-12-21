# Affine widening only on overloaded production families

21 December 2026 on 146675c with direct drafts.
[Projected joins, including (S1)-(S3)](seam-projection.md),
[checkpoint](seam-projection-checkpoint.md), [Q223](../frame-closure.md).
**Proved refinement.** Same positive gate and rightmost-first
conventions and same local cut condition (S2). For simplicity
choose independent bases at the cuts (the explicit shear-bank
implementation has them). In this note keep *some* incidence
information. The algorithm agrees with Q223 while its production
tables fit a prescribed bound, and can continue through families
of exponentially many different joint orbits. No unconditional
width bound for B.

## 1. Coordinates for an actual joint production

Make a bucket at a ternary node for each tuple of the parent
and three child **single-action orbits**. Choose fixed public
outer base letters p,t and a middle orbit representative q.
If multiple base letters are in one orbit, choose one for
that orbit, independent of the edit or history. Let L,H,J,R
denote the cut groups as in (S1).

Every joint production orbit in this bucket has a representative

    (p, h q j^(-1), t),                 (h,j) in H x J.         (H1)

Indeed orient the outer leaves to p,t by their disjoint pairs
of cuts and transport the middle to or from q. The product
must still be in the given parent orbit. Coordinates for
any physical production follow by these same polynomial
transporters. Write the binary masks additively. The quotient
that removes *only* repetition of the same joint orbit is

    V=(H x J)/D,
    D=((H intersect p^(-1)Lp) x (J intersect t R t^(-1)))
        + Stab_(H x J)(q).                                    (H2)

To keep p fixed at the first leaf, an interior change a in H
must have p a p^(-1) in L. At the last leaf a change b in J
must have t^(-1) b t in R. These changes translate (h,j)
by (a,b); changes giving the very same middle action are
exactly the stabilizer translations since H,J are abelian.
Conversely each of these translations preserves the joint
orbit. All subspaces are computed by Q223 Section 2, using
the stabilizers of the outer edges projected to their inner
variables and the middle stabilizer. Take a fixed quotient
basis by elimination.

The **valid** subset E of V consists of classes where the
product in (H1) belongs to the parent orbit. This is invariant
under D but need not be all V. It has a polynomial-size
description as a union of affine images: solve (S3) with
the same old/new data, holding the parent representative
fixed, and project the solutions onto the class of (h,j).
The returned transporter includes a basis of the whole
solution coset for each pair of representatives l1,r1.
These linear images require no enumeration of their points.

## 2. A monotone policy

Fix a public integer C>=1, polynomial in N. On a bucket
subset S of valid classes take the closure

    cl(S)=S                         if |S|<=C,
          E intersect aff(S)        otherwise.                 (H3)

Here aff is binary affine span. This is increasing, extensive
and idempotent: in the large case its output still has more
than C points and has the same affine span. In particular

    cl(cl(S) union T) = cl(S union T).

Store either a short explicit set or the affine hull together
with the implicit validity test. Use (H3) on initial records
and after every command, in place of simply taking unions.
At the binary root **retain** the pairs of child action
orbits actually admitted. With fixed physical root P and
trivial ends each pair supports at most one joint orbit:
if the left actions differ by a right frame, the right
actions must differ by the matching inverse change since
both products equal P. Leaves are as in Q223.

The new records cannot lose support: all the children of
an occupied bucket are already supported in every physical
orientation, and E retains exact parent products. Taking
the hull of separate child choices in place of (H2) or
omitting E would not be justified by this argument.

## 3. Use inside the two passes

Use the temporary pair keys and joins of the projected
algorithm. For a row command let the actual middle pair
representative in (S1) be q_old,q_new. Write

    q_old = a_o q_o b_o^(-1),    q_new = a_n q_n b_n^(-1)

using fixed representatives q_o,q_n of the two individual
middle orbits. In a solution of (S1) the old and new **joint
classes** are the quotient images of

    (h+a_o, j+b_o),           (h+a_n, j+b_n).                 (H4)

The old and new outer leaves are the same physical pair.
Exterior changes l,r vanish upon normalizing the two leaves
back to p,t. Thus (H4) are affine functions of the unknowns,
not two independent choices of gauges. Different choices
of transporters give the same quotient classes by (H2).

Intersect each affine solution set of (S3) with the old
record condition in (H4): use at most C equalities tried
separately, or a single affine subspace membership. Old
validity is already imposed by the parent equation. A
nonempty solution gives a link as before. If marked in
the downward pass, project **all** its solutions by the
second map of (H4) into the new bucket. Every projected
point is valid by the second physical product equation.
Apply (H3) to the union. To do so for an affine image of
size <=C, enumerate it. For a larger one, the result must
be in hull mode and the affine basis suffices. No union
cardinality oracle is needed; accumulate small images in
a set until it exceeds C. In hull mode even repeated
overlaps cause no extra charge.

At the special mirror node test the old class of the
specified joint triple directly via (H1)-(H2) and insert
the specified new class, copying the middle subtree.
At the root check the old linked pair and add the new one.
The identical-copy passes elsewhere use (H4) with equal
data. When selecting a physical representative from the
final tables use the same test for old membership during
the diagonal join, and select witnesses by public fixed
ties, e.g. the least vector of the affine solutions in
fixed coordinates. No original orientation is needed.

The inductive substitution argument of Q223 still holds:
an accepted link uses actual old records and actual old/new
action pairs; a marked key permits every such witness
after a simultaneous exterior orientation. Projecting
a solution into the new bucket records a joint orbit,
which is unchanged by that exterior orientation. The
only added recombinations beyond Q223 are (H3), not a
relaxation inside an edit test.

## 4. Bounds and implications

For b-bit coordinates on a bucket the number of strict
increases is <=C+b+2: after switching, the affine dimension
must increase at each further strict change. With at most
K single-action orbits per node in this version, there
are O(m K^4) buckets, O(K^2) root pairs, and the same
polynomial temporary pair counts as in the projected
algorithm. The work is polynomial in N,m,K,C and the
generator-list sizes under (S2), with no factor exponential
in b. The only cap needed for growth is on K. Printing
and all-tape correctness are as in the projected note.

The combined command-and-hull closure is monotone. Hence
the two-way path proof again gives a common final grammar
and deterministic word. More precisely in the universe
of expanded joint records:

    Q223 closure <= (H3) closure <= fully projected closure.

The first inclusion follows by extensivity. The second
follows because every hull addition is already allowed
whenever the single parent and child orbits are allowed
in the projected language. The root restriction is only
stronger. If Q223 would have at most C production orbits
per node, no first switch to a hull can occur: its old
grammar up to that point is within Q223's final grammar.
Thus this algorithm retains that guarantee and also
admits large incidence sets without immediately giving up
the restrictions of the smaller buckets.

**Remaining question.** A public polynomial bound on the
number of different single-action orbits reached, or a
negligible overflow estimate for the actual probe laws,
would still be required. The potentially exponential
number of seam choices *within* one bucket is no longer
such an obligation. No uniform bound on the different
action buckets, and no unrestricted comparison B, follows
from the affine dimension bound alone.
