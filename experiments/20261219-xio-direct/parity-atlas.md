# Q4. Parity witnesses and linear reconstruction, including dense summands

19 December 2026. **Author proof, restricted, unconditional.** Builds on
[Q2](local-graphs.md) and [Q3](sliced-graphs.md). The target, finite
exceptions, literal length and gap are the same as in Q3. The new
point is that intermediate systems can be extremely far from graphs:
even nonrecords can have exponentially many witnesses. It suffices to
learn a binary linear combination by elimination. In particular we need
not recover a hidden circuit's actual assignment to each witness.

## 1. Sufficient condition

Keep D, lambda, eta, a, eps, and the proposed trees of Q3. Put
u=floor(a n). On each leaf independently, permit a list of at most
2^u systems. Each system C is a conjunction of polynomially many
Boolean tests on at most D affine forms each of x,y and u extra bits z.
For fewer witness bits fix unused bits to zero by equations. The tests
may include arbitrary constants. The deterministic list rule must be
computable from the endpoint table and public parameters in poly(N,s)
time. Include lists computed by Q3 as a special case. Require the exact
identity on all pairs matching the leaf path

    1[y=pi(x)] = XOR_C alpha_C (XOR_{z in {0,1}^u} C(x,y,z)),       (4.1)

for some bits alpha_C. The right side counts multiplicity, not existence.
Individual C are not required to hold anywhere on the true graph.
This is also meaningful for a single leaf, i.e. lambda=1.

For every list proposed from the table, compute each column on all pairs
on its leaf by enumeration. Solve for the coefficients by elimination,
with fixed pivots and free coefficients zero, and check (4.1) exactly.
Thus finding a successful representation among proposed lists is
polynomial in N,s. No sparse regression, choice of witness, or encoding
of the matrix of all pairs is needed in the output. The length bound
depends on the list **used** after elimination. Larger polynomial-in-N
lists may be tried when that canonical solution has <=2^u nonzero
coefficients. The existence of some sparse solution on a larger list is
not the condition in that variant.

## 2. What the routing actually asks for

Use Q3's simultaneous rank construction on the actual graph only, not
on the individual terms. For all needed transition queries the external
address and tag specify e coordinates with at most K matching records
of the true graph. At an endpoint all n coordinates of one half are
specified. P7 section 3 recovers labels by a polynomial number in n
(at constant K) of the following queries on one such matching set:

    XOR of a Boolean filter H(x,y) over the matching records.

The deletion filter retains both slots below M-2. On b bits the last
two slots coincide with the pattern of ones on the first b-1 bits,
so retention has degree at most b-1 over F_2. Two sides cost <=2b.
The other filters are products of prescribed pattern bits or their
complements on at most 2K+O(1) coordinates, and optionally a single
input, output or pile bit. All such bits are affine before multiplication.
Hence the degree of the entire filter is at most

    L = 2b + 2K + 10.

The endpoints can also recover all needed bits by single-coordinate
parities on the unique matching record without deletions. The comparisons
of proposals, rank checks, endpoint ordering and sweep controls happen
**after** these parities. They are not inside H. In particular no
ordering or bounded-multiplicity argument is applied to a system C.

Substitute (4.1) in a query. Distribute the finite XOR across leaves,
systems and all assignments. The resulting task per leaf and retained
system is parity of H over all triples (x,y,z) satisfying the path,
specified bits and C. The equality uses only distributivity in F_2.
It is valid even if different systems have the same valid assignments,
or one has no valid triples.

## 3. Large free completions can be omitted

