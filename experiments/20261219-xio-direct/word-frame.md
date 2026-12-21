# Q191. Pair-uniform frames, a local plateau and its recovery

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q186](uniform-word.md), [Q189](word-refit.md),
[Q190](word-quadrature.md). **Author proofs. A sufficient
objective with a known optimum, an asymptotic limitation of
one search rule, and table-only recovery on those examples.
No unrestricted construction yet.** All arguments concern
a combinatorial compiler subroutine, not a security premise.

## 1. A fixed second moment with an attainable fourth moment

Use N=2^n, r=floor(beta n) for fixed rational 0<beta<=1/128,
d=floor(r/2^28), p=2^-d, H=2^(3r), L=2^(floor(n/2)-5r).
Write f(x) for the sign of the desired last bit in Q186.
It is balanced. Use positive n-wire NOT/CNOT/Toffoli with
distinct wires, chronological steps internally, rightmost acts
first in the printed word. For a candidate word w write

    F(y)=f(w^(-1)(y)),   c_u=E_y F(y) (-1)^(u dot y),
    R(w)=sum_u c_u^4.

The constant coefficient is zero and sum c_u^2=1 by
orthogonality. Thus

    R(w) <= max_u |c_u|^2 <= sqrt(R(w)).                         (191.1)

Any w with length <=L-O(n^2) (reserve enough for one affine
map) and R(w)>=16p^2 supplies a response: compute a maximizing
nonconstant parity of w's output into the last wire. A linear
bijection with this row uses O(n^2) CNOTs by elimination and
three-CNOT swaps; a NOT can set the polarity. No extra wire.

For fixed w, postcompose with the N(N-1) affine maps z -> a z+b
of the binary field of size N, a nonzero. These are binary
affine bijections. A field basis can be found with polynomial
work in N, e.g. enumerate monic degree n binary polynomials
and trial divide by monic factors up to degree n/2. For
existence, the roots of X^N-X in a splitting field are distinct
and form a field by Frobenius. Proper subfields have sizes
2^j with j a proper divisor of n and lie in the corresponding
root sets of X^(2^j)-X. Their union has size <N, so some
element generates the extension. Use public ties.

Every ordered pair of distinct inputs goes to a uniform
ordered distinct pair, independently of w in the sense that
its distribution does not depend on w. Indeed the images
determine a,b uniquely. Also, as a varies, the last output
bit of a z ranges once over all nonzero linear forms:
if two gave the same one, their difference would give
zero despite invertibility. Thus this uniform list has

    E S^2 = 1/(N-1),    E S^4 = R(w)/(N-1).                      (191.2)

The means after one S^2 size bias are exactly R(w).
The identity start and the unknown genuine U in Q186
give **identical full two-point action**, while U reaches
R=1 and hence the largest fourth moment compatible with
that second moment. This is an existence statement: U
itself is not an allowed table-only choice. The computational
question is to find *one common preword* by the table,
not a separate recoding per address. The support size
of this witness list and its description length do not
settle the question.

## 2. A move on four frequencies at a time

Up to affine maps, one Toffoli can be written

    T(x) = x + v (a dot x)(b dot x),

with independent binary forms a,b, nonzero direction v,
and a dot v=b dot v=0. Extend a,b to a basis of forms
vanishing on v and complete with one dual to v, then
conjugate the ordinary gate by this basis. Conversely,
moving arbitrary affine gates before and after a Toffoli
to one side gives this form up to control offsets, whose
extra terms are affine shears along v. R is invariant
under affine bijections because they permute Fourier
coefficients up to signs. Any basis of the same plane
span(a,b) changes the quadratic only by a linear form.
Thus for the energy and affine orbit of the result it
suffices to check this displayed move.

After appending T replace F by F composed with T. For
u dot v=0, c_u stays unchanged. For u dot v=1 the
coefficient becomes

    (c_u + c_(u+a) + c_(u+b) - c_(u+a+b))/2,

by expanding the sign of a product of two bits. Thus
each affected plane coset is transformed independently.
On a coset with old coefficients x,y,z,t the change
in fourth energy is

    (3/4) [ (x^2+y^2+z^2+t^2)^2
            - 2(x^4+y^4+z^4+t^4) - 8xyzt ].                    (191.3)

