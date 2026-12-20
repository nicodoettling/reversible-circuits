# Q72. A single comparison of two five-valued labels

20 December 2026. **Author proof of a conditional reduction for
unrestricted [December B](plan.md).** The remaining construction
task is one binary predicate. No private formula, ordered record
layout, choice of gate, message or linear matrix occurs in its
specification. The ordinary side has two independent keys of
the **same** type. The marked side has a single ordinary pad key.
No additive pad is needed *inside* the ordinary bit. Only a
positive correlation averaged over random addresses is required.
No local or low-degree PRG assumption is used by this transfer.

I do **not** have the short private publication algorithm below.
In particular the ordinary generator premise is used only on
fresh independent seeds, never to assert security when its own
seed is revealed. All use of the auxiliary masks in the comparison
is spelled out because they recur in other calls.

## 1. The task

Take the scalar sizes of [the array proof](binary-route/array.md),
N=2^n, n/4<=h<=n-3, b=ceil(h/2), I=2^(h-b), J=2^b. All
permutations act rightmost first. On the labels 0,1,2,3,4 in F5
let C add one and let B exchange 0 and 1, fixing the rest.
Take ordinary independent-seed generators with these outputs:

    D(r) in (S5)^J,       Z(d) in F5^J,       R(u) in F2^J.

Require their individual gaps to independent uniform cells
negligible in N at every enlarged nonuniform poly(N) size.
One can use the same ordinary Boolean generator family with
fresh seeds, cutting off at J n^2 bits, grouping by n^2 and
reducing each group modulo 120 or 5 in fixed order for D or Z,
and using J bits for R. Each reduction costs at most 120 J/2^(n^2)
in additional variation. Use for example the ordinary generator
and length scaling of [Q9 Section 2](common-affine.md) with
k=2^floor(b/2) input bits, or any generator giving those ordinary
bounds and bounded poly(N) generation. The proof does not need
a short evaluation circuit for any of the three. For clarity all
these maps have fixed public specifications, no private setup.

One label key s=(r,d,v,a) has independent uniform seeds r,d, a
uniform b-bit offset v, and b+1 independent uniform F5 coefficients
a. Define

    w_a(j)=a_0+sum_(i=1..b) a_i j_i   in F5,
    Phi(s)_j = C^w_a(j) D(r)_(j XOR v) (Z(d)_j).
    Y(s,t)_j = 1[ Phi(s)_j = B(Phi(t)_j) ].                   (72.1)

The only extra public input is a J-bit column W. Seek ordinary
and marked algorithms of common format:

    O(W;s,t)          M(W;u).

Use [packed controls Section 6](binary-route/public.md) on J
addresses with total number of control options <=J^(1-gamma)
2^o(n), fixed 0<gamma<1. Use one fixed binary test A_j in {0,1}
of the whole five-state product, bounded poly(N) generation, common
public preprocessing from W and independent public coins only.
Compare the complete emitted programs and bank including the bank
coins. Count every option, not just the choices used on one row.
The two requirements are:

* **Utility.** For independent uniform W,s,t,j, including all
  algorithm coins,

      E [ A_j(O(W;s,t)) (5 Y(s,t)_j-1) ] >= delta,             (72.2)

  with explicit delta in (0,1], delta>=2^(-o(n)). This is a
  centered gain, not accuracy against a fair bit. A constant
  zero response is often correct but contributes nothing.
* **Comparison.** Draw independent uniform s,t,u, then put
  W=Y(s,t) XOR R(u). Given **all three keys and W**, require
  gap beta negligible in N between O(W;s,t) and M(W;u) for
  nonuniform poly(N)-size tests. No separate correctness for M.
  Each algorithm gets only the operands displayed in its call.

The gain is uniform in the public sizes. A negative fixed sign can
instead be reversed: Y at one uniform address has probability
exactly 1/5 by the independent constants a_0. Round delta down
dyadically for trial counts. Model the F5 coefficients as truly
uniform in the proof, and sample using independent n^2-bit integers
modulo 5 in the actual algorithm, paying poly(N) 2^(-n^2) total
variation. The couplings and changes of variables below are under
the exact uniform laws.

## 2. A normal form for the private scalar calculation

Convert the scalar circuit of Section 3 of the array proof to
a list of even permutation letters on five states using its
whole-product commutator convention. Its product on each
input is identity on zero or a fixed 5-cycle on one. Its
length is 2^o(n) since the depth is o(n). Fix row i, so each
letter is a constant or selected by a single bit of j.
Uniformly pad and expand to the form

    P_T(j) ... P_1(j),     P_l(j)=C^f_l(j) B,                (72.3)

where each f_l is affine over F5 in the b binary digits, and
T>=2 is a common even public number, still 2^o(n).
The f_l may be completely private and vary by row.

