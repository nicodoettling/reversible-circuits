# Q230. Uniform headers and independent answers before drawing the key

21 December 2026 on 146675c with direct drafts.
[Q228](selector-keys.md), [graph](discovery-resume/selector-graph.md),
[Q229](projected-switch.md), [review](constructive-resume/projected-switch-audit.md).
**Conditional reduction, author proof.** No new assumption. In
particular, uniformity *before* choosing the address matrix is
not a secrecy guarantee given that matrix. The result below
applies either directly to Q228 or after Q229, not both in series.

The contract remains B for every fixed polynomial source bound:
positive NOT/CNOT/Toffoli with distinct wires, rightmost gate first,
N=2^n, bounded poly(N) generation, exact same permutation on all
tapes on the same n wires, length Theta(N^(1-eps)), constant eps>0.
Compare the whole words given both spellings including unequal
lengths for nonuniform poly(N) tests and poly(N) fresh calls with
negligible gap in N. The constant budgets here refer to the base
of the signed recursion only. This uses the supplied factors.

## 1. One common intermediate question

Take Q228 notation M,W,m,K,T,l=T^2,d<=T^3,C=2^100 and define

    q=K+1,  s=l+1,  c=n^2,  a=ceil(q/w^2),  m'=m-ca.

There are two alternatives. The first is unconditional at this
step. The second uses the earlier ordinary transition only at
the point where Q229 is applied.

* Fair: w=W and Q228 packet products.
* Projected: w=W-p>W/2 and Q229 packet products on w by w
  coordinates. Take independent panels on these m' tiles, with
  their original fixed order. On any failure to have full rank
  use a common dummy. Use the independent sparse tapes of Q229
  **only in proof generation**; the actual input factors of the
  encoder are projected. Keep the projections public.

Take just the last m' whole tiles R, of total size B=m'w^2.
Use the same two ordered lists, designated slot and l-1
overlapping companion lists as in Q228. Keep the full random
tapes for the test. Write f_j for a list product on R (no
linear seeds), j=0,1 for the two alternatives and 2 through
l for the companions. Draw independently of everything so far

    h_0,...,h_l   iid fair q-bit column vectors,
    y_0, y_2,...,y_l   iid fair B-bit column vectors,  y_1=y_0.

If Hdr=[h_0 ... h_l] lacks column rank s use a common dummy.
Otherwise draw a B by q matrix E independently by rows, uniformly
on each row subject to **all** the constraints

    E h_j = y_j + f_j              (0<=j<=l).                  (230.1)

This is proof generation from known tapes, not setup code.
The following equivalent law after forgetting the y draws
is often simpler. Draw rows of E uniformly subject to just

    E(h_0+h_1) = f_0+f_1,                                    (230.2)

and set y_j=E h_j+f_j. Indeed evaluation on the s independent
headers is surjective, with 2^(q-s) preimages per row for
any outputs. On (230.2) the l independent output bits at
that row therefore have exactly the uniform joint law.
This counts the companions too. The law of E without its
constraint is **not** used.

Setup sees E and the public tile data only. It can hold a private
master. The same encoder receives one h_j and the supplied list's
factors on R, with the usual masking convention. The addressed
read should be f_j+E h_j. Compare the entire literal publication
for encoding 0 versus 1, each time including all companions
encoded using the same setup and fresh coins. Give the test all
the sampled data above, including both headers, both factor tapes,
the companions' inputs, E, y and every disabled coin. No original
reserve, linear seed or selector enters this task. If the encoder
uses no private setup data, the test can regenerate the companions.

A sufficient target, in either alternative, is absolute Boolean
gap <=1/(512 C) and honest Pr[>M/T erroneous positions]
<=1/(2048 C) for the designation, with the same nonuniform sizes
and price as below. The error budget uses the original M.
This is a task, not a hypothesis on a new distribution. All
procedures are bounded and total on off-law inputs too.

## 2. A linear change of coordinates suffices

In the chosen parent task write D,U for its own dictionary
and selector (thus Dbar,Ubar in the projected case). Put
H=[D | U]. Reserve the first ca tiles in c successive blocks
of a whole tiles. In each block P consists of its first q
coordinates in fixed order. At actual group setup find the
first P with H_P invertible. Draw an independent uniform
O in GL(q,2) by at most n^2 trials of a fair matrix. On
no panel or no O use the fixed-layout clear fallback.
In the projected version handle all panel rank failures of
Q229 first. On success form

    J = H_P^(-1) O^(-1),          E = H_R J.                   (230.3)

Use the new setup on E. For any supplied list let p_j denote
its product on P and f_j its product on R. Give the new encoder
only its R factors and

    h_j = O p_j.                                               (230.4)

