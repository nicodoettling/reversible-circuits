# Q204. One common distribution and one parity, via lists of rivals

21 December 2026, 146675c plus direct drafts. **Author reduction;
the requested algorithm in Section 1 is open.** No new assumption.
[December B](plan.md), [separate accounts](discovery-resume/one-parity.md),
[Q112](list-reduction.md), [Q185](sparse-routes.md).

## 1. Sufficient task, not a premise about security

Use n-bit positive NOT, CNOT and two-control Toffoli with distinct
wires, rightmost acts first, N=2^n. Put

    K=2^16,   gamma=1/64,   q=2^20,   Q=q^K,   l=ceil(log2 Q),
    d in {floor(n/K),ceil(n/K)},   M=2^d,   B=2^floor(d/2).

All size statements are eventual. All constants here are fixed,
including the very large exponent of the generation polynomial.
For each fixed polynomial source bound seek a deterministic bounded
poly(N) algorithm taking:

* the **table only** of a permutation R promised to have a word
  within the bound, and a specified d-bit output block;
* **one common probability law w** on the inputs, with rational
  poly(n)-bit entries between gamma/(16N) and B/N inclusive.

Return **any** nonzero binary u of length d and one poly(n)-gate
positive word on n wires with a specified output bit and polarity,
giving a sign H(x), such that for chi_u(y)=(-1)^(u dot y),

    E_w H(x) chi_u(R(x)_block) >= gamma.                          (204.1)

An absolute value suffices: orient it from the table. The choice
of u may depend on all data, change arbitrarily between calls
and even be the same u on every call. No need to beat the other
parities, supply a list or handle a different w for each u.
There is a trade: u is chosen within a *specified block*, not
from the full output. The promise remains at **polynomial gate
length in n**. The weight precision needed below is O_q(n) bits
per entry. Restricting to the reached calls suffices.

**Transfer.** Such an algorithm gives deterministic comparison B
with *identical* printed words for equivalent sources (including
unequal lengths). For instance take alpha=1/(8K) and

    epsilon=alpha/(2 * 12^l * 100000).

The point is that the learner need not choose a useful parity for
any prescribed pair of labels. It suffices to separate the truth
from the average of each q-element set of rivals. Q112 can remove
a constant residual ambiguity without knowing how to select the
true label by a cheap vote. We give the argument in full because
a new output chart alone does not force any chosen parity to
separate a particular pair.

## 2. A chart that works for every possible reply

Let v be a law on inputs x and D_x a law on d-bit labels for
each positive-mass x. Assume

    max_z D_x(z) <= 1/q,    p_z = sum_x v_x D_x(z) <= 1/B.

There is a deterministic poly(N)-work construction of a positive
poly(n)-gate permutation F of the label block (identity elsewhere)
such that **simultaneously** for every u != 0,

    sum_x v_x |sum_z D_x(z) chi_u(F(z))| <= gamma/4.             (204.2)

Here and below the rational laws have polynomial bit descriptions.
For independent fair signs b_z consider

    Z = sum_x v_x (sum_z D_x(z) b_z)^2 = A + W,
    A = sum_x v_x sum_z D_x(z)^2 <= 1/q,
    W = sum_(a != b) c_ab b_a b_b,   c_ab=sum_x v_x D_x(a)D_x(b).

The off-diagonal array c is a subprobability, nonnegative, with
each row and column sum <=1/B. Then E W^12 <= C/B^6 for an
absolute constant C. Expand into 12 ordered edges. A term with
an odd incidence count at any vertex averages to zero. For
each remaining equality pattern on the 24 ends, the multigraph
has no loops and each component has >=2 edges, hence at most
six components. Order each component starting with a free edge,
each next edge sharing a specified endpoint with a previous one.
Summing choices in this order costs <=1 for a free edge and
<=1/B for each subsequent edge, even if other restrictions are
dropped. Equivalently expose independent edges of mass c with
a cemetery outcome and require each specified equality on arrival.
There are only constantly many patterns. This proves the bound.

For fixed u != 0 and a uniform permutation F, the signs chi_u(F(z))
are a uniform balanced string. Conditioning fair signs on balance
costs at most M+1 in the moment bound: the largest of the M+1
binomial masses is central. If instead the ordered images of any
<=24 distinct labels are within TV M^(-5) of uniform distinct
images, the moment increases by at most 2 M^(-5), since the
sum of all absolute coefficients in the expansion is <=1.
Consequently

    E_F sum_(u != 0) W_u^12
      <= (M-1) ((M+1) C/B^6 + 2 M^(-5)) = O(1/M).

