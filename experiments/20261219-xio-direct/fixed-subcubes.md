# Q32. One fixed subspace per direction suffices

20 December 2026. **Author proof, general reduction and unconditional
restricted applications.** This uses [December B](plan.md), not a
uniform word law. Unlike [Q21](balanced-pool.md), the compiler can now
**choose which input coordinates remain live**. No average over random
affine subspaces is needed. It suffices to handle cosets of one selected
space on the forward side, and of a second selected space on the inverse
side. Unlike [Q31](bank-routing.md), different scalar output bits may
use completely different partitions, even on different cosets. The two
criteria are alternatives. Neither follows here for all short spellings.

## 1. Interface

Fix a rational 0<eta<1/8; N=2^n. Let P be the table of a positive
n-wire NOT/CNOT/Toffoli word of length bounded by any fixed polynomial
s(n), rightmost first. Work in each direction P and P^(-1). Select
a subspace S of dimension z <= floor((1/2-eta)n), independently in
the two directions. Fix linear coordinates on S and a complementary
space. For each of its 2^(n-z) cosets and n scalar output coordinates,
use a whole-product five-state program on the z remaining bits,
the same convention as [Q29](shift-bit.md). It suffices to have the
following deterministic table-only property:

    Sum of lengths plus number of programs in each direction
       <= poly(n) 2^((1-eta)n).                                   (32.1)

Both the spaces and all programs must be computable from P alone
in bounded poly(N,s) work, including any search and tie breaking. One
can check every program on all its inputs. Ordinary full lookups on a
fraction <=2^(-eta n) of the cosets are allowed in (32.1). There is
no restriction on the description used to produce the common table.
For example one may take z slightly below n/2 with an absolute saving
of eta n in each slice price. Smaller z work too as long as (32.1)
is met. The live bits need not be the same for the inverse.

**Claim.** On qualifying endpoints the compiler produces the identical
entire positive word for every spelling, including unequal lengths,
hence zero gap for every number of fresh calls with both spellings
known. The eventual public length is 2^floor((1-eta/64)n) gates on
the same n wires. Generation uses bounded poly(N,s) time and space.
The usual exact fallback and finite convention apply. A separate
version with a private comparable scalar compiler is given in Section 5;
neither version assumes the missing algorithm.

## 2. Affine maps preserving the chosen live directions

Use the routing in publisher/charts-v1.md, P7 Sections 3-6, uncommitted
campaign/xio-pairing-free-20261219 base 1172f72 in the [plan](plan.md).
SHA-256 rechecked:
cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.
Use only the deterministic combinatorics there. We replace its Section 4
choice of maps, numerical parameters and label task. There is no
imported private comparison. Put

    b=floor(eta n/16), M=2^b, m=n-b, h=floor((m-1)/2),
    l=b+ceil(b/2), l1=floor(l/2), l2=l-l1, d=ceil(128/eta), K=2^d.

For sufficiently large n both l1 and l2 fit in b and
h-z>=eta n/2 on both sides. Let a=A x and v=D P(x) be affine
coordinates. In the first m positions, V_A is the span of the **last**
h coordinate vectors and V_D of the **first** h. We require that
the linear part of each map takes the corresponding S into its V.
With respect to the chosen domain bases, take the z column images
of S independently uniform in V, all other columns independently
uniform in the full n-space, and independent uniform biases. Use the
unconditioned draw for expectations. For each map first require
independent S columns in V, then complete in the full space. The
first success probability is at least 1-2^(z-h) by a union bound
on nonzero combinations. The second is at least the product of
(1-2^(-j)) over j>=1, at least 1/4 by separating the first term
and summing the remaining deficits. Thus the joint probability is
at least 1/32 eventually. Use this last bound throughout.

At boundary i=0,...,m fix the bucket by v[1..i] and a[i+1..m].
Use as tag the first l1 bits of a's last b bits and first l2 bits
of v's last b bits, concatenated. Its first b bits specify c in
[0,M). Use tag then x for the order. The common address at step
i -> i+1 uses v[1..i] and a[i+2..m]. A critical property is that
when either supplied prefix of v or suffix of a has length >=h
it contains **all** the positions of that side's V.

### Bucket variance

Fix a bucket and one aligned dyadic interval I of coarse values.
Let u=|I|, e=m+log2(M/u), p=2^(-e)=u/N. Each record qualifies
with probability p by the biases. Two different records qualify
with probability p times the probability their differences vanish
on the e specified bits. A difference outside S has uniform image
in the full space, because it uses a fresh unrestricted column
combination. A nonzero difference inside S has uniform image in V.
If the two differences are outside their respective S the joint
probability is exactly p^2.

There are at most 2 N 2^z exceptional ordered pairs, using the
larger z here and below, by bijectivity of P. Even when **both**
differences use their restricted spaces, the two main address pieces
have at least h positions altogether in their V's: one of the
pieces has length >=h. Unrestricted columns do at least as well.
Hence every exceptional pair contributes at most p 2^(-h).
Writing X for the count, this gives

    E (X-u)^2 <= u + 2 u 2^(z-h) <= 3u.                            (32.2)

