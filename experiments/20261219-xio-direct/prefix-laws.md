# Q141. Recovering a word from partial laws of its gates

21 December 2026. **Author proof of a constructive transfer; general
coverage open.** [Contract](plan.md), [Q134](component-probes.md),
[Q140](return-path.md), [Q32](fixed-subcubes.md). Compare also
[the unordered sample approach](discovery-resume/unordered-samples.md).
The calculation below never needs to recover one particular middle
permutation, nor to sample a consistent trajectory for all points.
It replaces that step by a **signed** calculation on public tables.
The last step removes all signs and coefficients from the output.

## 1. A pricing criterion with a fixed exponent

Let N=2^n, P the permutation of a positive n-wire NOT/CNOT/Toffoli
input with distinct wires and any fixed polynomial length bound s(n).
The rightmost gate acts first. For calculations only, use matrices
with row x equal to the unit row at the image of x. Thus matrix
products in this note are **chronological**, and the matrix of the
inverse is the transpose. Let f_j be the column whose value at x
is +1 for bit j of x equal to 1 and -1 otherwise.

A public experiment is a finite acyclic graph. At a vertex choose
an outgoing edge with the given rational probability, append its
positive n-wire word (possibly empty), multiply the sign by +1 or
-1 as specified, and continue until a sink. Start with sign +1.
Use poly(N,s) graph size and total bit complexity, with at most
L=poly(n,s) literal gates along any path. All descriptions must
be obtainable in bounded poly(N,s) work **from P and public data
only** for the deterministic result. In particular taking one
input spelling as a one-edge graph is not such an algorithm.

The experiment represents M=E[sign times Q], where Q is the
matrix of the path. Write

    score(M) = min over x,j and the two choices (A,B)=(P,M),(P^T,M^T)
                           of (A f_j)(x) (B f_j)(x).

Fix rational 0<eta<=1/16. Put d=floor((1/4-eta)n), gamma=2^(-d).
The following condition suffices:

    A convex combination of the public M's has score >= gamma.    (141.1)

Allow a polynomial-in-N list of experiments, including reversals
of overall sign. The coefficients in (141.1) need not be provided
or computed. This covers signed expansions of P with total absolute
path weight <=2^d, made into a probability law by normalizing the
absolute values. It also covers perturbations: before normalization
the score need only be at least gamma times the total absolute
weight, a quantity calculable by summing absolute path weights
*before* any cancellations. Score is tested on 2nN bit questions,
not against an unknown distribution of test circuits.

**Conclusion.** On passing tables there is a deterministic bounded
poly(N,s) compiler giving exactly the same entire word on every
spelling, of eventual public length 2^floor((1-eta/64)n) on the
original wires. Thus zero gap including different input lengths,
both inputs given, and polynomially many fresh calls. On failure
the verified fallback still gives the exact permutation and common
length, but no comparison claim. No claim of uniform sampling.

## 2. Selecting literal paths without sampling the graph

For each of the 2nN questions maintain an initially unit weight.
A path's vote on the question is sign times the corresponding
output bit in +/- notation, using the inverse path for the reverse
questions. Its utility on a question is +1 if the vote agrees
with the target, -1 otherwise. For any weights the weighted sum
of utilities is a linear form in sign times Q, **including**
the inverse questions by transposition.

Compute expected matrices backwards from the identity at every
sink, using the weighted signed edge matrices times the matrices
at their heads. A path has no repeated edge, so a common denominator
divides the product of all edge denominators. Thus expectation and
comparison use polynomial bit cost. Select the experiment with
largest expected weighted utility. Then select successive edges
maximizing the conditional expected utility, accounting for the
current sign and product in front of the cached suffix. By (141.1)
this produces an actual signed word whose weighted mean utility
is >=gamma. Use fixed ties. An algorithm may report failure if
the test of this last inequality fails. No iteration enumerates
all paths through the graph.