Here W_u denotes W for those signs. Eventually this is less
than (gamma^2/32)^12. A chart with at most the mean potential
has Z_u <= 1/q + gamma^2/32 <= gamma^2/16 for every such u.
Cauchy-Schwarz proves (204.2).

### Printing and choosing F

Split labels into halves a,b of floor(d/2),ceil(d/2) bits. A
triple of shears consists of

    a += f(b),   b += g(a),   a += h(b)    (binary arithmetic).

Take independent random squarefree polynomials of degree <=23
for every output bit of each function, including constant terms.
On any <=24 distinct arguments evaluations are independent fair
bits: for each point multiply at most 23 affine factors separating
it from each other point, then reduce squares. The evaluation map
is surjective. Print each monomial by a bounded-control flip.
A spare outside the block, restored on every tape, suffices by
[Q24 Section 1](orbit-copies.md); alternatively split the controls
and use the usual four toggles recursively with a borrowed wire.
Degree, not the number of monomials, is bounded by 23.

For any ordered tuple of <=24 distinct labels, after the first
shear all first halves are distinct except with probability
O(1/B): equal second halves force different first halves, and
all other collisions have probability 1/B per pair. On success
the second shear gives fresh independent uniform second halves;
they are distinct except with probability O(1/B). On this latter
success the last shear gives fresh independent first halves.
Couple to iid final labels by using these fresh halves whenever
possible and charging both failures, then charge O(1/M) for
conditioning iid labels on distinctness. Thus every row of the
tuple transition matrix is O(1/B) in TV from uniform. Uniform is
stationary because each realization is a permutation. The maximum
row distance is O(1/B) also between any two rows. By canceling the
common mass of two input laws and averaging the remaining row
differences, each triple contracts TV by that factor. Sixteen
independent triples give <=M^(-5) eventually.

Fix the coefficients in turn to minimize the conditional mean of
the **sum** of twelfth powers above. For each expanded term there
are <=24 distinct starting labels. Propagate their ordered tuple
through the 48 shears, with at most M^24 states per step. The
transition probability for any two tuples is the probability
of a binary linear system on the remaining coefficients of one
shear; the other half must be unchanged. Use elimination, including
when some arguments coincide. Distinct shears use independent
coefficients even under a fixed prefix. Sum over terms and u.
All enumerations, matrix work and exact rational bit costs are
polynomial in N (common denominators can be formed by products
of the input denominators and powers of two for the coefficients).
The selected F has potential at most its initial mean. In
particular no enumeration of all coefficient strings is needed.

## 3. A list for one block

Let y_x be the block of P(x) for the source permutation P. Use
experts (x,S), one per q-element subset S of the M labels
**other than** y_x, initially of weight 1. This is at most
N M^q <= exp((q+1)n) experts. Put

    delta=gamma/4,   eta=delta/4,   T=ceil(64(q+1)(n+1)/delta^2).

Before each of T rounds normalize surviving weights to a joint
law on (x,S), with input marginal v and D_x the conditional law
of a uniform member of S at x. Ignore zero rows. Repeatedly do
the following, renormalizing after **each** deletion, with fixed
priority and ties:

* If v_x > B/N, discard that input and all its experts.
* If p_z=sum_x v_x D_x(z) > 1/B, ban label z globally.
  Delete experts with z in S **or** y_x=z.

Do not reintroduce deleted experts. For each surviving row,
D_x(z)<=1/q. Section 2 applies after trimming. Choose F by
that section and ask (204.1) on the table with F applied to
the output block, with

    w=(1-gamma/16)v+(gamma/16)Uniform.

These entries meet the required bounds. The table still admits
a polynomial spelling in n. No gate of the private spelling is
used for this query. The reply supplies H and a label sign
b(z)=chi_u(F(z)) with E_v H(x)b(y_x)>=7 gamma/8 (the change
of measure costs <=2 gamma/16). For each surviving expert set

    g(x,S) = H(x) ( b(y_x) - sum_(z in S) b(z)/q ) / 2.

This is in [-1,1]. Its mean under the joint weights is at least
(7 gamma/8 - gamma/4)/2 >= delta by (204.2), even though H,u
were chosen after seeing F. Multiply each unnormalized weight
by 1-eta g(x,S). All weights share a denominator dividing a
constant to the T-th power (use fixed multiples of 2q and the
denominator of eta); their sums and normalized laws use O_q(n)
bits. No rounded prices or independence of replies are needed.