Here are finite generation details. Conjugates of B by powers of
C include all adjacent swaps, so C,B generate S5. Every even
constant uses an even number of B letters; C^e alone is
(C^e B)(C^0 B). For a conditional letter write g0 (g0^-1 g1)^x.
The even difference is a product of conjugates of C or its
inverse: their generated subgroup contains the nonidentity
3-cycle C B C^-1 B and by normality all 3-cycles, generating A5.
Replace each such cycle factor by the corresponding conjugate
of C^(+/-x). The two conjugators together use an even number
of B's. All these decompositions are over a fixed finite set
and can be found once by enumeration. Pad by B B. No output
letter of the **compiler** is required to implement the odd
permutation B: it occurs only in the mathematical masking
and decoding calculation.

## 3. Hidden changes of basis and public probes

Independently per row and boundary l=0,...,T-1, draw private
r_l, v_l, a_l as in Section 1. Set

    S_l(j)=C^w_(a_l)(j) D(r_l)_(j XOR v_l),        S_T=S_0,
    L_l(j)=S_l(j)^(-1) P_l(j) S_(l-1)(j).

No individual S_l is exposed. The full product of the L's
is conjugate to the product in (72.3): a fixed test for
nonidentity gives the answer. Closing the sequence instead
of choosing identity endpoints gives two independent random
frames at **every** call, including when T=2.

For each l take K=ceil(10^6 n^2/delta^2) trials. For one trial,
draw a uniform b-bit offset p, two independent Z seeds d,e and
a uniform binary column W, and the bank coins. Share these
choices across the I rows at this trial, independently between
trials and positions. In each row make one ordinary call whose
input address y corresponds to j=y XOR p. Fill its two keys by

    s=(r_l, d, v_l XOR p, a'),    w_(a')(y)=w_(a_l)(j)-f_l(j),
    t=(r_(l-1), e, v_(l-1) XOR p, a''),
                                  w_(a'')(y)=w_(a_(l-1))(j).

Substitution of y XOR p sends each coordinate to y_i or 1-y_i,
so these two coefficient transformations are bijective, even
after subtracting the private affine function. Given any p and
source, the two full keys of **one** call are independent uniform.
The proof can invert these transformations from the supplied two
keys and p using the known source, sample the other frames, and
populate every reuse consistently. Do not infer independence
between calls in this construction.

By direct multiplication the target bit in that call is

    Y_y = 1[ L_l(j) Z(e)_y = Z(d)_y ].                          (72.4)

