# Q189. Monotone refitting and an initialization constraint

21 December, direct drafts on 146675c. [Plan](plan.md),
[Q186](uniform-word.md), [Q187](word-filter.md), [Q188](word-marginals.md).
**Author algorithm and proofs. The uniform-start suffix versions
do not suffice for Q186.** This is a result about two particular
table algorithms, not about all producers, the target sampler
or any assumption. The pair-mixing proof specializes the idea
of role 2's [tuple argument](constructive-resume/word-posterior.md)
Section 7. A second way of reducing the posterior is in
[Q190](word-quadrature.md).

## 1. One generator, no mixtures

As before N=2^n, r=floor(beta n) for fixed rational
0<beta<=1/128, d=floor(r/2^28), p=2^-d. Use H=2^(3r)
through L=2^(floor(n/2)-5r) chronological slots, h in
[H,L]. Use all positive distinct-wire NCT gates with no-op;
g choices. Write w(x) for the action in time order; print in
reverse order without no-ops. For a table of desired signs f,

    S(w) = (1/N) sum_x f(x) b(w(x)),   b(x)=(-1)^last(x).
    mu(P) = E_P S^2,   Q(w) = P(w) S(w)^2 / mu(P).

Here f is balanced by the Q186 promise. Section 1 does not
require balance. The sole printed candidate, if any, is the
word, not the law or the table. Use Q188's extraction on a
score >=16p^2. All probabilities depend only on the table
and public parameters.

Fix a deterministic memory with a fixed initial state, known
update and polynomially many states. Use a single law P
with transition rows P_j(.|u), u the memory before letter
j. Assume mu(P)>0; the uniform start has this property
by existence of a perfect spelling. On a missed test fit
the Q188 generator D with the **same memory** and the
conditional probabilities Q(letter | u,j), keeping the old
row if unvisited by Q. Let Q_D be the posterior under D.
Then, in bits,

    log2(mu(D)/mu(P))
      = KL(Q || Q_D) + sum_(j,u) Q_j(u) KL(D_j(.|u) || P_j(.|u)).
                                                                  (189.1)

Indeed D is positive on the support of Q, since each visited
transition there has positive Q mass. On this support expand
log(Q/Q_D)=log(P/D)+log(mu(D)/mu(P)). Take Q expectation,
and use the fitted conditionals in the expectation of the sum
of log row ratios. Both terms on the right are nonnegative
by concavity of log. Fitting a single policy to a mixture of
different policies need not admit the second equality.

**Rounding without a loss.** Set B=2^b, for example
b=n^2+ceil(log2(2hg)). Move chronologically through the rows
of D. Given all other rows, mu is affine in the current
row since paths visit it at most once. Allocate floor(B v_i)
units to each letter with probability v_i. Give all unspent
units to the supported letter maximizing the affine coefficient,
breaking ties by index. This moves the leftover fractional
masses to a best letter and cannot lower mu. The coefficient
for v_i>0 is the joint contribution E[1_(row,i) S^2] divided
by v_i. Rows at the same time are disjoint, so can be rounded
at once. The total variation change per row is <=g/B.
This works for any b>=0. A coarse grid can give zero mass
to good spellings; (188.3) does not follow.

Use the rounded law as the new P. No decline is possible.
On T missed tests numbered 0 through T-1, the sum of the
right sides of (189.1) through test T-2 is at most

    log2(16p^2/mu(P_0)) <= h log2 g

eventually for the uniform start. This is a progress bound,
not a lower bound on the gains. The same refit applies to
independent blocks by viewing a block as one letter; those
large rows require a separate representation.

**Cost.** The Q188 contraction on two addresses computes
the joint contributions. Each input law after rounding has
common denominator dividing B^h. Thus all exact row ratios
for D have polynomial bit size; clearing denominators across
a polynomial number of rows preserves polynomial bit size.
Each rounding pass uses just these rows and b-bit rows.
Extraction, T=h ceil(log2 g)+n^2 tests, and all memory
costs are bounded poly(N). The initial law uses denominator
g^h instead. The [implementation](word_refit.py) uses the last
k letters, allowing k=0 and g^k<=poly(N).

## 2. A long word forgets a local choice

**Claim.** With full alphabet, uniform start, suffix memory
g^k<=poly(N) and the displayed grid, the score tests of
Section 1 all miss, for every Q186 input and all sufficiently
large n, for any fixed polynomial number of rounds. The
Q188 mixture with its *own* grid and this suffix memory also
misses, even if run longer. This concerns the score trigger
in those algorithms. It is not a statement that all possible
extraction rules miss.

**Uniform pair mixing.** Let X consist of ordered distinct
input pairs. The walk on X applying one uniform letter to
both points has a symmetric kernel. For any two pairs A,C
make a route from A to C. In A choose a column separating
the two rows. If column 1 does not separate them, XOR the
chosen column into column 1. Use a NOT if needed to set
column 1 to (0,1). Anchor C in the same way. Sweep columns
2 to n, replacing the current A column by the anchored C
column. A NOT and a CNOT from column 1 (each optional)
can produce every required change. Undo C's anchoring.
Fix all choices.

Routes have length O(n). Each directed edge has at most
poly(n)|X| uses, counted with multiplicity. Indeed for an
anchoring step, its index and the chosen column leave at
most a constant number of possibilities for the endpoint
being anchored, and at most |X| for the other. During the
sweep, guess the step and substep. The state gives the
C columns before the sweep position and the A columns
after it, excluding column 1. At most 2n+O(1) bits are
missing and 2^(2n)=O(|X|). These counts permit even
polynomial overcount.

