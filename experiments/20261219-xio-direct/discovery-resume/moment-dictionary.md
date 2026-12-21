# Exact path dictionaries from two synchronized executions

21 December 2026, role 1 at 146675c. [Checkpoint](moment-checkpoint.md),
[Q141](../prefix-laws.md), [Q142](../frequency-transport.md),
[audit](q142-audit.md). **Unconditional polynomial construction for
arbitrary public path graphs. Gives passing experiments under
checkable bounds; unrestricted passage is open.** No premise.

## 1. Result

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound s, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, N=2^n. Row-image matrices multiply in
chronological order. Fix rational 0<eta<=1/16,

    W=2^floor((1/2-eta)n),   L<=N^(eta/4).

Start with **any unsigned public path law** as in Q142, a
polynomial-in-N acyclic graph of polynomial total rational bit
size, word length <=L on every path. It need not predict even
one bit. The graph may be built from P, but not from a spelling.
There is an unconditional choice covering all short sources:
s consecutive independent uniform choices from the full positive
gate library with identity. Every endpoint has a path for every
source bound, including unequal lengths. This observation alone
does not bound the cost below.

Write v(Q) for the N^2-vector of entries of a path permutation
and p=v(P). Compute

    G = E[v(Q) v(Q)^T].

Solve G z=p by rational elimination, failing this test if
inconsistent. Define

    Lambda(P) = p^T z,     infinity on inconsistency.

The method constructs a public signed experiment meeting
(142.1) whenever **Lambda(P)<=W^2**, and can pass beyond this
condition. No individual choice of a gate of a hidden program
needs to be predicted. In particular:

* There is a dictionary of <=N^4+1 actual paths, with **positive
  rational probabilities**, computed without p given the graph,
  preserving G exactly. This also preserves the attainable linear
  span, even at extremely rare endpoints.
* From P one obtains rational coefficients a_i on that dictionary
  with sum_i a_i v(Q_i)=p and sum_i |a_i|<=sqrt(Lambda(P)).
  Test the **actual** sum. If <=W, draw i with probability
  |a_i|/sum |a_i| and give the sign of a_i. This finite graph
  has u_(x,P(x))>=1/W and u_xy=0 for wrong images. One can
  also search the dictionary for other combinations or directly
  test the more permissive margins.
* Every path still has length <=L. No matrix coefficients or
  experimental signs appear in the final literal word. By Q142
  (including its Q134 and Q24 dependencies), passing gives a
  deterministic table-only word of eventual common length
  2^floor((1-eta/400)n). Verify and pad as there with public
  maximum with s(n)+6, lengths two and five and the finite
  conventions n=0 empty, n=1 parity. Fallback on test failure
  keeps every tape exact; no gap claim on failure. On passing,
  full words are identical on equivalent descriptions with
  both given, including poly(N) fresh calls.

This is a way of **generating** the experiment, not a condition
on the first moment of the supplied graph. The optional Fourier
criterion in Section 4 covers interactions of arbitrary order.

## 2. Positive compression of all paths

At a vertex keep a list of concrete prefixes arriving there,
each with a nonnegative mass. The features to preserve at that
vertex are

    (1, v(Q) tensor v(Q)).

Begin at the source with the identity and mass one. Process
vertices in topological order, merging all sinks into one by
empty edges. Before extending the list, delete zero masses.
While its feature columns are dependent, find a nonzero integer
dependence c by elimination. Its entries sum to zero. Replace
the current weights w_i by

    w_i - c_i min_(j:c_j>0) w_j/c_j.

This keeps every feature total and nonnegativity, and eliminates
at least one prefix. Use fixed order and ties. Extend each
remaining prefix along each outgoing positive edge with its
actual appended word and mass multiplied by the edge probability.
Appending a fixed permutation is a fixed coordinate permutation
of v(Q), hence also of the tensor. Thus every extension preserves
the **exact unnormalized** feature total at the next vertex,
even when many paths merge. The induction needs the continuation
law to depend only on the current vertex. One cannot do this
by throwing away private state on which subsequent edges depend.
At the last vertex there are at most N^4+1 surviving paths and
the tensor total is exactly G. Mixed entries are important:
running two independent paths would give the square of a mean.

There are polynomially many extensions and eliminations. For
bit complexity take the product of all edge denominators once
for an initial path-denominator budget. More simply keep a
common denominator of all active masses and multiply it by
the next edge denominator at each extension and by the positive
pivot c_j at an elimination. With D feature coordinates one
can take a dependence on at most D+1 columns with coefficients
of size <=D! by minors of the binary matrix. Thus each pivot
adds O(D log(D+1)) bits, not a multiple of the previous bit
length. The masses are bounded, and exact reduced elimination
on rational matrices also has polynomial bit complexity by
the same determinant bounds after clearing denominators.
These are large polynomial costs in N,s, not in n alone.

## 3. Endpoint fitting

The nullspace of G is the set of vectors orthogonal to
every positive-probability path vector, since its quadratic
form is the expected squared inner product. Thus its range
is precisely the span, before and after the deletions. The
solution z need not be unique, but h(Q)=z^T v(Q) is unique on
the support and

    E h(Q) v(Q)=p,    E h(Q)^2=z^T G z=p^T z.

