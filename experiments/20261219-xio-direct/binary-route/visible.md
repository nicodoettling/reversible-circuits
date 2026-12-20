# Q44 audit and a larger omitted dimension

20 December 2026. December comparison B, table only. Use the notation,
positive same-wire NCT library (rightmost acts first), polynomial input
bound s and finite conventions of [Q44](../visible-rank.md). No
uniform-fiber conclusion, cryptographic premise or experiment.

**Verdict: keep.** No blocking gap found in Q44. **Proved extension**
at the same internal scope: replace h <= floor(n/256) by
h <= floor(n/50), still with arbitrary k, deterministic poly(N,s)
compilation and eventual public length 2^floor((1-2^(-28))n).
The whole output is identical on qualifying endpoints, including for
spellings that are not witnesses. Elsewhere only correctness and length.
The extension uses two changes together, in Sections 2-3 below.

## 1. Checks on Q44 as written

* The rank counts in both orientations hold since reversing a gate
  visits the same two frames, and its product is the XOR of its old
  and new target. Starting the elimination with D instead of X really
  costs only h auxiliary bits: dependent products must be checked, as
  written. Reconstructing D from the proposed (x,y) is a left inverse
  on the whole D cube by affine spanning. No inverse on arbitrary
  2n-bit pairs is needed. The first p+r retained products (or all)
  give at least p dimensions modulo X in D for p<=k, by intersection
  inside A. The slice and low-degree arguments can use different
  choices of these dimensions.
* In Section 4, interface sharing correlates different positions but
  never duplicates a random draw within a single address. In D with
  k>a there are no fixed outside bits. Thus every nonempty subset sum
  in U is uniform on the sum of its sampling spaces, of dimension at
  least n+a. Membership in B_z is a linear event on coefficient bits.
  Including the empty subset is necessary. Balance forces independence
  after fixing the draws: a dependence costs at least NM/2 just in
  empty buckets. Hence log2 L is exactly the intersection dimension.
  For each z, row reduction gives compatibility equations on w and
  a fixed affine list of size 2^(k+b+1-t-u)L even if compatibility
  always fails. Summing these sizes uses the average, not the maximum,
  of L; nonnegativity bounds each switch by the full objective.
  All tests can be charged per list entry. Each true row occurs once.
* In Section 5 the substitution before expansion is essential. There
  are at most n remaining variables, not n+k. The two parities (ANF
  and list) have linear price by the whole-product double-swap trick
  in [row-route](row-route.md) Section 5. Above (R5), depth
  4096b+O(log n) costs 2^(8192b) poly(n), the two insertion sorts
  request O(2^(3b)) paired swaps and the list already uses b bits.
  Thus 8200b covers all three charges. Even counting b once extra,
  .999 + 8201/2^25 < .99925. The reference to integer checks in Q44
  can be filled by the criterion H2(i/d)<p/q iff
  d^(dq) < 2^(dp) (i^i (d-i)^(d-i))^q, with (i,d,p,q) equal to
  (1,250,19,500) and (221,1000,77,100).
* Without repeated names (R5) is a partial matching, including true
  overflow records before rank cutoff. The matched keys on the two
  sides give identical sorted indices; insertion tests read original
  keys from w alone. Reserve swaps leave the nonreserved action
  unchanged. Each letter acts on pile bits and at most one unchanged
  bit, evenly on that subregister, so Q24 Section 1 applies for large
  b without clean workspace. Ties cost O(M Z) slots, counting adjacent
  switches; overflow costs O(n N/sqrt(M)) by Cauchy-Schwarz, and
  reserves O(n N/M). Use the same ideal overflow order by record at
  shared interfaces, not an order depending on ambient coordinates.
  Errors add under composition, and the final difference is even.
  One sparse correction suffices. For k=0 or k=a no sliced interface
  is needed. Small n uses Q44's finite convention.

## 2. A sharper selector bound

For any p<=k and h<=r we can obtain p independent output masks modulo
X affine on all slices of one selector of rank

    t_p <= 2(p+r) + .004 n                                      (1)

eventually, deterministically in poly(N). Likewise in reverse.
Use Q44 Section 3's complement of X in D and its common shift kernel
K of codimension <=2(p+r) from the early products. At least p
independent masks have globally constant first differences along K.
Neither K nor those masks are supplied to the algorithm.

