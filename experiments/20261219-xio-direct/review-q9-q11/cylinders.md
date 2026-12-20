# Q32 review and a weak product criterion on the full table

20 December 2026. **Keep; unconditional, restricted, author argument.**
[December B](../plan.md), [Q32](../fixed-subcubes.md). No blocking error
found in Q32 (audit in Section 7). The new result uses only known
Boolean tables. In particular no protocol, factor, coefficient, circuit
cut, or favorable set of live coordinates is an input to the compiler.

One application is **arbitrary linear-size Boolean formulas over the
full binary basis**, separately for each output bit in each direction,
with any fixed linear coefficient. Another allows polynomial-size
computations in overlapping sets of nearly all the inputs, with a
small interface between them. The different sets need not fit any
common two-way input partition. The main idea is to turn weak
correlation with *products* into explicitly selectable votes made
of much smaller tables. The products need not even be the same on
different test subsets.

## 1. Statement

Fix an integer k>=1 and rational 0<delta<=1. A cylinder sign on n
bits is an arbitrary function into {-1,1} independent of at least
delta n input positions. The other positions have no complexity
restriction. An atom is the product of k cylinder signs. Each factor
may omit a different set, and these sets may change from atom to
atom. Pad with ones. Put

    gamma = delta / (k 2^(k+24)),    g=floor(gamma n),
    N=2^n,       W=2^g,       E=N/2^(8g),       q=2^(-floor(g/2)).

Use the permutation P of any positive n-wire NOT/CNOT/Toffoli word of
length <=s(n), any fixed polynomial, rightmost acts first. Work in
both directions. In each, take the signs sigma=(-1)^f of the n output
bits or of any basis of their linear combinations. For each sign any
one of the following suffices for sufficiently large n:

1. **Weak prediction.** On every subset of exactly E inputs there
   exists an atom with average sigma times atom >=q on that subset.
   This is accuracy >=1/2+q/2. Only the existence of a possibly
   different atom on each subset is needed.
2. **Normalized threshold.** A real combination of atoms of total
   absolute coefficient mass <=W, multiplied by sigma, is >=1
   except on <=E inputs. No limit on the number of terms is needed.

**Conclusion.** Deterministic bounded poly(N,s) compilation with
identical complete words on equivalent descriptions with qualifying
endpoints, eventual common length 2^floor((1-gamma/64)n), no extra
wires, correct on every input and tape. This is comparison B with
gap zero, including any number of fresh calls. Finite conventions and
the fallback outside this class are Q32's; no comparison claim outside.

We prove 1 implies 2, then supply the actual issuer for 2. In
particular condition 1 is on the **full table**, not on the much
smaller subcubes that will be used. No assertion that uniform bias
on the full table alone suffices.

## 2. Two elementary weighting facts

**Capped votes.** On a set of size D<=N, fix an integer 1<=s0<=D.
Suppose for every distribution p capped by 1/s0 there is a sign A
with sum p_i h_i >=nu, where h_i=sigma_i A_i and 0<nu<=1. Then
an odd T in [64(n+1)/nu^2,64(n+1)/nu^2+2] such votes can be chosen
so their average has signed margin >=nu/4 except at <s0 points.

Start uniform. Select a qualifying sign and update

    u_i=p_i(1-lambda h_i),   lambda=nu/4,
    p'_i=min(1/s0,C u_i),    sum p'_i=1.

