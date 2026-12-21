# Q216. A public low correction and a bounded carry product

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q164 Sections 2-5](rank-shift.md), [Q165](one-relation.md),
[review of its parameters](constructive-resume/live-factors.md).
**Constructive partial publisher.** No new assumption. The
ordinary changes and reading are retained. For the middle change
the only missing term is now a sum of products of polynomial-size
integer carries (absolute value polynomial in n). It admits an
exact evaluation on the two-honest proof tapes from logarithmic
precision in each public entry. No claim that this product can
be published or absorbed without those tapes.

The goal remains comparison B on positive n-wire NOT/CNOT/Toffoli
words, distinct wires per gate, rightmost gate first, N=2^n,
arbitrary fixed polynomial input bound, bounded poly(N) generation,
all-tape exactness on n wires and fixed Theta(N^(1-epsilon))
length. Compare whole words given both equivalent inputs even at
unequal lengths, at nonuniform poly(N) sizes for poly(N) fresh
calls with negligible-in-N gap. The constant error budget here is
only for the last group of the signed comparison in Q164.

## 1. Public columns and a private certificate

Keep Q165's one-omission construction and the Q164 ordinary
input, q=2^ell, p=2^((ell-1)/2), B0=2^(n^2), H1=2^(3n^2),
d0=n^c for the prior fixed integer c. Put

    a=n^2+4n+128,      D0=2^a,      b=d0 a,
    L=2^ceil(log2(16(b+1))).

D0 divides p for all sufficiently large n. This D0 is not the
port matrix D. Work with the T+1 tracks and d1 lanes of Q165.
For one active left panel, including all tiles and lanes, write
the published entries and their tape relation as

    P = G s + p A + e   mod q,   |e|<=B0.

The right side has Q,J,t,B,f. These are Q164's inner arrays,
not the output word. The **public** matrix X has b columns:
for each secret coordinate j and 0<=k<a take the nonnegative
residue of 2^k G[:,j] modulo D0. Put P0=P mod D0 using the
same convention. The issuer can always do this, including when
the response is inactive and uniform. For the proof only write
sigma for the binary digits of s mod D0. As integers define

    U=P0-X sigma,         C=(e-U)/D0.

Every entry of C is an integer because of the congruence and
D0|p. We have |U|<=(b+1)D0 and |C|<=b+2. The corresponding
right quantities are V and F, with f=V+D0 F. Shapes are W by
d1 and d1 by W per tile. The same coefficient bits serve every
entry of each panel, although we do not need to use that saving.

**Exact short calculation of the carries on the joint tapes.**
For any public residue z write h(z)=floor(L z/D0). Then entrywise

    C = nearest_integer( (h(X) sigma - h(P0))/L ).              (216.1)

Indeed the argument differs from C by at most
(b+1)/L+B0/D0 < 1/4. There are no ties, no independence
conditions and no typical-tape exception. It uses just
log2 L=O(log n) high bits of each *low* residue. The same
holds for F. Only the proof with both tapes uses sigma or
the right digits. In particular it would be incorrect to
compute this private certificate in an inactive change.

## 2. A literal compact addition to the Q165 publisher

Modify R in Q164 by giving each tile the left columns of
P0 and of all the reshaped X columns in every track, and the
corresponding right rows of Q mod D0 and its expanded matrix.
As in Q164 each left direction has one coefficient per
column on its tile and each right direction one per row.
Denote this public map by R0. At most (T+1)d1(b+1)
directions per axis are used, below T^8/2 eventually. All
entries are <D0, row norm <=2(T+1)d1(b+1)D0=2^o(ell), and
D0<H1. Use the actual augmented R in the kernel preprocessing
and in every field and read of (164.4).

For each track j the following is an **integer** identity
for the whole product on every tile:

    e_j f_j = U_j f_j + D0 C_j V_j + D0^2 C_j F_j.             (216.2)

The first two terms over all j are exactly R0 t0: use
coefficients f_j and minus each left digit times f_j in
the first term; use D0 C_j and minus each right digit times
D0 C_j in the second. They occupy disjoint slots and have
norm <=(b+2)D0<H1. This is a forward certificate from already
sampled proof tapes. It includes all cross terms. No matrix
quotient is being rounded in (216.2).

