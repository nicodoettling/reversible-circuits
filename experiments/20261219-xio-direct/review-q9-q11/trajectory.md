# Trajectory audit and a fixed saving from polynomial paths on structured tables

20 December 2026. **Keep the forward transfer.** Review of
[binary-route/trajectory](../binary-route/trajectory.md) at the
[December B](../plan.md) convention, positive same-wire NCT,
rightmost first. Sections 2-4 below are an additional unconditional
compiler on the given data, not a way of obtaining general path menus.
No experiments or new premise.

## 1. Audit

I find no blocking gap. Some implementation qualifications:

* Lines 21-35, 60-92. At position j the prefix ending just before
  g_j and the suffix starting just after it must be sampled from
  those products alone, with no attempt selection using the
  full path. The P reuse is fine: even when the two menus are
  identical, the affine separator remains independent of them.
  Conditional on just these data, distinct prefix images map to
  uniform ordered distinct points. For each pair of suffix words
  the conditional collision probability is <=1/(N-1) by bijectivity.
  Sum first, without conditioning on successful coverage. Independently
  of that calculation, each actual uncovered input costs one source
  record via the appropriate true bijection. This gives (2).
  An interpretation allowing jointly path-dependent direct menus
  would not suffice; the independence clauses in Section 2 matter.
* Lines 94-120. Adjacent P checks are necessary for the halving
  argument. For good x, every path with the true u_i has the true
  u_(i-1), inductively back to the start, because the two possible
  P image sets for distinct predecessors are disjoint. The sets
  of final indices agreeing up to each step are therefore nested.
  Duplicate final indices are votes, duplicate P indices are not
  duplicated votes for a value. Even a wrong tie reduces the true
  set by at least half. Its size stays >=1.
* Lines 124-178. The stored index must be shared across the J
  translations only for the unchanged prefix. For fixed i,c,v,
  translating g_i by d=j+c preserves its uniform law. With the
  specified canonical separator spelling and fresh named menus
  the **selected marginal path**, not the entire J-path array,
  is independent of uniform v given i. Hence inversion on that
  path sends v to a uniform x; (3) agrees there on good paths
  regardless of prefix ties. This proves the average used in
  the Markov step. Testing the integer floor of the logarithm is
  valid. Rejection caps can be charged by coupling to the ideal
  draws before the check.
* Lines 182-239. Tests for one final index use only prefix and
  suffix concatenations of bounded word count evaluated on (3).
  The Boolean reductions and count depth are amply within the
  stated bound. The block lookup is applied once per index after
  the slot XOR, so the H cost is additive. In particular
  1/32-4100/10^6>1/64, and the term containing E has much more
  room. Conditional on the original coins for the affine maps
  and position, not on successful attempts, the preallocated
  product comparisons have the stated polynomial loss. The
  stored indices and path verification use the common tables.
* Lines 241-318. The bad sorted pairs are disjoint before the
  conjugations, so Q110 charges 4 e_t, not 4 q e_t. I rechecked
  the deterministic probe and assembly arithmetic in the Q24
  references direct/orbits-v1.md Section 3 and orbits-v2.md lines
  29-51 (uncommitted campaign/xio-pairing-free-20261219 base
  1172f72; SHA-256 matches both hashes in Q24 Section 2).
  Probe colors need floor(k/2) of n-3 external bits, not k linear
  in n. The two prices 2^floor(k/2) N/2^k and N/2^floor(k/2)
  both fit. The 6d-bit bin and floor(k/2)>=50d give (5) with
  fixed polynomial overhead. No dependence of that exponent on
  the path length is needed. Wording only: "for any growing t"
  needs the following k>=200 proviso; e.g. sublinear t need
  not ever enter that range. For exactly the source cap in line
  53 use t=1+2^floor(delta n) in item 1 as well; the same estimate
  holds since t-1>=N^delta/2, but floor(N^delta) could exceed the
  promised cap.

## 2. Additional result: correct the selector instead of paying for its errors

Let alpha,delta,E,q be as there, and take **t=n**. Let F(x) be
the entire selected output after a successful path construction.
Its disagreement fraction with the true P is at most
4 delta+o(1) by (1), since log2 q=delta n+O(log n). This is
<1/32768 eventually, even at alpha=1/4. Thus linear paths
already suffice; the required source range is polynomial.

Set l=floor(n^(1/4)), Q=2^l and split the address into (u,z), where
u comprises floor(n/l) symbols of the binary field of size Q and
z has the remaining r<l bits. Use a fixed polynomial basis,
choosing the first monic irreducible of degree l by finite enumeration
and trial division (2^O(l) work). Regard the tail as a fixed binary
subspace Z of the field with K=2^r elements. Group outputs into
field symbols as well, padding the last symbol by constant zeros;
these are mathematical labels, not extra wires.

**Sufficient condition for eliminating the polynomial residual.**
Some table B of field symbols agrees with P except on a fraction
eta<=N^(-delta), and has these properties per output symbol:

1. At every z, on all lines u+a v the value is a polynomial in
   a of degree <=floor(Q/4) for a in the field.
2. At every u, on Z it is the restriction of a polynomial in z
   of degree <=floor(K/4). For K=1 this is vacuous.

No B, coefficients or exceptional set are given. One example at
r=0 is a reversible shear adding a polynomial of total degree
<=floor(Q/4) in the other field symbols to the last. More generally
one may take any permutations satisfying the displayed line tests,
or the specified sparse modifications. This is not a fixed small
total-degree bound in raw binary coordinates.

