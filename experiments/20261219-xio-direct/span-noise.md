# Q178. Take the whole real span of the public columns

21 December 2026 on 146675c with the direct drafts.
[Plan](plan.md), [Q167](direct-cross.md),
[all powers](constructive-resume/bank-shear.md).
**Unconditional mask construction; conditional scalar compiler.**
The new representation question is linear over the reals.
No small coefficients, integral representation, circuit for the
representation, or access to the second description at issuance
is required. Nor is the error of either track needed separately.
This is a different issuer, not a proof of (8) of bank shear.

## 1. A public noise algorithm

Fix a positive integer modulus q, an integer matrix Y with M
rows and w columns, absolute entries <=H, rank r over Q, an
even integer X>=2, and a precision cost 0<zeta<1 given as
a dyadic. There is a bounded fair-bit sampler for a column
R modulo q, using only these data. Its work is polynomial in
M,w,log(2H+2),log q,log X and log(1/zeta). It has two
properties. Norms on entries here are maximum norms.

* On **every** tape, Y R has a lift modulo q of norm
  <= r X + r H.
* Let v be any integer w-column with

      Y v = e + q c,     e,c integral,    e in col_R(Y).       (178.1)

  Then the total variation distance between R and R+v mod q
  is at most

      r ||e|| / X + 2 zeta.                                   (178.2)

  The statement is simultaneous as a bound for each v, not
  a single coupling working for all v. The algorithm is
  independent of v. The height of the real coefficients in
  a representation of e does not enter the estimate.

In particular it suffices to check (178.1) by linear identities
about e. Equivalently c lies in the same real span. Integral
columns in a rational real span have rational coefficients
there, by elimination, but need not have integer coefficients.
No rounding of a solution of a poorly conditioned linear system
is used to establish the translation bound.

### Pivots

At rank zero sample uniform residues to total error <=zeta by
the finite rule below. Otherwise choose independent column
indices I, with F the remaining indices. Choose r row indices
B giving a nonsingular integer A=Y[B,I]. Put

    Delta=|det A|,    J=Y[:,I] A^(-1),     W=Y[B,F].

Then Y=J Y[B,:]. Make all entries of J at most two in absolute
value. Indeed if |J_(i,j)|>2, replacing row j of A by the
selected columns of row i multiplies the absolute determinant
by |J_(i,j)| by multilinearity. Repeat with deterministic
ties. Delta starts at >=1 and is bounded by r! H^r, so a
polynomial number of replacements suffices, using rational
arithmetic. Delta J is integral.

### Extra finite translations

Compute generators modulo Delta of the subgroup

    G = {b in (Z/Delta)^r : J b integral}.                      (178.3)

The test does not depend on the representative. To make
the complexity explicit, start with r generators, the
columns of I_r. For each row a of the integral matrix
Delta J, let G0 be the current generator matrix and
form u=a G0 reduced modulo Delta. A combination G0 x
survives precisely for u x=0 mod Delta. For nonzero u
use integer extended gcd operations to put u D=(g,0,...,0)
for an invertible integer change of columns D with integer
inverse and g the gcd of the entries. Replace G0 by

    G0 D diag(Delta/gcd(Delta,g),1,...,1)   mod Delta.

This generates exactly the surviving subgroup, including
when generators are dependent. Indeed every allowed x in
the new coordinates has first coordinate divisible by the
indicated factor, with all others free. A zero u needs no
change. One may combine a running gcd and an entry using
a two by two matrix with first column the Bezout coefficients
and second column the two entries interchanged and one
negated, divided by their gcd. Skip pairs of two zeros.
The coefficients at each such operation are polynomial
in Delta in magnitude; reduce the running generator
matrix modulo Delta after each operation. This proves
polynomial bit cost even for large determinants. For
Delta=1 just use the zero subgroup.

### Sampling and proof

Consider first these independent ideal finite uniforms:

    t   : r integers from [-X/2,X/2),
    b   : uniform on G,
    d   : |F| integers modulo q Delta.

