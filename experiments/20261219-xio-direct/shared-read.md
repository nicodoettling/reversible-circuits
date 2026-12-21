# Q193. One reversible change of coordinates, then a classical test

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q186](uniform-word.md), [Q191](word-frame.md),
[Q192](frame-vote.md), [physical majority](
discovery-resume/physical-majority.md), [Q134](component-probes.md).
**Author transfer. The discovery question is open.** No new
assumption. The unweighted counter and its small physical alphabet
are from role 1's physical majority note. The new step here is to
move the reader *after* a shared permutation, with no promise of
clean wires or even a distinguished set of irrelevant input bits.

## 1. Statement

Let F be any balanced sign on N=2^n points. Let w be any
positive n-wire NOT/CNOT/Toffoli word of length W, using
distinct wires and rightmost-first products. Let V(y) be
a classical sign test on the n coordinates y=w(x), with

    rho = E_x F(x) V(w(x)) >= 0.

The following circuit has an output bit of signed correlation
at least N rho/(8(N-1)) with F. In chronological order run
w **once**, then append a reversible reader. The reader need
not preserve its other outputs. No wire is added. For the
following tests it costs:

1. One weighted threshold of K Boolean tests, each a fan-in-two
   AND/NOT circuit of depth O(log n), with poly(n)-bit integer
   weights and threshold, K<=poly(N): poly(n)(K+1) gates.
   This includes parities. The same estimate holds for any
   fixed number of nested threshold layers counted as a
   formula (charge repeated occurrences), with O(log n)-depth
   Boolean formulas at the leaves.
2. One such weighted threshold with each Boolean test instead
   a bit of an arbitrary supplied n-wire word of length W_i:
   at most 2^o(n) sum_i (W_i+1) up to an additive poly(n).
   Here the reader can reuse Q134; W is **not** inside the sum.

All construction choices can be deterministic in F, w and V,
using bounded poly(N) bit work for polynomial-in-N descriptions
and fixed parameters. For equality of output laws on equivalent
inputs one can select both w and V by the table. The construction
does not make the *description* of a supplied noncanonical w
canonical. Small n not providing the work coordinates can be
handled by blank in the asymptotic Q186 subtask.

## 2. Select a single three-dimensional direction

Write f(y)=F(w^(-1)(y)), a balanced sign, and g(y)=V(y).
Choose an ordered independent triple of n-bit vectors uniformly
and extend it deterministically to an invertible linear
coordinate map y=A(u,z), z in F_2^3, meaning that the last
three columns are the chosen vectors. Let

    f_b(u) = E_z f(A(u,z)) (-1)^(b dot z)

and define g_b similarly. For each A, orthogonality gives

    sum_b <f_b,g_b> = rho,

where scalar products use the uniform measure. For the zero
coefficient the two z choices are independent and uniform
in the same coset. They agree with probability 1/8.
Otherwise their images form a uniform ordered distinct pair
after also averaging over the triple: the first image is
uniform for every triple, and a fixed nonzero combination
of the three columns is uniform nonzero. Thus by balance of f,

    E_A <f_0,g_0> = rho/8 - 7 rho/(8(N-1)),
    E_(A,b!=0) <f_b,g_b> = N rho/(8(N-1)).                      (193.1)

For each b expand g_b by averaging over a **single common**
z0. One of the at most 56 N^3 choices of triple, nonzero b
and z0 (up to the constant for z0 already included) gives

    E_(u,z) f(A(u,z)) (-1)^(b dot (z+z0)) g(A(u,z0))
      >= N rho/(8(N-1)).

Choose by exhaustive table evaluation. Fix public ties.
After w implement A^(-1) by linear gates. It remains to
toggle the parity b dot z by the Boolean predicate that
g(A(u,z0)) is negative, with the fixed offset b dot z0.
Express b dot z as the desired last wire using a linear
bijection of the three bits. A toggle of that wire on all
settings is the product of four swaps, hence four triples.
All controlled triples must act correctly regardless of
the original z. The test only uses the other n-3 bits u.
Neither the original z nor the original coordinates of x
are given as side information.

## 3. Weighted thresholds on three uninitialized bits

Here are implementation details to make clear that the
alphabet size does not consume output bits or alter the
input domain. Substitute A(u,z0) for the variables in V.
Each literal is now an affine parity of u, so depth O(log n)
at the leaves remains O(log n). Convert signed integer
weights to nonnegative ones by complementing tests and
adjusting the threshold. For S=sum_i a_i T_i, a_i>=0,
let D=sum_i a_i, of polynomial bit length. Outside thresholds
and constant tests are immediate. For D>=1 put
m=4 ceil(log2(D+1)). Use largest prime powers q<=m,
one per prime, with product M=lcm(1,...,m)>D.
The binomial proof in Q192 Section 3 applies with m:
M>=2^m/(m+1)>D.

For each q use a bank of q+7 labels as in physical
majority Section 2. The cyclic increment on q labels
is accompanied by a spare swap if q is even. For test
T_i use its **a_i modulo q power**, an even permutation
costing O(q) triples. Let P be the product. It takes
the marked counter label c_0 to c_(S mod q), fixes the
five external labels and preserves the spare pair.
Conjugating (a c_0)(p p') by P gives (a c_(S mod q))(p p').
Commute with (c_j b c) to get identity when the residue
differs from j and the triple (a b c_j) on equality.
Relabel this entire program to obtain any designated triple.
Here a,b,c are different external labels and p,p' are
the spare pair. All other labels are restored; no initial
counter value is needed.

