# Q78 and an oracle insertion in a common reference bank

20 December 2026. **Keep, scoped constructive reduction.** See the
[checkpoint](reference-checkpoint.md) for the [Q78](../hamming-pairs.md)
audit. I found no obstruction to that reduction. Its balancing
makes the inter-key distance independent of the two active inputs,
and its extra +1 on the odd tail never changes the high bit.
Use (77.4) on the actual laws, not an independent-keys game.

Here is a separate reference-packing result for [December B](../plan.md).
The cost model is [Q76](../independent-batches.md) Section 1 with
N=2^n, M=2^(b+o(n)), b=Theta(n), r=2^floor(lambda b),
0<=alpha<lambda<1/2, omega<1. Rightmost acts first, whole-product
five-state instructions; same-wire NCT at the outer handoff.
This is a full-publication comparison, not a uniformity claim.
The only black-box input in the bank lemma is the ordinary comparison
of [A](../binary-route/array.md) Section 2. Sections 4 (shortcut)
and 5 also give entirely table-only alternatives. A constrained
issuer is **not** postulated. Section 7 applies the packing directly
to the equal-predicate switch of Q78 without asking for simulation.

## 1. The bank interface

Fix a reference alphabet Z/p, p=2^a, 1<=a<=n^2. First take

    Y_i(m) = F(s_i,m) = u_i g_m mod p,        u_i = U(s_i),         (1)

with arbitrary efficiently produced row u_i of length l and public
columns g_m of that height. Entries are residues. U need not be
linear or injective and the rows need not have any particular law
in the bank lemma. Use l=poly(n) first. Constants can be included
in the vectors. A bundle of poly(n) references per address works
by using more columns. The **oracle supplies the residues only**,
not the lift, generator coins or u_t of the target.

The normal sampler knows all the rows, not a target. It makes
one bank with M addresses and d+1 residues per address, and row
headers. A second sampler gets any designated t, the other rows
and exactly the M values Y_t. Neither sampler needs any constrained
key. They meet the following guarantees:

1. The normal reader gets every reference exactly on every tape.
   The insertion sampler does too, even for an arbitrary table in
   place of Y_t, with no promise that it is of the form (1).
2. On consistent Y_t the complete releases compare with negligible
   gap given all original rows, t, and arbitrary common context
   generated without the fresh bank coins. In particular slot
   programs can depend on their respective masters. This comparison
   is uniform in the rows and t. The insertion algorithm itself
   does not need any target-dependent auxiliary context.
3. All preprocessing work and enlarged nonuniform sizes are
   polynomial in N. For polynomial l the number of packed options
   for the additional reader is polynomial in n **per reference
   read**, not per slot. The M(d+1) residues are batch data, not
   free global options.

The use of (1) is a real restriction. The direct injection needs
an **integer** lift visible at the reference interface. If the
reference consists only of residues, first use the public address
relations in Section 4. In that case there is a simpler, exact
alternative as well. This does not show that a particular
constrained-function construction has such a reference.

## 2. The two samplers

Use d=n^C, C>=3 fixed, ell=2 ceil(n^4/2), Q=2^ell and
B0=2^(n^2) from A. Put Delta=Q/p and H=2^(5 n^2).
Use integer representatives in [0,p) for u_i,g_m. All header
and bank operations are over Z/Q; boxes of width B are iid
signed integers in [-B/2,B/2). Let S be the r by l lifted
matrix of u's.

**Normal.** Draw a uniform r by (d+1) matrix Z, a uniform
(d+1) by l matrix X and an independent r by l box E of width H.
Publish Z and C by rows and one common bank B:

    C = Delta S - Z X + E,            B_m = X g_m.                 (2)

The row notation C here is unrelated to the exponent of n.
Do not publish X,E or their tapes. At (i,m) use the residue

    C_i g_m + Z_i B_m,                                            (3)

round to the nearest multiple of Delta on the circle, and take
its label modulo p. Before rounding, (3) is Delta Y_i(m) plus
an error of magnitude at most l p H. Thus the rounding is exact
eventually, including at the circular boundary. There is no
low-bit carry assumption.

