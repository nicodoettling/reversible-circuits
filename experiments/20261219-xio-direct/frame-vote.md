# Q192. Buying a list of Fourier coefficients instead of a peak

21 December, 146675c plus direct drafts. [Plan](plan.md),
[Q186](uniform-word.md), [Q191](word-frame.md),
[role 2 vote](constructive-resume/panel-vote.md) Section 4,
[Q134](component-probes.md). **Author transfer using earlier
controlled-probe and dirty-counter constructions, not a proof
of unrestricted coverage.** No additional assumptions.

## 1. Statement

Use the Q186 n,N,r,d,p,H,L. Here z=(u,t), t the r trailing
bits, and the target sign is f(z)=(-1)^last(t) F(u).
Suppose we can select a word w of length <=H by the table
alone, with any effects on all its wires. Let c_a be the
correlations of f with all parities of w as in Q191. Set

    K = 2^(floor(n/2)-10r),    B = sum_(a in A) c_a^2,

where A contains the K largest absolute coefficients
(ties by public order). All quantities are computable in
bounded poly(N), including testing a polynomial number
of candidate w and taking the largest B.

There is a table-only response word of length <=L with
the required last-bit signed correlation at least

    B/2 - p/8.                                                   (192.1)

Thus an average B>=5p on Q186's actual queries in each
required orientation suffices. For example B>=9p on
half the queries suffices, even counting zero on the
other half, by orienting to nonnegative score. Common
table choices give identical word laws. This target can
hold even if no individual parity carries useful score.
It does not require the fourth-energy guarantee of Q191.
One may also select A without sorting, with the same
bound for its retained mass.

## 2. First choose just one value of the unused positions

Form the unprinted rational table

    Y_t(u) = (-1)^last(t) sum_(a in A) c_a (-1)^(a dot w(u,t)).

By orthogonality under the *full* uniform measure, using
that w is a permutation,

    E_t <F,Y_t> = B,      E_t ||Y_t||^2 = B.

The inner product and norm are uniform over u. Choose t0
maximizing <F,Y_t>-||Y_t||^2/2. Then this quantity is
at least B/2. There is no requirement that the selected
parities remain orthogonal for the chosen t0. In particular
this fixes **one common t0**, not a different one per u.
It is chosen by the table, not by inspecting the live
dirty bits of the final computation. Put Y=Y_(t0).

For any real y, the triangular response

    phi(y)=1-4 dist(1/4-y/4, integers)

has |phi(y)-y|<=y^2/2: equality to y through absolute
value one, absolute difference 2(|y|-1) through three,
and at most 1+|y| thereafter. Consequently
<F,phi(Y)> >= B/2. In particular this does not require
pointwise bounded partial Fourier sums.

## 3. Price of the actual word

Here is the specialization of the phase arithmetic in
[panel vote](constructive-resume/panel-vote.md) Section 4.
Use a *weighted* sum with the exact integers N c_a, not
votes sampled according to their magnitudes. Write

    b(u) = N Y(u),   |b(u)| <= NK < 2^(2n).

Choose M the least common multiple of 1 through B0=128(n+1),
with pairwise coprime factors m_j the maximal powers of each
prime <=B0. Then M>=2^(64n). For example each coefficient
of (1+X)^B0 divides M: in its factorial valuation each power
of a prime contributes at most one by the floor identity.
The maximum coefficient is at least 2^B0/(B0+1). All
arithmetic and trial divisions here use polynomial bit cost.
Choose integer C nearest -M/(4N) with a fixed tie. For e_j
inverse to M/m_j modulo m_j and b_j=b mod m_j, the intended
shift in turns is approximated by

    1/4 + sum_j C e_j b_j / m_j = 1/4 + C b/M  mod 1.

Rounding C loses at most NK/(2M) turns. Use
l=d+ceil(log2(B0+1))+8 of the r-1 non-last bits as the
dirty phase register. Round the individual shifts down
to multiples of 2^-l. Total circular error is at most
NK/(2M)+B0/2^l <= p/32 eventually. Toggle the last bit
by the high phase bit before and after the additions.
For a grid shift the fraction of high bits changed under
uniform initial phase is exactly twice the distance to
an integer. Hence the mean sign of the toggle is the
triangular response to that shift. The rounding changes
it by <=p/8. Other work bits have no influence on the net
shift. This proves (192.1) given the circuit calculation.

