# Local candidate analysis

Verdict: **keep restricted routes; general hiding unresolved**.
Coordinator summary of the tool-less worker's final analysis. No independent
source inspection or computational run was performed by this worker.

## Certified common root

Input (C,B,h) supplies a verified polynomial history B -> C. A fresh generator
J(B;rho) returns Y and a verified history B -> Y. Output only Y and retain
C -> B -> Y privately. For the same literal B and public budget, the output
law is identical across sources, including auxiliary information about both
sources and histories. This requires neither high entropy nor a hardness
assumption. Different merely equivalent roots are insufficient.

For C C^-1, adjacent inverse-pair deletions reach the empty root in |C| steps
if variable length is allowed. Fresh identity generation hides provenance
exactly but need not resemble a natural random identity-word law. For other
functions, the construction covers certified compilation families, not every
equivalent program. First obligation: specify the common root interface and
fresh generator J, including output size and any separate syntax requirement.

## Neighbor-output assumption

Fix a polynomially verifiable rewrite relation, a resource cap, and a concrete
randomizer S. Require computational indistinguishability of S(C) and S(C')
for every certified neighboring pair, with the pair, edge witness and arbitrary
polynomial auxiliary information available to the distinguisher. A uniform
epsilon bound gives L*epsilon for any supplied path of L edges inside the cap.
All path information may be auxiliary input. This is a more local experiment,
but it is still an unproved description-hiding assumption, not an LWE reduction.

Normalize public sizes: padding, output lengths and work-wire counts can
otherwise distinguish neighbors immediately. Universal polynomial certificates
for all equivalent compact circuits would imply NP=coNP via the coordinator's
all-state Boolean-to-reversible lift. The target therefore remains restricted
to certified paths unless another non-path argument establishes general iO.

## Table-macro resynthesis

Allow executable permutation tables on named sets W of at most
b=ceil(c log2(lambda)) wires. Compute an interval's product F and replace it
by independently rerandomized factors with the same product. In chronological
execution order the worker used P_q=F(P_{q-1}...P_1)^-1; the corresponding
literal rightmost-first word is (P_q,...,P_1).

Coordinator convention correction: a simpler literal pair is (P,P^-1 F),
with P uniform in the permutation group on W. Its product is F. Composition,
inversion and exhaustive equality on W are polynomial in 2^b and interval
size, hence polynomial in lambda. The output law depends only on F,W and the
chosen number of factors, not the original factorization.

This changes the alphabet. An NCT lowering needs parity and ancilla handling;
clean-workspace equality is not the existing all-state equality contract.
A full kernel still needs interval/proposal probabilities, identity insertions,
rejections and a polynomial encoding cap. No stationary law is asserted.

Coordinator additional obstruction: full-support macros can prevent adjoining
blocks from fitting inside the support cap. For the pair-only kernel, two
disjoint b-wire full-support macros and their reversed order are equivalent
but frozen. This rejects the naive scheduler, not all enriched resynthesis.
Expanding macros and erasing support-boundary information needs its own design.

## Telescoping masks

For literal words with product g1...gL, independent uniform group masks
E1,...,E_(L-1), with E0=EL=1, give hi=E_(i-1)^-1 gi Ei. The product telescopes
and mask tuples biject with all length-L factorizations of that product.
Thus direct group-element outputs have exact factorization independence.
Uniform full permutation tables are exponential in wire count. Publishing
the concatenation of masks and original gates exposes syntax instead. Black-box
PRP security does not hide a key embedded in a public circuit.

Affine maps are an exact efficiently representable control case; canonical
matrix synthesis already removes description dependence. Around nonlinear
gates, affine masks preserve whether a visible block is affine. The second
difference f(x) xor f(y) xor f(x xor y) xor f(0) distinguishes affine blocks
from an affinely masked Toffoli with constant probability. This is a negative
finding, not a general impossibility for nonlinear encodings.

Recommendation: keep common-root resampling as a rigorous control and test
a completely specified enriched compiler on chosen neighboring pairs. Do not
promote recovery hardness or visual syntax diversity to an iO guarantee.
