# Q103. One high bit, with a margin on the entire table

20 December 2026. **Author proof of a quantitative transfer,
not the missing printer.** [December B](plan.md),
[forward table](binary-route/forward-table.md), [Q29](shift-bit.md).
For the ordinary-input route it is enough to compare a printer
on binary sums with **one** required bit, all entries safely
inside their bins and the changed row within m least units at
every query. The modulus needs log2 I+O(log n) bits even if the
number J of columns is much larger. No noisy column bank or
latent selector values enter the printing problem.

There are two different transitions. Before the ordinary
selector change, matching the public row sum Z preserves a
whole reference table Z x exactly. After the change, although
x itself is translated by a large amount, both A x and Z x
move by tiny amounts **on the circle**. We can therefore
use a rounded version of Z x in choosing safe boundaries in
generation without giving that table to the eventual program.
The shift uses only information that can still be simulated
in the spelling comparison. No access to hidden values in an
ordinary comparison is required.

## 1. Sufficient elementary problem

Take any fixed 0<theta<=1/2, a=floor(theta h), I=2^a,
J=2^(h-a), n/4<=h<=n-3 and N=2^n. Use Q29 raw parameters
and the ordinary inputs specified there and in Q90. As usual
p=2^ell, ell=2 ceil(n^4/2), Q=p^4, M=p^3, D=p^2,
B=2^(n^2), d=n^C, k=(d+1)4 ell, r=d ell. Put

    m=65536 k log2 Q,     t0=n^2,     b=ceil(log2(128 t0)),
    P=least power of two >= 256 I (m+1) 2^b.

Use eventual inequalities P|Q, 2^b|P. For ordinary residues
write |.|_P for distance to zero on the circle. Consider
public inputs consisting of I binary rows of length m+1,
each with final bit one, and b J columns of m+1 residues
modulo P. Print a single whole-product five-state program
for the high bit of the addressed inner product modulo P.
The address specifies a row, column and bit-index t in
0,...,b-1. Give any unused bit-index codes output zero.

The only inputs that need correctness have every sum at
distance >=4(m+1) from both 0 and P/2. For the comparison
supply both row arrays and all columns. Change just one
row, keeping both complete tables in the margin and with
the old and new sums differing by <=m in circular P-units
at **every** column. In particular every required bit is
identical. An optional extra public m by k bit matrix A can
be retained with the promise that the two m-bit parts of the
changed row have exactly the same integer sum against A.
An issuer that ignores this extra data needs no such input.
The issuer sees one row array, not its alternative. The
printer must use bounded poly(N) generation, a common
literal length, rightmost-first whole products with the
fixed 5-cycle on one, identity on zero, and correct reading
on every tape in the promise. Use total bounded conventions
outside the promise.

**Transfer.** If the whole-program gap on these pairs is at
most 1/4 at every enlarged nonuniform poly(N) size, the scalar
comparison follows under the indicated ordinary inputs, with
length at most

    (I+J+printer length) 2^o(n).                                 (103.1)

The assertion is conditional on a constructed algorithm with
the stated bound, **not** an assumption about a distribution.
For instance a literal bit table solves this problem with gap
zero, but (103.1) then loses the needed exponential saving.
A price 2^((1-xi)h) for any fixed xi>0 would suffice with
slack. Even a price bounded by
(I P^C1 + J P^(1-c1)) 2^o(n) for fixed C1>=0 and 0<c1<=1
would suffice on choosing theta < 1/(C1+1): the two leading
exponents relative to h are (C1+1)theta and 1-c1 theta.
The uniformity of the constants in that price across splits
matters. This is a sufficient price, not an attained one.

## 2. Generating the promised inputs

Take the independent blocks and public selector A of [the
forward table, Section 2](binary-route/forward-table.md):
A is an m by k iid bit matrix, R an I by m bit matrix with
zero first column and all other entries iid fair, Z=R A.
Draw x independent uniform k by J over Z/Q. All formulas to
follow also work with the alternate R having R[a0,1]=1 at
one specified logical row a0, or with a different bit A.

