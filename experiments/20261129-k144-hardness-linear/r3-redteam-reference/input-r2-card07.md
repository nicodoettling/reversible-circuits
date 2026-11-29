# Statement-only card 07. Rare carry motion and probe bridges

In the fixed M1 let h=0, t=5 (the least significant off-h coordinate in the rank), and P=BA=E00. Use H=e_01((P B)G P) on h, expanded by a balanced binary split of the six literal monomial factors B,A,B,G,B,A; use T=e_01(P) on t and V=[H,T]. At every s≥15 the 88-literal V is nonidentity, moving the valid point x_h=x_t=2^s, all other x_i=1. Its fraction of moved valid points is at most 2 ceil((2^(3s)−1)/2^s)/(2^(3s)−1). This statement refers to the full grid, not a linearization.

As a result, for any polynomial number of iid uniform valid probes, with probability 1−negligible in s the following holds for that fixed tuple. For an exact uniform m=36s ambient word conditioned to fix every selected probe, the TV distance to the full uniform identity bridge is at least 144^(−88)/(1+144^(−88)). The conclusion also applies to the natural annealed uniformly sampled tuple/word pairs conditioned to fix the sampled tuple, up to a negligible term. No universal claim about purposefully chosen nonrandom probes or black-box indistinguishability is intended.

Please assess the bit indexing, exact literal budget, carry-support bound, fixed positive point, enrollment into the matched target and the conditioning distinction.
