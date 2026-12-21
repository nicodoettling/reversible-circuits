# Q227: independent forward audit

21 December 2026 on 146675c with direct drafts.
[Q227](../strip-pivots.md), [Q224 review](q224-audit.md),
[one strip](one-strip.md). **No blocking error found.**
The table and label calculations concern only the stated
auxiliary laws on supplied trials. This is a proof review,
not an experiment or an assessment of any premise.

## 1. Coordinates and middle

Write V_s=B_s[:,J] and W_s=A_s[I,:], using the supplied
active lanes. The affine map on the initial fair q by q
table H has V_s G W_s=I, by cancellation of the two
V_s H W_s terms, and is the identity on that affine fiber.
Consequently its linear part maps onto the associated
kernel and each solution has equally many preimages. Only
the individual ranks are needed for that draw. In the
comparison only, complete the rows and columns as in Q227.
The map G -> V G W is bijective, and the prescribed
d_s by d_s diagonal blocks are disjoint, including the
empty-block case. No simultaneous inverse needs to be
available to a real issuer.

The free cross blocks at the middle are correct. Indeed,
at the actual lift of c_s, the two selected strips are
L_s=A_s V_s and R_s=W_s B_s. The only required equality is

    L_s G R_s=A_s (V_s G W_s) B_s=F_s.

The two middle evaluations use either s=0 or s=1 on
**both** sides, never a left strip from one and right
strip from the other. The stronger Q224 (224.4) is not
needed. This is an assertion for the two specified lifts,
not all coefficients in an unlifted interpolation.

For an opposite-block matrix unit E_ij the change is
V^(-1) E_ij W^(-1), up to a binary scalar. V_s V^(-1)
selects block rows s, and W^(-1) W_s selects block columns
s. Hence **both** V_s Delta=0 and Delta W_s=0. The
change has rank at most one (zero if already set). The
same two equations hold for the sum of any number of
these changes on the tile, not merely for single steps.
Every fresh reversal gives the desired fair entries,
independently of the untouched coordinates. Any dependence
of a choice of basis on the two tapes disappears from
the endpoint marginal by bijectivity and block uniformity.

## 2. Auxiliary law and quantifiers

Multiplying the independent tile counts gives the stated
exponents a-b_s and a-b_0-b_1. The overlap of the two
uniform table laws is intersection size divided by the
larger set size, hence 2^(-max(b_0,b_1)). At label s the
other constraints hold with probability 2^(-b_(1-s)),
followed by a fair choice between labels. The difference
of label probabilities therefore contracts exactly by
1-alpha_0-alpha_1, which lies in [0,1]. A final fresh
conditional table preserves this TV for the pair including
the label, not necessarily for the table by itself. At
t=0 the label distance is one, also when the multiplier
is zero. For one strip the complementary width is Wsize-q,
so stacking V acts independently on that many columns
with the stated b_s.

For each fixed whole-output Boolean test, let d_j be the
integrated difference between forcing the bit to zero and
to one at the indicated insertion point. The fair-to-target
gap is |d_j|/2 when the target is fixed, as it is for a
specified within-block index. If a slot is padded, assign
zero difference there; if target bits were mixed in one
step one would instead integrate the signed difference
or split by the target. Integrate over the joint trial law,
the other already set or fresh bits with their prescribed
law, and the same surrounding context, allowing fresh
publisher randomness. A bound on the integral of the
absolute conditional gap is also sufficient. Neither
pointwise comparison for every coin realization nor a
bound at a fresh *uninterrupted* draw is what the telescope
requires.

There are at most 2 m d^2 slots over the two ends. Their
total at 2/(512 C m d^2) per zero/one comparison is at
most 2/(512 C) after the half factor. Adding 1/(512 C)
for the middle gives 3/(512 C)<1/(128 C). One can set
the two comparison experiments equal on simultaneous rank
failure and charge its original probability once in the
endpoint gap. Utility and the external Q159 restoration
and fallback remain separate obligations. In particular
the proof is about **one** publisher, including every
visible bit of it, and does not authorize either endpoint
to use the opposite tape. A simplification using both
annihilators is in [the paired strip note](paired-strips.md).