Put L=Q/P. For any residue y modulo Q let

    round(y;u) = floor(((y+u) mod Q)/L),  0<=u<L,

with independent uniform integer u on each application.
Thus L round(y;u) is within L of y on the Q-circle on
**all** tapes. If y changes by signed lift e with |e|<=L,
using the same u changes the result with probability at
most |e|/L, by counting the crossed boundary residues modulo
L, including the wrap at Q. There is no conditioning of
x on the rounding.

For each j do the following:

1. Form reference entries s_i=round((Z x)_ij;u_i) modulo P
   for all i. Choose the **first** offset d_j in 0,...,P-1
   such that for every row

       dist(s_i+d_j, (P/2^b) Z) > 8(m+1).

   Such an offset exists: there are at most
   I 2^b (16(m+1)+1) forbidden residues, fewer than P.
   The reference entries are not separately published.
2. For each t=0,...,b-1 form the m-component column

       y_jt = round(2^t A x_j; u_jt)                              (103.2)

   componentwise with fresh independent rounding. Give the
   printer the columns (y_jt; 2^t d_j mod P), against rows
   (R_i,1). No x, rounding tapes or exact reference values
   are arguments to the printer.

For the proof record retain Z,x,A, the d_j, the columns and
the single printer output. Do not separately retain R. All
steps, even scanning P offsets and checking all b I J bits,
are bounded poly(N) work; only the printer and compact data
below are used in evaluation.

**Margin and meaning.** Write z=(Z x)_ij/L as a real residue
on the P-circle. The shift choice gives distance greater than
8(m+1)-1 of z+d_j from every multiple of P/2^b. After multiplying
by 2^t, the distance from both high-bit boundaries is at
least 2^t (8(m+1)-1), since their preimages are a subset of
that finer grid. By (103.2) the actual sum for this address
is within m of the scaled reference: indeed R_i A x_j is
exactly (Z x)_ij modulo Q. This proves the claimed margin,
and the b addressed bits are precisely the b leading bits
of z+d_j modulo P, most significant first. This argument
does not presume that multiplying an already rounded column
has a small error. Each scale is rounded afresh.

Let y be the integer formed from the returned b bits. Then

    est(i,j) = (Q/2^b)y - L d_j,
    |est(i,j) - (Z x)_ij|_Q <= Q/2^b.                            (103.3)

The top-bit interpretation is also valid when z+d_j wraps.
In an unmarked row change with R_a0 A=R'_a0 A use the same
rounding tapes and x. Every s_i, offset and column is then
identical. In the changed sum the signed difference of the
coefficient rows has entries in {-1,0,1} and annihilates A.
Only the componentwise rounding errors survive; this gives
<=m P-units, **without** a union bound over J or a loss
depending on 2^t. Thus the exact promised comparison applies.

## 3. Complete scalar output

Use t0 independent blocks and the raw transcript of [Q29](
shift-bit.md) with the binary reindexing of Q100 (100.7):
T_raw = X Araw + (p/2) f + error mod p,
|error|<=B^2, X binary of width r. The raw construction
uses one fixed row part and a queried column part of the h
address. Nothing in its tree, depth, error or comparison
argument needs equal part lengths: fix the first a inputs
and leave the others public in the formulas. The primary
parameters and all table sizes are still bounded by poly(N)
for this split. In particular the unencoded comparison
(29.3), not its later threshold task, is what is invoked.

With independent uniform k by r matrices S_l modulo Q and
fresh I by r D-boxes D0 use

    R0=M X + D0 - sum_l Z_l S_l,
    C_l=S_l Araw - x_l.

Read [Q/4,3Q/4) on the standard residue at the address of

    M T_raw - R0 Araw - sum_l (Z_l C_l + est_l).                  (103.4)