**Insertion with an integer lift.** For now take a table T_m
of integers of magnitude <=(l+1)p^2, T_m=Y_t(m) mod p. To
claim comparison on consistent inputs require T_m=u_t g_m as
integers. For instance, if all honest dot products are in
[0,p), just take T_m=Y_t(m) for every oracle. Take S^-
equal to S with row t zero, without asking for that row.
Draw uniform A0 of shape r by d and theta
of length d, B0-box e of length r, independent X,E as before.
Let h_t be the t-th unit vector. Set

    Z = [ A0 | A0 theta + Delta h_t + e ],
    v = (-theta,1)^T,             Z v = Delta h_t + e.
    C = Delta S^- - Z X + E,     B_m = X g_m + v T_m.              (4)

Only Z,C,B are released. In (3) the new term is exactly
(Delta h_t+e) T_m. Thus every row is correct for **any**
oracle: the lift error is at most l p H + (l+1)p^2 B0 < Delta/2
eventually. This holds simultaneously over all cells; no union
on success is needed. The companion program is just the old
formula on its own header and the common bank. In particular
there is no complementary sum of master keys for it to print.
Exactly one scalar oracle value per address is added along v.

## 3. Complete comparison for consistent insertion

In (2) first use the programmed Z of (4), still computing (2).
This costs at most E_A(r), A's E(r) at the enlarged size: use
the supplied ordinary matrix and response, add Delta h_t to the
last column, generate X,E privately and compute **everything**
from the resulting Z and the known rows. Uniform plus the shift
is uniform. This step never uses theta, e or v.

After that change, work in the honest generation of (4).
Reindex its uniform matrix to X'=X+v u_t. Conditional on the
other coins except X this is still uniform. Then (4) has

    B_m = X' g_m,
    C   = Delta S - Z X' + E + e u_t.

The sign follows from substituting X=X'-v u_t and cancelling
the missing row by Delta h_t u_t. The offset e u_t is an
outer product. Given all these quantities except E, a coupling
of shifted and unshifted boxes fails with probability at most
r l B0 p/H by interval overlap and union. Thus the comparison
cost for the entire insertion is at most

    kappa_bank = E_A(r) + r l B0 p/H.                             (5)

There is **one** change of X for all addresses. The offset is
paid once over the headers, not once per reference use. The
bound survives every fixed polynomial in N since p<=2^(n^2),
H=2^(5 n^2) and the separate supplied term has A's quantifiers.
The only use of u_t in this change of variables is a coupling
of two honestly generated distributions. It is not an input
to the insertion sampler.

## 4. Modular carries and a zero-gap shortcut

The equality of B_m would be false with a naive residue lift:
if u_t g_m=p and the oracle returns zero, the last coordinate
of the discrepancy is p, not zero mod Q. In particular with
p=2 two selected ones already matter. Do **not** replace the
oracle by a rounded high bit of an unknown linear expression.

There is a residue-only version for (1). From the **public**
columns alone, fix a list of j<=l addresses m_1,...,m_j and
coefficients h_m in (Z/p)^j such that

    g_m = sum_b h_m[b] g_(m_b) mod p.

Here is an elementary bounded algorithm over this nonfield.
On the current columns choose an entry of least 2-adic valuation
among nonzero entries. Record its column, permute its row first,
and subtract a multiple of that column from every other one to
zero that entry's row. This is possible since the odd part is
a unit and its power of two divides every entry. Recurse on
the remaining rows and columns. Keep track of subtractions:
each selected reduced column is its original column minus a
combination of earlier selections. Reversing the operations
expresses every original column in the selected original ones.
Stop at zero, including j=0. This computation precedes all
inputs. No system is solved on any oracle values.

Use the following representation **in both samplers**, not
just in the comparison. Replace each row u_i by the j reference
values at the fixed addresses, represented in [0,p), and g_m by
h_m, also in [0,p). These are output coordinates; no master is
required to evaluate this rule on a given table. With oracle Y
use in (4)

    L_m = sum_b Y(m_b) h_m[b]               over the integers,
    T_m = L_m + ((Y(m)-L_m) mod p).

