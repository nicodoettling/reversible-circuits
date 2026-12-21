# Checkpoint: coefficient refresh and the joint middle law

Role 2, 21 December, [B](../plan.md), [omission](omission.md).
A new projection step replaces the serial early interval.
Use a fresh binary matrix V of r by g, g much less than T.
Mask every coefficient independently in col V. At an address
with original r by T error matrix E the masked matrix is
E+V C, where C is g by T. The same coefficient masks are used
across the entire address domain. Solve for a single odd
column certificate in the right kernel, then *reissue* all row
actions from the resulting certificates by linear equations.
Do not reveal the original masked coefficients. The read is
exact whenever the systems succeed.

In a fully populated comparison let D be the common coefficient
difference and d_m its evaluated row. An ordinary LPN change
between two **noisy** translated laws costs two ordinary terms:
on each side add the same type of Bernoulli selector e times D
before the masks. The unknown secret is absorbed independently
in each coefficient mask. This addition has rank at most one
per address. A sparse selector is needed only in the proof.
With high probability the right kernels on both noisy sides
are literally the intersection of the two unmasked solvability
conditions and the masks' conditions. The rank calculation will
also give a version without a selector comparison.

This does not yield either of the transitions from one-sided
issuance to the intersection. In particular Real and Sim must
not be asked to generate e D. Aim: isolate the remaining choice
as sharply as possible and check different row patterns.
No new assumption or claim of unrestricted B.
