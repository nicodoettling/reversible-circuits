# Statement-only card 08. All polynomial point-probe bridges

At s≥15,m=36s, let P be any list of at most M=M(s) packed valid test points, where M is known and polynomially bounded. Conditional on a realized P (possibly secret, under any marginal), draw an m-symbol word uniformly among those fixing P. The ideal comparator is the true identity bridge. Put k=ceil(log2(4M+1)); assume k<s and 88+12k≤m. There is a single PPT test on the literal word, requiring no list or probe-selection oracle, whose advantage is at least

    (1−2M/2^k) * 144^(−88−12k)/(1+144^(−88−12k)) .

It suffices to sample k fair bits b. Use V and its moved witness u from card 07. On t=5 let A=e_02(B)e_20(I) and T=e_01(BA) throughout. Form L_b by k stages in application order, at each stage optionally apply T according to that stage's bit, followed by A. The test point is u_b=L_b^{-1}(u); test whether the observed word moves u_b. The statement also covers the annealed joint conditioning of arbitrary independent P and uniform ambient W on W fixing P, since given P the conditional word law remains its counting-uniform probe bridge. It is about sampling this relaxation and does not claim hardness of decision with arbitrary non-point semantic tests.

Check the literal budget, injection of all 2^k masks on the t low block conditional on its source bit, the number of bad masks for one given probe, and normalization after comparing the counts of words fixing (P,u_b). No proof or prospective verdict is included.
