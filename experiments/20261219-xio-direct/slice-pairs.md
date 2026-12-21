# Q183. A two-choice test on an affine slice of the actual input

21 December, direct drafts on 146675c. **Author proof of a
transfer in both directions. The unrestricted producer is open.**
[December comparison B](plan.md). This is an algorithmic
reformulation, not an assumption. No security premise is used.

A candidate reads an ordinary input on all n wires, using any
intermediate reversible computations. Its only scored answer is
an *unordered pair* on a small slice. A correct answer scores +1,
a specified wrong pair scores -1, all other answers score zero.
We do not ask for correctness everywhere on a good slice, for
a promise at individual points, or for a bit program computing
a sum on the graph of the permutation. We need an actual
comparable **printed proposal**, not just the value of its score.

## 1. Task and result

Fix the polynomial bound on n-wire positive NOT/CNOT/Toffoli
words (distinct wires, rightmost acts first). Use P for the
table computed by the input spelling. Fix rationals 0<alpha<1
and 0<g<min(alpha,1-alpha)/2. Put

    N=2^n, m=n-1, M=2^m, z=floor(alpha n), B=2^z,
    h=floor(g n/10^6), p=2^(-h), E=Mp, L=2^(z-ceil(g n)).

All statements are eventual. For any one of the first d=floor(h/100)
coordinate vectors b, write the n-bit input as (u,t), where t is
the b coordinate and u has m bits. Use the label

    Y(u) = {P(u,0),P(u,1)}.

