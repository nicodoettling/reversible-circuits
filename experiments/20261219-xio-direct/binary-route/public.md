# Paired public columns: a recursion with no auxiliary column

20 December 2026. **Keep, partial; author proof.** [Checkpoint](public-checkpoint.md).
[December B](../plan.md), positive NOT/CNOT/Toffoli on the same wires,
rightmost acts first, not uniform words. This concerns the Q48 scalar
step only. The only computational input here is Q48's ordinary local
generator, as a black box. No new premise. The array and outer
obligations have not changed.

**Result.** In [the binary leaf](xor-leaf.md), remove U and the
private coefficient c altogether. One can also replace the whole
garbling term by a single conjunction of independently indexed bits.
There is just **one** public string W, one fixed generator, constant
utility and comparison tolerances, no public parameter depending on
earlier levels. The arbitrary-linear-offset part is implemented
below, not an additional publication requirement. The algorithm
shares public preprocessing across all rows. **I still do not have
the initial short issuer for the remaining XOR switch.**

## 1. Sufficient task

Take n/4<=h<=n-3, N=2^n, a=floor(h/2), b=h-a, I=2^a, J=2^b,
M=JE with E=2^o(n), k=2^floor(b/2) as in [Q48](../xor-translation.md).
Write R for its k-to-M ordinary local generator and eta for the
enlarged-size gap. Work over F2. Use a single public function

    G(s) = A(v) + R(u1) + R(u2) + R(u3),    s=(v,u1,u2,u3).

For the simplest template in Section 5, each A(v)_j is the AND of a
constant number of bits, each from its own block of v at a public
address. The index schedules are fixed before any compilation. One
can also just take A=F from Q48. In either case |v|=O(k); let d>=1
bound both binary degrees A,R. Define

    l=2d+1,  m=l+2,  B=2^l-1,  P=2^m-1=4B+3,
    L odd with exp(-L/8)<=1/(4P),   C=64 L (P+1)^2.

Seek a bounded poly(N) issuer Q(W,s,e), e a bit, in the Q48 A5
whole-product reading format, with the packing allowance in Section 6.
The only two requirements are:

1. For independent uniform W,s, at each address j the ordinary
   (e=0) error on G(s)_j is <=1/(8P).
2. With s,t independent uniform and W=G(s)+G(t), the entire laws of
   Q(W,s,0) and Q(W,t,1), given s,t,W, have computational gap
   <=1/(16C) eventually at every nonuniform poly(N) size.

These are goals for a construction. In particular there is no
conditional guarantee given a key or public column at the bottom.
The marked error for independent uniform W,t on G(t)+W is at most
the ordinary error plus the comparison gap plus 2 eta. Indeed pass
to the programmed W on the ordinary side by replacing a fresh G(t)
(replace its first independent pad); compare the one-bit error
events with the same target; undo programming using G(s) on the
marked side. Each replacement only needs one supplied string,
with no seed for that string. Thus both errors are <=1/(4P)
eventually. This use of marked utility is only for the first layer.

## 2. Issuing the next level

For a fixed parent key s, column W and bit e, the target table is

    T = G(s) + e W.

Give each of L independent copies P children. The following construction
is used unchanged at every level.

**Graph.** Start with a cycle of P-2 positions. At two well-separated
positions replace L_i -- x_i -- R_i by the two paths

    L_i -- x_(i,0) -- R_i,     L_i -- x_(i,1) -- R_i,   i=1,2.

Use disjoint triples with one ordinary vertex in the first intervening
gap and P-9 in the other. The four endpoints now have degree three.
There are P-4 degree-two vertices. At B-1 consecutive ordinary vertices
in the long gap, duplicate alternate edges to pair them consecutively.
This is possible since B is odd and P-9>=B-1. Exactly 3B degree-two
vertices remain. Any choice of one path at each replacement leaves
the same cycle of positions, ignoring edge multiplicities.

**Keys.** On an r-cube share a string w by evaluating a random
squarefree polynomial of degree <=2 with constant w at the nonzero
binary points. All nonconstant coefficients are independent uniform
strings. Up to four evaluations are independent uniform for any w:
to isolate one selected point, group the other selected points and
zero into at most two pairs or singletons. An affine form can vanish
on each such group and equal one at the isolated point (a binary line
has just its two points). Multiply these forms. This gives degree
<=2, zero constant and the desired unit evaluation. Also any function
of the shares of degree <=d sums to the function at w when r>2d,
by summing monomials over the full cube.

Share v on the m-cube over all P vertices. Split the remaining
degree-two vertices into three sets of B and share u1,u2,u3 there,
respectively, by independent l-cubes. Give every edge instance an
independent k-bit seed, in one pad slot at each end. At degree-two
vertices the last pad slot is the indicated cube evaluation. Fix all
position and slot orderings. With these child keys s_z,

    sum_z G(s_z) = G(s)

