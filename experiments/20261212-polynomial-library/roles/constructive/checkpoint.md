# Constructive library checkpoint

Date: 2026-12-12. Role: constructive polynomial alphabet.

Target: uniform on fixed-length identity words over a symmetric alphabet with one idle, generating A_(2^n) or S_(2^n). Products act rightmost first. Edges replace a contiguous k-slot block, k <= b, by any equal-length same-product block. Laziness and positive window probabilities do not affect connectivity.

Status: unresolved. No polynomial-cardinality universal library with polynomial elementary implementation cost and bounded-component fixed-length heat bath has been proved by this worker.

The obvious compressed Coxeter construction does not yet work: translating a sparse swap by an arithmetic shift creates a conjugate swap absent from the compact alphabet. Realizing that conjugate by a word can require temporary expansion. A short group presentation only addresses unrestricted derivations.

A useful negative result about proposed impossibility proofs: alternating groups have total-length O(log N) presentations. Triangulating those presentations adds O(log N) generator symbols and produces bounded-length relators. Thus polynomial alphabet size plus bounded relator length is not itself an obstruction. The unproved issue is fixed-length derivation, followed independently by efficient circuit implementation of the chosen generators.

Sources checked: Guralnick, Kantor, Kassabov, Lubotzky, Presentations of finite simple groups: a quantitative approach, https://arxiv.org/abs/math/0602508 ; the computational-approach paper https://ems.press/journals/jems/articles/3990 has a separate bit-length statement which must not be substituted for total length.
