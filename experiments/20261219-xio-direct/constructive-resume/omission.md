# A parity helper, column certificates and row replacement

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Contract](../plan.md), [checkpoint](omission-checkpoint.md),
[previous certificates](certificates.md),
[four-stream leaf](four-stream.md), [two-hole proof](report.md).
Author proof. **Partial. Unrestricted B open.**

**Prefer this to the simultaneous fair printer.** The new
bank really uses the source keys. It has short physical size and
a proof of the required utility for *arbitrary* local incidence
patterns. There is also an exact all-tape implementation of that
utility for Real. Its comparison is proved through a block of
row replacements, not yet with the required probability over a
uniform slot. I give the remaining finite probability calculation
below. No comparison for the new objects is an input.

One common table lets the proof switch which one of r+1 keys
is absent. In an intermediate coupling the row coefficients
differ in **one row only**, not in all its neighbors. The new
certificates are chosen in the *column* direction. They can
tolerate many errors at a column without naming any error site.
A compatible choice for both sides exists with overwhelming
probability. The publisher must issue actual choices; mere
existence is not a comparison of the choices. Sections 5-7 give
an algorithm for changing the coefficients before issuance,
and quantify where its coupling works.

Section 8 treats a different use of the same parity helper:
a common erasure envelope as suggested by the user. It proves
the double-witness rule, specifies exactly which fields the two
ordinary replacements may generate, and gives a constructive
variant that removes the need to cover *every* individual
error. Neither variant assumes access to an omitted noise.

## 1. Scope and parameters

Comparison B: N=2^n, every fixed polynomial source bound s(n),
positive NOT/CNOT/Toffoli with distinct wires and unordered
controls, rightmost acts first. Exact on every bounded fair
tape, same n wires, time poly(N,s), no setup, public length
Theta(N^(1-eps)). Give both equivalent spellings including
unequal lengths, full words and public data, to nonuniform
poly(N) tests with poly(N) fresh calls; require negligible-in-N
gap uniformly. Not a uniform sampling question.

Use the actual leaf F on u bits from [four-stream](four-stream.md).
At n/4<=h<=n-3 use

    a=floor(h/2), b=h-a, I=2^a, J=2^b, w=2^floor(b/2),
    L=least power of two >=J n^2,
    E=2^o(n) the frame power of two, M=E L, u=4 E w.

F is the product of two streams plus two pad streams in F2,
each stream E separate R evaluations on w bits apiece. Write
t0>=1 for the fixed locality bound of R after composition,
D=4t0. Each coordinate has a public truth table f_m on the
list J_m of distinct positions used there, of length <=D.
Repeated positions are folded into f_m. All incidences, even
ones with arbitrary fanout and overlap, are allowed in the
utility proof. Use the same t0 for the leaf threshold

    d0=2 max(1,t0), P0=5(2^(2d0+1)-1), C0=2^(10 P0+30).

Change the batch and choose the number of projections as follows:

    v=floor(b/(1024(D+1))),      k=2^(8v),      p=2^(-4v),
    r=2^(2v),                    T=2^v.

Take large n, so k>=1, r divides I, T>=16 and T/8 integral.
The T copies will be combined by an XOR with address-dependent
coefficients, **not** by expanding a Boolean majority on their
private keys. Even though T grows as a fixed power, all matrix
and sampling costs are poly(N). Prices appear in Section 9.

The ordinary terms are the independent ones of [Q8 Section 1](
../sparse-transfer.md) and [Q9 Section 2](../common-affine.md):

