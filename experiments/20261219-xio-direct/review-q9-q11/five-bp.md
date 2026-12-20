# Q72 to the entire BP, without the inner puncture tree

20 December 2026. **Conditional constructive reductions** for
[December B](../plan.md), N=2^n, rightmost first. See the separate
[probe check](five-checkpoint.md). Write A for [the current array
proof](../binary-route/array.md), Q for [Q72](../five-labels.md).
The first route uses precisely Q's task. The second changes the
target predicate to a Boolean inner product. Neither asserts an
issuer or adds an assumption. Both retain [the outer terms](outer.md).

## 1. Q unchanged: one marked row is simulable

Use Q's I,J, b and h. Allow **a separate shallow formula of j
for every row**, of common public depth o(n), with fixed public
letter schedule padded as in Q Section 2. Q never needs the row
formulas to come from a common small circuit on (i,j). Let t be
the padded five-letter length, k the trial count in Q. Work before
verification or fallback. At cost

    a = t [k(eps_R + beta) + eps_D]

on a single chosen row, replace the whole output by a distribution
generated from just that row's answer table and the other rows'
ordinary formulas. This is stronger than comparing equal formulas.
Indeed perform Q Section 4 through step 3. At each j independently
generate a uniform initial S0 in S5 and t-1 independent uniform
permutations L_1,...,L_(t-1). Set

    L_t = S0^(-1) C_answer S0 (L_(t-1) ... L_1)^(-1)

where C_answer is the actual fixed unmasked product for that bit.
This is the exact law by successive bijections from the independent
uniform interior frames. No selected frame occurs elsewhere.
Generate the true public probes; compute Y by (72.4), program W,
generate the marked row and **all** other rows and banks with those
same columns. This uses no selected formula, even for an arbitrary
answer vector not known to have such a formula. It is not a simulator
for several rows of one publication simultaneously.

Now apply A Section 3's forest (width w, T steps) and ranking
construction directly on each row i. A **single ordinary array**
from A Section 2 per row gives n^2 priority bits for every
(j,interior boundary,state), since J(T-1)w n^2 <= N^4 eventually.
Address by concatenation into 4n bits. No punctures, cursor or
threshold formulas. The resulting F=T w^2 row bits, one per
matrix entry, have depth O(log^2 n + log w) in j using A's
evaluator, ranking and matching. Issue F independent Q collections
sharing the priority data but no Q coins.

Change one BP row as follows:

1. Apply the row simulator to that row in **all F** publications,
   paying F a. Condition only on fixed row descriptions for these
   switches. The other Q collections can be regenerated independently
   given the fixed data.
2. The selected priority seed now occurs only through the array.
   Replace the single array at cost eps_H, making all F tables
   together from the supplied array. Other BP rows use independent
   seeds. A tie anywhere costs at most
   z = J(T-1) w(w-1) 2^(-n^2-1).
3. Otherwise the interior rankings at each j are independently
   uniform. With endpoint rankings I, changing equal-product BPs
   preserves the joint law of all masked entries: the first T-1
   masked permutations are independent uniform and the last is
   forced by their product and the common BP product. Thus every
   simulated table can stay fixed. Reverse the changes.

Here changing one BP row is analysis of a mixed family of row
formulas, not an assertion that the mixed BP has small size.
Correctness of the real lists follows from Q Section 5 with its
simultaneous bound rho, including all I rows per entry. Use A's
two-bank implementation and direct known BP on verification failure
at the endpoints only. One sufficient collection gap in place of
(A2), up to finite sampling errors, is

    I [2 F a + 2 eps_H + z] + 2 F rho.                         (1)

Use independent bounded rounding for uniform finite alphabets in
simulations, with total error poly(N) 2^(-n^2). The issuer and probe
price is F times Q's, followed by the A Section 4 copies. Thus any
fixed chi below min(gamma_Q/2,1/2) is available in (A3). This uses
the same Q72 task and only ordinary, not fixed-puncture, comparison
in the SC-to-BP step. A black box giving only an equal-formula gap
would not by itself justify step 2.

## 2. Direct variant with only the ordinary Boolean stream

This is a **different sufficient issuer task**, not a consequence
claimed for the two five-valued labels. It removes even the inner
ordinary priority array and does not require shallow evaluation of
any generator. Use just R from Q with gap eps_R for independent
seeds. Use the same dimensions, with b>=2. Write w for A's width,
d=ceil(log2 w), p=2^(-d),

    K = ceil(256 n^2 / p),  D = ceil(n^2 / p^2),  m = w+D.