For each modulus, adding a term uses a fixed signed
integer coefficient reduced modulo m_j instead of unit
increments. Conditionally translate the valid residue
states by the positive or negative constant, fixing invalid
states. The sign predicate is a parity after the word w
on the affine injection u -> (u,t0), plus a constant. It
costs O(n) more gates before using Q134's single-bit probe.
An even translation repeated over spare bits uses O(2^r)
triples on the t register (there is at least one unused
bit to make the repeated translation even). So the residue
accumulator fixes the other locations and has the correct
net action on every initial state, at cost
K 2^r (H+O(n)) 2^o(n) per modulus up to polynomial factors.

For clarity the controller does not assume the initial
residue is zero. For each of the polynomially many original
work patterns, XOR that pattern in, run the accumulator,
apply a triple on local bits conditioned on the resulting
residue, and undo the accumulator and translation. Commute
this with a second triple gated by the *original* pattern
and any prescribed lower phase bits. The two triples on
three local bits share just one label. As in the cited
vote construction, this localizes a desired triple to
the initial pattern; choose the labels for the required
cycle and compose four such cycles for the corresponding
bit flip on all eight local settings. Use two separate
spares and the phase bit being changed. For a suffix
increment test the lower bits before they are changed,
high to low. The order and all lookup constants are
public. The increments implement the rounded shifts for
all valid residues. The work field, two spares and l
phase bits fit among r-1 eventually. This is the same
localization as for unit votes; only the translations
in the accumulator and coefficient C have changed.

Multiplying by the polynomial number of patterns, moduli,
bits, relabelings and uncomputations leaves total size

    K 2^r (H+O(n)) 2^o(n) = 2^(floor(n/2)-6r+o(n)) < L.

Thus the output is a single ordinary positive word on the
same n wires, last bit designated, not a list, a phase or
a real-valued expression. Other outputs need not be restored
for the Q186 subtask. All arithmetic and table computations
are bounded poly(N). The comparison-B conclusion still
requires the Q186 transfer, including its exact compilation
and the as-yet-unproved uniform utility over short sources.

## 4. Consequence for the Q191 example

The identity preword already suffices for (191.4), even
allowing unknown affine relabeling of the sign table when
it has the Q186 shear form. Indeed under squared Fourier
weights the m frequency blocks are independent. Each is
nonzero with probability 63/1024. The mass on frequencies
with at most m/4 active blocks is at least 1-4(63/1024)
by Markov. Their number is at most

    2^m 64^(m/4) <= 2^(5n/12) <= K

eventually since 1/2-10/128>5/12. Affine relabeling only
permutes magnitudes. Thus (192.1) gives constant correlation
even without learning the coordinates in Q191. This is a
second independent way to avoid the nondecreasing search
plateau. It is not a claim that arbitrary short words have
such spectra at identity.

More generally if the Shannon entropy in bits of the squared
spectrum is <=(1-5p) log2 K then B>=5p: outside the top K
all probabilities are <=1/K. That is a measurable target,
not an assumption. A remaining direction is to reduce this
entropy or directly increase B with a table-computable
preword on the actual random full-row parity questions,
including when many noncommuting gates occur in the
unavailable short spelling.

## 5. Arithmetic check

[Check](check_frame_vote.py), [record](frame-vote-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library:

    python3 -B experiments/20261219-xio-direct/check_frame_vote.py

For n=5,r=2 use all 256 control tables, four word lengths
0,12,24,36 with seeds 192 through 195 and top counts
1,4,16,32. On 4,096 trials and 16,384 pin values checked
the common-pin quadratic objective, the true triangular
response by exhaustive high-bit comparison, and the
weighted residue identity for five small moduli. Pin zero
fell strictly below the average quadratic objective in
802 cases. This tests the finite arithmetic only: it uses
a separate numerical phase register and does not instantiate
the asymptotic workspace bound, the Q134 compiler, or the
security comparison.
