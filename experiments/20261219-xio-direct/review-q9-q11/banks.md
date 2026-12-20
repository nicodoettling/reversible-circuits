# Support counts and balanced bins for Q31

20 December 2026. **Keep; proved here at restricted scope, author
argument.** [December B](../plan.md), [Q31](../bank-routing.md),
[chunks](chunks.md), [Q24](../orbit-copies.md). No cryptographic
dependency. I checked Q31 at SHA-256
7dbb66fafde14be0b661a8c855d2c60f0c7262a74754ce83e1406aa46e673814.
I see no blocking error. The new sufficient test on the original
graph is

    r^(3/2) 2^k <= min(A,B),                                      (B1)

in place of (31.1). Equivalently compare integers after squaring.
The proof uses the oriented graph only once, as in Q31. It pays for
all the relabelings **and** for the entries of the dense inverse.

## 1. Literal matching bound

Let A=2^a, B=2^c, a,c>=1, a+c=n>=4, N=AB. A directed list of
disjoint swaps uses each global point at most once as an endpoint,
in either role. Let r be the binary rank of its matrix on local
directed edges e=(x,u), f=(y,v). Take any integer 1<=L<=N. There
is a deterministic construction with both literal gate count and
number of point disagreements at most

    poly(n) ( L (A+B) r^(3/2) + L r^3 + N/L ).                   (B2)

If the target is even this is also a bound for an **exact** word:
use the sparse even correction of Q24 Section 1. For an odd temporary
list retain the disagreement bound. Gates are positive NOT, CNOT and
two-control Toffoli with the usual distinct wires, no extra or clean
wires, rightmost acts first. For r=0 take the empty word.

### Split first by actual supports

For each nonzero e use its **original** row weight in [S,2S),
and for each nonzero f its original column weight in [T,2T),
where S,T are powers of two. Use each of the O(n^2) row/column
bucket pairs separately. These are submatrices, hence of rank <=r.
Put

    X=B/S,          Y=A/T,          P=XY=N/(S T).

At a fixed local source x there are at most B global edges starting
in its fiber. Each e in this row bucket uses >=S of them. At a
fixed local target u the analogous bound holds by injectivity.
Thus local incidence degree is <=2X; similarly <=2Y. Greedy coloring
and separation of loops as in Q31 give O(X) and O(Y) colors. These
bounds persist after deleting edges, **even if very few entries
of a row lie in this column bucket**. We use the original counts
for this reason. Each color pair has disjoint possible swaps.

If P <= L sqrt(r), take the elementary rank expansion of the
submatrix on each color pair, at most r binary outer products.
For one outer product, move just the selected local edges to
consecutive slots, apply the orientation swap on the product of
the two ranges, and undo the moves. This is the rectangle operation
of [chunks Section 2](chunks.md), costing poly(n)(A+B) with at
most poly(n) discrepancies. Thus this case costs at most
poly(n)(A+B) r P <= poly(n)(A+B) L r^(3/2).

### Trim by occurrence count

For P > L sqrt(r), take the Q31 interpolation **on the bucket
submatrix before trimming**. Denote it by U J V, of rank t<=r,
with U actual basis columns and V actual basis rows. Skip rank zero
and ignore zero rows and columns. Let w(e),z(f) be the weights of
the respective lists of positions in U and V. Since each chosen
column has fewer than 2T entries and each chosen row fewer than 2S,

    sum_e w(e) <= 2r T,             sum_f z(f) <= 2r S.            (B3)

Drop the local edges with list length greater than H=L r/P.
On the X side at most 2r T/H such edges each lose fewer than
2S global swaps, and the same product bound holds on Y. Thus we
lose <=8r S T/H = 8N/L swaps and <=16N/L points. Charge these
as disagreements. If H<1 this legitimately drops all nonzeros.
Otherwise retain **the same U,J,V restricted on the outside**,
not new bases with uncontrolled list lengths. The removed endpoints
never require a public test or a location list in the reader.

### Deterministic binning: do not pay for J per pair of positions

Let h be the first power of two >= min(t,floor(H)), assuming
some entries remain. Thus 1<=h<=2H. Assign the t labels of U to
h bins such that every retained row list has O(n) occurrences
in each bin. Do the same independently for the t labels of V.
There is no need to balance the total number of labels in a bin.

Indeed with independent uniform bins, the expected sum over all
lists and bins of 2^(load) is at most e times their number of
list-bin pairs: for a list of length w<=h one bin contributes
(1+1/h)^w. Lists contain distinct labels. Fix labels in order,
minimizing this conditional expectation with fixed ties. A summand
is 2^(assigned load) times (1+1/h)^(unassigned count). These are
exact dyadics of poly(N) bit length. There are only poly(N) pairs,
so the final maximum load is O(log N)=O(n), even with correlations
between lists. Use a common padded width equal to the maximum or
one, with zero-contributing nulls.

For one color pair, iterate over pairs of bins and then pairs of
their padded positions. For bins of sizes b_i and d_j (numbers of
actual labels) the Q31 operation at this position pair costs

    poly(n) (A+B + b_i d_j)