This identity, not just equality of probabilities, is crucial.
At j the external reader uses y=j XOR p and the shared probe
values. For each pair (a,b') of five labels give this trial
one point if

    Z(e)_y=a,      Z(d)_y=b',     A_y=1.

For each a choose the b' with most points across its K trials,
with fixed ties. On a nonpermutation use any fixed default.
Multiply the recovered permutations in order and test for
nonidentity.

## 4. Full publication comparison

Write eps_D,eps_Z,eps_R for the individual ordinary gaps at
the enlarged test size. Compare equivalent scalar descriptions
by changing one row at a time. In that row:

1. Program each W as Y XOR R(u) with its own new u. Before
   any call is switched no u is otherwise needed. A reduction
   uses the supplied pad string, computes Y from the actual
   known operands and regenerates the entire bank and other
   rows that see this W. This costs <=T K eps_R.
2. Switch each ordinary call on the selected row to the marked
   version. Given s,t,u,W at the changed call, use the inverse
   sampling of Section 3, in particular both supplied probe
   seeds in **all** other rows. Generate the other programmed
   W's with their own independent pads, and regenerate all
   remaining data with the prescribed sides. Each step costs
   beta, including the public bank randomness. The programmed
   W of a different trial may involve one or both of the same
   frame keys. The simulation includes these dependencies.
3. No selected frame seed now occurs except through the table
   of its D values in (72.4). Replace these T tables by fresh
   independent uniform permutation arrays, at cost <=T eps_D.
   For an array challenge use all its positions and both its
   neighboring factors; keep the two references to S_0 equal.
   Other rows still see the programmed W's. The exposed probe
   seeds and tables are left untouched.

In the last law S_0,...,S_(T-1) are independent uniform at
every j, independently across j. For equivalent products P
and P' fix j and put Q_0=1, Q_l=P'_l Q_(l-1) P_l^-1. Then
Q_T=1 and S'_l=Q_l S_l is measure preserving, respects the
repeated endpoint, and makes **all** L'_l=L_l. This couples
(72.4), the programmed columns and every marked program, the
other rows, and all shared public data identically. Reverse the
steps on the other source. The raw comparison loss is at most

    2 I T [ K (eps_R+beta) + eps_D ].                           (72.5)

It is not claimed that the keys of a replacement remain hidden
if revealed. In particular no Z replacement occurs in (72.5).

## 5. Accuracy from a single average

First define m_c, c=0,1. Choose an iid Bernoulli(1/5) column Y,
independent u and uniform address y. Put W=Y XOR R(u), and take
m_c to be the conditional mean of A_y(M(W;u)) given Y_y=c.
Only the definition uses conditioning. To estimate the difference
start with (72.2), program W by an independent R, switch using the
supplied keys and evaluate the same bounded statistic. The marked
result uses s,t only through Y. Replacing just D(r) of s by iid
uniform permutations now makes Y exactly iid Bernoulli(1/5),
even conditional on the other label and the Z values. In total

    (4/5)(m_1-m_0) >= delta - 5(eps_R + beta + eps_D)
                    >= delta/2                                  (72.6)

eventually. The test statistic takes values in [-1,4], giving
the factor five by rescaling or summing indicator events.
Here the marked algorithm and its bank must not receive the
inputs of the ordinary branch.

Now test for *any* wrong scalar answer on one selected row,
evaluating all J positions. Run Sections 4.1-4.2 (the first
two changes in Section 4) on this row only. Ignore all other
rows: the honest marginal of its calls is unchanged. For this
event the exposed probes are used only through their values.
Replace both Z arrays in each trial by independent uniform
tables, at cost <=2 T K eps_Z. Indeed Y in (72.4), the marked
calls and the score test require no occurrence of the replaced
seed. This step is **not a comparison of public descriptions**.
There is no need to change the D arrays in this row calculation.

Condition on all the actual row frames and hence the L_l.
At fixed j,l the addressed y is uniform from the fresh offset p.
For each trial the two probe labels are uniform independent,
and conditional on these two values the other Y positions
are independent Bernoulli(1/5) by (72.4), regardless of the
other values of L_l. The bank and marked algorithm see p only
through their J-bit W and their addressed evaluation at y;
in particular p is not a bank input. Given labels (a,b') the
mean response after averaging y is exactly m_1 if b'=L_l(j)a,
and m_0 otherwise. Thus the mean score difference per trial
between the true and any one wrong b' at fixed a is

    (m_1-m_0)/25 >= delta/40.

The differences lie in [-1,1] and are independent across trials
conditional on the fixed frames. Hoeffding's bound gives probability
<=exp(-K delta^2/3200) of a tie or loss. Union bounds and undoing
the changes give the simultaneous honest failure bound

    rho <= I T [20 J exp(-K delta^2/3200)
                + K (eps_R + beta + 2 eps_Z)] + negligible

including the finite sampling convention. A permutation with
the wrong overall product cannot evade final verification.
The two distinct uses of fresh arrays in the two proofs avoid
any need to condition security on favorable frame choices.

## 6. Size and remaining step

Precompose each bank column with its trial's address shift.
The probe values themselves are shared J-entry tables. Use
[packed controls](binary-route/public.md) to implement all
row instructions by disjoint row and column tests, costing

    (I+J) J^(1-gamma) 2^o(n) = 2^(h-gamma b+o(n))

per scalar list including all T K calls, all probe copies and
the decoder. In detail the counts use carry-save followed by a
final binary addition, and the five-way choices and permutation
tests have depth O(log(K+2)). The balanced product has depth
O(log(T+2)) in a fixed binary basis. At both stages the
whole-product commutator expansion hence costs 2^o(n).
The y shift substitution also applies to direct address tests.
No table of per-row probe values is printed. All generation
and endpoint verification are bounded poly(N) at these sizes.

Verify the whole product on all inputs and all five states.
Use the direct source program on failure and common identity
padding to length 2^floor((1-xi)h) eventually, any fixed
0<xi<gamma/2. Charge 2 rho to (72.5) on the real endpoints
only. This supplies SC in [the inner proof](binary-route/array.md)
Section 1 subject to the missing issuer. Apply the remaining
inner and [outer](review-q9-q11/outer.md) proofs **with their
separate ordinary inputs** and exact correction. In particular
the D13 array term there has not been eliminated by using no
punctures here. This keeps positive NCT on the same wires, the
common asymptotic length and arithmetic of Q29's final paragraph,
the finite conventions at n=0,1 and bounded dimensions, arbitrary
fixed polynomial input bound, both sources given even at unequal
lengths, and polynomially many fresh calls by the usual telescope.
All security losses above are polynomial multipliers on negligible
gaps at enlarged nonuniform sizes polynomial in N.

**Scope.** The formula and the computation of P no longer enter
the task in Section 1. Its parameters are just two five-valued
streams with identical generation, a fixed swap in the equality
test, and one independent binary pad. There is still no proof
that a publisher of the required size, score and joint comparison
exists. In particular no implication about related-key security
of the stream generators has been assumed.