After solving the path and specification constraints, there are at most
n'=n-l+t+u free bits including the witnesses, where l is leaf depth
and t is Q3's fixed rank slack. Apply Q2 sections 2 and 3 with n' in
the size bounds and g=floor(n'/(8D^2)). No bounded-fiber promise is
made here. The large batch case is unchanged. For the all-small case,
replace the terminal rule when all remaining tests are tautologies:

* If the number r of free bits is at most L, enumerate all of them.
* If r>L, output zero contribution without allocating suffix codes.

Indeed, at a fixed external input and a fixed prefix of choices,
the completions are an affine flat of dimension r in the triple
variables. H there is a polynomial of degree at most L on the r
free bits. The sum of any monomial missing one bit is zero in F_2,
by pairing the two values of that bit. Every monomial misses one when
r>L. This argument works if the projection on (x,y) has collisions;
the witness multiplicities are supposed to be counted. In particular it
works for H=1. The equality case r=L cannot simply be discarded.

The small-stage choices use <=D^2 g <= n'/8 bits. Since
L <= a n/2 + 2K+10 and n'>=lambda n, even with L further bits the total
is below n'-floor(4 eta n') eventually. The other paths satisfy the same
bound by Q2. Use zero unused suffixes as before, include exactly one copy
of H per contributing assignment, and treat discarded branches as zero
for every slot. Evaluating H itself uses O(log n) extra depth by balanced
products of affine bits. Derandomized order selection is unchanged:
all states needed during compilation are indexed by O(n) bits per
leaf/system/query. Intermediate outputs need not fit any semantic graph.

The total slot count per fixed query format and tag, before 2^o(n) depth
overhead, is bounded by

    sum_leaves 2^u 2^(n-l+t+u+1-4 eta lambda n)
       <= 2^(n+t+1-2a n).

Use the linear-cost parity combiner of P7 section 3. The polynomial
number of filters and the selection circuitry on their results cost
only polynomial overhead for fixed K. Thus B<=2^((1-7a/4)n) eventually,
allowing o(n) losses. With M=2^floor(a n/4) and h=b+ceil(a n/8),
the P7 terms M^5 B and M 2^h B fit with at least a/2 exponent
saving up to lower-order terms; the repair term has saving a/8.
Exactly the same padding, connected choices of chart coordinates,
reversible implementation and overflow convention as Q3 therefore give
the stated eps=a/100. This uses the **true** bounded lists after
all cancellations and no spurious event in a sweep. Fixed order choices
throughout depend only on the common endpoint, not on the input spelling.

## 4. A concrete automatic dictionary

For any given system C we may also test whether its witness parity,
multiplied by an unknown polynomial of degree <=v on x,y, suffices on
a leaf. For each squarefree monomial through degree v, add the same C
with the extra unit tests that all the variables of the monomial are
one. The constant monomial requires no extra tests. Membership in (4.1)
is exactly the existence of the polynomial, and elimination determines
one. The list count is sum_{j<=v} binom(2n,j); for instance choose any
sufficiently small fixed positive rho with
rho log2(2 exp(1)/rho)<a, v=floor(rho n). This stays within the list
bound eventually. The same trick permits monomials in the witness bits
inside the parity if the actual list cap is respected.

For a simple nontrivial instance take an n-wire toggle with r controls,
3<=r<=v, one spare wire, and no slicing. Write H0 for all other
coordinates unchanged, and T for the target input/output difference.
Use two given local cores, H0 AND (T=0) and H0. Use the first as-is,
the second with the above monomial dictionary through v-1 on the
other input bits plus all degree-v monomials if the cap permits. More
simply decrease v by one if necessary to fit the extra core. The graph
indicator is the first core XOR H0 times the product of the r controls.
Elimination can find a representation without knowing the subset of
controls. Q2 with D=2 and no slices cannot define this by conjunction
alone. In this example z is pinned to zero. Replacing the AND term by
any learned low-degree polynomial gives the same conclusion within
the cap, when the permutation is in the input model.

**Limitation.** The computational bottleneck for a general application
is a suitable proposed family of local systems. The input execution
trace itself is both spelling-dependent and potentially much longer
than u. Neither obstacle is resolved by the parity calculation. The
lemma gives no general-purpose way to generate that family.