On honest tables the added residue vanishes, providing exactly
the needed integer equality. On arbitrary tables the size bound
holds and all decoded answers are still correct. Pad a zero
dimension by a single zero column coordinate if convenient.

**Simpler in this regime.** Print the selected reference values
directly as row constants, and globally read h_m to reconstruct
each reference mod p when g is fixed independently of the batch.
For a batch-specific public g, charge h_m as batch options instead.
If exact arbitrary-table insertion is
desired, reserve one extra bank table with per-row activation.
Ordinarily all activations are zero and this table is zero.
On insertion use the residue correction above as this table;
activate it at t **only when the table is not identically zero**.
Thus on consistent inputs every printed field agrees exactly.
This proof requires no computational input. In particular (5)
is not claimed to give a stronger comparison than interpolation
for an ordinary explicit low-rank matrix.

## 5. A joint table method for nonlinear references

**Proved, unconditional.** Here is an alternative that uses no
algebra of master keys at all. It can handle full rank across slots,
and does not require the supported addresses of the difficult
readings to be known to the publisher or returned by an oracle.
The savings use the different Q76 prices for a global position
and a batch position.

For one reference bit, write m=(z,x,y) in fixed blocks of sizes
(number of values) D,L,H' respectively, D L H'=M. For a table
T of r slots, form at each z the r individual binary matrices
T_iz of shape L by H'. Fix caps R and K. All the following
operations are on **given output tables**, not on the descriptions
or masters.

1. For each matrix of rank <=R over F2, write it as the XOR of
   R outer products of a column and row, padding with zeros.
   Use first independent columns in their natural order and their
   coordinate rows. For every other matrix set this part to zero.
   Thus the residual is the original matrix on the expensive
   slices and zero elsewhere.

