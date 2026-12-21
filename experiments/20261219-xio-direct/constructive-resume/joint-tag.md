# Cancelling a tag switch with public error directions

21 December 2026, Role 2 at 146675c. [Contract](../plan.md),
[leaf](four-stream.md), [PP](plaintext-publisher.md),
[EA](error-attachment.md). See the [checkpoint](joint-tag-checkpoint.md)
and the separate [Q140 audit](return-path-audit.md). Author proof,
not independently checked. **Unrestricted B remains open.**

Here is an actual change to the issuer. No comparison for the joint
matrix (7) of EA is assumed. The only cryptographic inputs used in
the positive steps are exactly the ordinary generator of the leaf
and ordinary decision LWE as in PP, at the widths below. There are
two instantiations on the unrestricted four-stream problem:

* A whole-law comparison including the correction columns and
  propagated errors, but at excessive size.
* A cheaper version that handles **all outer errors**, even with
  ciphertext-dependent propagation. This one fits the menus. I can
  do the tag switch and the entire outer payload comparison; I
  do **not** have the final inner comparison.

The second is not a reduction assuming the missing comparison.
Section 7 specifies the last unsupported line of the proof and
gives a separate sufficient *algebraic construction* goal.

## 1. Parameters and interface

As in the December contract, N=2^n, any fixed polynomial bound on
positive n-wire NOT/CNOT/Toffoli words (distinct wires, unordered
controls, rightmost first). B compares the whole laws for equivalent
sources, including unequal lengths, given both spellings, no setup.
It asks for bounded poly(N) generation, exact on every tape, same
wires, public length Theta(N^(1-eps)), negligible-in-N gap at every
nonuniform polynomial size in N and polynomially many fresh calls.
It is not a uniform bridge law. This note works on the leaf for
that problem, not an unconditional conclusion about final words.

Use the four streams of the leaf. At width n/4<=h<=n-3 use
a=floor(h/2), b=h-a, I=2^a, J=2^b, w=2^floor(b/2), L the least
power of two >=J n^2, E=2^o(n) the public frame power of two,
M=EL, u=4Ew. To leave room for a sum over an entire batch I use
r=2^floor(b/1024) instead of 2^floor(b/4). Use the same algorithms
Real,Sim and matched W step of PP Section 1 with this r: on real
inputs publish with fresh W and modes zero; for a missing slot i*
use a fresh key there, mode one, and W equal to its four-stream
output XOR the supplied table. The other modes are zero. On a
matched pair the answers f_i(m), m in [M], are identical and the
payload changes only at i*. Real does not know i*. W is printed.

Use the *aggregated* coarse publication of EA Section 1, all
lookup alternatives, matrices and ciphertexts included. A separate
theta below is not the coarse secret. Set

    d=n^c (fixed integer c>=3), ell=n^4, Q=2^ell, Delta=Q/2,
    B=2^(n^2), Bf=Q^2, D=Q^5, T=D Q, p=6 d ell.

Thus only the fine modulus has grown from EA. Columns are used
for secrets. Write v_m for row m of the M by d public V0, using
canonical integer lifts. With the EA coarse source alpha_i and
observable root sum w_i the actual relation is

    w_i = V0 alpha_i + Delta f_i + e_i               mod Q.      (1)

At this point suppose there is a public M by k integer matrix R
computed from the coarse transcript, k<=N^O(1), with row 1-norm
<=2^o(ell), such that

    e_i = R t_i + g_i mod Q,   ||t_i||_infty <= 2^(2 n^2),
    ||g_i||_infty <= 2^(2 n^2).                                 (2)

The coefficients need not be public, independent, or computable
in a hybrid. The issuer does **not** use t_i or g_i. In the first
version R=identity, t_i=e_i, g_i=0. Section 6 constructs R and
identifies g_i for the compact version.

## 2. A small basis for the high shifts

