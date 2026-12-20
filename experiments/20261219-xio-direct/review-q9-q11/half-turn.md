# Q29: audit and a weak random square with no offsets

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md).
Reviewed [Q29](../shift-bit.md) at SHA-256
f0586b5d67a012245d02da5e31444620cc7216de918eb9ce0c7cb2ccdd117feb.
I see no blocking error in its internal reduction. Sections 2-6 below
give a different sufficient *algorithm to construct*, not an assumption:
inverse-polynomial bias at a random cell on independent uniform source
and column vectors, and one sampled row change on a square, with
no offsets and no noise needed in the comparison itself. It still
requires a short **joint** publication. I do not have that algorithm.

## 1. Audit of the supplied reduction

Inputs checked: P11, publisher/endpoints-v1.md Sections 1-3 only,
and D13, direct/array-v1.md, uncommitted campaign/xio-pairing-free-20261219
base 1172f72 from the plan. SHA-256 rechecked, respectively
5c5e235109ef59c0cd419f1e6c93df62d33fbaae8a0f5a4e8bee42bc4df6e72b and
bbb17c60bc681a0753708c9ff320ab8ef5e5abf11d6e16b47a896a22cb1e4a72.
Use just the ordinary independent comparison terms specified in Q29
and [array Section 2](../binary-route/array.md), at both d and d-1.

* **Q29:84-155.** Binary decomposition uses only G R(A)=A, valid
  modulo the power of two. At a row-variable leaf the matrix must
  **not** be scaled by that bit. Thus v_j is independent of every
  source secret and the inner row data. The common topology must
  include the input selector masks and fixed bit extraction. The
  depth quoted is for the actual array circuits. If one declares
  their more generous public cap floor(n/log^6(n+2)), simply use
  that cap up to constant factors for D too: (D+1) log^2 n=o(n),
  so the reading depth and error margins still hold. Generic D=o(n)
  alone would not justify this particular unfolding. At the inner
  comparison use secret -k' with the original error sign. The
  nonsink ordering and the two concatenations in (29.3) need no
  reading of an unknown secret in the corresponding challenge.
* **Q29:159-198.** A forbidden closed interval per boundary contains
  at most 2(r+2)+1 grid points on the circle. This handles equality
  at a grid endpoint and wrap at zero. Take standard residues of
  each shifted coefficient *before* truncation. For any selected
  subset the sum of omitted remainders is in [0,r g); the grid
  high bit is exactly the q high bit of the retained sum times g.
  The H-box perturbation on the alternate and E0 on either branch
  leave >g margin by (29.4). The signs in (29.6) cancel theta W;
  translation by Delta exchanges the two halves, including at zero.
* **Q29:202-240.** The first reduction never needs theta. Only after
  resampling the programmed experiment is theta used in the changed
  selector. For (29.3), after translating the box, generate V from
  U_i and the common table, not alpha_i. Neither the old box nor
  earlier representations are also published. The offsets are public
  functions of the new P11 transcript even in the middle hybrids.
  All other rows can be regenerated with their own secrets. An FE
  instantiation must allow the other encryptions on the same setup,
  must not release the full sums, and must have the stated decoder
  cost. All choices for the selective challenge precede its fresh
  setup. Reusing the publication inside every copy of the decoder is
  postprocessing. An o(n) depth decoder above row/column bit lookups
  costs 2^(h/2+o(n)); unrestricted polynomial size would not imply it.
  The whole-product verification and direct fallback charge 2 rho
  only at the two honest endpoints. This gives (29.7), including
  its I rather than IJ issuer calls in the hybrid. Use uniformly
  negligible-in-N gaps with the enlarged poly(N) sizes, not just
  negligible in n. I use Q29's outer handoff unchanged.

## 2. A smaller, distributional target

Use the Q29 parameters n,h,a,b,I,J,d,ell,q,Delta,B,H,m. To avoid
confusing the square size with circuit depth, put

    l = floor(h/4) - ceil(log2(n+2))^2,   M=2^l,
    r = 2d ell+1,  p=2^L the first power of two >=64 I (r+2),
    g=q/p,    Q(c)=floor((c mod q)/g).

