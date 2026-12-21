# Q230: one common arithmetic column inside E

Role 2 on 146675c with direct drafts.
[Q230](../uniform-headers.md) Section 1, [checkpoint](uniform-alias-checkpoint.md),
[ordinary schedule](tracks.md) Sections 1-2, [Q179](../private-spans.md)
Sections 1-3, [Q164](../rank-shift.md) Section 5.
**Constructive partial result.** I give a public setup and an
actual compact encoder with exact utility. The sampled-answer order
allows installing one noisy arithmetic representation of the
designated answer *inside the already addressed matrix*. It can
be used on either side, with the original companions present. I
can compare the two descriptions after adding one private short
generator and then erase the nonlinear ciphertexts. I do **not**
have a comparison for adding that generator. Thus this is not a
proof of the Q230 gap, or of B.

The target is B on positive n-wire NOT/CNOT/Toffoli words (distinct
wires, unordered controls, rightmost gate first), every fixed
polynomial source bound, N=2^n, exact same-wire action on all
tapes, bounded poly(N) generation, one length Theta(N^(1-eps))
for constant eps>0. The whole literal comparison includes both
equivalent spellings even at unequal lengths, nonuniform poly(N)
tests and poly(N) fresh calls with negligible-in-N gap. The
intermediate constants below are not enough without the higher
transfers. Nothing here reconstructs a source from its answer.

## 1. Public coordinates that can be programmed

Take either Q230 alternative, its parameters and all dummy
conventions. Write B=m' w^2 for the retained cells, q=K+1,
s=l+1, l=T^2, d=l Rbase<=T^3. Denote the sampled full header
frame by H, and keep y_1=y_0. Only this proof gets both
lists. The product f of an issued list is the sum of d binary
outer products per tile with flags absorbed once on the left.

For the arithmetic let

    d0=n^c0, c0>=3 fixed as in tracks,   l0=2 ceil(n^4/2),
    ell=floor(l0/6), Q=2^ell, Delta=Q/2, L=2^(n^2),
    a0=d0+1, m0=a0 ell, X=2^(8 n^2), zeta=2^(-n^2),
    Lbig=2^(3 n^2).

All residue operations below are modulo Q unless stated otherwise.
Use the first m0 raw bits of each E row as the consecutive
little-endian digits of one residue b and d0 residues A. Thus
b is one B-column and A a B by d0 matrix. **No new dense
group field** is allocated. The same bits are still part of E
when computing E h. They are not independent of all of E.

On honest tapes the last q-m0 rows of H have rank s except with
unconditional probability <2^(s+m0-q) by a union bound. There
is no check for this in the encoder. On success, for any values
of f, H and the sampled y's, prescribing the first m0 bits of
an E row still leaves a surjective evaluation on the s headers
using the remaining bits. Each prescribed prefix therefore
has exactly 2^(q-m0-s) completions. Sample the free bits and
set the remaining pivot bits by that public linear map of
the **sampled proof headers**. Rows are independent. In
particular one may expose A,b as independent fair first
and then complete E. All inputs to the actual encoder still
have their original distribution. Keep the same completion
recipe in each comparison below.

At one ordinary cost one may change that independent b to

    b=A u + Delta y_0 + e,                                  (1)

with u an independent fair d0-column modulo Q and e independent
uniform integer entries in [-Lbig/2,Lbig/2). Indeed sample *all*
answers and products first, then use an ordinary B-sample
pair for A and the response, adding the known Delta y_0.
Complete E on the supplied headers as above and reprocess
everything. This neither reduces a comparison at a fixed
A nor supplies the secret or e to anyone. Outside the good
event use common defaults in this proof, or pay its mass.
Both designated encoders and all companions can run at this
point without the tapes of (1). In particular the other rows
of H, not just h_0+h_1, matter to this programming.

Precisely, let D(m) denote the bound Ebox(m,L) of tracks (1):

    R0=(d0+1) l0+4 n^2,
    D(m)=eta0 + m 2^(-2 n^2) + 10 R0 exp(-pi n^4/2)
                         + m R0 d0 n^2/L.

Use its inherited ordinary uniform-secret decision LWE input
at modulus 2^l0, dimension d0, R0 samples, integer Gaussian
mass proportional to exp(-pi z^2/d0^2), at the enlarged
nonuniform sizes there. This is the same input and quantitative
convention, not an inference from polynomial-size security in n.
The change of presentation in tracks reduces modulo Q, takes
independent binary column combinations, and adds fresh boxes.
The uniform case uses the d0+1 row collision estimate and
the true case the d0 row estimate after paying the old error
times the reciprocal box width. Both B and the number of
columns in Section 2 below are poly(N), so the explicit losses
are negligible in N. For (1) use Lbig in place of L in
the fresh box step; the bound D(B) still applies since the
last term can only decrease. No primitive for
dependent hints, functional encryption, or iO is assumed.

