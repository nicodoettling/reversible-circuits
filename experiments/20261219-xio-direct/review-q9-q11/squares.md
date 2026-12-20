# Q80-Q81: audit and an iid, symmetric square switch

20 December 2026. **Keep, conditional at internal proof level.**
[Checkpoint](squares-checkpoint.md). I find no blocking issue
in the [Q80](../quadratic-blocks.md) or [Q81](../single-squares.md)
reductions to their specified issuer tasks. Sections 3-7 below
give a smaller sufficient experiment: **both openings iid, with
exactly the same simple law of one optional point per square**,
fresh random A rather than a worst-case A, no specified fixed
mark list or forbidden-set input, and subpower rather than
inverse-polynomial gain. This is a new transfer, not a proof
that such a protected issuer exists.

Use the [December B](../plan.md) model, rightmost first, same
wires and complete publications. The inputs below are just the
two ordinary binary decision terms of Q81 with its enlarged
nonuniform poly(N) sizes. I use the forward forced-coordinate
calculation of [selector](../binary-route/selector.md) Section 1.
No security input on partially disclosed ordinary keys is used.
The [Q75](../open-cycle.md) postprocessing and separate ordinary
outer inputs are unchanged.

## 1. Audit of Q80

**Calculation and price.** With e12=e1+e2, expanding the
first two operands against the third gives a single e12 e3
term, in addition to the two mixed products and e4. No
independence between resulting errors is needed. A hit implies
at least one underlying proposal at that cell. Applying the
P-subset bound to 4B and B independent proposals respectively
and summing over blocks gives (80.2); n^2 grows sufficiently
fast to beat every fixed power of N. The honest and changed
publishers need only detect their **own** excessive lists.
The common good submeasures and the two complements have the
same respective masses, so a [0,1] acceptance gap on the
good submeasures loses at most tau upon restoring the complements,
not a conditional test involving the missing opening.

S=M^(1/9+o(1)), k=M^(4/9+o(1)), so k^2 and 2 P M/S each
fit exponent 8/9. In the expansion only the conjunction of
two public a bits at one address is needed per lifted term.
The two long scans are **whole** bit products joined at constant
copy cost, not one scan for each pair of possible flags.
Parity via controlled double transpositions and conversion to
a designated five-cycle work on all five points. The bound is
on options over all positions and is not the price of an
unspecified bank.

**Hybrid.** In an ordinary score experiment program W through
the fifth fresh stream, switch using the full five supplied
records, then change D4 only through Y and the score. This
gives the claimed factor 2(2 eta+beta+tau) for sign means.
It would not suffice to condition the D4 comparison on successful
ordinary lists; restore the actual marked law first. The
normal-gain criterion implies the marked one with slack, not
conversely for signed correlations.

For an actual row switch, the two differences and both adjacent
mask incidences are unconditionally distinct draw positions given
A. Adjacent uses of the same stream elsewhere must use the
same seed, including both its linear and noise components.
The public bank is recomputed using the resulting W at every
other row. The fifth stream in a programming step has no other
use until the next reduction. After the eight switches per
trial only target columns are needed from the changed row's
private streams. Thus a_star uses one ordinary comparison per
private variable, not per wire occurrence. In Q80 lines 202-205
read "public data" as the **upstream** public streams, pilots,
matrix and schedule only. The programmed W's are downstream
of Y: couple them *after* coupling Y. On unguarded positions
there is no parity constraint even if one of the branch tests
passes. The fixed product on both sources matches on each
guarded name, including names with multiple representatives.

**Pilots and gains.** If the joint mean of |c| is >=delta,
the fraction with |c|>=delta/2 is >=delta/(2-delta), hence
>=delta/2. Matrices having at least delta/4 such addresses
have mass >=delta/4. The estimate tail per address is at most
2 exp(-10^5 n^2/128) by the range-two inequality. Good
estimates retain all those addresses; every retained address
has |c|>=delta/4. An independent attempt has success probability
>=delta/8 eventually. The stated attempt count gives the
exp(-32 n^2) failure charge. Eligibility and first-success
selection are bounded postprocessing of independent **raw**
attempts; all ordinary comparisons draw A from their prescribed
law and regenerate the other seeds and estimation calls.