**Nonempty and loss accounting.** At any time after t<=T updates
with a surviving expert, total weight is at least (1-eta)^t.
Each input deletion removes a fraction >B/N, each ban a fraction
>1/B, since the probability of containing z as a rival is
q p_z. Each update multiplies total weight by <=1+eta even
without the mean bound. Thus for counts a of discarded inputs
and c of bans,

    a B/N + c/B <= (q+1)n + T log((1+eta)/(1-eta)) = O_q(n),

where log here is natural. To justify nonemptiness without
assuming the conclusion, stop at the first time a>=N/4 or
c>=M/4. Even at that step at most N/4+1 rows were discarded
and at most (M/4+1)N/M lost their true label, since y_x is
balanced. Some row remains and has more than q unbanned labels
other than the truth. Every q-subset of those labels survives
there. The bound just proved precludes either threshold for
large n, since B and M/B both grow exponentially in n. Thus
trimming always terminates, and at most

    a + c N/M = O_q(n) N/B                                      (204.3)

rows are outside the final guarantee. The algorithm need not
know those rows at evaluation time.

**Ranking.** At the end total weight is at most
exp((q+1)n - eta delta T), since trimming only decreases mass.
Any surviving expert with sum_t g_t <= 0 has weight at least
exp(-eta^2 T), by log(1-u)>=-u-u^2 for |u|<=1/2. This
contradicts the choice of T. On input x rank all never-banned
labels in descending order of

    A_x(z) = sum_t H_t(x) b_t(z),

breaking ties by increasing label. Return the first q labels.
At every row not lost in (204.3), if the truth were absent,
q unbanned rivals with at least its score would give a surviving
expert with nonpositive cumulative gain. This also handles ties.
Note that we guarantee neither rank one nor identification of
the correct rank from the predictions alone.

## 4. Paying for the lists and using them

Partition outputs into K consecutive blocks differing in size by
at most one. Run Section 3 on each, also for the inverse table.
Positive input gates are self-inverse, so the two promises have
the same bound. Each orientation has Q=q^K maps obtained by
concatenating one rank per block. The forward list contains P(x)
and the backward list contains x at P(x), simultaneously except
for O_(K,q)(n) N 2^(-n/(2K)) inputs, by (204.3), the union
bound and bijectivity. The maps need not be permutations.

**Reading ranks.** For any fixed label, parallel score counting
on T=O_q(n) signed bits and comparisons with a specified other
score have depth O_q(log n) over binary AND and unary NOT. For
each label count the strictly preceding unbanned labels in
parallel, using the score comparisons with fixed ties. Equalities
to each requested position and OR over labels yield all rank
bits. Bans and b_t(z) are generation-time constants. Using
carry-save triples, final addition and comparison as in
[Q109 Section 4](weak-reversible.md) and
[Q110 Section 4](sorted-mixture.md), a loose total depth is

    2048 d + O_q(log n)

above the H bits: one count of <=M flags per label costs at
most 1024 log2(M+2)+O(log n), and the last OR adds <=2d+O(1).
There is no serial scan of M labels in the depth. With
[Q134](component-probes.md) and the five-cycle rules of Q109
Section 3 this costs at most

    4^(2048 ceil(n/K)+O_q(log n)) 2^o(n) = N^(1/16+o(1))

gates per bit as an exact conditional triple at an arbitrary
affine injection of the other bits, with >=3 local wires. In
particular d is small enough to pay for a full enumeration here.

**Literal menu.** Use only Sections 2-3 of Q185 with every
forward/backward pair. For the charts and masks use the
[deterministic choice, Section 5](discovery-resume/q185-audit.md):
fix chart columns to minimize expected collisions of uncovered
mutual true edges, then affine mask bits to maximize isolated
coverage via the passing-minus-collisions lower bound. After
omitting the heavy fibers (>2^floor(n/4) preimages), expected
collisions per edge over the layers are <=9(n-2), and a mask
of rate p=2^(-ceil(log2(256(n+1)))) gives certified coverage
>=p/2 of the remaining mutual edges each round. The conditional
means require only the public tables. The omitted fibers lose
at most 2Q N/2^floor(n/4) more inputs. By (185.1) with the
actual reader price, each of poly(n) literal words has length

    poly(n) 2^ceil((n-2)/2) N^(1/16+o(1))
      <= N^(5/8)                                                (204.4)

eventually. The large constant Q affects menu counts, not the
exponents. There is no need for the separate selector V of
Q185 Section 4.

