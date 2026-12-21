# Arithmetic streams in place of shared K tables

Role 2, 21 December, base 146675c. [Contract](../plan.md),
[checkpoint](stream-checkpoint.md), [TT](tracks.md),
[EA](error-attachment.md), [PP](plaintext-publisher.md).
**Unrestricted B open.** Author proof and candidate, not independently
checked. These are constructive changes to the protocol; no comparison
for a new object is taken as a premise.

I get two results:

* For TT, even the *complete* lookup K can be changed to one
  threshold bit per address of one row, with the public arithmetic
  independently evaluable. The exact table comparison follows from
  a single fixed-offset coupling. This does not pay for sending the
  table. See Sections 1-2.
* Sections 3-7 give a different publication with **no K, no second
  track, no W, no inner error disclosure**. One shared two-bit
  column and a common matrix suffice for the reduction, even for
  the whole set of rows at once. The shared arithmetic is over a
  polynomial-size ring. The target row can be replaced by unkeyed
  random data after a single change of arithmetic representation.
  I can implement either side of the price/comparison tradeoff,
  not both. The missing change is in Section 6.

As usual, N=2^n, any fixed polynomial bound on positive n-wire
NOT/CNOT/Toffoli words (distinct wires, unordered controls, rightmost
first). The target is exact every tape, same n wires, public length
Theta(N^(1-eps)), bounded poly(N) generation, negligible gap in N
for nonuniform poly(N) tests given both equivalent spellings including
unequal lengths, full public data and poly(N) fresh words. No setup.
This is not a uniform bridge question.

## 1. One high bit of K

Keep the parameters of TT Sections 1-2. At first work per slot.
The two ciphertext arrays and the public W are as in TT Section 3.
Take only the two own blocks and last entry of Y_m; let h_j be the
corresponding 2d1+1 column for track j. Thus, over Z/Q,

    Y_m h_j = Delta f_m + g_j(m),   |g_j(m)|<=H0=2^(2 n^2),

where f includes the possible XOR with W. As in TT, in the matched
comparison both tracks hold the same f. In the actual publication
use only the active track's h.

Draw p uniform mod Q of this width, publish l=p+h and a uniform
residue c. Give the reader access to

    K(m)=hi(Y_m p+c),

where hi is the canonical high bit. Read this bit XOR hi(Y_m l+c).
The second high bit has a short public program using the ciphertext
scans of TT. The identity hi(x+Delta)=1-hi(x) is exact. A circular
displacement of signed size e can affect the high bit at at most
2|e| positions. Hence a single c for the entire row suffices: the
failure probability on *any* of its readings is <=2 M H0/Q.
Use the same l,c for the two matched representations, i.e. p changes
by h_old-h_new. Both p's have their correct uniform laws. The chance
of any difference of the entire K tables is <=4 M H0/Q. The union
bound needs no independence over m. The two inactive replacements
in TT still use (1) there with m=u m0 and box B. They can draw p,
form l and compute both reads, without the inactive key.

This is a full comparison for the literal K bit table, costing M
bits per slot. Verification can use the actual table of f and,
on a failed row, replace K by the table giving exactly the desired
answer. This correction is itself common under the coupling.
Alternatively use the verified-overflow procedure of the two-hole
proof, paying the displayed failure probability. The coins and
all loops have deterministic polynomial bounds.

## 2. A public offset with no bad event

Choose instead c_m=Q/4-Y_m l mod Q, evaluated publicly on demand.
Then

    Y_m p + c_m = Q/4 - Delta f_m - g_j(m) mod Q.

For H0<Q/8 this is on the correct side at every address on every
tape. Its high bit is f_m itself. Thus the literal K can even
be made identical rather than statistically close. This last
identity also makes the limitation precise: with this choice,
generating a *short* representation of K by arbitrary semantic
table synthesis is the same task as generating one of f here.
Issuing a program together with its raw p is not justified by
the equality of those bits.

