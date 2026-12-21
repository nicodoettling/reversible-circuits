# Selected examples: a compared vote from one parity of one entry

21 December 2026 on 146675c with direct drafts.
[Checkpoint](selected-pack-checkpoint.md), [contract](../plan.md),
[ordinary case](menu-reset.md), [separate count](menu-price-check.md),
[Q112](../list-reduction.md), [Q214](../paired-sections.md).

**Conditional transfer, fixed exponent.** The new task concerns a
batch of independent inputs of the supplied spelling. The issuer
can inspect and fit the entire batch. It can keep private its lists,
the fit, and all but ONE randomly chosen signed vote. Even for
that vote only one input is live. There is no oracle or premise
used here. Producing the compared vote with the stated hit bound
is open. In particular this is NOT a proof from ordinary menus
alone or a proposal to publish the input spelling.

## 1. Parameters and inputs

Positive NOT, CNOT and two-control Toffoli on n wires, distinct
wires, unordered controls, rightmost acts first. N=2^n, any fixed
polynomial bound s(n), rational 0<alpha<=1/4. Use eventual bounds

    e=floor(alpha n/10^7),        p=2^(-8e),    rho=2^(-e),
    E=floor(N^(1-alpha)),         M=2^floor((1-alpha/4)n).

Take an ordinary Q112 cover on the **original** source R only,
table P. Allow q0<=2^e entries, length and miss cap E, success
>=N^(-C) with the Q112 complete comparison including blanks.
Only one successful cover is used, selected after amplification
and full verification. Repetitions and arbitrary wrong answers
are allowed. A pointwise compared sampler of success >=2^(-e/2)
off E exceptions suffices by 2^e independent draws and a union
bound. The cover carries no correctness flags.

As in [menu-reset Section 5](menu-reset.md), take the risks
(x,j) with A_j(x)!=P(x) from that cover. Use cap 1/K per risk,
K=q0 p N. With <=K risks take the first index. Otherwise write
D for the current law pushed to (x,y)=(x,A_j(x)). Thus

    y!=P(x),                   D_X(x)<=1/(pN).

Choose **one** nonzero binary row a by maximizing
c=Pr_D[a P(x)!=a y], with fixed ties. A uniform row separates
each pair with probability 1/2, so c>=1/2. Define

    f(x)=a P(x),    mu=law of x conditional on separation.

Then mu(x)<=2/(pN). A vote V(x) in {-1,0,1} wins weight

    E_D [ V(x) ((-1)^(a P(x))-(-1)^(a y))/2 ]
       = c E_mu [ V(x) (-1)^f(x) ].                           (S1)

This is the gain of an ordinary Boolean test on (x,y): accept
if V(x) is nonzero and agrees with (-1)^(a y). No rival y or
test for membership in a heavy set enters V. The issuer needs
only R, a and mu besides public parameters. In particular f
has a short literal witness by an output basis change to R.
Only actually reached scalar questions need be handled.

## 2. A one-sided batch task with variable section prices

Take a power of two q<=2^e (including q=1), and an integer t
with

    theta=rho/q,            log2(8/theta)<=t<=n.              (S2)

Sample an M by t array X of independent mu addresses with
replacement. Its target row b_r has entries f(X_ri). After
seeing the batch and **using R**, form up to q proposed t-bit
answers per row, blanks allowed. They need include b_r only
on >=rho M rows, with **no** condition on what else is
included or on how those rows are selected. Write

    Z_rj(sigma) = (-1)^(sigma dot proposal_rj)
                 or 0 for blank,     sigma in {0,1}^t.

The following is sufficient to extract a printable signal.
For each j and nonzero sigma choose ONE i with sigma_i=1
for the entire batch. This choice may be different for every
pair (j,sigma) and depend on all data. Supply a binary header
of length at most

    h=floor(M theta^2/10^4).