Scale proportionally, saturating the largest entries as necessary.
For any comparator v with the same cap, relative entropy satisfies

    D(v||p') - D(v||p)
       <= lambda sum v_i h_i + lambda^2 - lambda nu .

Indeed log(p'_i/(u_i/sum u)) is constant off saturation and no
higher on saturated entries, where v_i<=p'_i. Its v-average is at
least its p'-average, which is nonnegative. Now use log(1-x)<=-x
for normalization and -log(1-x)<=x+x^2 for |x|<=1/2. If s0 points
finished below the margin, take v uniform on them. Summation gives
an entropy decrease >=T nu^2/8, exceeding the initial log D. This
proves the claim. With dyadic nu the update uses exact rational
arithmetic: maintain integer numerators under one denominator,
multiply by the numerator factors of 1 +/- lambda, and take as
new denominator s0 times the sum of remaining numerators off
saturation. Multiply those numerators by s0 minus the number
saturated. When s0=D simply use the uniform distribution. Bit
growth per step is O(log N + log(1/nu)) for the powers of two here.

**From subsets to capped distributions.** Under condition 1 take
s0=E, D=N. For any p under this cap, include inputs independently
with probabilities E p_i. With positive probability, the size is
within q E/8 of E and, simultaneously for every atom, its signed
sum is within q E/8 of E times its p-average. Indeed the log of the
number of atoms is at most

    O(k (n + 2^((1-delta)n))).

Choose omitted coordinates, then list a shorter truth table. Each
failure probability is <=2 exp(-Omega(q^2 E^2/N)) by the bounded
independent sum bound (expand the generating function for centered
summands of absolute value <=1 at |t|<=1, then take t of order
q E/N). Here q^2 E^2/N >= N 2^(-17g), dominating that log.
Correct the size to exactly E by adding or deleting <=q E/8 inputs;
this changes every signed sum by at most that amount. Condition 1
therefore gives p-correlation >=q/2. Apply capped votes with nu=q/2,
and scale the resulting average by 4/nu<=W eventually. This proves
condition 2. This first weighting argument is for existence only:
the algorithm never enumerates the doubly exponential atom class.

## 3. Choosing a common live subset

Set z=floor(n/3), D=2^z and t=floor(delta n/(16k)). We show that
in each direction a single coordinate z-subset S works for the
chosen n threshold representations. A uniform S retains at least
delta n/8 omitted positions of a fixed factor except with probability
<=2^(-delta n/512) eventually. For example first include each bit
independently with probability z/n, then condition on size z at
cost <=n+1 since it is a mode. Before conditioning the mean on any
fixed omitted set of size u is >=u/4. Use the same centered
generating-function bound as in Q32 at negative parameter -1/16
for a u/8 deviation: the failure bound is exp(-u/256).

Call an atom bad if some factor fails. In expectation the **sum
of absolute masses** of bad atoms over the n bits is bounded by

    n k W 2^(-delta n/512) < 1/4 .

Fix an S with total bad mass <=1/4. Removing these terms reduces
each good-point margin by at most 1/4, no matter how many terms
occur. On every coset of S each surviving atom has k disjoint
blocks of t live coordinates, factor i independent of block i:
choose greedily since k t<=delta n/16. The blocks may be different
for every atom. There is no disjointness requirement on the original
omitted sets or on the sets of coordinates the factors actually read.

For a fixed bit call a coset bad if it contains >D 2^(-4g) exceptional
points for condition 2. Their fraction is <=2^(-4g). On every other
coset, under **any** probability distribution p capped by 2^g/D, the
signed average of the surviving combination is at least

    (3/4)(1-2^(-3g)) - W 2^(-3g) >= 1/2

eventually. Absorb negative coefficients by sign reversal. At least
one surviving atom therefore has correlation >=1/(2W) under p.
No supplied description of S, a good coset, or the atom is needed.

## 4. Explicit votes from the labeled subcube

Here is the constructive step. On a given z-bit table and capped p
put F(x)=D 2^(-g) p_x sigma(x), so |F|<=1. Suppose the correlation
conclusion of Section 3 holds. Write x=(x_1,...,x_k,w) using the
disjoint blocks of a qualifying atom; w denotes the remaining bits.
Uniform expectation of F times that atom is >=2^(-2g-1).

For independent uniform replacement blocks y_1,...,y_k let x^J
replace x_i by y_i for i in J, leaving w fixed. Then

    E_(x,y) product_(J subset [k]) F(x^J)
        >= (2^(-2g-1))^(2^k).                                    (C1)

To see this successively square the correlation. At step i the
product of copies of factor i is independent of x_i. Hold all
variables but x_i fixed inside an inner average and apply
Cauchy-Schwarz to the outside average, dropping that factor of
absolute value one. Expanding the inner square introduces y_i
and doubles the copies of F and all remaining factors. After k
steps every factor has disappeared. This proof includes the common
w; it is not resampled between copies.

Enumerate **all ordered choices of disjoint blocks** and all anchors
y. For fixed blocks and anchor, for each nonempty J use a sign
lookup on the z-|J|t other bits. Initially envisage its entries
independent with means F(x^J), with distinct randomness for distinct
J. Take the product of the 2^k-1 lookup signs as the candidate vote.
The expected p-correlation is

    2^g E_x product_(J subset [k]) F(x^J).

Even when arguments coincide, different J use separate tables.
Choose each sign deterministically in turn to maximize conditional
expected correlation, using a fixed order and ties. This is just
a scan of the p-weighted sum with chosen signs and remaining means;
no search over sign tables. Take the best actual vote over all
blocks and anchors. By (C1) its correlation is at least

    nu = 2^(-3g 2^k)                                              (C2)

for g>=1. Every vote costs poly_k(n) 2^(z-t) whole-product letters:
ordinary equality tests for lookup addresses, XOR of disjoint hits,
then XOR across the sign tables. All signs encode Boolean exponents,
with the identity or prescribed 5-cycle on all five states.

This is also a separate local criterion: it is enough on good slices
that every distribution capped by 2^g/D has one such product with
correlation >=1/(2W), even with no common global threshold. Conversely
the global statements do not need this on every slice.

## 5. Price and comparison

Try every S and, independently per coset, every nonzero output
mask. For each run capped votes with s0=D 2^(-g), nu as in (C2)
and the explicit procedure above. If a round cannot reach nu,
use a full lookup instead. Otherwise take majority and correct
all disagreements by sorted point tests, also allowing a full
lookup when cheaper. The number of trials of blocks and anchors
per round is at most (k+1)^z 2^(kt); the number of weights, sign
entries, rounds and all bit lengths are poly(N) at fixed k,delta.
In particular there are no random choices or real-arithmetic
oracles. Off the good cosets the lookup cap always works.

On good cosets the correction costs poly(n) 2^(z-g). There are
T=O(n/nu^2) votes. Carry-save addition and parallel final carries
as in [Q22 Section 3](../threshold-layers.md) give fan-in-two
depth <=64 log2(T+2)+O(log log(T+2)) above them. Thus even with
4^depth expansion the majority costs at most

    2^(z-t + 768 g 2^k + O_k(log n)) <= poly_k(n) 2^(z-g).

Here t>=2^20 2^k gamma n - 1. The very small fixed gamma is to
pay for literal copies, not just the number of distinct tables.

Take a minimum-total-price independent basis per coset by adding
the cheapest independent masks in turn. This greedy rule is optimal:
exchange the new mask into a minimum completion, removing a no
cheaper mask outside the previous span. Recover the n bits by XOR.
For the witness S the n original witness masks suffice to bound
the sum, with each paying for full tables on at most 2^(-4g) of
the cosets. Thus the sum including counts is poly(n) 2^(n-g).
Take the cheapest S with fixed ties in each direction. Verify
the whole programs. Q32 (32.1) holds at eta=gamma, since the
floor in g loses at most a factor two. Q32 gives the stated
result with the eventual public padding, direct verified fallback,
fixed finite enumeration and n=0,1 conventions there. The runtime
is polynomial in N and the input bound, not in n alone.

## 6. Applications independent of the votes

**Small interfaces, overlapping input sets.** For one scalar bit,
allow a deterministic computation with at most 2^g possible transcripts
(e.g. a fixed g bits, public within this computation, not printed).
Conditional on
the transcript, consistency is the conjunction of k tests, each
omitting >=delta n coordinates. The output sign must be a transcript
constant or a function that can be included in one test without
shrinking its omission below the bound. There must be exactly one
consistent transcript per input. Sum the signed consistency products
over transcripts. A factor taking values in [-1,1], e.g. a signed
indicator, is a convex combination of sign functions on the same
arguments (choose each sign with that mean). Thus this has mass
<=2^g and margin one. This includes k-party protocols in which
each party is missing its own linear-size set of inputs, with the
parties seeing **overlapping** coordinates; apply the transcript
tests on each party's local view. It also permits different omissions
at different transcripts under the displayed consistency condition.

For a circuit, one can guess the values of <=g designated gates.
After replacing their uses by the guesses, test each designated
gate's defining equation and read the output. If these tests and
output can be grouped into k families, each family jointly missing
>=delta n input positions, the same result holds. Acyclic order
proves uniqueness. The remaining computations may have unrestricted
polynomial size and depth. No such grouping is sought in compilation.

**Linear formulas without a common partition.** Fix C>=1. A binary
Boolean formula with <=C n input occurrences, arbitrary truth tables,
constants and unary operations, has such a decomposition with
delta=1/2, k=ceil(4C)+2. Count current individual input occurrences
as leaves of weight one and all constants or previously cut values
as zero. While the remaining weight is >n/2, descend to a minimal
subtree of weight >n/4; its children have weights <=n/4, so it
has weight <=n/2. Cut its output and replace it by a guessed bit.
Each step removes >n/4 occurrences. At most ceil(4C) guesses suffice,
and the final root and every cut definition use <=n/2 actual input
occurrences in addition to guesses. There is no requirement that
repeated occurrences be in the same piece. This holds separately
for all requested bits of both directions, for every fixed C,
not just a sufficiently small gate coefficient. One can further
take a threshold of any such signs with total normalized mass
<=2^(g-ceil(4C)), since expanding the guessed bits multiplies
mass by at most 2^ceil(4C).

**Circuits with arbitrary sharing inside the pieces.** With the same
C,delta,k consider any acyclic fan-in <=2 scalar circuit. Count only
the occurrences of raw input wires as gate arguments, with multiplicity,
and assume <=C n. Form the undirected graph on **internal gates only**,
omitting raw input vertices. It suffices that this graph have a tree
decomposition of width w with

    2 ceil(4C) (w+1) <= g .                                       (C3)

In particular w=o(n) works. There is no bound here on the number of
internal gates or paths except the intended polynomial circuit setting.
The same variable can occur in many pieces. This differs from a
separator requiring a single allocation of each input variable.

To prove it, charge each input occurrence to a chosen bag containing
its gate. Root the decomposition tree. In the remaining tree, as
long as total charge exceeds n/4, mark a deepest node whose subtree
charge exceeds n/4 and remove that subtree from the accounting.
Each step pays >n/4, so at most ceil(4C) bags are marked. Deleting
just the marked nodes leaves tree components of charge <=n/4:
at removal each still-attached child subtree has at most that much,
and previously separated pieces cannot reconnect. Delete the gates
in the marked bags. Each remaining circuit component uses at most
n/4 raw input occurrences: the bags containing any remaining gate
are connected and avoid the marks, and adjacent gates share a bag.

As transcript take **both arguments** (as applicable) of every
deleted gate, using at most g bits by (C3). Its output is now a
constant given the transcript. Evaluate the remaining components
with these constants and test every guessed argument in the
component that supplied it. Arguments supplied directly by raw
inputs give separate one-occurrence tests; arguments supplied by
deleted gates or constants give constant tests. Include the
output sign in its supplying component or as a constant. A scalar
output that is a raw bit needs no decomposition. Topological order
gives existence and uniqueness of the consistent transcript.
The pieces have weight <=n/4 apiece and total weight <=C n in
raw occurrences. Group consecutive pieces until reaching n/4,
then restart; each group uses <=n/2 inputs and there are at most
ceil(4C)+1 groups including the last. This supplies the k tests.
Thus, for example, **linear-size bounded-fan-in circuits of
sublinear internal treewidth**, even with shared gates, work
separately in each bit and direction. Polynomial-size circuits
with the stated input-occurrence bound also qualify under (C3).

**A different family.** An oblivious branching program with <=C n
input probes (arbitrary order and repetitions) and width 2^o(n)
qualifies. Break the schedule into a constant number of intervals
each reading <=floor(n/2) positions, and guess states at the cuts.
Each interval tests its own transition using only its queried
positions; the last computes the output. The guessed bits total
o(n) and hence fit g for a sufficiently large fixed k. More generally
each interval may compute an arbitrary transition on its available
inputs. Neither the schedule nor the transition tables are supplied.

These are sufficient conditions on endpoints with polynomial NCT
spellings; we do not require realizability by short NCT words of
every abstract example. The main gap for unrestricted words is a
full-table weak correlation guarantee or another way to synthesize
the slice programs. Arbitrary fan-out does not turn a linear circuit
into a linear formula. An ordinary adaptive path of C n probes also
does not imply a fixed omitted set for an interval.

## 7. Q32 audit

Checked SHA-256
434e58e349e30f85b5c0ef779d412254059714b177ed30275b1444c29705f663.
Rechecked P7 Sections 3-6, publisher/charts-v1.md in the uncommitted
campaign/xio-pairing-free-20261219 base 1172f72 from the plan,
SHA-256 cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.
No outside publication claim is used.

* **Q32:56-108.** Invertibility is rewarded by the objective, not
  conditioned on in (32.2). For each side exposing the restricted
  columns first gives completion product over remaining dimensions,
  >=1/4. The independent biases give the exact single-record law
  even on singular maps. Prefix and suffix in the main address
  contain the entire designated V on at least one side; this also
  holds at the shorter transition length m-1. Thus the exceptional
  pair contribution to the variance is <=2u 2^(z-h), using the
  larger dimension. No joint-uniform claim on exceptional pairs.
* **Lines 112-164.** A new difference outside S plus the prior span
  admits arbitrary perturbations fixing that span and S. For the
  other extensions independence of the differences still allows
  any perturbation in V by a linear functional vanishing on the
  prior span. Conditioning on the full previously exposed vectors
  preserves independence of the two maps. The number of exceptional
  choices is <=2^(1+z+d); with fixed d, the exponent in (32.3)
  saves at least d eta n/32-O_eta(1) against n. At the final
  extension at most K records are excluded by the two affine spans.
  The conditional expectations use whole columns in the prescribed
  basis; no rank formula for dependent partial restricted columns
  is needed beyond assigning invertibility probability zero.
* **Lines 168-216.** The selected h by z submatrix has a left
  inverse even for the more constrained end sorts. Keep all
  consistency equations on proposed addresses. A parity for one
  tag sums one contribution per coset, not one per completion of
  h-z slack bits. The projections isolate a point of the symmetric
  difference using <=K coordinates. Deduplication occurs before
  ranking. As a wording precaution: at end sorts keep the original
  slot labels and compare in retained-first order, **not** by
  suppressing a label that fails deletion. The temporary pins
  specialize those same comparisons at all eight patterns. P7
  explicitly uses this convention.
* **Lines 218-263.** Deletions add across all boundaries with the
  factor m+1, harmless inside poly(n). P7's two pile actions use
  only the true offsets and the discrepancy bound, so the modified
  affine chart law suffices. The correction is on an even residual.
  The b/2 saving is eta n/32 up to rounding; both other terms save
  more. In the optional private variant compare a totalized
  pre-fallback result once per generation, not once per occurrence;
  the endpoint-only 2 rho charge is correct with the stated joint
  verification guarantee.
* **Lines 265-314.** Fixing the other coordinates takes a submatrix,
  and testing all subsets and scalar masks is polynomial in N.
  The simultaneous coordinate sampling tail works with size z
  conditioning at a mode and the stated slack. The display for
  zero rank should be read with the stated constant convention.
  No hidden common partition is needed.
