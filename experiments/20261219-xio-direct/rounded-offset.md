# Q92. Two independent keys and one rounded offset

20 December 2026. **Author reduction, not a completed issuer.**
[December B](plan.md), [array](binary-route/array.md). Here the
one-query task has no special address, selector, auxiliary relation,
step-size mixture, or noise in its statement. The two keys are
independently uniform, and both are given to the comparison test.
Only one side has a reading requirement and only on average.
No joint security implication is taken as a hypothesis.

The key move is to put the private mask on the **source row**,
not the column as in [Q91](unit-phase.md). This uses the
[independent column pad](review-q9-q11/half-turn.md) from the
Q29 review, the row displacement in [the Q90 review](
review-q9-q11/plain-pivot.md) and Q91's uniform query technique.
The pads are reused across blocks and all other issuances are
regenerated with that same reuse. None of the Q90 or Q91 open
comparisons is used.

## 1. Concrete task

Use N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
m=floor(ceil(h/2)/2), L=2^m and C=J/L. Use d=n^c sufficiently
large as in Q29, ell=2 ceil(n^4/2), q=2^ell and the ring Z/q.
Let top mean the leading bit of the standard representative and
cut take its first b=2 n^2 bits (eventually b<ell).
In fact **any one** publicly prescribed b between 1 and
ell-4 n^2 works, including just the single high bit. The two
expressions below refer to that same choice throughout.
All vector cuts are coordinatewise. Write g=q/2^b.

