# A single freely chosen parity instead of a whole-output contest

21 December 2026 on 146675c with direct drafts.
[Checkpoint](one-parity-checkpoint.md), [Q198](../whole-history.md),
[Q199](../selector-chains.md), [Q185](../sparse-routes.md),
[Q134](../component-probes.md), [previous renewal](renew-projections.md),
[contract](../plan.md). **Unconditional coding theorem and
conditional transfer. The single weak vote is not proved.**

Unlike the previous renewal, the first answer need not give
a linear number of output bits. One nonzero linear form per
transformed source suffices. No particular form needs to
succeed, even initially. The form can change on each weighted
call. No erasure or error correcting property of random codes
is used without proof.

## 1. Modified call and conclusion

Take n wires, N=2^n, any fixed polynomial bound on the
positive NOT/CNOT/Toffoli source, distinct wires and rightmost
acts first. All claims are eventual. Write chi_u(y)=(-1)^(u.y).
Use a public short-source endpoint R. For every nonzero
u in F_2^n offer a positive rational distribution w_u on the
original inputs, initially uniform. A successful answer is
**any** such u and a cheap sign H on inputs satisfying

    sum_x w_u(x) chi_u(R(x)) H(x) >= gamma,    gamma=1/64.      (P1)

For Q199 take H=chi_u composed with one actual positive
n-wire word of length <=h, where h is a fixed polynomial
upper bound for R. Alternatively use any designated bit
of a polynomial-size word, with arbitrary polarity. These
are equivalent at polynomial cost by an output linear change.
All scores are computable by the table. The construction
of the answer must be table-only and bounded poly(N) for
the deterministic version below. The separate w_u matter.
The comparison does **not** have to be won by one word on
all distributions or for all u.

Given success on the specified calls for the polynomially
enlarged sources below, the result is comparison B with
alpha=1/64 in Q185, length 2^floor((1-alpha/20000)n),
bounded poly(N) work, positive exact words on every tape
on the same n wires, negligible-in-N gap given both input
spellings including unequal lengths, for nonuniform poly(N)
tests and polynomially many fresh calls. The questions have
polynomial physical depth in n, not Q186's row-mask depth.
No new premise. The search can report blank on any unmet
call; the comparison conclusion requires the guarantee,
not just an exact fallback.

### One account finishes

For each u maintain its own Q198 update. On receiving an
answer update **only that u** by multiplying its weights by
1-eta chi_u(R(x)) H(x) and normalizing, eta=gamma/4. Put

    q=ceil(64(n+1)/gamma^2).

Stop when any one u has q votes. This takes at most
(q-1)(N-1)+1 successful calls. For that u the unnormalized
total at the end is <=exp(-eta gamma q). On a tied or
losing input the unnormalized individual weight is at
least N^(-1) exp(-eta^2 q), by ln(1-z)>=-z-z^2 for
|z|<=1/2. This exceeds the total. Thus a majority of
q signs gives the **exact** chosen bit at every x. The
unnormalized integers after clearing denominators have
O(n+q) bits, independently of interleaving. The compiler
can store N weight tables, but the eventual bit reader
only uses the q votes for the finished u.

This is not yet a whole-image answer. For example doing
this on many linear output changes would allow always
winning on the same form in the original coordinates.

## 2. A family of changes that cannot all report the same bit

Use the following parameters, unrelated to Q199 time:

    c=ceil(2 log2 n),    l=2c,       M=2^l in [n^4,4n^4),
    B=n^2,               T=128n,     t=floor(n/l).

Partition the output wires into t disjoint groups of l
bits and an unused remainder. For each group separately
use its l bits as a seed z, and denote the other n-l
bits by v. This is just a coordinate permutation on y.
The code for a group comprises T independent polynomial
length permutations F_j on (z,v). The **seed is not a
visible linear part of the output** of these permutations.

Partition F_2^3 into the following four ordered pairs:

    000 100,    001 011,    110 111,    010 101.

