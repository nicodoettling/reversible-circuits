# Statement-only card 04. Hidden spatial domains

Use the fixed M1, m=36s, s≥15. A sampler chooses an arbitrary random connected rooted subgraph D of the actual Cayley graph at identity, on at most M(s) vertices, with inverse-symmetric transitions. Its conditional output is counting-uniform among m-literal return walks staying on these transitions. D has a nonempty return set. M(s) is a known efficiently computable polynomial upper bound. The distribution of D may be arbitrary or hidden. Per-conditional-call TV error epsilon_s is permitted.

For k=ceil(log2(288M(s))) satisfying k<s and 2k≤m, put F_k equal to the path-dependent family of one-axis B-shear words e_(i0,i1)(B)...e_(i(k−1),ik)(B), i0=0, with i_j different from i_(j−1) at every step. Put H_k={a^k: a is any M1 literal}. For any family of literal strings A let E_A mean the first 2k letters have the form p reverse(p), p∈A. There is a uniform probabilistic polynomial-time test on one word using these two events whose ideal-minus-sampler advantage, up to 2^(-lambda) rounding and epsilon_s, is at least

    (2^k−144M(s)) 144^(−2k)/(M(s)+1).

The statement includes subgraphs omitting most M1 letters and contains no expansion, mixing, root-J, or minimum entropy hypothesis. It only covers time-homogeneous unweighted domain-conditional literal laws.

Please independently assess endpoint injectivity of F_k as polynomials in the wrapping shift, the target count normalization, the test's implementation, hidden-domain averaging and the finite/asymptotic quantifiers.
