# Q160. Independent fair bits on the two sides

21 December 2026, 146675c with the direct drafts.
[Q159](balanced-quotient.md) Section 4, [last-cycle absorption](
constructive-resume/absorbed-bottom.md) (D1)-(D3),
[bilinear bottom](constructive-resume/bilinear-bottom.md) Sections 4-7,
[contract](plan.md). **Positive edge construction and reduction.
Unrestricted B open.** No new comparison premise. This changes
the *honest* sampler. In particular no one has to condition a given
ordinary response on the shape, weight or rank of its error.

Here a port can use a very simple expression with three independent
fair factors. Its non-linear part on each W by W tile is

    L diag(c) R,    L in F2^(W by h0), R in F2^(h0 by W),
                    c in F2^h0,    h0=n^2.                    (160.1)

All entries independent, also between tiles, ports and rows (use
the **same** tape at the two ends of the same edge in a row).
There are no caps, one-hot promises, sparse lists, reachability
conditions on the tiles or nonuniform probabilities in honest
generation. The proof uses a public matrix with its original
marginal law. Private random changes of basis occur only inside
an ordinary comparison, not in any emitted program.

## 1. Forward distribution identity

Use the second parameters of last-cycle absorption. Write

    k_b=2^(2 floor(b/8)),   delta=1/sqrt(k_b),
    W=2^floor(b/64),       M=2^(b+o(n)),   b=Omega(n),
    lambda=W^2 delta,      h0=n^2.

All dimensions are polynomial in N=2^n, which is polynomial in k_b.
In particular h0 lambda vanishes exponentially in n, W>4h0
eventually, and M/W^2 is the number of tiles. The argument works
also at the larger k_b there.

Let mu_j be the probability of rank j of an independently generated
W by W binary matrix of iid rate-delta bits. No samples from this
law are needed by the genuine issuer. We use only

    mu_0 >= 1-lambda,
    Pr[rank>=i] <= binom(W^2,i) delta^i <= lambda^i   (i>=1).

Indeed a sum of fewer than i single-entry matrices has rank <i.
Let pi_j=2^(-h0) binom(h0,j) for 0<=j<=h0. Define by convolution

    v_j = (pi_j - sum_(1<=i<=j) mu_i v_(j-i))/mu_0.            (160.2)

These numbers are nonnegative for sufficiently large n. Inductively
0<=v_j<=pi_j/mu_0, since pi_(j-i)/pi_j<=h0^i and

    sum_(i>=1) (lambda h0)^i / mu_0 < 1.

Let B=sum_j v_j. The mass of mu*v through h0 equals one,
so B>=1; also B<=1/mu_0. More precisely

    B-1 <= Pr[Bin(h0,1/2)>3h0/4]/mu_0
            + lambda^floor(h0/4) / mu_0
         <= 2^(-Omega(n^2)).                                  (160.3)

The first bound splits the convolution tail according to its v
index and uses v_j<=pi_j/mu_0. For the binomial tail use the
exponential moment at log 2, at most
(3/2)^h0 2^(-3h0/4). Consequently the sum of independent ranks
drawn from mu and nu=v/B has TV distance 1-1/B from pi. This
normalization is important: the truncated inverse in (160.2)
need not be a probability distribution by itself.

For any fixed matrix of rank j, multiplying it on both sides by
independent uniform invertible matrices gives the uniform rank-j
orbit, by transitivity (row and column elimination). Independently
add a uniform rank-l matrix, l drawn from nu. For j+l<=h0 the
chance that their column spaces intersect nontrivially is at most

    (2^l-1)(2^j-1)/(2^W-1),

by the expected number of common nonzero vectors. The same holds
for row spaces. On disjointness of both pairs the sum has rank
j+l: concatenate full-column factors and stack full-row factors.
Invariance on this event under left and right changes of basis
makes the sum uniform at that rank. This argument includes zero.
The tail j+l>h0 was already charged in (160.3).

For (160.1), conditional on |c|=s, the s live columns and rows
are independent fair arrays. The chance either has deficient rank
is at most 2(2^s-1)2^(-W), by testing nonzero combinations.
Conditional on full rank the product is uniform on the rank-s
orbit. As |c| has law pi, the following **forward** randomization
has distance 2^(-Omega(n^2)) from the exact law of (160.1):

1. Multiply the input iid sparse tile by independent uniform
   invertibles on left and right.
2. Add an independent uniform rank-l tile, l from nu.

