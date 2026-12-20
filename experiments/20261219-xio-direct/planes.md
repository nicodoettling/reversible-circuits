# Q13. Large exception sets on unprinted planes

19 December 2026. **Author proof, restricted.** This strengthens the
[binary line result](binary-route/report.md) in a different way than
the [threshold cover](binary-route/cover.md). It allows exponentially
many arbitrary flags per column on one plane. Neither the plane nor
the choice of line directions for a target row is part of the output.
Equivalent representations can use different planes. No claim is made
that the restriction holds on the general draws of Q9.

## 1. Statement

Use [Q9](common-affine.md)'s original dimensions, fixed d>=7,
m=floor(b/(512(d+1))), k=2^(8m), r=O_d(k^d), and common public H
of size r by M. This includes the expanded height of Q12. Denote the
desired binary table by B_ij=u_i H_j+E_ij, with given coefficient
rows and exception bits. All binary calculations use XOR. Keep D=64,
R=127. Set t=floor(m/8), Q=2^t, and take the large-n branch with
Q>=R and 3t<=a. Divide rows into cubes by their high a-3t bits;
within a cube identify the low bits with (x,y,z) in the field of Q
elements cubed. Use Q classes of columns by their first t bits.

Here is a sufficient condition for a short publication with identical
laws at every pair of equal tables for fixed H and layout:

* For each cube and each class there is some w in the field such
  that in **every** column of that class at most D-1 flags in that
  cube are outside the plane x=w. Inside this plane all Q^2 bits
  in each column can be arbitrary.

Different cubes, classes and endpoints of a comparison may use
different w. No plane is required as an input. An example with
Q^2 flags in **every** column can cycle through the Q planes, so
each row has M/Q flags. For an example also meeting Q9's smaller
list cap, restrict those columns to at most floor(M 2^(-m)) per
class. The restriction here does not require the list cap.

The output is a fixed-length list on the a+c address bits with the
entire five-state product prescribed in Q9, evaluated rightmost first.
With bounded poly(N) generation its length is at most
2^((1-xi)(a+c)) eventually for xi=1/(32768(d+1)). The comparison
is exact, even given the two spellings, and for any number of fresh
calls. This is a result at the binary intermediate task only.

## 2. Two kinds of lines

Select R public distinct field elements v. For each v use both
directions

    parallel:     (0,1,v),          transverse:  (1,v,0).

All lines here are affine field lines. Public line identifiers within a
cube are (x,z+vy) for the first family and (y+vx,z) for the second.
Each kind of direction uses Q^2 identifiers and each line has Q
points. Distinct lines through a fixed row meet only there. Field
construction and the bit-linear address maps use the arguments in
the binary report. In each direction store the XOR C of **true**
entries B on each line per column, regardless of w. Let C_iv(j)
abbreviate the incident line bit for the chosen family and a_iv the
sum of the u vectors on this line. Both are well defined for both
families.

For a fixed cube and class, to prove existence of a short expansion
choose a witnessing plane w. For rows with x=w take the transverse
family. For all other rows take the parallel family. In either case
all the incident lines exclude the plane apart from the target
itself if it is in the plane. At most D-1 other marked points outside
the plane in the whole cube can then affect at most D-1 of the R
tests. Hence on every column of this class,

    B_ij = u_i H_j + Maj_v ( C_iv(j) + a_iv H_j ).                  (13.1)

Indeed at least D of these bits equal E_ij. The same proof allows
any pattern for which, for each row and class, one family has at
most D-1 wrong parities in every column. No random layout or
independence of flags is used.

## 3. Hiding the choice and charging the cost

As in the line proof, Maj on 2D-1 bits is the elementary symmetric
polynomial of degree D over F2. Use a single public feature map per
row, with all products of degree <=D in H and the **2R** incident
line bits. Multiply each by the class indicator, including separate
copies for the Q classes. Products over the empty set are one. This
map depends on H and B, not the plane, chosen family or exception
sets. A witnessing coefficient vector follows by summing (13.1)
over the classes after masking each by its indicator. The plane can
be chosen by scanning the Q candidates against the supplied flags.

Publish a uniform vector from the affine space mapping to B_i, not
that particular witness. Adding a fresh uniform element of the
homogeneous kernel to the given expansion does precisely this.
The kernel and basis coordinates are computed on the public feature
map. Thus equal B at fixed H gives equal C and identical uniform
output spaces independently per row; the claims for whole lists
and joint calls follow by fixed public postprocessing. Even the
choice of one family per row per class need not be disclosed.
Equivalently use Q12's public map with prescribed row images, an
arbitrary fixed dummy on inconsistency, and no erasures.

The coefficient count per row is O_d(Q (r+1)^64). For each subset S
of at most D of the 2R line names, compute the XOR over classes and
H monomials of the corresponding published coefficient bit times the
column bit (class indicator times H monomial). Multiply that answer
by the product of the incident line bits indexed by S **once**, then
XOR over S. The number of S is constant, independent of n. The
large lookup of arity a-t+c does not incur Q copies. The line
addresses use linear maps of the row and its column address; the
monomial values can be precomputed per column. Using the full
product conversions of the line report Section 4 the length is at most

    poly_d(n) ((I+M) Q (r+1)^64 + IM/Q).

The log of the extra width in the first term is at most
(512d+1/8)m+O_d(1), versus b>=512(d+1)m. The second saves t bits
in the exponent before polynomial factors. Since a+c=2b+o(n) and
t>=b/(4096(d+1))-2, the stated xi leaves slack on both terms.
All compiler matrices, masks, basis generation, randomness, loops
and emitted words cost poly(N). The finite prefix uses a canonical
truth table and a separate public length. No erasure or exposure
of an actual matrix B as a whole is required.

## 4. Limits and application to the square switch

The allowance is for a **common plane within a class**. A different
choice on every column would generally cost M classes. A line
through an off-plane row in the transverse family meets the plane
in one point; allowing an independent error at each such point
can spoil every transverse vote. This is why the two families and
hidden choices matter. For D=2 one additional outside point can
spoil at most one vote; two points on distinct selected lines
can spoil two. The law comparison is not inferred just from the
number of positions involved.

In Q12 take cube size Q^3<=2^m and J=I/Q^3, using one W_l,V_l
per relative row. In the definition of honest failure replace
the total count in (12.1) by the outside-plane count and retain
the cap. Totalize capped rules, charging any honest cap failure
without disclosing private flags in the proof. For example one can
ignore a designated plane per class when collecting erasures,
counting only outside flags, and erase a column when the outside
count reaches 64. By the same proof the unprinted choices in
(13.1) work outside the erased set. On capped data even erasing
the union of all outside lists costs at most

    Q^3 s <= 3 M 2^(-5m/8) <= ceil(M 2^(-m/2))

eventually. Add poly(n) I ceil(M 2^(-m/2)) to the length, still
within the stated saving. A fixed designated plane per class
therefore allows **all** its Q^2 rows' flags in that class to
change without changing this erasure set, provided all outside
flags there remain fixed. This latter observation does not require
the compared planes to be hidden; in contrast, the no-erasure
theorem permits the witnesses to be entirely different.

The first open step remains to obtain a cover law with the full
comparison (12.3) on unrestricted draws, or another issuer. Simple
changes of the plane to fit a particular comparison cannot be
silently made in the real erasure rule. Nothing here assumes
indistinguishability, verifies primitive security, or proves the
general reversible result.
