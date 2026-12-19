# Q3. An adaptive mixed-address extension of Q2

19 December 2026. **Author proof, restricted, unconditional.** Depends on
[Q2](local-graphs.md) and its P7 routing reference. In Q2 the low-arity
graph equations had to be global. Here an arbitrary table of up to
N^(1-lambda) different systems is allowed, and the addressing questions
can depend on earlier answers. There is no assumption about the number
of nonlinear operations in the supplied NCT spelling.

## 1. Promise and result

Fix D>=1 and a rational 0<lambda<=1. Fix a deterministic, polynomial-in-N
procedure that sees only the endpoint table and public parameters and
proposes a binary tree, or a polynomial-in-N list of trees. At each internal
node ask an affine bit of (x,y). Assume depth <= floor((1-lambda)n).
The tests for any proposed tree are:

* On each root-to-leaf path of length l, the l input parts of the
  questions are linearly independent; so are the l output parts.
  The two halves of the questions need not have the same coefficients.
* On the flat defined by that path, the records in the graph are exactly
  the points obeying some conjunction of D-input Boolean tests on affine
  forms. Both the tests and the forms may be completely different on
  different leaves. Empty sections are allowed.

All tests are decidable by direct checks and Q2's enumeration on the
records of each leaf, checking the closure **inside the leaf**. Include
the constant false condition for an empty section. Find the first
passing proposal in canonical order. This does not discover an arbitrary
secret tree. A particularly simple uniform version uses a single tree,
asking x_i+y_i for i=1,...,floor((1-lambda)n).

Put eta=1/(64 D^2 2^D), a=lambda eta. Under these tests the conclusions
of Q2 hold with eps=a/100. In particular use length
2^floor((1-eps)n) eventually, generation polynomial in N,s, same n wires,
all tapes exact, and zero complete-word gap on passing pairs. Correctness
and size, not zero gap, are guaranteed on the default branch.

## 2. Simultaneous rank guarantee

Choose the bucket parameters of Q2 section 4 with a replacing eta. The
two ends and each common-address-plus-tag format specify an e-dimensional
space E of forms on the pair, a direct sum of e_x chosen input forms and
e_y chosen output forms. Here n<=e<=n+ceil(a n/8). Let S be the span of
the linear parts on a path of length l. For a fixed integer t>3/lambda,
we can additionally require

    dim(S intersect E) < t

at **every** leaf and format. The end intersections are zero. This
constant loss suffices even though the count of leaves can be exponential.

For random independent invertible charts, count ordered independent
t-tuples in each S that lie in E, summed over all leaves and formats.
Each tuple projects on both halves to independent tuples. For one half,
the probability that the span of a fixed t-tuple lies in the span of the
e_x designated rows equals

    product_{j=0}^{t-1} (2^e_x-2^j)/(2^n-2^j)

if e_x>=t, and zero otherwise. This follows by the uniform positions of
the coordinates of an independent tuple in a random basis. Bound it by
4 times 2^(-(n-e_x)t) using the positive product bound in P7. The
analogous factor on y is independent. There are at most 2^(l t)
candidates on a path, so the expected sum is at most

    16 (n+2) 2^n 2^(-(lambda n-ceil(a n/8))t) = o(1).

Add this count to the objective V/(4 V0)+Z in P7 section 4, with d>8/a
in Z. Its expectation stays below one. Nonnegativity and integrality
give both zero collision counts and the same dyadic discrepancy bound.

Here is the conditional probability computation for the added count.
Suppose one chart has r already chosen independent rows spanning U;
the previously chosen designated rows span U0 of dimension r0. Let H be
the fixed t-space to contain. If H intersect U is not contained in U0,
return zero. Otherwise set v=dim((H+U)/U), w=e_x-r0, taking e_y instead
on the other half. Return zero for w<v. In all other cases return

    2^(-v(r-r0)) product_{j=0}^{v-1} (2^w-2^j)/(2^(n-r)-2^j).

The quotient basis formed by the remaining rows is uniform, giving the
product for containment there. Conditional on it, each remaining basis
row is lifted independently uniformly by U. For v independent prescribed
quotient coordinates the resulting v combinations of lifts are jointly
uniform in U^v. They must match the targets modulo U0. The earlier
intersection condition takes care of the other directions. This proves
the formula, including v=0 via the empty product. All tuples and all
next row candidates are enumerable in poly(N) for fixed t. The two
conditional factors can be multiplied because the unfilled charts are
independent. The affine biases are immaterial to this count. Thus
conditional expectation choices in P7 remain feasible.

## 3. Fixed leaf labels and price

At a given end or transition format, loop over leaves at **compile time**.
On one leaf the path values are constants. Solve their linear constraints
alongside the specified coordinates with affine right sides in the
external bits. Enforce consistency and choose a particular solution and
a basis of the homogeneous space by ordinary elimination. Before any
local test there are at most

    R = 2n-e-l+dim(S intersect E) <= n-l+t

free bits. The records on this leaf fitting the specification still
number at most K, by the ordinary tuple guarantee on the full graph.
Apply the Q2 enumeration to its own test list with budget parameter
n'=n-l+t. It is the bound on the number of free coordinates, not the
number of external inputs, that was used in Q2 section 3. All depths
remain o(n), since lambda n<=n'<=n+t, the system is polynomial in n,
and the number of external bits and index bits together is O(n).
The inconsistent branch gives no records. Each fitting record belongs
to exactly one leaf.

The per-leaf number of slots is at most 2^(n'-floor(4 eta n')). Sum
over leaves and use sum_leaves 2^(-l)=1. This gives

    sum slots <= 2^(n+t+1-4 eta lambda n).

A polynomial number of outputs of depth o(n) per slot still leaves
B<=2^((1-3a)n) eventually. **No per-slot lookup into the table of all
leaf equations occurs.** Leaf and slot are compiler loop variables,
and only the external bits are program inputs at that point. The
parity routine consumes the single concatenated list. The costs and
correctness of the remaining routing, repair, finite exceptions and
padding are now Q2 section 4 with parameter a. All loops, including
the order construction internal to Q2, stay polynomial in N for the
fixed constants.

## 4. Example and limitation

Take k=floor((1-lambda)n), split the halves as x=(u,b), y=(v,c).
Let tau be any permutation on k bits with u -> u+tau(u) also a
permutation. Take

    v=tau(u),     c=pi_{u+v}(b),

where each pi_z passes Q2 on the remaining bits. The simple fixed tree
works: z fixes u and v uniquely, and leaves just that section's graph
in b,c. Linear examples of tau exist in even positive dimension by using
independent copies of (r,s) -> (s,r+s). The lemma does not need the
decomposition, or even a separate description of tau. Only permutations
arising from legal inputs of the problem are under consideration.

This is not a classification of short circuits. As one check, take the
many-control toggle of Q2 with more than D controls among the last n-k
bits and a target also there. On the diagonal y=x every fixed-tree
question has answer zero. The same affine-fiber argument on that leaf
still prevents arity D. An arbitrary pure-input split also need not
satisfy the rank estimate: at the input end all its questions can
already be specified, so enumerating 2^k leaves can pay the full extra
factor. Neither type of split is silently assumed to work.