In the row-only error event, replace the q probes by value,
not retaining the corresponding seeds. Conditional on the
upstream streams other than q and on boundary data, leave q,
the splits and all marked and bank coins random. Expanding
each mean f in Walsh characters forces the eight character
sets to coincide and be inside the passing set where q=1.
The extra sign 2 q_m - 1 deletes all sets not containing m;
the probability for each remaining set is 2^(-|set|).
Even powers avoid cancellation. The singleton alone yields
>=(delta/8)^8/2 on a retained passing position, and off the
passing set the mean is zero. At threshold (delta/8)^8/4
and K as in Q75 the range-two tail exponent is at least
10^4 n^2/32 > 300 n^2. Coverage conditional on a large pilot
set in the ideal public-stream experiment uses |D|/(2J)
>=16 n^2; its eta changes were before conditioning. The
32-name bound and union over trials, rows and attempts give
the displayed rho_0 and final gap. The term 2 L I a_star
is before verification; neither endpoint fallback is run
inside these changes.

## 2. Audit of Q81

* The k0^2 tensor expansion and the 2k B offset columns give
  D=M^(11/12+o(1)); 2 C S = M^(23/24+o(1)) private flags.
  One whole parity, two scans and one product give the
  claimed literal bound. All widths, including C samples
  at dimension k, are polynomially related to N on the
  stated asymptotic range.
* At a fixed offset the previous occupied set is independent
  of the fresh matrix. The forced-coordinate proof uses a
  public right inverse on its own sampled submatrix except
  on a rank event of probability <=2^(-k/2). Uniformizing
  the offsets backwards removes later dependencies. At most
  k/4 initial forbidden squares leave k/4 proposals before a
  cap can matter, proving (81.2) with the given zeta. Read
  lines 139-144 with the additional condition that the current
  secret and current error draw are not used in that auxiliary
  data; independence of the matrix alone is not enough.
* B/sqrt(k0)=M^(-7/60+o(1)), so P=ceil(log2(n+2)) suffices
  for tau_0. The independent tapes of successive masks do not
  imply independence of their surviving lists. The present
  text's exclusion of all previously hit squares gives exactly
  the one-point property even at a cap. Before any one mask,
  more than k/4 forbidden squares forces one of the P+3
  streams to have at least the displayed a proposals. With
  (M/sqrt(k0))/a=M^(-1/30+o(1)), tau_1 is negligible even at
  the required polynomial multiplicities.
* Fix the pre-G data of one change, including the mask
  coefficients, not the splitting w_j. Each u_j is uniform
  by the fresh XOR fiber, even at P=2. The supplied u_j sets
  w_j, and one remaining w_i is fixed by all the others.
  Ebar_j was determined without G. Thus uniformity in fixed
  A,E in Section 2 is sufficient even with all other calls,
  seeds and pilots regenerated. In particular neither an
  argument change at a selected G nor a decision comparison
  with its unknown key attached is needed.
* Only after all argument changes replace the edge tables,
  decreasing j. At that time admissibility decisions for later
  masks are no longer used. The uniform path incidence law is
  uniform on the fiber of the total table. On truncation charge
  tau_0 **once**, then pass to a split of the true Y. This
  yields the stated a_call. Given A,G, averaging a uniform Y
  with a uniform split makes all P component tables iid uniform;
  they would not be independent at fixed Y. Independent marked
  calls give the P-th power identity. Jensen after absolute
  values gives d^P, which has log inverse O(log^2 n). The
  Q80 pilot uses simulated products, not individual absolute
  signs. The bounds on trials and on copies at the packed
  handoff are 2^o(n), with fixed public arity after padding.
  The original SC saving xi<gamma/2 and the separate outer
  qualifications follow conditionally, not from the unprotected
  literal cost.

## 3. New sufficient task: iid openings

Keep the Q81 definitions of S,B,C,k0,k,D,A,G,H and (81.1).
In this section let

    p = 1/sqrt(k0),    alpha = 1/sqrt(k),
    h0 = 1-(1-p)^4.

Each ordinary base stream still uses rate p. Allow **any**
explicit dyadic d>=2^(-o(n)) in (0,1] and take an even P=2l
with l tending to infinity, l<=poly(n) and P log2(1/d)=o(n).
For example take

    l = max(2, floor(sqrt(n / (1 + ceil(log2(1/d)))))).

