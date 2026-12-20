# Q99. One-sided comparison via a batch of independent columns

20 December 2026. **Author proof of a quantitative transfer
for unrestricted scalar inputs.** [Plan](plan.md), [Q98](
slot-amplification.md). This sharpens the condition on the
*same* one-block laws (98.10), using a different rearrangement
of the scalar computation. There is also an application to
the separate [short-bank construction](binary-route/column-handoff.md).
No proposed comparison here is assumed. The remaining term
has not been controlled for the general issuer.

The key is to average the **signed difference** over a block,
not to take its absolute value first. This distinguishes the
argument from a pointwise proof. Split a single comparison
record into many smaller views. Each view allows a correct
change on average, with either sign of the individual errors.
Independence conditional on their common latent state suffices.
Only one of the smaller views at a time is used in compilation.
The proof has all the views together.

## 1. Conditional mean lemma

Let mu and nu be two distributions on a block space, each
equipped with an extension to m blocks having the correct
marginals in each position. The extensions are called U and V.
No independence in U is required. In V, after drawing a
latent label l, the m blocks are conditionally independent.
A pointwise version takes m copies of a single block from nu,
with this block itself as l. The label is not an output.
All visible encodings have poly(N) bits.

There is a bounded signed function g of k blocks, the difference
of two acceptance probabilities of size-poly(N) procedures.
Each probability is efficiently samplable given the blocks.
All tapes and descriptions of one pair are fixed or generated
as in the actual comparison, not given by a conditional oracle.
Take |g|<=1, and write

    g_j(x_1,...,x_j) = E g(x_1,...,x_j,U_(j+1),...,U_k),

where the unused U_i here denote independent single mu draws.
These draws have bounded poly(N) samplers. This g_0 is the
signed gap of interest. For every j, every fixed prefix w
of length j-1 and each coordinate t of V, require

    |E[g_j(w,V_t) | l]| <= alpha                                  (99.1)

except for a common set of labels of probability <=delta.
It suffices that the same bound hold even with all other
blocks fixed. The prefix may be hardwired as nonuniform
advice, including when it has tiny or zero probability.
Take all g_j on the entire bit space, by fixed bounded
decoding with defaults, and put M_j=max |g_j|, M_k<=1.
Uniform bounds only on a common finite support of both
laws also suffice, taking maxima over prefixes in that support.

Fix 0<lambda<=1 and any dyadic z>0 with alpha<=z/8.
Here is the quantitative alternative for these particular laws:

* Either

      |g_0| <= max(z, (1-lambda/8)^k),                             (99.2)

* or there exists a Boolean test on a **single extension**
  of m blocks with

      Pr_U[accept] >= 1-lambda/2,
      Pr_V[accept] <= delta + exp(-m/32) + epsilon,               (99.3)

  for any 0<epsilon<=lambda/8, at size polynomial in N,
  m,k,1/z,1/epsilon and the two procedure sizes. The test
  does not take the latent label, a conditioning event or an
  optimal test as input.

**Proof.** If the first bound fails, not all steps can have
M_(j-1)<=max(z,(1-lambda/8) M_j). Iterate backwards to see
this. Take a violating step, a maximizing prefix w, and sign
s making s g_(j-1)(w)=M_(j-1). Then M=M_j>z. Each real score
s g_j(w,U_t) is in [-M,M] with mean >(1-lambda/8) M.
The mean over t therefore falls below 5M/8 with probability
at most lambda/3 by Markov on its shortfall from M. In V,
condition on a good label. The average of the conditional
means is <=M/8; by bounded independent sums the probability
that the empirical average exceeds 3M/8 is <=exp(-m/32).
Here the interval width is 2M and the deviation is M/4.
This step would not follow from unconditional identical
marginals alone.