These estimates sum over M/W^2 tiles with still negligible total
loss in N. The source law here is just used to establish a
distribution identity. In the actual comparison apply this
randomization to the **whole response**, never to an extracted
error. The additive step makes no reference to the first rank.

## 2. Bounded reductions

The genuine sampler uses only (160.1), with exactly the displayed
number of bits. For the nonuniform comparison of the contract,
the cumulative probabilities of nu may be hardwired to n^2
fractional bits. They are h0+1 numbers depending only on the
size parameters, not on any matrix, test input or auxiliary
data. Rounding costs at most (h0+1)2^(-n^2) per draw, with the
final endpoint kept at one. Thus this argument does **not**
require tabulating the rank law of all W by W matrices in
polynomial time. Draw each invertible by n^3 trials of a fair
square, identity on exhaustion. The success probability of one
trial is product_(i=1)^W (1-2^(-i)) >= 1/4: take out the
first factor, use product >= 1-sum for the rest. A uniform
rank-l summand needs only two such matrices and a fixed rank-l
diagonal. All operations are polynomial time, all fallback
probabilities are covered by negligible loss.

There is also a uniform, inverse-polynomial-precision alternative
for each prescribed loss exponent. It uses only fresh, independent
samples of bits. Estimate the h0+1 entries of mu by frequencies on
private fresh tiles. For target joint error N^(-c0), choose
tau=N^(-c0-10)/(h0+1) and use ceil(tau^(-3)) independent samples.
The chance of error >tau at any entry is <=(h0+1)tau by the
variance bound. Put hats on the resulting truncated vectors and
compute the inverse (160.2) with the estimated entries. In the
truncated convolution algebra with l1 norm the true and estimated
inverse operators have norms <=2 for large n on this event:
the mass at zero exceeds the sum of the others by at least 1/2.
This follows by the geometric series for the strictly positive
indices divided by the zero coefficient. The difference of
the two inverses has norm <=4(h0+1)tau by multiplying their
difference of inputs between the inverses. Clip estimated v to
nonnegative entries and normalize; these operations give l1
distance <=8(h0+1)tau from nu, since clipping does not increase
the original error and B>=1. Use a fixed default on division
failure. The recurrences use polynomial-bit rationals. A union
bound over tiles and the estimation failure suffices, rounding
the estimated cumulative probabilities on the same n^2-bit
grid as above. For each
fixed c0 this is a bounded polynomial overhead; the direct
nonuniform reduction above is simpler.

**Preferred uniform proof.** [The rank audit, Section 3](
discovery-resume/q160-audit.md) supplies a bounded recursive
acceptance coin with negligible error without estimating mu.
For a binomial proposal j its ideal acceptance is mu_0 v_j/pi_j;
the acceptance mass is mu_0 B>=1/2. In (F1) each nonempty set
of k marks contributes exactly its mass relative to the empty
set times the binomial ratio. The continuation to a strictly
smaller j is complemented, accounting for the minus sign.
The cap and rounding loss summed over all tiles is negligible.
This changes only private coins in the proof.

## 3. One ordinary switch with the two aliases

Use the independent binary decision premise exactly as in
[omission Section 1](constructive-resume/omission.md) at dimension
k_b, M samples, independent rate k_b^(-1/2), enlarged nonuniform
polynomial sizes. Denote the absolute gap on bounded [-1,1]
tests by eta. This is a black-box proof use only.

Change (D2)-(D3) at **every** last-cycle edge to use (160.1) as
the common additional table E_i in a row. At the two ends the
contributions are

    D_i (p_i + y_(a(i))) + E_i,        D_i p_i + E_i.            (160.4)

D_i is still shared over all rows. All factor and gate bits are
sampled separately for each edge and row and are included in the
corresponding input packet. The cancellation is literal for
every tape. For two nonadjacent stopped vertices the incident
edge sets are disjoint, and the same (D1) completion and copying
of the full supplied tapes applies. For a pair of exposed
neighbors the only common E_i is independent of every translation.
The parent-independence calculation is unchanged.

