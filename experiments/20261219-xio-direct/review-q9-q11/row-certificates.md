# Q95: shorter scans, larger address families, and unaligned cycles

20 December 2026. [Midpoint](row-certificates-checkpoint.md),
[Q95](../row-certificates.md), [Q96](../hidden-edges.md),
[December B](../plan.md). **Keep Q95 Sections 1-3.** No blocking
issue in the Boolean compiler. Three constructive improvements:

1. Replace the exponent 1/16 in (95.4)-(95.5) by **1/2**.
2. The same scan works for maps specified by their action within
   each output prefix, including maps which are not permutations.
3. **Delete (96.2) entirely for Q96 Sections 1-3 over F2.** A
   nonzero shift around a cycle gives a certificate for a difference
   of the target row. Collect many independent differences, and
   reconstruct from one much smaller anchor per row. Section 6
   also gives a separate application with noncommuting maps.

These are author proofs on explicit truth tables. No claim about
the encoded application or any underlying primitive is used.

## 1. Audit

**Q95:19-53.** The final reference set C is independent: for an
edge contained in C consider the last inserted vertex. A certificate
found at insertion needs only earlier members of C, never a row
which itself needs a certificate. Thus all references remain valid.
This proves (95.1) even with extra verified certificates, including
singleton edges. If C is empty there are no reference requests;
using r=max(1,|C|) only weakens the bound. In the algorithmic
variant, fix the traversal, all tie rules and any common randomness
independently of the spelling. Completing an edge need only force
*some* valid certificate for the current target.

**Q95:55-133.** Substitution gives (95.3) since binary translation
is its own inverse. The prefix guard scans the actual row addresses
and the matching uncorrected prefixes, so it is disjoint even for
repeated shifts. For t>0 the weight tail has size at most
sum_{k<=floor(t/3)} binom(t,k) by complementation: outside the
cutoff its complemented weight is strictly below t/3. In the
truncation 2(floor(t/3)+1)>floor(2t/3), so at least one collected
side is small. Each small-side coefficient on the other side is
one lookup, not a sum of printed monomials. Both lookups cost
poly(n) s since 2^t<2s. There are J/2^t prefixes. This yields
the stated entropy price; t=0 is a singleton. The concavity
bound uses sum s<=I in each slot separately. All-zero shifts
actually cost poly_d(n)(I+r J) for the reference part.

**Q95:135-174.** Evaluate in the selected target's coordinates.
All slots at j+v become slots at j+u_ei+v, including repeated
uses in the check. A selected vertex number, fixed row word,
and table index or enable flag are precomputable by i, with
defaults on inactive rows. For each column-bit slot and each
possible shared table separately, the table is now fixed and
there is at most one shifted address per i. The row-indexed
selector multiplexes the results. The fixed bounded-fan-in circuit
above these lookups unfolds to 2^o(n) calls, including inverses
and menu selection by balanced tests. This uses the stated fixed
circuit, not a different arbitrarily wired circuit per equation.
Column offsets and table indices must be resolved from parameters
before the corresponding scans, not from an unpriced adaptive
lookup. All chosen equations, references and program choices are
computed by bounded postprocessing of the public record and common
f. Verify consistency and the whole products; use a fixed blank on
rejected records. This is a joint map, not a comparison conditioned
on the selected equations. Enumeration or a complete incremental
finder must itself fit the generation budget; a short parameter
string of 2^o(n) bits alone does not ensure that enumeration fits.

Throughout, products are rightmost first and have identity or one
fixed 5-cycle on all five states. As in [Q93](../affine-residual.md)
use constant-copy commutators for AND and convert each summand to
one common double swap for long XOR, converting back once. Every
scan is on literal address bits with balanced equality tests.
When substituting a computed bit into one instruction, factor out
its constant false permutation, and apply the relative even
permutation conditionally. This uses constantly many conjugates
and inverses of the bit program, since the nonidentity 5-cycle
normally generates A5. Thus fixed affine substitutions and
O(log n)-depth Boolean substitutions cost polynomial factors.

## 2. A direct suffix grouping lemma

