# A cycle of binary switches for Q73

20 December 2026. **Keep, conditional reduction**, unrestricted
[December B](../plan.md), N=2^n, rightmost first. [Audit of Q73
Sections 2,5,6](paired-checkpoint.md). No blocking issue found;
the original trial count can lose a factor H.

## 1. One fixed four-stream predicate

Here is an alternative to [Q73](../paired-probes.md) for any
ordinary Boolean generator R with Q73's pad length, cost and
ordinary gap eps. Only **one** generator type occurs, with no
locality, special key distribution, address operation or permutation
of symbols. This is a different sufficient publisher task, not
an assumption and not a claim that Q73 itself supplies it.

Use Q73's n,h,b,I,J,delta,M. At every address use

    Y(z,s,d0,d1) = R(z) XOR (if R(s) then R(d1) else R(d0)).

All four seeds are independent uniform. Use the same packed
issuer and bank as Q73, O(W;z,s,d0,d1) versus Mkd(W;u) with
independent u and W=Y XOR R(u), all five seeds and W supplied
in the comparison, gap beta. For independent uniform W and
uniform m require

    E (-1)^(A_m XOR Y_m) >= delta

on the ordinary call, with all coins. Here A is the same fixed
output predicate on the whole five-state product on either side.
Both gaps have the same quantitative requirements as Q73.
The key point is that repeated independent copies of this very
small predicate can encode an entire private permutation letter
without disclosing individual coordinate equalities in the ideal
law. Neither the issuer nor its bank takes a role or wiring.

As in Q73 Section 2, estimate the honest means by address,
retaining D at threshold 3 delta/8. The same sample count suffices
(range two): except with probability <=2M exp(-100 n^2),
|D|>=delta M/8 and every retained mean is >=delta/4. Let f_m(y)
be the conditional expected sign (-1)^A_m of Mkd(y XOR R(u);u)
averaged over u, bank coins and private coins. On **uniform**
binary y the Walsh coefficient at singleton m satisfies

    fhat_m({m}) >= delta/4 - 2(2 eps + beta) >= delta/8

on good retained coordinates eventually. Program W with R, switch,
then substitute uniform for R(z) in this single-call statistic;
the marked call uses the ordinary operands only through Y. No
security conditioned on the estimated means is involved.

Use one copy with public names j(m) formed from b independent
R streams at m. Given a good D, the chance a name is missing on D
is <=b eps + J exp(-32 n^2): this event needs only the public
output tables, independently of D. Preselect first representatives
with fixed dummies. Keep the actual names and their seeds throughout
the comparison. Issue everything, including unselected positions.

## 2. Layout

Take Q73's public T-letter schedule and cyclic boundaries. Instead
of one five-color name draw V=ceil(2048 n^2) independent **five-bit**
names X_(l,k) per boundary per row, each bit one fresh R stream.
P_l(c) acts by permuting the five bit positions for branch c.
This action on 32 names is faithful (consider unit vectors).
At every m want the edge

    E_l(k,v) = 1[X_(l,k) = P_l(j_digit) X_(l-1,v)].

For each l,k,v and each c=0,1 use independent trials for a
seven-link cycle. The first five links require the five coordinate
equalities for branch c. The sixth requires j_digit=c, the seventh
a fresh public bit q=1 from one independent R seed per trial,
shared over rows. The last link is for measuring the single-address
correlation, not for the gate logic. All equality tests here are
implemented by **seed wiring**, not by querying secret colors in
the reader.

In one row and trial use seven fresh independent R masks Z_i,
indices cyclic. Each link i has two ordinary calls with targets

    Y_(i,L) = Z_(i-1) XOR L_i,
    Y_(i,R) = Z_i     XOR B_i.

Here L_i and B_i are outputs of the binary selector in Section 1:

* At coordinate i use the two required boundary bits as the two
  selectors, with the same fresh pair of data seeds for both
  calls. The slot on the preceding boundary is determined by
  P_l(c)^(-1)(i).
* At the two public links use the indicated public selector in
  both calls. Share only the data seed at the required bit value,
  drawing independent seeds for the two other slots.

Thus, at a fixed address in the ideal law, a passed link shares
one fair bit and a failed link uses two independent fair bits.
There are 7+10+6=23 private fresh streams per trial besides
the boundary names. Each call has a separate W and independent
bank coins, shared across the I rows at that call only, with
fresh private tapes. Public name streams are reused wherever the
schedule requests them.

## 3. Complete comparison

Put F=2 T V^2 and K the trial count below. Change one row,
program all 14 F K columns with independent pads, then mark
its calls. The four ordinary seeds within any one call are
independent uniform **before revealing the maps**. At a switch put
the four supplied seeds into their assigned independent draw slots.
In particular fill the cyclic neighbor with the supplied mask,
the paired data occurrences with the supplied shared seeds, and
the specified boundary bit with the supplied selector. For a
public link instead fill that name digit or q across every row
and reuse, generating the representatives downstream. Complete
all other independent draws. Generate the other programmed
columns, shared banks and other rows with the same actual public
data, using the supplied bank coins at the switched call.
Only one uniform-key comparison is needed per call.

Once marked, replace the selected private R streams by independent
uniform tables, once per draw variable. No selected private
seed is now used except via its table, and the public name and
q seeds are **not** replaced. One-side cost

    a = 14 F K (eps + beta) + (5 T V + 23 F K) eps.