A fixed bounded poly(N) decoder can use R, P, a, mu, j, sigma,
i, all the other columns, and public or private seed bits fixed
independently of X. Besides these, the header is its only input
depending on column i. It constructs, separately for every row,
a signed test U_r(x), with live address x and values in
{-1,0,1}. It can freely use other rows of the other columns.
This is an information budget **per parity**, not summed over
parities. The section, its fitting procedure and its price can
differ between rows.

For specificity use a signed test given by its two Boolean
indicators, with fixed ties to zero, on x and outputs of
literal positive n-wire words on x, using AND/NOT depth d.
If the longest word has length l, use raw price

    C_r=(l+1)4^d,             Cmax=N^(1-alpha/2).

Allow polynomially many wires in the Boolean description and
polynomial total description in N, but no extra physical wires.
Constants, a sign change and the zero test have constant cost.
**Clip** invalid and overprice tests to zero before use, by the
decoder itself. On the realized array require

    E_(r,j,sigma) |U_r(X_ri) - Z_rj(sigma)| <= theta/8,        (S3)

using uniform indices and charging zero error for sigma=0
(that mode is discarded). This does not require the recovered
parities to form a list at any other point. For example, before
clipping one can allow mean error theta/16 and mean raw price
<=theta Cmax/16, since clipping to zero adds at most one per
overprice occurrence. More generally one pays only discrepancies
after clipping. A discarded row with blank ideal responses costs
nothing if the clipped outputs are zero. Without charge one
cannot silently clip a nonzero response based on its truth.

The batch issuer need pass both checks with probability only
>=N^(-C) for fixed C. They can be checked using P by polynomial
work since 2^t<=N. One can equivalently treat it as an internal
construction with those success and error proofs. All headers
and proofs of fit can be kept internal. See Section 5 for the
precise comparison requirement; empirical fit alone never
implies comparison.

## 3. Extraction: no rejection and no loss proportional to t

On passing, draw a uniform j, sigma and row r. For sigma=0
return zero; otherwise return the actual signed vote

    V(x)= U_r(x) (-1)^(sum_(k!=i) sigma_k f(X_rk)).            (S4)

All the factors after U are a **single constant sign**. For a
failed batch return blank. In empirical averages the live
example is X_ri. For any hit, averaging
Z_rj(sigma) (-1)^(sigma dot b_r) over all sigma gives one,
and for a miss or blank gives zero: pair opposite characters
using a nonzero differing coordinate. A uniform index j thus
gives >=rho/q. The zero mode costs at most 2^(-t). Even with
adaptive choices of the live i, multiplication by (-1)^f(X_ri)
in (S4) gives the entire target character since sigma_i=1.
By (S2)-(S3), on every passing array the empirical correlation
averaged over the draw is at least

    theta - 2^(-t) - theta/8 >= 3 theta/4.                   (S5)

Here is why choosing a cheap live direction after seeing every
example is legitimate. Fix i,j,sigma, the other columns, the
independent seed and one possible header. Then (S4) gives M
fixed functions V_r before drawing column i. The variables
V_r(X_ri)(-1)^f(X_ri) are independent, lie in [-1,1], and their
means are the corresponding correlations against fresh mu.
The chance their average exceeds its mean by theta/4 is at most
exp(-M theta^2/32). Indeed the log moment generating function
of a centered variable has value and slope zero at zero and
second derivative the tilted variance, at most one. Sum those
bounds and optimize the positive exponential moment.

Union over all possibilities, then remove the conditionings:
the probability of any violating choice is bounded by

    t q 2^t 2^(h+1) exp(-M theta^2/32) = negligible in N.

No simultaneous independence of the column experiments is
asserted. In particular the issuer's fitting coins can affect
its choice of header arbitrarily; any coins made available to
the decoder for free must be independent before sampling the
array. The decoder cannot consult the issuer's other headers
unless charged to its own budget. This controls the *selection*
of a test and not just the accuracy of a fixed test.