* eps_L for uniform-matrix, uniform-secret binary decision LPN,
  k bits of secret, u samples, independent Bernoulli(p) errors
  versus independent fair responses, with p=k^(-1/2). See
  [Low Noise LPN, Definition 1(3)](https://eprint.iacr.org/2015/013.pdf#page=6)
  for the binary comparison as used in Q8. Use the stated
  polynomial-sample and nonuniform-size version, not a result
  transferring any other noise rate.
* eta_R the sum of ordinary Boolean generator gaps for one R,
  using only [Jain, Lin and Sahai, Definition 3.3](
  https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14).
  Use the uniform local generator with fixed polynomial stretch,
  a fixed composition count j with (1+tau)^j>5 for stretch
  exponent 1+tau, and truncation to L as in the leaf. The
  generator terms here are for a fresh independent pad not
  supplied with its seed.

All inequalities below keep these gaps at the corresponding
enlarged nonuniform sizes, including generating the entire rest
of the bank and all subsequent processing. The dimensions k,w
grow as N^Omega(1), so u and all these sizes are polynomial in
the respective parameter. Only ordinary negligible terms under
those quantifiers are used. The envelope discussion explicitly
distinguishes a proved special sampling rule from any joint
law for which a new proof would be needed.

## 2. Two genuinely different issuers

Index actual slots by 1,...,r, and reserve 0 for a helper.
For actual inputs s_i write Y_i=F(s_i). In Sim, Y_t is the
supplied arbitrary string at the target, not recomputed. The
two algorithms are:

* Real: choose U uniform on M bits. Omit 0. Use all r input keys.
* Sim: draw a uniform u-bit helper key s_0, set
  U=F(s_0)+sum_{i=1}^r Y_i, omit t. Use s_0 and all r-1 actual
  companion keys. No s_t is supplied or inferred.

Use Y_0=U+sum_{i=1}^r Y_i, even in Real. For every index
j=0,...,r and projection l=1,...,T independently take a fair
u by k binary A_{jl}. For the omitted index o take independent
fair u-vectors B_{ol}. For each j!=o draw independent uniform
k-vectors x_{jl}, independent length-u Bernoulli(p) vectors
e_{jl}, and put

    B_{jl}=s_j + A_{jl} x_{jl} + e_{jl}.                         (1)

At j!=o only, retain x_{jl} privately for initialization.
**No x or e at the omitted slot is an argument to any further
operation.** In particular no condition on the omitted errors
is imposed when drawing any other slot.

Form the same ordered public dictionary for each l:

    H_l(m) = (1, U_m, (h_{jl,S}(m))_{j=0..r, |S|<=D}),

    sum_S h_{jl,S}(m) z_S =
        f_m((B_{jl}[q]+A_{jl}[q,:] z)_{q in J_m}),              (2)

using squarefree Boolean monomials z_S. Let K=sum_{j<=D} binom(k,j),
d=2+(r+1)K. All vectors in (2) have the same d positions,
including zeroes. H_l uses the **supplied** masked fields of every
slot, even the omitted one. Denote by b_U the coordinate row
selecting U. For j!=o let P_{jl} be the length-d coefficient row
supported on its own block with entries (x_{jl})_S. Thus

    P_{jl} H_l(m) = F(s_j+e_{jl})_m.

Form an r by T array Z of d-vectors, with *no* stored row 0:

    Z_{il}=P_{il}                       (1<=i<=r, i!=o),
    Z_{tl}=b_U+sum_{j=0..r, j!=t} P_{jl}  (Sim only).            (3)

Sim needs real private projections at every companion for (3).
U itself is just one M-bit word. It is not r independent table
slots. No computation from r arbitrary supplied answer strings
is claimed.

## 3. The exact changed direction

For a fixed index t and fixed source keys in a genuine
comparison, make these changes in order.

1. In Real set U=F(s_0)+sum_{i>0}Y_i, with a fresh independent
   s_0 used only through F(s_0) here. Cost <=E eta_R by the last
   independent pad of that key, block by block. The entire
   subsequent rule can use U and Y_0. It still omits index 0.
2. Install (1) at 0, one projection at a time, retaining omission
   0 in (3). Cost <=T eps_L. Supply the actual ordinary matrix,
   add known s_0 to the response, and recompute all of (2) and
   the rest. The other masks and keys can be generated with
   independent coins. No operation uses the helper projection's
   x or e except through the fields of the challenge. One may
   know s_0 for this change after the preceding pad step.
3. With (1) true at **every** index, compare the two rules (3)
   followed by the proposed publication. Only for this proof
   step can we generate all the projection coins. Its price
   is treated below.
4. With omission t in (3), erase (1) at t to independent B's,
   reversing the ordinary change for <=T eps_L. The reduction
   may use the known original s_t to translate the response
   and Y_t to form U. The actual simulated postprocessing needs
   only Y_t, no selected key. All the other keys, including
   the helper, have independent projection coins. The result
   is Sim precisely.

In step 3 define at each l

    D_l=b_U+sum_{j=0}^r P_{jl},
    E_{jl}(m)=P_{jl} H_l(m)+Y_j(m),
    Delta_l(m)=D_l H_l(m)=sum_{j=0}^r E_{jl}(m).                (4)

Then Z^(0) and Z^(t) are identical except for adding D_l to
row t at each l. **The same D works for every t**, including
when some P H readings vanish or coincide. This change uses no
new assumption. All of U,A,B,H,Y are identical in the coupling.
Only U,A,B and the final instructions and choices need ever be
released. In particular neither Z before processing, the changes,
error marks, solver decisions nor any intermediate candidate
are issued separately.

## 4. Column certificates: utility on all layouts

For a candidate Z and column m require a binary T-vector l_m with

    sum_l l_m[l]=1,
    sum_l l_m[l] Z_{il} H_l(m) = Y_i(m),   1<=i<=r.             (5)

Here and below sums in equations on vectors are over F2.
The l_m are column certificates. Test all systems by binary
elimination in fixed order. Equivalently l_m must be orthogonal
to the r error vectors at m and have odd weight. No rank or
uniqueness promise is needed. A consistent Z gives an exact
bank: use the first solution by a common rule at each m, return
the left side for the requested slot. An inconsistent initial
Z uses a fixed dummy for now. Sections 5-6 preserve consistency.

At either honest initialization (even Sim on an arbitrary
supplied string), a sufficient condition for a common clean
projection at a fixed m is that none of the r nonomitted
input errors hits J_m in that projection. The omitted reading
in (3) then agrees by U. For the two initializations of step
3 together, use all r+1 actual rows. Put

    q=(r+1) D p <= 2 D 2^(-2v).

A projection is bad at m with probability <=q. This uses
independence of the errors from the public index list, not
independence of outputs. Across projections at this m there
is independence. A clean projection provides a unit-vector
solution, so

    Pr[any inconsistent initial column] <= M q^T.               (6)

The same bound covers failure to have simultaneous solutions
in step 3. It is negligible in N. There is no factor r M
for choosing separate certificates. The same vector per
column works on all r rows, even when the dirty projections
have arbitrarily many bad entries.

A stronger slack event will be useful. With probability at least

    1 - zeta,  zeta = M 2^T q^(T/4),                           (7)

every column has >=3T/4 clean projections for the joint
initialization. Indeed use a subset bound on T/4 bad projections.
Take zeta clipped to one; eventually it is negligible. This event
is used only for analysis at step 3. The actual solver never
asks which projections are clean.

**Why not just issue the shared solution?** On this event the two
systems have a common solution at each address. Their separate
solution sets need not be equal. More importantly the two arrays
Z from (3) themselves choose different row actions. Choosing
a solution for each independently or even supplying the same
one in the proof would not compare the words. The next step
changes the actual array before it is rendered.

## 5. A row solver with no use of the incumbent row

For a consistent table of coefficients delete row i temporarily.
For each m let L_m be the nonempty affine set in (5) with row i
omitted. A proposed new row z=(z_1,...,z_T) is legal exactly
when for every m at least one member of L_m achieves Y_i(m).
Its forbidden values at m make up a single affine flat:

    F_m = {z : sum_l a[l] z_l H_l(m) = 1+Y_i(m)
                                      for every a in L_m}.      (8)

To compute (8), impose the given equation on a base point
of L_m, and the homogeneous equations on a basis of differences.
Let d_m=dim span L_m=1+dim_aff L_m. Because H_l starts with
one, the map to the T predicted values at m is surjective;
(8) has codimension d_m. In particular a fresh uniform d T-bit
row fails here with probability exactly 2^(-d_m), independent
of the value of the desired bit. This is a geometric identity
about the row solver. It makes no claim that an emitted
coefficient is uniform.

Use the following bounded rule, which is intentionally total
even when later tests fail:

1. Draw n independent uniform proposals for this row. Take
   the first outside every forbidden flat if any. This test
   has no input from row i, only from the other rows, H and Y.
2. Otherwise start with the entire row space A. Scan all (8)
   repeatedly. Skip disjoint flats. Whenever F_m cuts out a
   relative affine hyperplane of A, impose its complement
   in A (one binary affine equation). Restart in fixed order
   on each change. These equations preserve **all** legal
   candidates. If a flat contains A, report no candidate.
   On an initially consistent update containment is impossible:
   the old row is a witness, not needed by this procedure.
   There are at most d T strict reductions.
3. Among flats still meeting A take up to n of highest relative
   mass, with public ties, as a set J. On A use the function

       g(z) = 1[z avoids all J] - sum_{m notin J} 1[z in F_m].

   Its uniform mean and each conditional mean after fixing
   coordinates in an affine parameterization of A are computed
   exactly: inclusion-exclusion on J uses at most 2^n systems
   of affine equations, other terms use individual intersection
   dimensions. A disjoint flat has zero weight. If the mean
   is positive, fix one free bit at a time to maximize conditional
   mean; the resulting row avoids every forbidden flat. Otherwise
   the procedure may report no candidate.

These operations are polynomial time in N, with dyadic
probabilities of polynomial bit length. In particular the
procedure deterministically finds a legal candidate if only
<=n nonempty forbidden flats remain after forcing, since a
legal point then gives strictly positive mean. A simpler
sufficient condition is sum of remaining relative masses <1.
It handles a unique remaining column choice at **every**
address, even if a naive uniform proposal would seldom fit.

For the actual issuance process slots in a uniform cyclic
shift of their fixed order (r is a power of two), using fresh
proposals per slot. On success install the candidate, otherwise
keep the old row. Neither the order nor a success bit is needed
for the reading. Retain the final Z only. Recompute the final
l_m by the common rule of Section 4. Feasibility after each
success follows from (8); earlier choices of l_m are not kept.
Hence (6) still holds. In Real one can check directly and
substitute a clear evaluation of each F on initial failure.
This gives exactness on every tape at cost <=M q^T in comparison
when replacing the unchecked Real by the checked Real. No
analogous clear fallback requiring s_t is run in Sim.

## 6. A proved coalescence interval

In step 3 couple order and proposals. On (7) the array at any
time after j single-row operations differs from its own initial
array in at most j rows. At any m the affine odd vectors
supported on the originally clean projections satisfied **both**
initial arrays. Each new row imposes at most one more equation
on them, but those particular equations might be inconsistent.
Use rank, not consistency on the clean subset: the span of
the original error rows has rank <=T/4, and each replacement
raises the full rank by at most one. Since consistency is
preserved, after deleting the current row the actual L_m
has span dimension at least

    d_m >= T - T/4 - j.

Indeed the orthogonal complement of the remaining errors has
this dimension or more, and its odd slice spans it whenever
nonempty. This argument works separately on both trajectories
without assuming they have already agreed.

Put b1=T/4. During the first b1 operations the first uniform
proposal succeeds in both runs except with total probability
<=2 b1 M 2^(-T/2), by (8) conditional on each history and the
union bound. On this success and t among these b1 positions,
the arrays are identical immediately after the t update. This
is because before then the original difference is confined to
row t and the same new rows have been installed elsewhere.
Everything thereafter, including the final coefficients and
column certificates, can use identical randomness. In particular
the cost at the middle comparison is at most

    1 - b1/r + zeta + 2 b1 M 2^(-T/2).                        (9)

The coalescence statement conditional on t being early is strong;
**the unconditional bound (9) is not sufficient**. A fixed
uniform target is not guaranteed an early operation. Giving
its location to Real, or charging only the early branch of the
coupling, would change the problem.

This calculation also proves the whole utility and switch
for a prescribed set of b1 slots using a deterministic order
putting them first. That is a check on the construction, not
the unrestricted target. No formal new premise is used at the
later positions.

## 7. A more local comparison bound for all positions

Here is a precise remaining calculation for the actual sweep.
Consider the paired histories up to the update of t. Stop on
the first earlier update whose installations disagree. Before
stopping, the other r-1 rows are equal and t is untouched.
Run the two solvers with the same proposals and deterministic
ties. Write F_m^0,F_m^t for the forbidden flats of an earlier
update on these histories. They agree if Delta_l(m)=0 for
every l. In fact they agree whenever the two t equations
restrict the same subset of the affine solutions obtained by
omitting both t and the update row. This includes the case when
that last set has size one: both t equations must hold there
by current feasibility on both sides.

For each earlier update i let

    a_i = sum_m Pr_uniform[z in exactly one of F_m^0,F_m^t].

This is a geometry calculation: an individual term is
2^(-d_m^0)+2^(-d_m^t)-2 Pr[z in the intersection], with the
last probability zero for inconsistency and otherwise 2 to
the negative rank of the stacked equations. Let

    b_i = min(1, sum_m 2^(-d_m^0), sum_m 2^(-d_m^t)).

Take c_i=0 if both deterministic fallbacks (forcing and the
conditional-mean rule) make the same installation, including
if both keep the incumbent. Otherwise take c_i=1. For a reached
history a valid conditional split bound is

    f_i = min(1, n a_i + c_i b_i^n).                             (10)

Indeed a proposal can be legal on just one side only if it
falls in an individual symmetric difference. If no such proposal
occurs, the first successes coincide or both lists fail, with
probability of the latter <=b_i^n. This argument uses a common
proposal list, not independent draws from two affine sets.

At t **all** the forbidden flats are common, since the current
row has been dropped. There is no term a_t. Take c_t=0 if
the common deterministic fallback produces a candidate or the
incumbents already agree, otherwise one. Then f_t=c_t b_t^n
bounds failure to coalesce. After coalescence all subsequent
processing is identical. By first disagreement and (6), the
full comparison for the exact Real and the stated Sim has bound

    E eta_R + 2 T eps_L + 2 M q^T
      + sum_{j=1}^r E[1[step j reached before or at t] f_{i(j)}].
                                                                    (11)

For this definition of reached, neither initial dummy nor
earlier split is allowed. The M q^T terms pay for an initial
joint failure and for substituting the exact Real. This is
overcounting on purpose. It also works if a dummy happens to
be accurate. One may charge actual coalescence events instead
of the union estimates. All auxiliary keys may be fixed in the
coupling before the proposal lists are drawn.

The first missing estimate is a bound, for example 1/(32 C0),
on the last term of (11) averaged for iid original keys and a
uniform independent t at the leaf sizes. It is not assumed.
Equivalently one can work with the probabilities of premature
split and failure to install at t instead of trying to make
(10) tight. The rank lower bound from Section 6 ends before
a typical t. At a late step, small affine choice spaces might
help via forcing or might give different restrictions in the
two prior histories. Neither sparsity of the *initial* error
vectors nor existence of a joint column certificate controls
that process in the present proof.

## 8. Envelope variant and the omitted-slot constraint

### 8.1 Exact condition for one projection

Use just one projection in (1)-(4). Write R_j for a private
set of addresses containing the support of E_j, determined
using the supplied slot (an upper bound suffices). Given an
omission o, take

    K_o = union_{j!=o} R_j.

Ignore positions of K_o, and solve, for every actual row i,
the **public** linear equations z_i H(m)=Y_i(m) for m outside
K_o. Use a fixed common solution rule, not the particular
witness (3). It is consistent since (3) works there, including
the row filled by parity. Restore all positions inside from
the known Y, by an address list with one value per slot per
address. Cap at R=ceil(M 2^(-v)), with a common bounded dummy
on excess. The real branch can use the exact clear fallback
on excess. The capped list fits the revised price in Section
9 with its own R term.

In the fully populated coupling define J_j as the addresses
of R_j belonging to no other R. Then

    K_0 symmetric-difference K_t = J_0 union J_t.                (12)

Indeed a multiply witnessed address is left covered by either
deletion. A unique witness decides membership just when that
witness is one of the deletions. Thus witnessing every site
twice suffices for **simultaneous** omission invariance. For
a uniform t it suffices to control the probability of nonempty
J_0 or J_t. There is no need to identify the two witnesses
publicly. Publishing the full vector of marks would not be
justified. Even K need only enter the common output procedure.

For the independent masks take R_j to be the addresses with at
least one input hit. Then E|K_0|<=M r D p, giving overflow
probability <=D 2^(-v) by Markov, adequate at this constant-gap
leaf. This does **not** bound the probability in (12).
The correct joint comparison adds that probability, not the
expected proportion of addresses in the symmetric difference.

### 8.2 A safe way to correlate witnesses

Here is a constructive rule that permits some shared witnesses
without asking for a correlated decision sample. Predraw
independent auxiliary private data G, independent of all keys
and projections, including a common sparse subset W of input
positions, e.g. iid rate p. Give each index a bit-vector
b_j(G) supported on W, for example its indicator for every j.
At every populated index use

    B_j = s_j + A_j x_j + b_j(G) + e_j

with the original independent noise. For the upper envelopes
mark **both** contacts with W and contacts with private e_j,
without canceling simultaneous contacts. This is a legitimate
upper envelope for the perturbed reading. Every contact with
W now has multiple witnesses. The overlay can instead be a
fixed function of independent auxiliary coins and index with
a public rule covering its support. Do not prescribe it using
a missing key.

At each ordinary replacement draw G before the challenge.
Conditional on G, translate the response by the known s_j
and b_j(G); generate all the nonomitted slots from G and
independent coins. A uniform response stays uniform even
jointly with those slots. The envelope at that change must
use only those nonomitted slots and G. At the helper pad change
G uses no helper key. These are precisely the samplings needed
in steps 1, 2 and 4, with no excluded comparison. The expected
size bound above increases by at most M D p. This example
covers the shared part, not the remaining independent hits.
Setting the independent noise to zero wherever W is absent
is **not** part of the proof.

More generally for a proposed joint law the reduction must
generate the fields used at omission o together with A_o and
the translated response, with the correct joint marginals
on *both* ordinary branches. It suffices that, conditional on
earlier auxiliary coins generating the other rows, the omitted
error is a mixture of translations of the independent rate-p
vector with known translations, as above. No general necessity
is claimed. Simply copying the omitted e_o as an additional
witness into a retained private cover would require that copy
when only the response is supplied. Nor does obtaining the
same K for two fully populated draws implement either outside
hybrid. In the main construction there is no such auxiliary
overlay and the omissions in steps 2 and 4 are literal.

### 8.3 Count dirty projections, not all errors

There is another exact solution at a different price point.
Take h0 a fixed power of two and L0=2h0-1 independent
projections. For each omission mark a projection dirty at m
if **any nonomitted** row uses a hit input at m. Define K_o
by at least h0 dirty projections. No site with fewer than h0
such projections needs erasure, even if some individual error
has just one witness. Outside K_o, the L0 readings (3) have
a strict correct majority simultaneously for every actual slot.

Expand majority over F2 as the elementary symmetric polynomial
of degree h0: at weight w' the bit is binom(w',h0) modulo two,
which equals the h0 bit of w' by (1+X)^h0=1+X^h0. For w'<2h0
this is the threshold w'>=h0. Thus the public dictionary of
products of exactly h0 distinct projection fields, one coordinate
per selected projection, contains exact representations of
the answers outside K_o. Use the same linear fits and overrides
as in 8.1 on that dictionary. This rule also uses actual
companions to construct K_o, not a simultaneous fair bank.