Fix a dyadic threshold within z/32 of M/2. For the supplied
m records, estimate the average score by sampling an index t
uniformly and simulating one pair with a fresh independent
suffix of mu blocks and fresh implementation tapes. Use a
power of two m or sample separately at each t. The conditional
mean, given the supplied records, is the requested empirical
average. By averaging O(1/(epsilon z^2)) such bounded trials,
variance suffices for error <=z/16 except with probability
epsilon. Accept above the threshold. The total tolerance is
3z/32<M/8. Thus the probabilities satisfy (99.3), since
lambda/3+epsilon<lambda/2. Only w,j,s and the threshold
need nonuniform choices beyond the original procedures.
For deterministic tests target failure epsilon/2 in each
law first, then fix simulation tapes with sum of the two
failure probabilities <=epsilon by averaging. In particular
there is no need to evaluate g as an exact number or to
sample the latent label given the observations.

**Rates.** Choose m=2^ceil(log2(n^2)), epsilon=2^(-A n) for
an arbitrary fixed sufficiently large integer A and take
z=N^(-c) for each fixed integer c in turn. When delta,alpha
are negligible in N, lambda>=N^(-O(1)) and k lambda>=n^2,
a bound on the ordinary Boolean gap of U versus V by
1-lambda at each enlarged poly(N) size eventually excludes
(99.3). This proves negligible |g_0|. No multiplication of
the primitive gap by 2^k occurs. It even suffices to exclude
the indicated **one-sided** event at one fixed A with
2^(-A n)=o(lambda). There is no assumption of statistical
overlap. For comparison, Q98 Section 2 applies to signed
mixtures without a conditional independence requirement.

## 2. Application to the numerical row change

For the specific application let U,V be precisely the full
J-column laws in [Q98 (98.10)](slot-amplification.md) at
c=0,1. They differ by one numerical response shift using the
same L generation. It suffices to consider the first row since
this law is equivariant under relabeling, including in the
larger test of Section 1. There are no circuit inputs to
the block law. In particular no alteration of the ordinary
dyadic premise or assumption about a selected row is made.

Use J>=m, m|J, true eventually uniformly for h>=n/4.
Partition the **real scalar table** into m disjoint consecutive
strips of J/m columns. In each strip use **an independent
raw record P of the original full shape**, a fresh independent
stack of k blocks from mu (the c=0 marginal with J/m columns)
and fresh R, S, D and C fields as in (98.5). Evaluate only
the addresses of this strip using (98.6). No raw secret or
auxiliary randomness is shared between real strips. The
private input circuit is the same in all of them. In the
proof split one full U or V into m views
sharing Z, restricting L to disjoint strips, and relabel
their local columns 1,...,J/m. The resulting marginals have
exactly the law of a single block of the required size.
In V the latent label consists of t, a_i, eta_i for all
rows (hence also Z and u); given it the L parts are
independent.

Change the spelling of one row in **one real strip** at a
time. All other strips have independent complete generation
on their own current spellings. Thus for the affected strip
we have a map g on k blocks as in Section 1. Conditional on
every latent label of V, the calculation (98.7)-(98.9) applies
to **any one** view replacing one block, with any other blocks
fixed. Indeed that proof reindexes S, D, h and l, all still
fresh at the conditioning point. It does not fix the visible
L of the selected view. It uses no column from a different
view in the same postprocessing. Use (98.9) with J/m instead
of J, delta=0. Allow all fixed prefixes by the same numeric
decoding as Q98. Fresh generation of the suffix commutes with
this bound. The conclusion is (99.1) with alpha negligible
under the stated ordinary raw comparisons. The full V is
used for the test of (99.3) only, **not** instantiated in
the real compilation.

Independent raw records are important. With the same P in
every real strip the proof for just one strip would leave
other uses of X_a in the remaining row fields. With independent
P's, nothing needs this X_a after the one reindexing. The
input spells the same Boolean function on all h bits, so
the common-row condition required for the raw proof holds
in particular on the chosen strip. There are m I changes
per call. This is a polynomial factor in N, as are the
additional independent calls.

## 3. Price, including a fixed inverse power

For an explicit margin put

    a0=ceil(n/4096),    lambda=2^(-a0),   k=n^2 2^a0.

