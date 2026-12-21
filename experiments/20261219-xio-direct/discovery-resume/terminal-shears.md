# Four fair rectangles suffice for terminal unification

21 December 2026 on 146675c with direct drafts.
[Frame proof](terminal-frame.md), [Q238](../shared-dictionary-cycle.md).
**Unconditional forward lemma.** This replaces only the GL
step (F3)-(F4). The same one-group comparison for (F1) is
an open obligation, not a premise. No proposal to determine
any private data from an answer. Use the same binary field,
sizes, all-tape B contract and outside context as the frame
proof.

## 1. Bounded actual algorithm

Write u=M/W, w=d+2k_b, a=2u+w; Q238 uses w=u. Only w>=3l
and u>=l are needed for the rank estimates. Regard the three
components of a vector as having lengths u,u,w. Draw two
independent fair w by u matrices R,S and two independent
fair u by w matrices U,V. Use the same four draws across
all I rows at this vertex and independent draws between
vertices. Define O on any vector by the two operations

    z <- z + R x + S y,
    (x,y) <- (x + U z, y + V z).                             (R1)

The second line uses the **updated** z. Both lines are
involutions, hence O is invertible on every tape. There
are exactly 4uw private random bits and no rejection step.
Use D O^(-1) as J, retain the original embeddings on the
input to O as in (F3), and on a missing row use zero
vectors instead. No mask bits are needed by the reader.
This is not a claim that O is uniform on GL.

## 2. Coupled comparison context

Order columns in the designated group first by component
and then by slot. Its input embeddings are block diagonal
with independent fair diagonal blocks P,Q,H of sizes
u by l, u by l and w by l respectively. In H concatenate
the affine and edge rows vertically. Call the three
output **block rows** X,Y,Z (not requested answers).
Each has 3l columns. Exactly

    Z = [ R P | S Q | H ],
    X = [ P | 0 | 0 ] + U Z,
    Y = [ 0 | Q | 0 ] + V Z.                                 (R2)

At fixed full-column-rank P,Q, the first two blocks of Z
are independent uniform by row surjectivity; H is already
uniform. Thus Z is iid independent of P,Q on this event.
At full column rank Z the same argument gives independent
iid X and Y, independently of P,Q,Z. As in (F3), the
independent iid original D implies J is iid independently
of all the variables used in (R2). There is no condition
on the rank of the full I-row coefficient list.

Here is an exact dyadic postprocessor with an abort outcome.
On the one-group iid comparison tape read its triples in
this same order to obtain X,Y,Z. Draw P,Q independently by
fair bits. Abort to a fixed test outcome if either has
rank <l or Z has rank <3l. Otherwise use H equal to the
third block of Z. For any full-column matrix B and prescribed
right side C, the following map of a fresh fair matrix F
of the required shape is uniform over matrices with T B=C:

    T = F + (C + F B) B_left,               B_left B = Id.    (R3)

Use the first independent rows for the left inverse. The
map is affine onto that fiber since it fixes every solution.
Apply it independently to the following four equations:

    R P=Z_first,     S Q=Z_second,
    U Z=X+[ P | 0 | 0 ],     V Z=Y+[ 0 | Q | 0 ].

The first pair is conditioned only on P,Q,Z and the second
pair only on P,Q,Z,X,Y. The four constraints therefore give
exactly the conditional product law in (R2). Set D=J O and
use the ordered noise tapes supplied in the comparison.
Continue with all original incident aliases and every other
group generated as in Section 3 of the frame proof. These
are operations on known joint **proof inputs**, not steps
of the actual Delete algorithm.

In fact the good subprobability measures agree *before*
renormalization. In the actual draw the probability of
good is

    Pr[rank P=l] Pr[rank Q=l] Pr[rank fair(w,3l)=3l],

exactly the nonabort probability in the postprocessor.
The true bad mass is at most

    d_shear = 2*2^(l-u) + 2^(3l-w).

Since the postprocessor can give the same fixed outcome
on abort on both sides, a Boolean gap beta for the iid
one-group task gives at most beta+d_shear for the actual
comparison before the separate caps and fallback. Indeed
the signed contribution of the two bad parts is bounded
in absolute value by their **common mass**. The analogous
honest overflow bound is p+d_shear. A test on C0 in (F3)
receives all true triples as required; omitting the target
triple from the *test* as well as the algorithm would not
permit this completion. With Q238 dimensions d_shear is
negligible in N. All the remaining logic and literal prices
in the frame proof are unchanged. This gives fixed finite
algorithms even on the failed-rank cases.
