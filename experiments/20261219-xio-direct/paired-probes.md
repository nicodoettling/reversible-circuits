# Q73. Plain equality, learned by two correlated probes

20 December 2026. **Author proof of a conditional reduction** for
[December B](plan.md). The target bit is just

    Y(s,t)_m = 1[ Z(s)_m = Z(t)_m ]                              (73.1)

for two independent keys of the **same** five-color generator. No
swap, product of secret permutations, address translation, literal
or private affine action appears in the predicate. The column
length can be fixed in advance. The utility need only be positive
on average. The generator is specified below using one ordinary
generator, without a locality input. This is a different sufficient
task from [Q72](five-labels.md), not a claim about a publisher for
all choices of five-color generator. No issuer is constructed here.

The main step is to compare two hidden colors by correlating two
readings against correlated *private* probes. In general the answer
at one address can depend on the entire column. Conditioning the
probes to agree just at a desired address would require one
publication per address. Instead share them on a sparse random
set, using the same two publications at many addresses. A second
moment calculation isolates the intended signal even for nonlocal
answers. The probes will also implement either choice of a
controlled gate without computing either choice inside (73.1).

## 1. Precisely what is missing

Use Q72's scalar parameters N,n,h,b,I,J and ordinary binary pad R;
fix an explicit dyadic delta in (0,1], delta >= 2^(-o(n)). Let

    M = 2^ceil(log2(256 J n^2/delta)),
    H = 2^ceil(log2(4096/delta^2)).

