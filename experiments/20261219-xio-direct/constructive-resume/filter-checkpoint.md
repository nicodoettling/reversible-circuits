# Q187 checkpoint: use the sign score to reweight a positive path law

Role 2 on 146675c with direct drafts. [Q187](../word-filter.md),
[Q186 audit](word-audit.md), [contract](../plan.md).
The scalar summation, conditional ratio exit and damping inequality
in Q187 Sections 1-3 check out. In particular use the tail estimate
for the grid only through J and charge exceeding J separately.
The probability bound 2^(-6T) is before the union over words,
and log2(6)+16+1/2<20. The 64T/d count is valid starting
at d=16. These facts do not on their own protect any spelling.

I am using a different state variable: a probability law D(w)
represented *directly* by rational matrix products. The exact
score posterior on a miss is q(w)=D(w) S(w)^2/E_D S^2.
At an exact path this buys >2d-4 bits of log likelihood;
only a fraction of these bits must survive in a compressed
positive law. A mixture with D now needs no random smoothing.
Full endpoints of every genuine path are known, permitting
extra conditional laws obtained by exact forward-label tests.
No preferred spelling is used. See [the note](word-posterior.md)
for the construction and limits.