This follows by expanding the four fourth powers. A
polynomial number of such moves, including all affine
choices around a single gate at each step, can be searched
in poly(N) by enumeration of a,b,v and exact arithmetic.
No enumeration of the whole affine group is needed.

## 3. A family on which even ties do not suffice

Let m=floor((n-r)/6). Take m disjoint six-bit blocks x_i
in the first n-r coordinates and last bit t. Put

    f(x) = (-1)^(t + sum_i [x_i=0]).                             (191.4)

This is a Q186 input. Flip t once for each zero block,
with NOT gates on the controls to obtain positive tests.
A constant number of gates per block suffices eventually,
using dirty wires and restoring them. Explicitly for a
conjunction A B with disjoint nonempty control groups
of size at least two, toggle a borrowed bit by A,
toggle the target by that bit times B, then repeat
both toggles. The net change is A B, independent of
the borrowed bit. Recurse down to at most two controls,
using distinct spare bits for the bounded recursion.
For three controls split 2+1. The unmentioned wires
suffice for all large n. Thus a spelling of length O(n)
exists, far below H.

**Claim.** Starting at identity, any sequence of affine
moves and single Toffolis that never decrease R stays in
the affine orbit of (191.4), regardless of the number of
steps. Throughout, the best parity score in absolute
value is (31/32)^m, eventually less than 2p.

Indeed the spectrum is supported on e_t + V where V
contains all forms on the m blocks and is zero on other
bits. On that coset the coefficients are products of
local coefficients C(u)/M, where

    M=64,    C(0)=M-2,    C(u)=-2 for u!=0.

This proves the maximum and its eventual bound: m grows
as (1-beta)n/6, whereas d<=n/(128*2^28). It remains to
check all moves, including ones across different blocks
and directions outside the blocks. Affine invariance
and conjugation reduce induction to the displayed f.

**Planes not contained in V.** Every frequency packet
has at most two nonzero entries. By (191.3) a single
nonzero entry strictly loses, and two give change
-(3/4)(x^2-y^2)^2. In the latter equality case the
two entries agree including sign: magnitude determines
the number of nonzero block frequencies. Choose the
first direction of the plane to be the nonzero one in
V if it exists. Equal entries separated by this
direction and two zeros are fixed by the transform.
Empty packets are fixed too. Thus equality here leaves
f unchanged up to affine maps.

**Planes contained in V.** The details below show that
a move with unchanged energy only changes f affinely.
They are needed because the same claim for smaller blocks
does not follow by taking independent products.

For each block take a_i,b_i,v_i to be the restrictions.
Index a five-entry vector by J, the three directions
a,b,a+b, and K. The raw local entries are the sums over
local frequencies u of

    C(u)^4,
    C(u)^2 C(u+d_i)^2                    for d=a,b,a+b,
    C(u) C(u+a_i) C(u+b_i) C(u+a_i+b_i).

The twisted entries insert (-1)^(u dot v_i) in these sums.
Write

    J=(M-2)^4+16(M-1),  I=8M(M-2),   D=16M,
    x=I/J,  s=D/J,  t0=1-s.

Divide all local entries by J. The raw vector has first
entry 1; each direction entry is 1 if d_i=0, x otherwise.
The last entry is respectively 1, x, -s for local rank
0,1,2 of the two forms. In a twisted vector subtract s
from all entries if v_i!=0. Then zero any direction entry
with d_i dot v_i=1, and zero K if any direction was
zeroed. To verify the table, away from the zero arguments
the summands equal 16. The exceptional points are a
subspace of size 1,2 or 4, with constant product there.
A nontrivial twist removes the background sum D. A
twist nontrivial on the exceptional subspace also sums
its correction to zero.

Take the coordinatewise products of the raw vectors and
of the twisted vectors, denoting them by A and B. Put

    Phi(z) = -z_J + z_a + z_b + z_(a+b) - 2 z_K.

Summing (191.3) over affected packets yields the change

    (3/8) (J/M^4)^m [ Phi(A) - (-1)^(v_t) Phi(B) ].              (191.5)