On a passing nonexceptional batch the mean true correlation
over (S4) is therefore >=theta/2. By (S1) the mean gain is
>=theta/4. Since gains are <=1, a single draw passes gain

    gamma=theta/16

with probability >=theta/8 there. A fresh issuance, including
fitting and returning blank on failure, therefore yields a
verified vote with probability >=N^(-C) theta/16 eventually.
The gain is checked on the actual D at the compiler. This
uses the batch law itself, not acceptance of t-1 independent
uniform anchors of density p.

## 4. Constant exponent through literal assembly

Take ceil(128(n+1)^2 N^C/theta) fresh attempts at each price,
retaining the first passing vote. Exhaustion is negligible in N,
uniformly over honest histories. Do the capped gain update on
the risks, lambda=gamma/4, S=ceil(128(n+1)/gamma^2) rounds,
as proved in [menu-reset Section 5](menu-reset.md). The score
for an image z is the number of retained tests accepting (x,z)
as in (S1). Take the first maximizing cover index. Fewer than K
risks fail to separate, hence the total number of wrong rows is

    <= E+K <= N 2^(-6e)

eventually. This includes the small-risk shortcut. The integer
weights and rational generation have polynomial bit cost in N,
not necessarily in n. For iid sampling from mu use cumulative
integer weights and rejection from the next dyadic range with
(n+1)^2 attempts; abort to blank on exhaustion. The negligible
union cost over all such draws couples to the independent law
used in the proof. All caps on the number of trials are public.

For the [Q110](../sorted-mixture.md) sort use the two original
addresses specified by the insertion, each an affine injection
of its context. One printed vote bit needs at most

    (l+1)4^d 2^o(n) <= N^(1-alpha/2) 2^o(n)

by [Q134](../component-probes.md) and the [Q109](../weak-reversible.md)
conditional cycle rules. Include each repeated leaf, and use
the same bound for any cover word bit. The parity a z, sign,
and zero tests require O(log n) additional depth. Count the
S votes separately per proposed image and compare totals in
parallel. A first maximum requires one final AND over q0;
comparing the two winning indices is another balanced reduction.
The [separate count](menu-price-check.md) gives the loose
depth bound 1024 log2(S+q0+2)+O(log n) above the leaves, also
for this growing q0 (no q0-way test inside a vote). Hence the
price per comparison is at most

    N^(1-alpha/2) 2^o(n) (S+q0+2)^2048 <= N^(1-alpha/3),

since log2(S+q0+2)<=4e+O(log n). This does **not** multiply
by M, by the number of headers, or by the number of unsuccessful
attempts. Only one fixed section from each winning draw is used.

Use b=floor(alpha n/1024) bin bits. The Q110 sort W costs
poly(n) 2^(5b) times that comparison price, <=N^(1-alpha/4)
eventually. Put k'=4e and d0=floor(k'/100). For each low
direction the conjugate cost in Q110 Section 3 is at most

    poly(n) [q0(E+|W|+N/2^b)+E+K+(q0+1)2^d0 N/2^b]
       <= poly(n) N/2^k'.

