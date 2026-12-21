# Q143. Exactly aligned laws on bounded sets of records

21 December 2026. **Author proofs, not a general compiler.**
[Contract](plan.md), [Q138](rectangle-charts.md),
[Q141](prefix-laws.md), [Q142](frequency-transport.md).
Here a record is an input together with the specified output.
We can generate a common family of **exact** laws on the paths
of any fixed number of records, using only the two endpoint
tables at the selected records (identity and P). They can share
arbitrarily many prescribed low-order gate statistics without
coming from a law on one common program. We give both the
construction and a precise limitation on the proposed use of
the Q141 linear system. There is no assumption.

## 1. Statement

Use N=2^n, any fixed k>=1, and positive n-wire NOT/CNOT/Toffoli
words (distinct wires, rightmost gate first). Use blank slots
to synchronize gate positions, not as printed alphabet symbols.
Let r>=0 be polynomially bounded in n. For all sufficiently
large n construct a distribution of blocks of length poly_k(n)
with the following properties in deterministic poly_k(N,r) work:

* Each block sends **any ordered k-tuple of distinct points**
  to a uniform ordered k-tuple of distinct points. This is
  equality of rational laws, not an asymptotic mixing estimate.
  The list of blocks and its rational weights have polynomial
  size in N at fixed k.
* Form a program of r+2 independent blocks. For every permutation
  P (no short description needed) and every tuple of <=k distinct
  starting points, condition the program on sending the tuple
  to its prescribed P-images. This is a genuine distribution
  on programs for that tuple, with a bounded polynomial-size
  probability graph. Under every such conditional law the
  marginal of any <=r gate positions is **exactly the same**
  as before conditioning, independent of P and the input tuple.
* Moreover all single-time prefix transition matrices of these
  conditional laws, even with <=r gate values specified, project
  consistently to smaller tuples. They solve Q141 Section 4
  simultaneously on all tuple spaces through order k. Explicit
  tables for those equations cost polynomial in N when
  r=O(n/log(n+2)). The conditional laws on *whole programs*
  are not asserted to project consistently.

Consequently even the strengthened marginal system cannot force
the gate statistics of an arbitrary solution to carry the
desired signal, for these padded lengths. A method that uses
a special solution, uses P in selecting its solution, or couples
multiple times beyond the indicated constraints remains possible.
The system actually has exact solutions from genuine words on
the target class. The result is not about the correctness of
all feasible solutions separately for all shorter schedules.

## 2. Short blocks with small tuple error

Let a=floor(n/2), b=n-a, j=2k and B=(N)_j the number of ordered
distinct j-tuples. Use row-image matrices U_g on these tuples,
so they multiply in chronological order. Let J be the B by B
uniform transition matrix. We first construct a short product
of explicitly enumerable independent choices with mean matrix
within epsilon/2 of J in Frobenius norm, for epsilon=1/(16B^6).

