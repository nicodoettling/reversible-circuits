# Q17. The last local reader need only publish a linear map

20 December 2026. **Author reduction; missing short linear issuer.**
A new alternative to [Q11](positive-slot.md). This uses the
[bucket and placement argument](point-slot.md) of Q10, changing its
public data, modulus, shares and reindexing. There is **no** extra
term, branch or position in the input or the output specification
of the remaining local issuer. In particular it need not issue a
point function at all. The comparison still has a planted position
in the proof data; it is not given to the algorithm.

The trick is to express the single matrix-unit correction as the
product of two vectors. Giving out perturbed factors alone is not
enough. A free rectangular cross term makes *both* reindexed linear
keys shift by small multiples of designated vectors, except for one
known power of two for the second sign. The residual comparison is
a construction task, **not an assumption**. This does not certify
a general scalar or reversible compiler.

The [internal review](review-q9-q11/rectangle.md) checks both signs,
the parameter changes and the placement context, and gives a variant
at the literal Q10 modulus. [Q18](plain-linear.md) removes the
position also from the local comparison with a larger error budget.

## 1. Parameters and the one local task

Take the Q9 and Q10 scalar task and whole five-state convention in
the [December B plan](plan.md), including the repeated full-list
comparison for equal functions. Put a=h-b, b=ceil(h/2), n/4<=h<=n,
N=2^n, I=2^a, M=2^(b+o(n)), and d the fixed Q9 locality. Retain
Q10's smaller m, rounding down to an even integer. Use

    m = 2 floor(b/(2^21 (d+1))),     B=2^m,    L=2^(m/2),    B=L^2,
    k = B^8,     D=2^floor(m/1024),      p=D+1,             P=n^2,
    C = 2^(n^4),   q=2 C^2,   Delta=C^2,     R=Z/qZ,
    R0=2^(n^2),    R1=2^(3 n^2),         R2=2^(5 n^2).

A width-H box means uniform signed integers in [-H/2,H/2), independently
per entry. All products and sums are in R except for stated integer
lifts, error bounds and placement counts. Write e_s for a unit column
and superscript T for transpose.

Seek a bounded algorithm Lin on a public L by p matrix V and one
private p-column z. Its *only* desired output function on l in [L] is

    (Vz)[l].                                                        (17.1)

Use Q10 Section 6's shared row lookup convention. For all 2 n^4+1
bits together use <=L^(1-gamma) one-bit A5 instructions for some
fixed gamma in (0,1), fixed public schedules, simultaneous whole
products on all five states (identity or the fixed 5-cycle, rightmost
acts first). Allow a circular error <=C R2 in the integer reading,
with negligible-in-N probability eta of any error beyond that or
invalid bit product on independent uniform V,z. Normalize every
product by one fixed test as in Q7. Only the supplied row l and its
public bits V[l,:] need be supported. No special position, secret
auxiliary scalar or separate empty/marked mode is an issuer input.

Here is the specific comparison **to prove**, not a primitive premise.
For each fixed s independently draw a uniform L by D matrix A,
uniform D-column theta, R0-box column e, and put

    V=[A | A theta + C e_s + e],    v=(-theta,1)^T,    Vv=C e_s+e.   (17.2)

Here (-theta,1)^T denotes vertical concatenation. For uniform z
independent of these data, compare the complete outputs of

    Lin(V,z),         Lin(V,z + 2^j v),                               (17.3)
    j in {0,...,3n^2} union {n^4+1}.

Retain V,s,v,e,z and both choices of every instruction. Let beta
bound the gap uniformly in s,j at the enlarged nonuniform sizes.
Reversal allows a negative step after translating the uniform key.
For j<=3n^2 the ideal readings move by at most R1(C+R0).
For j=n^4+1, 2^j=2C, so the position term vanishes modulo q and the
change is at most 2C R0. Thus the comparisons are consistent with
the error allowance; this does not produce a short algorithm.
The gap is averaged over (17.2) with the witnesses *supplied* in
the comparison. They are never provided by an outside primitive
challenge. Even an issuer avoiding any dependence on s internally
must still meet this comparison.

## 2. Bucket assembly

Use Q9's binary dictionary Hmat of height r=O_d(k^d), including
its original single pad, and its coefficient rows and exception
lists. Split the rows into I/B buckets, identifying the local row
address with (l,u) in [L]^2. For each rank coordinate a0 in a
bucket, arrange its B coefficient bits as an L by L matrix U0_a0.
Use their 0/1 lifts. Use fresh uniform V and W^T of shape L by p,
independently per bucket, public. For each a0 draw independent
uniform T_a0 of shape p by L and U_a0 of shape L by p and fresh
C R1-box F_a0 of shape L by L. Release

    Y_a0 = Delta U0_a0 + V T_a0 + U_a0 W + F_a0.                    (17.4)