**Claim.** Given the same polynomial-range path menus, one gets
the fixed exponent conclusion of trajectory Section 5 item 1 on
this class, with no larger path-source range. In fact the additional
procedure works for any sufficiently accurate whole-image selector
with the same menu and price interface. The main cost is still
probing the given selector, with a 2^o(n) multiplier. No independence
of its errors is needed.

## 3. Two layers of public table identities

First a local rank test. On L distinct field points, including a
specified center, let Y_a be the available readings except at the
center. Put D=floor(L/4), e=floor(L/8), L>=2. For each bit of the
center symbol test by binary augmented ranks whether coefficients
of two formal polynomials U,V can satisfy

    deg U<=D+e,  deg V<=e,  V(center)=1,
    U(a)=Y_a V(a) at every noncenter point,
    the specified bit of U(center) is 1.

Use the rank equality as the output bit, with no correctness demand
off the promise. Multiplication by a supplied symbol is a linear
map on coefficient bits, and each binary matrix entry is an affine
combination of the reading bits. This is only a predicate on the
given forward table, with no need to compute any fitting polynomials.

If the readings agree with a polynomial f of degree <=D except
on <=e of the noncenter points, the test gives exactly f(center).
Indeed take V the product of factors vanishing on the erroneous
points, normalized at the center, and U=f V. Conversely U-f V has
degree <=D+e and >=L-1-e roots, so vanishes identically since
L-1-e>D+e for L>=2. Omitting the center is essential. The two
ranks have binary fan-in-two depth O(log^2(L l+2)) by the
[parallel rank proof](../binary-route/project.md) Section 2.

**Full symbols.** Call a tail slice light if at most 1/256 of its
u positions have F different from B. Eventually fewer than 1/64
of the slices are not light, by averaging: their fraction is
at most 256 (1/32768+eta).
For each fixed (u,z) in a light slice and uniform direction v
(including zero), every nonzero a gives a uniform u+a v. Expected
incorrect whole-symbol readings along the punctured line are
< Q/256. With probability >=1-1/32 there are <=floor(Q/8)
errors by Markov, simultaneously sufficient for every symbol.
Apply the rank tests with center 0. This predicts B(u,z) even
if the actual center was erroneous.

Make the directions common and deterministic. Evaluate the
resulting whole answer for all directions and points using F
at the compiler. Take the set of points where <=1/8 of directions
disagree with **P**, not with unknown B. This includes every
light-slice point where B=P. Choose 4(n+1) directions greedily,
minimizing over the next direction the sum over that set of
2 to the number of disagreements so far. The sum grows by at
most 9/8 at each step, by averaging. Since
N (9/8)^(4(n+1)) < 2^(2(n+1)), each such point has a strict
majority of wholly correct answers. Use bitwise majority. Thus
the first-layer table F1 equals B in every light slice except
possibly on original B versus P exceptions. This construction
compares only tables; it needs no test for light slices.

**Tail.** For K>=2 run the rank test across all other tail settings,
center z, using F1. For fixed u, if <=1/16 of its tail settings
have P different from B, then F1 differs from B at fewer than
(1/16+1/64)K<K/8 settings. This suffices even for small K, by
integrality. Thus the new answer agrees with B off at most
16 eta of the inputs, by averaging over u. For K=1 skip this
layer; the only slice is light eventually. In total the resulting
answer differs from P on <=17 eta of the inputs. No tiny tail is
assumed to have an independent concentration guarantee.

## 4. Literal cost and handoff

The selector is only needed on original slots of the two Q110
sorting comparisons. All translations (u,z) -> (u+a v,z) are
full n-bit permutations. For the tail use the nonzero offsets
h in Z and query (u,z+h), not a map overwriting z by a constant.
Equivalently evaluate the tail test in the variable h centered
at zero; polynomial degree is preserved under translation.
Thus after substitution there are only affine injections at
the bottom, exactly as required in trajectory Section 4.

For an individual F bit take the selected-index flags there,
AND with the respective P menu bits by Q108, and OR over q.
The final comparisons can likewise select the first P menu
index giving the corrected answer, defaulting to index one
on no match. The unmodified P menu misses at most E inputs
on its successful event. Use masks for equality to each
corrected candidate in parallel, not q sequential comparisons.
The total further depth above the original flags and menu
probes, including both layers of ranks and majority, is at most

    O(log^2(Q l+2)+log n) + 32 log2(q+2).

Indeed the only long q-reductions are one image OR, parallel
first-index tests by OR over earlier hits, the no-hit test and
the pair-order OR on q^2 pairs. All field constants are public
bits. Under whole-action commutators this adds at most
2^o(n) (q+2)^64 copies since l^2=o(n). Thus the comparison price
is bounded by

    N^(1-alpha/64+64 delta+o(1)) <= N^(1-alpha/128)

eventually. The direction search, all rank tables and checking
all slots are bounded poly(N,s) work. No clean symbols are used.

With b=floor(alpha n/1024) the Q110 sort now costs at most
poly(n) N^(1-3 alpha/1024); this still saves >900 delta in
the exponent. The final index errors are <=17 N^(1-delta)+E.
Take k=floor(delta n/2), d=floor(k/100). Equations (4)-(5) of
the trajectory note apply with these errors, hence give length
2^floor((1-delta/10^6)n) with slack. Verify the corrected count
and final word, with the original finite and fallback rules.
Everything beyond the polynomial-path data uses only those data
and the known table. The forward comparison is unchanged.

**Limit.** The line condition is on the original P only. Its
related products need the path menus but not the line condition.
This step removes the sparse residual at polynomial t for this
class. I do not have a general construction of the menus or a
proof of these identities for unrestricted short endpoints.