Sum these squares over boundaries, buckets and all dyadic intervals
including the whole range; call the sum W. Then E W <= W0 with
W0=3(m+1)(b+1)N. The small number of exceptional differences is
essential. A uniform pair bound over all differences is unnecessary.

### Ties

At a transition the common address and whole tag specify
e'=m-1+l bits. Let Z count ordered (d+1)-tuples sharing them at
one step, with the d differences to their first record independent
on the input and also on the output. Sum over steps. For a fixed
tuple expose the two linear maps on its successive differences.
The following bounds hold conditional on any preceding exposed
values of nonzero probability.

* A next difference outside S plus the span of previous differences
  has uniform image on the full space conditional on earlier values.
  One may add a map vanishing on that span and S with arbitrary
  prescribed value on the new vector. With both differences of
  this kind the new constraint costs probability 2^(-e').
* Otherwise there are at most 2 * 2^(z+d) choices of the next
  record, again by bijectivity. Each difference is still outside
  its own previous span. The conditional image is at least uniform
  on a coset of V in the following sense: all translations by V
  preserve its law, by adding a linear map to V vanishing on the
  previous span. Consequently imposing the new constraints costs
  at most 2^(-h) by the longer main piece. The two maps are
  independent given their earlier values. Inconsistent constraints
  only decrease the bound.

For each fixed prefix of the tuple, sum these extension bounds over
possible next records, then iterate. It follows that

    E Z <= m N (N 2^(-e') + 2^(1+z+d-h))^d = o(1).                (32.3)

Indeed the first term inside the parentheses is 2^(1-ceil(b/2)),
and the second decays faster for fixed d. If any address and tag
hold more than K records, greedily choose a tuple: after j<d
steps at most 2 times 2^j records are forbidden by the two current
affine spans. Thus Z=0 gives the desired bound everywhere.

### Deterministic choice

Minimize by conditional expectations the objective

    [either map singular] + W/(128 W0) + Z.

Its expectation is strictly below one by the 1/32 bound and (32.3).
Choose the S columns first on each side, then its complement, then
the bias; enumerate the candidates for each whole vector. Given the
prefix, invertibility has probability zero for a dependent prefix,
otherwise the product of the remaining factors above. Expand W
into single and pair indicators and constants. Each such event and
each counted tuple event is a system of **linear** equations on
the remaining free binary entries and biases. Its probability is
zero or two to minus the rank by elimination, with the specified
zero positions of restricted columns already fixed. All sums use
polynomial bit lengths in N and at most N^O(d) work. Fix first
minimizers. This gives invertible maps, W<=128 W0 and Z=0, without
searching all affine bases or drawing until a trial succeeds.

## 3. Candidate labels from fixed cosets

At each step at least one main address piece has length >=h. Use
that side, forward for a and inverse for v. At the two end sorts
use the corresponding side with all m main bits supplied. In an
end comparison particular low slot labels are constants. Given
a selected side, enumerate every coset of its S. A point there is
x0+E z' in original coordinates, with the columns of E a basis of S.
Its image in the side chart on the h specified V positions determines
z' uniquely if consistent: the h by z matrix has full column rank.
Use a fixed linear left inverse on the difference from the coset base.
The candidate point is now affine in the supplied address bits.
Test all given bits, including unused consistency equations. This is
valid even on an inconsistent proposal since it is filtered out.

Use that coset's bit programs on these affine z' substitutions.
Substituting each bit by an XOR of n literals costs polynomial overhead
with the whole-product convention. The other side's chart bits can
then be computed by fixed affine functions of the program answers.
Check the full common address, tag and deletion rules, and compute
any additional small literal tests on original coordinates for
the P7 decoder. A record is proposed by **exactly one** coset.
The cost summed over all candidate slots for a single query is thus

    B_lab <= poly(n) 2^((1-eta)n)                                    (32.4)

by (32.1). No 2^(h-z) copies of these tables are required. The extra
h-z bits are consistency checks. The bit programs can be reused for
different tags and pinned patterns by substitution, charging every
physical copy. At either sort the same enumeration applies to a
specified slot; alternatively its actual coset can be selected by
the same checks.

## 4. Literal routing and cost

Here are the P7 interface checks. For any one of the bounded K labels,
filter by at most K-1 original coordinates, compute parities and test
for a singleton using all further projections of at most K coordinates.
Indeed a nonempty symmetric difference from a singleton has size at
most K+1 and a point can be isolated on <=K coordinates. Deduplicate
and rank the accepted candidates in original order. These operations
cost poly(n) B_lab at fixed K: a long XOR uses a common double swap
as the true element and a final conversion; balanced logical tests
of polynomially many bits use the commutator rule. At most K ranks,
four pile-bit combinations and 2^l tags per step each request a
fixed even permutation of two M-slot piles, costing O(M) controlled
triples. Offsets per bucket are handled by poly(n) mixed flips
and pairs of the fully controlled odd swaps, costing poly(n) N/M.
The two M-slot endpoint sorts use the P7 insertion counter with
three temporary pins enumerated over all eight patterns, at price
poly(n) M^5 B_lab. No scratch bit is initialized.

For the balance check the maximal initial-segment discrepancy at
a bucket before deletion has square at most b+1 times its contribution
to W, by dyadic decomposition. The two reserve slots on either side
remove at most 4N/M records globally. Cauchy-Schwarz, with at most
(m+1)N/M buckets, bounds the sum of discrepancies plus one per
bucket by poly(n) N/sqrt(M). The P7 Section 5 sweep uses at most
twice the discrepancy plus six bad positions per incoming or outgoing
pile. It uses no further randomness of the charts. Compute and append
the exact even correction on this many points as in [Q24](orbit-copies.md).
The total price before padding is therefore

    poly(n)( N/sqrt(M) + M^5 B_lab + M 2^l B_lab )
          <= 2^((1-eta/32)n+o(n)).

This leaves room for the declared length with six surplus gates.
Verify on all N inputs. For n>=2 take the maximum with s(n)+6,
padding by NOT pairs and the five-letter identity for odd surplus.
Use the padded original on verification or price failure outside the
class. Before fixed finite dimensional cutoffs use canonical shortest
enumeration. At n=0 emit empty and at n=1 respect the unavoidable
parity exception. All decisions for qualifying endpoints are functions
of the common table. This proves Section 1.

## 5. Private bit programs instead

If the S choices, coordinates, budgets and successful charts are
common table functions, (32.1) may instead use private bit programs.
For example fix public per-coset lengths summing to (32.1) and use
independent generation. Require a negligible-in-N gap at enlarged
nonuniform poly(N) sizes on each complete candidate for the two
induced equivalent inputs, including both spellings, and aggregate
honest verification failure probability rho negligible in N. Use
the verifier and direct fallback above. Preallocate one generation
per direction, coordinate and coset, **not** per physical occurrence.
Replacing the entire collection once costs at most

    2 rho + sum of the individual gaps.

Indeed the pre-fallback composition is common public postprocessing
with the correct common table for the final repair; define a fixed
dummy on verification failure there. For each individual hybrid the
other program calls are independently generated using both given
descriptions. Polynomially many full fresh words multiply this bound
by their number, with a single enlarged size covering all generation,
data and postprocessing. This is a sufficient *task*, not a new
premise. No random slice or conditioned comparison is necessary.

## 6. Different partitions on every scalar bit

For a deterministic application take z=floor((1/2-eta)n). For each
of the two chosen spaces and each coset separately, consider the n
scalar bits on z inputs. For one such bit one may try every split of
the z coordinates into two sets of sizes p and z-p (here p is an
integer, not the probability in Section 2). A bit matrix of binary
rank R on this split costs

    poly(n) R (2^p + 2^(z-p))

by deterministic rank factorization, two independent lookups per
product, an AND, then one XOR of the products. The zero matrix
uses a constant. For example

    log2(max(1,R)) <= min(p,z-p) - eta n                          (32.5)

suffices everywhere. The splits need not agree across bits, cosets
or orientations. One may even try all nonzero scalar linear
combinations of the n bits and use any n independent successful
masks, by elimination, separately on each coset. Recover the desired
bits by XOR. Additional costly slices can be tabulated under (32.1).
Try every coordinate subset as S in each direction or any bounded
poly(N) list, choosing the least cost with fixed ties. These are all
bounded poly(N) tests including literal verification and printing.

In particular suppose each output bit of each direction (or a basis
of their linear combinations) separately admits a two-party protocol
across a balanced partition of its n input bits, with at most
(1/4-epsilon)n bits of worst-case communication, for fixed rational
0<epsilon<1/4. **No common partition or protocol is required.**
Each scalar communication matrix has binary rank <=2^((1/4-epsilon)n)
by its disjoint transcript rectangles. Take eta=epsilon/4. A single
z-subset in the given direction retains at least z/2-eta n positions
from each side of every one of the n chosen partitions, for all
sufficiently large n. For example its count in a fixed side under
uniform sampling without replacement has an exponential tail, as
is also seen by first selecting independently with probability z/n
and then conditioning on the size z (a mode of probability >=1/(n+1)).
The deviation by eta n from the mean up to rounding is exponentially
unlikely by the ordinary bounded-sum tail, so the union over 2n sides
is harmless. Explicitly for a centered Bernoulli variable X and
|t|<=1, E exp(tX)<=1+t^2 by expanding the series on [-1,1].
Use t=+/-eta/4 in the product and Markov's inequality at eta n/2
deviation. The compiler tests all subsets without knowing those
partitions. Restricting other inputs only takes a submatrix; the
resulting ranks meet (32.5), since
z/2-2 eta n >= (1/4-epsilon)n eventually. Repeat independently for the
inverse. This also applies if the protocols hold only after some
subcube restrictions, provided the actual coset tests and cost pass.

**Limit.** A general short reversible circuit need not have any known
such partition. The theorem reduces the required private or table-only
work to chosen subcubes; it does not produce short comparable programs
on those subcubes in general.