For each Hmat column j0, sum T_a0 and U_a0 separately against its
0/1 entries. Give the resulting two matrices P additive shares,
with all but the last uniform, and the same independent placements
of the column's flags in P slots as in Q10. A slot gets its two
shares T,U and either no mark or one (s,t). Conditional on aggregates
and placements any particular pair T,U is independent uniform
since P>=2. Slots are not treated as jointly independent.
The full desired slot value is

    V T + U W + b0 Delta e_s e_t^T,                                  (17.5)

where b0 is 0 or 1. No s,t are needed when b0=0. Subtract the sum
of the P slots from the Y sum in that column and read the nearest
of 0 and Delta. Negating Delta has no effect. Error accounting is
below. No private T,U or placement is separately released.

For the comparison changing Q9's representation at (s,t) of one
bucket, program V as in (17.2) and independently program W^T in
the same manner at t. In row notation write

    w W=C e_t^T+f.

Use the Q10 ordinary decision LWE premise at D, q as here, L
samples, integer error mass proportional to exp(-pi x^2/D^2)
reduced modulo q. The elementary box change in Q10 Section 2 costs
at most

    eps_box = eps_A + 10 L exp(-pi n^4) + L D n^2 / R0

per public matrix. Add the known C-scaled point to the last column
after the box change. The two comparisons recompute every dependent
field, using only the supplied matrices, never requiring the
programming witnesses. On returning to genuine uniform matrices
pay twice more. This is the only additional ordinary decision
comparison beyond Q9. No assumption about a supplied key or trapdoor
is being used in this step.

Let delta_a0 be the *integer* new minus old bit at the changed
row. Couple

    T'_a0 = T_a0 - C delta_a0 v e_t^T,      U'_a0=U_a0,
    F'_a0 = F_a0 + C delta_a0 e e_t^T.                               (17.6)

By (17.2) this keeps every Y fixed, including U0's change by
delta_a0 e_s e_t^T. The T's remain uniform and translating F costs
<=r L R0/R1 total, charged **after** all slot changes and before
unprogramming. For column j0 put c0=sum_a0 delta_a0 Hmat[a0,j0],
an integer of absolute value <=r. Q9's equality means its flag at
(s,t) changes by c0 modulo two. Change the aggregate T by
-c0 C v e_t^T via |c0| steps, toggling just this point each time.
For insertion the selected slot then changes by

    T'=T+sigma C v e_t^T,     U'=U,      sigma in {-1,+1}.             (17.7)

Reverse the corresponding insertion for deletion. Use the same
uniform empty-slot choice and translation of shares as in Q10
Section 4. In each column the other positions have constant
placements during a unit coupling, and there is room even on
temporary toggles under Q10's load bound. Uniformity follows also
by choosing the changed slot first, then P-2 unrelated shares and
solving for the last unrelated share using the common required
aggregate minus the changed share. This remainder is common; the
aggregate itself changes.

## 3. Actual slot implementation

Use fresh independent uniform x (p-column), y (p-row), and M0
(p by p), and independent R1-box d0 (L-column) and g (L-row).
Publish the two ordinary vectors

    r0 = V x + b0 C e_s + d0,       h0 = y W + b0 C e_t^T + g.

Compute but do **not** release directly

    X = T - x h0 + M0 W,            Z = U - r0 y + V(x y - M0).        (17.8)

Call Lin on each of the L columns of X with V, and on each of the
L rows of Z, transposed, with W^T. Use independent tapes. Add the
two answers at (l,u) and the literal product r0[l] h0[u].
Indeed

    V X + Z W + r0 h0 = V T + U W + (r0-Vx)(h0-yW).

Expanding the last product gives the mark in (17.5), plus
b0 C e_s g + b0 C d0 e_t^T + d0 g. Each entry has absolute error
<=2 C R1+R1^2. Given the public matrices and slot randomizers
x,y,M0,d0,g (not the share tapes or Lin coins), each Lin
key is marginally uniform by the uniform T or U of this slot.
The correctness comparison therefore needs uniform matrices only
on the genuine endpoints. The total circular error before the
nearest-center decision is bounded by

    r C R1 + P (2 C R2 + 2 C R1 + R1^2) < q/4

eventually. Union bound over all 2L Lin calls per slot. There is
no conditioning on key acceptance or on correctness in the proof.

## 4. Reindexing the two factors

In the insertion coupling from an empty slot set

    x'=x-v,       y'=y-w,          M0'=M0-v(y-w),
    d0'=d0+e,     g'=g+f.                                           (17.9)

Both released vectors stay fixed exactly. Conditional on the
witnesses, x',y',M0' have the required joint uniform law by a
triangular bijection. The two translated boxes cost <=2 L R0/R1
in joint variation, charged once per unit step, not per Lin bit.
Refresh them after the linear changes, recomputing the marked
transcript at that time rather than holding r0,h0 fixed.
At these coupled inputs direct subtraction gives

    X'-X = v (g+f) + (1+sigma) C v e_t^T,                           (17.10)
    Z'-Z = d0 w.

