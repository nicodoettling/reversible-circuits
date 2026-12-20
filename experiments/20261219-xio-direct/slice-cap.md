# Q68. Only pay for the successful slices

20 December 2026. **Author proof of a stronger direct transfer.**
For [Q67](random-slices.md) the saving per successful description
can be arbitrarily small and need not exceed the exponent of the rare
success rate. In particular any fixed kappa<1/4 is possible with
suitable slice dimensions, even if gamma is small. This is a sufficient
task for all polynomial sources in [December B](plan.md), not a claim
that the initial proposals exist.

## 1. Parameters and result

Use z=floor(a n), l=floor(b n), where

    0<a<b<1/2,       0<kappa<min(a,b-a),       gamma>0

are fixed rational constants (take gamma<1). The success criterion
and **averaged**, blank-on-rejection comparison are exactly Q67
Section 1 with this z and p=2^(-ceil(kappa n)). The accepted
price is 2^((1-gamma)z+o(n)). This covers, for example, a=.245,
b=.49 and kappa=.24. The exact alternative and the weak coded
alternative both suffice. We spend more generation time on failed
attempts but never print a list of the failures. The proof does
not need knowledge of the actual success probability.

## 2. A relative second moment

Keep the notation g, mu, h of Q67 Section 3. We prove

    E_(x,S) (h(x,S)-mu)^2 <= mu (2^(-z)+2^(z-l)).                 (68.1)

The first variance there is <=2^(-z) Var(g)<=2^(-z) mu.
For the second, fix the point x. Identify every flat through it
with its linear direction. On the r-dimensional subspaces of the
n-dimensional binary space use uniform probability. Let U_r take
a function on these r-spaces to its mean over the r-spaces inside
each (r+1)-space. Its adjoint U_r* averages over extensions by
uniform incidences. Both preserve constants. For mean-zero functions,

    ||U_r f||^2 <= (1/2) ||f||^2,            1<=r<n.

Here is a short proof. Both up-down and down-up averages from
an r-space return either itself or a uniformly random neighbor
meeting it in dimension r-1. The equality of the off-diagonal
conditional laws follows by basis extension. Writing K for that
neighbor average,

    U_r* U_r       = A I+(1-A)K,       A=1/(2^(r+1)-1),
    U_(r-1) U_(r-1)* = B I+(1-B)K,     B=1/(2^(n-r+1)-1).

Indeed the return probabilities count hyperplanes or one-dimensional
quotient extensions, respectively. If c_r is the squared operator
norm of U_r on the mean-zero space and c_0=0, substitution gives

    c_r <= 1-(1-A)(1-c_(r-1))/(1-B)
        <= 1-(1-A)(1-c_(r-1)).

We use only that the squared norms of an operator and its adjoint
coincide on the centered spaces. The product of 1-A from 1 to r
is 2^r/(2^(r+1)-1)>1/2. This proves the claimed contraction.

Composing these averages from z to l gives the uniform average over
contained directions, by symmetry. Its squared contraction is at most
2^(z-l). At x the starting variance of the [0,1]-valued function
is at most h(x); its mean over x is mu. Total variance proves (68.1).
No assumption of disjointness among the sampled slices was made.

## 3. Fixed caps without conditioning any comparison

For each bit denote the actual mean by mu>=p; it can differ between
bits and between spellings. Call a point deficient at S for this
bit if h(x,S)<mu/2. By (68.1) the mean fraction of deficient
points is at most

    4 (2^(-z) + 2^(z-l))/p.

Write c=min(a,b-a)-kappa>0. With probability tending to one
over S, the union of deficiencies for n bits has at most
N^(1-c/2) points by Markov. Simultaneously, with probability
at least 1-1/n over S for the n bits,

    mu_S = E_x h(x,S) <= n^2 mu

for each of them, again by Markov and a union bound. Here mu_S
is the unconditional success probability of one proposal given S:
the point incidence weighting counts each z-flat equally.

Generate the same L=ceil(16 n^2 2^(n-z)/p) attempts per bit
per S as Q67. Keep only the first

    D=ceil(32 n^4 2^(n-z))

successes, or all successes if fewer. For a nondeficient x the
probability of a covering success in one attempt given S is
at least 2^(z-n) mu/2, so the probability of none is at most
exp(-8n^2). On success, the conditional hit probability is
at least 2^(z-n)/(2 n^2) at the good S above. In an infinite
iid sequence the first D successes therefore miss x with
probability at most exp(-16n^2). Equivalently, for a finite
sequence condition on the pattern of success flags: if at
least D succeeded, these first D conditional samples are
independent. If fewer succeeded, a miss is a miss by all L.
The compiler itself generates only the L attempts. A bit with
mu_S=0 has no nondeficient point and requires no division.

Thus one S works with probability at least a constant for all
bits jointly after union bounds. Try n^2 independent S choices
per orientation **without changing L or D adaptively**. Keep
the first whose actual missed union is <=N^(1-c/2), using
just the retained flats. Check and stitch by Q67. No density,
conditional law or unprinted comparison data are revealed.
In the comparison regenerate the full L attempts even if
the changed outcome can affect the D-th position or which S is
used. The ambient extension sampler is unchanged. The proposal
factor in the gap is still 2 n^3 L, not 2 n^3 D.

The resulting bound on the Q32 sum is

    2^o(n) [ 2^(n-gamma z) + N^(1-c/2) + 2^(n-l) ].

Thus any fixed 0<eta<min(1/8,1/2-b,gamma a,c/2) gives the
Q32 target with fixed slack. Exact verification, public padding,
multiple fresh calls, finite cases and the positive same-wire
alphabet follow from Q67. Floors at upper count tests can always
use integer comparisons of powers at the fixed rational exponents.

**Strict limitation.** This is a relative density criterion for
successful known proposals on one random embedding, not a way of
making their complete law comparable. It never uses an algorithm
for finding a hidden witness from any cryptographic input.
