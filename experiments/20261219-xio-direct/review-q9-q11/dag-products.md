# Directional DAG cuts and products of equations

20 December 2026. **Keep, restricted; author proof.** [December B](../plan.md).
I do not get all C n circuits. This approach gives a different tradeoff
from [cylinders](cylinders.md): there is **no omitted input set** and
there is no bound on fan-out, depth, or the number of multiplication
steps. Instead we charge additive branches that can occur together
in a single backwards expansion, or a small number of gate guesses
and the residual branches. The construction below handles exponentially
many products. The distinction between total additive gates and
simultaneously used branches is important even at polynomial depth.

## 1. Table theorem

Use N=2^n, any fixed polynomial bound s(n) on positive n-wire NOT,
CNOT and two-control Toffoli words (distinct wires, rightmost acts
first), and the complete endpoint table. Fix an integer D>=1 and
rational 0<c<=49/100. Put z=floor(c n) and

    T = 2^floor(z/(16 D^2)),       eta = c/(8192 D^2).

In each direction choose any basis of output masks. The hypothesis on
each resulting bit F separately, with arithmetic over F2, is

    F(x) = XOR_{i=1..T} product_{j in J_i} (1 + p_ij(x))             (1)

off at most 2^(n-z/(10 D^2)) inputs. The p_ij have binary degree <=D.
Any number of equations per product is allowed. A product is one
exactly on their common zero set. Constants, empty products and zero
terms are allowed. No disjointness of the sets or control over
cancellation is needed. The masks, exceptional sets, equations and
even a satisfying representation of (1) are not inputs.

**Conclusion.** Deterministic bounded poly(N,s) compilation, exact on
every tape, eventual public length 2^floor((1-eta/64)n), no extra
wires, identical full words on all qualifying equivalent descriptions
including all fresh calls. This follows by the deterministic part of
[Q32](../fixed-subcubes.md) with its finite conventions and verified
fallback, so neither the earlier private step nor a sampling premise
is used. In particular with c=49/100 one may use
log2(number of products) <= n/(33 D^2) eventually; we use the
slightly simpler n/(36 D^2) below. Any subexponential number works
for every fixed D and c.

## 2. Short canonical program on a subcube

Fix **any** coordinate set of z live inputs for each direction.
Work separately on each coset, writing b for the number of genuine
exceptions there for a particular mask. The restriction preserves
degree. We will not need b. Set

    l = floor(0.16 z/D^2),       d = floor((1/2-0.17/D) z),
    d* = d + D l <= (1/2-0.01/D) z .

For existence only replace each product by the product of 1+G for
l independent uniform binary linear combinations G of its equations.
On a simultaneous zero all tests pass, and on any other point all
pass with probability 2^(-l). This holds for repeated or dependent
equations. By the union bound and expectation there exists a binary
polynomial H of degree <=D l differing from F at <=

    b + 2^z T 2^(-l)                                                (2)

points. In the affine case one could instead discard each consistent
system of rank >l and use a basis of the remaining equations. The
general proof does not attempt to find H.

On the actual table solve the linear equations on the entire coset

    U F = V,               deg U <= d,         deg V <= d*.         (3)

Use the full solution space. Call a point covered if some solution
has U=1 there. Keep at most z+1 pairs covering all such points:
a uniform combination of a solution basis hits half the remaining
coverable points in expectation, so fix coefficients by conditional
expectations to hit at least half, and repeat. For each point such
an expectation is 1/2 while some free coefficient can affect U
there, otherwise zero or one as already fixed. All choices use fixed
ties; for an empty solution support there is nothing to select.

Let M_j=sum_(a<=j) binom(z,a), and let H_j(R) be the rank of the
degree <=j monomial evaluation matrix on point set R. If E is the
disagreement set in (2), every U vanishing on E admits V=U H.
Hence at each uncovered point the degree-d evaluation row lies in
the span of the rows on E. Otherwise a separating U would cover
it. For the uncovered set R this gives

    |R| M_d / 2^z <= H_d(R) <= H_d(E) <= |E| .                     (4)

For clarity, the first inequality follows by taking M_d independent
evaluation rows on the full cube and translating this fixed set
uniformly by bitwise XOR. Every translate remains independent:
translation acts invertibly on the space of degree <=d functions.
The expected number of these independent rows meeting R is the
left side. This avoids any regularity requirement on E.

Take the answer V of the first hitting pair, default zero. XOR
point tests for the actual remaining ones on R. For a five-state
whole product the price is

    poly(n) (M_(d*) + 2^z (b + 2^z T 2^(-l))/M_d).                (5)

Indeed the first-hit clauses are disjoint, each using a balanced
AND on O(z) pair answers and their negations. A monomial is also
a balanced AND; binary sums use the linear-price parity conversion
of Q32/P7. This counts all physical copies, identity or the fixed
5-cycle on all five states. This solve is related to
[compose Section 4](../binary-route/compose.md); here one global
solve and an exact sparse repair suffice, even for exponential T.

### Numerical slack