Draw once

    A uniform L by d,          x,x' independent uniform d-columns,
    U = cut(A (x'-x)).                                            (92.1)

A single bounded poly(N) algorithm takes A,U, a mode bit and
**one** key. Require a common public shape of length <=L^(1-gamma)
with fixed 0<gamma<1, consisting of a five-state bit program
on the local index t in [L]. Use rightmost-first whole products
(identity or the designated 5-cycle on all five states). The
public input schedule of [Q10 Section 6](point-slot.md) allows
the local index and bits of A_t,U_t or other common public
functions of A,U,t. Count the choices for every instruction
in both modes. The schedule can be fixed before seeing either
private key, and must be common across the I uses in a block.
One can also use deterministic schedules selected from the
public A,U of each block, with public-bit lookups charged below.

Here is the remaining **construction** problem:

* For a uniform t and independent issuer coins, P(A,U,0,x)
  has mean correctness sign >=delta against top(A_t x), where
  1>=delta>=2^(-o(n)) has a known lower bound. This is just an
  expectation over (92.1), t and coins.
* For the **same draws** (92.1) compare the complete programs

      P(A,U,0,x)       versus       P(A,U,1,x').                  (92.2)

  Give A,U,x,x' to the observer, including all public data.
  Seek gap beta negligible in N at each enlarged nonuniform
  poly(N) size. Fresh coins per invocation. Both issuances
  are total bounded algorithms even off the indicated law.

The second mode is not separately required to be accurate.
Its natural bit is top(A_t x' - g U_t), since the inside
differs from A_t x by less than g modulo q. Giving the exact
uncut offset to the issuer is **not** permitted. No security
of a completed cryptographic primitive is being postulated.
These two properties must be proved for an actual short rule.

## 2. Columns shared among blocks

Start with [Q29 Section 2](shift-bit.md) and the raw comparison
of [Q89 Section 2](two-column-shift.md) in the dyadic convention
of Q29. The ordinary inputs are decision LWE at dimensions d-1,d,
modulus q, integer errors of mass proportional to exp(-pi z^2/d^2),
(k+1)ell+4 n^2 samples at dimension k, with negligible-in-N gap
at each enlarged nonuniform poly(N) size. The binary expansion
estimate is [array Section 2](binary-route/array.md). Use no group
assumptions and no multiplier-dependent premise.

Write P0 for the unencoded publication. In column notation
it supplies common public d-rows a_j and public scalars T_i(j),
with private independent d-columns alpha_i such that

    T_i(j) = a_j alpha_i + (q/2) f(i,j) + e0_ij  mod q,
    |e0_ij| <= 2^(2 n^2) eventually.

Use j=(c,t), c in [C], t in [L]. Sample just L more independent
uniform d-rows R_t and issue these and

    D_it=R_t alpha_i + e_it,      e_it independent 2^(n^2)-boxes.

A W-box is uniform on [-W/2,W/2) in integers. These extra
linear labels are concatenated at the selected source in
the raw comparison. They have the same box law as the other
outgoing labels and no destination term. Thus use b_raw
of (29.3) with the source width **increased by L**. Even
the expanded sample charge is negligible because L<=N and
the primitive expansion error is at most poly(N) times
2^(-n^2). At source replacement other rows are generated
around these same extra R_t with their known secrets. No
claim is made in the presence of the selected alpha_i.

Use as public operands

    A_c[t,:] = a_(c,t)+R_t,       V_i(c,t)=T_i(c,t)+D_it.
    V_i(c,t) = A_c[t,:] alpha_i + (q/2) f(i,c,t) + e'_ict,
    |e'_ict| <= E=2^(2 n^2)+2^(n^2).

Each block A_c is independently uniform **within that block**
even given the original P0 and original coins. Different
blocks are not independent. There are I L additional labels,
not I J. The public V scalars are evaluated, not tabulated.

## 3. Real issuance and utility

At each block draw an independent uniform d-column b_c and
write U_c=cut(A_c b_c). For each i,c draw a fresh independent
uniform d-column x_ic. Publish, besides the augmented raw
transcript and U_c, only

    K_ic = alpha_i - x_ic,           P(A_c,U_c,0,x_ic).           (92.3)

Read by XORing the program output at t with

    top( V_i(c,t) - A_c[t,:] K_ic ).

The argument equals A_c[t,:] x_ic + (q/2) f(i,c,t) + e'_ict.
Given any x_ic with an odd entry, the first summand is
uniform over the random row of A_c. Thus the loss in
correctness probability due to threshold crossings is at most

    nu=2^(-d)+(4 E+4)/q.

No independence of that event and the prediction is needed.
The local x'=x_ic+b_c is uniform independent of x_ic and A_c,
as in (92.1). For each record permute the L local addresses by
a common fresh XOR shift, renaming the rows of each A_c and
the corresponding U_c and D data consistently. Evaluate at
the renamed address. Conditional on the shift the presented
A_c is uniform, regardless of the initial public rows a_j.
Thus the mean sign for each fixed original address is at least
delta-2 nu. Use fresh raw data and all fresh masks for every
vote. No averaging over the other blocks or assuming independent
issuances after observing the offset is required.

## 4. Whole-publication comparison

Change only the scalar description at row i, keeping its entire
truth row fixed. Other rows may already be hybrids. At each
block, change its one program for i from the first to the second
side in (92.2), with x'_ic=x_ic+b_c. Do not change K_ic.

**Regenerating context.** Use the supplied A,x,x' to set A_c=A,
b_c=x'-x and x_ic=x, undoing the public address renaming as
needed. Generate the original raw data and secrets as usual.
For each t set R_t=A_c[t,:]-a_(c,t) in the unrenamed order.
Conditional on the original raw coins this is the exact law
of all the independent pads. Generate D from them, recompute
all other A blocks from those very pads, and sample the other
block keys independently. Use b_c also for the other rows in
this block. Their queries have their original independent
laws. All K, all other programs and all other public data are
regenerable from the supplied information and independent
coins. Nothing in that generation depends on the challenged
program coins or which program is supplied. This proves a
cost C beta for switching the entire row, without conditioning
on a fixed A. There is no cost for programming U: it has
exactly (92.1)'s law from the start.

**After the change.** At each block reindex the two independent
uniform columns b_c,x_ic by

    b_c = b0_c-alpha_i,         x_ic = x'_ic-b_c.

Then b0_c,x'_ic are independent uniform even given the original
source data. The selected K_ic=b0_c-x'_ic no longer needs
alpha_i. The only other dependence on it outside the raw data
is in the offset. In *all* uses replace U_c by

    cut(A_c b0_c - V_i(c,:) + (q/2) f(i,c,:)).                   (92.4)

This differs from cut(A_c b_c) only by a pre-cut displacement
of -e'_ict. Conditional on A_c and raw data, each coordinate
of A_c b_c is uniform if its row has an odd entry, because
b_c is fresh uniform. The unconditional exception probability
per row is 2^(-d). A union bound over the J positions gives
the total cost <=J kappa, where

    kappa = 2^(-d) + (2 E+2)/g.

This couples the whole record, including programs at all other
rows that use this U. No other use of b_c survives: all other
queries at this block remain independent, and only row i is
in the second mode. It is important to finish the entire
selected row before changing the raw description.

Equation (92.4) is a total function of the augmented raw
transcript, the common truth row and independent b0_c. Thus
use b_raw and reverse the changes on the second description.
At the two rounding comparisons use only genuine endpoint
data, never a promise on intermediate transcripts. A full
record comparison costs at most

    I (2 C beta + 2 J kappa + b_raw).                            (92.5)

There is no demand for the issuer to compare in the presence
of the rounding error, or on arbitrary fixed pairs. Here all
contexts live at the original nonuniform poly(N) scale, including
the supplied descriptions, all auxiliary fresh issuances and
the final whole-program postprocessing.

## 5. Price, verification, and comparison with Q91

For each instruction look up the two choices by (i,c) and
the single designated public bit by (c,t). Even the address
of this bit inside a block may depend on the block's public
schedule: the compiler calculates the relevant public truth
column once. Do not select different schedules by i or mode.
The same shared control implementation as Q91 Section 5 costs

    poly(n)(I C + J) L^(1-gamma)
        <= 2^((1-gamma/4)h+o(n))

over the positions of one record. Other lookups use at most
I C, I L, J or I indices each, in addition to raw public
queries. Unfold above the lookups, using bounded fan-in o(n)
depth for the arithmetic. These other costs are <=2^(3h/4+o(n)).
Use the same independent majority, exhaustive verification
and fixed public length fallback as in Q91 Section 5. The
number of records is the next odd integer at least
32 n^2/delta^2; eventual failure is <=N exp(-4n^2). The
comparison cost is the repetition count times (92.5) plus
twice this honest failure probability. Count every program
copy and inverse. Any strict fixed slack such as gamma/8
in the final length exponent saving suffices eventually.
Generation and all simulations use bounded poly(N) resources.
Fresh outputs telescope at the requested multiplicities.

Unlike [Q19](phase.md), this direct proof uses just one
modulus and polynomial dimension, without a family of numerical
precisions or a sine-correlation transform. Unlike the
[Q56 reduction](counter-bit.md) it does require negligible
comparison gap initially. In particular neither reduced
requirement is inherited here merely from the similar notation.

Compared with Q91 this asks for L rather
than I addresses, needs an explicit mode, and loses some
saving in the physical price. It removes the need to compare
both step sizes, extra auxiliary directions, or any separate
matrix law for utility. The simplest unresolved task is to
issue the short bit program from either **one** of two random
keys given a public rounded difference of their readings.
Even when this is solved, the array and same-wire handoffs
need independent verification. There is no general reversible
sampler claim here.
