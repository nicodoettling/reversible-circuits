# Q82: audit and a disjoint, fair split of a single list

20 December 2026. **Keep, conditional at internal proof level.**
[Checkpoint](row-marks-checkpoint.md), [Q82](../row-marks.md),
[December B](../plan.md). N=2^n, rightmost first, same wires,
complete positive words, comparison with both sources at every
enlarged nonuniform poly(N) size, not uniform words. The audit
is of the implication from the specified publisher and ordinary
terms. No new premise or external certification.

**Result.** No blocking issue found. The alternative below
makes the two private lists **disjoint in every row**, including
the K top rows. Generate just one optional point per row and
split its points by independent fair coins between the two
openings. This is not conditioning the old law on no collisions.
It changes the compiler so the disjoint experiment suffices on
unrestricted sources. The marked utility, matrices and price
are unchanged. I have not constructed the full protected issuer.

## 1. Audit of the given argument

**Projection (lines 81-147).** For invertible H0,

    W_bottom + X W_top = F_X(E) + F_X(E'),
    y = H0 U + E_top = W_top + H0 U' + E'_top.

Thus printing y costs no comparison, even though its K B bits
come from a private response. In the marked experiment the
target transformation to (y,Y) is triangular with diagonal I.
Moreover V=Y+F_X(E'), so the Section 1 procedure need not see
any top correction y. The sign of X y occurs exactly twice,
before averaging over uniform Y and y. Hence the bottom
coefficient is the Section 1 coefficient at this particular X.
The product bound for invertibility follows from
(1/2)(1-sum_(i=2..K) 2^(-i)) >= 1/4. R/C>=1/2 eventually,
so d/8 is safe. Singular H0 may always give a common dummy.
For the comparison draw H0 unconditionally, complete H1=X H0
on success and ignore the supplied response on failure.
There is no need to divide the gap by the success probability.

**Matrix split (149-207).** With offsets horizontal, block t
of L* times column t of w* gives precisely the t-th output
column. No transposition of the tensor is needed. The margin
5/6-33/40=1/120 beats rounding and the subpower factors.
Use T unconditioned also on the bad rank branch, choosing v=0
there. At P=4 the second component of the split is determined
by the first and the required sum, but each individually is
uniform. Given either Z_a, the other is Z_a+L*T with fresh T
and A. Given the coset instead, the two Z's are conditionally
iid, including for L*=0. These are different laws of completion.

**Shared G (261-294).** Order one-event choices first by edge,
then by offset; for a single marked column use just the offsets.
For each fixed comparison generate the earlier proposal data,
not the earlier numerical responses, before applying
[selector Section 1](../binary-route/selector.md). They determine
a forced set independent of G. The construction in selector
produces the *entire* G together with one value; now compute
earlier responses and independent other calls on this same G.
The ordinary comparison is not conditioned on a transcript
using G or on an invertible top block. The current coefficient
column occurs at no other offset. In the edge application it
occurs twice at this offset via a single value used twice in
(82.3). The actual proposal is unnecessary because the later
values are already uniform. For example at two offsets the
second hazard is p/(1-p) on unoccupied rows, not p; after
changing that column to uniform it no longer needs the first
occupancy. This order, not a product of marginal comparison
guarantees, handles all B offsets.

The earlier occupancy count has independent row indicators
before these numerical responses are made, with mean sum at
most (4+P)Mp. The subset bound applies to this unconditioned
law; Mp/k=M^(-1/30+o(1)). Increasing the hazard by adding
fresh bits on free rows preserves a uniform comparison value.
The 2^(-k/2) term is the public-rank loss for this use, not
a fresh-G assumption.

**Full context and gain (296-406).** In the argument switch
the conditional draws of the labels in [squares](squares.md)
Section 6 have denominators p and 1-Bp. A supplied uniform
upper coefficient fixes one of two edge coefficients given
the other. The lower coefficient fixes v_i and must be reused
at the other a. Remaining variables have the exact residual
sum law; neither operation affects label probabilities. Keep
the public streams and both incidences of every base mask,
and recompute all rows on each supplied bank. Only after all
switches replace edges and pay for failures of the sum identity.
The cyclic map has constant-size fibers (one free table per
cycle), not necessarily singleton fibers. No conditioning on
a successful call, rank, coverage, or the pilot is involved.

At fixed matrices, averaging the uniform split **and** uniform
total gives independent target components. Fresh publication
coins give the two powers of the signed singleton. At fixed
A,G,m and coset, not fixed T, the two absolute coefficients
are iid, so Jensen twice gives the displayed gain. The common
G must stay in the conditioning. In particular positive
individual averages alone would not justify multiplication.
Use the product simulation in the pilot. At every application
of the base comparison generate the matrix split using its A,
and do not retain the changed seed. The Q80 postprocessing
then applies to the complete publications.

The literal G-independent scan for b0 costs R S up to poly(n),
exponent 79/80. K B has exponent 5/6+1/40=103/120; the K B
table is a square-interface overhead, *not* an extra R copies
per response. Bottom reindexing substitutes fixed bank bits.
Thus xi<min(gamma,17/120)/2 follows with the stated separate
outer terms. P(1+log(1/d))=o(n) gives log(1/delta)=o(n);
the cap loss is negligible because log2(Bp)=-7b/40+O(1)
and P tends to infinity. These are asymptotic statements.
The claim is conditional on a publisher, not on the raw scan.

## 2. New sufficient task: one labeled set, two colors

Keep every size, the common X, the bank, both disclosure and
utility rules of Q82 Section 1. Change **only** the comparison
law. In each of C rows independently, do the following:

    absent in both lists:     probability 1-2 B p,
    ordinary only, offset t:  probability p per t,
    marked only, offset t:    probability p per t.

Equivalently draw a union list U with mass 2p per individual
offset, and color each present entry with an independent fair
bit. Write E,E' for the two color classes. Each individual
list still has Q82's exact law. Set V=F_X(U), independent of
the coloring given X,U. Compare publishing (0,E) and (1,E')
on X,V with the whole ordered pair, X,V and all public coins
supplied. Denote the desired gap by beta_dis. An absent row
needs no color, or may have a fresh unused one. No issuer
receives the union as a private input. This is a sufficient
alternate algorithmic task, not a claim that the two pair
laws are close. In particular there is no all-rows survival
factor. Q82 Section 2 works verbatim under the new pair law
since all dense coefficients are still independent and the
marked marginal is unchanged.

## 3. Generating the two colors inside the compiler

Write z=Bp, l=P/2, g=(1-p)^(4B). Use the original coefficient
split, linear masks and H_j of Q82, without any change. Modify
the proposal rule locally at **one link of one compiler row**
as follows. All label-table rows below have independent local
coins. Predraw the P latent marked lists E'_j with the original
iid law: all rows and all j independent, and independent of
everything upstream. They are only used to generate the
ordinary lists until the column-programming steps. The other
compiler rows have their own latent draws.

A share position j is reserved at a row when E'_j is present.
A fixed pair of share positions is available if neither is
reserved. Write h for the number of available pairs in that
row. Thus h is binomial(l,(1-z)^2) independently of the size
t0 of the base proposal union, binomial(B,1-(1-p)^4).
If 1<=t0<=h, inject the proposed offsets uniformly into the
available pairs. Use (fair bit, fair bit XOR actual correction)
per assigned pair as in Q82. Use D_j^*=0 throughout the row at
t0=0 or t0>h. Occupy all rows with t0>0, even on truncation.

By exchangeability of pairs and fairness of the two bits, the
unconditional D_j^* mass at each specified point of a given
row is

    rho = E[t0 1_(t0<=h)] / (P B).

The same holds given A and the base linear seeds. Set

    q = (p-rho) / (2 g (1-z)^P).

For **every** row, independently propose a potential edge and
offset with mass q at each of the P B choices or none with
the remaining mass. Keep the proposal only if t0=0 and **all**
P marked lists are absent in that row. The surviving lists are
F_j. Use (82.3) unchanged with E_j=D_j^*+F_(j-1)+F_j. Since
rho<=4p/P, g(1-z)^P=1-o(1), we have p/4<=q<=p eventually and
P B q=o(1). For a specified offset at leg j the three disjoint
sources have total probability

    rho + 2 g (1-z)^P q = p.

The ordinary mark cannot occur with a marked one at this leg,
and the latter has mass p per offset. This proves exactly the
law of Section 2 across rows, even given A and the four linear
seeds. It does not assert independence across legs. Whenever
t0<=h, the assigned bits give the correct total and every kept
edge cancels. Put a=ceil(l/2). Failure t0>h implies t0>=a or
at least a unavailable pairs. The latter have independent
indicators of rate 1-(1-z)^2<=2z. Thus a sufficient charge is

    tau_dis = C [(4 exp(1) B p/a)^a + (2 exp(1) l z/a)^a].       (R1)

Both terms are negligible in N since a tends to infinity and
z=M^(-7/40+o(1)). The charge is once per link, not conditional
on any comparison succeeding.

## 4. Two different ordinary replacements

**Programming W_j before changing the response.** First draw
the potential edge proposal everywhere and the base proposals.
Use as exceptional set D all rows with t0>0 or a *potential*
edge, even if it would not survive. This choice is independent
of G and the latent marked lists. On D generate every E'_i
explicitly, along with assignments and kept edges. Off D all
ordinary lists are empty for any choice of E'_i. All E'_i
with i!=j can therefore be generated explicitly everywhere.
Off D, E'_j is still a fresh iid list and unneeded in every
other field. This is the reason to expose potential edges
in this direction, rather than condition on which ones survive.

Use the reverse offset change of Q82 Section 5 with D plus
earlier hits forced to zero, translating by the already drawn
E'_j entries on D, and by the known Z-part. On all remaining
rows the hazard is exactly p/(1-i p). The marked uniform
dense coefficients are fresh. This programs W_j given the
actual Y_j with all earlier switched legs and later ordinary
legs present. The latent marked draw on D is used to prepare
the ordinary data, not disclosed as a fresh decision sample's
errors. In the next, separate argument change the complete
marked draw and coefficients are available.

**After all argument changes.** Now sample in a different
order. Draw all E'_i and the base data and assignments, but
do **not** condition on any potential edge proposal. Those
coins are not retained except through (82.3). The forbidden
rows for every edge are exactly those with t0>0 or at least
one marked entry anywhere among the P lists. On other rows
the categorical law gives mass q for each edge and offset.
Thus Q82's reverse edge-offset scan applies with those rows
forbidden, using the same response at both incidences as
before. Keep all marked lists, including those on forbidden
rows. The same calculation would not work if the potential
edge set had been retained from the previous reduction.

For either direction, at a fixed scan step the forced set
prior to the current draw is independent of G and has
independent row indicators in the unconditional law. For
programming its expected size is at most (4+P+1)Mp by the
base union, potential edges and earlier offsets. For edge
replacement the corresponding bound is (4+2P)Mp by the
base union, marked reservations and earlier scan positions.
One may use throughout

    a0=k/2,   zeta_dis=(exp(1) (5+2P) M p/a0)^a0,
    eta_dis=B (eta1+2^(-k/2)+zeta_dis).                          (R2)

The hazard on the free rows is between alpha and 1/2 in
both scans. These bounds hold before conditioning on matrices
or selection. Other uses of the same G are regenerated as in
Section 1. In particular earlier programmed columns on another
leg use their own marked openings, not the current coefficient.

## 5. Forward sampling for the full disjoint switch

For the argument change at j the supplied E_j,E'_j must be
integrated into all other uses. The following explicit local
conditional draw suffices. Use it separately per row. Write
o for E_j (empty or a specified offset) and fix E'_j as
supplied. Other reservations start with independent Bernoulli(z)
bits; the nonempty labels are uniform offsets. Enumerate
the other reservation patterns and t0=0,...,B with their
product probabilities. This costs 2^(P-1) poly(B,P)=poly(N).
For each pattern let h be as above. The likelihood of any
**specified** nonempty o is

    2q                 if t0=0 and no reservations,
    t0/(2 B h)         if 1<=t0<=h and j's pair is available,
    0                  otherwise.

For o empty use one minus B times that likelihood. The first
case uses the two incident edges, the second the location
probability t0/B times 1/h times a fair bit. Multiply the
enumerated masses by this likelihood. As a check the total
given E'_j present is one at empty o; given E'_j absent it
is p/(1-z) at a specified point and (1-2z)/(1-z) at empty
o. The forbidden joint cases have zero mass and can use a
fixed default.

Given the selected pattern and count:

* With t0=0 and no reservations, use a fair incident edge at
  the required offset if o is present, otherwise the potential
  edge law conditioned on no incident edge. In all other cases
  potential edges are discarded and can be drawn freely.
* With a nonempty o from an assignment, take a uniform proposal
  subset of size t0 containing o, force o to j's pair and inject
  the rest uniformly into the other available pairs. With
  o empty the subset is uniform. If j's pair is available
  and 1<=t0<=h, the unused and used-with-zero cases have
  weights 1-t0/h and t0/(2h). In the latter case the assigned
  site is uniform on the subset. Otherwise retain the original
  assignment or truncation rule, as applicable.
* At each proposed offset use the original independent four
  error bits conditioned on a nonempty pattern. Set the fair
  bit of a pair involving j to give o when required; the
  actual correction is known. Its likelihood was 1/2 at fixed
  base data. All other pair bits are independent. This works
  also at h=0, where no division by h is evaluated.

The linear seeds remain independent; insert the sampled
draws in their original Q75 positions, and do the two
coefficient completions and all context regeneration of
Q82 lines 296-329. No ordinary decision sample enters this
conditional draw. The comparison sees both lists and the
public fields exactly as requested. All rational probabilities
above have poly(N) bit descriptions. Sequential interval
rounding as in Q82 gives total additional loss poly(N) 2^(-n^2)
over the complete compiler and its reductions.

After edge replacement the split is uniform for its actual
sum. Outside (R1) and the original T rank failure that sum is
Ybase. Pay for those events without conditioning on them.
The latent E'_i now have their original independent marginal
independent of the entire upstream draw. A uniform split of
the **true** Ybase, after this coupling, uses none of the
other label scheduling data. Thus simulation really does
have independent marked draws per leg and the gain proof
of Q82 applies unchanged. An analogue of (82.4) is

    a_link <= P(2 eta_dis + beta_dis) + tau_dis + tau_T.           (R3)

The modified allocation and latent lists are offline only.
No new flag, row set or field appears in the published
alphabet. Hence the same xi and outer terms as in Section 1
apply, conditional on the Section 2 issuer.

## 6. A positive issuer with a restricted gain guarantee

Here is an unconditional whole-publication equality for either
pair law, with an explicit range for proving utility. It can
use dense X. It does **not** give the gain proof at Q82's iid
matrix distribution.

Fix a public invertible R by R row transform Q with a poly(n)
five-state test of (Q^(-1))[i,j] given the two indices (the
first is an address and the second stored bits). Q and its
inverse are known design data, or one may take a specified
public rule with these bounds. Fix a capacity s. On input
(mu,e) compute the entire intended table Y=mu V+F_X(e)
offline. Consider the two **known** tables

    D_0=Q Y,     D_1=Q (Y+V).

Choose the smaller Hamming weight with ties to zero. Print
the chosen index nu and an increasing list of its nonzero
positions with s fixed slots, using enables. If both exceed
capacity print a common dummy. The reader returns

    nu V[i,t] + sum_(j,u listed) [u=t] (Q^(-1))[i,j].

The price is (1+s) poly(n), including the alternatives at
every printed bit, balanced equalities and whole parity.
Every comparison gives exactly the same Y, so **all** choices,
including overflow and ties, yield identical complete programs
even given both inputs, for every X,V. No test for membership
in a class or unknown coefficient computation is used.

For example, assume every column of Q has weight <=w and
every column of Q X has weight <=v. This is a sufficient
design regime, not an assumption on random matrices. Set

    s = w ceil(4 R B p) + v ceil(4 K B p).

In the marked draw D_1=Q X a'+Q b0'. The counts of present
top and bottom labels have means K B p and R B p. The
subset bound gives an overflow charge at most
(euler/4)^ceil(4 K B p)+(euler/4)^ceil(4 R B p), where
euler=exp(1). Outside overflow the output is exact. Thus
gain >=1 minus twice this charge at each such X. Both means
are exponential in n. A fixed power saving follows when

    w <= M^(1/5-epsilon),    v <= M^(41/120-epsilon)

for fixed epsilon>0, since K B p=M^(79/120+o(1)) and
R B p=M^(4/5+o(1)). One example uses Q the adjacent
difference with first row unchanged. Its inverse is prefix
sum, tested by j<=i. X may consist of K arbitrary long
binary step columns with <=v changes including the initial
bit, and can be dense at every row. The same proof allows
any fixed polynomial-in-n family of transforms by minimizing
over the family too, paying for the index and all options.

This establishes a protected issuer at the stated restricted
scope only. The disjoint transfer still uses iid matrices;
I have no deduction of the required gain for them from this
design regime. The first missing step in the unrestricted
route is the simultaneous short comparison and utility of
Section 2. No security tests were performed.