Generate b as a random linear combination of the final
generators with independent uniform coefficients modulo
Delta; every image element has the same number of
preimages by translation. Take the standard representatives
for b,d. Use

    x_F=d,       x_I=A^(-1) (t + q b - W d),
    R_F=d,       R_I=floor(x_I),                             (178.4)

reducing R modulo q at the end. Floor is componentwise,
also on negative arguments. The pre-rounding image is
J t + q J b. The second term is zero modulo q by (178.3),
the first has norm <=r X, and the rounding error costs
at most r H on each output. This proves the tape bound.

For (178.1), c=J c_B since both Yv and e are in the column
space. Thus c_B mod Delta lies in G. Translate

    t -> t+e_B,      b -> b+c_B,       d -> d+v_F.

The last two translations preserve the laws exactly.
The first changes the uniform box by at most
sum_i |(e_B)_i|/X. Before the two modular reductions the
change in x_I is exactly v_I, since

    A v_I = e_B+q c_B-W v_F.

Reducing b,d changes the numerator in (178.4) by multiples
of q Delta, so changes x_I by multiples of q. Floor commutes
with these integer shifts. Thus the output is **exactly**
translated modulo q, even for an x_I on a rounding boundary.
The same formulas outside the original t box can be used
just for the coupling. This proves (178.2) for the ideal law.

For each scalar uniform on m>=1 outcomes, reduce a fair
p-bit integer modulo m, where 2^p>=m(2w+1)/zeta.
Its total variation error is <=m/2^p by counting preimages;
translate the box for signed entries. There are at most
2w such draws, so the joint cost is <=zeta. All auxiliary
integers have polynomial bit length by the determinant
bound. Every actual tape still satisfies the same lift
bound; the two endpoint distributions pay 2 zeta in total.

## 2. One pair of tracks for the full scalar

Use the December B contract of Q167 Section 1 with all
quantifiers unchanged. For the scalar interface take
n/4<=h<=n-3 and depth as in that section. Use T=1 and
M=2^h **in this note**, no row decomposition. Use both
tracks of Q167 Section 2 for the same h-bit argument,
same common fixed description layout, d0=n^c0 for fixed
c0>=3, l0=2 ceil(n^4/2), ell largest odd integer at most
floor(l0/6), q=2^ell and m0=(d0+1)ell. Track input errors
have box width B=2^(n^2). Write u0 for the number of
description bits. As there, populate one uniformly chosen
side with the supplied description, leave the other
uniform, and keep the ordered public arrays, not the side.

For a track j use the selected column y_j(z) of Q167
(167.1). Include in Y at row z all binary digits of
both y_j(z), even on dummy sides. Thus the active key
yields an integer column h_j of coefficients supported
only on its own digits: use the residue of 2^r times
the corresponding key coordinate for digit r. For
a genuine track j,

    Y h_j = (q/2) f_j + g_j   mod q,
    ||g_j|| <= B (m0+1)^d1 <= 2^(2 n^2),                       (178.5)

where d1=O(D+log n) is the common evaluation depth.
This is the actual signed small lift of the propagation
error. No approximation in real arithmetic defines g_j.

Allow **any** additional columns computed from the public
tracks, parameters, the common function table f and
independent bounded public coins. The table is for
generation only, not a free reader input. In the two
ordinary changes the reduction has the other description
to evaluate it, and at the middle comparison the two
tables agree pointwise. Any fixed deterministic use of
that table in generating the columns therefore couples.
Require fixed total width w<=2^floor(h/8) eventually,
integer entries bounded in magnitude by H<=2^(n^2),
and deterministic evaluation of the bits of a column
on z by five-state programs of length <=2^(h/4+o(n)).
These bounds are convenient sufficient conditions;
the two track blocks themselves are only poly(n) columns
with bit cost 2^o(n). Require all data and column programs
computable in bounded poly(N) time; extra fields must be
available without either key and without a private side
choice. Pad the coefficient columns by zeros. Use the
Section 1 sampler on Y with

    X=2^floor(ell/2),          zeta=2^(-n^2).