For T=ceil(64(n+1)/gamma^2) rounds select such a word, then
multiply each weight by 1-lambda g where g is its utility and
lambda=gamma/2. Total mass ends at most

    2nN (1-lambda gamma)^T <= 2nN exp(-T gamma^2/2).

Any question with nonpositive sum of utilities has final weight
at least (1-lambda^2)^(T/2) >= exp(-T gamma^2/4), impossible.
Here log(1-u)>=-2u for 0<=u<=1/2. All rational weights have
poly(N,s) bit length. This proves that the signed majority is
**strictly correct in both directions everywhere**, with

    T <= poly(n) N^(1/2-2 eta).                                   (141.2)

The algorithm only needs to pass its explicit test at each round;
it does not have to decide (141.1). In particular a failed run of
this particular search is not a general impossibility result.

## 3. Printing without a power loss in the number of votes

Use the charts and sweep of Q32 Sections 2-4 at the above eta,
z=floor(n/3), b=floor(eta n/16) and h=floor((n-b-1)/2).
The following implementation is for one exact bit test of either
orientation under any needed injective affine substitution; no
numerical path coefficients remain. All action is by conditional
triples on the local labels. Q134 supplies the bit of each selected
word (or reversed word) at price (L+1)2^o(n). We may test either
polarity. We need the sign of a sum of T values in {-1,+1}.
Expanding an ordinary majority formula with polynomial-in-T
duplication would not give the asserted exponent.

Use the small-modulus sign calculation of [weighted support,
Section 4](discovery-resume/weighted-support.md) in a simpler
setting with true local labels. Explicitly, let B=ceil(log2(T+1))+1.
Take the largest power p<=2B+4 of each prime up to that bound.
Their product K is the lcm through 2B+4 and exceeds 2^(B+1)
eventually: the central binomial coefficient at 2B+4 divides
that lcm (each prime valuation is a sum of at most one per power,
by the factorial formula), and is >=2^(2B+4)/(2B+5).

For each p put a cycle of length p on local labels. For even p
include a disjoint swap so the power action is even and has order
p. A constant power and a power conditional on one bit both cost
poly(n) times the one-bit triple price by decomposition into
triples. Accumulate exponent +1 or -1 per term, e.g. start at
-T and add two for every positive term. This gives the modular
sum as an action, not as the contents of an initialized register.
To test residue r, conjugate a triple containing label 0 of the
cycle and two fresh labels by that action. Commute with a triple
containing cycle label r and two different fresh labels. The
commutator is identity unless the first moved label is r, and is
a known triple then. By affine relabeling on the local bits,
any desired triple is obtained. The b+1 or more local bits give
more than enough labels; no use of those labels as clean data.

For each p choose u_p in [0,p) inverse to K/p modulo p. Sum
the selected constants

    H = sum_p (sum mod p) u_p (K/p),       0 <= H < K sum_p p.

The actual signed sum has absolute value <K/2, so it is positive
iff some integer j from 0 to sum_p p satisfies jK < H < jK+K/2.
There are poly(n) terms and bits. Reduce three binary addends to
two using independent sum and shifted carry bits, until two remain,
then compose the binary carry maps on intervals by a balanced tree.
Do the comparisons in parallel by the same carry rule. Thus binary
Boolean depth O(log n) suffices **above the residue tests**, and
the usual conditional triple commutator AND and NOT cost polynomial
duplication in n. Total price per bit under an injective query is

    poly(n)(L+1) T 2^o(n).                                       (141.3)

At an interior transition use [Q140 Section 2](return-path.md)
to enumerate at most 2^(n-h) completions of the longer side, XORing
the shorter supplied side into the guessed missing bits. Each fixed
guess gives an injective substitution of the entire context, and
each fixed context lists every completion once. At the endpoint
comparisons the chosen original slots and three borrowing bits
are fixed for each call. There are no exceptional answers in
this use of Q140. Thus the label price of Q32 is

    poly(n)(L+1) 2^(n-h) T 2^o(n) <= poly(n,s) N^(1-eta),