Use sufficiently large n so l>=1. Thus L=a+O(log n), M^2/I is
smaller than every inverse polynomial in n, and the square has
2l=h/2-o(n) address bits. Let T_p denote the Q29 high bit.

**Honest law.** Independently sample M uniform d-rows alpha_i, M
uniform d-columns v_j, M further uniform d-columns W_j, and M
uniform scalars V_j, all over Z/q. Form a square instance with

    X_i = (bits(alpha_i), 0^m, 0),
    Y_j = ( Q(2^t v_uj) for u,t ; Q(2^t W_uj) for u,t ; Q(V_j) ).

Bits are little-endian and t runs from 0 to ell-1. Let
F_ij=T_p(X_i dot Y_j), where the Y entries here are integers.
There is **no** constant selector, offset, supplied scalar circuit,
or P11 data in the instance.

Ask for a bounded poly(N) issuer from X,Y with fixed whole-program
length <=2^((1-xi)2l), xi>0 fixed. It suffices that a fixed Boolean
readout of its five-state product gives a bit Z_ij satisfying

    Pr[ Z_ij = F_ij ] >= 1/2 + tau,       tau >= 1/poly(n),        (A)

over this honest law, uniform independent i,j, and coins. Use a
public lower bound for tau. A malformed output can define a default
zero list. A fixed whole-product test can be normalized at constant
cost by the Q7 rule. No all-address correctness, fixed-instance
accuracy, or accuracy on the alternate is required.

**One sampled comparison.** Sample as above, except pick a uniform
distinguished row i*, independent uniform d-row theta, and set

    V_j = alpha_i* v_j - theta W_j mod q.                           (B)

There is no error in (B). On the event

    dist(alpha_i v_j, Delta Z) > (r+2) g    for all i,j             (C)

compare the entire issuance on X,Y with that changing just i* to
(0^m,bits(theta),1). These are exactly equal predicate answers:
before separate floorings the two selected sums coincide modulo q,
and the rounding loss is <r g each. Off (C) output a common dummy.
Require gap beta negligible in N at every enlarged poly(N) size,
**jointly with the sampled parameters**, including i*, alpha, theta,
v and W. This is the unconditional gap of a specified random
experiment with the dummy convention, not a guarantee given every
fixed tuple. No other comparison is used, not even arbitrary
equal-output pairs. The operands and alternatives may all be known
to the test. The issuer sees only its actual X,Y.

An alternative literal FE implementation could use the analogous
sampled comparison for the joint ciphertext and key collection and
(A) for its decoder. More generally, an algorithm may process the
entire square jointly. It need not expose individual ciphertexts or
keys, or support independently selected functions.

## 3. Generating the right marginal while keeping the full context

One trial first applies a fresh uniform XOR shift to all h address
bits, folding its inverse into the private input of the common
scalar topology. The output will undo the shift by substituting the
shifted address. Use Q29 Section 2 on this shifted function. Write
v_j^0,U_i^0(j) for the original readings.

Add **only M** fresh independent uniform d-columns A_t, t in [0,M),
and for every row publish the M additional scalars

    b_it = alpha_i A_t + e_it,      e_it independent B-box.

Concatenate these columns to the ordinary challenge at the P11
common source; no new premise and no separate exposure of alpha_i.
At the uniform-source hybrid the additional outputs are uniform
as well. Write delta+ for (29.3) with M_source increased by M.
For t the low l bits of j use

    v_j = v_j^0 + A_t,       U_i(j) = U_i^0(j) + b_it,
    E+ = E0+B.

Equation (29.2) holds with E+, and E+ + H < g eventually. Draw W_j
and V_j independently uniform for the full J columns. Split the rows
and columns by their high bits into M by M squares. In each square
the v_j are independent uniform **even given all original P11 data**:
each low index occurs exactly once. They are shared across squares;
no independence across squares is needed. The alpha rows are fresh
uniform. Thus before any checks each square has exactly the honest
law of Section 2, conditional on any fixed address shift. The issuer
does not receive the extra public P11 fields as input.

