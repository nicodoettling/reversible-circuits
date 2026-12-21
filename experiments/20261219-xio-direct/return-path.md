# Q140. Shortest paths of sparse transfers on the original wires

21 December 2026. **Author proof, unconditional path and printing
lemmas; not a general comparison proof.** [Contract](plan.md),
[Q134](component-probes.md), [Q32](fixed-subcubes.md),
[earlier lifted path](review-q9-q11/local-path.md).

For *every* two equivalent input words there is an exact path
between them in which one update changes only two consecutive
blocks, transferring a permutation on at most **four points**.
The path stays on the original n bits, at literal length below a
fixed power N^(1-epsilon), and is shortest for its move metric.
No auxiliary wire, new hardness hypothesis or promise about the
input spellings. The construction uses **both** inputs to the
path problem; this is not yet a compiler getting only one.
In contrast to the earlier lifted argument, the alphabet of
blocks is not constant and the steps are semantic on these blocks.

## 1. Deleting points from a permutation

For S a subset of the N=2^n points and A a permutation, let
D_S(A) fix the complement and, on S, follow A to the first
strictly positive return to S. In each cycle strike out all
letters not in S, keeping their own points fixed separately.
Thus inversion commutes with deletion and D_S D_U = D_(S intersect U).
The latter means composition of the *operations on permutations*.

Use the transposition distance d(A,B)=N-c(B A^(-1)) with c the
number of cycles including fixed points. Multiplication by one
swap splits or joins two cycles, and each cycle of length l
can be written using l-1 swaps; hence this is word distance,
invariant under both left and right multiplication.

The operation D_S is nonexpanding for d. If B=(u v) A, the
arrows of A and B differ only on the two preimages of u,v.
On tracing A from S up to each next visit to S, those paths are
edge-disjoint. At most two starting points in S can see a first
discrepancy before or at that visit. The two return maps are
bijections, so coincide or differ by one transposition. Follow
a shortest sequence of swaps to get the general inequality.

For S_j=[0,j), j=0,...,N, consecutive D_(S_j)(A) either agree
or the later one inserts j-1 in a current nonempty cycle. In
the latter case the old predecessor of the insertion site now
maps to j-1, which previously was fixed and now maps to that
site. This is precisely **one** left swap, and increases distance
from identity by one. Empty cycles here mean no previously
retained point from that A-cycle. Discard holds. This is an
exact geodesic from identity to A. If A is even, keep every
second state including the last: the changes are at distance two,
so a 3-cycle or two disjoint swaps. Each retained state is even.

## 2. First return still has a short implementation

