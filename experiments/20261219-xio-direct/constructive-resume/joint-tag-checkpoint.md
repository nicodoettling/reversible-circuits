# A joint tag comparison with paid extra columns

21 December, Role 2 at 146675c. [December B](../plan.md).
Unrestricted source length and the whole response remain the goal;
**not a solution**. See [audit](return-path-audit.md) for Q140.
This is a different approach from first-return transport.

Start with [the second publisher](error-attachment.md) (EA),
k=1. The earlier unresolved (7) is **not** used as a premise.
Instead add M actual columns to the row tags and M rows to F,
the latter a public identity. Denote the former by C2, set

    C2 = V Theta2 + E2,   K = P V0^tr - theta F - Theta2 + N0

for independent uniform Theta2 and J0-box E2. Subtract C2[i,m]
additionally from the old read. Now to program C1 only, use
ordinary LWE with binary-expanded matrix V, as in EA Section 6.
Use the same supplied scalar response y both in C1 and as
-y F in C2, on top of a fresh independent pair of masks.
The unknown additions to theta,Theta2 cancel identically in K.
At genuine responses the error times F fits E2; shifting y by
D unit_a also charges at most D H per address to E2 since DQ=T.
Keep independent B-box tag noise in C1 by flooding a smaller
challenge error. At uniform responses translation changes no law.
The EA Section 4 proof continues to apply to the programmed pair,
with K = S V0^tr - theta Z - Theta2 + N0.

This buys a whole comparison and exact reads, at first with
r M extra field elements: the direct lookup exhausts the desired
saving. Work on factoring this cost must include the actual
printed C2; the identity is cheap but its random coefficients
are not. I will give the proof and size calculation separately.