For the first identity factor out v to obtain
sigma C e_t^T + h0 - (y-w) W. For the second,
x'y'-xy-(M0'-M0)=-x w, so the change is (r0-Vx)w.
The correction to M0 is important: omitting it leaves a term
involving a full uniform key instead of d0. In particular no
control of the size of x,y,v,w as integer vectors is required.
For sigma=+1 the extra term **does not vanish as a key**.
It accounts for j=n^4+1 in (17.3). Only after multiplication by
V does its point contribution vanish.

Each scalar coordinate of g+f and d0 has absolute value <R1
eventually. Use signed binary expansions of their absolute values,
and the separate high step at t for sigma=+1. Change columns of X
in order, then rows of Z, each by the indicated powers in order,
using at most

    K = 2 L (3 n^2+2)

calls to (17.3) per unit change. There is no exponential sequence
of unit shifts. Use fixed possible bit slots in the telescope; a
bit not present contributes zero.

### Full context in a single comparison

For an X step the challenge provides V,s,v,e, the uniform current
column on the positive side of that step, and its list. Independently
sample W and its programming data, all slot coins and the other
columns of initial X and all initial Z uniformly. Undo any earlier
column shifts and, for a negative bit, the orientation of the
current shift. This determines initial X and Z in their exact law:
conditional on the fixed witnesses and slot coins all translations
are fixed, and the original pair of shares T,U is uniform. Compute
T,U by inverting (17.8), then form (17.7) and the remaining coupled
data. For a Z step exchange the roles, transposing the challenge
and sampling V and its programming data independently. All of
(17.9)-(17.10) are computable in this comparison. The bit's sign
and presence may depend on supplied witnesses and sampled coins;
return zero on a missing bit, and complement the test on a reversed
one to obtain the signed difference. A factor two for the two
orientations is also safe.

Now generate the other shares from the changed pair as in Section 2,
the known programmed bucket tables including (17.6), preceding and
following column contexts, all other buckets and every other Lin
call with its current key and fresh coins. This uses the honest
conditional distribution of the other shares, not an independence
assertion about the entire slot vector. The challenged key is not
required during the prior outside decision step. All table and
winner decisions in the larger Q9 proof use the actual supplied
output, and the new S-size allowance includes the whole composition.
No hidden selection probability is divided out.

## 5. Length, loss and verdict

Public schedules of the two permutations at each Lin instruction
are assembled as in Q10 Section 6. For the X call the choice pair
lookup uses bucket, j0, and the second local index u; the public
input bit uses the whole row address for V[l,:] or the local index.
For Z interchange l and u. The selected vectors r0,h0 use the same
small lookup arities. Products of two residues use parallel partial
products and carry-save plus final carries of depth O(log n);
the remaining slot sums and the final threshold also add O(log n).
Thus the slot contribution, including every public lookup and
multiplicity of gates, is at most

    poly(n) ((I/B) M L + I) (L^(1-gamma)+1).

The Y arm costs poly(n)(I+M)(r+2)^128 as in Q10. In particular
the first term above saves gamma m/2 in log length relative to IM,
not gamma m. The dictionaries V,W, literal vectors, all label
bits and all calls fit. Construction, storage and all comparisons
are bounded polynomially in N; I,M,B,L,D are fixed polynomial
powers up to lower-order terms. Allow all surrounding computations
and advice at every fixed polynomial in N. As in the Q9-Q11 review
one can take a conservative predecoder xi=gamma/(48*2^20*(d+1))
and pad the final scalar to 2^floor((1-xi/2)h). Offset copies and
the decoder cost 2^o(n). Use the same finite canonical convention
for the initial range, and full verification and exact fallback.

For clarity use Q10's eta_load, L0=(I/B) M P and placement rounding
charge delta_p=L0 2^(-n^2). At most P-2 ordinary marks suffice
outside eta_load; the single change can add one even on an
intermediate toggle. In the notation of the
[earlier ledger](review-q9-q11/report.md), sufficient terms are

    eta_P <= eta_load + 2L L0 eta + delta_p,
    beta_P <= 4 eps_box + r L R0/R1 + eta_load + 2 delta_p
              + M r (2 L R0/R1 + 2 K beta).

Use ideal placements during the coupling and charge their finite
sampling at the endpoints. Insert these terms into (9.4), charging
the ordinary and alternate list caps as there. All factors are
poly(N). Conditional on a positive proof of (17.1)-(17.3) with the
stated bounds and the independent ordinary premises this would
supply the scalar input of the outer conversion.

**First open step.** Find Lin with the fixed schedule, common short
length, accuracy and the specified linear comparison. A wide sanity
check is to print all L readings in fixed order after adding
independent C R2-box errors. Translation bounds the variation by
O(L R1/R2) with all witnesses, but L full readings repeated per key
lose the required saving. Conversely a literal dot product with
the supplied key has the right accuracy and price but is not a
proof of (17.3). The mark-free input interface, not either of
those baselines, is the new reduction.