For binary entropy h, elementary binomial estimates give

    M_(d*) <= 2^((1-0.0002/D^2) z),
    2^z / M_d <= poly(n) 2^(0.096 z/D^2).

For the first use 1-h(1/2-x)>=2x^2/ln 2 and the ordinary upper
binomial bound by weighting terms at probability d*/z. For the
second, M_d>=2^(z h(d/z))/(z+1) by the modal term. On [0.33,1/2]
the absolute second derivative of h is <=1/(0.33*0.67*ln 2)<6.6,
so 1-h(1/2-0.17/D) <= 3.3*(0.17/D)^2 <0.096/D^2.
Rounding costs O(1) in the exponent.

Sum (5) over the disjoint cosets. The sum of b is at most the
exception allowance in Section 1. Relative to N, the second term
therefore costs at most

    poly(n) ( 2^(-0.004 z/D^2)
              + 2^((0.096+1/16-0.16) z/D^2) ).

Both exponents are negative. The first term saves >=0.0002 z/D^2
bits in the exponent. Try all nonzero output masks and choose an
independent basis of minimum total cost per coset, using greedy
linear independence in cost order with fixed ties. The witness
basis bounds the cost, and XOR back to actual coordinates is only
a polynomial factor. Include counts of programs. This gives
Q32 (32.1), since eta<c*0.0002/D^2 and z fits Q32. All elimination,
ties, printing and checking cost bounded poly(N,s). In fact even
unrelated representations on individual cosets would suffice
given the same aggregate exception bound for the selected masks.
Use Q32's canonical finite enumeration and n=0,1 conventions,
including the impossibility of a common one-wire length for both
parities. On failure outside the class retain its exact fallback.

## 3. Directed deletion rule for arbitrary DAGs

Here is a precise way of using the result without imposing an
undirected separator. Work on one scalar output. Use a Boolean DAG
with XORs and products (arbitrary fan-in), constants and leaves that
are arbitrary fixed-degree <=D binary polynomials in the raw inputs.
In particular any binary gate permits its algebraic normal form.
Grouping an entire low-degree subcomputation as a leaf is allowed;
the algorithm need not identify it. Internal negation is 1+u.

Guess values of any t gates. Replace their uses, including as
designated output, by the guesses. Write F_a for that output
and G_(a,i) for the defining right side of guessed gate i computed
with those replacements on its inputs. For a fixed assignment a
form the circuit

    F_a product_(i=1..t) (1+a_i+G_(a,i)).                          (6)

The XOR of (6) over assignments equals the original answer: acyclic
order forces the unique consistent assignment. If groups of guessed
values have an explicitly smaller range one may sum over a superset
of that range. The following accounting works even for guesses of
unrestricted fan-out gates.

Starting with the output of (6), keep a set of currently multiplied
nodes. Always process the latest non-leaf in a fixed topological order.
A product inserts all operands, and a sum branches into one term
per operand. Remove repeated factors by f^2=f. A zero factor kills
a term. A node processed on a branch cannot reappear there later.
Thus sharing, even across many tests, does not require independent
copies in this expansion. Every final term is one product of
degree-D tests. Write B_a for any bound on the number of leaves
of this expansion. For instance, if along every branch the sum
of log2(fan-in) at additive choices is <=b_a, use B_a=2^b_a:
give a branch the product of the reciprocal branching factors,
and sum the resulting masses over the leaves. An empty sum gives
zero and may be dropped.

**Sufficient deletion condition:**

    sum_a B_a <= T .                                               (7)

In particular t+max b_a<=floor(z/(16D^2)) suffices, counting also
the equality tests in (6). A coarser sufficient special case is
the following. After guessing t gates, each (6) has at most u
binary sums other than the t outer equality tests, the rest being
products and degree-D leaves. Then 2t+u<=floor(z/(16D^2)) suffices.
There is no bound on the number of product gates, product depth,
or crossings of local input dependence sets. One can instead
count the active choices on a branch, often much fewer than u.
Taking t=0 is legitimate. The proof works in each direction and
on each scalar separately. The deletion set is never searched for.

## 4. Long paths, large sharing, and a useful depth version

Consider a DAG of scalar signals in which each signal is the XOR
of terms of the form

    (product of degree-D tests on raw inputs) times Z,              (8)

where Z is 1 or **one** earlier signal. Coefficients and tests may
use every input, and different terms need not use the same tests.
There is no restriction on the dependence graph of the signals.
For a signal count directed paths to the constant source 1,
including parallel arcs for different terms of (8). Each path
gives one product by ordinary distributivity. Hence T paths suffice.
This proves in particular:

* Every such binary-choice signal DAG of signal depth o(n), with
  any polynomial size (including C n for every C), works. Depth
  up to n/(36D^2) works at c=49/100. A polynomial arity version
  works at depth o(n/log n), or use the sum of logarithms of
  arities along each path. The depth of computing the guards is
  not charged as signal depth.
* No depth restriction is needed in a chain
  Z_i=A_i Z_(i-1)+B_i, with A_i a product of the same kind
  and B_i a polynomial-size XOR of products of that kind.
  The number of paths is at most one plus the total number of
  additive injections. Polynomially many such chains may feed
  a general directed network, provided the **actual** total path
  count still fits. Parallel use of a shared signal need not
  cost a separate input-occurrence allowance.