Release only the public ingredients for the columns and

    L = h_j + R mod q                                            (178.6)

for the active j, in the fixed compiler. Neither the
uniform noise choices nor any auxiliary values used in
(178.4) are released. Read the bit by testing entry z of
Y L mod q in the open interval (q/4,3q/4). The error
about (q/2) f_j has absolute lift bounded by

    2^(2 n^2) + w (X+H) < q/8

eventually, even on the worst tape and with arbitrary
values on the dummy side. This needs no basis condition.

### The precise missing property

Use two genuine independent tracks of equivalent
descriptions placed by a fair permutation. Define p_bad
as the probability, including the public column coins,
that

    g_1 - g_0 in col_R(Y)                                       (178.7)

**fails**. Subscripts now name the two descriptions in
their assigned positions. No algorithm must learn these
errors from the public data. It suffices to prove the
membership by a representation using the genuine coins.
This is an algebraic design requirement, not a new
computational premise.

The complete scalar publication gap is bounded by

    2 Ebox(u0 m0,B) + p_bad + w 2^(2 n^2+1)/X + 2 zeta.         (178.8)

Here Ebox is only the ordinary quantitative input and
box conversion of [tracks](constructive-resume/tracks.md)
(1), at the enlarged nonuniform sizes in Q167. To see the
bound, install the unselected track as in Q167. Given
the ordinary public arrays of this track the reduction
can compute Y, every pivot, the actual bounded sampler
and (178.6), using the key of the independently generated
selected track. In the middle use identical track tapes
and public auxiliary coins for the two choices. At every
pair satisfying (178.7) take v=h_1-h_0, e=g_1-g_0 in
(178.1); the f terms cancel **for all addresses**.
Equation (178.2) controls the entire coefficient column,
not just its values after multiplication by Y. Pay one
on the other pairs without conditioning either ordinary
change. Erase the old unselected track on the other
side using the same argument. The endpoints have the
correct random positions. The postprocessing can retain
both original descriptions throughout.

All tracks are for the same complete domain, so there
is no direction change on a row chosen after seeing
the noise. In particular there is no factor T in
(178.8), and no C,O or K field of Q166 or warm bank
of bank shear. A **single** expression for the error
difference on all inputs is needed. Pointwise choices
of coefficients depending on the address do not work.

### Price

Canonical low ell bits suffice under the modulus,
including on negative column entries. Products with
the fixed coefficient entries, truncations and final
comparisons have depth O(log n) over the column bits,
using partial products, parallel triples and parallel
final carries as in Q167. With T=1 there is no row
multiplexer. Use the five-state literal total of Q167
Section 4 with w summands: <=poly(n) w^(23/5) copies
of the largest bit cost, already counting all requested
summands. Thus

    poly(n) w^(23/5) 2^(h/4+o(n))
          <= 2^(33 h/40+o(n)) < 2^floor(7h/8)

eventually, since 7/8-33/40=1/20 and h>=n/4.
This is a fixed literal program, not an oracle for Y.
None of the generation-only linear algebra is printed.
All heights are polynomial bits; M,w are polynomial
in N. Adopt the common padding and finite truthful
fallback conventions of Q167, including its separate
one-wire parity exception. All large-n correctness
bounds are independent of any security threshold.

With a uniform negligible bound in N on p_bad and the
ordinary costs, the Q167 Section 5 upper transfers
would use the same xi=1/8 and eps=1/9360, **subject
to their separate dependencies and review**. The
intended result remains for every fixed polynomial
bound on positive n-wire NOT/CNOT/Toffoli words
(distinct wires, rightmost gate first), N=2^n, bounded
poly(N) generation, same permutation everywhere on all
tapes, same wires, public length Theta(N^(1-eps)), and
negligible-in-N gap of complete words for nonuniform
poly(N) tests given both equivalent sources even at
unequal lengths and poly(N) fresh calls. Any polynomial
number of fresh scalar hybrids still multiplies the
actual single-call bound. There is no reason to discard
p_bad on the basis of the correctness estimate.

