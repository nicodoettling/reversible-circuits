# r3 halfway checkpoint v1

Status: provisional analytic obstruction, awaiting fresh review. No mathematical code has run in this role.

Let U be a fixed hyperplane in F_2^d and A_U the identity words all of whose transvection image vectors lie in U. The alphabet S_U has s_U=(2^(d-1)-1)^2 elements. It lies in H_U={g:(g-I)V subset U}, a finite group of order 2^(d-1)|GL_(d-1)(F_2)|<2^(d(d-1)).

A transported refresh on endpoints a,b to a',b' conjugates interior factors by g=b'b. If rank(ab-I)=2, the new endpoint images stay in span(image(a),image(b)), so the move preserves A_U. Exit thus requires the endpoint pair to have equal images or equal covectors. Transport preserves A_U and moves the chosen endpoint labels unchanged into adjacency. The pair's law under uniform A_U is therefore the adjacent-pair law.

For independent uniform S_U symbols, the exceptional-pair probability is at most 2/(2^(d-1)-1). For even m, return-moment log-convexity in H_U bounds p_(m-2)(I)/p_m(I)<=|H_U|^(2/m), and Cauchy-Schwarz gives p_(m-2)(h)<=p_(m-2)(I). Thus conditional-on-A_U exit probability of K is <=|H_U|^(2/m)/(2^(d-1)-1), including the half-hold factor.

The global target has uniform first symbol by simultaneous GL conjugation, so pi(A_U)<1/2. Indicator Rayleigh quotient yields

    gap(K) <= 2 |H_U|^(2/m)/(2^(d-1)-1).

At m=4d this is exponentially small in d. A simple coarse bound for even d is gap<2^(3-d/2); d=32,m=128 gives gap<1/8192<1/(dm)=1/4096. If all details survive audit, this refutes the exact sufficient GAP-F2 statement, and in fact any inverse-polynomial worst-case gap on this family. It does NOT prove failure from actual F1 initialization or impossibility of another sampler. A_U may be exponentially rare globally.

Next: freeze a complete elementary proof including stationarity-mass and boundary flow, send for exact-version review, and request a tiny finite check of local span preservation from r4. Preserve actual-start limitation explicitly.
