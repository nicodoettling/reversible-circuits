# Fresh exact-version referee report: R5 and R1, v1

Referee: r4-finite, 2026-11-14. No mathematical command was executed for this
review. The two complete target files were read and their SHA256 hashes checked.
This immutable report supplements, rather than replaces, `report-v1.md`.

## Inputs and exposure

1. `../r5-blind/blind-report-v1.md`, SHA256
   `34a03ac59c633f07a8ad7fe0a684c41ed8ab5fbe0a19e4400f87422d5d03ba72`.
2. `../r1-connectivity/connectivity-proof-v1.md`, SHA256
   `8e819030aa6f2162f4485d755f8b370594ee9c25405dff5404942c521970abb4`.

I had already derived the GL2 transported translation and communicated it to
r2, received r2's equivalent Fourier diagonalization, written exact tests, and
read the later r3 obstruction. I therefore am NOT a blind referee. R5's own
initial derivation was frozen behind a blind boundary, but our contexts use the
same model and the finite check shares r2's derivation. Agreement is correlated
review; neither this report nor the tests are independent statistical evidence.
The exact R5 formula was checked separately below, without assuming that
agreement with the earlier derivation establishes correctness.

## Verdict on R5 GL2 theorem

**Accept the mathematical derivation in its stated scope:** for d2 and every
positive even m, the specified exact half-lazy transported complete pair-refresh
kernel is irreducible and has gap exactly1/m. No correction is required.
Final project certification remains with the coordinator's claim graph.

### Library and bridge coordinates

GL2 acts faithfully on its three nonzero vectors, giving an order6 subgroup of
S3 and hence all S3. Every nontrivial binary transvection swaps two nonzero
vectors and fixes the third. The three affine maps r_a:x->-x+a on F3 are exactly
the three transpositions in that realization. Their rightmost-first product is
r_a r_b:x->x+a-b. Therefore an even word is identity precisely when its
alternating sum is zero. There are no missing labels, duplicated labels or
additional word constraints. The state space V is the kernel of one nonzero
linear functional on F3^m and has dimension m-1.

### Exact update and support

Conjugation yields H(a,b)=(b,2b-a); every same-product pair has the form
(a+k,b+k), with k uniformly chosen from F3. Descending transport crosses each
interior entry once and changes it to2b-a_l, leaving transported b unchanged.
After pair addition k, increasing inverse transport changes this entry to
2(b+k)-(2b-a_l)=a_l+2k. Endpoints each acquire k. Thus v_ij has endpoint1,
interior2=-1 and exterior0 exactly as stated; there is no cyclic seam.

For either parity of j-i, the alternating dot product of v_ij with
w=(1,-1,...) is zero. More directly every update preserves the pair product and
hence the bridge constraint. The adjacent vectors e_i+e_(i+1) belong to V;
they are linearly independent by reading their coordinates successively from
the first, so they span V. Each multiple k of each adjacent vector occurs with
positive probability. This already proves irreducibility independently of the
spectral calculation, including m2.

### Dual quotient and the R transform

Every character is chi_lambda(a)=zeta^(lambda.a). Since V has codimension1,
its annihilator is exactly span(w), not a larger subspace. Hence characters are
indexed without loss by F3^m/span(w), of cardinal3^(m-1).

For R_i=sum_(k<i)lambda_k-lambda_i,

    R_i-R_j = -2lambda_i-sum_(i<k<j)lambda_k+lambda_j
            = lambda_i-sum_(i<k<j)lambda_k+lambda_j
            = lambda.v_ij.

The second equality uses -2=1 in F3. The transformation is triangular with
diagonal -1 and is invertible. Constant R=r recursively gives
lambda=(-r,r,-r,r,...), a multiple of w. Adding a multiple of w adds a constant
to R. Thus the dual quotient corresponds exactly to R modulo constants, and
nontrivial characters correspond exactly to nonconstant R. No character is
lost when the proof chooses an R with one exceptional coordinate.

### Eigenvalue and normalization

A uniform k in F3 averages zeta^(k lambda.v_ij) to1 if the dot product vanishes
and0 otherwise. There are C=binom(m,2) unordered position branches, each with
weight1/(2C), in addition to the half hold. If b branches have nonzero dot
product, the eigenvalue is1-b/(2C). In particular the denominator includes
both the laziness factor2 and unordered-pair normalization C.

For a nonconstant R, choose one color class of size n with1<=n<=m-1. Its
n(m-n) cross pairs are all unequal, and
n(m-n)-(m-1)=(n-1)(m-n-1)>=0. Thus b>=m-1. An R with one exceptional coordinate
has exactly m-1 unequal pairs and yields a nontrivial character because the R
transform is onto and only constants give the trivial quotient. Therefore the
largest nonconstant eigenvalue is1-1/m and gap=1/m. The complete character basis
justifies taking this minimum as the full spectral gap, rather than merely an
upper bound from selected test functions. Complex characters cause no issue:
the real symmetric kernel has the same real eigenvalues and real/imaginary
parts supply real eigenvectors.

At m2 the fiber has3 doubled words, C=1, b=1 for either nontrivial character,
and K=(I+J)/2 has gap1/2. At m0 there is one empty word and the report correctly
avoids a convention-dependent singleton gap assertion. Odd d2 identity fibers
are empty, so they are outside the theorem.

### Other R5 boundary and conditional claims