In the full coupling let n_m count projections with any hit
among the r+1 indices. Let s_{mj} count projections with j as
the **sole** hit index at m. Then

    m in K_o iff n_m-s_{mo}>=h0.

This is the exact threshold version of (12). A difference
requires n_m>=h0 and at least one sole hit at 0 or t among
these projections. By choosing that projection and h0-1
others and using independence over projections,

    Pr[K_0 != K_t] <=
       M L0 binom(L0-1,h0-1) 2 D p q^(h0-1).                   (13)

Either cap overflow is at most M binom(L0,h0) q^h0 even
for cap zero. There is no need for independence of addresses.
All estimates use the unconditioned genuine endpoints.
At fixed h0>512(D+1), (13) and both overflow bounds tend to
zero. This is enough for the constant leaf thresholds. At that
price the masking and comparison of the **entire** released
bank follow from steps 1-4 plus these charges, with T replaced
by L0. This statement does not require the elementary symmetric
expansion as the most economical printer; at sufficiently high
price direct tables are also possible.

The direct expansion enumerates binom(L0,h0) d^h0 coefficients
per row. Even just d>=r k makes that literal schedule too large
at the above sufficient h0. Arbitrarily increasing the exponent
in (13) is therefore not a remedy at the required price. In
contrast the main column solver processes T projections for
a price linear in T, with no erasure disclosure. Its open
comparison is precisely about replacing the witnesses before
printing. We have not proved that the two advantages combine.