Suppose A is supplied as a positive n-wire NOT/CNOT/Toffoli word of
any fixed polynomial length bound s'(n), and D_(S_j)(A) is even.
There is a deterministic bounded poly(N,s') algorithm given that
spelling and j which prints the latter table on n wires in at most

    poly(n,s') N^(1-1/2048)                                      (140.1)

gates for large n. This is an implementation statement only, not
invariance with respect to the spelling. The same bound applies
if a specified transposition on the output is needed to make the
permutation even. We only need the already even case below.

Set H=2^floor(n/64). For x in S_j write t_x for the first return
time. The arcs used by all x in S_j are disjoint, so
sum_x t_x <= N. At most N/H points are late (t_x>H). This bound
is deterministic even for a single long cycle. It holds in
reverse as well. If a final swap is used, override the answers on
the at most two changed points of the relevant table in each
direction. Compute all exceptions by scanning the actual tables.

To justify the literal count, use the deterministic label routing
in Q32 Sections 2-4 at eta=1/64 and z=floor(n/3) live bits in each
direction. Its table, chart choice, label equations and assembly
do not need a short spelling of the *target*: they need an even
table and the conditional label implementations in (32.4).
Do not use the fallback there to print an unknown target. As in
[Q135 Section 5](flat-vote.md), we can supply conditional triples
directly instead of whole-product five-state programs.

For a queried point x outside S_j, start with x itself. Inside,
compute each output bit by XOR of the following terms over 1<=t<=H:

    bit(A^t x) AND [A^t x in S_j]
               AND (AND_(1<=i<t) [A^i x not in S_j]).            (140.2)

The predicate x in S_j is also included. At a late point this
gives zero, to be corrected below. For inverse use A^(-1).
An interval test is a disjoint OR of at most n+1 prefix tests,
hence available at polynomial copies of the input bits via
balanced AND and XOR. Each bit of A^i is read by Q134 using the
actual i copies of the supplied word.

**Injective substitutions and a single sparse correction.** This
changes the proposal loop of Q32 Section 3, not its chart choice.
At an interior transition pick the longer supplied main address
piece, of length a>=h=floor((n-b-1)/2) in Q32 notation. Use the
corresponding orientation (inverse if the piece is on the output).
Only the a bits on that side are fixed so far. The other main
piece has length c=n-b-1-a. For each of the 2^(n-a) strings j'
of missing bits, fill those positions with

    j' XOR (the c other-side address bits, padded by zeros).

Apply the inverse of the corresponding affine chart to obtain x.
For each fixed context this lists all completions exactly once.
For each fixed j' the address to x is an affine **injection**;
the other-side bits are recoverable from the missing bits. This
is why we do not simply pin all missing bits to constants. Q134
acts on exactly the remaining local bits, of which there are
b+1>=3. Its yes action can be any needed triple on those labels,
on the original n wires. Filter all the tag, address, deletion,
projection and literal tests as in Q32. On the input side use the
approximated forward answer; on the output side use the approximated
inverse answer and form all required predicates from that record.

Correct each *parity of record tests* before running singleton
tests. For every exceptional x, at cost poly(n), XOR out its
contribution with its approximate partner and XOR in its contribution
with the correct partner. Gate both by matching the supplied a bits
to the chart of x. In those contexts it appeared exactly once,
even though j' is not fixed as the context varies. Tests of a fixed
record and the address, including any pinned projections, cost
poly(n). The approximated table need not be bijective: correctness
is the equality of each corrected parity with its true value.
Do not test the size of the false candidate list or assume it
has the true tie bound. In particular there is **no factor**
2^(n-a) on the exceptional points. At an endpoint sort the actual
slot being queried is fixed for each comparison position. All
main bits on that side are supplied, with the three temporary pin
bits specialized in each of eight cases. This is already an
injective address on the remaining context. Use (140.2) with
direct scalar overrides, again at most poly(n) per exception.

Each power probe costs <=(1+H s') 2^o(n). A balanced AND of O(H)
tests costs O(H^2) times the largest such cost, up to polynomial
factors in n, by the triple commutator. XOR over H terms costs
another factor H using the common double swap construction in
Q109. The bound for each of the required parities or scalar end
tests, counting every copy, is therefore

    poly(n,s') (2^(n-h) H^4 2^o(n) + N/H)
        <= poly(n,s') N^(1-1/64).                               (140.3)

Indeed b=floor(n/1024), n-h<=(n+b)/2+2. No step requires reading
all n answer wires as a new permutation. The remaining singleton,
ranking, routing and final even correction in Q32 Section 4 now cost

    poly(n,s') (N/2^(b/2) + (2^(5b) + 2^(2b+ceil(b/2))) N^(1-1/64)),

giving (140.1). For finitely many small n>=4 arbitrary sparse
even synthesis by Q24 Section 1 suffices. The polynomial expansions
and the chart search are bounded poly(N,s') work. The original
comparison question does not require covering odd target tables.

**Other uses.** In this proof a threshold can be replaced by any
polynomial-size Boolean formula of logarithmic depth for membership
in S, with the same bound. In fact (140.2) need only be an exact
orientation-specific bit rule off a known list of <=N/H points,
computable by the indicated triple tests under injective affine
substitutions. A repeated arbitrary pin on a noninjective address
is not part of this statement.

## 3. Paths between two arbitrary equivalent spellings

Use chronological prefixes F_i,E_i of the two words, i=0,...,s,
with public identity padding, so F_0=E_0=id, F_s=E_s=P. Work at
n>=4 so all prefixes are even. A state consists of s consecutive
positive n-wire blocks (empty allowed), with prefix permutations
Z_i. Its i-th block implements Z_i Z_(i-1)^(-1). At each interior
i, independently interpolate

    A_i=E_i F_i^(-1),     Z_i(j)=D_(S_j)(A_i) F_i

using just the even subsequence of Section 1 and omitting consecutive
duplicates. Move one i at a time; the updates for different i may
be interleaved arbitrarily. Z_0 and Z_s are fixed. The new Z_i
equals B Z_i with d(B,id)=2. Hence just two consecutive blocks
change and their products change by

    (U,V) -> (B U, V B^(-1))                                    (140.4)

in execution order. Each B is independently printable with poly(n)
NCT gates by Q24, even when the moved points are far apart as bit
strings. The shorter counts here are about the block endpoints,
not a promise that the rest of each affected block's gate syntax
is unchanged.

For each unfinished prefix print Z_i from Section 2 with s'<=2s
and the actual F_i spelling. Print its inverse by reversal. At
the initial and final values use the original prefixes; these
outside values have no cost issue even when opposite choices meet.
Print each affected block by concatenating its two prefix words
in the required order, except use a canonical single letter or
empty block whenever its table is such a gate or identity. Update
only the affected blocks. This makes both root layouts precisely
the supplied spellings with blank padding (canonical order of
the two controls). All other blocks are literally unchanged in a
step. Total length throughout is poly(n,s) N^(1-1/2048), hence
below 2^floor((1-1/4096)n) eventually. There are exactly

    sum_(0<i<s) d(F_i,E_i)/2 <= (s-1)(N-1)/2                     (140.5)

steps for s>=1, polynomial in N and s. No shorter path of these
block transfers is possible: a step spends at most two units of
transposition distance on just one interior prefix. No original
word may differ on the same prefix tables except for the harmless
syntactic conventions already normalized. If s=0 or s=1 there
is no interior prefix and no step. The entire path, including
the intermediate spellings, is obtainable in bounded poly(N,s)
work given both roots.

## 4. A local sufficient construction task

For example, consider one rule taking an s-block layout of the
above bounded total length. It may read the entire layout and
compute the common endpoint. It gets neither an alternative
spelling nor the index of the update under comparison. It
prints an exact positive word of common target length or blank,
with publicly verified syntax and correctness. Require inverse
polynomial success in N on the initial one-letter layouts only.
Seek negligible statistical change in the **entire** response
(including blank) under (140.4), including the reprinting of
the two affected blocks. It suffices to do this just on the
paths constructed above. Different pairs need not use the same
interpolations but must use the same rule.

By (140.5) and the triangle inequality the initial responses
have negligible gap across all equivalent inputs. The same
telescoping works for computational comparisons at nonuniform
polynomial size: select a worst edge and hardwire the two
originals and any path data in the proof. Repeat a public
polynomial number of times with fresh coins to make the probability
of no success negligible (n^2 divided by the success lower bound
suffices). Selection uses the first verified word, with the
padded source on exhaustion and the finite conventions of Q32.
Replacing draws one at a time, including over any polynomial
number of fresh calls, keeps the full gap negligible.

This is a **task**, not an assumption or a claim that arbitrary
reprinting is private. In particular the two affected blocks may
expose both original prefixes. A procedure that releases the
short words of Section 2 has not met the local task. Even exact
coalescence of all prefix *tables* by deleting their points leaves
a last block with table P whose short spelling remains to be found
or compared. Nonexpansion of D_S is not nonexpansion of a printer.

## 5. Checks

From checkout 146675c with the experiment delta, standard library
Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_return_path.py

[Script](check_return_path.py), [raw counts](return-path-results.json).
All permutations through eight points, including the empty and
full retained sets at each size: inversion, return-time budget,
late sets, geodesic increments and paired moves. All swaps on all
permutations through six points for nonexpansion. On 9,616 ordered
pairs of equivalent three-gate layouts on three bits (identity,
NOT and CNOT only, all even) the 23,232 steps give exactly the
predicted distances and two-block identities. These are checks of
the permutation argument, not an implementation of the asymptotic
routing, a proof of comparison, or a claim for odd three-bit gates.

## 6. A weaker quantitative task, with one common insertion address

We can trade the two-block condition for a simultaneous update of
all cuts at one common address. Here there is a specific sufficient
**inverse polynomial** rate even for computational comparison. The
word returned by the hypothetical update, unlike the path spelling
of Section 3, must satisfy the growth condition below.

Start at u=ceil(log2(s(n)+2)) and use stages u,2u,4u,... with
2u<=floor(sqrt(n)) at each stage. The input bound at the stage
is L=2^u. Work with exactly L input slots by blank padding. Give
the update the table P, and for each interior cut the following
short descriptor of its prefix:

* At a root, its actual prefix spelling with blanks in their
  original positions. Use fixed gate conventions throughout.
* For a comparison path from F to E, at j=1,...,N-1, the two
  prefix spellings and index j, specifying

      Z_i(j) = tau^(e_i(j)) D_(S_j)(E_i F_i^(-1)) F_i.

  Here tau=(0 1) and e_i(j) is the parity bit of the deleted
  permutation, so the resulting prefix is even. At j=0 and N
  use just the corresponding root formats. Keep Z_0=id, Z_L=P
  as outside boundaries. Only the table P, not a spelling for it,
  is supplied at the last boundary.

An insertion at address j from S_j to S_(j+1) either holds or
gives a left swap (j v_i) before parity adjustment. In the latter
case the difference at that cut is the product of that swap with
tau, in one of the two orders depending on the old parity. Thus
the same three points 0,1,j and at most one other point per cut
suffice, even if j=0 or 1. Each block is changed only by its two
boundary transfers. These are semantic statements, not bounds on
the number of bits in which two issued messages differ. The
descriptors can be evaluated directly by tables. Section 2 also
allows actual block printing with the parity adjustment, since
L=N^o(1); that step is not necessary in the transfer below.

**Sufficient algorithmic task.** For fixed rationals a>=0, c>0
take a uniform bounded poly(N) procedure on these descriptions with
the following two properties at every scheduled u:

1. Return a positive n-wire word of length <=2^(2u) or blank.
   Verify deterministically and convert invalid responses to
   blank. Require valid nonblank probability >=N^(-a) on root
   descriptions only.
2. With j uniform in 0,...,N-1, give the tester j, both source
   words and the entire response, including blank. The two
   experiments input the j-th or the (j+1)-st description to
   the procedure. Require gap <=N^(-(1+a+c)) for every equivalent
   pair and all polynomial-size nonuniform tests, eventually
   uniformly over these stages. Include the changes of format
   at both boundaries. This is a task to **prove**, not a
   security premise.

By ignoring j the signed differences telescope. The gap on roots
is <=N^(-(a+c)) per draw. Use ceil(n^2 N^a) independent draws
and keep the first valid word; on exhaustion retain the prior
word. A hybrid changing one draw at a time (hardwiring both
roots to generate the others) bounds the gap of this stage by

    ceil(n^2 N^a) N^(-(a+c)) + 2 exp(-n^2) <= N^(-c/2)

eventually. Use a common dummy before accounting for actual
exhaustion. The output is always a new valid input of the next
size, for the same P. No path, index, history or intermediate
word is published.

For completeness the gain compounds even for computational tests
by [Q38](rescale.md) on the fibers of actual words. For a fixed
last test take the oscillation d_i of its expected final answer
starting at stage i, across that entire stage's valid inputs for P.
Round the next extrema out to a grid of mesh h=2^(-O(log N)),
and hardwire the two grid values. An auxiliary test of one update
output estimates its remaining acceptance probability by ceil(h^-2)
independent runs of the actual remaining suffix, clips and rescales
it to the unit interval using the two grid values, then rounds
its acceptance probability to the grid. In unscaled units its error
is <=2h in expectation by the binomial variance bound and clipping;
an interval of zero width needs no test. Hence

    d_i <= N^(-c/2) d_(i+1) + 6h.

For any requested inverse power choose h smaller than that power
divided by 16 times the number of stages. These tests are polynomial
size at the requested power, since they use the actual suffix,
not recursively enlarged tests. The stage count tends to infinity
for every fixed polynomial source bound. Iteration from d_last<=1
gives negligible gap in N. Final positive padding to length
2^floor(3n/4) eventually, the finite conventions of Q32, and
fresh-call hybrids finish the conditional conclusion.

One can instead use the one-cut-at-a-time path of Section 3 with
the same quantitative rate per edge: the extra L=N^o(1) fits the
slack, and the update must then handle the corresponding formats.
In the simultaneous version the factor N in the telescoping is
essential to this calculation. Choosing between the two supplied
root spellings with weights 1-j/N and j/N would have step TV at
most 1/N (when both can be read), but would give no improvement
at the roots. In particular with **hidden** j the telescoping
condition alone is just a rephrasing of a root gap. Revealing j
is intentional. The open task is constructing an update with
both properties; the current printing lemma does not meet the
growth condition or prove the requisite gap.

The Section 5 script also checks all 76,928 simultaneous steps
for those pairs, including 12,008 steps with both interior cuts
changed. On 16 points, 128 affine permutations modulo 16 and
17 retention levels with a one-step truncation give 1,712
noninjective approximate tables. All 17,408 addresses (two
supplied bits plus one bit on the other side) reproduce the
exact projected parities after the one-per-exception correction.