* With a cut, if each of F_a and the t defining expressions has
  such a representation of at most P paths (P>=1), take
  B_a=P(1+P)^t. Thus even O(n/log n) cut values are permitted
  for P<=n^C with a sufficiently small fixed leading coefficient,
  e.g. t<=n/(100 D^2 (C+1) log2(n+2)) at c=49/100. If P is
  constant a small **linear** number of deletions works. These
  are counts on all the exposed tests, not just paths from the
  original output after severing the gates.

For instance in the ordinary binary basis one may have affine
nodes anywhere and an arbitrary network of XOR nodes, and at
each remaining multiplication require one input to be affine
in the original inputs. Collapse the affine subcomputations.
Every backwards path then branches only at XORs between terms;
the other input to each product is collected as a guard. This
is (8) with D=1. In particular linear-size circuits in this class
need no small treewidth or formula unfolding bound if there are
<=n/36 additive choices along each path. The additive choices
are per path, not their number in the graph. Guarded affine
updates of a vector also fit by taking one signal per coordinate
per step, counting the incoming summands in each coordinate.
These are endpoint conditions, not claims that arbitrary abstract
signals constitute reversible gates.

## 5. Allowing two evolving signals at a product

The path version extends beyond (8). Let a signal be a sum of
guarded terms each containing zero, one or **two** earlier signals.
The guards are still arbitrary products of degree-D tests. Along
every ordinary backwards path let the sum of the logarithms of
the numbers of choices at the visited signals be <=H, and let
the path take a two-signal term at most R times. Count the choices
at the last visited signal too. Remove any empty sum as zero before
applying these conventions. A sufficient condition is

    2^R H <= floor(z/(16 D^2)).                                    (9)

Indeed, for any completed branch in the product expansion, unfold
its selected terms into a rooted tree, making copies at shared
descendants if needed and making the same choices at the copies.
Every path has <=R binary forks, so the tree has <=2^R leaves.
Summing the path charges to the leaves counts every visited
choice at least once. This bounds the joint log price in Section 3.
No restriction on the number of unselected two-signal terms is
necessary. For example binary choices, path length n^a, and
R<=b log2 n suffice for any fixed a,b>0 with a+b<1. The guard
multiplications are not counted as forks; unlike a bound on total
multiplicative depth, this allows linear output degree. An abstract
product can have degree n; for a nonzero output mask of a permutation
with n>=2 the degree is at most n-1 because the full monomial
coefficient is the parity of 2^(n-1) ones.

Here is a version allowing actual unrestricted nonlinear rounds.
Take polynomially many sequential updates as in the chain case
of Section 4 in each of n coordinates separately, with coefficients
and additive injections as there. Call this one pass. Each pass
starting at a variable vector has one through term per coordinate
and at most polynomially many guard products as additive terms.
Between passes allow affine mixing of all coordinates and a layer
of disjoint ordinary Toffolis. For L passes the crude path counts
give H=O(L log n), R<=L. Thus

    L <= (1-epsilon) log2 n

for any fixed epsilon>0 suffices, even at polynomial gate count
and polynomial depth. In this example the **guards in every pass**
are evaluated on the original raw inputs, not arbitrary intermediate
signals. For a literal NCT specialization take sequences within
each pass of affine additions and toggles by products of affine
conditions on raw inputs, with the conditions available on other
wires at the update. More precisely each such update changes just
its own coordinate by XOR with that guard, leaving other coordinates
intact, so it is a case A_i=1 of the chain; allow affine mixing
only between passes in this specialization. Use the same hypothesis
relative to the reversed raw inputs in the other direction, or
provide different signal decompositions there. One way to realize
it in both directions is to use never-modified controls within
each computation, omitted by the intervening affine and Toffoli
changes. A multi-control implementation must restore any borrowed
bit; leaving one spare suffices by Q24. This example is illustrative,
not a claim that arbitrary groups of NCT letters have this form.

## 6. Scope and outstanding step

For one test both constant equations and inconsistent systems
obey (2); the empty system gives constant one. Equations and
guessed gates may be repeated: XOR cancellation is exact, with
no independence condition in (6). A zero solution support in (3)
gives a full table, not a division by zero. The quantitative
proof precludes such a cost on too many good cosets.

A directed cut that merely leaves few gates on each path is not
the same as (7). For example a product of m binary sums can have
one additive choice on every ordinary root-to-leaf path but 2^m
leaves of the joint expansion. Conversely a chain of m successive
updates above can have only m+1 final products although a branch
can visit m binary sums. Use the actual path count or the joint
expansion as appropriate. For a general sparse fan-in-two DAG I
have no proof of a deletion or simplification attaining (7).
Even an arbitrarily small deletion fraction would not by itself
give the required budget if each consistency test still cost too
much. This result is independent of the cylinder proof, and is
not a theorem for every linear-size circuit or all polynomial
NCT words.