## 9. Complete price, assumptions and checks

In the main scheme the final read bit is

    sum_{l=1}^T l_m[l] (Z_{il} H_l(m)).

Emit this as a whole product on five states (identity or the
specified five-cycle). A bit of H_l other than 1,U uses
O_D(u+1) global options up to polynomial factors. In (2)
expand the constant arity truth table over F2. For each affine
factor choose a constant or one variable in S, keeping only
tuples with union S. There are at most 2^D(D+1)^D such terms.
At each input position a scan of all u indices uses fixed
global indicators for the public position request and
row-constant actions from the corresponding A or B. Copying
another slot's A,B into a row is allowed and paid; these are
not fresh address tables. All coefficients of Z are actual
action choices. Use U once per projection outside those scans
and a single column for the solved l_m[l]. There are T solved
columns in the whole bank, not T per row. The dense tables H
are not needed at execution.

The binary parity and group conversions are as in
[certificates Section 4](certificates.md). Specifically a fixed
nonidentity double transposition is a constant product of
conjugates of the true cycle and its inverse by simplicity of
A5. Concatenation in this representation takes parity. Two
conjugated copies then give the prescribed cycle. A fixed
commutator implements AND on two cycle indicators; use balanced
constant arity operations on each truth table. These products
act on all five states. Thus a fixed number of long parity
levels adds no power loss. For the main rule the bounds are

    global <= poly_D(n) [ T d (u+1) + M^(7/8) ],
    batch  <= poly_D(n) (T+1).