since n-h <= (n+b)/2+2, and eta/32-2 eta < -eta. This proves
the claimed bound by the sweep, even repair and deterministic
padding of Q32. One can in fact allow L<=N^(eta/2) here.
Use max(s+6,announced length) for n>=2, verify and use padded
source on failure; use canonical finite enumeration before the
fixed cutoffs, n=0 empty and n=1 the parity convention. There
are no internal random choices left to compare.

## 4. A public marginal system for all sources

One way to generate experiments is to track correlations between
gates of a program for P. The following relaxation has size poly(N,s)
even at **growing order**. Fix a public schedule of t=poly(n,s)
positions whose alphabets consist of poly(n,s) explicit gates each
(including identity as needed). Using just the original alphabet
at each of s positions covers every allowed word. Denote the
chronological gate matrices at position j by G_(j,g).

For sets S of at most r positions with given gate values, introduce
a nonnegative mass p_S and nonnegative N-by-N matrices X_(i,S)
for 0<=i<=t. Empty assignment mass is one. Require:

* Each X_(i,S) has row and column sums p_S, and X_(0,S)=p_S I,
  X_(t,S)=p_S P.
* When j is unassigned and |S|<r, p_S is the sum of p_(S,j=g)
  over g, and X_(i,S) is the corresponding sum of X_(i,S,j=g)
  at **every** i.
* When j=g is assigned, X_(j,S)=X_(j-1,S) G_(j,g).

This is a linear system with nonnegativity. A point mass on any
true program works, using its prefix matrices on compatible
assignments and zero elsewhere. In particular the feasible set is
nonempty on the unrestricted input class. Solve on the common
table alone by deterministic rational linear programming, using
a fixed ordering of constraints and variables. There are
poly(N,s) variables, constraints and bits for r=O(n/log(n+2)),
by counting choices of positions and values. Only ordinary
polynomial bit-time rational linear feasibility is used here,
not a procedure for finding an integral vertex. Section 6 gives
a version without needing an exact linear solver.

One can add more constraints or take a list of solutions of
different public linear objectives. Results below need neither
an actual joint law on programs nor integrality. Write
U_(i,S)=X_(i,S)/p_S at positive mass, and

    q_(j,g|S)=p_(S,j=g)/p_S,     M_(j,S)=sum_g q_(j,g|S) G_(j,g).

For clarity, only query free j and use S strictly later than the
current prefix. An edge of zero probability is omitted. At any
i<=t and |S|<r, summing the assigned equations gives

    U_(i,S) = sum_g q_(i,g|S) U_(i-1,S,i=g) G_(i,g).             (141.4)

This does **not** license replacing U_(i-1,S,i=g) by U_(i-1,S).
The errors in doing that are exactly what the next step treats.

## 5. Correct earlier gates conditional on a later one

Let F_(l,i,S)=M_(l,S)...M_(i,S) with empty product I. Conditional
on S one can generate this product by independent choices.
A telescoping identity, writing jg for assignment j=g, is

    U_(i,S) = F_(1,i,S)
      + sum_(j=2..i) sum_g q_(j,g|S)
          U_(j-1,S+jg) (G_(j,g)-M_(j,S)) F_(j+1,i,S).             (141.5)

Indeed insert U_(j,S)-U_(j-1,S) M_(j,S) against the remaining
suffix. Use (141.4) on the first term and consistency at j-1
on the second. The j=1 term vanishes by U_(0,.)=I. No
commutation of gates has been used.

Define A_(i,S,0)=F_(1,i,S). At depth l>0 use (141.5) with
every lower U replaced by A at depth l-1. Start at (t,empty,d0)
with r=d0+1. This is a signed sum of actual word expectations:
choose a summand, its conditioned prefix, the fixed or independent
gate with the corresponding sign, and the independent suffix.
The unnormalized absolute path mass is bounded by

    W(i,l)=sum_(j=0..l) 2^j binom(i-1,j),           i>=1,

