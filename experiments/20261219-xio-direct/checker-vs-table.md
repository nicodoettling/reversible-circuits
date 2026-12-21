# Q213. What an endpoint checker loses

21 December, base 146675c with direct drafts. [Contract](plan.md),
[controlled toggles and repair](binary-transport.md) Section 4.
**Unconditional separation of two interfaces for reconstruction.**
This is not a bound for unrestricted synthesis from the table,
a new premise, or a claim about a computational security game.

## 1. One family at every polynomial source budget

Use n-wire positive NOT/CNOT/Toffoli words (distinct wires,
rightmost first), N=2^n, any growing integer bound s<=n^a,
a>=1 fixed. Fix integer d>a+1. For sufficiently large n, take
D=binom(n-1,d) and k=floor(s/(4 d^2)). For a k-set S of
d-subsets of the first n-1 positions use

    P_S(x,b) = (x, b + f_S(x)),
    f_S(x) = sum_(A in S) product_(i in A) x_i       over F2.

The recursive toggle in Q211 uses <=4 d^2 gates per term
and one spare distinct from controls and target, restored
without initialization. So every P_S is promised. There are

    R=binom(D,k),         log2 R = Theta_a(s log n)

with d fixed as a function of a: use (D/k)^k <= R <= D^k.
This matches the description order for the full gate alphabet.

Any two endpoints differ on at least fraction Delta=2^(-d)
of rows. In their difference polynomial fix all variables
outside any one surviving degree-d monomial. Its coefficient
is still one, so XOR over the 2^d remaining settings is one:
all proper submonomials occur an even number of times.
This holds for both b values. Consequently any answer table,
however represented and even if not injective, lies within
radius rho<Delta/2 of at most one P_S in normalized Hamming
distance. This includes the N^(-1/4) repair allowance eventually.

## 2. Search with one yes/no check

The checker for S accepts an answer description if it represents
a permitted table within rho of P_S. The answer's table before
checking must not depend on S. Length, duplicates, blank padding
and many different acceptable spellings are immaterial. Even
allow arbitrary computation between coherent queries. The only
other dependence on S permitted here is b bits of classical
advice, e.g. some previously read table data.

For fixed advice shared by M targets, successful bounded-error
reconstruction for all of them requires

    1+2T >= sqrt(2M/3)

for T checker queries and success >=2/3. In particular use
M>=R/2^b for a largest class. Here is a direct proof. Keep all
randomness and deferred measurement outcomes in extra registers:
a basis measurement can be copied to a fresh register, controlling
subsequent operations on that copy. Pad to T calls with a
controlled inactive query. Run once with a checker always
returning zero. Just before query j let p_(j,S) be the squared
norm on active query descriptions accepted by S in this zero
run. The sum over S is <=1 by disjointness. Switching from
zero to the actual answer on this state changes its norm
distance by at most 2 sqrt(p_(j,S)). By telescoping, the
distance between final states is at most the sum of those
bounds over j. Let q_S be zero-run probability of finally
printing an answer accepted by S; again sum q_S<=1.
Projecting onto success and using the triangle inequality gives

    sqrt(2/3) <= sqrt(q_S) + 2 sum_j sqrt(p_(j,S)).

Taking Euclidean norms over S gives the claim. It also
applies to average success >=2/3 in a fixed class, replacing
the constant on the left by the vector of actual success
amplitudes. For b=0 this takes 2^Omega(s log n) queries;
if s log n grows faster than n this exceeds every polynomial
in N. Even a search for a repairable rather than exact word
has that cost in this model. If the checker promises to
correct the answer using S *before* evaluating proximity,
or gives a score, counterexample or row value, the proof
does not apply.

For ordinary search with marked fraction p, the usual
square-root query count is of order 1/sqrt(p); see
[Boyer et al.](https://arxiv.org/abs/quant-ph/9605034).
The lower bound here did not need that result. A constant
power improvement in 1/p cannot change whether 1/p is
polynomial in N. For s log n=O(n) even exhaustive search
over fixed-length padded source descriptions is polynomial
in N. No quantum generation model is needed for the compiler.

## 3. What to do instead on exactly these instances

One may simply read f on each input of weight d and b=0,
since each such row singles out one coefficient. There is
also a sparse adaptive recovery using O_d(k log n) **expected**
row queries and polynomial work. It uses no source spelling.
It illustrates the difference between learning an aggregate
of many unknown terms and checking a whole guess.

Subtract found monomials from f over F2; each residual
evaluation needs one original table query. Until k distinct
terms have been found, sample x uniformly until the residual
is one. This takes at most 2^d trials in expectation by
Section 1. To find one term, maintain a nonzero homogeneous
polynomial g of degree t, initially the residual of degree d,
and a point z with g(z)=1. For t>0, g(0)=0. Order the ones
of z and bisect the sequence of successive prefixes from
0 to z, keeping two endpoints with different values. No
monotonicity is required. At adjacent prefixes u and u+e_i,
replace g by the binary difference

    g'(w)=g(w)+g(w+e_i),       z'=u.

It has degree t-1, is homogeneous, ignores i, and takes
value one at z'. Its monomials are exactly those of g
containing i with i deleted. Remove i from the live variables.
After d steps the chosen coordinates give an actual residual
monomial; subtract it and repeat. Each difference stage at
depth j uses at most 2^j original row queries per evaluation.
The bisections use O(log n) evaluations each. This proves
the expected query count, including finding the starting ones.

The expectation is not an all-tape time bound. Cap each
starting search at 2^d n^2 trials and on any failure use
the weight-d scan instead. Exhaustion probability <=k exp(-n^2)
makes the added expected cost negligible. The scan costs
D=poly(n). Sort the recovered terms canonically, use fixed
toggle implementations, and check the whole table before
issuing the circuit. That last verification, if used, costs
N additional row reads, separate from the recovery bound.
On the stated family every tape yields the same word for
every spelling; pad as in Q212 Section 7. Off the family,
failed verification falls back to padded input with no
hiding claim. Full reconstruction remains open: no sparse
homogeneous representation follows from an arbitrary short
sequence of gates. In particular repeated substitutions
can both raise degrees and obscure which derivatives to use.