They include the normalization positions of the leaf and the
clear fallback's O_D(u+1) cost. A slot-specific clear-enable
flag may be a constant action. Even retaining first-stage
fields takes O(T(r+1)u(k+1)+M(T+1)) bits per batch in addition
to O(r T d) bits of Z. Labels, all choices, the first-stage
fields and the solved column tables may be kept in the
comparison; do not retain the old coefficients, witnesses,
proposal history, rank transcript or hidden changes. At the
larger erasure cap in 8.1 add poly(n) R global options: equality
of the address to one of R stored offsets, with live flags
and row-specific bits. These use fixed global address-bit
tests and row actions, not R new batch lookups. The compared
common cover may also be retained. No such list is needed by
the main rule.

Since T d (u+1)<=2^(b/2+(8D+3)v+o(n)), the global price
without extra erasure is at most M^(7/8) 2^o(n). Retain
r=2^(2v) and the **actual** smaller batch price, not the
nominal earlier M^(1/8) cap. The polynomially many honest
calls and the frame decoding cost 2^o(n) altogether. In
[the two-hole proof](report.md) Sections 2-7 and the
[four-stream specialization](four-stream.md), the independent
input coordinates are shared per slot, the two nonadjacent
batch completions use the same two equations per coordinate,
and the final telescope retains all companions. None of those
steps requires r as large as 2^floor(b/4). With r dividing I
and M=2^(b+o(n)), the resulting literal scalar price is

    2^o(n) [ (I+J) M^(7/8) + (I/r)(r+J) T ]
       <= 2^(h-v+o(n)).