Let M be the number of row addresses (not necessarily <=J=2^b).
In one slot each active row i asks for F_v(phi_i(j)) for one
reference v from a bank of r>=1 b-bit-addressed tables. Use t
suffix bits with 0<=t<=b. The following conditions suffice:

* With i,p fixed, equality of the high b-t output bits of
  phi_i(j) to p has a poly(n)-length bit program.
* For each fixed v,p, partition its requests into <=2^(c t)
  types, c>=0 fixed. On the prefix event, the low t output bits
  equal a function L_(v,p,type)(j) common to the type. For each
  fixed suffix value, equality of L to that value costs poly(n).
  L can be defined arbitrarily off the relevant prefix events
  subject to that price. Require bounded poly(N) construction.

For each v,p and nonempty type print the AND of

    XOR over its row indices i of
        [row=i] [high(phi_i(j))=p],
    F_v(p,L_(v,p,type)(j)).

For the second predicate concatenate the suffix equality tests
for entries equal to one. XOR the gated answers. At any active
address precisely one guard holds. For each p the first part
uses at most M row tests across *all* references and types;
the second costs at most r 2^((c+1)t) tests. Consequently

    price <= poly(n) J (M 2^(-t) + r 2^(c t)).                  (1)

The split is by **corrected** prefix. The type may depend on p,
and the input test for L need not be a suffix projection. For
example if the last t input coordinates of phi_i^(-1)(p,y)
are y+w_ip, take L(j)=low(j)+w_ip. Any other input coordinates
can mix with y, provided the forward prefix tests have the
stated price. For an affine bijection it suffices that the
bottom-right t-square minor of the inverse be the identity;
any fixed common invertible minor works after a common change.
This does not require the forward low bits to be a translation.

For ordinary translations use c=1 and classify by the low t
shift bits. With M=s<=J, r=1, t=floor((log2 s)/2) this gives
poly(n) J sqrt(s), including s=1. Equivalently, on all of Q95
use t=floor(log2(I/r)/2). The reference part costs
poly_d(n) J sqrt(I r); a shared table in Section 3 costs
poly(n) J sqrt(I). The full improved prices are therefore

    poly_d(n) [I(1+D) + I J (r/I)^(1/2)],                       (2)
    2^o(n) I J (r/I)^(1/2),                                    (3)

respectively. In (3) any fixed xi<rho/4 works for r<=I^(1-rho).
No polynomial interpolation or exceptional inputs are needed.

**General maps.** For an equation with incidences f_i(T_i j)
for bijections T_i, substitute T_i^(-1) at target i. Thus the
reference maps are T_v T_i^(-1) and a check lookup at V becomes
V T_i^(-1). Apply (1) to these *composed* maps, and charge any
substitution into the equation program itself. Membership of the
individual maps alone in a nonclosed class would not suffice.
For example odd affine maps z -> a z+c0 mod 2^b are closed under
composition and inversion; the low t bits use only the two low
t-bit constants and low(j). There are <=2^(2t) types. Multiplying
by fixed constants and adding have O(log n) Boolean depth by
carry-save reduction and parallel carries. Thus c=2 works. More
generally bounded words of odd affine maps and XOR translations
work with c given by the total number of b-bit parameters in
the composed word. Each fixed word length permits a poly(N)
enumeration.

## 3. Unaligned binary dictionary pairs

Use Q96's balanced I=2^a, J=2^b, a=floor(h/2), b=ceil(h/2).
Take fixed rational 0<gamma<1, 0<delta<=1 and k0>=1 integral.
Except for <=I^(1-gamma) rows suppose

    f_i(j) = A_(x_i)(j+u_i) + B_(y_i)(j+v_i) + g_i(j)          (4)

over F2, with <=I^(1-gamma) dictionary names in total, counted
separately on the two sides. All shifts are arbitrary. As in
Q96 each g_i is a sum of <=k0 arbitrary bits, each invariant
under its own linear space of dimension >=delta b. No common
space, graph, name, shift, or decomposition is input. Put

    l=ceil(4/gamma),  d=2l,  k=d k0,
    m=floor(gamma a/4),  t0=floor(delta b/(k+1)).