and has <=poly(n) b_i d_j disagreements. In detail, order the local
edges of the color by their entry at that position, putting equal
labels together at consecutive oriented slots. Ignore null groups
in the test. Relabel and undo on both banks. In between, for each
one of J in this bin rectangle, use the two dyadic index-range
tests and one-bit flip or 00-to-11 swap of Q31 Section 3. Empty
groups need nothing. Pay a discrepancy of two for each omitted
full-control flip, not for ideal swaps that cancel. There are no
other labels in the tests, even though a local edge can participate
again at a different position. Every pair of true list entries
occurs exactly once. Within this color pair the ideal swaps commute,
so their multiplicities reduce to U J V. Finish the color pair
before moving to the next. Completed ideal lists remain disjoint
across bucket pairs; physical errors add by bi-invariance.

The sum of b_i d_j over **all** bin pairs is t^2, not h^2 t^2.
Including the polynomial positional padding the price per color
pair is therefore poly(n) ((A+B) H^2 + r^2). Over all color pairs,

    P H^2 = L^2 r^2/P < L r^(3/2),
    P r^2 <= L r^3,                                               (B4)

where the second inequality uses H>=1 whenever anything is printed.
Together with (B3), and summing the polynomial number of buckets,
this proves (B2). In particular no dense inverse sparsity or
ancilla for addressing a bin is assumed. The bin and positional
loops are unrolled by the generator. Binning matters: paying r^2
at every position pair instead would give a term L r^(7/2).

## 2. Passing to the endpoint

Fix rational 0<lambda<=1/8, k=floor(lambda n), l=floor(k/2),
m=floor(l/2). Under (B1) set L=2^l. For any partial matching of
rank <=2r, (B2) gives poly(n) N/2^l since

    (A+B) r^(3/2) <= 2N/2^k,        r^3 <= N/2^(2k).

Use the prefix construction of Q31 Section 4 with **this m**.
There are D=2^m regions. For each of n-m outside directions the
concatenation has price poly(n) D N/2^l and error at most
4N/D + poly(n) D N/2^l. Repair once, since both the legal word
and desired conjugate are even. This gives exact conjugates at
price poly(n) N/2^m, using 2m<=l. Apply the deterministic assembly
of Q24 Section 2, with its cited D2/D2.1 dependencies unchanged,
to d=floor(m/100) independent directions. Its price
poly(n) (N/2^d + 2^(28d) N/2^floor(m/2)) is poly(n) N/2^d.
Thus the eventual common length can be 2^floor((1-lambda/800)n).

Use all the partition scans, coordinate changes, fixed tie choices,
full verification, padding and direct fallback of Q31 Section 4.
Generation, including exact binning, uses bounded poly(N,s) work for
any fixed polynomial input bound s(n). Use the same canonical small
dimension enumeration, empty n=0 case and shortest n=1 convention
(no common length across both one-bit parities). Every tape is
correct. On qualifying endpoints all choices are table-only, so
comparison B has gap zero, also for any number of fresh calls.

For the matched two-bank allocation of Q31 Section 5 this gives

    (3/2) t + k <= min(a,c)

for t communicated bits. In particular any wire order with total
span <= (1/6-epsilon)n^2 suffices for fixed 0<epsilon<1/6:
take rational 0<lambda<=min(epsilon,1/8). Failure at every prefix
would give (3/2) sum_j t_j > floor(n^2/4) - (n-1)k, impossible
eventually. The corresponding consecutive-triples coefficient is
1/12 minus any fixed positive slack. For the conjugate-only route
of Q31 Section 5, use (B2) directly after orienting once; a protocol
for H with the suffix property of chunks needs 3t+k<=min(a,c).
These are not bounds on the number of internal gates.

## 3. Audit of Q31 as supplied

* Lines 51-99: (31.2) holds for any independent row and column
  choices; restriction to a row basis is injective on the column
  space. The occurrence argument counts a label at most once out
  and once in at each vertex, including reversed edges and loops.
  Greedy coloring acts on directed copies but forbids a shared
  endpoint of either role. Only after completing the positions
  do the operations reduce to the actual disjoint swaps.
* Lines 103-146: index ranges are in pair units for nonloops.
  One bank's spare for an arbitrary relabeling may be dirty, but
  it is restored before the orientation operations. Singleton
  rectangles can require full controls; omission and addition of
  point errors handles them even if a temporary list is odd.
  The resulting r^4 term in (31.4) is necessary in that accounting.
* Lines 150-199: (31.5) follows by averaging separately for each
  i. Restricting the output, translating, and complementing an
  input rectangle gives rank <=2r. In fact for a prefix contained
  in the first bank (m<=a in the stated regime) both masks are
  first-bank restrictions and rank <=r suffices. For each good
  target label its pullback is exact; one bad label spoils at
  most one pair with at most four points in the union of the
  images. Ideal restricted conjugates multiply to the desired C_b
  because b does not change the prefix. Neither disjoint temporary
  regions nor commuting erroneous factors are needed.
* Lines 201-252: the assembly arithmetic and rank/communication
  conversion check out at Q24's stated interface. For deterministic
  scanning one can simply use the first partition pair passing
  (31.1); the promised prefix and suffix coordinate permutations
  are undone in the appropriate order. A whole conjugate includes
  both directions, so the two factorwise orientation masks there
  are important. Q31's stated quadratic span coefficient and its
  consecutive-triples corollary follow with the advertised slack.

**Limit.** (B2) is a tradeoff, not a pure r^(3/2) exact synthesis
bound without the L and N/L terms. For instance optimizing L gives
an order sqrt(N ((A+B)r^(3/2)+r^3)) bound up to polynomial factors
in the nontrivial range. The improvement in the qualifying exponent
is real even after paying for all the discarded points. A suitable
partition need not be supplied but is still required to exist;
there is no unrestricted polynomial-size theorem here.
