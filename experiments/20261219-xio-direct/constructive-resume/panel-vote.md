# From a splicing law to a single reusable Q186 word

Role 2 on 146675c with direct drafts.
[Panel splicing](panel-splice.md), [failed games](word-posterior.md),
[Q186](../uniform-word.md), [Q134](../component-probes.md),
[Q142](../frequency-transport.md),
[role 1's moment extension](../discovery-resume/moment-extensions.md).
**Table-only construction with a computable lower bound even
when no individual sampled word has the required score.** Not
a proof of the bound on all sources.

Use the notation of panel-splice.md, h=H, with m=n-r control
bits u and r last bits t. Define

    F(u)=(-1)^f0(u),       P(u,t)_last = t_last + f0(u) mod 2.

Supply a law on chronological paths w of length <=h built
from failed panels. For example include the empirical paths
themselves, arbitrary time segmentations with the stochastic
transitions in that note, or whole-law mixtures of polynomially
many of these. Acyclic, polynomial-size labeled generators of
polynomial-bit rational probabilities work too. Each rollout
gives a real n-wire permutation even when no path can be
guaranteed correct on an individual point.

## 1. A different quantity from the mean squared score

For one w and a common uniform r-bit t define the vector

    V(u)=(-1)^(t_last + w(u,t)_last).

Use uniform probability inner products on u. With t independent
of w, compute the positive operator

    C a = E[V <V,a>].

The same w and t occur twice inside C. One can condition on
each t, tracking the evolution of two physical inputs under
the same generated path, then average the resulting matrices.
For a path generator with interior states, include its current
state and use linear sums on the acyclic graph. Each entry
costs polynomial work even recomputed separately. We may
instead choose nonuniform t or couple it to generator choices
in a specified computable way, retaining the same pinned t
across u within V.

Set K=2^floor(r/2) and compute the number

    Z = <F, C(C+I/K)^(-1) F>.                                   (1)

There is an actual response of absolute signed score >=Z
on the Q186 uniform law, of length <=L. Its selection and
whole spelling are deterministic functions of the common
table and the specified common generators. Thus Z>=4p
suffices for a hit, and an average >=2p over the query
law suffices without requiring individual hits. All
contractions, bit operations and synthesis are bounded
poly(N) with the fixed Q186 constants.

A useful interpretation is this: if *any* scalar weight
theta(w,t) gives g=E[theta V], then

    Z >= <F,g>^2 / ( ||g||^2 + E[theta^2]/K )                  (2)

when the denominator is nonzero. There is no need to
supply or implement such weights. In particular with
theta=1 the numerator can be very small in absolute
terms. The gain comes from measuring it relative to
the surviving signal power, not requiring a specified
advantage on a random path. Compare Q142 and the
moment extension for other uses of signed interpolation
of whole permutations. Here there is no entry-by-entry
winner obligation, no need to approximate an entire
permutation matrix, and no printed table of voter
weights or inverse probabilities.

## 2. Selecting K actual voters by successive conditioning

Solve

    z=(C+I/K)^(-1) F,   g=Cz,   Lambda=<z,Cz>.

The inverse exists since C is positive semidefinite.
For the ideal scalar weight <V,z> the mean vector is g
and the second moment is Lambda. Direct substitution
gives

    ||F-g||^2 + Lambda/K = 1-Z.                                 (3)

For any other weight, expanding the change of
||F-E[theta V]||^2+E[theta^2]/K from this choice leaves
just the squares of the vector and weight differences,
since F-g=z/K. Minimizing over a scalar multiple of
any proposed weight proves (2). All matrix computations
can be by rational elimination. The path sums have
polynomial bit lengths by clearing the edge probability
denominators (acyclic rollouts visit an edge at most
once). A determinant of polynomial order on the cleared
matrix still has polynomial bit length.

If Lambda=0 then Z=0 and we may use the better constant.
Otherwise put A=sqrt(Lambda) for the proof. Construct
signed voters v_i=+V_i or -V_i, each obtained from one
pinned t_i and one literal w_i. At step i set

    b_i = F - (A/K) sum_{j<i} v_j - ((K-i)/K) g.

Choose a pinned path and polarity such that

    <b_i,A v_i> >= <b_i,g>.                                     (4)

Indeed the right side is at most
A sqrt(E[<b_i,V>^2]) by Cauchy. Conditional means of
this square for a fixed t and then each prefix or generator
transition are computable by the same two-copy contraction.
First choose t, then choose successive generator transitions
with at least the previous conditional mean, ignoring
zero probabilities. At the end take the favorable polarity.
Every number compared is in the single field of rational
numbers adjoined sqrt(Lambda), so compare by checking
signs and squaring rational magnitudes when necessary.
There is no recursive tower of radicals: b_i is formed
afresh from the integer counts, A and the rational g.

Replace one copy of g by A v_i in the running approximation
to F. The squared error increases by

    (Lambda-||g||^2)/K^2 - (2/K) <b_i,A v_i-g>.

By (4) and (3), for Y=(A/K) sum_i v_i,

    ||F-Y||^2 <= 1-Z.

For F(u)=+1 or -1, pointwise

    F(u) clip(2Y(u),[-1,1]) >= 2 F(u)Y(u) - Y(u)^2.

This follows from (|Y|-1)^2>=0 on the upper saturated
side after multiplying by F, and directly on the lower.
The clipped left predictor is the expectation of signs
of thresholds at a common uniform level in [-1,1].
Thus some threshold of the number of positive v_i
has signed correlation >=Z. Select the best of K+2
integer thresholds from the table, including constants.
No real weight is printed.

## 3. Price of the single output word

Use k0=log2 K+1 of the r physical t bits as count bits
and keep three different local bits including t_last.
They fit since r grows. For every voter the map
u -> (u,t_i) is an affine injection. By Q134 the
corresponding bit controls any triple on the whole
r-bit register exactly on all settings, at price
(h+1)2^o(n). Use a complement if required by polarity,
the pinned last bit and the sign convention. A count
increment replicated over other t wires is even because
at least one such wire is unused; decompose its <=2^r
support into O(2^r) triples (pair swaps). Use those
conditional triples with the same voter. The resulting
word C increments the count by the actual number of
positive voters mod 2^k0 and preserves all other bits.
Every completed C acts independently of the three local
bits. On initial count zero it computes the ordinary
count, since 2^k0>K.

For each possible original count pattern s, XOR s into
the register, run C, apply a triple on the three local
bits controlled by passing the selected threshold, and
undo C and the XOR. The test can be a list of count
patterns. This whole operation preserves the count
and acts on the three local bits by the right predicate
when started at s. Take its commutator with another
triple controlled by **the original** count equal to s.
Choose the triples to meet at exactly one local label.
Off s the commutator is identity; on s it gives a
prescribed triple by renaming labels, as in Q182.
Apply for every s. Four triples implement a flip of
t_last on all eight local settings, with the other
two bits restored. Choose the flip predicate for the
negative sign of the threshold answer. Tests on fixed
patterns and relabelings cost poly(n) per triple by Q24.
This gives a literal permutation on all inputs, not an
initialized counter or a retained formula.

The total price is at most

    poly(n) 2^k0 ( K 2^r (h+1) 2^o(n) + 2^k0 )
       <= 2^(5r+o(n)) < L

for beta<=1/128. In particular the pinned votes are
paid for again when the count must be uncomputed and
in every commutator. The printed last bit has exactly
the desired threshold correlation with the original
last output. Supplying the individual candidate paths
to a tester instead of the printed voter would be a
different task; here all choices and gates are common.

## 4. Screen endpoints, then use a much larger list

There is a stronger price regime than Section 3:

    K=2^(floor(n/2)-10r),       score >= Z/2 - p/8,               (5)

with (1) computed at **this** K. We can use either the old
V or the following ternary vector:

    V(u) = (-1)^(t_last+w(u,t)_last)
                         * [w(u,t)_(not last)=(u,t)_(not last)].

The screen involves only the proposed permutation, known
input and fixed t, not P's bit. Thus a mismatch outside
the scored wire contributes zero. The opposite last-bit
answer with everything else fixed is **not** screened
away. The two-copy contractions still work: the stopping
test of each tracked output is determined by its actual
input. One can even keep the two starting points fixed
while summing over the paths. The norm of V is now
<=1, which suffices for the upper bound on the change of
squared error in Section 2. Thus we again obtain Y with
||F-Y||^2<=1-Z by selecting K actual signed voters.

We do not have log K initialized count wires. Use the
modular arithmetic of [the counter note](word-counter.md)
Section 6 as follows. Put b(u)=sum_i v_i(u), an integer
of magnitude <=K. We want a phase shift of

    1/4 - Y(u)/4 = 1/4 - A b(u)/(4K)     mod 1.

Use moduli m_j the largest powers <=B0=128(n+1) of
the primes <=B0. Their product M exceeds 2^(64n) by
the elementary binomial/lcm argument in the counter
note. Write c for the integer nearest to -A M/(4K),
with fixed ties, and e_j inverse to M/m_j mod m_j.
This rounding of a rational times a single square root
is exact by bisection and squaring. For the residues
b_j=b mod m_j,

    1/4 + sum_j c e_j b_j/m_j = 1/4 + c b/M   mod 1.

The phase error is at most K/(2M). Start an l-bit
**dirty** phase register with l=d+ceil(log2(B0+1))+8
among the t wires other than t_last. Add a quarter of
its range and the corresponding shifts, each rounded
down to the grid of step 2^-l. Total circular error is
<=K/(2M)+B0/2^l<=p/32. Toggle t_last by the high bit
of the register both before and after the additions.
Since u is unchanged, only the uniform initial phase
register is averaged. Its signed response to the
intended shift is

    phi(Y) = 1 - 4 dist(1/4-Y/4, integers).

This equals Y for |Y|<=1. For 1<=|Y|<=3 the absolute
deviation from Y is 2(|Y|-1)<=Y^2/2; beyond 3 it is
<=1+|Y|<=Y^2/2. Hence <F,phi(Y)> is at least
<F,Y>-||Y||^2/2 >= Z/2. The rounding loses <=p/8
by the slope in turns. This proves (5) if the promised
additions are realized on every scratch value.

For each modulus, first form a word on u,t adding the
K ternary votes into a small work register modulo m_j
on its valid states, fixing invalid states. On initial
zero this gives b_j. The two predicates for vote +1
and -1 use Q134 probes on the affine injection
u -> (u,t_i) with their fixed polarity and, for the
screen, n-1 equalities and a balanced conjunction.
Depth O(log n) above the probes costs poly(n) copies
by the Q109 triple rules. The predicates do **not**
use any live t wire. A translation in the small work
register is repeated across unused t wires and hence
even. It therefore takes O(2^r) conditional triples
per voter in the full t register, acting on every
pattern. The net operation fixes every other register.

As in Section 3 localize each residue test by cycling
through the polynomially many original work patterns:
translate the pattern to zero, run the residue word,
test b_j on the work field controlling a triple,
uncompute and undo the translation. Commute with the
second triple gated by the original work pattern. An
additional conjunction on lower phase bits may gate
that second triple. Use the bit currently incremented
and two separate spare bits for the local triples;
four triples give a controlled bit flip with the
spares restored. High-to-low controlled suffix
increments implement the prescribed constant shift
for each possible b_j. Neither the work field nor the
two spares need be clean. The l phase bits, work field,
and fixed spares fit among r-1 wires eventually. The
calculation works even on phase states previously
changed, with the original t_i always hardwired into
the probes.

Moduli, values, increments, inverse passes and work
patterns cost only a polynomial factor in n outside

    K 2^r (h+1) 2^o(n) <= 2^(floor(n/2)-6r+o(n)).

This fits L with linear slack. K itself is polynomial
in N and the chosen voters need not all be distinct.
The CRT procedure is merely for adding a known sum of
votes to a phase; there is no use of cryptographic
parameters or unprinted operations.

## 5. A direct condition in terms of actual endpoints

For the screened vector let a(u) and b(u) be the probabilities
over the chosen splice law and pinned inputs of returning
P(u,t), or that same point with only the last bit toggled,
respectively. Both can be calculated by forward contraction,
and for theta=1 one has g(u)=F(u)(a(u)-b(u)). Thus

    Z >= (E_u[a-b])^2 / (E_u[(a-b)^2]+1/K).                      (6)

For example a net excess between delta and 2 delta on
every u gives at least 1/(4+1/(K delta^2)). Already
delta=1/sqrt(K) gives Z>=1/5. Individual signed mean
can therefore be far below p. Outside this example (6)
accounts for every row, including those with b>a.
Conditional scores after screening are not assigned
the original unconditioned mass.

There is a different way to use very rare hits, with a
**linear** rather than quadratic sample requirement in
a common active probability. Use the same K as in (5).
Take the first nonzero vote of K independent pinned paths,
breaking no-hit cases by an independent fair constant.
At a given u, put m=a+b. The expected signed correlation
on that u is exactly

    (1-(1-m)^K) (a-b)/m                                         (7)

for m>0 and zero otherwise. This holds since each
preceding draw is inactive independently at that fixed u;
nothing is assumed independent across inputs. Thus for
example if m>=1/K and a-b>=8p m everywhere, averaging
gives >4p. More generally the full signed average of
(7) is usable. The answer can be oriented globally
according to its actual score.

Here is the gate budget for (7). With voter bits treated
as leaf variables, one ternary multiplexer per voter,
using the screen as selector and its sign as true arm,
gives an O(K)-node formula. The continuation occurs
**once** as false arm. Apply Q130 Section 1 with fixed
eta=beta/2 to get O_beta(K^(1+eta)) bank letters for
XORing the formula times a separate bank bit into t_last.
All bank bits are among the r idle wires. To implement
each bank letter controlled by one external leaf value,
use the same Q134 probes and the Boolean rules as in
Section 4. In the t register an addition of one bank
bit into another is even for r>=3. Its decomposition
costs O(2^r) conditional triples, each evaluated at the
specified **pinned** word input, not a live bank state.
Constant bank letters are ordinary CNOTs or identities.
Run the bank program twice with the separate source
bit complemented in between and restored at the end.
Since only t_last is changed by a completed program,
this adds the formula on all inputs independently of
the source bit's original value. Choose polarity to
add the answer bit encoding the negative sign.

The total log price is at most
(1+beta/2)(floor(n/2)-10r)+4r+o(n)
<floor(n/2)-5r eventually. Thus (7) uses the **same**
literal budget without a K^2 sequential threshold charge.
Selection of the pinned voters may use bounded random
sampling with n^2 binary rejection attempts per integer
draw, charging negligible total change. Alternatively
the following deterministic procedure avoids sampling
and keeps the signed guarantee.

At a step let U be the still-unserved u's. Suppose the
remaining random list after the current choice gives
expected future signed score c(u) at each u, as in (7)
with the smaller remaining length. For a candidate pinned
path let R be the sum over U of F(u)V(u) and let D be the
sum over U of c(u)|V(u)|. Relative to skipping that path,
the expected increment is E[R-D]. Maximizing this
directly by conditional expectations would require
comparing a path to the expectation over its continuation.
This is actually available: R and D are **linear**
sums of functions of single endpoint images, so their
conditional expectations use one-point contractions for
each fixed u and candidate t. Fix t and successive path
choices to never decrease that conditional expectation.
Remove the rows served by this pinned path and continue.
At the last step use the better constant on the remaining
rows instead of the fair tie. The c(u)'s are computable
rationals with polynomial bit length since K=poly(N).
This is a deterministic implementation of the bound (7);
none of U, c, P, or the cover decisions are printed as
tables in the word.

## 6. Rare paths without a probability charge

Take the explicit dictionary of panel witnesses and all
splices at any fixed number of arbitrary cuts, allowing
a different panel path on every segment. Include all
pinned t, with both screened and unscreened voters. Its
size is polynomial in N (constant number of cuts). Here
even a path appearing just once receives full consideration.
Use K from (5). Start R_0=F; at step j=0,...,K-1 choose
a voter v_j maximizing the absolute inner product with R_j.
Put

    c_j=<R_j,v_j>,   R_{j+1}=R_j-c_j v_j,
    Delta=1-||R_K||^2 >= sum_j c_j^2.

Indeed the decrease in squared norm is (2-||v_j||^2)c_j^2.
All c_j have magnitude <=1 and are dyadic of bit length
O(Kn), by direct induction. Zero steps can be padded.

Section 4 prints a word scoring >=Delta/2-p/4. To see the
price with unequal coefficients, put D=K 2^(d+10) and round
D c_j to integers a_j. For b=sum_j a_j v_j the change from
Y=F-R_K to b/D is uniformly <=K/(2D). Use the same CRT
phase with c nearest to -M/(4D), adding the known a_j or
-a_j modulo each small modulus instead of unit steps.
The number of conditional translations does not grow.
Now |b|<=KD<2^(2n), so KD/(2M)+B0/2^l<=p/32 eventually.
The triangle response is 1-Lipschitz in Y, so even after
the initial coefficient rounding the claimed score holds.

If that actual word scores below 4p then Delta<9p. At the
index j of minimum |c_j| the computed residual satisfies

    max_v |<R_j,v>| <= sqrt(Delta/K),
    ||F-R_j||^2 <= 3 Delta.

For the second inequality, |<R_j,F-R_j>| is at most
sqrt(Delta/K) sum_{i<j}|c_i| <= Delta. Expand ||F||^2
and use 1-||R_j||^2<=Delta. Thus any signed combination G
of dictionary voters of coefficient absolute sum B satisfies

    |<F,G>| <= B sqrt(Delta/K) + ||G|| sqrt(3 Delta).

In particular a combination of norm <=1 and B<=sqrt(K)
with |<F,G>|>=9 sqrt(p) suffices for a hit. It need not
be supplied. A fractional cover of all rows by correct-only
screens with total mass <=sqrt(K) and weight exactly one
on each row gives G=F as a special case. Merely having a
correct witness for each row does not give that cover.

**Limit.** The actual paths supplied by a panel for x
are correct at x, not draws from one common law correct
with the same probability at every x. In particular
one cannot substitute a=1,b=0 in (6) or (7) by using
a different panel index depending on the input. The
time-cut bounds in [the companion note](panel-splice.md),
(1), (6), and (7) give different measurable routes to
utility. I have not established enough of any of them
for arbitrary failed games or every short source on
the Q186 law. All constructions are forward calculations
using public tables, with no premise on the algorithm
or on hidden data.
