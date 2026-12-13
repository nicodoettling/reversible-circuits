# C1 • strengthened space and length challenge v1

Use only the symbols and public model in C1R-statement-v1.md and L1. For each fixed positive integer d, on input k alone compute p, q and the exact prescribed L=p ceil(n²/p) with n=ceil(log₂(p^p q^(ak+a+1))). No n-bit temporary, nonuniform advice, precomputed length or external storage. Can this be done deterministically in O(log(k+1)) workspace and polynomial bit time? For each k≥1, keep the full decoder field widths, group and ordering of C1R, but instantiate its expansion at parameter j=ceil(k^(1/d)), with the same expansion formulas everywhere including the smallest j. Keep its one-way fair input and irrevocable symbol output. For each fixed d determine whether this change gives

* worst-case O(j² log(j+1)+log(k+1)) workspace **including** length computation and all passes of the decoder, strict polynomial time, exact identity for every seed,
* indistinguishability against every uniform classical PPT for Q(k) independent fresh calls at the same parameters, from the exact single-challenge DLWE-S at parameter j with no stronger assumption,
* an observable one-word TV gap 1−negligible, and the same Ω(n) statistical lower bound for all competitors.

No claim for d growing with k. Check both j=1 and j>1, possible length-rounding errors at boundary integers, computational quantifiers under reindexing and the cost of the runs on the one-way sampler. Determine what failure free replay of external fair bits would cause. The original C1R proof and code need not be consulted for this statement-only test.