## 2. Actual issuer

The public setup is just the given E, public format and tile
data. There is no shared private state. Per message, encrypt
only its **factor bits**, using one fresh independent key:

    k=(1,k'),    C_x=[ noise - k' Hx ; Hx ] + x Gamma.

Here k' is uniform modulo Q of length d0, each Hx is an
independent uniform d0 by m0 matrix and each noise row uses
independent L-box entries. Gamma is the a0-row binary powers
gadget with ell consecutive columns per row. Use exactly
2m' w d encrypted bits with the prescribed masking convention.
For one retained cell j and lane t, form the a0-column Z_t(j)
given by the last column of the first gadget block of

    C_left Bits(C_right).

The canonical digit matrix satisfies Gamma Bits(C)=C.
Consequently

    k Z_t(j)=Delta left*right + g_t(j),
    |g_t(j)| <= (m0+1)L,

where the noise is the left noise times the selected digit
column plus the left bit times the corresponding right noise.
All g_t are computed only on the issuer's own tapes. With
g=sum_t g_t, Gmax=d(m0+1)L, we have ||g||<=Gmax on every
tape. No expectation over inputs or rank is used.

Define a public matrix V of reading columns, in these blocks:

* the q columns Delta E;
* all separate bit planes of the a0 coordinates of Z_t
  for every lane t;
* all bit planes of b,A from Section 1.

Apart from the first block the entries are zero or one.
This is a specification by addressed formulas, not issuance
of dense Z tables. Write c for the coefficient vector using
h on the first block, the key k times the binary place values
on each lane block, and zero on the last block. Then for
the desired answer y=f+E h over F2,

    V c = Delta y + g.                                        (2)

The use of the half modulus implements the binary parity
including all carries correctly. There is no integer expansion
of f's parity at the reader.

Apply the coefficient sampler of Section 3 with initial c,
error g, and **one private generator 2g with witness 2c**.
This is a valid small lift since 2 Delta=Q. Issue the factor
ciphertexts and the resulting vector z, with the actual
addressed program. Reduce the first q coefficients of z to
their parities before printing; an equivalent convention is
to print the residues but read only their parities. No key,
opening, y, g or additional generator is issued. Read one
iff V z has circular distance <Q/4 from Delta.

For an arbitrary supplied message the same algorithm applies;
it requires no prefix rank, knowledge of other messages, or
alternate factorization. It is exact for every tape at the
eventual parameters below. The private calculation of V can
use the whole E during generation.

## 3. Large parity columns in the small-lift sampler

Here is a useful extension of Q179. Allow an arbitrary residue
matrix V with B rows, but specify a public list of *small*
columns with known V-coefficients and a private list of
such columns. Let S be the real span of just these lists.
Do **not** require the large public columns to belong to S.
Suppose the lists have entry norm <=H0 and let r=dim S.
The Q179 utility and comparison bounds still hold for
inputs c_i with errors g_i of norm <=G0, provided for the
comparison that S is common and g_1-g_0 belongs to S.

Proof: use the common lattice

    Lambda = { x in S intersect Z^B : x mod Q in im(V mod Q) }.

This is the intersection with S, not the sum in (179.4)
without a span requirement. Each supplied short generator
belongs to it. When the hypotheses hold the two error
translates coincide since their difference has preimage
c_1-c_0. Use the same intrinsic pivot coordinates P of Q179
with interpolation J, ||J||<=2. Let D be a positive common
denominator for J, e.g. the determinant in absolute value
from r independent short columns restricted to P. The pairs

    (x,u) modulo Q D,         (D J) x - D V u = 0 mod Q D     (3)

project onto precisely the pivot values of Lambda modulo Q D.
Indeed for integer lifts (3) means J x is integral and equals
V u modulo Q. Conversely any such pair satisfies the
congruence. Compute generators by the successive linear
congruence operations of Q178 (178.3), keeping their u parts,
and adjoin Q D I_r with zero preimages. This gives a generating
list for the entire pivot lattice and coefficients for it.
No error vector or second input is requested by (3).