This is an actual algorithm. It needs no other list. Use the
same O in the group. In particular it does not check joint rank
of the p's. The selected answer of the parent task is Y=F+H z
for its original product F and coefficient z including the
selector bit. Issue Y on the whole reserve and the restoration
header H_P^(-1) Y_P. On R add H_R times that header. Pointwise,

    f_j + E h_j + H_R H_P^(-1) Y_P
      = f_j + H_R H_P^(-1)(p_j + Y_P) = Y_R.                  (230.5)

The two designated Y's agree as **selected answers** in a
genuine comparison, so the restoration is common. Equation
(230.5) holds for each supplied message separately including
outside the comparison law. Errors on R keep their locations
and weights. The previous corrections and fallbacks still apply.

## 3. All s vectors are independent with high probability

Here independent means linearly independent. On one reserve
block, before testing H_P, consider the q by s matrix
Pall=[p_0 ... p_l]. The coefficients of the l actual lists
on the packets have an identity minor on the actual packets;
the last alternative list alone uses the final extra packet.
Thus every nonempty XOR of lists contains at least one packet
with coefficient 1. In that packet fix any always-on lane.

Condition on full-rank projection panels and all switches.
On each of the a tiles use its first retained cell in P.
In the fair case the two bits of the chosen lane at this cell
are independent fair. In the projected case each is a nonempty
parity of iid rate-delta bits; the two parities use independent
arrays. Their probabilities of one are in [delta,1/2], since
a parity on t>=1 bits has probability (1-(1-2delta)^t)/2.
Their product therefore has maximum atom at most 1-delta^2.
All other terms at this cell are independent of this product.
There is independence across tiles at fixed panels. Use delta=1/2
in the fair case. A union bound over nonempty XORs gives

    Pr[rank(Pall)<s] <= beta=(2^s-1)(1-delta^2)^a.             (230.6)

This is negligible even after c blocks: a>=K/W^2, delta^2
>=1/W eventually and K/W^3 grows faster than s+n^2. The
bound is uniform in the panels. The argument does not apply
to a model reusing an always-on lane across different packets.
No union over actual gates or over the entire compiler occurs.

## 4. Complete comparison, including the shared dictionary

For genuine tapes put z* equal to the sum of the two original
seeds and B*=F_0+F_1 on the parent grid. The last column of H
is B*+D z*. The common invertible column operation adding D z*
cancels from H_R H_P^(-1), and does not change panel selection.
On a block with Pall of full rank, u=p_0+p_1 is nonzero.
Conditional on its products, [D_P | u] is invertible with
probability r_K=product_(i=1)^K (1-2^(-i))>=1/4 by projecting
onto the quotient by u. The bound follows by separating i=1
and using the sum bound on the other failures. Even without
conditioning on all the Pall ranks, the probability of no
success is at most c beta+(3/4)^c. Conditioning on the full
reserve products makes the trials on D independent.

Fix all product tapes, switches, seeds, reserve D, full-rank
public panels if present, and any successful index chosen by
the actual procedure. Assume the chosen Pall has full rank.
Conditional on O succeeding, O Pall is uniform over all full
column rank q by s arrays; its law no longer depends on these
fixed data. This follows by extending a frame to a basis and
using transitivity, all fibers having the same cardinality.
Moreover, given O, each row of D_R remains uniform independent.
Right multiplication by [D_P | u]^(-1) O^(-1) maps

    (D_R[i,:], B*_R[i])

bijectively as D_R[i,:] varies onto the rows with inner product
B*_R[i] against O u. Thus E has exactly (230.2), independently
by rows. Once the new headers and the R products are given, this
law has no other dependence on O or on the reserve. Recover the
original dictionary in this direction of proof generation by

    D_R = E O D_P.                                             (230.7)

The same identity with u in place of D_P gives B*_R as required.
This is sampling the comparison context from known proof tapes.

In full detail, a bounded postprocessor of Section 1 can do
the following, on either side of the comparison.

1. Return a fixed outcome on a dummy. Independently sample all
   reserve tapes, panels when needed, D there, and original
   linear seeds. Perform the actual first-success rule using
   the column operation above. Return a fixed outcome on
   deficient panels, no success or deficient chosen Pall.
2. Complete Pall and Hdr deterministically to invertible q by q
   matrices A and B0 with those respective first s columns.
   Sample

       O = B0 [ I_s  V ; 0  Z ] A^(-1)

   with independent fair V and uniform invertible Z of order
   q-s. This is uniform in the required fiber since the middle
   block ranges bijectively over the stabilizer of the first
   s coordinate vectors. Cap Z sampling by n^2 fair matrices
   and return a fixed outcome if necessary. This postprocessor
   samples O **after** the headers, unlike the real setup.
3. Use (230.7) and the original seeds and products to form U.
   Assemble the entire parent input, restorations and literal
   fields using the supplied setup and all s-1 outputs of the
   reduced comparison. The designated input changes but its
   restoration does not. No additional call using the private
   master is made. In the projected case Q229 supplies all
   remaining data using the **same** Dbar, public panels and
   independent fresh lifting coins. Only one group has a
   designated comparison; all other independent group masters
   can be generated with the reconstituted common dictionary.