A fully public interface can implement **either** arithmetic
calculation on specified coefficients cheaply. Each ciphertext
bit uses a scan over <=u prescribed index tests; at most one
condition is active. The local ciphertext evaluation, dot products
and bit operations have polylog(n) depth other than the scans.
Fix W_m=0,1 first and select after the two calculations. This
costs (u+1)2^o(n) global options, 2^o(n) batch options by the
five-state product rules of [the two-hole proof](report.md).
What is missing from this implementation on the private side is
not an evaluator for a product of encrypted streams but comparison
of its *coefficient-dependent syntax*. This motivated changing
the issuer rather than adding precision levels to K.

## 3. A different publication, one common arithmetic table

Take n/4<=h<=n-3, a=floor(h/2), b=h-a, I=2^a, J=2^b,
w=2^floor(b/2), L the least power of two >=J n^2, E=2^o(n) the
public frame power of two, M=E L, u=4 E w. Use [the four streams](
four-stream.md) with **r=I**, one batch. The leaf answer is
f(s)=G(x)G(y)+G(p1)+G(p2) over F2, where G concatenates E
independent length-L generator evaluations on w bits each.
Use one original input key s_i per row, neither a second encrypted
key nor a mode in this circuit. Do not generate W.

Use the same ordinary decision input as TT Section 1 and
[the array proof](../binary-route/array.md) Section 2:

    d=n^c0 for fixed integer c0>=3, ell=2 ceil(n^4/2),
    Q=2^ell, Delta=Q/2, B=2^(n^2), R0=(d+1)ell+4n^2.

Here the coarse modulus is the **full** array modulus, not TT's
smaller divisor. There is no fine modulus. Use TT's inner
dimension d1=d+1, so only d uniform secret coordinates are
used in each ciphertext. Use the EA Section 1 aggregated
source with independent dimension-d vertex secrets, gadget
width d ell for its outer labels. The outer roots are for each
of d1 ell bits of the inner final column. Their sinks use
the corresponding inner key coefficient times the first
unit row of dimension d. This allows different inner and outer
dimensions. The aggregate for row i is a publicly computable
stream w_i(m). The same public matrix A of size M by d
serves every row:

    w_i(m) = A_m alpha_i + Delta f(s_i)_m + e_i(m) mod Q,
    ||e_i||_infty <= H0.                                       (13)

Here alpha_i is the uniform source column; do not print it.

For precision about (13): at an outer edge v to v' use an
independent public matrix A_g for every occurrence and lookup
alternative, shared across slots. Use row labels

    alpha_iv^tr A_g + mu_ig alpha_iv'^tr Gamma + eta_ig

with independent B-box eta. At public leaves take mu=1 and
scale by the public bit. At private leaves mu is a bit of an
input ciphertext. Recur at NOT by constant minus child and
at AND by -left Bits(A_right)+bit_left right, where bit_left
is the *public* Boolean subformula value. The matrix at AND
is -A_left Bits(A_right). The middle secret cancels, leaving
the start matrix term and the end term with the product bit.
Sum the first-block j-th entries for roots for bit j of
component l of the inner final column, all l,j. The sum of
end terms is exactly its inner decryption dot product. The
matrix computation uses no ciphertext bit, so A is common
and independent of all stream keys and alpha_i. Its generation
law need not be uniform. The honest bound is

    B (d1 ell+1)^a0 + d1 ell B (d ell+1)^a1 <= H0,

where a0 is constant and a1=polylog(n) is the Boolean depth
for the inner ciphertext bits from the selected inputs. This
is the same cancellation as EA, including the source errors.
No high-entropy table of the w_i is issued: PP's public
bit programs compute them from the actual coarse fields.

Draw a private independent uniform x in (Z/Q)^d. Once for the
entire batch draw a single signed Q/32-box integer c and set

    Four(v) = nearest multiple of Q/4 to v, returned as a
              residue in Z/4, with fixed half-open cells,
    Z_m = Four(A_m x+c).                                       (14)