**Claim.** There is a deterministic table-only program of price

    poly_{d,k}(n) I J [ 2^(-m) + 2^(-t0/2) ].                  (5)

Use the Q96 Section 2 subroutine on b-bit tables which are sums
of <=k such periodic functions. Its price improves to
poly_k(n) 2^(b-t0/2) by (2)'s single translated lookup. In
detail, at p remaining summands on w=b-(k-p)t0 bits, each
has >=p t0 period dimensions. Try a t0-coordinate projection
surjective on the first period space (enumerate all splits).
For each value x separately, try every shift v_x in the
remaining coordinates for the difference from the x=0 slice.
One (x,v_x) is a period of the first summand. Each remaining
summand's difference is invariant under the restriction of its
periods to zero on the split coordinates, losing <=t0 dimensions.
Thus p-1 recursion succeeds. The p=0 test is constancy. Print the
gated recursive results plus the one translated anchor lookup
with 2^t0 requests on 2^(w-t0) columns; w>=2t0 when p>=1.
The costs are bounded by the stated price by induction. Fix
ties and verify all outputs. Time is 2^O_k(b) at fixed k. Use
literal tables at finite small parameters.

**Selection.** Denote D_w H(j)=H(j)+H(j+w). In increasing row
order keep C as in Q95. Try every set of <=d-1 distinct earlier
references and every assignment of shifts s_v to them, forming

    H(j)=f_i(j)+sum_v f_v(j+s_v).

Accept a direct certificate if the subroutine on H succeeds.
Also try D_w H for all nonzero w. Retain the first independent
directions with successful difference certificates, allowing
different reference sets and shifts for every direction. If
there is no direct certificate and the successful directions
span less than m dimensions, add i to C. Otherwise keep a
direct certificate or m independent difference certificates.
All assertions of success refer to actual checked programs
within the price, not to testing any structural promise.

**Cycles.** In the witnessing bipartite graph label each good
edge i by h_i=u_i+v_i. Take a simple cycle of length <=d,
including a parallel pair, with last inserted row i. Starting
with target shift zero, walk around the cycle and choose the
next row shift so the two dictionary arguments at the intervening
vertex agree. All dictionary terms cancel except at the closing
vertex, whose two arguments differ by

    w=sum_{edges on cycle} h_i.

This follows by summing the incident shifts in the recurrence;
the two shifts of each edge enter once. For w=0 the ordinary
H is a sum of <=k shifted periodic functions. For w!=0 the
uncancelled pair is a translate of D_w of one dictionary bit.
It disappears from D_w H since D_w^2=0 in this binary setting.
Differencing preserves every summand's period space, so the
same k suffices. This argument uses only existence: all these
choices occur in the bounded search. In particular any short
cycle entirely in C has nonzero w, and that w lies in the span
W_i of successful difference directions at insertion of the
last edge. For each i in C, dim W_i<m.

**Counting C.** For the proof only choose a uniform binary
linear map Q from b to m bits. Retain a good reference edge i
if Q is injective on W_i. It is retained with probability at
least 1-2^(dim W_i-m)>=1/2 by the union bound on its nonzero
vectors; all W_i are fixed before Q. Color retained edges by
Q h_i. A monochromatic short cycle would have Q w=0 since its
length is even. But its last edge has w in W_i and w!=0, a
contradiction. There is no independence requirement on edge
retention. For each color the short-cycle-free bound in Q96
Section 1 is V(1+V^(1/l)) edges on V vertices: prune below
the original edge/vertex ratio and count the distinct endpoints
of nonbacktracking paths of length l in the nonempty remainder
(the ratio <=2 case is immediate). Averaging and adding errors,

    |C| <= I^(1-gamma) + 2 * 2^m V(1+V^(1/l))
        <= 5 I^(1-gamma/2).                                    (6)

For V=0 only exceptional rows occur. Q is never a compiler input.

## 4. Paying for the difference certificates

It would not suffice to look up an arbitrary row-dependent linear
projection of each reference at unit cost. The following second
projection is chosen *by the compiler*, independently of the Q
used in the count.

