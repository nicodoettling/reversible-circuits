# Q235. Split the two scales with two independent edge masks

21 December 2026 on 146675c with direct drafts.
[Q234](linear-deletion.md), [its audit](constructive-resume/linear-deletion-audit.md),
[ordinary binary input](constructive-resume/omission.md) Section 1.
**Author conditional reduction, not a deletion theorem.** Each
new task has uniform, independent coefficients, even on the
short axis. The wide dictionary and a tile coefficient never
have to occur in the same task. The only extra premise is the
same ordinary binary decision input as Q234, at the explicit
sample counts below. The proof does not supply a response's
private data to any reduction.

B: for every fixed polynomial source bound on n-wire positive
NOT/CNOT/Toffoli words (distinct wires, rightmost gate first),
bounded poly(N=2^n) generation, exact same-wire action for
every tape and common length Theta(N^(1-eps)), constant eps>0.
Compare entire words given both spellings, including unequal
lengths, for nonuniform poly(N) tests and poly(N) fresh calls
with negligible gap in N. The constant budgets here refer
only to the base of the signed recursion.

## 1. Three linear tasks with the same noise distribution

Use the Q234 dimensions. In particular l=T^2 slots per
group, T groups per subbank, M=m W^2 addresses, W>=T^1024,
k=T^12, delta=T^(-6), p=k+l Rbase<=T^13, and K=2 k_b,
k_b=2^(2 floor(b/8)), k<=K eventually. Use Q234's global
M by K dictionary D and its first k columns G, and the
m independent W by p panels P of a single group. Work
over F2. For a table of coefficient vectors v[t,:,y]
of length p write

    (P v)[t,x,y]=P_t[x,:] v[t,:,y].

These are not a single p-bit seed repeated across all tiles.
In contrast, a K-bit coefficient for D or a k-bit coefficient
for G is common to the entire M addresses of the slot.

In each individual task the slots are independent given
the dictionaries. Use exactly this noise law per slot:

    N = e B + eta + zeta,                                     (235.1)

where e,B are as in Q234 (including the switches on the
right factor). eta,zeta are independent full M tables of
iid rate-delta bits independent of e,B. Include in the
test all underlying coins, also disabled B entries. Each
task gets a fresh uniform coefficient record per slot,
independent of the entire noise tape. Its requested answer
is the indicated linear read plus N:

    Global:      D a                   (a uniform K bits);
    Link:        G s + P v             (s uniform k bits, v uniform);
    Local:       P b                   (b uniform as v).

Each printer receives its own dictionaries, all its exact
answers and all its records in Real. In Delete at i give it
the answers (also at i) and all records except for a zero
replacement at i. Require bounded total operation even for
an arbitrary i-th answer. Compare the full publication given
the exact same dictionaries, answers, coefficient records
and noise tapes, with the original joint-context convention.
The test knows which record is changed. No challenge in this
list is conditioned on a fixed sampled P or D.

A sufficient goal in EACH case is Boolean gap <=1/(2048 C)
and honest probability <=1/(4096 C) that errors at slot i
exceed M/(4T), with C=2^100, at the same enlarged polynomial
sizes and Q234 price. This uses average designated probability
for each prescribed slot, not a simultaneous accuracy promise.
An implementation with agreement on a different contract,
for instance just on individual reads, is not being assumed.

## 2. Positive construction from the three tasks

Let the supplied Q234 record and answer at any available slot
be (z,X) and Y, where in genuine trials

    Y = D z + P X + e B,      X=H B.                            (235.2)

Independently per slot take uniform s,v as in Link,
a fresh independent star tape e*,B* for the same product
law, and full tables f,g,h of independent rate-delta bits.
Write J for the coordinate embedding into the first k
positions, so D J=G. For the two edges define

    A = G s + f + e* B*,         B0 = P v + g.                 (235.3)

The actual records and answer tables given to the three
procedures are

    Global:   a=z+J s,        YG = D z + A + h;
    Link:     (s,v),          YK = A + B0;
    Local:    b=X+v,          YL = Y + D z + B0 + h.            (235.4)

This uses no factorization of Y or X; in particular e,B
in (235.2) are not inputs to this construction. The pair
of f,g masks is on edges Global-Link and Link-Local. The
additional h runs directly between Global and Local to
balance their noise laws. It never needs a decision change.