Use delta=d^P, M as in Q81 with this delta. The sizes are
unchanged up to 2^o(n). All claims below are for sufficiently
large n, when B p=o(1) and P B p=o(1).

**One law N.** Independently in each square, choose no point
with probability 1-Bp, and each individual offset with
probability p. This uses exactly bounded fair bits: pick a
uniform label among 1/p, designating the first B as offsets.
No cap or ordering input occurs in the local task.

Draw A,G honestly and independently. Draw **iid**

    (u,E), (v,E') from uniform F2^D times N,
    W = H(u+v)+E+E'.

All draws before defining W are independent. Require Q81's
full comparison of (0,u,E) and (1,v,E') on this one law at
gap beta_iid, including **both** arguments, matrices, W
and public bank coins. In the gain experiment use Q81's test
with E' from N, and require the marked average absolute
singleton >=d. Programs, price and the fact that the publisher
only gets one opening are unchanged. This is a sufficient
alternate algorithmic target on unrestricted inputs. It does
not follow by simply averaging the old comparison, since the
marked law has changed.

## 4. One comparison for optional uniform offsets

The following consequence of the Q81 ordinary term will also
be used inside a cycle. On each square put a single proposed
event uniformly over a list of positions, or none. Implement
by a fixed scan with hazards q/(1-i q) at position i, starting
at 0, on a square not already occupied. This realizes mass q
at each position because the probability of reaching it is
1-i q. All choices are independent across squares. Later we
will scan P B positions, ordered first by edge, then by offset.

At any one position, conditional on earlier events, the fresh
column of C noise bits is zero on the occupied squares and iid
of a specified rate h in [alpha,1/2] elsewhere. For <=k/2
occupied squares and independently uniform current G_t and
coefficient block, the forced-coordinate comparison costs
eta1+2^(-k/2): after its construction add independent bits
of rate (h-alpha)/(1-2 alpha) outside the occupied set, zero
inside. This adjusts the honest law exactly in the ideal
calculation and preserves the uniform law. When the bound on
the occupied count fails charge its **unconditional**
probability. At a given edge the offset order visits each
G_t just once. The same matrices may occur elsewhere with
other independent coefficient blocks and separately generated
data. Regenerate those uses on the supplied matrices.

In particular for H v + E' with E' from N, take q=p, B scan
positions. The extra linear/tensor part is a known translation
in this reduction. Replacing the offset outputs in decreasing
order gives uniform. The charge below covers this operation
and each edge replacement of Section 5:

    a = k/2,       zeta = (exp(1) (4+P) M p / a)^a,
    eta_sq = B (eta1 + 2^(-k/2) + zeta).                         (S1)

Indeed at every step the occupied squares are independent
indicators before hybridization, of mean sum <=(4+P) M p
in both applications below. The probability of >=a of them
is bounded by the subset sum <=zeta. Since M p/k =
M^(-1/30+o(1)), this is negligible in N. Do not condition
the final programs on any such count passing. An absolute
bound of one on a bad branch suffices.

## 5. Paired shares and cyclic masks

Use one actual Q81 four-stream link, with the same w and
E_base as in its (81.3). The following procedure is local to
that link and row, with all shares issued independently given
their own inputs and public data.

**Pair off proposed sites.** At an offset declare a proposal
if any of its four base errors is one. Within a square the
union set U has iid indicators of rate h0, independently
between squares, before any conditioning. Let T=|U|. Mark
the square occupied if T>0, whether or not its actual
correction bits are one. For 1<=T<=l, assign its T offsets
uniformly injectively to l pairs of share slots. At each
assigned site with pair (2i-1,2i) put its correction bits

    b,   b + E_base(m),

with b a fresh fair bit per assigned site. All other base
share bits are zero. Write D_j for the resulting lists.
For T>l put all base shares zero in this square, retaining
occupation. The total probability of any truncation in
this call is at most

    tau = C (4 exp(1) B p / l)^l.                                 (S2)

Each nontruncated correction is exactly shared because its
support lies in U. Each D_j has at most one hit per square.
Importantly **either** selected bit in a pair is fair even
given the entire base data and assignment. This is why the
union of proposals, not the support after cancellation, is
used. No claim is made about independence of the two bits.

**Equalize the rates.** Write

    g = Pr[T=0] = (1-h0)^B,
    rho = E[T 1_(T<=l)]/(P B),      q = (p-rho)/(2g).

These numbers depend only on public parameters. For fixed
j, at a particular offset the D_j probability is rho:
conditional on T in [1,l] use T/B for location, 1/l for
the pair and 1/2 for the bit. We have rho<=4p/P, g=1-o(1),
hence p/4<=q<=p eventually and P B q=o(1). In particular
all scan hazards in Section 4 are between alpha and 1/2.

Put the P slots on a cycle, edge j from j to j+1 modulo P.
Only on **empty** squares draw one edge-offset pair, giving
each of the P B choices mass q and none the remaining mass.
Write Z_j for that edge's list. These choices are independent
over squares, and can equivalently be generated by the scan
in Section 4. Define with cyclic indices

    Ebar_j = D_j + Z_(j-1) + Z_j.

There is never a double hit in a slot of one square; at most
one edge was selected. Each leg sees exactly two possible
incident edges, including at the former ends of the path.
The probability at any fixed offset is rho+2 g q=p.
Conditional even on A and the base linear seeds, Ebar_j
therefore has law N: given all base tapes, the fair bits
remove dependence on E_base for this one list, and the
union sets and pair assignments factor across squares.
The P lists jointly need not be independent.

**Coefficient shares.** Generate w_j uniformly subject to
XOR_j w_j=w, and independent uniform r_j in F2^D on all P
edges. Use

    u_j=w_j+r_(j-1)+r_j,     T_j=H r_j+Z_j,
    Y_j=H w_j+D_j+T_(j-1)+T_j=H u_j+Ebar_j.                       (S3)

Overloading T for the per-square count above does not denote
an edge table there. The term u_j is uniform even at fixed
base and edge data by the independent w_j split. On no
truncation the sum of (S3) is the original Y, including
the two wrap incidences of the closing edge. The rank or
independence of H is irrelevant to this identity.

## 6. Forward completion at the changed call

It is **not** enough just to know the two displayed marginals.
Here is a forward generator of the whole conditional draw given
the iid comparison's supplied E=Ebar_j, for any fixed j. It uses
no other private information from either opening.

Draw the base linear seeds independently. In each square, denote
the supplied list entry by o (empty or an offset). Draw T by
reweighting its public binomial(B,h0) masses by the following
likelihood of this o:

    T                 o a specified offset           o empty
    0                         2q                       1-2Bq
    1,...,l                   T/(P B)                  1-T/P
    >l                        0                        1.

Normalize by p or 1-Bp respectively. All positive-mass cases
have these exact normalizers, including the truncated branch.

* At T=0 and o present choose a fair one of the two incident
  edges at o. At o empty use the original categorical law
  restricted to no incident edge. No base errors occur here.
* At 1<=T<=l and o present take a uniform T-subset containing o.
  Assign o to j's pair and the remaining offsets uniformly
  injectively to other pairs. At o empty take a uniform
  T-subset. Choose whether the pair was unused or was used
  with a zero at j in proportion 1-T/l versus T/(2l).
  If used, its site is uniform on the subset. Complete the
  remaining assignments uniformly without replacement.
* At T>l use a uniform subset of size T and the truncation
  convention. For all T>0, no cycle edge is used here.
  At each proposed offset draw its four error bits by the
  original 16-point product law restricted to a nonzero
  pattern; elsewhere all four are zero. For an assigned
  pair involving j, choose b to force the supplied bit in
  that leg, using the now known E_base(m) if it is the second
  leg. All other b's are fresh. This conditioning does not
  bias the four error bits, because either selected component
  of the pair was individually fair at fixed original data.

Draw the edge coefficients independently. Set
w_j=u+r_(j-1)+r_j from the supplied first coefficient; draw
all remaining shares on the required XOR fiber, with the last
determined. The supplied v,E' and W are then exactly the
marked opening and programmed column at j. Generate every
other occurrence of the four supplied-by-construction base
streams, including group or public uses and both mask
incidences, with those very draws. Reuse A,G and all common
bank coins, regenerate the pilots, previously simulated
responses from their actual target columns and every other
row using the same programmed W. Any raw error sampling tapes
needed beyond the individual bits can be drawn by their
ordinary conditional interval law; they are not needed by
the local application itself. Nothing in this sampling rule
is selected by an acceptance test on a stream, matrix,
coefficient or bank. These are direct probabilities on the
compiler's own discrete coins, with no inference about any
ordinary decision sample.

This constructs the exact comparison context for each fixed j
in the ideal finite distributions. It is valid at an **average**
beta_iid because A,E have their true prescribed marginal.
No prior argument switch is required to succeed, and no
conditional comparison gap is demanded. Where an ordinary
programming change needs Hv+E' uniformized, use (S1) before
the argument change, with no other use of v,E'. The supplied
v,E' are available in the separate full-publication change.

## 7. After switching and pricing

After all P switches of the link, no ordinary u_j or Ebar_j
is retained except through (S3). Replace the P edge tables
T_j in reverse order of j, and within each in reverse offset
order. Earlier occupancies come from base proposals and preceding
edges and offsets **only**. Their indicators at different
squares are independent in the pre-replacement sampling law,
with probability at most 4 B p + P B q, proving the mean
bound used in (S1). A later uniform edge has no dependence on
the selected edge's proposal. When embedding one offset, the
other edge coefficients and all other independent local data
can be generated on the supplied G_t. In particular use the
same newly produced T_j at **both** incidences. Once more,
the current coefficient block and error vector are not needed
in the surrounding calculation. This proves one (S1) charge
per edge, without requiring the final assignment of masks
conditional on a particular slot's success.

The cyclic incidence map on binary M-bit tables has kernel
the tuples constant around the cycle and image all zero-sum
tuples. Thus adding its output to fixed base shares gives
a uniform split of their sum, not a path bijection but the
same split distribution. Pay (S2) once to use the true Y.
The analogue of Q81's one-call cost is

    a_new <= P (2 eta_sq + beta_iid) + tau                        (S4)

in the ideal arithmetic. This is a true column-only sampler
after the changes: draw a uniform split of Y and independently
issue each marked share with fresh v,E' from the iid law.
The same reasoning applies to a whole row since all base
stream positions are used consistently.

All the ideal laws can be implemented with bounded fair tapes
up to an additive poly(N) 2^(-n^2) term in (S4) and the final
bounds. The ordinary rate p and N themselves are dyadic.
The binomial masses, g, rho, q, hazards, finite conditionals
and subset draws have rational descriptions of poly(N) bit
length. Use successive interval choices (for a subset use
sequential selection of distinct positions), rounding cumulative
probabilities on a grid with n^2 plus the ceiling log of the
number of choices at that draw. The conditional TV per draw is
<=2^(-n^2) on every common prefix. Couple until first mismatch
and sum over the bounded polynomial number of draws, including
the reductions. No rejection loop or efficient sampling of
a computationally conditioned distribution is invoked.

As in Q81 Section 6, the singleton of the mean sign product
for this simulated link at fixed A,G is the P-th power of the
single marked coefficient. Its absolute average is >=d^P by
Jensen. Feed delta=d^P and (S4) into Q80 with a_star replaced
by 8 F K a_new + (5 T V+8 F K) eta0. P increases slowly
enough that M=J 2^o(n), K=2^o(n), and (S2) is negligible in
N: log2(Bp)=-(7/60)b+O(1) and l tends to infinity. In
particular **no fixed polynomial lower bound in n on d is
necessary**. The pair assignments, cycle edge schedule and
all sampling data are offline. Each issued slot still has
just one product L[z,x] R[z,y] and the same H and W syntax
as (81.1). Charge P copies of the issuer plus the constant
whole-product conversions and parity. There is no new
per-address field, and the same strict xi<gamma/2 scalar
price applies. The gap, verification and outer terms are those
of Q80 with these substitutions.

**Scope.** This implements all surrounding generation, public
mask replacement and contextual comparison reductions, not
the private iid square switch itself. In particular, iid
openings have exchangeable marginals, but a test gets their
ordered pair. Merely printing the supplied opening does not
follow from any symmetry in this calculation.