because edge contributions cancel. Distinct nonneighbors have
independent uniform keys. Any set of <=4 keys has a common law for
all parent keys: independent uniform components except for the
specified shared incident edges.

**Columns and modes.** Each ordinary vertex gets a fresh uniform
column W_z and mode zero. At each doubled position choose fresh
uniform Z_i and use

    W_(i,0)=Z_i,   W_(i,1)=Z_i+W.

These public choices are made once for all compiler rows. Privately
choose bits b1,b2 uniformly subject to b1+b2=e. Both children of
pair i use mode b_i. The sum of the P target tables is now exactly
T. There is no auxiliary public column in a child call. XOR all
readings, then take majority over copies. The key and column at each
vertex are independent uniform even for fixed parent data and fixed
modes. By Section 1 the per-copy error at a fixed address is <=1/4
and majority error <=exp(-L/8). This holds for every parent key and
mode. Higher levels therefore need no further marked-error argument.

## 3. Complete comparison

Compare any two fixed parents with the same W and T. Telescope
copies. Conditional on b1,b2 call all ordinary vertices active; in
pair i call just x_(i,b_i) active, leaving its mate inactive. A
switch at every active vertex flips the mode there. **The final
modes** are one on ordinary vertices and (1,0) on each pair,
independently of b1,b2. Denote these fixed modes by f_z.

For each active z independently program

    W_z = G(s_z) + G(t_z),       t_z fresh uniform.

Set the mate's column by the required XOR with W. On either side
the price is <=P eta; conditional on the modes there is exactly
one independent column per active position before this operation.
The original calls still use s_z, not t_z. Regenerate all public
columns, their preprocessing and every other compiler row.

Use R_z for the original channel and S_z for the flipped channel
on t_z at the programmed column. Their target tables agree exactly.
Expand R_z=S_z+Delta_z in the order of the **cycle positions**,
stopping at the first two nonadjacent differences as in
[the binary proof, Section 3](xor-leaf.md). Inactive channels are
never expanded. Their mate columns are deterministic functions of
the programmed columns; these channels can be included as context
after generating the columns. All tapes for distinct private calls
are independent. The identity can equivalently be applied with
columns and keys fixed, before averaging over them.

### Completed terms

The difference set D is empty, a singleton, or two consecutive
cycle positions. For each of its at most four unsigned branches
expose in the proof the original keys at D and both inactive
vertices. There are at most four. The surviving active vertices
form a connected path or cycle. Replace the pads on a fixed
spanning tree there by uniform strings, in both incident entries,
at cost <=(P-1) eta per side. No outside call needs those seeds:
the surviving vertices use t_z and the original keys occur there
only through G(s_z). With all other data fixed, tree incidence
gives uniform values of G(s_z) on the surviving vertices subject
only to their sum, by successive leaf elimination.

Here is the precise common simulation; it matters that the
inactive positions themselves can depend on the parent. Call a
pair touched if D contains its doubled position or either endpoint
L_i,R_i. At most one pair is touched, since the triples are separated
by at least one ordinary vertex. Draw its bit if needed; it is fair
for either e. Thus all original positions at D are known. Generate
their original keys, and the inactive key at a touched pair, with
the prescribed edge coincidences. This law is independent of the
parent key by Section 2. For every untouched pair the inactive key
is uniform independent of all these keys and of the other inactive
key: no exposed endpoint sees it. The fresh t's are independent
throughout.

Write zeta_z=t_z at active vertices, s_z at inactive vertices.
At an untouched pair the two zeta's can simply be drawn as two
independent uniform keys **in printed order**, with no decision
as to which is inactive. At D keep both s_z and t_z, fix the
programmed column and its mate if any, and generate the indicated
unsigned branch. Everywhere outside D issue with zeta_z and f_z.
For all remaining columns impose just the pair relations and

    sum_z G(zeta_z) + sum_z f_z W_z = T.                        (P1)

Sample uniformly subject to these constraints. Indeed each
remaining ordinary column occurs once, and exactly one column of
each free pair occurs once. Passing from the free active column
to the first column of its pair is at most translation by W.
Thus (P1) cuts out exactly the uniform split given by the tree:
flipping an active vertex translates its original G value by
W_z, and the original modes contributed e W. This proves equality
of the entire simulated terms, not just of their aggregate bit.
In particular there is no need to sample the other pair's bit
conditioned on a hidden parent mode.

### Stopped terms and rates