For each possible residue j precompute the integer in
[0,M) equal to j modulo q and zero modulo the other powers.
Sum the corresponding integers gated by their residue
tests. The result H satisfies 0<=H<m M and H=S mod M.
For threshold t between 0 and D compare H to the union
of the intervals [k M + t,(k+1) M), 0<=k<m. These are
polynomially many polynomial-bit operations in fan-in-two
depth O(log n): reduce the selected integers by carry-save
triples, then compute carries by an OR of all earlier
generators with ANDs of the intermediate propagates;
compare with constants by the first differing bit in
parallel. Balanced trees suffice at each of these final
stages. This is the physical majority Section 3 argument
with D in place of its number of unweighted votes.

Boolean operations use only controlled triples: NOT by
inversion followed by the unconditional triple, AND by
the commutator of two triples with exactly one common
label. The latter is a triple, and relabeling permits any
requested three labels. Consequently depth O(log n) costs
only polynomially many copies on unfolding. The alphabet
can be shared since every completed operation fixes the
complement. For a fixed number of threshold layers take
the largest required alphabet, substituting the child
program for each conditional triple. Polynomial overhead
per layer still gives a polynomial times the total leaf
cost. This charges all copies in a formula, not just
distinct gates of a circuit.

For the physical realization borrow k=O(log n) of the u
bits so the three bits and k more contain the largest
alphabet. Enumerate their 2^k polynomially many patterns.
In the copy for pattern s, hardwire those u bits to s
everywhere in the classical test. Map the requested output
triple into the three target labels with the borrowed part
equal to s. Embed all other labels injectively into the
remaining patterns, including other s values if needed.
After completion this copy fixes every other physical
pattern. Multiplying the copies therefore realizes the
desired predicate at all inputs and restores the borrowed
coordinates. There is no charge proportional to the
number of possible values of the other u bits.

For a literal, apply a fixed triple conditionally on one
unborrowed input bit (or on its negation or a constant).
It is a triple on the bank plus that bit, independent
of the rest, so [Q24 Section 1](orbit-copies.md) gives
polynomially many positive gates. For a supplied word
leaf, the affine assignment from the remaining variables
to A(u,z0) after hardwiring s is injective. Q134 performs
the specified triple on the k+3 bank bits controlled by
the leaf at this assignment, for every starting bank value,
at price (W_i+1) 2^o(n). All threshold overhead outside
these leaves is polynomial in n. This proves Section 1.

## 4. A nearly square-root list, independent of the shared word cost

Use Q186's fixed beta, r=floor(beta n), d=floor(r/2^28),
p=2^-d, L=2^(floor(n/2)-5r). Suppose W<=L/2. For the
transported f of Section 2, take the largest K coefficients
of its Walsh expansion in absolute value, with public ties.
Write Y for their partial sum and B for their squared mass.
Then <f,Y>=||Y||^2=B. More generally let Y be a rational
linear combination of Boolean signs with common polynomial-bit
denominator. For any balanced f,

    E f clip(2Y,[-1,1]) >= 2<f,Y> - ||Y||^2.

Indeed the absolute saturation error is max(0,2|Y|-1)<=Y^2.
The clipped expression is the expectation of signs of
thresholds of Y at a uniform level in [-1/2,1/2]. Select
a best threshold by the table; only finitely many distinct
cuts occur, including constants. For the Walsh choice the
coefficients have denominator N and each term is a parity.
This supplies V with rho>=B in Section 1. In particular

    K = 2^(floor(n/2)-6r)                                       (193.2)

fits, because poly(n)(K+1) <= L/2 eventually. The final
score is >=B/8. This allows K larger by 2^(4r) than Q192's
bound while increasing the permitted preword length from
H=2^(3r) to L/2. One can trade the constant in (193.2)
down from 6 to any fixed number above 5. The price is
a constant loss in correlation rather than the earlier
B/2-p/8; run both if appropriate.

**New sufficient target.** Average B>=16p for the actual
Q186 queries in each orientation suffices for comparison
B via Q186. More generally one needs a table-only classical
test of the above price with average signed score >=16p
*after* the one common preword. This is a sufficient task,
not a new assumption. The proof does not find the preword
or the classical test in general. It does remove the need
to evaluate a promising preword separately for each test
term or to find clean space among its outputs.

## 5. Checks

[Arithmetic check](check_shared_read.py), [record](
shared-read-results.json). At 146675c plus drafts from
the root, Python 3.14.4, standard library:

    python3 -B experiments/20261219-xio-direct/check_shared_read.py

For n=3,4,4,5 and seeds 10,15,24,37 respectively, use a
length n^2 word and balanced target. Direct scores of the
best threshold and the best extracted sign were checked,
and the exact sum in (193.1) verified over 1,749,888 choices
of triple, b and pin. For weights 0,7,3,25,4 on all 32 input
patterns and q=8,9,5, checked 704 residue-test permutations,
two selector embeddings per test and 1,312 comparisons
including boundary thresholds. These check arithmetic and
group actions, not the full asymptotic gate compiler.