since W(i,0)=1 and W(i,l)=1+2 sum_(a=1..i-1) W(a,l-1).
Use the depth-zero term with mass one, and for j,g allocate mass
q_(j,g|S) W(j-1,l-1) to each sign of its correction, normalizing
by W(i,l). Thus the graph is a probability law representing
A/W. Traversing the chosen child first and then appending the
gate and suffix can be realized by duplicating the child per
call with its return location. The resulting tree of choices
of j,g,sign has branching poly(n,s) and depth d0, with only
polynomial-size chains of independent transitions per node.
Do not enumerate the paths of those chains. When i=0 use I.
A depth c n/log(n+2) with sufficiently small fixed positive c
depending on the polynomial bounds and eta gives polynomial
size in N and W<=2^(d-1) eventually.

The **first unproved step** for this recipe is to find public
solutions with small remaining contributions. An explicit sufficient
test on each bit in both orientations is

    |((P-A) f_j)(x)| <= 1/2,     |((P-A)^T f_j)(x)| <= 1/2,       (141.6)

where A=A_(t,empty,d0). It implies (141.1) by the mass bound.
The matrices can be evaluated directly. If desired, expand the
residual instead: use the same sum in (141.5) without its leading
term, replacing each U by its child residual and ending with
U-F at the leaves. Cancellations across positions are allowed.
The test does not require the conditions on individual leaves.
It is enough that a convex mixture passes the score test of
Section 1; the two-sided absolute error test is not necessary.

A genuine hidden word gives a zero-residual solution even at
depth zero, but using it to choose the public law is circular.
No assertion is made for all feasible solutions. For example
at t positions choose identity or a flip on one fixed bit,
uniformly conditioned on total odd parity. This law has the
correct deterministic endpoint. With fewer than t-1 revealed
positions every remaining single gate is fair. All prefix
products of independent means on a nonempty interval are the
same projection J=(I+flip)/2, and J(G-J)=0 for either gate.
Hence all corrections vanish for d0<t-1 by induction and A=J
has zero margin on that bit. At d0=t-1 the exact expansion is
restored. This example does **not** exclude other public choices:
the target itself is one flip and straightforward to print.

## 6. Deterministic alternatives and checks

The construction of Section 5 uses just the conditional probability
vectors, not the numerical U's. A solver-free variant can use any
public choices for these vectors and compute A and the margin
directly. In particular an approximate feasibility search for the
system of Section 4 suffices as a source of **candidates**:
write equalities as two inequalities, include the box [0,1] and
take a tolerance e.g. 1/N^4. Starting at zero, whenever
a.z>b+e in a fixed row order, subtract e a/(a.a). Against any
exact feasible point the squared Euclidean distance drops by
at least e^2/(a.a). Initial distance is at most the dimension
and all row norms and the number of updates are polynomially
bounded in N,s. Coefficients here are integral and polynomially
bounded; exact rational bit growth over the polynomially many
additions is polynomial. Normalize the nonnegative parts of
the child masses at each branch, using a fixed distribution
on an all-zero list. Do not infer (141.5) for these approximate
data. Check (141.1) by the actual pricing test in Section 2.
In particular no small denominator stability lemma is needed.

[Script](check_prefix_laws.py), [raw counts](prefix-laws-results.json).
From 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_prefix_laws.py

On the eight translations on three bits followed by the required
compensating suffix for a common coordinate rotation, independent
marginals give the all-1/8 matrix. One correction recovers the exact
permutation with absolute mass three. An unrelated three-term
signed example where no path alone is the target recovers all
48 forward and reverse bit tests by deterministic pricing. The
script checks 8,177 CRT signs, 480 subproblems on small noncommuting
words, and the odd-parity family at lengths two through seven.
It checks exact identities for supplied finite laws, not feasibility
solver output, the asymptotic printer or unrestricted coverage.