Use the square issuer with independent coins per square. Suppress its
entire list and use a fixed zero list instead if any cell there fails

    dist(U_i(j), Delta Z) > (r+3) g.                                (D)

This is computed by the generator from the current public reading,
not inside the evaluator. On retained squares (C) holds by E+<g and
Delta-periodicity of the distance. Thus

    T_q(U_i(j)) XOR F_ij = shifted scalar bit

exactly by the Q29 rounding argument. At a fixed cell, conditional
on v_j having some odd coordinate, alpha_i v_j is uniform, since
an odd coefficient is a unit. The exceptional probability is 2^-d.
No independence between the error and the ideal reading is needed:
failure of (D) implies distance <=(r+4)g for the ideal product.
The chance a given square is suppressed is therefore at most

    zeta = M^2 [ 2^-d + (4(r+4)+2)/p ] = o(tau).

This is a **utility loss only**, never added to beta. In particular
it need not be negligible in N. Before suppression, the low address
of each fixed original cell is uniform by the XOR shift, and the
honest operand law in its selected square is the same at every
shift, including for different high indices. Hence (A) gives success
>=1/2+tau-zeta at every fixed original cell after XOR with the public
bit, allowing arbitrary errors on suppressed squares. Trying only
fresh issuer coins with one fixed P11 table would not justify this.

## 4. Simulation of the sampled comparison

Change one global row i at a time. Program all J columns with the
same independent theta as in Q29 (29.6), using the augmented v_j
and independent H-box eta_j. Charge E_d(J;H). We keep *all* weights
and public fields in the context. Switch the selected row to the
alternate representation one square at a time in its J/M squares.
Only that square's issuer needs the comparison. All other squares,
including any previously switched instances, can be recomputed.

For a fixed target square, first consider using (B) **only for the
last rounded coefficient in this one issuance**. Keep the actual
noisy V in all other uses. The probability of a different rounded
coefficient anywhere in the target square is at most

    gamma = M [ 2^-d + (2H+2)/g ].

Indeed conditional on v_j with an odd entry, the noiseless (B) is
uniform, by the independent alpha_i; the H-box can only change a
floor near a grid boundary. This bound is unconditional, not given
successful checks or fixed alpha_i. Use it on each side, charging
2 gamma. No party is required to infer the noise from a transcript.

Here is the embedding for the remaining noiseless change. For a fixed
local row position pay at most M beta by aborting to a fixed test
answer unless the sampled i* equals that position. The following
simulation uses the revealed pre-issuer parameters in Section 2:

1. Use the supplied M row secrets for the row block and the supplied
   theta globally. Generate the original P11 data (including all
   mixed descriptions and other row secrets) in the usual way.
2. Set A_t = v_j - v_j^0 for the unique column j of this block with
   low index t, for all t. This supplies **every** added column.
   Before restriction to (C) this is the exact independent uniform
   pad law, by translation. Generate all b_it and recompute every
   column in every other square using these same pads. Use the
   supplied W_j here, fresh W_j elsewhere, and draw the original
   eta_j everywhere to form the noisy V for the rest of the context.
3. Use the supplied list only if (D) passes in the challenged square.
   If it fails, that square contributes no difference. On the common
   dummy branch (C) fails, so (D) cannot pass: it is enough to return
   a fixed test answer there. Thus the difference in expectations
   on the full law is represented by the sampled comparison, with
   no division by a check probability. All other postprocessing uses
   the original data and can be performed even for mixed issuances.

The simulation does not need the challenged issuer's coins or its
choice of branch. In particular it would be incorrect to give
unrelated independent pads to the other column blocks, or to assume
the scalar circuit can be read from just the sampled square.

With all its squares switched, translate the H-boxes as in Q29 at
cost <=J E+/H. Now V_j=U_i(j)-Delta f(i,j)-theta W_j+eta_j, where
f denotes the common shifted function for this trial. The augmented
P11 change costs delta+; other inputs and all (D) checks can be
regenerated from the current challenge, with no selected alpha_i.
Reverse all changes on the new description. The gap for one full
trial is at most

    I [ delta+ + 2( E_d(J;H) + (J/M)(M beta+2 gamma) + J E+/H ) ]. (E)