Consequently for v* as in (165.3) one has

    Y0 v* = R0 t0 + D0^2 Bcarry   mod q,
    Bcarry = sum_(j=0)^T C_j F_j.                              (216.3)

The last array is one common table for all T possible row
designations. Its entries are bounded by (T+1)d1(b+2)^2.
In particular even D0^2 times this bound is <H1 eventually.
The remaining issue is **not the numeric size**. The formula
for Bcarry still uses both sets of private digits.

The public addition does not affect the ordinary changes:
form all these extra columns also on the unused track using
only the supplied matrices and responses. The masks and the
kernel are recomputed by the original forward procedures.
The new low terms have the same box and row-norm estimates
in Q164 Section 3 and the same long sum price in Section 5.
The exact reading bound and the two inactive costs there and
in Q165 are unchanged in order, including for the endpoint
with a supplied arbitrary answer. No extra M-entry table is
printed by this partial procedure.

## 3. What remains sufficient

A particularly simple remaining **construction task** is to
add public left and right directions using at most T^8/2
more per axis and tile. They may use just the coarse public
entries of (216.1), or the full earlier public fields used
to construct R. Let the resulting map be R1, entries <=H1.
It suffices on the two-honest tapes to certify

    R1 t1 = Bcarry    mod (q/D0^2),
    ||t1||_infty <= floor(H1/D0^2).                           (216.4)

This is the smaller modulus, not q. Then (t0,D0^2 t1)
certifies (164.5) for [R0|R1] by (216.3). The status,
error allowance and ordinary terms are exactly Q164 Section 4:
failure of the certificate at most 1/(128*2^100) in the
joint experiment suffices there, with the upper dependencies
and amplification yet to be recertified. One can instead use
the one separate M-entry control of Q165 Section 3 if it can
be generated through both inactive changes. The proof does
not supply such a control.

For example, the part now paid *exactly* by R0 includes the
case C_j F_j=0 for all j, not necessarily e_j f_j=0.
Within legal numerical ranges a one-lane instance has G=J=0,
both secrets zero, positive errors 1, P0=Q mod D0=1.
Both carries vanish and the product is one. With both errors
-1 the residues are D0-1 and both carries are -1. The
remaining term is D0^2, which does not vanish modulo q.
These are checks of scope, not frequency claims or a new
source restriction. The observation only removes the component
specified in (216.2); no bound on (216.4) in the required law
is inferred.

## 4. Only one public bit of each response in the remaining term

In fact (216.1) need not inspect log2 L bits of P0. Write
B(P0)=[P0>=D0/2]. Then the exact same C is

    floor((h(X) sigma)/L + (1-2 B(P0))/4).                    (216.5)

Before adding the last signed quarter, the value is C+P0/D0
up to an additive error of magnitude <1/8: the truncations
contribute at most b/L and the actual error at most B0/D0.
For B=0 the fractional offset before this error, including
the quarter, belongs to [1/4,3/4). For B=1 subtracting the
quarter gives exactly the same interval. Hence the floor
works for every tape, even at P0=0 or P0=D0/2. For negative
numbers the floor is toward minus infinity. The bound also
holds with zeros among the digit columns.

Thus the residual table of (216.3) can be calculated using
just O(log n)-bit public coefficients, **one** bit per
response entry and the private digit strings already present
at the middle step. The broader public data remain available
to the procedure constructing R. In particular (216.5) does
not change which fields of (164.4) are disclosed, or assert
anything about computing a secret from public data.

## 5. Reproduction

On 146675c with direct drafts, Python 3.14.4, no dependencies
or randomness, run from the project root:

    python3 -B experiments/20261219-xio-direct/check_carry_slice.py

[Output](carry-slice-results.json). The check is of forward
integer arithmetic only. With D0=512, L=256, one input term
and signed errors -7,-1,0,1,7, the complete low grid has
1310720 cases, including 7168 at the two boundary residues.
The 2116 pairs of attained (error,carry) classes obey (216.2)
and the reduction to the smaller modulus for three choices
of that modulus. This checks truncation, floor, negative signs
and product arithmetic, not the comparison, coverage by R1,
or any asymptotic parameter claim.