Group the nonreference rows using differences into O(n) classes.
For each class find one linear L:F2^b -> F2^m that is invertible
on the span of the m selected directions of every row in that
class. On the current remaining list choose its functionals one
at a time, keeping rows on which the restrictions so far are
independent. At step p+1, on each survivor exactly a 2^(p-m)
fraction of all b-bit functionals fail. Try all J functionals,
maximizing the new survivor count. This keeps at least the
product of (1-2^(p-m)) for 0<=p<m, at least 1/4 by separating
the last factor and summing the other deficits. Set these final
survivors aside as one class and restart on the rest. No
simultaneous random success is needed.

Within one class take the low m common column coordinates to be
L j (complete L to an invertible chart and reindex each full
reference table by that chart at generation). For row i take the
unique basis w_1,...,w_m in its selected span with L w_p=e_p;
the w's depend on i. Put z=L j, j_0=j and

    j_p = j + sum_{q<=p} z_q w_q.

Then j_m is in ker L, so the anchor f_i(j_m) costs poly(n)
J/2^m per row by direct lookup on this subspace. The identity

    f_i(j) = f_i(j_m) + sum_{p=1}^m z_p D_(w_p) f_i(j_(p-1))    (7)

is exact by telescoping. Write w_p as a sum of selected original
directions. Difference along this sum is the sum of their
individual differences at successive **constant** offsets,
using D_(u+v)H(x)=D_u H(x)+D_v H(x+u). For each such difference
use its certificate D_w H and the two corresponding translates
of each reference. This costs poly(n) equation programs per row
at fixed d, evaluated by fixed affine substitutions and gated by
that row and z_p. There is no recursion through nonreferences.

Every reference request now has address j_(p-1)+c_i for a known
row-specific constant, where the two translates are separate
slots. In the common chart its low m bits are

    (0,...,0,z_p,...,z_m) + L c_i.

Thus within each class and p, (1) applies with t=m,c=1:
only the low shift changes the suffix function, and the high
prefix tests are affine for each fixed row. Use a fixed slot
for each position in the decomposition, incident vertex number
and copy, with missing slots inactive. There are poly(n) slots.
Charge the z_p gate outside each relevant whole slot. Direct
certificates and self-reference reads use ordinary translations.
By (6) the total reference cost up to poly(n) is at most

    J (I 2^(-m) + max(1,|C|) 2^m) = O(I J 2^(-m)).

Together with anchors and equation programs this proves (5).
In particular there is no table of J entries for every
projected use, and no search for the graph or its labels.

## 5. Same-wire consequence

For (4) take any fixed rational

    0 < theta < min(gamma/8, delta/(4(k+1))).

Since m=gamma h/8+O(1), t0/2=delta h/(4(k+1))+O(1), the
scalar price fits poly(n) 2^((1-theta)h). Take z=floor(n/3),
h=z and eta=theta/4. For the permutation table P and its inverse
use the first z live bits in each direction and require this
condition per scalar bit on each coset. The split into row and
column coordinates may vary: enumerate all balanced coordinate
splits with deterministic ties. The actual sum criterion also
allows some literal tables. Per direction n 2^(n-z) programs
and their lengths cost <=poly(n) 2^(n-theta z), meeting
[Q32 (32.1)](../fixed-subcubes.md) since theta z>=eta n
eventually and z<=(1/2-eta)n.

Thus Q32 Sections 1-4 with the [end-sort convention](cylinders.md)
gives a positive NOT/CNOT/Toffoli word on the original n wires,
rightmost first, eventually of public length
2^floor((1-eta/64)n). Enumerate P from the input word of length
<=s(n), any fixed polynomial; generation, checks and fixed-order
searches cost poly(N,s), N=2^n, for the fixed constants. Use Q32's
verification, padding, finite small-size convention (including
n=0,1), and exact fallback outside the price test. Every tape
is correct. All choices for qualifying endpoints depend only
on P, so all equivalent spellings give identical words, hence
zero comparison gap at every fresh multiplicity. There is no
comparison claim on price failure outside the class.