Pad and stream lengths are now M. Addresses m are log2 M bits.
Let G be any ordinary generator of M five-color symbols (for
example Q72's Z at this length). Write eps_G and eps_R for the
ordinary gaps to independent uniform cells at enlarged nonuniform
poly(N) size; both should be negligible in N. Use independent seeds.
One new key s contains

* a uniform affine bit a on addresses over F2, including its constant;
* an independent uniform affine log2 H-bit map d, also with constants;
* four independent pairs (pi_ce,r_ce), c,e in {0,1}, each a uniform
  permutation of five colors and a G seed.

Define

    q_s(m) = (a(m), 1[d(m)=0]),
    Z(s)_m = pi_q ( G(r_q)_m ),      q=q_s(m).

When only Z values are used, replacing the four independent G
tables makes Z iid uniform even conditional on the maps and
permutations. The affine maps have independent uniform values at
any two different points, by the two independent augmented rows.
Use ideal permutations in the proof and n^2-bit reductions as in
Q72 with total rounding cost poly(N) 2^(-n^2). As in Q72, reductions
needing extra independent finite choices can round them too.

Seek O(W;s,t), Mkd(W;u) with exactly Q72 Section 1's publication,
bank, test A and comparison requirements at length M. In particular:

1. At independent uniform W,s,t,m and fresh coins require

       E A_m(O(W;s,t)) (5 Y(s,t)_m-1) >= delta.

2. At independent keys s,t,u with W=Y(s,t) XOR R(u), compare
   complete O and Mkd outputs given W,s,t,u, gap beta negligible
   in N. Mkd sees neither ordinary key nor a, d or any gate.
   Only W and fresh public bank coins can enter the common bank.
   The reader is one fixed binary test of the product on five
   states. Count all packed control options, at most
   M^(1-gamma) 2^o(n), fixed 0<gamma<1.

No independence of answers on different addresses is required.
No special correctness at a programmed column is required.

## 2. Selecting addresses before issuing the real programs

For each m let g_m be the expectation in item 1 at that address.
At least a delta/8 fraction have g_m >= delta/2, by the upper
bound 4. Use ceil(10^5 n^2/delta^2) independent item 1 samples,
each evaluated at every address. Retain the addresses whose
sample mean is at least 3 delta/8. By Hoeffding for range five,
except with probability <=2 M exp(-100 n^2) the retained set D
has size >= delta M/8 and g_m >= delta/4 throughout D. This is
a bounded generation-time calculation independent of all sources
and real coins.

For a marked call define F_m(y) to be its mean answer at m when
W=y XOR R(u), averaging over u and all fresh bank and call coins.
Let mu_c(m) be the conditional mean of F_m(Y) at Y_m=c when Y is
iid Bernoulli(1/5). For each m separately the one-call changes
of Q72 Section 5 give

    (4/5)(mu_1(m)-mu_0(m)) >= g_m - 5(eps_R + beta + 4 eps_G).

Indeed program W, switch given both ordinary keys and the pad key,
then replace the four G tables in t. Only Y is needed by the last
test. This proves mu_1-mu_0 >= delta/8 throughout a good D for
large n, using uniform nonuniform bounds with m hardwired.

For each of n^2 independent copies take b independent uniform affine
bits on m as the public name j(m). For a desired b-bit name j, the
number of occurrences in D has mean |D|/J >= 32 n^2 and variance
at most that mean by pairwise independence. With probability at
least 1-J (32 n^2)^(-n^2) every name occurs in some copy on a
good D. Use the first copy and address for each name, with fixed
dummy on absence. Issue **all copies**, including unselected ones.
The name maps, D and choices are shared across rows. We do not
condition the comparison on any coverage event.

## 3. Probes for one edge

Use the public schedule of [the frame proof](binary-route/frame-stream.md)
Section 3: a padded universal formula gives T>=2 letters, T=2^o(n),
on five states, rightmost first. After row i is fixed each letter
P_l is constant or selected by one public digit of j, and the digit
index is public, common to all sources and rows. A constant can use
the first digit with identical choices. The true product is identity
or the same specified cycle. Below write P_l(c) for the two choices
and P_l(m) for the one at j(m).

In each row of each copy independently draw V=ceil(100 n^2)
ordinary keys s_(l,k) per boundary l=0,...,T-1, repeating boundary
zero at T. Write x_(l,k)(m)=Z(s_(l,k))_m. We want every edge bit

    E_l(k,v;m) = 1[ x_(l,k)(m) = P_l(m) x_(l-1,v)(m) ].       (73.2)

No color, probe value or corresponding key is printed directly.
For each l,k,v use K=ceil(10^9 H^2 n^2/delta^4) independent trials.
One trial is as follows.

* Set a to the public name digit for l. Draw fresh d as in Section 1,
  shared across rows of this trial. Both probe keys t,t' use a,d.
* In each row draw t's four pairs as usual. For t', draw the two
  (c,0) pairs afresh. Set its (c,1) pairs to

      ( P_l(c)^(-1) pi_(c,1), r_(c,1) ).

  Thus on U={m:d(m)=0} the second probe is the inverse letter
  applied to the first. Off U they use independent slots.
* Call O with operands (s_(l,k),t) and (s_(l-1,v),t'), answers
  A,B respectively. Make a third independent reference call with
  the same left operand as B but a completely fresh right key;
  call its answer B0. For **each** of the three calls draw its own
  fresh uniform W and bank coins, shared across the rows, never
  shared across calls. All private probe slots are fresh between
  trials, rows and edge indices.

At m take the sign of the sum of

    1[m in U] A_m (B_m-B0_m)                                  (73.3)

over trials, predicting equality only for a strictly positive sum.
The U indicators are shared public tables. The marked programs do
not receive these tables. Section 5 proves the sign rule.

Each single pair of ordinary operands has the independent uniform
law of Section 1, **before** exposing the name map, even though
pairs in the overall proof need not be independent. For a switch
given the two keys, put the supplied first key at the indicated
boundary, also at its cyclic repeat. For A or B use the supplied
a as that public digit, draw the other digits independently, and
use the supplied d in all rows of that trial. To generate t from
a supplied t', invert the two permutation translations and draw
the unshared slots afresh. The forward direction is immediate.
For B0 no digit or trial map is prescribed. Generate remaining
data including representative choices and all reuses as specified.
This is sampling the joint context, not invoking an assumption
about correlated-key security. In particular selection of D is
independent of this sampling.

## 4. Comparing the complete lists

Consider one row of one copy at a time; the public choices and
name maps are always retained. Put F=T V^2. Program all 3 F K
columns for this row with fresh independent pads, then switch
every one of its calls to Mkd as in Q72 Section 4. The reduction
just given samples the other operands at each switch. Regenerate
every other row sharing the programmed W and bank with that same
W and bank. At the selected call the supplied bank coins suffice;
the bank must not depend on either private input.

Now replace all G streams of this row by independent uniform tables,
**once per independently drawn seed variable**, keeping aliases
of the same variable. In particular use just one table for the
two occurrences of each shared probe slot. Independent samples
are not identified merely because their strings happened to
coincide. This costs at most

    a_* = 3 F K (eps_R + beta) + (4 T V + 10 F K) eps_G

including the first two changes. No selected private key is
printed. Conditional on the maps and permutations, boundary
colors are iid uniform by address and vertex, respecting the
repeat. Probe colors are independent uniform, except for the
pointwise relation on U; even across positions using the same
slot, the table entries are independent.

For two equivalent products, at every m let Q_0=1 and
Q_l=P'_l Q_(l-1) P_l^(-1), so Q_T=1. Relabel all boundary l
colors by Q_l. For A relabel the probe by Q_l, for B and B0 by
Q_(l-1). This preserves the full ideal law since on U

    Q_(l-1) P_l^(-1) = (P'_l)^(-1) Q_l.

All equality bits are unchanged, at **every** m. This fixes
all programmed W's, marked and other rows' publications, and
all shared data. Reverse the changes on the second source.
The raw description gap is at most 2 I n^2 a_* plus rounding.
This proof uses equality of the original products, not their
syntactic equivalence. There is no need to test whether D is good.

## 5. The sparse correlation calculation

For accuracy, inspect just one row of one copy at a time and
perform the same changes to that row as above, charging at most
a_* for any failure event on that row computed from the answers,
its known source and public data. Other rows are ignored. In the
last law condition on boundary colors, name maps, D and selected
addresses, but **not** on trial maps d. Fix an edge index and m.
Let Y,Y' be the first two probe equality columns, and write
p=1/5. Conditional on U, both columns have iid Bernoulli(p)
marginals, and pairs of entries are independent across addresses.
At position z the correlation of the two bits is

    rho_z = 0                  outside U,
            1                  in U with E_l(k,v;z)=1,
           -1/4                in U with E_l(k,v;z)=0.

Indeed on U the two tests compare the same uniform probe with two
specified colors. Unequal colors give disjoint successes. The B0
column is entirely independent and has the same marginal.

Conditional on the private equality columns, the three marked
responses at m use independent coins, including their W pads and
bank coins, with conditional means given by **one and the same**
function F_m from Section 2. Use the orthonormal product basis for
Bernoulli(p), formed from 1 and psi(y)=(y-p)/sqrt(p(1-p)).
For S a subset of positions let f_S be the coefficient of F_m
on the product of psi over S. This finite expansion is analysis
only. By pair independence, the cross moment of two products
vanishes unless their sets agree, and for identical sets is
the product of the rho_z. Consequently

    E[A_m (B_m-B0_m) | U] = sum_(nonempty S) f_S^2 prod_(z in S) rho_z.

The sum of squared coefficients is <=1. On a good D and m in D,

    f_{m}^2 = p(1-p) (mu_1(m)-mu_0(m))^2 >= delta^2/400,

where the subscript denotes the singleton. Conditional on m in U,
every other nonempty S contains some z != m, and the magnitude of
its expected correlation product is <=Pr[z in U | m in U]=1/H.
This remains true for sets of arbitrary size, with **no** higher
independence of d. The coefficients do not depend on d. The
absolute error after dropping all these terms is at most 1/H.
Since the singleton contributes either f_{m}^2 or -f_{m}^2/4,
the unconditional mean of (73.3) at these fixed boundary colors
has the correct sign and magnitude at least delta^2/(4000 H).
Here we multiplied by Pr[m in U]=1/H. The conditioning above
did not fix d, nor did the marked program or its bank take d
as input.

The trials are independent under this conditioning and the
summands are in [-1,1]. The probability of a wrong sign or tie
is <=exp(-K delta^4/(32*10^6 H^2)) <= exp(-30 n^2). This
argument never assumes that accuracy at a random address implies
accuracy on a fixed hidden input. If the probes were shared on
all addresses, the sum over the other sets would remain.

[Independent check](review-q9-q11/paired-checkpoint.md): one can
instead set K=ceil(2*10^9 H n^2/delta^4). For fixed m fewer than
K/(2H) active trials costs <=exp(-K/(8H)). Conditional on their
index set the active trials remain independent with signed margin
at least delta^2/4000, so above this count Hoeffding costs at most
exp(-K delta^4/(64*10^6 H)). Together these still cost <=exp(-30 n^2)
eventually. Fix one public K convention throughout the compiler.

## 6. Reading the product and paying for it

With probability at least 1-5 M T (4/5)^V in an ideal row, every
boundary at every m has all five colors. With all edges correct at
a chosen m, two rows of the matrix E_l are equal exactly when the
corresponding boundary-l colors agree: the preceding boundary
contains every color. Choose the first index of each distinct
row in increasing order. Read E_l on these five indices and the
five similarly chosen indices at the preceding boundary, cyclically.
These are the letter matrices in the chosen names. Their product
is conjugate to the actual product; test for nonidentity. On any
format failure use a fixed default. There is no need to evaluate
P_l or print the color names in this decoder.

The probability of any wrong honest answer is at most

    rho <= 2 M exp(-100 n^2) + J (32 n^2)^(-n^2)
           + I n^2 [a_* + 5 M T (4/5)^V + F M exp(-30 n^2)]
           + rounding.

To see the accounting, separate bad D or missing names as public
events. Test for wrong output at a selected address of a given
copy in the remaining event, one row at a time. Only this test
is transferred, **not** any test given the hidden colors.
Use the union bounds in the ideal law. No conditioning on the
other rows' success enters the costs.

Precompose every bank and shared table for each copy with its
public chosen-address map and gate by the copy selector. Include
the public U flags and substitute even for direct address tests.
Each map from J names is shared by all I rows. All counts, signs,
row comparisons, first indices, permutation tests and balanced
products have fan-in-two depth O(log(n T V K+2)) above the
individual product readers. Use the whole-product conversions
and [packed controls](binary-route/public.md) Section 6 as in
Q72; there are 2^o(n) calls per row including all copies, trials
and all V^2 comparisons. Thus the literal price is

    (I+J) M^(1-gamma) 2^o(n) = 2^(h-gamma b+o(n)).

The offline estimates, exhaustive evaluation and public map
construction cost bounded poly(N) time and coins. Verify on all
inputs and states with direct fallback and common padding as in
Q72 Section 6, adding at most 2 rho to the raw gap. This gives
SC with any fixed 0<xi<gamma/2. Keep the separate ordinary inner
and outer terms and the [Q29](shift-bit.md) final price, same-wire
positive gates, all fixed polynomial input bounds, finite cases,
unequal lengths, auxiliary sources and fresh-call telescope.
There is no claim of an unconditional general sampler.

**Remaining obligation.** Issue the Section 1 programs. Unlike
Q72 no computation involving a group product, other than the
fixed slot permutations in the generator itself, is requested.
The ordinary streaming premise alone has not been shown to
give the needed comparison when the observer has the keys.
