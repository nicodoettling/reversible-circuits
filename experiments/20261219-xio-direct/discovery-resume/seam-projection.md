# Frame closure with no persistent joint productions

21 December 2026 on 146675c with direct drafts.
[Checkpoint](seam-projection-checkpoint.md), [Q222](../product-closure.md),
[Q223](../frame-closure.md), [review](q222-q223-audit.md).
**New deterministic variant: polynomial cost in the number of
single-action orbits in the relaxed closure. No bound on that
number on all inputs.** Positive n-wire NOT/CNOT/Toffoli,
distinct wires, unordered controls, rightmost acts first,
N=2^n. Use the actual supplied spelling at initialization.
No new premise, no table-only search for the input word.

## 1. Change the language, not the meaning of multiplication

Use the Q222 stacks and Q223 frame conventions with trivial
groups on the two ends of the line. There is a group at each
cut, not one group per letter. At a node retain only a set
of orbits of its physical action under the two exterior cut
groups. Start with one such orbit at each node, from the
given line. Leaves are orbits of allowed base letters.
At each internal node allow **every** tuple of present child
actions whose product belongs to a present parent orbit.
At the root require the actual given product. No tuple is
itself a permanent record.

This is not a claim that the three child orbits determine
the parent action, or that a tuple absent in Q223 must be
derivable there. It is an additional recombination rule.
The language still contains its seed and every parse is
physically correct, since exact multiplication is tested
at every node. In particular no approximate alignment
or independent change of frame across an equality is used.

Use the mirror and row commands of Q223 Section 3, with
independent center-pair tests and physical equality at the
root. In each pass add the single-action orbits occurring
in accepted images of any current parse. This operation is
monotone in all the sets. Thus at termination any path of
these commands from the input gives a represented word.
In particular Q222's two-way comparison path, in identity
frames, still gives equality of the final tables for every
pair of equivalent wrapped starts. It is not necessary for
all recombinations to be connected by commands.

## 2. A local solver for the missing orientation data