At a completed branch, use the tree of unexposed vertices. For
one such target edge the two simulators use only the table values
at its ends. There is no further use of its target private tape.
Given an ordinary pair (A,b'), generate a block diagonal
invertible linear map L0 on the M addresses from the independent
left and right changes in Section 1, acting after reshaping each
tile. Take the vector Z0 of independent rank-l summands there.
Use

    D_i = L0 A,             Z = L0 b' + Z0.

Complete (D1) given D_i and the prescribed incoming dictionary G:
in each color class sample the remaining free matrices and fill
the last by XOR. There is room in both classes even with D_i
fixed. Generate all companion packets on the resulting matrices,
including the other rows on D_i, with **honest** (160.1). Generate
the two color shares as usual. Put Z in the second location of
(160.4) and Z + D_i y_(a(i)) in the first, using the *same* Z.
Regenerate the entire dependent computation. Neither L0 nor Z0
is an additional public output. Previously changed tree edges
use their independent fair tables and the prescribed translations.

For a genuine ordinary pair, D_i is uniform and independent of
L0, the ordinary secret and the ordinary error since A is uniform
independent and L0 invertible. Hence Z has the honest joint law
with D_i up to the loss of Sections 1-2, even with conditional
matrix completion, companions, the other alias and arbitrary
postprocessing. For an independent fair response, Z is exactly
fair independent of D_i, conditional also on the randomizations
and the other generated data before the two uses of Z. Thus one
tree switch costs at most

    eta + 2^(-Omega(n^2))

on bounded tests, including the factor two on TV losses.
The ordinary sample is not conditioned on other matrices, on
a rank event or on a selected error pattern. This proof would
not work with a disclosed private tape on the changed edge.
In particular it is **not** invoked at a stopped branch.
With all tree switches in place the unchanged affine XOR
argument of last-cycle absorption applies.

## 4. A fair-bit instance of Q159

Use exactly the two extra pools, controls and balanced lists of
Q159. The two independent lists now have these **identical**
distributions, with no error strings and no large-grid terms.
At each tile the expression for F(X) is

    L0 R0 + L1 diag(c) R1,                                    (160.5)

where the inner dimensions of the two products are T R2
and 2 T h0, respectively. All bits in the factors and c are
independent fair, independently on each tile. R2 here denotes
the small tile rank parameter of Q159, not the matrix R1.
To obtain (160.5), concatenate the respective arguments across
the T packets, including both incident terms. This is a fixed
permutation of the random bits of those factors. It is not
a refactorization of a table.

Independently choose D uniform M by 2k_b and z uniform of length
2k_b. With the two independent X0,X1 define

    U=F(X0)+F(X1)+D z,      H=[D | U].

**Remaining task.** Construct one bounded positive program issuer
on D,U,X. It should read P_H(F(X)) at all but M/T addresses,
with failure probability <=1/(512 C), and have absolute Boolean
gap <=1/(128 C) when given X0 versus X1, even jointly with
D,U,z,X0,X1. Use the complete literal and price interface of
Q159 Section 2; C=2^100. This asks for a proof, not an assumption.
The two inputs to the algorithm are not both available in
one call. The reductions allow private polynomial time, not
private data at evaluation. Exact equality of the two desired
tables follows immediately from the definition of H.

In Q159 Section 3, recover the comparison context by separating
the original column lists at **fixed** positions and sampling
all but one vector pair freely with the last fixed by z.
There are no conditional bit probabilities and no joint cap
losses. Equations (159.1)-(159.2), external coefficients from
the actual answers, verification, correction and fallback work
unchanged. All actual challenge data are available to the
postprocessing test. The complete gap then has bound
1/(128 C)+1/(512 C) at the designated slot for the full comparison
including fallback, if the task is met.

The clear branch reads (160.5) on one packet directly by
scanning the factors indexed by (tile,x) or (tile,y), the switch
bits by tile, and summing the products with the linear contribution
of D. The fixed number of nested Boolean operations and long XOR
are as in bilinear bottom Section 7. The cost in global options is

    poly(n) ((M/W)(R2+2h0) + 2k_b + M/T) = poly(n) M/T,

including corrections. Even a factor T on the first two terms
fits. The controls U0,U cost poly(n) g batch options per subbank.
No (160.1) bit used only for the proof is needed as a new control.
The honest frame and higher edges use the previous ordinary
inputs; only the last-cycle law changed. The conditional upward
transfer has the same scalar saving 2^(h-v+o(n)), xi=1/(4*65536)
and eps=xi/[144(8+xi)] as Q159. This depends on the separate
bilinear-bottom, array and outer arguments and their own inputs,
not independently certified here. The exact B and all-tape
criteria remain as stated in Q159 Section 1.

**Boundaries.** h0 is a fresh size, not the scalar width.
The proof is asymptotic; at h0 lambda of order one the inverse
need not be positive. Taking h0=0 or ignoring normalization
does not give the switch. When every switch bit of (160.1)
is zero, the nonlinear contribution vanishes and correctness
still holds. No exceptional input is discarded at publication.
This reduction supplies no proof yet of agreement or utility
for a short issuer on (160.5).
