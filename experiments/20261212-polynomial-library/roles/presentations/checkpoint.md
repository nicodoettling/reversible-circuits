# Presentation route checkpoint

Status: literature input checked; fixed-length conclusion unresolved.

Target is the uniform law on literal length-m identity words in an alphabet
of at most poly(n) permutations generating A_(2^n), with fixed nonwrapping
contiguous same-product replacement windows. Products act rightmost first.

Guralnick--Kantor--Kassabov--Lubotzky, *Presentations of finite simple groups:
a quantitative approach*, arXiv:math/0602508v2, Theorem A and Corollary 3.23,
give presentations of A_N with boundedly many generators and relations and
total **word length** O(log N). Section 1.2 explicitly distinguishes actual
word length from exponent bit length. Theorem 3.17 supplies the symmetric
group input with 18 generators and 58 relations; Corollary 3.23 passes to
alternating groups and their perfect central extensions.

URL: https://arxiv.org/pdf/math/0602508

Original deduction: introducing one generator for each successive relation
prefix produces O(n) generators and relators of length at most three for
N=2^n. Symmetrize and include I for the circuit alphabet. Thus there is no
abstract short-presentation obstruction when alphabet size may grow with n.

Missing obligations: these source generators have not been compiled to
poly(n) ancilla-free Toffoli circuits here; and triangular presentations
permit length expansion, so they do not prove fixed-slot connectivity.
No numerical experiment was performed.