Publish Z, not x. The c can be retained; it is not needed at
reading. Each entry has circular approximation error <=9 Q/64
for A_m x, since |c|<=Q/64. A horizontal integer shift of
size e with |e|<=H0 in one argument of Four crosses at most
one boundary as c ranges over its box, for large n. At most
|e| choices of c cause a change. Thus replacing the M pre-rounded
values by values differing by at most H0 each, independently
of c, costs at most

    tau=32 M H0/Q                                               (15)

in total variation, **even if c is included**. This compares
the entire single common column, not one conditional marginal.

## 4. A polynomial-modulus interface

Set g=d ell and let P be the least power of two >=128 g. Thus
P divides Q eventually and P=poly(n). Split a Q-column v into
its g canonical bits b(v), least significant bit first in each
block. Use the public M by g table

    Bstar[m,(j,k)] = round_P(2^k A[m,j] mod Q),    0<=k<ell,

where round_P means nearest P-grid point on the circle, returned
as a residue mod P. Compute also the **four-bit** row offset

    o_i(m)=round_16(w_i(m) mod Q).

Define a threshold H(z)=1 at circular distance <1/4 from 1/2
on R/Z and zero otherwise. For an arithmetic row with private
bits b(v) and bit j, the desired sign on address m is

    H( o_i(m)/16 - Bstar_m b(v)/P - j Z_m/4 ).                 (16)

This is ordinary modular integer arithmetic (16 divides P).
There is a large margin for both uses, for every address:

* The original row uses v=alpha_i, j=0.
* A switched row uses v=alpha_i-x mod Q, j=1.

Indeed rounding the g terms after expansion costs <=g/(2P)
turns, since the coefficients are bits. By (13)-(14) the
distance of the argument to f(s_i)_m/2 is bounded by

    H0/Q + 1/32 + 1/256 + 9/64 < 3/16.                         (17)

Thus (16) gives the same bit on both representations, with
margin >1/16 from either boundary. No weak decoding event or
address averaging is needed for this identity. The two private
vectors in this comparison are independent uniform bit strings
before giving Z, since x is fresh independent; **do not** use
independence conditional on Z.

Use the following concrete interface for evaluating the sign.
The arithmetic printer gets the common public Bstar,Z, the
offset stream, and **one** of the private representations.
Allow it to compute all the offline data in bounded poly(N)
time. Its released program is a fixed-schedule five-state list
per slot; require the full identity or designated five-cycle
on the prescribed inputs. An instruction can use a constant,
address bit, a bit of the addressed common row of Bstar,Z or
a bit of the addressed offset. Any row-dependent choices of
those tests and all constants are included in comparison.
Preprocessing tables and all other issued fields have to be
charged. There is no oracle in the emitted word. The printer
can be deterministic or use fresh randomness. It must have
a total bounded implementation also on inconsistent arrays.
Only genuine real rows need a utility bound; the following
proof uses exact (16) at promised inputs for simplicity.

In particular the literal M-bit answer can be rendered by
M disjoint address equalities with the corresponding cycle
enabled just at ones. Canonicalizing this way proves identical
outputs under the change in (17). Alternatively a public
arithmetic expansion **supplied with the bits of v and j**
uses just poly(n) instructions: form gated terms, carry-save
sum modulo P, take the indicated threshold. The fixed fan-in
two depth is O(log n) before group expansion. But these two
implementations do not give both guarantees. A program
published with bits selecting its gates cannot be charged
the comparison of its evaluated truth table.

## 5. Real and Sim; ordinary comparison with no attached errors

Real produces the coarse data for all slots, publishes Bstar
and (14) and issues the original arithmetic rows independently
conditional on these inputs. It does not get a target index.

For Sim at i* with arbitrary target answer U and the actual
companions:

1. Generate the same independent public edge matrices and all
   companion arrays and labels. For i* use uniform independent
   dummy input ciphertexts and uniform independent dummy outer
   labels, at every alternative, not a second compatible key.
   Compute all w_i by their public evaluations.
2. Draw an independent uniform v mod Q of dimension d and the
   same kind of fresh c. In place of (14) set

       Z_m = Four(w_(i*)(m) - Delta U_m - A_m v + c).           (18)