A single component key has independent data at each one-bit
prefix z: d R-seeds and one (b-1)-bit uniform tail offset v_z.
Its bit G(z,t) is one iff all d seed outputs at t XOR v_z
are zero (truncate each R to J/2 positions). Replacing a
component's table by iid Bernoulli(p) costs at most
g=2d eps_R when only table values are needed, by independent
seed changes followed by the tail permutations.
A key s consists of m iid component keys. Let r be the fixed
one-place right rotation of b bits. The entire task predicate is
the fixed Boolean inner product

    Y(s,t)_y = XOR_(a=1..m) G_(s,a)(y) G_(t,a)(r y).

No component is distinguished in the task. Use Q's packed price,
bank interface, and comparison given s,t,u,W with W=Y XOR R(u),
including bank coins. For utility ask simply

    E[ A_y(O(W;s,t)) (2Y_y-1) ] >= delta

under the same independent honest draws and rate as Q. The
negligible bias of Y is accounted for below. No internal additive
pad, affine key, or branch parameter is required.

### Layout and inverse sampling

For each BP row restrict its forest factors to j. Replace each
factor by b successive positions testing bits 1,...,b in order;
put it at its actual wire, or at 1 for a constant, identities
elsewhere. Now T denotes this padded time, a multiple of b.
Let j_l be j cyclically listed starting at the bit tested at
position l. Thus j_(l-1)=r j_l, including the wrap. Write P_l
for the state permutation, a function of the first bit of j_l.

At every boundary l, independently per BP row, draw K by w
independent component keys, evaluated on j_l. Denote the matrix
of bits by X_l(j). Boundary 0 is T by reference, not redrawn.
For each l and two indices a,c in [K] we will publish

    E_l(a,c) = XOR_i X_l(j)[a,P_l(i)] X_(l-1)(j)[c,i].         (2)

Use k=ceil(10^6 n^2/delta^2) trials per entry. At each trial
draw a uniform b-bit shift q, fresh D pairs of component keys,
uniform column W and bank coins, shared across the I rows,
independently between trials and entries. Use y=j_l XOR q.
The last D components of s,t are these public pairs, contributing
a single shared probe column Z(y), the parity of their products.
For the first w components use the two boundary rows in (2),
in this order, absorbing the shifts and P_l into their keys.
Then exactly

    Y_y = E_l(a,c) XOR Z(y).

Explicitly, split q into prefix and tail. For s at prefix z
and component i put e=z XOR q_prefix. Copy prefix block e of
component P_l(e)(i), writing P_l(e) for the branch permutation,
adding q_tail by XOR to its offset. For t use r q
in place of q, the previous boundary, and no state permutation.
For fixed q each map permutes independent prefix blocks and
translates their uniform offsets. This is a bijection even when
the two branches are quite different permutations: it is done
separately on each prefix. Distinct boundaries give independent
keys, including for a two-step cycle. Only the output side ever
needs a state permutation; a one-bit split suffices because the
input side uses the previous boundary in its own rotated order.

In particular for a changed call one can draw q independently,
invert both supplied keys on the first w components and populate
every reuse of those two boundary rows. Fill remaining boundary
data independently. The final D pairs supplied by this call
populate **every BP row** at this trial, including the actual
public probe table. This gives the full conditional sampling
rule, not an independence assertion between the programs.
Q's shifted bank lookup now also permutes address wires by a
fixed cyclic rotation.

### Comparison

Write F=T K^2, H=T K w. To switch one BP row, program the
shared W's for that row with fresh independent pads, then
switch its ordinary programs to marked ones as in Q, at cost
F k (eps_R+beta). Regenerate all incident calls, including other
rows' ordinary programs using their actual common W, the supplied
bank coins and the shared probes. After this the H boundary keys
of that BP row occur only through their tables in (2). Replace
them jointly by independent Bernoulli(p) tables, costing H g.
The public probe keys are **not** replaced.

For each j the state bijections pi_0=I,
pi_l=P'_l pi_(l-1) P_l^(-1) satisfy pi_T=I by forest product
equality, not just equality of a single acceptance test. Set
X'_l[a,pi_l(i)]=X_l[a,i] for every a. The iid tables allow this
independently at all j and (2) is unchanged, also at the cyclic
boundary. All programmed W's and public data thus agree. Reverse
the changes. The raw comparison loss is at most

    2 I [F k (eps_R+beta) + H g].                              (3)

