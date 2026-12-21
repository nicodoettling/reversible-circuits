# Q237 selector obligation: the row change can be absorbed

Role 2 on 146675c with direct drafts.
[Binary checkpoint](one-block-checkpoint.md), [Q237](../one-block-law.md),
[ordinary presentation](tracks.md) Section 1,
[arithmetic count](../discovery-resume/q163-audit.md) Section 3.
**Separate partial calculation for the Short price.**
The following pays the left change of (C) and removes the
input-dependent even carries on the right, but not the
whole right-hand change. No comparison for the latter is
presumed. This is not a solution of either task in Q239.

Use Q237's supplied block J of size H by a, records as rows
of C0 and tables Z. Here H=W, a=k+p<=T^14 eventually.
Use the independent ordinary decision LWE input as stated in
tracks Section 1 at dimension d0=n^c, c>=3 fixed, modulus
Q=2^lambda, lambda=2 ceil(n^4/2), with that note's Ebox(l,B)
charge at the enlarged nonuniform sizes. Set

    Delta=Q/2,     B=2^(n^2),       D0=B^3,     R0=B^2,
    m=(d0+1)lambda,                 l=T^2.

A box of width X is a uniform integer in [-X/2,X/2).
All computations below are modulo Q unless lifted expressly.
Use G for the binary powers matrix with d0 blocks and g
for its single-vector version, in the convention that
Bits(A)G=A. Generate a uniform l by d0 matrix A and an
independent uniform l-column b mod Q. Set V=[Bits(A)|Bits(b)].

Draw independent P uniform m by a mod Q, rho and F independent
D0-box arrays of shapes l by a and m by H. The actual Real
trial is

    L=V P+Delta C0+rho,         K=P J^tr+F.                       (1)

Publish V,L,K in the addressed layout. At row j and cell x
test the residue of (L J^tr-V K)[j,x] for circular distance
< Q/4 from Delta. Every real tape gives the input linear
part: the error lift is <=(a+m)D0<Q/8 eventually. The
discrepancies from the given answer are only the q-fold
input noise of Q237. At t=floor(H/(4T))+1 the honest
overflow probability is <=(3 H q delta/t)^t by the subset
union bound, negligible even after M/W copies. This is only
the honest accuracy calculation.

In the actual Delete trial make

    b=A s+eta+Delta unit_i,       t0=(-G s;g),

where s is uniform and eta an independent B-box column.
Thus V t0=Delta unit_i+eta. Use the zeroed C0 in (1),
and add to K the outer product

    t0 (Z_i+2 R),                                           (2)

where R is a fresh row of H independent R0-boxes. No true
target record or noise is used there. At the target, (2)
produces the signal Delta Z_i with the appropriate sign,
since Delta=-Delta. At any row the extra error is at most
B(1+2R0); all margins survive on every tape.

In Real alone one ordinary change with charge Ebox(l,B)
programs b as in Delete; use the provided matrix and response
plus the stated shift, and generate every other field
without the secret or error. On fresh programmed proof
tapes let c be the target's binary record as a column and
E the parity of the target's actual individual noise tapes.
Draw new Delete coins by setting

    P'=P+t0 c^tr,       rho'=rho-eta c^tr,
    R'=R-(Z_i+c^tr J^tr-E)/2.

The last display uses the genuine nonnegative integer dot
products; the numerator is even and the shift magnitude
is <=a+1. The uniform translation is free and the product
box TV charge is <=l a B/D0+H(a+1)/R0, negligible in N.
These changes of variables are only in the proof, not used
on any ordinary response. Now V and L agree exactly, even
at i. The sole difference in K is

    t0 (E+2R).                                               (3)

In particular neither the actual c nor any integer carry
depending on its dot products remains in the multiplier.
This is a full-field equality up to the displayed term,
not an indistinguishability proof. The same t0 is tied
to b. Also E is known in the test. The additional even
row in (3) is not a free translation of F. A full
construction would have to modify or absorb that table
contribution while preserving utility, including the
effect of the odd sites on the read. The calculations
do not assert security of the raw trial or propose any
premise about the distribution in (3).

For physical cost form the two modular sums separately.
The a-term sum of products with the supplied addressed J
uses at most poly(n)(a+1)^(23/5) first-kind operations
by the signed-score arithmetic rule; m and the operand
widths are polynomial in n. The m-term K sum has only
poly(n) group occurrences including all bit expansions.
The final modular comparison uses polynomially many
copies. Since a<=T^14 and W>=T^1024 the Short bill is
within poly(n) H/T and poly(n) T group occurrences.
No such bound follows here at the Long width K of Q237;
the same integer cost exponent there would not suffice.
The binary checkpoint has no such arithmetic multiplier.
The joint publication, not the one-column ordinary step
or the honest error budget, remains open.