Their directions are the three unit vectors and their
sum. A nonzero form on three bits is nonconstant on
at least two pairs. Take c copies of this partition
on the first 3c output bits and no restrictions on
the other n-3c bits. There are M cells, each an affine
flat with n-l free bits. Write E_a(v) for the bijection
of free bits onto cell a obtained by selecting one point
of each pair with c bits and copying all remaining bits.
Every nonzero linear form varies on at least M/2 cells:
use any nonzero three-bit component, or an unrestricted
bit. This property would fail for parallel flats.

For one F choose a uniform permutation pi of the M cell
names. For every z independently choose a uniform binary
affine bijection A_z on the free bits. Take

    F(z,v)=E_(pi(z))(A_z v).                                     (P2)

It is a permutation on exactly n bits. Apply the A_z by
controlled linear elimination and offsets with mixed seed
tests; each gate has an unused wire eventually. Apply pi
on the l seed bits by swaps with spares. Then interleave
the pairs of seed bits with the c point-selection bits
and apply the fixed three-bit permutations. A permutation
of three bits uses single-bit neighbors swapped by mixed
two-control toggles, implemented with NOT conjugations.
Use Q24 Section 1 for the other string swaps and borrowed
controls. This costs poly(n), since M<4n^4. All permutations
are literal words; no initialized wires or wide gates are
present in the result. Uniform finite choices can use
capped rejection (n^2 tries per index or column, each with
success at least 1/2), charging negligible exhaustion.

## 3. Uniform separation after the forms are chosen

For a fixed group, except with probability 2^(-Omega(n^3))
over the T changes, the following holds simultaneously for
**all** nonzero choices u_1,...,u_T, even choices made after
seeing the changes. Define

    C(y) = (u_j . F_j(y))_(j=1,...,T).

Fewer than 4B seeds z have **any** input y=(z,v) with
a distinct y' satisfying C(y)=C(y'). The other seed of y'
may be different. The clause about the other seed is needed
for an implementable decoder.