These settings refer only to this note; k replaces n^2 in
Q98. The lift term in (98.10) is still o(Q/k): its ratio
to Q is <=poly(n) 2^(4n^2-ell) eventually. Hence the same
reader is correct on every honest tape in every strip,
including all-zero tapes. No asymptotic comparison bound
is needed for that statement. k lambda=n^2, so the one-sided
choice A=1 in Section 1 suffices. For example even an upper
bound 1-2^(-ceil(n/4096)) on the full-block gap would
suffice, **if proved** at each enlarged size.

Here are explicit depth and length charges to avoid regarding
the higher k as subpower. Use full h-bit addresses. For
each strip hardwire the prefix on the local column inputs
to its full raw circuit. Above the row and column data,
compute each numeric product and the raw readings at the
o(n) depth of Q90. Form the signed sum of k poly(n) terms
mod Q with a parallel carry-save reduction. A 3-to-2 step
has AND/NOT depth <=12: two XORs and a majority on triples
of bits in parallel, carrying into the next position and
dropping overflow. For example XOR=(a OR b) AND NOT(a AND b)
has depth <=4. Reducing n0 operands takes <=2 log2(n0)+O(1)
steps since the count n1 after one step satisfies
n1-2<=(2/3)(n0-2). Final propagation by balanced generate
and propagate formulas and the interval test cost o(n).
Thus the total depth is at most 24 log2 k+o(n) above
the individual lookups.

The standard whole-product conversion takes <=O(4^D)
leaf copies at depth D in AND/NOT gates: two copies of
each input at a commutator AND and one plus constants at
NOT, using the fixed 5-cycle, as in [Q93](affine-residual.md).
An input lookup or an input-bit choice costs at most
poly(n)(I+J) per copy. AND each strip with its address
test, XOR the m disjoint outputs, and include padded
defaults. This is at most

    2^(h/2 + 48 a0 + o(n)) < 2^(3 h/4)                           (99.4)

eventually uniformly in h, since h>=n/4. The strict comparison
48 a0<h/4 for just the displayed leading terms holds from n=769:
up to 4096 use a0=1 and thereafter use a0<=n/4096+1.
It need not hold earlier. This is not a cutoff for the o(n)
terms or the entire compiler.
fixed public padding and the [SC convention](binary-route/array.md)
including the finite cases of Q9. Rightmost acts first;
these are whole five-state outputs, not yet NCT words.
All loops, an exhaustive five-state check at every address,
and allocations are poly(N) for the stated fixed parameters.
Using a subpower k with a correspondingly larger required
margin instead gives length 2^(h/2+o(n)).

## 4. Distinct short-bank application

In the [independent derivation](binary-route/column-handoff.md)
the block is (Z,W,L,K) of that note's (1), **not** Q98's
(Z,L). The nonzero offset is in a row of L. The bank uses
only poly(n) columns and the real formula uses its own
fresh per-address expansion. The fixed-bank result there
is stronger than (99.1): at all but 2*2^(-n^2) mass of
marked records the absolute gap is small even conditioning
on the entire marked record. Thus one may use the pointwise
version of Section 1 with m repeated copies of that one
record (a deterministic postprocessing of the record).
No real strips or additional raw calls are needed for that
version. Its own Section 5 proof also works and is independent
of Q98. On the (1) variant take the same k as in Section 3
as the number of banks in its (6). In its (8) every per-bank
term after dividing by Q is <=poly(n) 2^(11 n^2-ell)
eventually for the binary version; hence the k factor is
affordable. Its (9) is uniform in the other banks and the
depth and price above apply to the sum in its (7).
Consequently the inverse-power margin also works in that
transfer. For a transfer from its (2) to (1), reserve slack
for its (3), e.g. require 2 lambda in place of lambda at
(2). This uses the separate ordinary selector comparison
there. The two bank laws and their comparison terms are
not interchangeable.

**Status.** The proof improves the rate and allows the
one-sided formulation. It does not provide the required
bound for either numerical generator. In particular marginals
on the row labels and separate marginals on the columns
cannot be substituted for the full input of (99.3).
No excluded premise, security test, or assessment of a
primitive is part of these quantitative results. Comparison
B still lacks a complete scalar construction and verification
of all subsequent steps.