Indeed summing over frequencies counts each ordered
pair of distinct members once across the three directions
and each fourfold product four times. Restricting to
u dot v=1 gives half the untwisted sum minus half the
twisted sum, with the displayed sign from e_t.

For M=64 we have

    J=14777344, I=31744, D=1024,
    2s < x,   5x < 1-s,   5x^2 < s(1-x).                        (191.6)

Say a block is incompatible if at least one of its two
local forms pairs nontrivially with v_i.

*First suppose all blocks are compatible.* On any
subset of blocks the product of their twisted vectors
has Phi <=0. At rank at most one for the restricted
plane it is zero by cancellation: one direction
vanishes on that subset and the other two give equal
entries including K. At rank two, divide each vector
by its positive first entry. Each direction product
is <=x/(1-s), and the absolute last product is also
<=x/(1-s), since some local rank is positive. Thus
Phi<0 by (191.6). This applies also to the raw product
with zero twist, so Phi(A)<0. Expand each active raw
vector as the twisted vector plus s times the all-ones
vector. Every extra term in Phi(A)-Phi(B) is nonpositive.
Therefore (191.5) is negative for v_t=1 and nonpositive
otherwise. Equality requires v_t=0 and deletion of **each**
block i with v_i!=0 separately to leave rank at most one,
by the single-deletion terms of the expansion.

For such equality, the new zero test on block i with
v_i!=0 is the test that x_i + v_i Q(x)=0, with
Q(x)=(a dot x)(b dot x). It can only hold for x_i in
{0,v_i}. On these two settings both local forms vanish,
so Q may be replaced by its restriction at x_i=0.
This restriction is linear (possibly zero) since the
two remaining forms have rank at most one. Replacing
Q in each such block by its own restriction gives a
linear change of variables, leaving other bits alone.
It is an involution: every correction is along v_i and
preserves both local forms, hence all the restrictions.
It gives exactly the same resulting sign table, even
if the actual gate also changes ignored bits.

*Now suppose an incompatible block occurs.* For each
of the three directions the number of local failures
is even by the global orthogonality. At least two
directions fail somewhere, each in at least two blocks.
In particular at least two blocks are incompatible.
Then B_K=0, at most one twisted direction survives,
and Phi(B)<=0 since that coordinate is <=B_J.
Also Phi(A)<0 as above. It remains to show
Phi(A)-Phi(B)<0. Each failed direction and |A_K|
is <=x^2. Let j>=2 count the blocks with v_i!=0,
so B_J=t0^j. With no surviving direction the difference
is <=-(1-t0^j)+5x^2<0.

With one surviving direction d, let l>=1 be its
number of nonzero blocks. Then A_d=x^l and
B_d >= t0^j ((x-s)/t0)^l, since (x-s)/t0<=x.
For y=(x-s)/t0,

    x^l-y^l <= l x^(l-1) s(1-x)/t0 <= s(1-x^l)/t0.

Hence B_J-B_d <= t0^(j-1)(1-x^l), and

    (A_J-A_d)-(B_J-B_d) >= s(1-x).

The other terms cost at most 4x^2. This is strictly
smaller by (191.6). This completes the proof for all
directions. In particular, even allowing zero-gain
moves to change the next move set cannot produce the
needed parity by this nondecreasing search.

## 4. Escaping by one table-derived change of coordinates

This family is *not* a hard case for the underlying prediction
problem. Here is a deterministic table-only producer of a
perfect bit even after an unknown invertible affine change of
the inputs. In original coordinates let the input space be
E, and let the m hidden block maps be A_i:E -> F_2^6.
Their stacked rows and the hidden last linear form ell are
independent. The translated target has Boolean exponent

    c + ell(z) + sum_i [A_i z = b_i].

No A_i, b_i, ell or c is supplied. Compute the autocorrelations

    C(v) = E_z f(z) f(z+v)
         = (-1)^ell(v) (15/16)^#{i:A_i v != 0}.                (191.7)

Indeed the blocks are independently uniform, and translating
a singleton test by a nonzero vector flips two of 64 values.
This calculation needs no independence of different calls to
the producer. All correlations can be computed exactly by
direct sums or the Walsh transform of the squared spectrum.