At a ternary node put the four consecutive cut groups in
displayed order L,H,J,R. For a row command normalize the old
and new child pairs to

    (p,p),  (q,q'),  (t,t).

Here p,t can be chosen to be actual base letters I or the
fixed optional involution at that level. They are physical
representatives of the outer leaf orbits, not arbitrary
large permutations that happen to be canonical. The middle
pair is any one representative of its temporary key.
For unedited selection take q'=q. For a specified parent
pair P,P' we must solve

    P  = l p h q  j^(-1) t r^(-1),
    P' = l p h q' j^(-1) t r^(-1),                           (S1)

with l in L, h in H, j in J, r in R. Indeed independently
orienting the children gives two frame factors at each
interior boundary. Their relative product is the single
h or j in (S1), the same in both copies. Conversely put
all these relative factors on the middle child and the
exterior changes on the leaves. This constructs exact
child pairs; orbit membership alone without (S1) would
not suffice.

Here is a sufficient **local** frame condition for solving
(S1). As in Q223 use elementary abelian cut groups. For
each possible outer letter choose public subgroups L0,R0
of polynomial index, with effective generators and coset
lists, such that

    p^(-1) L0 p centralizes H,    t R0 t^(-1) centralizes J.   (S2)

This need not hold for the full exterior groups. Enumerate
l=l1 l0 and r=r1 r0 by the two coset representatives.
For s=0,1 with P_s=P,P' and q_s=q,q' the equations become

    (l1 p)^(-1) P_s r1 t^(-1) = U q_s V^(-1),
    U=(p^(-1) l0 p) h,      V=(t r0 t^(-1)) j.               (S3)

Each combined list generates an elementary abelian group
by (S2). Apply the Q223 Section 2 routine to the two
parallel edges q,q', using the identical two variables on
both. Keep the masks in the concatenated generator lists,
not just the resulting permutations. Dependencies are allowed,
so a hit supplies all four factors. This solves (S1) exactly
and constructs witnesses in polynomial time. If P,P' are
specified only up to orbit, solve at one fixed representative:
any physical realization can be transported there on the
exterior cuts. No compatibility decisions remain for ancestors.

At the binary root with trivial ends, for children (p,p')
and (q,q') the shared relative frame must be h=p^(-1) P q^(-1).
Test membership at that cut and p' h q'=P'. The same test
works for the unedited root. This is simpler than the
internal computation; by itself it is not the main saving.

**Concrete unrestricted choice of cuts.** Fix disjoint high
or low wire sets X,Y. At every internal cut allow any public,
possibly different, binary subspace of

    (x,y) -> (x,y+A x),    x on X, y on Y.

There are at most n^2 binary coordinates in each cut and
each element costs <=n^2 positive CNOTs. To get L0 require
the matrix to have zero columns on X wires of p and zero
rows on Y wires of p. It then acts away from p and commutes
with it. At most 3n linear conditions suffice, so index
<=N^3. Use the same rule for t. Nullspace computation and
enumeration of a complement in the given subspace give the
lists. Both residual groups commute with all the neighboring
shears. This works for **every** positive gate template,
with no bound on the number, order or crossing pattern of
gates. It proves polynomial cost per query, not that only
polynomially many queries are needed. The large markers
are center leaves, never outer leaves of a ternary node.

## 3. Complete passes and orientation of the output

For each fixed command use temporary keys of old/new physical
action pairs up to a common exterior change as in Q223.
For an unchanged subtree use only diagonal pairs. For a
row command at a changed center use its prescribed pair
orbit when the old orbit is present. At a ternary node
enumerate child keys, one present old parent orbit, and a
candidate parent pair with old component the chosen old
representative P. It suffices to try P'=P D for a double
swap D on the changed chain, and P'=P elsewhere: only
one center has changed in the subtree and its relative
permutation is conjugated, never enlarged. For each
candidate use (S1). Store successful links between a
parent key and the tuple of child keys, not all possible
oriented productions. At the root use the binary test.

At the special mirror node test the old child actions and
their product for the prescribed old tuple (I,I,I) or
(g,I,g), by single-orbit membership at each position.
This tests its whole simultaneous orbit since all four
cut groups are allowed. Copy the middle witness unchanged;
take the specified new outer leaves. The product at this
node and above does not change. Elsewhere use the same
join as for diagonal actions; the affected node still
requires an available witness for the edit. The root
guard applies as usual.

Inductively each available key supports every one of its
actual pairs: orient the linked child keys as in (S1)
and extend the exterior changes by identity at inner
cuts. The induction begins with the supported leaf
orbits. On descent start from equality at the root and
mark every successful link at a marked key. One can
replace a subtree's old/new witnesses together using the
required exact pair, and all ancestor decisions persist.
At the special mirror node there is no need to change
the copied middle. Thus add exactly the projections of
accepted images, with tables frozen during each command.
All added orbits are supported. This establishes the
monotone procedure of Section 1 without implicitly using
joint Q223 records.

For selection recurse on a required **physical** action,
beginning with the root. Take the first tuple of child
orbits admitting (S1) with identical old and new copies,
or the binary test at the root. Fix all orders, the coset
representatives and the remaining masks by public rules.
Recurse on the resulting actual child products. For a leaf
orient the first supporting base letter as in Q223. Thus
the final tables alone determine a common printed word.

If K is the largest number of *single-action orbits* per
node of this relaxed closure, at most O(m K) permanent
records are added. There are O(K(1+N^4)) temporary pair
keys per node per command and only a bounded power of
this many links at each join. The number of commands is
polynomial. All joins, scans, orientation and membership
tests cost poly(N,m,K) for the stated shears, with no
product of the N^6 coset costs over levels. Abort at a
public polynomial cap, returning the original correct
line if exceeded. This is not a comparison of fallbacks.
With m=2^o(n) the label cost m poly(n) fits Q217's Q134
probe interface. The full assembly implication is the
same conditional one as Q222 Section 4.

## 4. A strict local compression

There can actually be many joint tuples in one such join,
not just many representations of an identical physical tuple.
Use two independent equal-dimensional coordinate spaces A,B
of shears on disjoint banks, identified by a linear isomorphism
f:A->B, dimension d=Theta(n^2). At one ternary node set

    L=A, H={a+f(a):a in A}, J=0, R=B.

Use additive notation for the common bank. Consider the
physical triples (0,h,0) for h in H. Every child has just
one orbit across the family. Every parent h belongs to the
orbit of zero since H is contained in A+B. But to take one
such triple to another in the **joint** tuple action, the
first leaf forces the L and H changes equal, hence both
zero, and the third forces the R change zero as well.
There are 2^d distinct joint records. The projected join
handles all of these using the same four action keys.
This example measures local incidence, not the number of
records that Q223 will add from any particular seed.

**First gap.** The added recombinations can admit edits
that Q223 would not admit. K here is not bounded above
by the action count of the unrelaxed saturation. I have
not proved polynomial K for all supplied words under any
choice of such groups. The benefit is removing a separate
joint-incidence width cost and admitting different large
frame subspaces at neighboring cuts, while preserving the
two-way path and deterministic orientation. It does not
give unrestricted B.