For real F average (F(A)-F(C))^2 over ordered A,C and
divide by two. Telescoping and Cauchy along the routes
bound this variance by poly(n) times the uniform Dirichlet
form: every traversed edge has probability at least 1/g.
Thus nonconstant eigenvalues are <=1-1/poly(n); splitting
off no-op gives the lower bound -1+2/g. Symmetry and the
spectral decomposition now give a polynomial m=m(n)
after which every starting pair has total variation
distance <=1/16 from uniform (bound each entry error
by the maximum nonconstant absolute eigenvalue to
the m, then sum over |X|).

**Perturbed rows.** In any one generator suppose every
row has total variation distance <=1/(16a) from uniform
letters, where a=m+k. Consider a block of a steps acting
on (pair, memory). Under uniform letters the first m
mix the pair, then the last k letters, independently
uniform, overwrite the memory and permute the pair.
Thus every starting state ends within 1/16 of uniform
on X times the uniform suffix. Under the perturbed rows
a stepwise coupling costs at most another 1/16. Hence
any two initial states induce laws at distance <=1/4.
This also covers the short initial memory before k
letters have been emitted.

For two arbitrary initial distributions this block
contracts total variation by <=1/4: cancel their common
mass and apply the pairwise bound to the leftovers.
Importantly a **uniform pair independent of the memory**
stays uniform and independent through every step, for
arbitrary such letter policies, since every letter is
a permutation and its choice uses only the memory.
Compare a fixed initial pair with a uniform pair started
at the same memory. After s steps the true joint law is
within 4^(-floor(s/a)) of the product of uniform pair
and its actual memory law. This holds for any start time.

Let E be any event fixing a visited memory and letter at
a given position, or a visited memory alone. In our uses
all letter probabilities are >=1/(2g), so a feasible E
has probability at least (2g)^(-k-1)>=1/poly(N).
If the suffix after the letter has >=(h-1)/2 slots,
apply the block estimate there conditional on the
history and then average. Otherwise the prefix before
the letter has >=(h-1)/2 slots. Apply the estimate
there and condition on E, losing at most 1/Pr(E)
because the comparison distribution has identical
memory marginal. The letter and remaining suffix
preserve the product reference. Thus the final pair
is within

    delta = (2g)^(k+1) 4^(-floor((h-1)/(2a)))

of uniform even conditional on E. The same estimate
holds without E, and for mixtures over generators
satisfying the same hypotheses, by conditioning on
the component. This is smaller than 2^(-n^C) for
every fixed C because h>=2^(3r) and a is polynomial in n.

For a uniform distinct pair the expected product of
its final signs is -1/(N-1) by balance of b. Diagonal
pairs give one. Since sum f=0, expansion on all pairs
gives, uniformly over these E,

    |E[S^2 | E] - 1/(N-1)| <= 2 delta.                         (189.2)

The same applies to mu itself. In particular these
scores are below 16p^2 eventually. For the unrounded
fitted row, divide the version of (189.2) with the
letter specified by the version without, and multiply
by the current probability of the letter given the row.
This changes each row probability by O(N delta), even
for a whole-law mixture.

## 3. Closing the induction

For Section 1, each fitted and rounded step therefore
moves each row in total variation by <=O(g N delta)+g/B.
Starting uniformly, even a fixed polynomial in N number
of such errors sum to o(1/poly(n)) for *every* polynomial
in n. Thus the perturbation and minimum probability
hypotheses used above persist by induction.

For Q188 let B_0 be the least power of two >=2hg.
Its coarser rounding requires a different argument.
Every row of every component has each coordinate at least

    z=(floor(B_0/g)-1)/B_0.

This is true initially. The current probability given
the row is a convex combination of component probabilities,
hence >=z. The fitted probability v is >=z-O(N delta).
Now (B_0-g)v >= B_0 z - 1 because
1-g z >= g/B_0 dominates O(B_0 N delta).
Therefore floor((B_0-g)v)+1 >= B_0 z; any extra units
only help. This proves the lower bound for all rounds.
It implies total variation <=2g/B_0 and minimum >=1/(2g)
eventually, as required. This completes both inductions.

The argument does **not** apply when memory carries actual
point trajectories, when the generator starts far from
uniform, or when long portions of the word are deliberately
tied to one another. Those changes matter before invoking
any pathwise progress lemma.

## 4. Finite checks

[Check](check_word_refit.py), [record](word-refit-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, deterministic:

    python3 -B experiments/20261219-xio-direct/check_word_refit.py

On Q187's separate three-wire shear alphabet, h=4, five
letters, all 16 tables, abs threshold 3/5 and 21 tests:
Section 1 with b=15 finds 14,16,16 for k=0,1,2. With
k=1,2 all succeed by tests 7,3 respectively. The original
Q188 mixture finds 8,16,16; for k=1,2 all succeed by
tests 13,5. Verified 208 monotone updates, 60,000
path terms in independent score sums, and every returned
word. Coarse one-bit rounding erased 3,702 perfect path
occurrences across the initial tests. These are arithmetic
checks on a small, different alphabet, not evidence against
Sections 2-3 or a check of any security claim.