The set Z where |C|=1 is the common kernel of the blocks.
On |C|=15/16, group v,w together iff |C(v+w)|>=15/16.
This is exactly equality of their unique active block index:
distinct indices give two active blocks in the sum. Modulo Z
each class spans the corresponding six-dimensional summand,
and the summands are independent. Take six representative
basis directions per class. Add to each, if needed, a fixed
element e of Z with C(e)=-1, so that each direction has
positive correlation. Such e exists by independence of ell.
Complete by a basis of the positive-correlation part of Z
and then e itself. Use public ties throughout. The inverse
basis matrix now gives coordinates in which ell is the last
bit, and each hidden block tests one exceptional value of its
own six bits. Set all other coordinates to zero and inspect
the 64 entries: the unique minority point identifies that
exception. Evaluation at the origin fixes the global constant.

Compute these linear coordinates by CNOT elimination and
apply the recovered controls as in Section 3, with the
constant NOT if needed. This is a positive n-wire word of
length O(n^2) and perfect score; no initialized workspace.
For an arbitrary table try the computation with consistency
checks and keep a result only after actual evaluation.
A failed structural test does not disprove the Q186 promise.
A valid word can be scored regardless of how it was found.
Construction and verification have polynomial cost in N.

**Scope.** The proof in Section 3 concerns single-gate
nondecreasing trajectories, including arbitrary affine gates.
It is not a failure of multi-gate changes, temporary losses
or the Q186 reduction. In particular it does not assert a
lower bound on the actual random full-row parity law of
Q186 or on comparison B. A useful next direction is to
use the endpoint table itself to choose a *coordinated*
change preserving or increasing energy across a whole block
without constraining its intermediate values. The observed
autocorrelation need not factor as (191.7) in general.

## 5. Checks and finite conventions

From the repository root on 146675c plus drafts, Python
3.14.4, standard library:

    python3 -B experiments/20261219-xio-direct/check_word_frame.py
    python3 -B experiments/20261219-xio-direct/check_frame_blocks.py
    python3 -B experiments/20261219-xio-direct/check_frame_recovery.py

* [Orbit check](check_word_frame.py), [data](word-frame-results.json).
  Exhaustive affine orbits of 12,870 balanced signs on four
  wires and of all 65,536 five-wire shears on four control
  bits. In the latter test use only affine maps on the controls,
  affine changes added into the last bit, and Toffoli conjugates
  whose two controls ignore the last bit. These preserve the
  parity of the control truth table: a bijection of the four
  input bits preserves weight and a two-form product toggles
  four entries. Use the best energy within each parity, 1
  for even and 151/256 for odd. On the full four-wire case
  there is no such shear restriction. All gates on the orbit
  representatives were checked by both direct permutation
  and (191.3). The quotient graph is valid by affine
  invariance and closure of the permitted move family under
  affine conjugation in each test. The number of tables with
  no nondecreasing path to the respective maximum is 1,920
  and 3,840. All have a path with temporary decreases in
  <=3 nonlinear moves. Small cases alone would not give
  Section 3: their initial best parity can be substantial.
* [Local transforms](check_frame_blocks.py), [data](
  frame-blocks-results.json). The choice M=64 matters.
  With two *three*-bit zero tests on bits 0-2 and 3-5
  and last bit 6, masks a=1,b=10,v=10 increase energy by
  a factor 127/121. For six bits, checked all 262,144
  local triples of masks, including 16 distinct signatures,
  and 1,267 globally legal signature tuples through three
  blocks. The 248 equalities agreed with the single-deletion
  criterion. The proof, not this check, covers arbitrary m.
* [Recovery](check_frame_recovery.py), [data](
  frame-recovery-results.json). Nine instances on n=9,14,15
  with one or two active blocks, including the unmodified
  table and two affine changes for each n, deterministic
  seeds 191*n+trial. Verified every gate and the last sign
  on all 148,992 inputs. This test takes the indicated
  structured family as input; the general consistency
  checks above belong in any broader use. No security
  experiment or numerical extrapolation is involved.
