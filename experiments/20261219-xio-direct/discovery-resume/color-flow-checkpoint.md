# Uniform color rounding checkpoint

21 December 2026 on 146675c with the direct drafts.
[Q186](../uniform-word.md), [December B](../plan.md).
**Unconditional identity, no unrestricted score proof yet.**

Use the normalized inner product over the N physical
addresses. In a layered graph of word fragments retain a
mode probability w and a vector of conditional mean colors
c at each mode. An edge e carries probability w_e and
conditional color a_e before its letter. The averages
at a vertex agree from both sides, transporting incoming
colors by their letter permutations. The endpoint vectors
are the known target sign f and the last literal. Every
genuine word supplies such a flow. There is no distribution
on the addresses to fit alongside the color: uniform is
preserved even conditionally on a chosen word.

Sample outgoing edges by w_e/w independently of the address.
If b is the expected final literal pulled back through
this Markov suffix, its expected squared norm increases in
time by exactly the weighted variance of the pulled-back
child b's. In the telescope of <c,b> only the corresponding
**fluctuations** of a_e around c contribute. Cauchy-Schwarz
then gives 1-C <= sqrt(D (1-C^2)), with C the signed
correlation and D=sum_e w_e ||a_e-c_parent||^2. Thus
C >= (1-D)/(1+D), at no factor of the number of layers.
Conditional expectations find one actual word.

The uncertainty paid is about colors, not the entropy of
letter choices or the number of different whole paths.
Minimizing this cost is straightforward for fixed weights
but not jointly convex. The outstanding question is how
to control or bypass it using the true word promise.
