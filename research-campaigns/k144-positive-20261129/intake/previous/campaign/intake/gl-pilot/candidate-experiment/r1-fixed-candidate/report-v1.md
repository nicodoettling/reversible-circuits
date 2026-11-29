# F1 final immutable report v1

Verdict: **reject** as a secure F-contract sampler. Retain the executable
baseline, exact completion primitive and universal repeated-gate bound.

F1 samples an iid prefix, rank-lowers its inverse endpoint to at most d
transvections, fills a fixed reserve2d+6 using an optional length-three relator
and doubled gates, conjugates in a uniform random GL basis, and cyclically
rotates. It runs in expected polynomial bit time, with a strict capped variant
at negligible statistical distance. Both output exact identity and prescribed
length for m=0,2 and even m>=2d+6. Odd feasible d>=3 lengths and intermediate
small even lengths are unsupported, not mislabeled infeasible.

Every nontrivial F1 output contains a cyclic adjacent equal pair. For any finite
group with a symmetric uniform symbol walk, a uniform even bridge of length m
has this event with probability at most m|G|^(2/m)/|S|. The proof uses exact
bridge counting and log-convex even spectral moments, not endpoint mixing.
For this GL library and polynomial even m>=max(2d+6,2d²), the upper bound is
<2m/[(2^d-1)(2^(d-1)-1)], negligible in d. An O(md)-bit-time one-word scan
therefore distinguishes with advantage tending to one. More samples are not
needed. Changing basis and rotation hide neither this event nor its syntax.

Full author proof is proof-v1.md; code/checker hashes are bound in
freeze-v1.sha256. The coordinator independently developed the same return-moment
bound; agreement is correlated reasoning, not independent statistical evidence.
The claims are author-proved pending exact-version external review, not silently
certified by finite data.

R1-V1 completed with exit0 in0.30s, Python3.12.3, standard library only, commit
and exact command in results-v1.json / receipt-v1.md. It checked every GL2/GL3
rank-lowering factorization, exact bridge normalizations and return-ratio bound,
and three seeded functionality runs. GL2,m4 has27 identity words and cyclic
repeat probability5/9. GL3,m4 has1953 and probability41/93. The GL3,m12 exact
probability is924198353801/2085196986093, while all300 tested F1 outputs have
the event. Tiny results illustrate the formula but are not its asymptotic proof.
Strict boundary checks include d=2,3,4,8 and m=0,2 plus admitted larger lengths.

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| F1 prefix completion/basis/rotation | fixed-library uniform identity words | proved | no mixing claim; not a Hurwitz sampler | GL2/GL3 exact controls pass functionality; cyclic-repeat syntax rejects | reject |

No LPN/sympLPN reduction, computational security, asymptotic mixing, or
full-symmetric-group conclusion is established. F2 is the one permitted
substantive follow-up, preserved separately rather than overwriting this failure.