**Proof.** From >=4B bad seeds choose a witness (y,y')
for each with distinct first seeds. Randomly color the
seeds red/blue. Keep a witness if its first seed is red
and its second seed either equals the first or is blue.
Each is retained with probability >=1/4. Thus there are
B witnesses with distinct first seeds, none of which is
the different-seed partner of any other selected witness.
Partners outside these B seeds may repeat.

Fix an ordered list of B such pairs and all T nonzero
forms. In one change F expose pi and A **only at the
outside partner seeds**. Expose the B first seeds next,
one at a time. At each step fewer than 2B assigned cells
are excluded. The conditional probability of a cell where
this form varies is at least (M/2-2B)/M>=1/4 eventually.
For a varying cell the parity at the new input is a fair
bit by the independent offset when its partner was exposed.
For a partner with the same seed use instead the uniform
nonzero image of the nonzero difference under the linear
part of A_z; the probability of disagreement is >=1/2.
This remains true after the preceding comparisons because
the current seed is fresh. Thus all B equalities hold
with probability at most (7/8)^B per change.

The changes are independent for the fixed forms. Union
over at most 2^(nT+2nB) choices of forms and ordered
witnesses. The bound

    2^(nT+2nB) (7/8)^(T B) = 2^(-Omega(n^3))

follows from T=128n, B=n^2. No such union is enumerated
by the compiler. This proves the claim.

### Decoding on almost the whole space

Fix good changes in all t groups and all their selected
forms. For a uniform y the disjoint seeds are independent.
Each group's bad set is a fixed set of fewer than 4B
seed values. Even if the forms across groups were chosen
jointly, the fraction with all seeds bad is at most

    (4B/M)^t <= 2^(-n/3)                                        (P3)

eventually since l=4 log2 n+O(1). This is a fraction
of the output space for a fixed compiler run, not the
probability of a bad compiler run. Bijections pull the
fraction back to inputs without a loss.

At any fixed seed, (P2) is affine on v. For each group
precompute the system relating its T observations to v
for every seed. At full column rank take a fixed left
inverse, compute the unique candidate, and check every
observation. Ignore rank-deficient seeds. Take the first
consistent candidate in that group, and also test it
against **all groups** before accepting. A simpler equivalent
implementation enumerates all group-seed pairs, taking the
first candidate matching all observations. In the first
implementation a group with a good true seed cannot have
another consistent candidate. At such a seed the matrix
has full column rank (otherwise there is a same-seed
collision). Any globally consistent candidate must equal
y, even one generated by a different group. Ignoring
deficient seeds without the final check could otherwise
produce a wrong answer from an earlier group.

There are O(t M) cases. The solves and linear checks use
precomputed constants and balanced XOR, AND, OR trees.
To test a candidate under a different group, multiplex
the M affine maps by its l computed seed bits, not by
an arbitrary truth table on n bits. Total additional
depth O(log n) over the observations and polynomial
size in n. Choose a fixed default if none passes.

## 4. Physical transfer

Use this construction in both orientations R0=P,P^(-1).
For each group and change run Section 1 on R=F_j R0,
including the input reordering for that group. Use a
common polynomial h bounding these larger short sources.
The earlier conclusion supplies one exact observation
of R0(x) per change. The group decoder gives forward and
backward maps with <=N 2^(-n/3) errors each on the good
event. There is no dependence on any spelling in choosing
the observations, apart from the source length promise.

For an arbitrary affine injection of the external context,
each vote bit is available by Q134 after appending the
parity change. The majority of q=O(n) votes is computed
at depth O(log n) with carry-save triples and parallel
final carries as in Q110. The decoder is a further
O(log n) depth. Implement by the Q109 conditional triples,
so total price per requested bit is 2^o(n). All calls to
word probes have the **same original injection**, not
one involving a previously unknown output. Alternatively
use the Q193 internal threshold construction. There are
only polynomially many in n retained vote bits, although
the search makes polynomially many in N attempts.

Use Q185 with singleton lists and the same forward map
as V. Pull the backward error along P; the sum of errors
is <=N^(1-alpha/50) eventually, and all prices fit with
slack. Use its Q110 assembly, verified endpoint, padding
and fallback with the same finite exceptions. Changes,
tables, answers and routes are shared postprocessing,
with only negligible probability of needing the original
spelling at the two honest endpoints if (P1) always
succeeds. The complete comparison then holds also for
unequal input lengths and polynomially many fresh calls.
This uses ordinary conditional compilation, not a vote
gate or a second register.

## 5. A Q199 search for (P1)

For each offered account use Q199's nonnegative graph
vectors with row weights w_u, root [R]_w, terminal [id]_w,
and fixed price

    c_u(x,z)=chi_u(R(x)) chi_u(z) / 2.                          (P4)

It has infinity norm 1/2 and root pairing 1/2. Twice
its pairing with [W]_w is exactly (P1) with H=chi_u(W).
Thus (198.3) and (199.1)-(199.6) apply unchanged: the
root is used only through the pairing, price bound and
the explicit linear score extraction. In the prefix
contraction initialize w_u(x)c_u(x,z) and test return
to x, using the reversed path for W. Do not square the
weight. Negative prices cause no problem since the path
mass is nonnegative. One can try all accounts in bounded
poly(N) with any fixed Q199 caps.

Failure now requires (199.6) for **every** u at the
same call, each with its own history and w_u. Success
of the selector condition for any one of them suffices.
There is a constant-score true witness on the same
underlying gate trajectory for all accounts. It is not
a public selector. A majority of unrelated weighted
parity tests would not be a decoder; the independent
accounts are why exact observations of a fixed chosen
form are available in Section 3.

**First gap.** Prove that for each required transformed
source and state of these accounts some comparison (P1)
can be won, by a selector process or otherwise. A large
coefficient of some word on a *common* uniform law is
not the stated guarantee on the distinct current weights.
The coding theorem itself is unconditional; it does not
certify the price losses or give the missing learner.

[Common parity game](common-parity-game.md) puts all
accounts in the same solve, with N signed coordinates
instead of the N by N graph. Its Section 5 allows score
2^(-ceil(a n)) for any fixed 0<a<1/4 using a smaller
assembly saving as needed. Its history bound covers all
parities simultaneously.