Set d=ceil(n/10000). Enumerate ordered 10000-tuples of arbitrary
input shifts with repetitions, keeping for each tuple the linear
space T of masks with globally constant differences on the tuple.
For the existence proof only, draw the tuple independently in K.
Then dim T>=p, and some such tuple has, for **every** f in T,

    codim_K (K intersect C_f) <= d,                              (2)

where C_f is the subspace of all globally constant-difference shifts
of f. Indeed a violating mask survives with probability at most
2^(-10000(d+1)) and there are at most 2^n masks. This is a relative
bound inside K, not just an absolute bound on codim C_f.

For each tuple with enough survivors run the simultaneous halving
procedure of P8 as reproduced in Q44 Section 3. Starting at the full
shift space V, each step intersects V with the directions in V where
a maximizing f in T has constant difference on each V-coset. Write
the new space V' and the maximum codimension m'. For another g in T
let j be the codimension in V' of its old good directions intersected
with V'. Its new good directions include this intersection and also
V' intersected with the sum of the old good spaces for g and f+g:
second differences against V' vanish there. The latter sum has
codimension <=m'-j in V since the two summands intersect exactly
in the former intersection. Thus the next maximum is <=m'/2.

For the tuple satisfying (2), V' contains V intersect C_f, so each
of the first ten steps loses at most d dimensions of K intersect V.
After ten steps (idle if done) codim V <= codim K + 10d. All
remaining losses sum to at most 2n/1024 by halving. Since
10d + 2n/1024 <= .004 n eventually, this proves (1). Take the first
tuple passing the observable dimension and selector bounds; (2)
need not be tested. At termination take any p independent survivors
and solve for affine representatives on each coset by elimination.
All maximizations enumerate at most N masks per step. The tuple
exponent is large but fixed. This uses only the P8 argument in Q44
(prior publisher/support-v1.md Sections 1-3, campaign
xio-pairing-free-20261219, uncommitted at base 1172f72, digest as
in Q44), not a new structural hypothesis.

## 3. Exact sliced ends and weighted list accounting

Take r=floor(.020 n), a=floor(.475 n), u=floor(.143 n), with b,m,M
as in Q44. For k<=a keep X,D,Y and the ordinary exact D test.
For k>a use (1) with p=u for the middle: t_u+u <= .473 n < a
eventually, so Q44 (44.5) holds unchanged. Independently use (1)
with p=a to define

    D_L = X + span(G_a y),       t_a <= .994 n,

and do the same in reverse for D_R. On the D_L cube in coordinates
(x,G_a y), the equations S_a x=z and G_a y=c_z+L_z x are now
**exact membership on the slice**: every x with this selector occurs
and has exactly the displayed extra coordinates. No polynomial test
is needed at either extension. The selector ranks may differ.

For a switch in D_L use its own t=t_a and corresponding B_z,L(U,z)
as in Q44. B_z has dimension t+a but intersects the linear parts
of X in dimension exactly t by independence of the a extra bits.
Every nonempty sum of U is uniform either on X modulo constants or
on all linear parts of D_L: the only draws here are from X and D_L.
In both cases the chance of lying in B_z equals 2^(t-n). Therefore

    E L(U,z) <= 1 + 2^(t-b-1).

Add **2^(-t) times the selector average** of L for this switch to
the conditional-expectation objective, and likewise at D_R. Each
added expectation is <=2, with the same linear-event algorithm.
After fixing all draws the total objective is still O(n), hence
for this switch sum_z L <= O(n) 2^(2t). By the same compatibility
and rank calculation the entire printed list has size

    2^(a+b+1-t-a) sum_z L <= O(n) 2^(b+1+t).

Even when b+1-t is negative the individual sizes are integers by
rank-nullity. This pays for all slices and every gate on w. The
outside X,Y switches themselves need no sliced tests.

Finally H2(.0201)<.1421 since H2(1/50)<.1415 (integer criterion
above with (1,50,283,2000)) and H2'(1/50)=log2 49<6. Eventually
r+2<=.0201 n. Including the same overhead, the exponent before
sparse correction is at most

    max(.475+.1421, 1-.143+.1421, .994)n + 8200 b + O(log n)
       < .9995 n.

The correction still costs poly(n) N 2^(-b/2), fitting the same
public length. Use Q44's deterministic validation, fallback and
padding. The first unresolved step for unrestricted endpoints is
to supply comparably cheap exact row and slice descriptions when
no witness with this omitted-dimension bound is known to exist.
