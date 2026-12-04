# Universal decoding attacks and their cost

Let U be any public reversible circuit on n wires, k=floor(n/4),
C={U(s,0):s in F_2^k}, and B_t={e:wt(e)<=t}. The challenged real word is
y=c+e for uniform c in C and iid Ber(1/16) errors. Every statement below is
independent of how U was generated. Products of probabilities over noise
coordinates use their stipulated independence.

## Exact radius membership

Define D_t(y)=1 if y belongs to the union of Hamming balls C+B_t. Then

    Pr_real[D_t=1] >= Pr[Bin(n,1/16)<=t],
    Pr_uniform[D_t=1] <= 2^(k-n) |B_t|.

The second bound is just a union bound and is valid even when balls overlap.
Thus distinguishing advantage is at least the difference. There are two
generic implementations:

1. Enumerate all 2^k codewords and compare their distances with y.
2. Enumerate the |B_t| errors e', compute U^(-1)(y+e'), and test the zero suffix.

The first is exponential in n. The second is polynomial for fixed t, but its
success lower bound is then exponentially small. In fact, for fixed t,

    Pr[Bin(n,1/16)<=t]
      = (15/16)^n sum_{j=0}^t binom(n,j) 15^(-j).

For t=0 this already gives advantage at least
(15/16)^n - 2^(k-n). Its leading base-2 exponent is
-n log2(16/15) approximately -0.0931094 n, not -k approximately -n/4.
At n=512,k=128 the zero-error event alone has probability about 2^-47.67.
This is a concrete parameter limitation, not an asymptotic refutation:
2^(-0.093 n) times any fixed polynomial is negligible in n.

There is also a qualitative upper bound on this attack's acceptance, uniform
over every U, supplied by the coordinator and independently checked here.
Fix a clean codeword c and let S=C+c+B_t. Its size is at most 2^k|B_t|.
For W=wt(e), split W<n/20 from W>=ceil(n/20). The first event has probability
at most exp(-n/800), since the mean is n/16 and the threshold is 0.8 times
the mean. Every error in the second event has probability at most
(15/16)^n 15^(-ceil(n/20)). Therefore

    Pr_real[D_t=1] <= exp(-n/800) + |B_t| 2^(-gamma n),
    gamma=log2(16/15)+log2(15)/20-1/4 > 0.03845.

Rounding the weight threshold upward only strengthens the point-probability
bound. For fixed t the volume is polynomial, so this attack's acceptance,
not just its guaranteed contribution, is exponentially small for every U.
The same conclusion holds for t=o(n), since log2|B_t|=o(n). This excludes
the exact small-radius predicate as an asymptotic break; it says nothing
about other efficiently computed predicates, including simple bias attacks
on U=id. No general security claim follows.

For t approximately delta n with eta<delta and k/n+h_2(delta)<1, the
advantage approaches one exponentially quickly. In that case the error
enumeration costs roughly 2^(n h_2(delta)), also exponential. At this rate
1/4, full secret enumeration 2^(n/4) is a better asymptotic generic benchmark
than enumerating typical errors of weight n/16 (entropy h_2(1/16)>1/4).

## Known sampled codewords, one challenge

For any chosen Q-element subset C' of C, use the same test but only its balls.
Since the planted secret is uniform and independent of the chosen subset,

    Pr_real[D'_t=1] >= (Q/2^k) Pr[Bin(n,1/16)<=t],
    Pr_uniform[D'_t=1] <= Q |B_t| / 2^n.

This explains the measured coverage scaling in sampled.jsonl without claiming
that it is an upper bound on all possible attacks. Polynomially many public
forward evaluations have exponentially small probability of including the
planted secret. The tested incomplete dictionaries show no unexplained
extra recovery signal beyond inclusion of that secret.

## Repeated secrets, multiple challenged outputs

Now suppose the adversary receives M independent challenged words, all real
or all uniform, under one U. Test whether some pair has Hamming distance <=t.
If the hidden secrets of a pair are equal, its difference is e_i+e_j, which
has independent Bernoulli coordinates with parameter

    rho=2*(1/16)*(15/16)=15/128.

Let p_col=1-product_{j=0}^{M-1}(1-j/2^k), and let p_noise be the Bin(n,rho)
lower tail at t. Select the lexicographically first repeated-secret pair
when a repeat exists. The selection depends only on secrets, so its errors
still have the claimed law. Consequently

    Pr_real[some close pair] >= p_col * p_noise,
    Pr_uniform[some close pair] <= binom(M,2) |B_t| / 2^n.

At M approximately 2^(k/2), p_col approaches 1-exp(-1/2). The experiment
uses M=256,1024,4096 for n=64,80,96, t=floor(.18n), and records actual
repeated-secret counts to expose this mechanism. This consumes exponentially
many challenged outputs. The implementation uses O(M^2) distance comparisons,
so this is a sample-count birthday reduction, not a proven corresponding
time reduction.

This is a different game from receiving one unknown challenge and generating
one's own known real samples. In the latter game, the chance that Q
self-generated secrets include the challenge's secret is at most Q/2^k;
collisions among the self-generated samples reveal nothing about the class
of the lone challenge. One must not report a single-challenge birthday attack
with 2^(k/2) work on the basis of the multi-challenge experiment.

## Representation and implementation caveats

The attack receives the entire U gate list and y. It neither guesses secret
compiler data nor gains hidden fault locations. Bit slicing executes many
inputs at once by storing a separate instance in each bit of a large integer.
Those integers have exponentially many bits across the exhaustive run; their
operations are not unit-cost operations. Streaming limits memory and lowers
constants but leaves the total secret count at 2^k.

All thresholds in the sampled-codebook and birthday experiments are fixed
before drawing their test data. The exhaustive nearest-distance thresholds
are selected using separate training samples; held-out samples determine
reported acceptance and recovery. No tested toy size, successful exhaustive
decoder, or absent additional attack establishes the asymptotic conjecture.