Now fix **both** bits on each side separately. A stopped term
contains two nonadjacent active positions, with at most one extra
difference because the cycle has no triangles. Keep the two
nonadjacent differences, expanding the extra one if present.
The two records are independent bottom-comparison inputs at the
next level: no common edge, and their cube shares are independent.
A switch starting at mode one simply interchanges the given keys
and reverses the sign. Use the same records to generate the
context without knowing either sign. For each cube condition the
independent coefficients on the supplied ordinary (original-side)
evaluations by the rank calculation of Section 2; fill incident
seeds as supplied, then sample the rest. In particular generate
inactive keys by this conditional rule, **not** by the completed
term simulation. Mate columns follow from W and the given columns.
Unvisited channels remain original. These are bounded operations
also when a selected child has an inactive mate.

The two-sign estimate in [xor-leaf Section 3](xor-leaf.md) applies
unchanged. For next gap b0 and Q0 proof samples the bound per
unsigned context is 4(b0^2+2/sqrt(Q0)): estimate the conditional
signed second expectation, bounded by b0 for each fixed first
record, then clip and apply the first comparison. This uses
independent *input* records and a conditional context sampler,
not independent outputs after conditioning on the public bank.
There are <=1+6P completed unsigned terms, <=binom(P,2) stopped
pairs and <=P^2 stopped triples. The two sides and both possible
expansions of the extra difference give a per-copy bound of

    2P eta + 2(P-1)(1+6P) eta
      + 8 (binom(P,2)+2P^2) (b0^2+2/sqrt(Q0)).

Thus the new gap is <=C(eta+b0^2+Q0^(-1/2)). Switching individually
using the one-record sampler and then the empty-D simulation gives
<=C(eta+b0) instead. The two estimates apply to the **same**
algorithm. No factor for the number of mode choices: each bound
for stopped terms holds conditional on either choice, and the
completed terms were averaged before comparison.

## 4. Iteration and a public-offset extension

Use 2 ceil(log2(n+2)) levels as in [Q50](../xor-recursion.md).
The same fixed C works. For a desired N^(-c) use the quadratic
estimate for the deepest j0=ceil(log2((c+4)n)) levels with

    a_j=2^(-2^j)/(4C),    Q0_j=ceil((4C/a_j)^2).

The starting gap is <=a_0. The squared and sampling terms cost
<=a_j/4 each at step j; C eta<=a_(j0)/4 eventually. Indeed there
are poly(n) nodes, and the size change for a test of size S is at
most c0(Q0_j+1)^2 (S+poly(N)) by direct copies of the test with
fresh contexts. The sum of log(Q0_j+1) is O_c(n); use the linear
bound on the remaining levels. The total size is poly(N) at
each fixed c and the remaining loss poly(n). This proves negligible
gap for all fixed equal parents, uniformly, without c in the
algorithm. The constant error holds for all fixed parent inputs.

**Growing-offset extension, proved.** After amplification one
extra layer absorbs r=poly(N) columns V_i shared across rows,
with arbitrary private coefficients e_i in a target
G(s)+sum_i e_i V_i. This includes the old U,W target with r=2.
There is a linear multiplier in the printed price, up to poly(n).
Unlike the recursion itself, this uses **one** doubled position
per coefficient, with no sharing of its mode.

Start with a simple cycle on P vertices. Use the Section 2 cubes
for v and the three u's on these vertices, assigning 3B vertices
one parent pad slot each, and pairing the P-3B others consecutively
by parallel edges. Replace a single nonduplicated cycle edge
by a chain of r gadgets. Each has two endpoints L_i,R_i and two
paths L_i -- x_(i,j) -- R_i, j=0,1. Connect the endpoints in
series with single edges including the two links to the old cycle.
Assign fresh independent seeds to all edge instances in the new
graph. The endpoints have degree three. Give both x vertices of
a gadget the **same** fresh third pad seed. Give them one common
fresh uniform v block; give L_i,R_i another common such block.
Make the extra draws independent between gadgets. Thus the extra
A terms and spare R terms cancel exactly. No old cube needs to
cover any new position.

Use ordinary modes and independent columns off the x pairs. Give
both x's mode e_i and columns Z_i,Z_i+V_i. This realizes the
target exactly at the level of true tables. Program and switch
all positions except x_(i,1-e_i) in gadget i. The fixed-input
amplified comparison permits this even though the keys need not
be pairwise independent. There is one independent public column
per switch, as before. After switching, the inactive keys are
independent uniform; indeed there is only one per gadget and
they have disjoint random sources. All active original keys
are used only through their G values. The surviving cycle has
a spanning tree of independent edge pads, used nowhere outside
the active vertices. So the empty-D argument and (P1) apply,
with W replaced in each mate constraint by V_i. The joint law
depends only on the common public columns and target after these
changes. No claim of independent keys for a stopped term on
this larger graph is needed.