Only the raw record, R0, and each Z_l, C_l, d_l and bit
program are needed. In particular x_l is used in this
postprocessing only to form C_l. Cancellation and (103.3)
give error <=M B^2+r D p+t0 Q/2^b<Q/4 eventually on every
tape. The lookups, additions and products have the price
in the forward table, Section 6. To obtain the bit at
a fixed t, specialize the printer's bit-index instructions
to constants. The b copies and the polynomially many blocks
cost only a polynomial factor, with depth o(n) above the
whole-product subprograms. Use the same padding, checks and
finite fallback. This proves (103.1).

## 4. Two different uses of the chosen offset

**Changing the block.** At uniform A, couple the two R laws
of Section 2 by first matching the changed integer row sums
as in the forward table, Section 3. The failure probability
is at most sqrt(2 ln(2) k log2 Q/m)<1/128 by exchangeability
and (100.2). This coupling is only for the proof. At equality
Section 2 guarantees the printer comparison on the entire
list. It follows that the block change costs at most
1/128 plus the actual printer gap. Next form A from Q90's
ordinary selector comparison on m samples, shifting just
the **first** response by -M. This costs b_sel(m), since A
alone is needed to generate every other field. The issuer
does not take a representation of that response as input.
This bound applies to the whole proof block including x.

**Changing a spelling.** Under this last law fix the
selector tape and R, not x. Then

    A u=M e_1-eta,   Z u=M e_a0-R eta,   |eta_i|<=B.

At a genuine raw endpoint set

    Ystar_j=T_raw[a0,j]-(p/2) f(a0,j),
    delta_j=Ystar_j-X_a0 Araw_j=error_j+p carry_j,

where |carry_j|<=r+3. Use the same two independent uniform
translations as in the forward table,

    S=S_*+u X_a0,         x'_j=x_j+u delta_j.

This gives C=S_* Araw+u Ystar-x' and contributes
-M e_a0 X_a0+(R eta) X_a0 to the row adjustment in R0
in addition to -Z S_*. Absorb the small remainder in D0
as there. Crucially, one can also replace the old x by
x' inside the **entire** rounding and printing procedure.
Indeed with

    W=M B^2+B (B^2+p(r+3)),

the changes to A x, Z x have entry lifts bounded by W,m W
respectively (use M p=Q). In (103.2) they are at most
2^t W. By the rounding coupling, the chance of any change
in any reference or direct rounding is bounded by

    gamma = (I J m + m J (2^b-1)) W/L.                           (103.5)

Both changes are <L eventually. All d_j and printer outputs
can use identical coins on success. A changed reference is
charged even if the first safe offset would have stayed the
same. In particular no stability of an adaptive choice at
a boundary has been assumed.

The new postprocessing has no separate use of X_a0. Use the
common truth row and the supplied raw data to change the
spelling by (29.3) at its enlarged sizes and reverse these
steps. At arbitrary fixed other blocks the bound in signed
mean is

    alpha = b_raw + 2 ( I r m B/D + gamma ).                     (103.6)

This is negligible in N under those ordinary inputs: the
new term is at most poly(n) 2^O(n+n^2)/p. Only true endpoint
arithmetic is used in the translations. All simulations on
intermediate strings use total conventions.

Finally apply the single-print prefix argument of [forward
table, Section 5](binary-route/forward-table.md). The gap for
one block is <=1/4+1/128+b_sel(m), below 3/8 with slack.
For each fixed z=N^(-c), a prefix whose maximal signed mean
exceeds both z and 3/4 of the next maximum would give a
Boolean gap at least 3/8-alpha/(2z)-1/32 by that argument.
This contradicts the block bound eventually. Thus each
one-row spelling gap is at most max(z,(3/4)^t0) eventually;
pay I changes and poly(N) fresh calls by telescoping. This
is a comparison of the complete printed data, not only the
margins or readings. The printer itself is **not constructed
at the needed price**. No unproved hypothesis about it is
introduced as a cryptographic premise.
