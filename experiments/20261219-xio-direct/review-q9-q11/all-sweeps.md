# Bracketing one sweep cut with missing and surplus columns

20 December 2026. **Proved, sufficient case.** Independent
[checkpoint](all-sweeps-checkpoint.md), [December B](../plan.md),
[Q123](../omit-coordinates.md), [row routing](../binary-route/row-route.md).
N=2^n, any fixed polynomial bound s on the supplied description,
positive n-wire NOT/CNOT/Toffoli with distinct wires, rightmost
acts first. No additional wires or external inputs. This is a
deterministic compiler to equal complete words on a passing endpoint,
not a distribution on a bridge.

Fix rational 0<gamma<1/2, theta=gamma^2/2^18, b=floor(theta n),
g=floor(b/4). Use sufficiently large n. Suppose in some affine
coordinates a sweep has the form

    y_i=x_i+Q_i(y_<i,x_>i),   deg Q_i<=2,      1<=i<=n.

Masks below are linear functionals on the corresponding *formal*
end, dropping constants in changes of basis. At a cut h put
U=span(y_1,...,y_h), V=span(x_(h+1),...,x_n). These are directions
in formal mask space, not subsets of a specified public basis.

**Claim.** Given any table-only poly(N,s) list of pairs of subspaces
A on outputs and B on inputs, each of dimension <=(1-gamma)n,
it suffices that for one pair and one cut

    a=dim U-dim(U intersect A),   d=dim V-dim(V intersect B),
    a+d<=g.                                                     (1)

No condition on the surplus directions. The row note's conclusion
holds at this theta, including eventual public length
2^floor((1-theta/8)n). The compiler does not need h or the witnessing
coordinates. The same test applies to every spelling of a passing
table.

## Construction

From x and 1 iteratively adjoin every mask in A expressible on
the records by a polynomial of degree <=g+2 in the current space.
Stop at stability; call the result D. In reverse start at y and 1
with cap B to get E. Use binary linear elimination on evaluations,
keeping a basis at each layer and polynomial representations in
the preceding layer. Monomial lists on <=2n formal bits and all
ambient row cubes have size <=N^2. The resulting spaces separate
records and have dimension at most 1+(2-gamma)n.

Each row set has exact closure through degree g+2<=b: on a proposed
row, x and the successive masks are affine in D coordinates. The
layer equations force all those masks uniquely from x. Since
these functions span D, no spurious row survives. The reverse
argument uses E. No layer-depth cost is incurred.

In true output coordinates choose a basis for U intersect A with
distinct **last** pivots, in increasing order. At a pivot i its
basis value is y_i plus an affine form in earlier y's. Substitute
the sweep equation at i. Earlier pivot variables can be expressed
affinely in preceding basis values and preceding nonpivot variables,
by triangular elimination. The nonpivots have their own triangular
quadratic definitions in x, prior basis values and earlier nonpivots.
Eliminate these nonpivots from latest to earliest, reducing Boolean
squares at each substitution. Each increases degree by at most one.
Thus the basis value has degree <=2+a in x and preceding basis
values, so belongs to D by induction. The same calculation starting
at an individual nonpivot with degree one gives all of U in
D^[a+1], the span of products of at most a+1 columns. Constant
offsets do not change these bounds. Likewise E contains V intersect B
and E^[d+1] contains all of V.

Route through [x],D,E,[y]. At the middle interface D intersect E
contains both retained subspaces since the opposite full side is
present. Their joint fibers have size at most 2^(a+d), by the
bijective intermediate labels (U,V) of the actual sweep.
D^[g+1] intersect E^[g+1] contains U,V and hence separates all
records. The outside interfaces already contain a full end. These
are exactly the direct interface tests of the row note Section 2,
not an assertion that the intervening gates are few. Check the
tests from the table; use the first passing pair.

By Sections 3-5 there, parity and insertion cost at most

    poly(n,s) 2^((1-gamma)n+gamma n/8+8200 b),

and even repair costs poly(n,s) N 2^(-3b/8). Both fit the stated
length with slack. Generation is bounded poly(N,s) with fixed ties.
Use the same verification, padding, maximum with s(n)+6 for n>=2,
finite canonical enumeration, zero- and one-wire conventions and
correct padded fallback. Thus on passing tables comparison has
zero gap even for repeated outputs and given both descriptions.

## Two explicit ways of choosing the caps

* Compute the output mask flag of degree <=h+1 in x and the input
  flag of degree <=n-h+1 in y, trying every h. These contain U,V
  by reverse chronological quadratic substitution on the appropriate
  prefix. Whenever both fit the dimension cap, (1) holds with
  zero loss, even with linear surplus on **both** sides. One can
  intersect each flag with the eligible-mask space after h and n-h
  simultaneous quadratic rounds respectively, since the true flags
  survive those rounds. E.g. at the midpoint and gamma=1/10,
  nearly 0.4n surplus dimensions on each side are affordable.
* Suppose the space of degree <=2 graph identities has dimension
  <=C n, fixed C. Enumerate a fixed constant number of its elements,
  separately for each side. For the output cap take the sum of
  their output polar supports: the images in output mask space of
  the bilinear polar maps, contracting one argument on the full
  joint cube and letting the other vary on outputs only. Similarly
  take input supports for the other cap. These are intrinsic under
  affine renaming. In particular any combinations of the first h
  true check equations have output support in U, and combinations
  of the last n-h have input support in V. If h,n-h fit the cap
  and some such fixed numbers of combinations have summed support
  dimensions >=h-a and >=n-h-d respectively, (1) applies. This
  allows cancellations and rank deficits, without requiring the
  chronological degree flags to detect the cut. The enumeration is
  2^O(n), not enumeration of two whole bases. At the ends of the
  two check ranges the last target on the relevant side may occur
  only linearly, so even dense controls need not give zero deficit.

**Limit of this argument.** The flag sizes are not bounded away
from n in general (affine maps alone can saturate them). Neither
the dimension hypothesis nor the polar coverage was derived for
every sweep. Thus the independent bracketing method needs a
table-only family satisfying (1) or its directly verified interface
tests; it does not establish that all sweeps pass those cap rules.