Modify Q138 Section 3 as follows. In each shear use **one**
projection to w=ceil(log2(128 j^2)) bits followed by one table.
On input (x,y) of widths a,b use the sequence

    y' = y + H_1(x),   x' = x + H_2(y'),   y'' = y' + H_3(x').

All additions here are bitwise. Each projection is uniform among
full-rank w-row binary matrices on its source half; enumerate
these and all tables from w bits to the other half. There are
only 2^O_k(n) choices, with constant w at fixed k. Extend
the rows to a basis, perform that linear change, add the table
by equality-controlled flips and undo the change. There is a
spare outside the controls and target for large n. This uses
poly_k(n) positive gates, by elimination and the controlled
flip rule of Q24. Each list has a public maximum padded length.

On a fixed list of <=j distinct arguments a colliding projection
has probability at most binom(j,2) 2^(-w), by symmetry of its
kernel on nonzero differences. Otherwise the table answers are
independent uniform. For the three ideal random functions, the
intermediate y' list is distinct except with probability
<=binom(j,2) 2^(-b): equal x's had unequal y's. Then x' is iid
uniform and has a collision with probability <=binom(j,2) 2^(-a).
Conditional on no collisions the x' tuple is uniform distinct
and y'' iid uniform independently. Removing the conditioning
that the target's x' halves are distinct costs at most another
binom(j,2) 2^(-a) in TV. Replace the three ideal functions in
order, considering only distinct arguments in each realized call.
Overall TV from the uniform tuple is <=

    binom(j,2) (3 * 2^(-w) + 2^(-b) + 2 * 2^(-a)) < 1/4

eventually, on every starting tuple. The mean is doubly stochastic,
and TV contracts by at least a factor two per three-shear block
since any two rows are within 1/2. This follows by cancelling
common mass before multiplying and bounding the distance of
the two remaining mixtures. Thus t=O(log B) independent blocks
give TV <=2^(-t) per row; take 2 sqrt(B) 2^(-t)<=epsilon/2.
No comparison on general permutations has been inferred from
these tuple estimates.

Draw L=ceil(4B/epsilon^2) independent products with that law.
The expected squared Frobenius error of their average from J
is at most B/L+epsilon^2/4, using ||U_g||_F^2=B. Fix products
one by one and choices within them in order of least conditional
expectation. In the expansion of the squared norm, diagonal
terms are constant and cross terms only need the mean matrices
of independent products. The current partly fixed product
has mean the fixed prefix times the product of the remaining
mean matrices. All choices, matrices, denominators and numbers
of computations have polynomial bit cost in N. We obtain a
list with uniform empirical law nu such that

    ||E_nu U_g - J||_F <= epsilon.                               (143.1)

## 3. Making the law exact without enumerating the group

On the entire symmetric group with uniform measure u let F_m
be the real span of all coefficients [g(x)=y] for ordered
m-tuples x,y of distinct points. These spaces include constants
by summation. Lower orders lie in higher ones by completing
arguments and summing outputs. Products of two members of F_k
belong to F_(2k): conflicting pairs give zero, otherwise merge
the assignments to at most 2k distinct points.

Two elementary bounds, with the L2 norm under u, are

    ||f||_infinity <= B ||f||_2,     |E_nu f-E_u f| <= B epsilon ||f||_2
                              for f in F_(2k).                   (143.2)

For the first, the sum of squares of any orthonormal basis at
a point is constant by translation invariance and equals the
dimension, at most B^2. Apply Cauchy-Schwarz. For the second,
right multiplication of a function's argument by g acts on
the tuple indicators by permuting the input index x. In detail,
[h g(x)=y]=[h(g(x))=y] in ordinary function composition.
The map from B copies of the input-index space to F_(2k)
sending the corresponding basis vectors to the indicators is
surjective and intertwines the orthogonal actions (using column
permutation matrices, the transposes of the row-image matrices).
On the orthogonal complement of its kernel it is an isomorphism
L. Replace L by L (L^* L)^(-1/2): L^* L commutes with the
action, so this is an isometric intertwiner. All spaces here
are for the proof, not data of the algorithm. It follows that
averaging these translates under nu minus u has operator norm
at most ||E_nu U_g-J||_op<=epsilon, by the direct sum bound.
Evaluate at identity and use the first inequality of (143.2).
We never need a lower bound on singular values of an explicitly
chosen redundant basis.

For f in F_k, apply this to f^2 and use
||f^2||_2 <= ||f||_infinity ||f||_2. Thus

    |E_nu f^2-||f||_2^2| <= B^2 epsilon ||f||_2^2.

In particular the empirical inner product is positive definite
on F_k. Find h in F_k satisfying

    E_nu h f = E_nu f - E_u f           for every f in F_k.      (143.3)

The equations in the indicator generators use only the selected
list and the uniform target 1/(N)_k for each indicator. Solve by
rational elimination; dependent generators are allowed. The
positive definiteness just proved implies consistency and
uniqueness as a function. A solution has polynomial bit size by
the determinant bound after clearing denominators. With f=h,
(143.2) gives ||h||_2 <= B epsilon/(1-B^2 epsilon), so
||h||_infinity <= B^2 epsilon/(1-B^2 epsilon)<1.

Use weights (1-h(g))/L on list entries. They are positive, sum
to one and are exact on F_k, by (143.3) including constants.
This is the promised tuple law. The proof uses the full symmetric
group as a *reference* measure only: all the list words are even
at n>=4. No contradiction with parity is possible at fixed k
and large n. Rational weights describe a probability graph for
exact calculations; we do not promise arbitrary rational draws
from a bounded number of fair bits with no failure event.

## 4. Prefix projections and their precise limitation

Let X be a fixed ordered tuple of l<=k distinct inputs. Condition
the r+2 independent blocks on the event E_X that the final tuple
is P(X). Its probability is 1/(N)_l because even one independent
untouched block sends any incoming tuple to uniform, which all
later fixed permutations preserve. After specifying <=r gate
values of positive original probability, at least two blocks
are untouched and the same probability holds. Thus all these
gate marginals stay unchanged. Conditional sampling as a rational
graph is easy: keep the current tuple at block boundaries and
weight each next block by its original probability times the
backward probability of reaching P(X) after that step. Compute
by finite sums, drop unreachable states. The probability of
each accepted complete path is the original probability divided
by Pr(E_X), by telescoping. This construction is polynomial for
fixed k and polynomial r.

At any gate boundary at most one block is cut in its interior.
At least one untouched **whole** block therefore remains before
or after it, conditional on the specified positions. If there is
one after, the distribution of the prefix is the ordinary law
under the gate specifications alone: the final event has the
same probability for every prefix, by the free block in the
suffix. This remains true inside a partly exposed block, since
we can first fix all other blocks. If a whole free block lies
before, use the inverse suffix from P(X) instead, by the same
argument. When both apply the tuple is uniform. In either
description one distribution of permutations, not depending
on X, acts on X (or on P(X)). Consequently the single-time
laws form doubly stochastic matrices on tuples and project
consistently under deleting or reordering records. The gate
probability of a specification is also common. Multiply each
conditional transition matrix by that probability for the
scaled X_(i,S) in Q141. The consistency equations for adding
a prescribed gate, and the step equation when it is fixed,
follow from the actual conditional path law for that X.

These same gate marginals work for **every** P, even tables
outside the short program class. For example, take any fixed
polynomial length bound large enough to hold these blocks.
There are at most 2^poly(n) words and vastly more even tables;
not all the feasible tables can be achieved by one such word.
On valid short inputs, a deterministic algorithm that uses
*only* the common gate marginals of this particular feasible
choice to build a single signed experiment gets the same graph
for identity and a NOT. It cannot satisfy (142.1) for both:
the true image for one is a wrong image for the other. The
same conflict holds for the bit score in Q141. This point
about a solution-independent guarantee does not rule out
purposeful selection using P, several schedules, or constraints
on how the correlations across times are generated.

## 5. A positive pricing baseline, and its cost

For fixed k use the design of order k+1 instead. Pick a uniform
k-subset of input points and sample the word law conditioned on
agreement with P on the subset. The list is public; no witness
is required. For each x the probability of inclusion is k/N.
Off the subset, conditional on its choice, the image of x is
uniform outside the prescribed k images. Averaging over the
subsets gives the row-image expectation

    M = (k/(N-1)) P + (1-k/(N-1)) J1,

where J1 has entries 1/N. Indeed the diagonal in target coordinates
has probability k/N+1/N=(k+1)/N, and the other entries are
equal by symmetry. Thus the public positive list already has
a small bias, and two signed terms, using the unconditioned
law for J1, represent P exactly with mass 2(N-1)/k-1. For a
fixed k this is order N, far above the allowed Q142 mass.
The calculation does not justify growing k with polynomial
cost, and copying the chosen sample would not give whole-word
comparison. A productive next step must use more than the
ability to condition a short law at constantly many points.

## 6. When to compress the dictionary

The [two-execution construction](discovery-resume/moment-dictionary.md)
suggests compressing a path graph to an explicit polynomial list of
short words before fitting signed weights. This can be exact for
the second moments. There is a significant order-of-operations
constraint on using that procedure for Q142.

For **any fixed polynomial** bound N^C on the number of dictionary
entries chosen without P, for all large n some polynomial-length
positive endpoint cannot pass (142.1) using those entries, **even
with arbitrary target-dependent signed weights** of total absolute
value <=1. Indeed, put a=ceil(sqrt(N)) and use the exact design
above at any fixed integer k>2C+2. For any one fixed permutation
Q, the number Z of agreements of a design draw P with Q satisfies

    E (Z)_k = (N)_k / (N)_k = 1.

This counts ordered tuples of distinct agreeing points. Thus
Pr[Z>=a]<=1/(a)_k, and summing over the list gives o(1). The
same bound works for a random list independent of P, averaged
over both choices, so some P has success probability o(1) over
that list draw. Yet the sum over x of the required signed true
masses is >=N/W>=N^(1/2+eta). It is bounded above by the largest
agreement count when the total absolute weight is <=1. This is
a contradiction on every list for which all counts are <a.
The source length here is polynomial in n **with degree independent
of the fixed k**: each three-shear block uses a constant depending
on k times O(n^2) gates, and O_k(n) blocks suffice. For instance
the same upper bound n^4 eventually works for every fixed C.

This is not a restriction on a controlled acyclic graph with
exponentially many paths, even if its graph structure is fixed:
weights that depend on P *before* compression can change the
actual surviving paths. Nor is it a bound on a dictionary chosen
after inspecting P. In particular it directs future use of the
two-execution fit toward target-dependent transition choices
before pruning, not just toward fitting different coefficients
on a single fixed polynomial dictionary.

## 7. Finite checks

Checkout 146675c with the experiment delta, standard library
Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_tuple_laws.py

[Script](check_tuple_laws.py), [raw counts](tuple-laws-results.json).
On four points nonuniform starting weights on all 24 permutations
were corrected exactly by (143.3) at orders one and two. The
two indicator matrices have ranks 10 and 23; all 16 and 144
entries respectively needed correction. For a separate small
test take the 56 affine maps x -> a x+b on the field of eight
elements with a nonzero, a sharply two-transitive menu. These
are affine bit maps using NOT/CNOT; one menu position now means
a whole map. The target is a 3-cycle, outside that menu group.
For three positions and one observed letter, all 56 ordered
input pairs have conditioned paths. The script checks all 18,816
single-time conditional distributions and consistency of the
2,688 one-record projections. No common word over this *menu*
exists by closure. These examples test the identities, not the
general construction time or a comparison algorithm.