For example, a conservative one-side error covering these
exceptions, the original GL cap and Section 1's dummy is

    c beta + 3(3/4)^c + 2^(s-q) + 2m 2^(p-W),

omitting the last term in the fair case. Indeed a fair q by s
array is deficient with probability <2^(s-q), by the nonzero
combination bound. A **single** union bound covers all deficient
projection panels across the two tile sets. One can couple the
two laws conditional on the corresponding successful events by
the exact frame and key counts above: the Bernoulli dummy and
uniform GL caps are independent of all retained tape values,
and the reserve selection does not use any R data. In particular
one need not condition the R products on the selected panel
index. Charge twice this error for comparison and once for
honest overflow. This meets the slack to Q228 or Q229 eventually.

## 5. Literal costs and first open step

Use [graph Section 4](discovery-resume/selector-graph.md) with
J in (230.3). The changed basis is private preprocessing except
for the actual terms charged in the reader. A parity E[i,:] x
with an issued header can use J x and a single U[i]. For a
nonlinear use of one addressed E row fix U[i]=0 and 1 in its
raw-coordinate formula, retaining the very same printed
fields, and select the result once by U[i]. Each named
coordinate of that E row uses K dictionary bits against a
column of J plus the fixed last term. Up to poly(n) K^2
such occurrences therefore cost poly(n) K^3 global choices,
not K group controls. The group restoration in (230.5)
uses H_R directly. This does not allow access to arbitrary
additional rows of E. Precomputed address fields cost their
actual group price, up to poly(n) T per group. No copy of
the y tables is free. The reserve costs O(c(q+w^2)) global
options, using original indices in whole tiles (charge W^2
instead of w^2 in the projection version). All remaining
paired factors, corrections, disabled terms, group and clear
fallback branches must still fit Q228 Section 4 with Q229
Section 5 where relevant. These additions fit because
K^3<=2^(3b/4+3), W>=T^1024 and K grows faster than W^2.
The private generation, including dense matrices, remains
bounded poly(N). The small-size conventions are unchanged.

**First open operation.** Produce a single short publication
for a supplied header and list, with the comparison and
utility in Section 1. Drawing all the answers independently
before E is useful in a proof simulation. A setup can neither
condition on them nor compute them from both lists. Printing
the common answer in full gives comparison but misses the
price; printing the input gives utility but no comparison.
Nothing here asserts that the earlier upward transfers or
the full B goal are independently established.

## 6. Stronger interface: issue the entire group at once

The last paragraph restricts **setup in Section 1**. There is
a more permissive version. The array of requested answers for
all l physical rows can be given to a joint algorithm. Use
ordered physical slot indices, replacing the indicated item
in place, without a designation label. The algorithm receives

* E, the tile data, the l requested y tables in physical order;
* one header and one product list per physical row. In the
  changed slot use either 0 or 1, never both, and in all other
  slots the prescribed companions.

It may use all those inputs jointly, draw arbitrary bounded
private coins and publish one literal object for the group,
without a setup/encoding separation. Require the same Boolean
comparison and honest designated utility as Section 1 for the
entire object. Require the same physical prices, including every
table or circuit stored for reading. Fresh objects for other
groups are produced independently conditional on global data.

To prove this extension, in the parent Real compute the full
selected Y for each actual packet as its answer plus U0. In
Sim this is available even for the missing packet by using
its supplied arbitrary answer plus U0. In the projected case
first use the indicated projections. In both procedures use

    y = Y_R + H_R H_P^(-1) Y_P

for the group algorithm; these are all known *before* it runs.
On the comparison distribution (230.5) gives exactly the values
in (230.1), at the changed slot for either choice including
the alternative. The other slots are identical in the two calls.
The common restoration does not use a private master. Step 3
of Section 4 now simply consumes the entire joint output. On
off-law supplied answers make the same bounded call on the data
available, without enforcing a comparison promise by rejection.
The outside proof needs only this total simulation, as in Q228.
All-tape Real still verifies and corrects each row separately.
The original price for U0 and the restorations is unchanged.

This is not a relaxation of the public storage limit to l full
answer tables. It allows them as **private inputs** and removes
the need to emulate private-key companion calls. Uniformity of
the y tables in the proof is a joint statement *prior* to E;
the algorithm gets the actual E. A proposal based only on the
marginal uniformity must account for (230.1).

## 7. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_uniform_headers.py

[Results](uniform-headers-results.json). For (q,s)=(3,2),(3,3),
(4,3) the complete frame orbits have 42,168,2520 elements with
constant multiplicities 4,1,8 respectively. For every frame and
every assignment of product bits, direct enumeration checks the
one-parity law has equal counts for all allowed answer rows.
At q=3 there were 5376 base key cases, 903168 forward dictionary
identities and 344064 restoration identities. These are small
algebraic checks, not tests of indistinguishability.
