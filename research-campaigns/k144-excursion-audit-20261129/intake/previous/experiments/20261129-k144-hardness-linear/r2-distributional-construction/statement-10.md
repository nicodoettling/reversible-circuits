# Statement-only card 10. Trapdoor-free computational hiding of genuinely hard projected multiplicity

For security parameter s assume a uniform length-preserving one-way permutation f_s on s fair bits. For F(x,r)=(f_s(x),r) use the Goldreich–Levin hardcore bit h(x,r)=<x,r> over F2. Independently choose t=max(5,floor(sqrt(s))) and L=2t ordered rows of five distinct indices in [t], uniformly per row. Rows may repeat. For the predicate P(a,b,c,d,e)=a xor b xor c xor (d and e), write P_H(z) for these L evaluations. With x,r,z independent uniform, the public challenge is

    (H, f_s^L(x), r, ( <f_s^i(x),r> )_{i=0}^{L−1} xor P_H(z)).

The reference replaces the final L bits by uniform independent bits. There is no setup and no true bridge used in either challenge. Pack the public data in fixed widths into an injective literal code at m=36s: a frozen mixed B174 prefix from card 01, 7-bit digits in pairs aa for 0≤a<128, then a fixed even square suffix. Include all H entries, tail, r and output bits; use a fixed canonical bit ordering and zero high-digit padding. Every output on every tape is a true identity. The decoder is public.

(a) The planted and independent transcript word laws are computationally indistinguishable for every polynomial q independent samples under the standard one-way permutation assumption, via the actual public word map. The compiler may draw each row with lambda+O(log s) spare bits to make it strict-PPT with only a negligible perturbation, or the reduction may use a synchronized bounded sampler for H on both arms.

(b) For fixed legal H, fixed permutation tail and fixed r, the number of hidden z's contributing to a particular planted transcript equals an ordinary Boolean preimage count of P_H at a specified target when the unique permutation preimage is supplied to the analyst. Computing this integer on admissible public transcripts is #P-hard under polynomial-time exact-counting reductions even if the tail was generated from a public predetermined x and r=0. Equivalently a worst-case exact planted-to-reference likelihood evaluation for the literal code would reveal these counts. The claim allows worst-case H and does not postulate that the bare P_H predicate is pseudorandom on random H.

(c) The framed reference is distinguished from the full true bridge with constant advantage independent of s by a raw-symbol test. Hence the projected #P-hardness and standard base hybrid do not furnish full G2. Give the exact first missing calibration as a word law, and assess what could transfer through further unconditional postprocessing on these transcripts.

Only this statement is frozen. Non-author review should check the #P reduction with ordered distinct row indices, prescribed output row count, enough padding dimensions, fairness-bit budgets and the uniform multi-sample/permutation-hardcore interface.