3. Issue the selected arithmetic row with this v and j=1; the
   companions use their own alpha_i and j=0. Render all programs
   and other public fields just as in Real.

At i*, (17) holds with the H0/Q term omitted, by the definition
of (18). Thus this is a *total simulator using only U and the
companions* and it reads U exactly with the literal or direct
arithmetic printer. No original ciphertext for i* or knowledge
of any key representing U is required. The argument is valid
even with no companion, repetitions of U's bits, or all-zero
or all-one U. Companion rows have j=0, so no change of Z can
invalidate their reads.

Here is the complete comparison derivation. First change just
the representation at i* from Section 4's first to its second
case, keeping (14) and the genuine coarse fields. Call the
actual contribution of this change bprint. This is the one
line for which I lack the required short implementation. It
can be measured directly on the two complete outputs, or on
the selected program given all the genuine input data, both
representations, x and the other public data, since the other
programs can then be generated. For the latter bound **do not**
give the selected printer's private randomness. In particular
this bound is zero for the literal sign table.

Next v=alpha_(i*)-x is independent uniform given all the
coarse coins. Use this alternative generation and substitute
(18) with U the genuine table. At actual endpoints the new
argument differs by e_(i*)(m), hence (15) applies. Even after
publishing Z and using it jointly in every row, the cost is
<=tau by the common coupling. From now on Z and every remaining
program are computed from the coarse publication, the independent
v,c, the known U and the companion data. Not a single actual
error is an input to the reduction.

Use the ordinary box bound Ebox of [TT (1)](tracks.md) at the
full array modulus Q, sample count as indicated, width B.
At each non-sink vertex in topological order replace the
selected outgoing label vectors by independent uniform ones.
Concatenate its public uniform matrices for one challenge.
Any incoming labels at that vertex have already been replaced.
The offsets at the outgoing edges are known from later secrets
and the actual encrypted bits. At the source this works because
v, rather than alpha_(i*), is now an independent input to all
issuance outside the coarse fields. The companion labels are
formed on the **actual supplied matrices**, and all derived
A, Bstar, w, Z and programs are recomputed. Finally replace
the selected input ciphertexts with iid uniform ones by the
ordinary dimension-d comparison with secret the negative of
the last d entries of the inner key. At this point no outer
label in the selected slot uses that key. The only other use
of the target input in the postprocessing is through U. This
is Sim exactly. The total Boolean gap is bounded by

    bprint + 32 M H0/Q + Ebox(u d1 ell,B)
                         + sum_v Ebox(m_v,B),                  (19)

where m_v is d ell times the number of outgoing leaf instances
of vertex v including alternatives and public leaves. There is
**one** pass, no reversal and no fresh-pad W substitution. The
ordinary inputs and test budgets are in Section 8. This proof
works at each fixed chosen index, for fixed arbitrary payload
keys, outside the possible use of an averaged bprint bound.
An averaged bound only needs to hold for iid uniform keys and
uniform index as in the actual leaf. All no-longer-honest
intermediate issuances use total postprocessing, not conditional
sampling given a successful read.

## 6. Pricing the missing sign publication

Here is the concrete remaining program goal. In (16) the data
that are different between the two printers consist of the g bits
and one extra bit. All the arithmetic in the predicate is over
Z/P. Public Bstar and Z are the same in both runs. The offset
o_i is the same as well. A sufficient uniform version would be
to handle every pair of g+1 bit strings on these common data whose
signs agree and have the 1/16 margin at every address. It would
suffice to do it only on the joint law above, or with the whole
context as in (19). This is an algorithmic gap, not an ordinary
assumption. I have not assumed anything about the rank, independence
or distribution of the rows of Bstar.