Let A=[V0 | R], q=d+k. Over Z/Q compute a q by q matrix C whose
columns generate the right kernel of A modulo Q. One algorithm
uses the invertible row and column eliminations in [Q136](../pivot-columns.md)
Section 2. In diagonal coordinates take 2^(ell-v) times the unit
vector for pivot 2^v, including zero modulo Q for a unit pivot,
and an unrestricted unit vector for an unpivoted column. Map back
by the right transformation. Use canonical lifts. Define

    Cplus = [ C | Q Id_q ],    Rhi = A Cplus / Q   in integers.

Every entry is integral, including when there are no unit pivots.
The row 1-norm of Rhi is at most (q+1) times that of A, hence
<=Q 2^o(ell). The following fact handles all the high multiples,
with no M-dimensional noise needed. If ||z||_infty<=2Q and
A z=0 mod Q, then

    A z = Q Rhi b0,       ||b0||_infty <= q Q + 2.               (3)

Indeed choose canonical c0 with C c0=z mod Q and concatenate
c0 with (z-C c0)/Q. This is an existence argument for a change
of variables, not a basis conditioning claim. The columns Q Id
are essential to this direct integral bound. In particular this
does not divide an arbitrary lift of a residue by a nonunit.

## 3. Actual fine fields

An X-box denotes independent integers uniform in [-X/2,X/2);
all widths below are powers of two. Use

    H=2^floor(ell/2),     Lh=Q^2,
    Jl=2^floor(23 ell/4), Jh=2^floor(9 ell/2), Jn=Q^5.

Write Rbar=[R | Rhi]. Draw a column b0' of k H-box entries
followed by 2q independent Lh-box entries multiplied by Q. Put
F=Rbar b0'. In particular ||F||_infty<=Q^4 2^o(ell). Draw

    V: r by p independent fair bits,
    theta: p by 1, Theta: p by (k+2q), P: p by d uniform mod T,
    x: d independent canonical residues mod Q,
    E1: r by 1 B-box, E2: r by (k+2q) Jl-box then Jh-box,
    rho_i: d Bf-box, N0: p by M Jn-box.

All draws in this list and b0' are mutually independent and
independent of the coarse coins. Publish in addition to the coarse
data the actual V, the following fields mod T, and the prescribed
programs (all deterministic processing from these data is allowed):

    C1 = V theta + E1,                  C2 = V Theta + E2,
    L_i = P^tr V_i^tr + C1_i x - D alpha_i + rho_i,
    Z = V0 x + F,
    K = P V0^tr - theta F^tr - Theta Rbar^tr + N0.              (4)

Here V_i is a row, Z a column. No b0', F, x, theta, Theta, P,
noises or other private fields are appended. Compute the PP
interval test on

    v_m L_i + D w_i(m) - V_i K[:,m] - C1_i Z_m
                         - C2_i Rbar[m,:]^tr.                   (5)

This is D Delta f_i(m) plus, mod T,

    D e_i(m) + v_m rho_i - V_i N0[:,m] - E1_i F_m
                         - E2_i Rbar[m,:]^tr.

The absolute bound is

    D 2^(2 n^2) + d Q Bf + p Jn + B Q^4 2^o(ell)
       + (Jl + Q Jh) 2^o(ell) < T/8

eventually, using EA's bound on the actual total error e_i.
Use distance <T/4 from T/2 to read one. Thus all tapes and
addresses, including arbitrary simulated tables, read exactly.
A proof distribution adds D unit_(i*) to C1 before computing
L, leaving K alone. Its additional read error is at most
D H 2^o(ell) modulo T since the high coefficients of b0' are
multiples of Q. No correctness event is conditioned on.

## 4. A whole-law tag switch from ordinary decision LWE

This step also works for the identity dictionary. It does not
try to prove EA (7) for its original distribution. Fix all
coarse coins, hence Rbar, and sample b0'. No unknown error from
the coarse step is needed here. Let Bb=2^floor(n^2/2). Write
Ebox(d,6ell,r;Bb) for PP Section 4's bound with box Bb, i.e.

    eps_(d,6ell) + r 2^(-2n^2)
      + 2 R0 exp(-pi n^4)/(1-exp(-2 pi n^2/d))
      + r R0 d n^2/Bb,     R0=(d+1)6ell+4n^2.