All sizes include the complete public program, both input descriptions,
and the complete regeneration work. The only distributional comparison
needed from the new algorithm is (B)-(C); in particular only the
first alternative is ever present in the honest trial.

## 5. Printed length, verification and final comparison

Gate each square answer on the two high address prefixes and XOR
the mutually exclusive results. Fixed affine XOR substitutions are
just bit choices. The square part costs

    poly(n) (I J / M^2) 2^((1-xi)2l) = 2^((1-xi/2)h+o(n)).

For the public bit, the original P11 reader costs 2^(h/2+o(n)).
Select b_it by the row and low column bits, a lookup of I M entries
of polynomial bit width, price 2^(3h/4+o(n)) including the o(n)
depth arithmetic. This is why a pad per **global** column per row
would not work. The generator may evaluate all (D) checks in poly(N)
time. No IJ-bit check bitmap is needed by the reader.

Take T=ceil(16 n^2/tau^2) independent **whole trials**. Majority by
carry-save and parallel final carries has O(log n) Boolean depth above
the whole products and hence polynomial overhead. For each fixed
address the successes are independent with bias >=tau/2 eventually,
so the chance of any mistake is <=2^h exp(-T tau^2/2). Verify on
all inputs and all five states, using the original Q29 direct formula
fallback on failure. Charge twice this failure bound at the two
endpoints only, plus T times (E). Pad at any fixed

    0 < xi' < min(xi/2,1/4)

as in Q29. The bounded poly(N) work, enlarged sizes and uniform
negligibility are preserved, including for every polynomial number
of fresh outputs. The array and outer postprocessing use xi', not xi.

## 6. Scope

The predicate is still a weighted overlap high bit. The reduction
no longer needs exact correctness of an issuer on *any particular*
matrix, admission for arbitrary selective inputs, an offset key,
or an answer-preserving perturbation premise. All randomness of the
new challenge is independent of the scalar computation. The single
row comparison is on the **joint** published square, with every
sampled operand available as side data. Neither a per-cell comparison
nor a separate prediction guarantee after conditioning on (C) would
by itself be the argument above. This is a sufficient route for all
the Q29 scalar circuits, not a construction of the weak issuer.

## 7. Separate option: ordinary unweighted Hamming overlap

This alternative starts directly at Q29, **not** from (A)-(E). Keep
the original pointwise issuer contract, but replace (29.1) by

    T_p( |support(X) intersect support(Y)| ).

There are no public place values in this predicate. Its price is
longer operands: 2^(a/2+O(log n)) bits each, instead of poly(n).
The following grouping is important: simply writing out the original
p in unary could cost IJ just for the public columns.

Put r=2m+1, D=2^floor(a/2), G=I/D, K=n(2r+10), and p the first
power of two >=64 D K. Use g=q/p. Divide the rows into G consecutive
groups of size D. On the given table choose public row shifts u_i
in [0,p) and public small shifts t_jc in [0,K), all integers, such
that for every i in group c and every column j,

    dist( U_i(j) + g(u_i+t_jc), Delta Z ) > (r+2) g.              (F)

**Deterministic choice on arbitrary readings.** Temporarily draw the
u_i independently uniformly. Call row i harmful at j if some t in
[0,K) would violate (F). For fixed i,j the probability is at most
2(K+2r+6)/p <= 1/(16D), by expanding each forbidden interval by
K-1 ticks. If H_jc counts harmful rows, then

    E sum_jc 4^H_jc <= J G (1+3/(16D))^D < 4^n

eventually. Fix the shifts in order by minimizing the conditional
expectation: multiply 4 for each fixed harmful row and 1+3 times
the harmful probability (i.e. 1+3 Pr[harmful]) for each unfixed
row in a given count. These probabilities are computable by scans
and dyadic arithmetic of poly(N) bit length. Now every count is
<n. A harmful row rules out at most 2r+5 consecutive integer values
of t, since K+2(r+2)<p/2 so the run cannot meet two boundary bands.
Thus each j,c admits a t_jc, found by scanning. This is postprocessing
of the same public readings throughout the P11 comparison.