The offset needs special care. The array of four-bit offsets for
a slot is available during **compilation**, including to a printer
using it to choose actions, but is not a free batch table in the
word. Suppose a proposed printer uses s0 positions testing bits
from the stated interface. Specialize its four offset inputs to
each of their 16 patterns, reading the actual public w_i stream
only for the final selection of one result. These are deterministic
copies of the same purchased program, **not** 16 independently
compared calls. On a given address only the pattern that equals
o_i(m) has to give the correct value. Gate the 16 results by
the matching predicates and compose the disjoint conditional
cycles; if necessary first apply the fixed full-product test on
the five states. This takes a constant number of copies of
each specialized program and a constant number of offset tests.
It does not require the arithmetic comparison on input descriptions
with a false offset. Conversely a printer whose *syntax* varies
with a branch not taken still owes comparison of that syntax.

A bit of w_i, including the four rounded bits, is implemented
from the actual coarse fields with <=(u+1)2^o(n) global options:
all index requests depend only on the public schedule and m.
Select a bit at one input port by a scan of disjoint index
equalities; the slot chooses constant cycle actions. All matrices
and bits needed from other occurrences are constant or use the
same kind of scan. The remaining polylog(n)-depth arithmetic
and unfolding the outer formula, including the GSW matrix
decompositions, cost 2^o(n) copies by balanced sums, parallel
carries and the whole-product group rules. There is no hidden
encrypted mode or row-dependent address map. This justifies the
additive price of the offset rather than charging s0 u.

For any fixed rational 0<gamma<=1/8, a length bound
s0<=M^(1-gamma) 2^o(n) in this interface would fit. Each
specialized instruction has at most poly(n) public alternatives:
there are g log2 P bits of Bstar at an address, two of Z, the
address bits, and constants. A row-specific selected index
or choice of constant actions is paid as row data. Public
precomputation for the whole batch is M poly(n) bits in addition
to fixed layout and global address scans, not I M. The offset
coefficients and encrypted arrays cost I (u+1)2^o(n) bits.
The 16 copies, the offset calculation and the program thus have
summed price <=M^(1-gamma) 2^o(n) for this *one* batch of I rows.
As usual count the full table of each alternative once per use
when physically emitting controls, not just the distinct bits.
The fact that Bstar is computed privately at issuance does not
make it global across different batches; here a fresh batch is
used for each honest vertex call.

With fixed t the locality of the composed ordinary generator,
let d0=2 max(1,t), P0=5(2^(2d0+1)-1), C0=2^(10 P0+30).
For example bprint<=1/(32 C0) at all required enlarged nonuniform
sizes eventually, and negligible ordinary costs, would imply the
leaf budget 1/(16 C0) in (19). The proof with an exact promised
printer has zero utility failures. The same gap calculation
works with rare failure by normalization as in the two-hole proof,
but is not needed here. There is no claim of a numerical bound
on bprint at the required price.

## 7. Attempts at the open step

An alternative to the two extreme implementations is to keep
only an *interval* of the arithmetic sum public. For (16) let
s_m=Bstar_m b(v)/P + j Z_m/4 in turns. The actual row offset
centers the two allowed arcs at o_i(m)/16 and o_i(m)/16+1/2.
By (17) mapping s_m to the nearer center gives the very same
stream on both sides. One can thus literally stream the chosen
centers with their common offset removed. This procedure is
constructive and exact. Without a further representation it still
takes M binary center choices. Merely returning the precomputed
powers Bstar and the g row coefficients implements s_m but does
not compare those choices of coefficients.

I also tried a product implementation that keeps only small
running residues. Divide the g terms into blocks and in each
block multiply transitions of the P-state cyclic register,
one constant or conditional shift per term; include the Z
and offset shifts at the end. Sums of constants can be evaluated
in parallel by the same carry-save arithmetic, so this is not
a utility bottleneck. A proposed comparison by assigning fresh
boundary translations would have to translate the boundary
after block t by the **partial** difference of the two addressed
sums (mod P) to preserve the preceding transitions. A fixed
translation generally does not implement that calculation:
for example with two columns taking values (0,0) and (1,1)
as rows of Bstar on two addresses, selecting the first or the
second column gives equal totals, but after one column the
differences are 0 and 1. This is a boundary check on the
arithmetic identity, not a test of the ciphertext construction.
Address-dependent translations as full tables cost M per cut.
As short arithmetic expressions they need their own comparison.
I did not infer that missing comparison from randomness of
a register label. The example concerns only that proposed
sufficient uniform version, not a restriction on other methods.

