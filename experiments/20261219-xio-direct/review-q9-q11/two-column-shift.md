# Q89 audit and public shifted labels with binary projections

20 December 2026. [Checkpoint](two-column-shift-checkpoint.md),
[Q89](../two-column-shift.md), [December B](../plan.md). **Keep:
conditional encoded comparison.** No blocking error in Q89. Below
the entire shifted-label publication can be plaintext, with a separate
group record attached. The secret entering that record can even be an
arbitrary function of the generating tape. This permits independent
choices of the two moduli. A second change uses only one power of the
short width L in the lift bound, with no factor L in the translation
charge. Combined they give, for every honest address and tape,

    [Delta f + w],       |w| <= 2^(2 n^2 + O(n log(n+2))).

This is **not exact cancellation** or a Boolean reading. The claims
concern the complete records, not just this arithmetic. No new
comparison premise. Use N=2^n, Q89's h,I,J and group conventions,
including the nonuniform poly(N) sizes and quantitative gaps in
[Q88 Section 1](../encoded-batch.md). Statements are asymptotic
and all vector products in the group part are modulo its prime order p.

## 1. Check of Q89

**Lines 92-186.** With k=(1,k'), the inner product at an AND is
x_left x_right k G + x_left e_right + e_left R(C_right).
The outer AND error is -e_left R(A_right)+b_left e_right.
NOT either negates the error or subtracts from a fresh constant
label. The budgets therefore hold for binary decompositions of
canonical residues. At root (t,b) the selected coordinate contributes
2^b k_t y_tb, not Delta times this quantity: Delta was already
inserted inside y. The selector for a private leaf never scales
A_g. This gives exactly one v common to all rows. For fixed
polynomial dimensions D'=O(n/log^4(n+2)), hence
D' log(m+1)=o(n) and e_max <= 2^(n^2+o(n)). Formulas and their
unfoldings have the claimed subpower sizes.

The topological replacements concern the selected row only.
All already replaced incoming labels really are independent uniform
conditional on the matrices; the nonsink under replacement is not
needed at any remaining destination. Its outgoing matrices come
from one concatenated sample. Other rows on those matrices use
their own known data. Once all these replacements are complete no
outer field uses k'. The inner comparison uses secret -k', with
the known xG offsets added even on the lower rows. Equal padded
shapes give the same middle law. One can omit a zero-column call.
For m0=(k+1)ell+4n^2, the binary projection bound in either
branch at a<=k+1 stacked rows is <=M sqrt(p^a/2^m0)/2 averaged
over the matrix. On the real side first remove the projected
primitive noise by translating independent boxes given the binary
columns and primitive samples, then use the k-row bound. On the
uniform side use k+1 rows. This gives the two halves charged in
E_k(M); the displayed Gaussian tail bound also suffices (the
ratio past d n^2 is at most exp(-2 pi n^2/d)). No conditional
product estimate after observing the output is required.

**Lines 187-237.** At the tag switch the reduction has numerical
P,Q, all public matrices, destinations, errors, inner data and
non-source secrets. Each source incidence uses just the powers
P A_g and Q A_g on that row's two tag encodings. In particular
the changed tag supplies the +Q A_g factor on every such incidence.
Neither plaintext column depends on t,b given these other coins.
At the second scalar change t is freshly sampled numerically from
the full law, not reused from the first challenge. For the DDH
change [t] suffices on every nonselected row; neither [t] nor
[b_a] has to be opened. A uniform third component absorbs the offset
jointly, since all its uses go through the translated second tag.
This proves the stated 4 sigma+2 eta for a single pivot.

**Lines 239-294.** Restart at the programmed law with numerical
short t,b, *not* with the input to the preceding comparison.
The map on (P,Q) has rows (1,t),(b_a,1+t b_a), determinant one.
Thus W and alpha_a are independent uniform even at zero coefficients.
Q is not independent of them. Given everything except the two boxes,
the new centers translate the old ones by (-t e_a(j),e_a(j)).
The cost sums over J, before any conditioning on the published
columns. At the two genuine endpoints it is <=J(1+L)e_max/H each.
In between, qhat is a fixed function of the unencoded transcript,
the **common** truth table, W and the numerical tags. It is defined
even on uniform intermediate labels. No estimate on its value there
is used. The raw comparison simulator regenerates all other rows
from W and their hybrid spellings on the supplied matrices, then
forms both columns and encodes the labels. It does not need Q or
alpha_a. This justifies (89.2) with the stated order of reversal.

The honest lift e_max+H(L+L^2) is below 2^(11 n^2) and p/2
eventually. All statistical sums, including field-draw rounding,
remain negligible in N after poly(N) telescopes. Use fixed
public maxima for widths if group metadata vary. The comparison
is averaged over the prescribed group setup; fixing metadata for
the ordinary matrix step requires the stated uniform bound there.
The group terms need no conditioning on a good sampled group.
Section 5 correctly stops before pricing a Boolean program.

## 2. A plaintext interface with a separate residual

**Proved transfer.** Keep an unencoded, ordinarily comparable
transcript P0, including its shared data. It supplies by public
computation scalars T_i(j) and common r-columns A_j over F_p.
For each actual row the issuer knows an r-row X_i with

    T_i(j) = X_i A_j + Delta f(i,j) + e_i(j),   |e_i(j)| <= E.     (1)

Require the Q89 Section 2 comparison on P0 alone at cost b_raw
for one row. Other X_i must be generable around that row on
the same matrices without its missing coins. T,A may be recomputed
from all the supplied public fields; specify them on arbitrary
intermediate data. No uniformity, independence from P0 or linear
representation of X_a in the raw secret is required. In particular
P0 can be the original independent-source raw labels, X_i=alpha_i,
A_j=v(j), T_i(j)=U_i(j), **with all leaf labels numerical**.

Use z_i in F_p^l, independent of the raw construction; the honest
algorithm has no target index. Suppose for each a there is a tag
change at cost b_z on the whole [z_i] list, after which the proof
can sample a numerical column u with

    z_i^T u = 1[i=a],        ||u||_1 <= D0.                       (2)

The bound uses specified integer lifts. This is just an intermediate
description of two explicit tag algorithms below, not an assumption.
With S uniform l by r and F_j independent l-columns of width-H
centered boxes, release

    P0,    [z_i],    [R_i]=[X_i-z_i^T S],    C_j=S A_j+F_j.       (3)

S and the boxes are private. At (i,j) compute by known powers

    [T_i(j) - R_i A_j - z_i^T C_j]
          = [Delta f(i,j) + e_i(j) - z_i^T F_j].                 (4)

In the tag comparison P0 and X are known to the reduction.
Form every [R_i] from the furnished tags and S. Nothing requires
a numerical evaluation of z_i at this stage.

After programming, generate an independent uniform S0 of the same
shape as S and reason with

    S = S0 + u X_a.

Conditional on the entire raw generation and tags this is exactly
uniform, including for X_a=0. Thus R_i=X_i-z_i^T S0 for i!=a
and R_a=-z_a^T S0. Only the column centers still need X_a.
Replace them by

    C'_j = S0 A_j + u (T_a(j)-Delta f(a,j)) + F_j.               (5)

This changes the centers by u e_a(j), costing <=J D0 E/H in
joint variation. The full modified experiment now uses only P0,
the public truth row, retained generation of the *other* rows,
and independent coins. Apply b_raw and reverse. In ideal sampling
the full gap is bounded by

    I (2 b_z + 2 J D0 E/H + b_raw).                               (6)

For (5) do not reveal S0 or the unshifted columns in parallel.
The proof uses translations of a uniform matrix, not a purported
comparison in the presence of the selected raw secret. Taking
z_i=(b_i,t b_i) with Q89's pivot gives D0=1+L and exactly its
bound. The extra cost is r I group entries; one no longer needs
to encode the actual leaf transcript or correlate the raw sources.

## 3. Two binary projections of one short matrix

**Proved.** Take k=ell+4n^2, l=k+1. Draw a k by k matrix M of
iid integers in [0,L), L=2^(2 n^2) as in Q88, a fair binary
k-column t, and independent fair binary k-columns c_i. Set

    z_i = (M c_i ; t^T M c_i).

Program by adding 1 just to the last coordinate at a. Thus (2)
holds for u=(-t;1), D0=k+1. On every honest tape ||z_i||_1
is at most 2 k^2 L. The entire programming bound, independent
of I in comparison multiplicity, is

    b_z <= 2 ( k^2 (sigma+eta) + sqrt(p/2^k) + eta ).             (7)

Here sigma and eta are precisely the scalar marginal and ordinary
DDH terms of Q89. To prove (7), fix the last-entry offset to
either 0 or 1. One may internally generate [M], [t^T M], [M c_a]
and the offset bottom entry. Nonselected c_i are independently
known, so these fields suffice for **all** tags.

1. Replace [M] entrywise by full uniform encodings at k^2 sigma.
   At each step t and all c_i are known, so all products are linear
   combinations of the supplied entries. Change the full uniform
   matrix to [x y^T] for independent uniform k-columns x,y, at
   k^2 eta. For a single cell use the two supplied bases on the
   other incident positions with known opposite factors, and the
   supplied third component at that cell; use independent draws
   on the already randomized positions. Again apply the same
   linear combinations to the *actual* intermediate matrix.
2. At rank one put a0=t^T x, b0=y^T c_a. Conditional on x,y these
   are independent. In mean over x,y replace them jointly by
   independent uniform scalars at cost <=sqrt(p/2^k), by two
   single-row binary collision bounds. This retains x,y and all
   nonselected c_i, **not** t or c_a. No other use of t,c_a
   survives: the four internal fields now have exponents
   x y^T, a0 y^T, x b0, a0 b0+offset.
3. Use a single ordinary triple with the two bases in the middle
   fields and its third element times the offset factor in the
   last field. Fresh x,y are known. With an independent third
   component the entire law is identical at either offset.
   Reverse to get (7). No division, exceptional tag, or conditioning
   on nonzero binary projections occurs.

All counts in (7) are polynomial in n. Compared to Q89 the
translation charge loses k+1 instead of L+1 and the honest lift
is at most E+2 k^2 L H, rather than E+(L+L^2)H. These changes
apply also directly to its correlated-source syntax, by taking
alpha_i=z_i^T S and replacing S by S0+u alpha where alpha is
an independent uniform row; the selected source is then
z_a^T S0+alpha. For that syntax subtract z_a^T S0 v(j) as well
in the parenthesis of (5). The independent-source version (3)
is preferable for changing moduli.

## 4. Independent moduli and polynomial initial discrepancy

**Conditional alternative, not a modulus implication.** Use the
ordinary dyadic input of [Q29 Section 2](../shift-bit.md) instead of
the prime-modulus matrix input, still with the Q88 group terms.
Use only its raw publication, not Q29's additional columns or
publisher task. To handle every group order in the support choose
a public integer n0=n^c, c>=1 fixed, large enough that

    q=2^m,    m=2 ceil(n0^4/2),     m >= 2 max ell + 4 n0^2.

Take the ordinary terms for Q29 at n0, dimension d=n0^C, box
width 2^(n0^2), on the actual Q89 formulas and row counts.
This explicitly requires the corresponding quantitative input
at those indices. One can use n0=n when the inequality permits.
We only enlarge the local arithmetic parameters: I,J,D are still
those for n. In particular there is no 2^n0-sized generation.
The same induction and topological proof as in Section 1 apply
over Z/q: binary differences have a unit entry also here.
All log dimensions are O(log n), so the raw error bound E0 is
<=2^(n0^2+o(n)) and p E0/q<1 eventually. The single-row b_raw
uses the corresponding dyadic terms and the actual leaf counts.
Sizes poly(N) are within poly(2^n0), and negligible in 2^n0
implies negligible in N. No need for matrix premises indexed by
the sampled group metadata.

Use the raw identity U_i(j)=alpha_i v(j)+(q/2) f(i,j)+e0 mod q.
Write [x]_q here for the standard **integer residue**, not a group
element. Define Round(x)=floor(x+1/2), r=d m and

    X_i = bits(alpha_i),
    A_j(u,b) = Round(p [2^b v_u(j)]_q / q),   0<=b<m,
    T_i(j)   = Round(p [U_i(j)]_q / q).

Use these integers modulo p. Everything rounded is plaintext.
Before rounding, the difference between the last quantity and
the selected sum is p f/2 + p e0/q modulo an integer multiple
of p. Rounding costs <=(r+1)/2 in total, and replacing p/2 by
Delta=floor(p/2) costs <=1/2. Hence (1) holds with

    E=ceil((r+2)/2)+1.

This includes wrap at q and rounding to p. Only the issuer knows
the actual X_i; the proof of (5) never forms it for the selected
row from the raw comparison. No unencoded label was derived
from an encoded one.

Choose H=2^(n ceil(log2(n+2))) in (3) and Section 3's tags.
The statistical part 2 I J (k+1) E/H is negligible in N.
The honest lift E+2 k^2 L H has the advertised exponent and is
below p/2. The residual, tags and columns add

    I(r+k+1) group elements and J(k+1) field elements,

plus Jr field elements if A is cached. T is computed on demand,
not tabulated. All are (I+J) poly(n) bits above P0. Draw exact
binary and box values; charge <=2^(-2n^2) per field draw by
reduction of ell+2n^2 fair bits, summed over all bounded
simulations and endpoints. Pad to public maxima. Every operation
and full-context regeneration takes bounded poly(N) work; fresh
records telescope at their actual multiplicity. There is still
no assertion that these group operations return a Boolean bit.

## 5. Exact one-sided cancellation under a list condition

**Proved restricted transfer.** This is a separate, table-only
alternative after the *plaintext* interface. It uses no group
assumption and does not issue (3). Use a public prime p>J,
poly(n) bits, and any publicly evaluable T_i(j), A_j over F_p
as in (1), with binary X_i of length r. The issuer knows f
everywhere. Suppose there are public lists L_ij of s>=1 residues
(repetition allowed), computed from the raw data, addresses and
public parameters. A sufficient condition on the genuine data is

    T_i(j)-X_i A_j belongs to L_ij     iff     f(i,j)=0.          (8)

No particular value or even list bound is required on a one.
For example a public list containing the possible e_i(j) on
zeros, disjoint from Delta+e_i(j) on ones, suffices. The rows
need not share lists and the instrument below works without
knowing which list position occurs. Only the public dictionary
and known truth table are used to synthesize its coefficients.

In formal Boolean variables x let

    P_ij(x)= product_(a in L_ij) ( T_i(j)-a-x A_j ).

Reduce x_b^2=x_b and denote the coefficient functions by
D_iK(j), K a subset of [r] of size at most s. There are
M=sum_(b=0)^min(r,s) binom(r,b) functions per row. A public
evaluation formula is

    D_iK(j)=sum_(V subset K) (-1)^(|K|-|V|) P_ij(1_V).

Indeed substitution at 1_V sums the coefficients on subsets of
V, and the alternating sum cancels every strict subset of K.
By (8) the span contains a function zero precisely on the zero
set of f_i: evaluation at the issuer's binary argument is one
such function. The following selection uses only known Boolean
labels, not an opening of a record or any private argument.

Start with the listed functions and sweep the known zeros of
f_i. At each zero choose the first current function nonzero
there, subtract its corresponding multiples from the others
to zero that coordinate, then drop the chosen function. Do
nothing if all already vanish. This retains exactly the
subspace of functions vanishing on the zeros swept so far:
any linear combination with value zero there has zero residual
pivot coefficient after subtraction. Track coefficients in the
original dictionary. Next start at the zero function and sweep
the ones. When the current value is zero, add a multiple of
the first retained function nonzero there; one exists by the
span witness. Avoid the at most J forbidden scalars that make
the new value or a preceding one zero. The first J+1 residues
suffice. Thus a deterministic combination vanishes **exactly**
on the zeros. This includes an empty one set and redundant
functions. If no required function exists use a fixed blank
and charge failure. The construction is public polynomial
arithmetic on the supplied tables when M and the evaluation
cost are poly(N); it does not select a representation of X_i.

Print the M coefficients per row and evaluate the nonzero
predicate of their combination. This is postprocessing of the
raw transcript and the common f alone, so b_raw suffices for
one row, even when the selection is recomputed for the entire
record. No conditioning on success. If (8) holds only except
with negligible probability, charge both endpoint failures
for verified fallback. In this alternative the lists and
dictionary must have the stated public evaluation even on
intermediate data, not depend on unreleased X. A gap on arbitrary
inputs outside the raw comparison is not being asserted.

For example r=poly(n), s=o(n/log(n+2)) give M 2^s=2^o(n).
If T,A and the lists have fixed o(n)-depth bounded fan-in
implementations above row/column lookups of combined size
(I+J)2^o(n), this gives a five-state whole-product length
2^(h/2+o(n)). Indeed the displayed subset sums can be evaluated
in parallel. Products of poly(n) residues take O(log^2 n)
depth by a balanced product tree with binary multiplication
and reduction. For reduction of a b-bit nonnegative integer
multiply by floor(2^b/p), take the high part as quotient and
correct by at most one subtraction. Sums of 2^o(n) terms take
o(n) depth by carry-save addition, final parallel addition and
one such reduction; widths remain poly(n). Unfold above the
lookups and use [Q29 Section 1](../shift-bit.md)'s fixed
whole-product conversion. This price is for the restricted
predicate, not for arbitrary postprocessing of (4).

**Limit.** Section 4 supplies an interval with O(r) entries,
not the much shorter lists in this price example. Expanding
all monomials to that degree is not a subtable bound here.
Thus this exact variant does not settle the unrestricted case.
For general Q89 the gain established above is the improved
encoded lift and modular separation. A useful unrestricted
honest reading at the actual printed price remains open.