2. At each z form the r by (L H') matrix of flattened residuals
   and take the first independent rows as basis. Whenever its
   rank is <=K, print the basis rows, padded to K, as **one common
   bank** B_1(m),...,B_K(m). Each B_j concatenates the j-th basis
   vector from every z. Record each row's binary coefficients
   c_ij(z) on this basis. These are row constants indexed by z.
   Fixed ties throughout. Use a fixed legal default on overflow.

The exact recovered bit, in the nonoverflow case, is

    XOR_(a<=R) U_ia(z,x) V_ia(z,y)
        XOR XOR_(j<=K) c_ij(z) B_j(z,x,y).                         (6)

The reference oracle of any one slot simply fills its row before
these two passes. In particular there is no need to emulate
the master distribution given any public data. For consistent
insertion the **entire** bank, program bits, default decisions
and pivot selections have the same law, even with row programs
and generation context fixed. In fact one can just couple them
identically. The compiler deciding whether a slice is expensive
uses only the given table; no side information is required.

If every honest residual rank is <=K-1, then on changing any
one row to an **arbitrary** oracle the new rank is <=K. This
uses that the first pass is individual to each row. Neither the
choice of pivots nor the status of the changed row needs to be
stable. This property would not follow for a first pass fitted
jointly to all rows. For an average theorem, requiring only that
the honest ranks fit with probability 1-epsilon suffices, with
no correctness promise on an inserted arbitrary oracle and with
a utility charge <=2 epsilon. Comparison still holds by applying
the same bounded algorithm on both sides, without conditioning
on successful compression.

**Price per reference bit read.** Ignoring factors poly(n),

    batch: K,                global: D [ R (L+H') + K ].            (7)

For example U_ia(z,x) is the XOR, over all D L positions,
of the corresponding row coefficient gated by that global point
indicator of the projected address. The same applies to V and c.
These require no row-dependent address lookup paid at batch price.
For each j use the one batch option B_j at the current address,
ANDed with the separate whole c lookup; there is no factor D in
the batch count. A fixed number of nested ANDs and long parities
costs linear total leaf count, as in
[the whole-product calculation](../binary-route/shares.md#6-literal-price-and-remaining-step):
concatenate identical controlled double transpositions for parity,
multiply two conjugate copies to obtain a controlled five-cycle,
and use constant-copy commutators for AND. Thus (7) includes
the repeated use of basis flags, not just the raw number of
tables. The r private rows select permutation constants at the
same positions. This split of prices matters: the global part
can be much **larger** than r. A different publicly indexed
reference bit at a fixed program position costs another copy.
Nothing permits an arbitrary private addressing operation for free.

One can actually try every balanced split of the suffix into x,y
**separately for each i,z**, accepting the first with rank <=R.
There are at most M trials per slice. The residual, if the
slice fails, stays in the original address order. To read U or
V, each of the D L or D H' point flags can include row constants
choosing whether to test each suffix bit and which value to
require. A balanced AND of these literal tests costs poly(n)
global positions per flag, with no private variable indexing of
a bank. Thus (7) and the one-row rank increment both still hold.

**A quantitative range.** Suppose the local reader uses at most
M^gamma 2^o(n) such scheduled occurrences, also counting all
alternatives, and its remaining options already have strict slack.
Let D=M^(zeta+o(1)), L,H'=M^((1-zeta)/2+o(1)),
R=M^(rho+o(1)), K=M^(kappa+o(1)), rounding powers of two
where appropriate. It suffices that

    gamma+kappa < lambda,
    gamma+max((1+zeta)/2+rho, zeta+kappa) < 1.                    (8)

Then take alpha and omega above the respective exponents
(including the remaining program costs), still strictly below
lambda and 1. In particular with lambda=1/3 one can take

    gamma=1/16, zeta=1/4, rho=1/8, kappa=1/8.

The resulting exponents are 3/16 batch and 13/16 global.
There is no requirement that the first term of (6) alone have
low rank as an r by M matrix, or that the expensive slices have
low rank as L by H' matrices.

For example allow each individual slice either to have rank <=R
or to be a full-rank matrix from a space of dimension K-1 shared
by that z, independently of the low-rank slices. All choices of
which slices use which case, all coefficients and all spaces
may be arbitrary. In the numerical range above one may have
linearly independent whole rows: at z=0 take distinct single-entry
matrices, since L H'>=r; at z=1 take the same maximum-rank
matrix in every row. Thus the method simultaneously allows full
slot rank and maximal within-row rank at some addresses. With a
space per z and independent coefficients, the expensive part can
also vary from slot to slot. High rank by itself is not a proof
that a particular application benefits from this construction.

**Independent rare-slice version.** Even without the space
condition, if for each fixed z the expensive indicators are
independent over master draws with mean sum <=K/4, overflow
probability is <=D (e/4)^K. Indeed the probability that at least
K of them occur is bounded by the sum over K-subsets of products,
at most (K/4)^K/K!. No independence across z or conditioning
on a selected slot is used. K>=n^2 suffices for negligible error
here. This regime allows arbitrary data on the expensive slices.
Independence is a sufficient way to verify the load bound, not a
requirement on a bank that already has the rank guarantee.

## 6. Single-reader handoff and limitations

For precision, consider the following **sufficient task, not an
assumption**. For Q76 let a be one ordinary uniform four-seed
tuple, f=H(a) as there. Let a one-row algorithm draw its private
master s independently and issue a bounded short program P.
It reads a prescribed list of reference bits at m from F(s,m)
in addition to its own data. Require gain delta against f at a
uniform m. Require comparison given a between

    (P, F(s,.))     and     LocalSim(f) = (P',Y'),

with gap beta at enlarged nonuniform poly(N) size. The complete
reference table is supplied here; neither a hidden master nor
an answer program for a newly chosen reference is supplied by
the comparison. The simulator is total on arbitrary f. Each
program must fit a common fixed printed schedule, including any
local public fields and all allowed options after substitution.
For a comparison of two equal predicates rather than simulation,
the same argument compares the two published outcomes with their
references. It does not by itself convert equality-only security
to the displayed one-row simulation.

Independently draw r local instances, then use the normal bank
and compile all reference calls by the same layout. In Q76's
single challenge, retain the supplied slot and original tuples.
For (2), first change the bank to (4) using the **actual**
reference, at cost (5). This applies even conditional on the
existing programs and masters because the bank comparison is
uniform for fixed data with independent fresh bank coins. Then
use the local comparison for the selected slot. Given its
program and table alone, the reduction generates every companion
from the other supplied tuples, makes (4), and compiles the
complete batch. Its distribution on the left is precisely the
preceding inserted one. On the right this is a Q76 Sim requiring
no target tuple. There is no conditioning of the one-row comparison
on a particular target master or on an issued program. For the
table-only constructions simply apply the common procedure to the
one supplied record and all freshly generated companions, with
no preliminary change. The batch gap is therefore at most
beta + kappa_bank, with (5) or zero; there is no r multiplier. The
ordinary gain is unchanged for the exact methods. In the overflow
version choose the design gain below delta-2 epsilon from the
start. Q76's separate other terms, fresh-batch schedule, final
check and exact every-tape fallback remain in force.

For (2)-(4) polynomial-width modular products, sums and nearest
label rounding use depth O(log n) by partial products, carry-save
addition, final carries and a shift. Fixed fan-in-two unfolding
and controlled-cycle conversion therefore need poly(n) options
per use. For (6) use (7)-(8) instead. A reference controlled
choice of two even permutations uses a constant number of copies
of the controlled bit by fixed group identities. Reserve locations
for **all** choices at each position. The local program cannot
consume an extra raw M-bit table per slot. The final price uses
Q76's min(1-omega, lambda-alpha, 1-2 lambda) and its same pins
and address changes. All generation, including evaluating supplied
references and elimination on explicit tables, is bounded poly(N).
Only sufficiently large n are used; finite cases are as in Q76.

## 7. Direct use with Q78, without a local simulator

Take exactly the actual ordinary and mixed draws of Q78. Let D0
denote the **full mixed comparison context**, including the two
candidate strings y0,y1 and the generation coins. A one-row
algorithm gets the allowed patterns/layout and one candidate string,
with a slot index i. It uses a fresh independent reference master
and its own private coins. Seek ordinary gain delta only on average
over an independent uniform i and address, and compare

    (D0, i, P_i(y0), F(s_i,.))   versus
    (D0, i, P_i(y1), F(s_i,.))

for independent uniform i, gap beta_1. Here F is the local
reference, not the Q78 predicate. Draw fresh local randomness in
each experiment. In particular supplying D0 does **not** supply any
local master. No local simulator, security for jointly issued
keys, or pointwise-in-i comparison is used. Even if one wants
issuance from the literal pattern list alone, generating the list
from the Q78 data is allowed.

Use the common schedule with independent local calls at the r
slots. For a table-only bank let H_j be the complete publication
with slots through j issued on y1 and the others on y0. For a
test of these publications, use its supplied uniform i by calling
the other slots on y1 for indices below i and y0 for indices
above i. Draw their masters and coins independently conditional
on D0 and i, and apply the table rule to all the references,
including the one supplied record. The **signed** difference of
acceptance probabilities is

    (1/r) sum_i (Pr[accept H_(i-1)] - Pr[accept H_i])
       = (Pr[accept H_0] - Pr[accept H_r])/r.

This proves beta_78 <= r beta_1; it does not bound the average
of absolute conditional gaps by a marginal comparison. For the
bank of (2) insert at i before the program switch and uninsert
afterwards. Both neighboring normal-bank distributions are within
kappa_bank of their corresponding inserted distributions for each
i, so beta_78 <= r (beta_1 + 2 kappa_bank). In the one-record
comparison only the inserted law is produced. **Every companion
uses its own master, never the challenge master.** This remains
true when the two strings or patterns are arbitrarily correlated
within D0. No success event or pivot selection is conditioned on.

Use Q77 (77.4) with this beta_78 and the stated ordinary gain
(subtract 2 epsilon if using the overflow version). The Q78 TV
estimate is still not charged. In particular this route does not
demand that the reference table be simulatable from the predicate
values. It also does not justify a comparison omitting that table
from the one-row observer.

**Open.** I do not have a general homomorphic insertion for an
arbitrary constrained-function reference, or a short local issuer
with the displayed comparison on an admissible reference family.
In particular, supplying just a truncated or noisy function of
a linear form is not supplying the lift in (4), and (8) alone
does not give a rank bound. These are constructive special regimes
for reference packing, not a full comparison-B proof. No primitive
testing or additional security premise is used.