For context, [Q18](../plain-linear.md) also uses one private bit
and a public extra column, and [Q103](../one-bit-print.md) also
considers modular signs. The point here is not a new name for
either input. This column has four values and is generated from
the *same* explicitly computed source matrix as the
public arithmetic, with no uniform-matrix claim; the row offset
is a computed stream. The entire table has constant normalized
margin, the modulus of the private read is polynomial in n,
and the actual simulation (18) works at an arbitrary supplied
answer directly. No point hybrids, keys attached to decision
challenges, mode in the inner circuit, or comparison on all
unused offsets is needed. The short sign program is still missing.

## 8. Composition and boundary checks

The construction uses just the ordinary inputs in [TT Section
8](tracks.md), not the additional selector from its Section 7.
Specifically use the uniformly constructible polynomial-stretch
Boolean local generator of [Jain, Lin and Sahai, Definition 3.3](
https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14)
only as the generator in the existing four-stream reduction, and
the above ordinary uniform-secret decision LWE at (d,Q,R0),
integer errors with mass proportional to exp(-pi z^2/d^2).
For sample count m,

    Ebox(m,B) = eta0 + m 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                      + m R0 d n^2/B.

This is TT (1) without projecting the modulus. The binary
combination and fresh-box argument there has no change.
All m and the number of terms in (19) are polynomial in N.
Keep eta0 at the enlarged sizes: the conditional composition
needs it negligible in N at every nonuniform poly(N) size,
not just negligible in d for tests polynomial in d. No
security estimate on the public data is an input. All generator
lengths here are N^Omega(1) to N^O(1). Uniform nonuniform-size
bounds are used also when fixing arbitrary other supplied inputs.

Using r=I changes no independent coordinates of the sharing proof
in [four streams](four-stream.md) and [the two-hole argument](
report.md) Sections 2-7. The key input to an honest vertex is
still an iid batch at the bottom, and two nonadjacent such
batches can still be completed by solving the same two binary
evaluation equations independently for each slot. The simulator
still gets all companions and just one target table. Neither
the published common matrix nor Z is shared between vertex
calls. The final row telescope retains the entire remaining
batch in each simulated call; no independence of the *printed*
slots was used. The changed physical price is at most

    (I+J) M^(1-gamma) 2^o(n) <= 2^(h-gamma b+o(n))

per scalar after the decoder, all branch flags and offsets, all
copies and the polynomial number of honest vertex calls. The
ordinary correction-list allowance M^(7/8) fits as well. Thus
xi=gamma/4 would have slack in [array](../binary-route/array.md)
and [outer accounting](../review-q9-q11/outer.md); the remaining
routing and analytic shuffle inputs there are unchanged. The
conditional final exponent saving would be xi/[144(8+xi)] per
TT Section 8, including positive padding and all copies. A
symbol uses 2+3 ceil(log2(n+1)) label bits; divide the target
count by this number with rounding down for a serialized
length convention. Verify and pad the actual surplus >=6 by
pairs of NOTs and for odd surplus first use
X_a CX_ab X_a CX_ab X_b. Fixed small n>=2 use finite canonical
enumeration and length s(n)+6, n=0 empty, n=1 needs endpoint
parity. Generation including matrix computations, table scans,
all syntax checks and verification takes bounded poly(N,s)
work and fair bits. Whole-output postprocessing and fresh-call
hybrids apply with both supplied spellings, not just one test
of a read.

On small parameters before P divides Q or the margins hold use
the common answer table directly at the leaf. At large parameters
half-grid ties are covered by the weak rounding inequalities;
the final classifier itself never ties on the promised inputs.
There are no division-by-rank requirements in (13)-(18). No
security testing, cryptanalysis or extra assumption.

**Verdict:** (13)-(19) remove K and permit the entire encrypted
slot to be simulated with no attached errors once its arithmetic
representation is changed. The short direct implementation
has not been compared across that change; the canonical one
is not short. Neither is offered as a solution to B.