On every tape YG+YK+YL=Y. Run all three Real calls with
independent private coins at the respective inputs, and
XOR their reads. Their honest minority of bad addresses
can be charged by union bound, without independence.
The actual outer Real still verifies and corrects or
uses its all-tape fallback. On a missing record in the
Q234 simulation, take **two independent uniform M-bit
tables** as YG,YL and use YK=Y+YG+YL there. Run all three
Delete calls with that record zero. Elsewhere follow
(235.3)-(235.4) unaltered. This construction needs to
know the designation in the simulation. In Q234 Section 1
the zero replacement need not be explicitly marked. Here
use the first zero record in that call if present, otherwise
run Real. In genuine data any unintended zero costs at
most l 2^(-K) by the z block. Alternatively the Q234
outer Real and Delete algorithms may be different, as
in Q231, with the simulation receiving the designation
and Real never receiving it. In this alternative no
zero-detection convention or loss is required.

## 3. Three changes before the first mask switch

For the uniform records calculated in (235.4) the respective
noise tapes are

    Global:   e* B* + f + h;
    Link:     e* B* + f + g;
    Local:    e  B  + g + h.

These are not mutually independent. However each task by
itself has **exactly** Section 1's law: a is uniform by z,
(s,v) by direct sampling, b by v even conditional on
the actual X and on all original e,B and H. This is the
point of masking the whole p by W matrix in every tile.

At fixed designation on full genuine trials, first replace
the Global Real channel by Delete, then Link, then Local,
keeping their requested tables in (235.4). The following
bounded postprocessors regenerate every alias, other channel
and original context from each task's own comparison tape,
which includes the true original records.

1. For Global draw fresh s,v,g and original H,B,e, independent
   across slots. Use z=a+J s and the supplied e*,B*,f,h.
   Draw P independently. This gives Link and Local literally.
2. For Link take G as the indicated columns of D, extending
   it independently to K columns. Use the supplied s,v,
   e*,B*,f,g. Draw z,h and the original H,B,e independently.
3. For Local use its e,B,g,h. Draw independent H to form
   X=H B, put v=b+X, and draw D,z,s,e*,B*,f independently.
   Because v was uniform, this is the exact joint law, even
   given the unmasked right factors and all their switches.

In each case use the same D,P wherever they occur, and run
the other channels in the designated Real/Delete states.
The other groups can be regenerated conditionally on D.
All outward Q234 computations use their prescribed full
tapes. Correlations at the two ends of each edge are copied,
not resampled. The loss is the sum of three single-designation
gaps. None of the three proofs asks for chosen records or
a comparison at a specific key.

## 4. Now switch two ordinary responses

Only after all three changes, at slot i the new s,v are
used in the visible computation **only through A,B0**.
The outer test knows z,X,H,e,B and Y, not the fresh s,v
of this internal construction or the added mask tapes.
Neither of the following reductions needs an opening of a
target edge. They are not valid during Section 3.

* For A use the ordinary binary matrix with M rows and k
  columns as G, extend independently to D, and add the
  sampled e* B* to the given response. All other columns
  and slots use their real tapes. Use this same A twice
  in (235.4). The uniform replacement remains uniform
  after the translation. No s or f at i is used elsewhere.
* For B0 switch the m W columns (t,y) in order. Take the
  ordinary W by k matrix as the first k columns of P_t,
  and extend its remaining p-k columns independently.
  Add their product with an independently sampled uniform
  (p-k)-vector to the challenge response. The genuine case
  has exactly the full uniform coefficient law for that
  column, with error rate delta, not 1/sqrt(p). Sample
  all other columns in the current hybrid independently
  conditional on their actual panels, including those
  using that same P_t. The given P_t also occurs in the
  original target Y, which is computed from its original
  full private inputs, not from v. No changed v or g
  entry is needed. Use the same column at both ends.

At the end A,B0 are independent full fair vectors given the
original data. Conditional even on h, (YG,YL) are independent
fair and YK has the value used by the actual simulator.
No extra table is disclosed at this stage. In particular
the simulator is implementable with no z or X of its own
at i even for an arbitrary supplied Y.

With eta_L the enlarged ordinary Boolean gap with L rows
and dimension k, a conservative Q234 Boolean charge is

    3/(2048 C) + eta_M + m W eta_W + 2 l 2^(-K),

and the honest overflow probability is at most
3/(4096 C) + l 2^(-K). The last terms are optional as
in Section 2. These meet Q234 eventually. M,W,N and
the number of changes are polynomially bounded in k with
fixed exponents. The independent-mask tree here is only
on three *positive* calls; no extra level of signed
amplification or polynomial loss on a constant gap
is needed.