### Utility and exactness

For a trial replace just the 2D probe components by their iid
bit tables when only values are used. Each Z bit now has sign
mean (1-2p^2)^D <= exp(-2n^2) and the bits are independent since
r permutes addresses. Hence replacement by an independent fair
column costs in total at most

    zeta = 2D g + (J/2) exp(-2n^2).

As in Q define m_c for M on Y iid **fair**, W=Y XOR R(u), at
a uniform y conditional on Y_y=c. Start with the utility test,
program W, switch to M, then replace the probe contribution by
fair bits. This is valid because the statistic uses the component
keys only through Y at this point. Its range is two. Thus

    (m_1-m_0)/2 >= delta - 2(eps_R + beta + zeta) >= delta/2

eventually. In particular guessing solely the tiny bias cannot
supply the requested gain.

For the event of any entry error on one actual BP row, first
switch its calls to marked as above, ignoring other rows. Then
replace the probe column separately in each trial; the score
and programmed column use only these values. Conditional on the
boundary data, for any fixed entry and j the offset makes y
uniform and Z is independent fair. Given Z_y the other Y bits
are iid fair, independent of y and the addressed bit. Therefore
the score

    (2 A_y - 1) (-1)^Z_y

has conditional mean (2 E_l(a,c)-1)(m_1-m_0). The bank does
not receive the shift or probe as parameters. Trials for this
entry are independent conditional on the boundary data; take
the sign of their sum, with fixed ties. Hoeffding and the
rowwise changes bound the probability of any entry error by

    I F [ J exp(-k delta^2/2) + k(eps_R+beta+zeta) ].           (4)

To recover the BP from correct entries use the singleton decoder
of [the histogram note](i1-histograms.md), Section 5, with the
matrices transposed if necessary: E_l has output names as rows,
input names as columns. In brief, at boundary l-1 a row of X
of weight t gives a column of E_l with K independent bits of
mean [1-(1-2p)^t]/2 given that X row in the iid experiment.
Keep weights in [Kp/2,5Kp/4], then the least representative of
each identical kept column. With all singleton rows present and
correctly classified this gives one representative of every
state; distinct states are distinguished by a singleton in
X_l. Restrict (2) to successive representatives. No approximate
matrix inverse or sequential Boolean multiplication is needed.
The probability that the true tables fail the two singleton
conditions anywhere is at most

    I [ H g + J(T w exp(-Kp/4) + 2 T K exp(-Kp/48)) ].         (5)

Here the changes to iid are for the unconditioned event on true
tables alone, not after conditioning on (4) succeeding. A union
bound adds (4) and (5). With the cyclic names the accepted
forest moves exactly three occupied states and rejection moves
none. Use the paired-swap banks and parity of occupied movement
tests of the histogram note Section 4. Check the resulting bit
against the known BP everywhere at generation, substituting the
direct BP on any failure. Thus the comparison loss per collection
is at most (3) plus twice the sum of (4),(5), and correctness is
exact on every tape.

### Price and remaining obligation

There are I F k issuer calls, F k public probe columns and banks,
I H component keys for the boundary data and 2 D F k public
component keys. Generation including verification is bounded
poly(N). K,D,T,k,F,H are all 2^o(n). Score counts, classifier,
representative tests and parity wrappers have depth O(log(KTk+2))
over the issued products; normalize the fixed A5 test with
[the constant-size word](../binary-route/plain.md) before the
wrappers. The actual bank traversal uses the physical controlled
swaps of A Section 4, not a deep Boolean expansion. Temporary
pins specialize existing lists. Including all inverses, copies,
O(K) assignments, shifted probes and the fallback, the literal price
is (I+J) J^(1-gamma_Q) 2^o(n). Thus (A3) again allows any fixed
chi below min(gamma_Q/2,1/2).

For **both** routes use A Section 8 with that chi, its count J_Q,
the complete repair from the actual output, and the independent
outer terms, including the outer D13 masks and earlier BP size
interface. All hybrid multipliers are poly(N) at enlarged
nonuniform poly(N) sizes, so the stipulated negligible-in-N gaps
suffice for any fixed polynomial source bound and fresh calls.
The open step is constructing Q's publisher for route 1 or the
inner-product publisher here for route 2. In particular route 2
does not derive an inner-product issuer by concatenating separately
visible single-coordinate programs.