At fixed boundary tables and public data, consider the 14 target
bits of one trial at m. When every link passes, these are the
edge differences of independent fair vertex bits on a cycle of
length 14. They are exactly uniform on the even-parity vectors
(two preimages per such vector). A failing link splits a vertex
into two independent vertices. With at least one split the graph
is a forest, so the 14 differences are independent fair bits by
choosing one free bit per component. This law is independent of
**which** links failed. Across addresses and trials these laws
factor conditional on the specified data, since the private tables
are iid and no trial masks or data are reused outside that trial.

In particular the law depends only on q, j_digit=c and E_l(k,v)
on the active branch. Relabel every boundary's five-bit names
at m by the coordinate action of Q_l from Q73 Section 4. This
preserves their iid law, the repeated endpoint and all active
edge bits. Therefore the full joint target law couples identically
including all inactive branches. Regenerate the programmed W's,
banks, marked programs and other rows identically. Reverse for
the other source. The raw comparison loss is <=2 I a.

## 4. Learning the edge despite nonlocal responses

Transfer only the final wrong-answer event for one row to the
marked ideal private law, at cost a. For this event also substitute
uniform tables for the F K public q streams at cost F K eps.
No seed of q is needed by the event on this row after marking;
the public score reads only its values. Ignore all other rows.
Do not substitute for a public seed in a comparison that retains
that seed. Hold fixed the offline estimates, names, representatives
and ideal boundary colors, but not the trial q's.

At m use the trial score

    (2 q_m - 1) product_(all 14 calls) (-1)^A_m .

Let B be the set of addresses where this branch is selected and
the true edge holds. Conditional on the full q, the fourteen
marked responses have independent coins given their target
columns. The conditional expectation of their sign product is

    sum_(S subset of (B intersect {z:q_z=1})) fhat_m(S)^14.

Indeed expand each f_m in Walsh characters. At a position with
uniform independent bits the only surviving character is empty;
on the even-parity subspace the surviving subsets of calls are
empty and the full set. Hence all fourteen character supports
must coincide, with no position outside the indicated intersection.
Averaging with the score weight over the iid q gives exactly

    sum_(m in S subset of B) 2^(-|S|) fhat_m(S)^14 .

Terms missing m cancel. All remaining terms are nonnegative,
even with completely nonlocal responses. The score therefore
has zero mean if m is outside B, and mean at least
(delta/8)^14 / 2 on good m in D intersect B. Unlike a direct
covariance subtraction, this needs no sparse map, reference call
or bound on higher Fourier levels.

Use threshold (delta/8)^14 / 4 on the average of

    K = ceil(10^4 n^2 (8/delta)^28)

trials. The scores are independent in [-1,1] under the specified
conditioning. Hoeffding costs at most exp(-300 n^2) per edge,
branch and relevant address. There is no conditioning on success
at other addresses. Either use only the selected branch, or OR
the two threshold bits. In this ideal law simultaneous coverage
of all 32 names at every boundary and address fails with probability
at most 32 M T (31/32)^V. With coverage and correct edges, the
Q73 representative decoder works on 32 classes instead of five,
by equality of rows and the same cyclic naming. Its product is
conjugate to the coordinate action of the source product; identity
versus the prescribed cycle remains distinguishable by nonidentity.

Thus one sufficient honest failure bound is

    rho = 2 M exp(-100 n^2) + b eps + J exp(-32 n^2)
          + I [a + F K eps + 32 M T (31/32)^V + F M exp(-300 n^2)].

Only the event computed from the actual output, source and public
data is transferred; hidden names and edge bits were used in the
ideal-law bound only. No independence across rows is used.

## 5. Length and status

Use Q73 Section 6 with one shared representative lookup, all
public q controls, and 14 F K banks with I rows per bank. Each
of the 14 sign readings is a fixed test on the whole product;
implement their parity by a constant-size wrapper. Count signs
by carry-save addition, compare to the fixed integer threshold,
then use the 32-class version of Q73's decoder. Depth above
the readers is O(log(K T V n+2)), since 32 is constant. Thus
the literal cost including all options and copies is

    (I+J) M^(1-gamma) 2^o(n) = 2^(h-gamma b+o(n)).

All auxiliary work, coins and context simulations are bounded
poly(N). Verify on all inputs and states, with Q72's direct
fallback and fixed padding; charge 2 rho to the raw gap. This
supports any fixed scalar saving below gamma/2 and the same
independent inner and outer terms as Q73. The construction is
conditional on implementing the Section 1 issuer, **not** on
any joint or related-seed property of R. Only its individual
ordinary table comparison was used.

## 6. Concrete exact endpoints and what is missing

For an implementation target one may choose the already used
[ordinary array](../binary-route/array.md), Section 2, truncated to
M cells by zero-extending the address. This is a choice only for
this paragraph: the transfer above is generator-independent.
Use the single fixed formula on four copies of the address
evaluator in Section 1 on the ordinary side, and

    W_m XOR R(u)_m

on the other. The only extra bank column is W. These have
depth O(log^2 n) with bounded fan-in, hence whole-product
five-state readers of length 2^O(log^2 n) including common
identity padding, with O(n) allowed options per position even
allowing all address digits. The sign gain is one. On a
programmed column their products agree at every index and on
every state, including in the case of coincident seed strings.
All this is deterministic and uses no puncture or source
description inside the issuer.

What would suffice is a randomized rewrite for these two
specific input layouts, with the compared word law given the
five seeds. The rewrite must be callable on either layout
separately. The just-displayed evaluators establish the
functional and cost claims **only**; they do not supply this
rewrite. I did not derive it from ordinary stream replacement.