It is the least possible second moment of any real density
representing p: the difference of any other such density
and h is orthogonal to h. These assertions also hold with
the sparse law. For surviving weights w_i take a_i=w_i h(Q_i);
Cauchy-Schwarz proves the Section 1 bound. This avoids
constructing a branching program to sample a density specified
by all N^2 terminal values. A point mass on P is not required
among the retained paths. For singular G the argument only
uses the consistent system, never an inverse outside its range.

For orientation, E_Q Lambda(Q)=rank G: diagonalize on the
range and take the trace of the inverse there times G.
Thus if rank G<=epsilon W^2 the test passes on at least
1-epsilon of the original path mass. This is **not** a
worst-case endpoint result. If the support distribution is
transitive under orthogonal transformations preserving the law
(e.g. a uniform subgroup), Lambda is constant there and equals
the rank. All these conditions concern the chosen public law.

## 4. A worst-case structural guarantee at all interaction orders

Consider a public schedule of t independent fair binary choices,
with arbitrary fixed positive words at each of the two options
per position, total maximum length <=L. Denote the two gate
matrices at position i by A_i,B_i, including the possibility of
identity. Put

    C_i(0)=(A_i+B_i)/2,     C_i(1)=(A_i-B_i)/2.

For S a t-bit string, its matrix Fourier coefficient is

    F_S = C_1(S_1) C_2(S_2) ... C_t(S_t).

Indeed the exact product on choices w is sum_S chi_S(w) F_S,
where chi_S(w)=(-1)^(S dot w). This is distributivity, not
commutation. Suppose at most K<=W^2 of these matrices are
nonzero, at **any Hamming weights**. Then the algorithm passes
on *every* reachable target P. To prove this let w* reach P
only in the proof. The density

    h_*(w)=sum_(S:F_S nonzero) chi_S(w*) chi_S(w)

has squared mean norm K by orthogonality and represents P
exactly by the expansion. Section 3 gives Lambda(P)<=K. There
is no enumeration of hidden strings, use of w* or factor K in
the absolute price. The quadratic allowance W^2 comes from
the root mean square. This criterion does not mix up degree
in *program choices* with degree as a function of input x.

**Optional public discovery of the support.** For any prefix
of S, form the product of C_i(S_i) tensor C_i(S_i) there
and for the remaining positions multiply instead by

    C_i(0) tensor C_i(0) + C_i(1) tensor C_i(1).

The sum of entries indexed ((x,x),(y,y)) over x,y is exactly
the sum of squared Frobenius norms over all completions. Zero
prunes that whole prefix. Traverse in order, cutting off after
W^2+1 nonzero leaves. There are O(1+t(W^2+1)) visited nodes,
including failed siblings, with rational bit length polynomial
in t and N. This diagnoses the certificate; the two-copy
algorithm need not even find the support. Uniform powers-of-two
alphabets are handled by the corresponding character sum per
position, with polynomially many options and siblings.

**Example separating the two statistics.** Interleave t
independent choices between I and the same NOT. Exactly the
empty and full frequencies survive: the two C matrices are
orthogonal projections. For the odd endpoint the first moment
on that bit vanishes, and the low-depth centered expansion in
Q141 on the odd-conditioned law can remain zero right up to
depth t-1. The unconditioned pilot here has Lambda=2 and
indeed the exact positive density twice the odd indicator.
More generally use translations by arbitrary vectors at each
step: all products diagonalize on characters of the addresses,
and K is the size of the span of the vectors in number of
elements. Extra fixed words on the ends need not be affine.
This illustrates the mechanism, not a new synthesis claim
for translations.

## 5. First gap

For the full library pilot, consistency is guaranteed but
Lambda<=W^2 is not. For example any address with pilot
probability p_x of the true image forces Lambda>=1/p_x by
Cauchy-Schwarz. This is a useful diagnostic before fitting.
Uniformly randomizing a whole output translation makes
p_x=1/N even for identity. There is also no general bound
on the number of active Fourier coefficients. A public rule
to choose a better pilot or obtain the necessary margins
despite large Lambda is still needed. The above construction
does not purport to meet unrestricted comparison B.

See also [higher moments and rare-path tests](moment-extensions.md).

## 6. Exact checks

At 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_moments.py

[Script](check_moments.py), [raw counts](moment-results.json).
On two wires verify NOT and CNOT reach all 24 permutations.
Compress the uniform law, then twice extend by an unequal
identity/gate mixture and compress again. At each stage
compare all second moments to the original and solve all
24 systems. All 72 fits had Lambda=10; 36 fits were to
**omitted** endpoints and needed negative weights. This
uses the small group only for the linear algebra, not the
asymptotic gate cap. For three six-choice schedules compare
the prefix recurrence with the complete character expansion
on all 381 prefixes; support sizes 2,64,16. Also checked
the two [Q142](q142-audit.md) threshold cases at each of
four scales. These do not test large-n synthesis or indicate
that all short inputs satisfy a sufficient bound.