For H'=P+4r children use O(n^2) independent repetitions of the
amplified fixed-input issuer per child, with the same child
column, to reduce each error to exp(-Omega(n^2)). Take majority
inside each child, then one XOR across children. The error is
<=H' exp(-Omega(n^2)); the gap costs O(H' (eta+n^2 b_*)) for
amplified gap b_*. Majority uses depth O(log n) by carry-save
addition, then XOR has linear whole-product cost. Thus r up to
M^(gamma-gamma') for fixed 0<gamma'<gamma still leaves the
Section 6 saving with gamma'. This does not allow M independent
terms at the required price.

## 5. A single conjunction suffices

Let F(z,x) be the actual Q48 garbling, and w=(z,x) of length
O(k). For some fixed t>=1 each F_j has a list of t possible input
indices p_r(j) in w (pad by a repeated index if necessary).
Write its truth table as

    F_j(w) = sum_{S subset [t]} c_(lambda(j),S)
                               product_{r in S} w_(p_r(j)).

Here lambda(j) indexes the truth table among the constant
2^(2^t) choices. Use the **one** conjunction template

    A(v)_j = v_0[lambda(j)] product_{r=1}^t v_r[p_r(j)].

The first block has constant length, the other t blocks have
length |w|. For term S take v^S with first block the S coefficient
column, and block r equal to w if r in S and all ones otherwise.
Then sum_S A(v^S)=F(w). These v^S are private *parent* inputs
only. In the actual weak comparison all blocks are independent
uniform, including the first one.

It would not suffice to reveal the individual term tables. Instead
use a single top cycle with H=2^t B vertices. For each S give its
B vertices quadratic l-cube shares of v^S. Give the full cycle
independent edge pad seeds, duplicating alternate edges to fill
all three pad slots (H is even). Each child now has the very same
G as in Section 1. The sum of its tables is F(w), with no separate
term output. Use the amplified issuers at independent fresh
uniform columns in ordinary mode, columns shared across rows.
First reduce per-child error below 1/(4H) by constant repetitions
as in Section 4. XOR and repeat the entire sharing 2n^2+1 times,
with one common x in this row, using majority. Conditional on w,
the error is exp(-Omega(n^2)) at each address.

For comparison program every top column of the selected row by
G(s_z)+G(t_z) and switch to t_z as in Q48. The amplified comparison
now works for fixed pairs; generating the other rows at the same
columns costs only polynomial auxiliary work. Tree replacement on
the **whole** cycle gives a uniform split subject only to F(w).
Repeat independently given that table. Now the only use of x is
the one F(w); replace its R(x) coins and use the exact Q9 uniform
garbling simulation from the row's true answers. Reverse. With
amplified gap b_* including constant repetitions, one side per
row costs at most

    (2n^2+1) [ H (eta+b_*) + (H-1) eta ] + eta.

Union-bound endpoint utility over IM readings. For the variant
using A=F directly, take H=B shares of v on the
cycle, duplicate alternate edges on the first B-1 vertices and
use the fixed seed 0 at the last spare slot. Its sum is
F(v)+R(0); remove the public R(0) after reading. The uniform split
and garbling comparison then work exactly as above.

## 6. Public packing and verdict

At letter position p allow a public list of D_p controls including
constants. These may be arbitrary M-bit tables preprocessed from
the public column, public parameters and fresh public coins in
bounded poly(N) time. Include the coins and tables in comparison;
regenerate them from the programmed column at each relevant step.
For distinct child calls use independent public tapes, shared
across compiler rows only at that call. In particular the two
members of a pair do not reuse private or bank randomness.

For a fixed offset, use [Q45 Section 4](../row-transfer.md) separately
at p: for each allowed control, branch bit and A5 permutation, AND
the I-entry row selection flag with the J-entry column flag, then
emit that permutation on success. Exactly one predicate succeeds.
Counting all copies gives poly(n)(I+J) sum_p D_p. Thus the bank
can have M^(1-gamma) **distinct** preprocessed columns for fixed
gamma>0 if each position has bounded choice and the overall sum
is <=M^(1-gamma) 2^o(n). A row-adaptive selection among the entire
bank at every position is not free. Whole-product XOR, majority,
all offsets, the record decoder and the recursion add a factor
2^o(n) by Q48-Q50. The resulting price is 2^(h-gamma b+o(n));
any fixed scalar saving below gamma/2 works. Apply the usual full
endpoint verification and same-length fallback once only; finite
small cases use canonical full tables. Generation is bounded
poly(N), including verification on every address and state.

**Checks.** At d=1 the graph already has B=7,P=31, with six
degree-two positions to pair. For a marked pair bit one the
active child is the second, so it switches from one to zero;
using the first in both cases would not give the fixed modes.
Adjacent endpoint deletions cannot touch both separated triples.
These checks use no computational experiments.

**First open step.** Section 1 for the one AND and three ordinary
pads, with the bank budget above. The construction really absorbs
the public offset terms and removes any need for extra parameters
or a growing template. It does not show how to issue even that
remaining initial switch with both short length and the stated
comparison. No unrestricted compiler is claimed.