**Encoding.** Use the two Q29 selectors without their final constant
one, and the first r rounded coefficients of Q29:174-175. For each
selector bit use p repetitions on the row, paired on the column
with a unary prefix of ones of length the corresponding coefficient.
Add one length-p block carrying u_i in unary against all ones.
Add one length-K block per group, all ones for the row's group and
zero otherwise, against t_jc ones on the column. The overlap is the
original rounded subset sum plus u_i+t_jc, as an integer. The two
extra parts are identical on the two row alternatives. The margin
(F), with E0+H<g, proves (29.5) on both sides with s_j replaced by
g(u_i+t_jc). The (29.6) comparison and the entire (29.7) proof now
apply literally with these re-encoded inputs and recomputed shifts.

The operand width is W=(r+1)p+G K=2^(a/2+O(log n)). The public bit
requires the u_i and t_jc lookups, total price
poly(n)(I+JG)+2^(h/2+o(n))=2^(3h/4+o(n)). With a direct list
issuer use any final saving <min(xi,1/4). For an FE implementation
one sufficient resource condition, instead of o(n) depth on these
long operands, is a whole-product decoder on ciphertext/key/setup
bits of length <=W^(2-epsilon) for fixed 0<epsilon<=1; substituting
the row and column lookups costs <=2^((1-epsilon/4)h+o(n)).
Do not infer this bound from generic polynomial decoding time.
This option simplifies the predicate, not necessarily its issuance.

## 8. Combined weak unweighted version, no dummy

One can also take l=floor(h/3), M=2^l and apply Section 7 **inside**
each M by M square from Section 3 (replace a,I,J in the dimension
choices of Section 7 by l,M,M). In the random task compute the two
shift tables deterministically by (F) on the **noiseless** readings
alpha_i v_j, and supply just the resulting unweighted operands to
the issuer. Use accuracy (A) on the new overlap bit. For the sampled
comparison (B) retain the same public parameters, but use the new
operands with no (C) check or dummy: equality is automatic by (F).
The trial compiler computes shifts from its actual augmented public
readings, with no (D) suppression. Here is why the different shift
computations cause no problem.

For any one square the chance that the two shift tables differ is
at most

    z = M^2 [ 2^-d + (2 E+ + 2)/g ].

Indeed subtracting Delta f has no effect on (F). All endpoints of
all forbidden intervals, for **every** u_i and t, are multiples of
g. A change by <=E+ can affect even one test only within that
distance of g Z. Use the same uniform product argument as for gamma.
Outside this event the entire array of forbidden choices agrees,
so both the conditional expectations and first-choice rules agree.
Use exactly these rules and fixed ties, not other statistics of U.
This estimate is negligible in N since log2 p=l/2+O(log n).

Thus (A) loses at most z per cell by coupling to the ideal shifts.
In Section 4 charge 2(z+gamma) in place of 2 gamma, replacing
the shifts and last rounded coefficient **only inside the challenged
issuance**, on each side. All public correction lookups and all other
issuances are computed from the actual context as before. Step 3 of
that embedding simply uses the supplied list unconditionally. The
P11 change still never needs alpha_i because all actual shift tables
come from the publication. These arguments leave the full trial
bound (E) with the indicated replacement.

The per-square operand width is 2^(l/2+O(log n)). Over all squares
the public shift table sizes are O(IJ/M + IJ/2^floor(l/2)), and
the extra P11 table has IM entries, each of polynomial bit width.
Together these cost 2^(5h/6+o(n)). The square programs cost
2^((1-2xi/3)h+o(n)), so any fixed final scalar saving below
min(1/6,2xi/3) suffices. This gives a single random-square task on
**ordinary unweighted overlap**, with weak utility and a noiseless
sampled comparison, still requiring a solution for the joint list.