Now use the independent r by r short block P0 on the pivots.
Its determinant modulus D0 gives D0 Z^r inside the pivot
lattice by the adjugate. Uniform combinations of the new
generators modulo D0 are uniform in the quotient by P0 Z^r.
Continue exactly with (179.6): use the projected error plus
this offset, then add a P0 multiple placing it within r H0 of
a fresh X-box point. Return the initial coefficient plus
the corresponding known preimages and a uniform kernel
element of V modulo Q. At zero rank use just that kernel.
The rounding, bounded-uniform approximation and pivot
arguments of Q179 apply: the two shifted target cosets on
the pivots are identical. Each lattice point p in the inner
box with margin r H0 comes from the unique corresponding
coset and exactly the integer points of p+P0[0,1)^r. Their
count is constant in p on each side by integer translation;
no equality of counts between sides is needed. The normalized
interior laws agree and the outside mass on either side is
at most 4 r^2 H0/X by using box draws with margin 2r H0.
At common p the output images agree since the initial errors
differ in S. Uniform kernel sampling then gives identical
conditional coefficient laws. The resulting bounds are

    ||output error|| <= G0 + 2r (X/2+r H0+G0),
    TV <= 4 r^2 H0/X + 2 zeta.

All determinants and variables in (3) have polynomial bit
length; the bounded fair-bit implementation uses the same
public precision convention as Q179. The important distinction
for price is that V may contain the **large** columns Delta E
but their full integer combinations are not an addressed
integer sum.

For Section 2 take as public list all the small bit planes.
One may also include poly(n) small named coordinate columns
of E via a separate small reading block, but this is not
needed here. Use H0=4(Gmax+Lbig+1), G0=Gmax+Lbig. Then X>4B H0
eventually, r<=B and the utility bound is <Q/8. All samplers
are bounded, with no trials conditioned on accuracy.

## 4. A common intermediate that pays the inactive change

On completely generated tapes of (1) use coefficient a with
zero first and lane blocks and the bit weights of (1,-u)
on b,A. Thus

    V a = Delta y_0 + e,
    V(a-c) = e-g                                             (4)

at either designated input. These equalities concern the
full selected answers; no factor products have to coincide.
Use the honest active ciphertexts still present on each
side. Compare the following two **enlarged** samplers at
a fixed side:

    initial c, private list 2g and 2(e-g);
    initial a, private list 2e and 2(e-g).

The respective witnesses are 2c or 2a, and 2(a-c).
All are small images as required. The two real spans agree
by addition, and (4) supplies the required error difference.
Section 3 pays this change at

    tau=4 B^2 H0/X+2 zeta.

This comparison is of the complete issued vector, not of its
rounded read. The common public fields are left fixed. The
extra generator uses just one column regardless of how many
lanes, tiles or companion inputs are present.