## 5. Physical price and a new joint lift

Each of the three tasks has its own printer; all use the same
layout and physical slot assignment, without independently
randomizing the designation. The numbers of global and group
actions add, up to the constant parity overhead. The same
holds for evaluation even if two procedures use the same
control matrix. All choices, clear branches, correction lists
and dummy fields are included. Private operations, in particular
the extra uniform tables at i in the simulation, are bounded
poly(N). The three full answer tables per slot are **not**
printed. The same Q234 outer dimensions and asymptotic price
poly(n) M/T global, poly(n) T per group and poly(n) T^2
per subbank suffice.

The direct prime votes of Q234 apply without marks. At any
address there are at most d possible left hits and 2l new
noise bits. They are independent at this address, even given
all B and flags, and each has probability delta. Hence the
probability of more than n hits somewhere is at most

    M ((d+2l) delta)^(n+1) <= M (3 T^(-3))^(n+1)
                              = 2^(-Omega(n^2)).

This bound is per task. The votes are affine in their uniform
records. It proves utility only.

More importantly, for a *single* present task, consider all
monomials through degree three in its addressed coefficient
entries, with arbitrary issued coefficients after lifting.
Here are sufficient physical budgets in the precise cases:

* In Global allow arbitrary global tensors on the K dictionary
  positions, constant across addresses. Each fixed tuple of
  D positions uses global controls on the original M addresses
  and a coefficient by a row action. All monomials through
  degree three therefore cost O((K+1)^3) global options up
  to polynomial factors. This holds for arbitrary tensor
  entries, not just outer products.
* In Link and Local, the features at (t,x,y) are G[t,x,y,:]
  (in Link only) and P_t[x,:]. Allow an arbitrary coefficient
  for each monomial **separately for every (t,y)**, even
  those on G alone. Each such coefficient uses a single-axis
  scan costing mW=M/W. A P input is similarly a (t,x)
  scan, and a G input is just a global addressed control.
  Fixed-degree products of such scans pay the sum, up to
  constants, by the parity/product rule of Q228. The
  total is O((1+k+p)^3 M/W) global up to polynomial factors.
* Additional poly(n) named full controls per group, for
  instance the prime bucket sums, can be used as factors.
  Group the polynomial by monomials in those particular
  controls **before** rendering, evaluating its entire
  dictionary part first and multiplying the group bits
  afterwards. This gives poly(n) group occurrences, not
  that cost for each dictionary tuple. For a fixed number
  of named controls selected by slot from banks of size T,
  the slot selection after grouping costs O(T) per group
  up to polynomial factors. It is not a free expansion
  in all triples of the entire T-bank.

The global estimates remain within budget even with T^40
copies: K^3<=2^(3b/4+3), p<=T^13, W>=T^1024 and
v=log2 T<=b/65536. This margin is for **global** costs only;
a product involving a full group control still needs the
preceding grouping or its own price proof. In particular
one may take polynomial-in-n many independent coefficient
arrays containing all coordinates of their degree-three
lift. The actual scalar exponent remains
2^(h-floor(b/65536)+o(n)) as in Q234.

This separation matters for the full input class. In Q234
an unrestricted coefficient on one K-bit position paired
with a local position at every (t,y) would use K p M/W
entries. The preceding price argument no longer requires
that array. It does *not* state that every nonlinear
calculation on the original votes splits: separate
algorithms with the three full comparisons are needed.

**First open operation.** Construct the whole-view deletion
comparison on these uniform records. In particular a lift
preserving one polynomial value is not a guarantee of
agreement when the three or more inputs to a majority
change. The statement of this reduction is conditional
on the three publications and the separate upward proofs.

## 6. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_scale_split.py

[Results](scale-split-results.json). The two-bit coefficient
calculation covers 65536 assignments including all five
realized noise bits. It checks the three output formulas,
their XOR, and equal multiplicities for each marginal
coordinate change, without assuming independent post-change
records across the three tasks. On two-bit full tables
1024 assignments give the 16 equiprobable splits per fixed
context. A further 4096 checks cover the cubic affine
expansion. These are counts and algebra, not tests of
any security claim. [Internal review](
constructive-resume/scale-split-audit.md) confirms the
three changes and the shared edge argument of Sections 1-4.