A question consists of a set T of E/2 to 2E distinct u, with
one specified rival Y'(u) != Y(u) per member. Rivals are arbitrary
unordered pairs of distinct n-bit points. They need not fit together
to form a matching. Draw F uniformly from affine z-flats of the
m-space. Use a standard canonical encoding of a flat by elimination.
Given the source, b, the question and F, generate in bounded poly(N)
time a positive n-wire word W of length <=L or a blank. Its label
V(u) is the unordered pair obtained as for Y, using W. Retain the
word only if

    sum_{u in T intersect F} ( [V(u)=Y(u)] - [V(u)=Y'(u)] )
                                                 >= p^2 B.       (183.1)

Otherwise return blank; blanks never vote. The requirements are:

* Probability of retention >=p over F and the coins, for every
  source, b and question. There is no success requirement on a
  fixed F. The sum is **not** divided by the observed sample size.
* The joint law (F, retained word or blank) has negligible-in-N
  comparison gap for nonuniform poly(N) tests with both sources,
  uniformly over equivalent pairs including unequal lengths, b and
  questions. Table-only generation suffices. No comparison on
  latent choices or after conditioning on success is required.

**Transfer.** Such a procedure gives comparison B with fixed eventual
length 2^floor((1-g/(200*10^6))n), exact on every tape, on the same
wires. Every per-call work bound below is a polynomial in N for
the fixed constants. Conversely a solution to B for some constant
epsilon gives the procedure for suitable alpha,g: choose
alpha-g > 1-epsilon and run it without using the question.
The true label always wins where tested, and
|T intersect F| has mean >=pB/2 and variance <= its mean.
Indeed two distinct points are included with probability
B(B-1)/(M(M-1)), by affine symmetry. The test therefore passes
with probability 1-o(1); apply common postprocessing for comparison.
This last observation holds also for the unmodified source as
a **functional** witness alone. It does not hide its spelling.

## 2. Learn a mixture before choosing a common space

Fix b. For each u and each possible rival y != Y(u) define a
constraint (u,y). There are <N^3 constraints. Maintain a rational
distribution w on them, with each row mass w_u <=1/E. It starts
uniform. Independently at each u include it with probability E w_u,
and if included choose its rival with conditional probabilities
w(u,y)/w_u. Redraw nothing: replace an invalid size by any fixed
valid question computed from the table. The chance of replacement
is exp(-Omega(E)) by the independent Bernoulli bound.

For fixed F and W put a(u,y)=[V(u)=Y(u)]-[V(u)=y]. Before any
replacement the random sum in (183.1) has mean

    E sum_{u in F,y} w(u,y) a(u,y).

It is a sum of B independent variables in [-1,1]. The probability
of error >p^2 B/2 is <=2 exp(-p^4 B/8). This holds simultaneously
for **all** F and W except with negligible probability: the log
of their number is O(n^2 + (L+1) log(n+2)) = o(p^4 B).
The bound is conditional on any previous history. On a good
question, every retained W therefore has weighted score >=p/2
when the score is multiplied by M/B. This uniform bound matters
because W can depend on the whole question.

For this question let G(u,y) be the expectation of a(u,y) for a
fresh proposal conditional on u in F, counting a blank as zero.
Uniform inclusion and (183.1) give

    <w,G> >= p^2/2.                                              (183.2)

Estimate all entries using fresh **unconditional** trials: average
(M/B) [u in F] a(u,y). With ceil(2^18 n^2 (M/B)^2 / p^4)
trials the maximum error is <=p^2/32 except with probability
exp(-Omega(n^2)), by the bounded sum estimate and a union bound.
Clip to [-1,1], obtaining A. These trials are for table computation
only; they need not be printed. Keep the question, not a particular
word. In particular we can draw again later on other flats.

Use H=ceil(4096(n+1)/p^4) rounds. Update w by multiplying by
1-lambda A(u,y), lambda=p^2/16, followed by common rescaling to
mass one with row caps 1/E. Saturate the largest rows first,
preserving conditional probabilities within rows. For every
comparator v with the same caps the change in KL(v || w) is
at most

    lambda <v,A> + lambda^2 - lambda <w,A>.

Indeed uncapped normalization gives this by
-log(1-t)<=t+t^2 for |t|<=1/4 and log(1-t)<=-t.
For the cap step, the log of the ratio of capped to uncapped
mass is constant off saturated rows and lower on saturated
rows. Its v-average is at least its capped-law average, which
is nonnegative by relative entropy. This proves the inequality.
The initial divergence is <=3 log N (natural log). Summing,
using (183.2) and the two estimation errors, the uniform mixture
over the H questions satisfies

    <v,mean G> >= p^2/2 - p^2/16 - lambda - 3 log N/(H lambda)
                >= p^2/4.                                       (183.3)

Thus fewer than E rows have any rival with mean G < p^2/4:
otherwise take one such rival on each of E rows. This step uses
no lower bound for rival scores at individual points of a single
flat. Good estimation and rounding across all rounds fail only
with negligible probability. The resulting mixture is now fixed,
independently of the spaces used next.

All arithmetic can be exact. Within a row the conditional weights
are proportional to products of H or fewer dyadic or common-
denominator factors of O(n+log(n+2)) bits each. Use these products
also to compute the row-mean factors. For the marginals maintain
one common denominator, clearing all row-mean denominators at
each step. After saturation the unsaturated masses are just their
integer numerators divided by their sum, times the remaining
mass. This adds only polynomially many bits per step. No iterative
approximation to an arbitrarily fine projection is needed.

## 3. Averaging over overlapping flats

Use s=16h and l=z+s<=m. Draw a uniform linear l-space S of the
m-space. At u let q(u) be the vector of probabilities of the
different labels, for a uniform question of the mixture, a
uniform flat through u and fresh coins. Blank mass may be omitted.
Let q_S(u) condition the flat's direction to be in S. Then

    E_S ||q_S(u)-q(u)||_2^2 <= 2^(-s).                           (183.4)

This is the vector version of the second incidence estimate of
[Q135 Section 3](flat-vote.md), allowing dimensions above m/2
as well. The bound is independent of the number of labels.
It does not require l>2z; the two z-flats may have large forced
intersection.

Here is the calculation. Under uniform measures on linear subspaces of
each dimension let U_j average a function on j-spaces over the
j-spaces inside a (j+1)-space. Its adjoint D_(j+1) averages up
over extensions. For 1<=j<m,

    D_(j+1) U_j = a_j I + (1-a_j) U_(j-1) D_j,
    a_j = (r_j-t_j)/(1-t_j),
    r_j = 1/(2^(j+1)-1),   t_j = 1/(2^(m-j+1)-1).

Indeed the return probabilities are r_j and t_j respectively
before combining, and both conditional off-diagonal moves are
uniform over the neighbors with intersection of dimension j-1.
On mean-zero functions let c_j be the squared operator norm of
U_j, c_0=0. Adjunction gives
c_j <= a_j+(1-a_j)c_(j-1), including negative a_j. Thus

    1-c_j >= product_{i=1}^j (1-a_i)
           >= product_{i=1}^j (1-r_i) = 2^j/(2^(j+1)-1) > 1/2.

Apply s consecutive averages to each centered label probability
as a function of the z-direction through u. A chain of uniform
inclusions samples uniformly inside S. Sum the squared norms:
the original sum is at most one since each probability vector is
nonnegative with mass at most one. This proves (183.4).

In expectation over S at most 256 M 2^(-s)/p^4 rows have any
coordinate error >p^2/16. With probability at least 3/4 there
are <=E such rows eventually. Outside these rows and the earlier
<E rows, the conditional true label beats every rival by >=p^2/8.
Only this high-probability statement is needed, not a way of
recognizing the good spaces from their descriptions.

## 4. A list per coset

For each of n^2 independent S use exactly

    K=ceil(2^18 n^2 2^s / p^4) <= 2^(21h)

independent trials in every coset of S. Use a uniform mixture
index and a uniform z-flat in that coset for each trial, retaining
only as in Section 1. Randomize the assignment of cosets to list
positions by a uniform permutation **before** drawing their trials.
This gives every numbered trial the correct unconditional flat
law, also when the number of cosets is large. Conditional on S
and the assigned coset, each u there is covered with probability
2^(-s). The number of covering flats is at least K 2^(-s)/2
except with probability exp(-Omega(n^2)). Conditional on the set
of covering indices their answers are independent with the stated
conditional law. Blanks have score zero, not a vote against the
true label. Use plurality, resolving ties by the first active
occurrence and abstaining on an empty list. By the bounded sum
bound and a union bound over <N^3 comparisons, the result is
correct on all but <=2E rows for a good S except with probability
exp(-Omega(n^2)). Choose the first S passing this actual error
check using P. Failure of all attempts is negligible.

The crucial price is K per coset, not K per address. There are
only M/2^l cosets. A small l-z gives an inexpensive selector;
(183.4) is what permits that choice.

## 5. Turn the plurality into an exact conjugate

For each retained W_i within each coset, the ideal switch flips t
on precisely those u assigned to index i. Assignment tests both
membership in its flat and the plurality rule. It is constant
on the two inputs (u,0),(u,1). We need its conjugate by W_i.
Direct synthesis could cost a gate per point; the switch alone
could even be odd. Use the following approximate even switch.

Give the coset affine coordinates u=(x,v), with a=32h low v bits,
using the other m-l coordinates to specify the coset. Loop over
each v != 0. For every x in parallel, if i wins at (x,v), flip t
at **both** (x,v) and (x,0). This is a fixed double swap on
the non-x wires at the specified coset pattern, conditional on x.
Identity is required outside that coset. There are no initialized
wires. The product for i is exact away from the zero v rows,
and can differ there on at most 2^(l-a) pairs. The zero v rows
need not elect a winner for purposes of this implementation.

Here are the compilation details. With x as context, all bits of
W_j(u,0) and W_j(u,1) for the K candidates are available by
[Q108](exact-probes.md) at eta=g/16, at cost
poly_g(n) 2^floor(eta n) (L+1) per conditional triple. Both
arguments are affine **injections** of the context even with
v fixed. Use n-l+a >=3 local wires. The output triples can be on
any specified patterns there; choosing the coset bits in every
pattern localizes the action. Affine coordinate changes before
and after use ordinary elimination. Test active membership by
affine equations in x and the nonblank flags. Compare two
unordered labels by testing the two matchings. For each active
index count all active indices with equal labels. Choose a maximum
count with smallest index, with no winner if none is active.
This costs depth <=1024 log2(K+2)+O(log n) over binary AND and
unary NOT above the probes. For example reduce triples of count
rows to two with XOR and majority carries in <=16 levels per
round, then ripple-add the final two and compare on O(log K)
bits, using balanced trees for all rivals. This is the same
bound as [Q110 Section 4](sorted-mixture.md). Comparisons refer
to original x and specified v, never to the partially moved state.
Use the five-cycle commutator rule in [Q109 Section 3](
weak-reversible.md) and a constant number of final triples to
implement the double swap. A depth-r predicate requires O(4^r)
copies of the most expensive leaf and polynomial overhead per
copy. Constant, literal and membership operations have the same
or lower budget. Additional labels for the five-cycles exist even
inside the given coset for large n.

Conjugate each completed even switch by its own W_i, without
controlling W_i or using any temporary clean bit. Multiply in
fixed order. On the ideal side take the corresponding selected
pairs conjugated by P, including the zero v rows. Their product
is the desired C_b=P T_b P^(-1) except on abstentions, where T_b
flips t. Each wrong assigned pair costs at most four disagreeing
points and each abstention at most two. The changes from the
reserve rows cost at most two per row **per candidate**, even
if the actual images of the reserves vary with i. Indeed the
number of disagreements is bi-invariant and subadditive under
composition, so collisions cannot invalidate the sum. Total
distance from C_b is at most

    8E + 2 M K / 2^a = O(N/2^h).

Compute the true residual by table operations. It is even because
C_b is even and every printed switch is even. Correct it by
[Q24 Section 1](orbit-copies.md) at poly(n) cost per disagreement.
For one exact conjugate the literal gate count is at most

    poly_g(n) [ (M/2^l) K 2^a (K+2)^2048 2^(g n/16) (L+1)
               + N/2^h ]
      <= poly_g(n) N/2^h.

Indeed 2049*21h+32h+g n/16 < g n/2, and 2^z/2^l<=1.
This includes the two external copies of W_i, the coordinate
changes and all nested uses. The same count up to a polynomial
factor holds for every subset product of the d exact conjugates.

Pass these exact words to [Q24 Section 2](orbit-copies.md) with
k=h, lambda=g/10^6 and tau=P^(-1); invert its answer. The
deterministic D2 and D2.1 files there were rechecked at the two
listed SHA-256 digests on 21 December. The directions are
independent, the words are tau^(-1) T_b tau, and P is even
for n>=4. The resulting cost poly_g(n) N/2^d fits the claimed
length eventually with slack. Verify every output and pad as in
[Q109 Section 5](weak-reversible.md), including the exact-source
fallback on failure and the same finite conventions (no common
length for both one-wire parities). All tapes give the correct
permutation. The fallback can depend on the input spelling.

## 6. Full comparison

First use ideal exact finite sampling. Order the calls to the
producer by direction, learning round, then deployment, with fixed
counts and no early exit. Telescope their **joint** effect, not
just the law of a score. A common failure output independent of
the source replaces fallback in this argument. Learning trials
have fresh uniform F. For a numbered deployment trial first
condition on the entire learning history and its independently
chosen mixture index. Its F is uniform marginally. From a challenge
F simulate S by extending the direction of F uniformly to
dimension l; the containing coset is now forced. Complete the
random coset order uniformly subject to that assignment. Generate
all other deployment trials for that S independently given S
and the order, with fresh flats in their assigned cosets. This
is the exact conditional law by affine symmetry. The learning
history does not use S. It is important here **not** to adapt the
mixture to the chosen S.

The other calls can use either given spelling as prescribed by
the hybrid. Subsequent learning questions are computed from the
simulated history and the common table, including the blank
handling. Thus a single switch is bounded by the uniform
comparison guarantee: earlier history and any independent
context can be averaged or fixed as polynomial advice. The
producer only sees the question, direction, F and source, not
hidden sampling state. No conditional comparison on a prescribed
F or on passing is invoked. All postprocessing down to the
positive printed letters is common. There are only polynomially
many switches, also over any polynomial number of fresh calls.
The two true end experiments fail with negligible probability;
this suffices to restore the spelling-dependent fallback.

Uniform rational coins, permutations of lists, subspaces and
affine flats can use at most n^2 binary rejection attempts per
choice (sample independent columns outside the previous span,
also in a quotient for a conditional extension). Success per
attempt is >=1/2. With polynomially many choices the total
variation change is negligible; this also applies to the
hybrid simulators. Use fallback on exhaustion. No unbounded
sampling or unchecked answer is needed.

**Remaining obligation.** Produce comparable retained words for
(183.1) for all short source spellings. In particular a table
search need not recover a witness on an entire flat, know a
globally useful coordinate chart, or predict an encoded graph
query. A proposed use of the source must still account for
the entire retained word in the experiment of Section 1. This
transfer does not supply that producer.

## Checks

[Independent role review](constructive-resume/slice-audit.md)
found no blocking issue in Sections 1-6. This is internal review.
From the repository root at 146675c with the direct drafts, Python
3.14.4, standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_slice_pairs.py
```

[Finite record](slice-pairs-results.json). The check covers the
up/down identity in dimensions 2 through 5 including the negative
coefficient case, affine inclusion counts, and all ordered triples
from a 57-item list of (word action, flat) pairs including blank.
The reserve test uses n=4, l=3, a=2, with a nontrivial overlap
of images in 126,580 lists. These are unit checks of the local
arithmetic, not the asymptotic parameters or proposal comparison.