The m4 path is valid for any involution alphabet: abcd=I implies ab=dc;
(d,c,c,d) then (d,d,d,d) is reached by adjacent replacements, after which two
square refreshes give a fixed all-s word. The d>=3 identity triple uses
commuting rank-one maps with common image and independent covectors; AB=C and
ABC=I hold because their nilpotent cross products vanish. Appending squares
gives all larger odd lengths without changing the unsupported Sample regime.

The Dirichlet normalization E_K=(1/[m(m-1)])sum D_ij is correct. Thus the stated
PI coefficient d/(m-1) is exactly equivalent to gap>=1/(dm). The TV argument
uses the correct centered point-mass norm sqrt(|Omega|-1), the exact last-label
counting bound |Omega|<=q_d^(m-1), and a valid weaker exponential simplification.
These remain conditional on the global gap assumption; the later R3 obstruction
refutes that assumption in growing dimension, without changing the logic of
this implication or R5's frozen historical OPEN statement.

## Verdict on R1 constructive claims C1–C4

**Accept C1–C4 as qualitative mathematical statements with the stated m² path
bound.** Their proof does not establish general irreducibility, square
extraction in higher dimension, a gap, or actual-start convergence. The author
states those limitations correctly.

### C1: communicating classes

Every adjacent complete pair replacement is a positive K transition by choosing
j=i+1. Conversely right/inverse Hurwitz moves are complete same-product pair
replacements. Expanding a nonlocal step into transport, pair refresh and inverse
transport therefore gives an adjacent path. This proves equality of components
for any endpoint without making a quantitative comparison.

### C2: marked zero-sum invariant and local replacement

Over F2, linear dependence of nonzero images gives a nonempty zero-sum subset
of at least2 positions. Moving a marked factor left across unmarked factors
preserves its own image and all other marked images; conjugation changes only
the crossed unmarked images. Mark relocation is therefore valid and preserves
the exact zero-sum relation. If an intermediate pair has rank<=1, stopping is
already legitimate even if that pair is not the currently marked one.

At two adjacent marked factors, equal images or equal covectors yield rank<=1
immediately. Otherwise the two images and two covectors are each independent
over F2, and the product has rank2 by the injective-surjective factorization.
If e(u)=1, H outputs images v and u+v; replacing two marks by the second mark
preserves their sum and reduces mark count. If e(u)=0, the alternative

    (u,c),(v,e) -> (u,c+e),(u+v,e)

uses nonzero labels, with (c+e)(u)=0 and e(u+v)=0. For an explicit product
check, (c+e)(u+v)=c(v), so the new product expands as

    I+u(c+e)+(u+v)e+u c(v)e
      =I+u(c+c(v)e)+ve,

exactly the original product. The same two-to-one mark replacement preserves
the zero-sum invariant. No mark can ultimately be the sole mark because every
current transvection image is nonzero. With two marks, zero sum forces equality
and hence an exposed rank<=1 pair. At most m-1 rounds of at most m-1 adjacent
moves fit the claimed loose m² bound. All moves have positive K probability,
but that fact supplies no useful quantitative lower bound uniform in d.

The conclusion is rank<=1 exposure. A nonidentity transvection endpoint at
rank1 is not a square. The proof does not conflate these conclusions.

### C3: product expansion and rank inequality

With A_ij=c_i(u_j) above the diagonal, the matrix series
(I+A)^(-1)=I+A+...+A^(m-1) is valid in characteristic2. Its increasing-index
paths reproduce every term of the ordered product of I+u_i c_i under the
specified rightmost-first convention. Therefore identity gives UBC=0 with
B invertible. The image of BC lies inside ker U, so
rank C=rank BC<=m-rank U. Since the word is nonempty and all c_i are nonzero,
rank C>=1, proving dependence of the u_i. The empty word is explicitly excluded.

### C4: square mobility, induction and limitations

In dimension2 an equal image or covector forces equal labels, so C2's exposed
rank<=1 pair must have productI. The displayed two Hurwitz moves carry a square
one position right, possibly changing its repeated label but preserving equality.
After moving it to the end, the remaining prefix has identity product. Induct
on its even length using adjacent moves while fixing the final square, then
refresh that square to the same prescribed label. This proves d2 connectivity.
The m2 and m4 all-d cases are valid; for m4 the last discussion can be shortened
to two direct square refreshes after reaching (d,d,d,d), but no repair is needed.

The phrase “empty fiber has one state” in C4 is understood as the m0 empty-word
fiber; literal empty state spaces have zero states. This is a harmless wording
ambiguity, not a mathematical obstruction, and the frozen-model section already
specifies K=I at m0. General higher-dimensional even connectivity remains
conditional on the explicitly unproved SQUARE-EXTRACTION lemma. Its proposed
range includes all even lengths>=6 so the induction can reach the proved m4
base; merely proving it above the Sample threshold would indeed leave a gap.

## Regressions and final scope

The completed preexisting run `raw-v1.json` checked admitted d2,m10 with19683
characters, exact gap1/10, and1350 frozen-code transport/refresh cases. Its
agreement with R5 is a regression, not the all-even completeness argument.
The all-even proof is the linear/Fourier argument checked above. No new run was
needed or launched. R1's elementary substitution was expanded by hand above;
no claim is made that a finite search validates every marked trajectory.

The known odd identity triple still blocks any blanket square-extraction claim
at odd lengths. Rank-one exposure on even words does not remove that obstacle
without a further argument. The high-dimensional hyperplane obstruction still
blocks universal inverse-polynomial worst-case mixing, independently of C1–C4.
None of these accepted narrow statements certifies frozen-start convergence
or security. No rejected or minority finding was erased.