This uses the ordinary uniform-secret, uniform-matrix decision
comparison at modulus T with R0 independent integer errors of
mass proportional to exp(-pi z^2/d^2); eps denotes its gap at
the enlarged nonuniform size. The binary-column leftover and
box translation calculation of PP is unchanged. For example
r 2^(-2n^2) is the union bound on the conditional mean TV from
the binary columns in the uniform and real branches together.
This is the same ordinary input with explicit width, not an
extra comparison on outputs with attached secrets.

Given the resulting ordinary matrix A0 of r by d entries mod T
and response y, let V be entrywise binary expansion of A0,
so A0=V G for the p by d gadget G of powers of two. This gives
exactly the intended iid V. Sample independent uniform
theta0,Theta0 of the prescribed shapes. For j=0,1 use

    y' = y + j D unit_(i*),
    C1 = V theta0 + E1 + y',
    C2 = V Theta0 + E2 - y' (b0')^tr,
    K  = P V0^tr - theta0 F^tr - Theta0 Rbar^tr + N0.           (6)

Generate the entire rest using (4) and C1. At uniform y the two
laws agree. At y=A0 s+e with e in the Bb-box, put

    theta=theta0+G s,     Theta=Theta0-(G s)(b0')^tr.

These are independent uniform even conditional on b0',s,e,V
and all other draws except their original masks. In K the two
unknown additions cancel **exactly** because F=Rbar b0'. The
reduction uses neither s nor e. Relative to the desired laws
the tags have errors E1+e and E2-(e+j D unit_(i*))(b0')^tr.
For the last 2q positions the programmed shift vanishes mod T;
for the first k positions it is at most D H. Thus for either
j the additional TV is at most

    ttag = r Bb/B + k (r Bb+D) H/Jl + 2q r Bb Q Lh/Jh.         (7)

This uses a union bound after fixing the translating variables,
not independent errors for different products. Fresh boxes in
C1 and C2 are required. The cost of reaching the proof distribution
from (4) at one payload is at most

    sw = 2 Ebox(d,6ell,r;Bb) + 2 ttag.

This is why the extra C2 matters: carrying just C1 through
the ordinary switch would leave the unknown contribution to
K. Also, although C2 can be big, the reduction compares all of
it. A later hidden field is not being given out in one hybrid.

## 5. Simulation at the selected row

In the programmed law make S=P+theta x^tr, independent uniform
conditional on x and all other original draws except P. Exactly

    L_i = S^tr V_i^tr + D ([i=i*] x-alpha_i) + rho_i + E1_i x,
    K = S V0^tr - theta Z^tr - Theta Rbar^tr + N0.

Drop E1_i x at cost tlab=r d B Q/Bf. Put l=x-alpha_(i*) mod Q,
so l is independent uniform given the entire coarse generation.
Only Z still needs attention. In the proposed postprocessing take
the coarse fields and **only** the remaining g_(i*) of (2) in
addition, with the matched answer f_(i*) known. Compute

    bstar = V0 l + w_(i*) - Delta f_(i*) - g_(i*) mod Q.

Choose any canonical-by-algorithm solution of

    V0 x0 + R t0 = bstar mod Q,

lifting x0,t0 canonically. Use zeros on inconsistency for total
postprocessing. On an honest endpoint this system is consistent:
bstar=V0 x+R t_(i*) mod Q by (1)-(2). Output the substitute

    Z' = V0 x0 + R t0 + F mod T,

with a fresh draw for F, and compute K from Z' using S. Do not
give out the solution or bstar. Use D l in L_(i*), use the
known companions' secrets elsewhere. All other fields, including
program choices, follow their actual joint law. In particular
the simulator for this proof can sample theta and Theta; it is
not the tag challenge reduction of Section 4.

To see the cost, write t=t_(i*) and
z=(x-x0,t-t0), so ||z||_infty<=2Q. By (3),

    V0 x - (V0 x0 + R t0) = Q Rhi b0 - R t.

Thus translations by -t in the low boxes and by b0 in the
unscaled high boxes couple Z' and Z. The cost is at most

    tcol = k 2^(2 n^2)/H + 2q (q Q+2)/Lh.                     (8)

Indeed the other displayed fields use b0' only through Z at
this stage. In particular Theta is now freshly uniform, C2 is
an unmodified noisy product, and K uses Z, not F separately.
No selected secret, actual outer noise or hidden carry is used
by this postprocessing. For the hybrids the common construction
of R must be total on arbitrary coarse fields, with the same
size bounds. Only the true endpoints need (1)-(3).

The overall comparison therefore costs the generator term
E eta_R of PP, plus

    2 (sw + tlab + tcol) + the remaining coarse comparison.    (9)

The statistical terms are negligible in N: for example
D H/Jl<=2 Q^(-1/4) and Bb Q Lh/Jh<=2 Bb Q^(-3/2);
every dimension outside the boxes is N^O(1). All decision
comparisons refer to enlarged polynomial sizes in N, with the
original keys and selected index available. Fixing arbitrary
matched keys and W here is valid; the initial pad replacement
itself only uses a fresh independent stream. No algorithm gets
a second source spelling.

## 6. Two executions and the literal price

**Identity dictionary.** Use R=Id_M. The remaining comparison in
(9) is exactly the ordinary coarse change of EA Section 1 with
no attachment:

    2 Ebox(d-1,ell,m_in;B) + 2 sum_v Ebox(d,ell,m_v;B),          (10)

where m_in=(u+1)d ell and m_v=d ell times the number of outgoing
leaf instances, counting all lookup alternatives at each vertex
v including the source. Here and below Ebox uses the analogous
PP bound at its indicated dimension, width and sample count.
This proves comparison for the *actual* Real and Sim with (4)
under the indicated ordinary inputs, not just for programmed
messages. All matrices and the joint read programs may be given
to the test. The gap requirement of PP is met eventually if
the ordinary gaps are negligible in N. However C2 alone contains
at least r M fine entries. The direct G lookup of one per slot
and address requires a row-specific table (or M constant positions
with public address comparisons). In the latter expansion these
positions cost O(I M) even before poly(n) factors for one scalar.
There is no power saving from this implementation. The identity
claim in the checkpoint is also obtained directly with the old
independent high and low boxes of EA and auxiliary matrix Id_M:
there the coefficient is F itself, and the term D F reduces to
D F_lo. Sections 2-5 give a single implementation covering both
versions below without that specialization.

**Outer dictionary.** Use one coordinate for each coarse *outer*
label error, across all r rows, all leaf occurrences including
the source, all lookup alternatives and every one of the d ell
entries. Thus k=r (u+1) 2^o(n) or less; pad by zero coordinates.
For one row block, define its columns by the following public
linear map on inserted label vectors:

1. At each leaf use the inserted entries for the chosen alternative,
   scaling by the public bit at public leaves.
2. At NOT use constant minus child as in the actual circuit,
   with the constant leaf also assigned its own inserted entries.
   At AND use -left Bits(A_right) + bit_left right. The matrices
   and bit_left are **fixed** by the public coarse data, W and
   address. In particular bit_left is a subformula on *published
   ciphertext bits*, not on the original secret stream bits.
3. Sum the prescribed root entries exactly as in EA. Use integer
   linear operations on the inserted entries. The matrix recursion
   and the subformula bits themselves keep their original moduli.

Sum these maps over the r blocks, obtaining R. At a fixed address
only the selected alternatives are used. Single-row coefficient
1-norm is bounded by the number of root entries times
(2+d ell)^(a1+1), with a1 the PP outer depth, by induction on the
formula. Multiplication by r gives <=2^o(ell). This holds on
arbitrary coarse data. For t_i insert the actual outer errors of
row i and zero in the other blocks. Linearity and the cancellation
of middle secrets in PP give (2) with g_i **just the inner error**

    g_i(m) = k_i y_i(m) - Delta f_i(m)  mod Q

in centered representatives, where k_i is the PP inner key row
with first coordinate one and y_i the selected final ciphertext
column. In particular this R contains no plaintext multiplier.
Inserting unknown noise entries is only used to prove existence
of t_i; the publication computes R by the public recurrence.

**Executing the compact read.** A dense M by k table is not
printed as a set of k independent batch alternatives. In (5)
split C2_i^tr=(cL,cH). Compute R cL directly by the inserted
recurrence. For cH preprocess Cplus cH modulo T Q at issuance,
using the canonical lift of cH. On the address compute

    [ A (Cplus cH) ]_(T Q) / Q.

This is exact integer right shift, because the numerator is a
multiple of Q and the modulus also is. The result is Rhi cH
mod T. The V0 part is a d-term dot product; the R part is
another run of the same inserted recurrence. This counts a
full preprocessed vector per row. Cplus can be recomputed by
deterministic elimination. Do not copy Cplus or k whole M-entry
columns into the predicate program.

Here are explicit loose menu bounds. Access to an inserted vector,
a coarse label, an input ciphertext bit or a public leaf matrix
at a selected alternative uses a scan over <=u+1 choices of a
**public index function** of m, with row constants. This uses
(u+1) 2^o(n) global options in one row block: at each prescribed
index exactly one public indicator is active and the constant
actions for the others can be disabled. Compose on the whole
five-state product as in PP Section 3 and the [two-hole proof](
report.md) Section 7. Polynomial-width arithmetic and unfolding
the outer formulas have polylog(n) depth before these scans.
For the r-block sum, first fix W_m to 0 or 1 globally in each
of two calculations; select by the single batch bit at the end.
The V0 part can be computed separately, outside the r-block sum.
Thus no batch column is charged inside that sum. All inserted
values and the other rows' coarse data used as constants are
allowed to depend on the batch: they choose actions on global
indicators, not new global address functions.

For clarity a sum of r residues mod T or T Q can use carry-save
reduction with <=4 log2 r+O(1) stages of triples to two (each
stage reduces the number of operands from l to l-floor(l/3)),
then a logarithmic-depth carry computation. A three-bit parity
or majority has AND/NOT depth <=12 by the two XORs and the
three pair products, respectively. Using a 5-cycle commutator
at AND, NOT by inversion and a constant, costs <=4 copies per
level up to additive constants. Thus the sum costs at most
r^100 2^o(n) copies of the largest complete input program,
also allowing a constant-copy product test at its leaves.
The low and high sums run in parallel, not nested. The final
arithmetic and selection use 2^o(n) copies, including for all
bits and all lookups. Consequently global options are at most

    (u+1) r^100 2^o(n) <= M^(1/2+100/1024) 2^o(n),

and batch options <=2^o(n). They include K,Z,W and, if used,
V0 as actual shared columns; V,C1,C2,L and coefficient choices
are row constants. The r k poly(n) coefficient bits are within
these global program bounds per batch. All public fields of
(4), coarse data and programs are included in comparison.
Unprinted derived matrices can also be retained internally in
poly(N) space and time; the final word requires only the stated
tests. The public Cplus transformations and the construction of
the circuits take bounded poly(N) work. No shared setup is used.

**Outer accounting if the inner step is finished.** The change
of r only changes the number of rows acted on independently in
a vertex and the number of batches; the two nonadjacent batches
in the two-hole proof remain independent by the same coordinate
argument. Leave the allowed M^(7/8) error-correction positions,
but set the batch menu cap to M^(1/2048) 2^o(n). With the
physical expansion in that proof the scalar price becomes

    2^o(n) [(I+J) M^(7/8) + (I/r)(r+J) M^(1/2048)]
        <= 2^(h-b/2048+o(n)).

Thus one can take xi=1/8192 in its Section 7 accounting. This
uses its signed recursion and fixed leaf thresholds unchanged,
not a new amplification argument. Subject to its separate array
and shuffle dependencies one would get eps=xi/[144(8+xi)],
length 2^floor((1-eps)n) eventually, including all inverse
copies, corrections and positive padding. A gate label uses
2+3 ceil(log2(n+1)) bits; for a serialized target take the
floor after division by this quantity with the same slack.
Use identities of lengths two and five with >=6 surplus; verify
and use the padded source on failure. At fixed small n>=2 use
canonical finite enumeration with length s(n)+6, at n=0 empty,
at n=1 the unavoidable parity convention. Comparison is of
complete words given both spellings and any public data, by
postprocessing and one fresh-call hybrid per draw, not of
individual reads. This is accounting only: the compact case
does not yet justify that conclusion.

## 7. First open line, and a constructive attempt at it

For the compact law the outer label switch in (10) still costs

    2 sum_v Ebox(d,ell,m_v;B).

In each direction generate the inner ciphertexts and g_(i*)
together from known inner coins. Replace the outgoing labels at
each vertex, source included, as in EA. Earlier incoming labels
are already random and g_(i*) uses none of the unknown vertex
secret or its errors. The menus, kernel and transformed publication
are just common postprocessing. What I cannot then justify is the
inner input-ciphertext replacement **while still computing the
inner residual needed in bstar**. In the compact proof above
that residual has one entry for every address. It is not part
of the actual publication. I have not used a gap for such an
attachment as a premise.

There is a concrete partial way to eliminate this line. Expand
only the *error* of the constant-depth inner AND/NOT circuit,
not its resulting ciphertexts. At AND the exact error recursion
mod Q is

    e_left Bits(C_right) + bit_left e_right.

Here bit_left is now a **plaintext** subformula, unlike Section 6.
At NOT negate the error. Thus for each private leaf occurrence
the coefficient of its error vector on the chosen output column
is a small public vector (product of gadget bit matrices and
signs along left turns) times the product of the plaintext
left siblings on right turns. This follows by expanding the
recursion one edge at a time; the empty product is one. Include
the leaf's own selected input index j. Use as a tuple the ordered
indices of the private inputs to those siblings, together with
j. Public truth-table bits and W_m are not private indices.
Index choices must be functions of the address and fixed layout.

For every row block, private occurrence, realized tuple and
assignment to its O(1) private positions, and each error-vector
coordinate, add a column to R. It is zero outside that tuple.
Inside it is the public vector entry above times the sibling
product **computed with the enumerated assignment**, including
the public bits. Insert into t_i the corresponding actual input
error entry at the true assignment only, zero at other assignments.
Repeated indices simply force a consistent true assignment. This
gives exactly the missing inner error mod Q. There are constantly
many assignments per tuple, and only one tuple per occurrence
at an address, so the row norm condition is preserved. The
new columns are computable from arbitrary published ciphertext
bits without any of their plaintexts. With them g_i=0 and the
ordinary inner cost in (10) is justified, since the postprocessing
never asks for the true assignment.

If the realized tuple count per occurrence is <=M^(3/4) 2^o(n),
the same reader uses disjoint public tuple tests to scan each
coefficient list. It spends at most

    (M^(3/4)+u+1) r^100 2^o(n) <= M^(7/8) 2^o(n)

global options. Fix W_m outside all the scans as before. This
is a **proved sufficient size case for the publisher**, not a
claim that an ordinary generator as used in the leaf satisfies
that tuple bound. With unrestricted address lists the argument
counts up to M realized tuples even for one occurrence. Splitting
by individual positions does not implement the arbitrary tuple
coefficients of C2 or Cplus cH. A construction still needed is
a public dictionary for this inner contribution with short
evaluation on *arbitrary* coefficient vectors (or a way not to
need those vectors). The two paid constructions show exactly
where this matters.

Boundary checks: for no directions of a given kind the corresponding
blocks and translations are empty. With A=0 the kernel formula
gives zero high directions, and in a unit column with trivial
kernel modulo Q the extra Q Id still handles different integer
lifts. In the inner recurrence a lone input has only its own
lookup index; disjoint or repeated private indices are both
covered by the tuple prescription. With a one-row batch the
sum is just its input. Finite small parameters before the
asymptotic margins may use the common answer table directly.
All checks here are symbolic identities and cost bounds. No
security testing, hardness assessment or additional premise.