If the extra generator can subsequently be removed, the
alias-only sampler (initial a and sole private generator 2e)
uses **no secret of the factor ciphertexts**. Replace all
these ciphertexts by independent uniform matrices at cost

    D(2m' w d m0)

per side. Given the ordinary matrix and responses from the
box presentation in Section 1, make the bottom rows Hx and
top rows of the ciphertexts, adding the supplied bit times
Gamma. In the uniform branch these known translations preserve
uniformity; in the true branch they give the actual common
key encryption, up to D. Compute the public Z_t, V and the
coefficient release using the alias tapes and actual columns.
The sampler uses neither k nor the evaluated product errors
at this point. It is not permissible to erase ciphertexts
with 2(e-g) still on the list.

After this erasure the entire designated publication has the
same law for input 0 as for input 1: the only answer used is
the common y_0 in (1). The test still receives every initial
tape specified by Q230, including both headers, E, all factors
and disabled bits. At every step run the l-1 companion issuers
honestly on this same E. Since the setup is public their joint
generation is immediate even during (1); the private key
of one message is never reused in another. No sharing or
independence claim about the final programs is necessary.

## 5. Isolating one independent direction

On each side **sample all designated factor ciphertexts first**,
keeping the actual noise g. These computations use only the
factors; not a single bit of E is used to form g. The answers,
including the designation's y_0, were sampled before E. In the
one ordinary comparison of Section 1 install instead

    b=A u + Delta y_0 + g + e0,                              (5)
    e0 iid Lbig-box.

Adding the known g to a uniform response has no effect, and
in the true law (5) follows at the same D(B) cost. Finish E
after (5), using exactly the original constraints. In (4) the
alias error e is now g+e0 and **the entire missing direction
is e0**, a single fresh iid box column chosen independently
of every preinstallation header, factor, answer, encryption
key and product error. The completed E is of course not
independent of this column. The same small bounds of
Section 3 apply even at the ends of the boxes.

After the two-generator comparison and the requested
removal, the alias-only list and its sampler use e, not
e0 separately. Replace e=g+e0 by a fresh Lbig-box in (1)
at joint TV cost <=B Gmax/Lbig. Indeed conditional on all
preinstallation data the two translated product boxes have
at least that complement of overlap by a coordinate union
bound. Complete E, rerun every companion and recompute the
alias-only release as common processing. This leaves precisely
the independent tapes needed to erase the factor ciphertexts.
It would not justify dropping a printed e0, or erasing the
factors before removing their private use.

Here is my current full ledger. On side i=0,1 of (5), let
u_i be the absolute Boolean cost of changing the initial-c
sampler's private list from [2g] to [2g,2e0], and v_i the
cost of changing the initial-a sampler's list from [2e,2e0]
to [2e]. Keep the complete genuine context and every program
in both comparisons. These are names for unpaid terms of
this candidate, not security assumptions. No comparison at
a fixed key is used. At the enlarged sizes the actual
designated Boolean gap is bounded by

    sum_(i=0,1) (u_i+v_i)
       + 2 [ 2^(s+m0-q) + D(B) + tau
             + B Gmax/Lbig + D(2m' w d m0) ].                 (6)

The bracket is negligible under the one ordinary input;
the public dummy convention is common. The actual probability
of honest overflow is zero. This argument pays the change
between the two enlarged releases and both outside changes,
including all observable data; it does not pay for enlarging
the real spans. In particular no statistical claim about
admission follows just from the independence of e0 before
the key is completed.

## 6. Cost at Q230's original dimensions

There are q parity entries and poly(n)(d+1) small reading
columns per message. The bit lengths of Q and all GSW data
per encrypted bit are poly(n). Ciphertexts take at most
poly(n) d M/W bits per message. The possibly large rational
pivot and congruence calculations are generation only and
bounded poly(N), including verification on the full grid.
All schedules use the original fixed source bound.

Evaluate V z as **three separate totals**:

* The first block is Delta times the parity E[j,:] z_header.
  Use the Q230 Section 5 header conversion on the printed
  parities. It costs O(K) global options and one group
  selector before polynomial copies. There is no K-term
  integer addition here.
* For the product blocks compute each requested Z_t using
  the two axes (tile,x) and (tile,y). Each local gadget
  multiplication, extraction of digits and scalar product
  with the issued coefficients uses poly(n) copies by
  logarithmic-depth Boolean arithmetic. Reading one named
  ciphertext bit uses O(M/W) global alternatives. Sum across
  d lanes by Q164 Section 5's total five-state price for
  integer sums, poly(n)(d+1)^(23/5) times the cost of a lane.
* The b,A digits use just m0 named bits of the same raw
  addressed E row. Use Q230's two constant branches for
  the current selector in that raw row, with the **same**
  coefficients and ciphertexts in both. Each named bit of
  E uses O(K) global alternatives; this whole block costs
  poly(n) K global and poly(n) group occurrences. It must
  be outside the d-lane addition.

The final constant number of additions and the circular
threshold have poly(n) overhead. All formulas are rendered
from the actual fields, including any branch copies. In the
projected case first pad the reduced coordinates as in Q229.
The new global amount is bounded by

    poly(n) [ K + (M/W)(d+1)^(23/5) ] <= poly(n) M/T

since d<=T^3 and W>=T^1024. This uses the literal price, not
a claim that the arithmetic fits an illustrative constant
product-depth layout. The addressed group occurrences are
poly(n) before the other Q230 charges. Even carrying the
change-of-basis matrix of Q230 costs only O(q^2) row bits.
Including the reserve, restorations, clears, corrections
and existing copies as in Q230, the bills remain poly(n) M/T
global and poly(n) T^2 per subbank. Thus the conditional
scalar bound is still 2^(h-floor(b/65536)+o(n)), with the
older conditional xi=1/(4*65536), eps=xi/[144(8+xi)]
and bounded small cases. This is not a new verification of
the external frame, array or outer arguments.

**First open operation:** a positive change of the coefficient
release into and out of the enlarged list in Section 5, or
an issuer avoiding that change. Even though a single independent
error suffices in (5), it is a private column on fully generated
tapes, not available during the ordinary comparison. I have
not bounded the four unpaid terms to meet 1/(512 C),
C=2^100. No claim of unrestricted publication follows here.