Indeed log2 q0<=e, d0<=e/25, b>=9000e eventually. Only
the cover words contend for answers; the votes are used
in the sort, not as additional contenders in the intervals.
The [Q24](../orbit-copies.md) assembly on (P W^(-1))^(-1)
then costs, including W,

    poly(n)(N/2^d0 + 2^(28d0) N/2^floor(k'/2)) + |W|.

Here floor(k'/2)>=50d0 and d0>=e/25-1. Thus common length
2^floor((1-alpha/10^9)n) fits with slack. Verify every image,
pad and on failure use the padded original as in Q109, with
finite small-size conventions, including the n=1 parity exception.
All physical words use n wires and every tape is correct.

## 5. Precisely what is compared

Require bounded poly(N) generation and negligible-in-N gap at
every nonuniform poly(N) size, given both equivalent spellings
even at unequal lengths, for the following single output at
the same fixed public scalar question (a,mu):

* fit the batch, checking the hit and price conditions; return
  blank on failure;
* draw one j,sigma,r as above and release just the complete
  signed test (S4), including all words and constants needed
  by its evaluator, or blank.

Joint comparison with the entire batch is sufficient, **not
required**. Nothing else from that issuance may influence the
compiler. In particular no privately selected alternative after
the random draw can be used, even if it has better empirical
gain. The vote itself, and not only its truth table or score,
is compared. A spelling-dependent computation is permitted
inside the issuer, not as an unaccounted public leaf of V.
All multipliers used in (S4) are just a sign; a procedure
using such a sign must include it in the compared output.

Use fresh independent attempts. Start by switching the ordinary
cover attempts, then switch the subsequent draws in order with
the earlier history fixed. For clarity require the issuer
guarantees uniformly on common eligible questions of the given
size, or on all such histories under either input spelling.
The current weights, the question, all postselection on the
actual gain, and the rest of the printing algorithm are
computable from common data and the two given spellings.
Truncate failures to a dummy in this comparison. The gap
multiplier is polynomial in N at enlarged polynomial size;
add the two negligible honest exhaustion probabilities for
the actual fallback and multiply by the number of fresh calls.
This proves the B conclusion **conditional on the constructions**
of the cover and of the compared single draw. No assumption
about the security of any other task is made.

## 6. An explicit format and the missing construction

One sufficient spelling-based format has t ordinary n-wire
input tracks, not tn physical wires in the printer. For each
track use a bank of literal words on its argument. Use arbitrary
shallow Boolean combinations of the track inputs and their word
images to return q strings and validity flags for the row.
The issuer may choose the entire bank and circuit **after**
seeing X. For instance take at most 2^e total words of length
E and at most 2^e Boolean gates of depth <=alpha n/64, padding
q or shortening it as necessary to fit the chosen format.
The entire bank can be one header: it costs
poly(n) 2^e (E+1) bits, less than h eventually. Other tracks
in a row are constants when i is live. XOR the selected bits
of proposal j and gate on validity. This takes O(log n) more
depth for one sigma, and has raw price at most
(E+1) 2^(alpha n/32+O(log n))<Cmax. Thus (S3) holds with
zero error. The source targets in this format are t parallel
copies of the SAME polynomial spelling with a common linear
output bit. The lists may have arbitrary cross-track logic;
independent covers with q choices at each track would instead
give q^t possibilities. The task is to get the *joint* hit
with comparison of one restricted test. A compared complete
bank together with the samples would suffice by postprocessing.

There is a second way to see the price allowance: if every
nonzero character has even one live direction with a short
header and cheap tests, the costs of every other direction
for that character are irrelevant. A common projected list
on the full product is unnecessary. For q=1 the task asks
for a single t-bit answer on fraction rho, with blind rate
2^(-t)<=rho/8. For constant proposals independent of the live
column one can still get gain on a biased f, as (S1) should
allow. Repeated addresses do not invalidate character
orthogonality. At t=1 this calculation cannot give an edge
from membership of both bit values.

**First gap.** Construct the compared specialized vote by
fitting the selected rows, or derive such a fit from ordinary
compared menus on polynomial-size spellings. In particular,
a menu for P at each argument does not provide the bank's
cross-track agreement. In a call on shifted inputs the other
offsets are differences with the live example. Freezing them
while varying it changes the siblings. Keeping the siblings
fixed instead makes the derived source depend on the held-out
column, which the header must account for. Even perfect true
coverage on weighted shifted tuples does not fix that proof:
if D_X is uniform on pN points, the uniform-anchor rule of
menu-reset Section 4 still accepts all siblings with probability
p^(t-1). This explains the charge in that construction only.
The present reduction removes it for the selected-batch task;
it has not removed it from ordinary lists unconditionally.