## 6. Another application: arbitrary fiber routing and odd affine maps

Here is a separate way to use (1) for noncommuting maps; it
does not rely on D_w^2 for them. Keep I,J,a,b,gamma,delta,k0
of Section 3. Put w=floor(gamma a/16), U=2^(b-w), M=I U and
J0=2^w. Split j=(u,x) with u in [U] and x a w-bit residue.
Treat (i,u) as the row. Except for <=M I^(-gamma) such rows,
allow

    f_i(u,x) = A_X(P_(i,u) x) + B_Y(Q_(i,u) x) + g_(i,u)(x).

X,Y may be chosen separately on each fiber from <=M I^(-gamma)
names in total. Both maps are arbitrary odd affine permutations
of Z/2^w. Require only that g_(i,u) composed with P_(i,u)^(-1)
be a sum of <=k0 periodic bits as in Section 3 on w bits with
period dimensions >=delta w. For instance start with <=I^(1-gamma)
names of b-bit tables and independently route each u to any
prefix of each incident table, with a different odd affine map
on each suffix. Count (name,prefix) as the new name. Even
noninjective prefix routing works. There is no list of all
global routings to enumerate.

Color good edges by Q_(i,u) P_(i,u)^(-1), at most 2^(2w)
colors. A monochromatic cycle aligned at P_(i,u)^(-1) cancels
both tables pointwise, because the two arguments at each vertex
are identical in that color. Use l=ceil(8/gamma), d=2l and
k=d k0 here. Enumerate only <=d local rows and their individual
odd affine alignments, accepting direct equations by the Section
3 subroutine. This is poly(N) for fixed constants. The final C
has no monochromatic cycle of length <=d. As M<=I^2 eventually,

    |C| <= M I^(-gamma) + 2^(2w) V(1+V^(1/l))
        <= 3 M I^(-gamma/2),

where V<=M I^(-gamma). Use the actual composed maps in the
chosen orientation; odd affine permutations remain odd affine.
For substitution into an equation program the inverse of each
fixed permutation is precomputed as a table permutation or by
ordinary modular arithmetic, and its bit program has polynomial
price. For the reference calls use (1) with J0 in place of J,
c=2 and t=w. The cost up to polynomial factors is

    J0 (M 2^(-w) + max(1,|C|) 2^(2w)) = O(I J 2^(-w)).

The equation programs add poly(n) I J 2^(-floor(delta w/(k+1))/2).
Thus Section 5 applies verbatim with any fixed rational
0<theta<delta gamma/(64(k+1)). This is a different sufficient
class, with actual choices exponential in the number of fibers
but polynomial search on the known table.

**Arbitrary permutation lists.** Alternatively allow P,Q from
any public list of <=2^(2w) permutations on the J0 points,
available as explicit tables by bounded deterministic table-only
preprocessing. No circuit bound on these permutations is needed.
Take zero corrections, or require for each good local row v
that g_v composed with P_v^(-1) T be a sum of <=k0 such periodic
bits for every T on the list. This last condition is different
from the one for odd affine maps. The number of colors is now
<=2^(4w)<=I^(gamma/4), which still gives the same bound on C.
Test a candidate cycle directly in the new target i's coordinates:
enumerate P_i and the P_v, then form the XOR of the local tables
at P_v^(-1) P_i x. This includes the untransformed target. On a
monochromatic cycle the two dictionary arguments at each vertex
are still equal. Run the Section 3 subroutine on this *already
oriented* bit table. Only this orientation is required at insertion.
No arbitrary permutation is substituted into its printed program.
For each fixed reference and ordered pair of list entries, print
the corresponding precomposed reference lookup at cost poly(n) J0
and AND with the disjoint row scan for its requests. Over a slot
this costs at most

    poly(n) (M + max(1,|C|) 2^(4w) J0) <= poly(n) I J 2^(-w).

The same scalar and same-wire savings follow. A public list can
even depend on the coset bit table; local choices at different
fibers need not agree. None of these applications proves that
arbitrary short NCT words have the required row structure.