## 3. Where the private factors occur

In the public universal evaluator of Q167, fix a path p
from one occurrence of an encrypted input bit to the
output. If an input is repeated, count its occurrences
separately. At each AND with left value a and right
ciphertext C_R, the propagated row error is

    e_left Bits(C_R) + a e_right.

This follows from the actual multiplication and is an
integer recursion for the bounded lift in (178.5).
Every NOT changes sign. Constants and actual address
bits introduced directly as 0 or Gamma have zero error.
Consequently the contribution of p to the final lift
at address z is exactly

    sign_p b_p(z) e_leaf W_p(z) e_last,                         (178.9)

where b_p is the product of the true left sibling bits
at right turns, W_p the ordered product of public
Bits(C_R) matrices at left turns in leaf-to-root order,
and e_last the selected unit column. Empty products
are one or identity as appropriate. The row e_leaf
is the actual initial error, independent of z, not a
public entry. The formula holds by distributing the
integer recursion; it does not require independence
across occurrences. Use the same universal evaluator
for both descriptions, not an input-dependent choice
of orientations.

For each path the m0 entries of W_p e_last can be
computed as public integer functions with magnitude
<=m0^d1=2^o(n). They have bit cost 2^o(n) in the
literal interface: the ciphertext computations have
depth O(d1 log n)=o(n) as in Q167. The extra product
of public binary matrices is evaluated on integers
with O(1+d1 log m0) bits by a balanced tree of
O(log(d1+2)) levels of depth O(log n) each. A full
fan-in-two tree of depth d1 has <=2^d1 leaf occurrences.
These bounds include the dummy evaluations.

For example, the following **sufficient** design rule
would imply (178.7), even track by track. Give public
lists of Boolean functions of the address, one per path,
with total size including path occurrences <=2^(h/9)
and each bit costing 2^(h/4+o(n)). Require b_p in the
real span of its list for every needed path except on
an event of negligible total probability in the joint
genuine experiment. Include in Y each list element times
each of the m0 corresponding public entries above.
Since m0=poly(n), the eventual width cap and entry cap
hold. Multiplication by a single bit adds only constant
Boolean depth. Distributing (178.9) proves the claim;
coefficients can be path- and key-dependent, while
the lists and their printed programs cannot require
a key. The lists may exploit f at generation as above,
but a literal address table for f itself would exceed
the program budget. This list test is not necessary. It is also
permitted for both errors to differ from a common
function by arbitrary elements of col_R(Y). Only
the difference must be represented.

For a quick accounting check, if all true hidden factors
on a path are independent of z and all remaining factors
are given by one public product, a single column for that
product suffices. For arbitrary universal circuits a left
sibling can itself be a function of **both** the hidden
description and the full address. Knowing how to compute
it from a supplied clear description is not an allowed
list constructor in the ordinary hybrid. There is no
all-input bound on the needed public lists here.

## 4. Boundary checks

For Y=(2,0)^tr the selected minor has Delta=2. The
integer point (1,0)^tr belongs to the real column space,
not to the integer image. The extra draw (178.3) matters:
at even q a change of q/2 in the coefficient preserves
the whole mod-q image but interchanges the two lifts
in (178.4). Sampling a small real pivot value alone
does not generally cover these translations. At the
opposite boundary Y=(1,q)^tr, v=1 gives lift (1,0)^tr
of Yv mod q, which is not in the real column space.
This latter example just distinguishes small norm from
(178.1); it is not within the height budget of Section 2.

Run from the root at 146675c with the drafts, Python
3.14.4, standard library and deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_span_noise.py

[Output](span-noise-results.json) compares the computed
subgroup and equal preimage counts to enumeration in
125 examples, including 58 proper subgroups and six
pivot exchanges. It also checks 80,700 floor operations,
242,100 integral shift identities including 239,460
nonzero residue translations, and 1,323 box overlap
identities. These are arithmetic checks of Section 1
only. They give no evidence about the size of p_bad
or the security of an ordinary premise.