Keep precisely the menu images equal to a forward map value
at x, deduplicating by first index and defaulting to the first
menu entry on empty (include an identity menu entry). These
are masks, not a way to filter the printed edges individually.
There are at most Q distinct active images, and the truth is
among them off <=N^(1-alpha) inputs eventually, including the
lost rows and heavy fibers.

**Prefix accounting for Q112.** A generic prefix as long as
N^(1-alpha) cannot be charged once per leaf of the rank circuit.
Use this strengthened invariant instead:

* Every underlying menu word has length <=N^(5/8).
* Require mask and image readers only after an arbitrary affine
  injection followed by an n-wire word Gamma of length at most
  poly(n) N^(5/8), for each fixed polynomial multiplier.

At level zero apply Q134 to the actual concatenations with Gamma,
including the H words. Testing equality to a forward value,
deduplicating, and applying defaults adds O_(K,q)(log n) depth.
The total price is <=N^(5/8+1/16+o(1)), well below
N^(1-z_0) for z_0=alpha/2. For the induction, Q112 Sections
4-5,7-8 **retain the first child's literal menu**. Subqueries
are at the given point v, at tau A_i(v), and at
A_b^(-1) tau^(-1)(v) using a fixed menu word and an affine tau.
No selected function or compiled mask is precomposed. Thus
these prefixes retain the stronger bound, for each fixed
recursion depth. The block-membership toggle of Section 5 is
probed separately; it never becomes a new prefix for a child.
The old upper bound on the prefix term remains valid since
5/8 < 1-alpha. The Q110 final sort needs only identity prefixes.

Apply Q112 Section 8 halving with initial active bound Q,
r=floor(z n/11) and z_next=z/12, for l steps. If the original
source bound is s, use s_0=s, s_(j+1)=2s_j+100(n+1)^2 for
the P tau P calls, up to s_l<=2Q(s+100(n+1)^2). Add the fixed
polynomial chart cost for the individual calls of (204.1).
In particular these calls do **not** require a learner at
the much larger printed length (204.4). Although the numbers
of experts and tuple states are large, all generation loops
including the recursion have bounded polynomial cost in N.

Use the final Q112 Section 6 assembly with Q110 and Q24, table
verification and deterministic positive padding to length
2^floor((1-epsilon)n). Use the finite conventions of Q109
(including the distinct parity lengths at n=1 where a universal
common length for both permutations is impossible; the common
length claim is eventual). At every large enough size all choices
including ties use only the table and fixed public parameters.
The true source may be used for a promised length bound but its
actual length and spelling are not inputs to any choice. Hence
every equivalent pair gives identical complete outputs even
when both descriptions are supplied and any polynomial number
of calls are observed.

**First unproved step.** Find (204.1) from the table in bounded
poly(N) work for every fixed polynomial source bound. The promise
that the source itself gives a perfect parity reader does not
supply such a procedure. Nor is the preceding implication an
indistinguishability assumption or a proof of unrestricted B.

## 5. Checks and scope

[Role 2](constructive-resume/common-weight-checkpoint.md) checked
Sections 1-3 and gives an elementary symmetric polynomial variant
of the update. That variant does **not** visit the same weights.
[Role 1](discovery-resume/q204-audit.md) checked Sections 1-4,
including the prefix accounting, using the earlier compiler lemmas
as inputs. These are internal reviews, not external certification.

[Finite check](check_common_weight.py), [results](common-weight-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_common_weight.py

For eight labels the script computes the off-diagonal twelfth
moment both by all sign strings and by tracking odd endpoints
of edges; it checks the balanced sign law by all permutations.
For 336 ordered triples of distinct labels it builds the exact
shear transition using all functions on each half, verifies
uniform stationarity and measures TV for one initial triple.
It also exhausts 1215 small rank-and-tie cases.

For a **scaled illustration**, 16 rows, 32 updates, eta=1/4,
trim input masses above 1/4 and rival masses above 1/5 (q=4)
or 1/3 (q=2). Try all 30 distinct systems of parity cuts up to
orientation and order, minimizing the twelfth-power potential,
then use the least favorable mask among replies equal to the
true sign with one error on a lightest row. These are scripted
replies **using the truth**, not a learner. With q=4 all 16
rows pass the strict score check from unit weights. From skewed
initial weights one row is discarded and one true label banned,
and all 13 remaining rows pass. With q=2 the fixed chart covers
8/16 and the adaptive charts 14/16; strict comparisons hold on
0/16 and 10/16 respectively. In three bits any three given
labels admit a nonconstant parity constant on them, even after
a chart. This undersized test does not meet the dispersion
hypotheses and cannot be substituted for the asymptotic proof.
The checks exercise small identities and update mechanics only.