This accounts for all copies and alternatives including the
common U and the solved columns. R in 8.1 adds at most the
same order. The larger h0 expansion of 8.3 is **not** included.
Scalar xi=1/(4096(D+1)) leaves slack.

Only conditionally on completing the comparison at that price,
the separate [array](../binary-route/array.md) and
[outer](../review-q9-q11/outer.md) inputs checked at interface
scope in [tracks Section 8](tracks.md) would give
eps=xi/[144(8+xi)]. They include the ordinary decision LWE
term at dimension n^c for the fixed sufficiently large c>=3,
ell=2 ceil(n^4/2), modulus 2^ell and (n^c+1)ell+4n^2 samples,
uniform matrix and secret and independent integer errors
proportional to exp(-pi z^2/n^(2c)), negligible gap in N
at enlarged poly(N) sizes, and the full-permutation analytic
shuffle estimate cited there. They are not used in (1)-(13).
No new cryptographic comparison is a premise.

Use Lout=2^floor((1-eps)n) symbols or floor(Lout/g) symbols
at g=2+3 ceil(log2(n+1)) label bits for serialized length.
The actual surplus is eventually >=6; use doubled NOTs and
for odd surplus first the identity X_a CX_ab X_a CX_ab X_b,
a controlling. Use the common s(n) and verify before release.
For fixed small n>=2 choose a common shortest representative
with fixed ties and pad to s(n)+6, n=0 empty, n=1 needs
endpoint parity. Finite leaf cutoffs may use direct tables.
The algorithms, including all elimination and at most 2^n
terms per inclusion-exclusion, use bounded poly(N,s) time and
fair bits. Whole-law postprocessing and a fresh-call telescope
would include both spellings, public fields, all copies,
inversions, corrections and pads. No extra wires.

Boundary checks: at r=1 the Sim row in (3) is b_U+P_0
and the identity (4) still holds. At T=1 the only odd
certificate is 1, so a dirty column need not be feasible.
Neither small case uses the asymptotic slack argument.
All-zero truth tables or repeated labels are allowed; the
leading one in (2) still makes (8) surjective onto prediction
vectors. If the simultaneous errors at a column are equal on
two indices, they cancel in (4) but remain two witnesses in
(12). A single hit at the helper alone is invisible to K_0
and visible to K_t, exactly the term in (12). Nothing in the
ordinary change is conditioned on these cases.

**Verdict.** The asymmetric column scheme removes the general
utility gap at the required size. It does not prove the
unrestricted comparison. The first open line is the late
row coupling in Section 7 or a different way of choosing
compared row and column coefficients. Double witnessing is
sufficient for the small-envelope alternative only with an
implementable omitted-slot law. The correlated overlay and
the high-threshold proof identify parts of that requirement,
not a new assumption. No security testing or hardness assessment.
