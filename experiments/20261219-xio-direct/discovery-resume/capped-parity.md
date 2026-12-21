# A constant density cap for every parity account

21 December 2026 on 146675c with direct drafts.
[Checkpoint](panels-checkpoint.md), [Q202](../sample-selectors.md),
[one parity](one-parity.md), [common game](common-parity-game.md),
[Q186](../uniform-word.md), [Q134](../component-probes.md),
[Q193](../shared-read.md), [weight clipping](../constructive-resume/source-stops.md).
**New conditional transfer with unconditional code and price
bounds. Not an all-source weak learner.**

Q202's density L need never exceed a constant in the
following variant. Permit an error set in **every** learned
parity. The comparison needs to manufacture just one
correlated bit of a Q186 shear. Thus the parity code need
not identify the entire original permutation on all but
an exponentially small fraction before assembly. The cost
is a different weak-source family, longer than the original
polynomial words.

## 1. Parameters

Take Q186's fixed rational 0<beta<=1/128, N=2^n,
r=floor(beta n), d=floor(r/2^28), p=2^-d, H=2^(3r)
and L_out=2^(floor(n/2)-5r). All statements are eventual.
Use n-wire positive NOT/CNOT/Toffoli words with distinct
wires, rightmost gate first in products. Put

    h=2H,   gamma=2^(-ceil(3n/16)),
    tau=2^-20,      theta=2^-16,     T=128n.

The inputs R to the following call are public-table
postcompositions R=F_j U of a Q186 shear U with the
short changes in Section 3, not arbitrary supplied
polynomial words. Their genuine length is <=h. For each
nonzero parity u give a separate positive distribution
w_u on original inputs, satisfying throughout

    max_x w_u(x) <= 1/(N tau).                                 (S1)

Require a table-only bounded poly(N) procedure to find
**any** u and an actual n-wire word of length <=h with
designated sign H0 (or a parity of its outputs), satisfying

    sum_x w_u(x) chi_u(R(x)) H0(x) >= gamma.                    (S2)

Use the common game's signed or box search if desired.
The history computation there is still bounded poly(N)
with this h, including a Q199 horizon polynomial in N
rather than necessarily polynomial in n. This does not
give the polynomial-in-n horizon of Q198. The root
lookup extension with cost 2^(n/4) is **not** included
in the price below.

If these calls can always be met on the stated family,
Q186's response is obtained at its original price. Thus
for every fixed polynomial source bound comparison B
follows at length 2^floor((1-beta/80000)n) eventually,
same n wires, exact every input and tape, negligible-in-N
gap for the complete words given both spellings also of
unequal lengths, at nonuniform poly(N) sizes and over
polynomially many fresh calls. The call requirement can
be restricted to the distributions reached by Section 2.

## 2. Smooth accounts

For each fixed R start every account uniform. On a
success in account u update only that account. Set

    eta=gamma/4,    q=ceil(64(n+1)/gamma^2),
    g(x)=chi_u(R(x)) H0(x).

Multiply the current w by 1-eta g, normalize to a
distribution v, then put w'(x)=min(1/(N tau), c v(x))
with c chosen to sum to one. All weights remain positive.
Stop when any account has q votes, after at most
(q-1)(N-1)+1 successful calls.

For any comparator distribution a satisfying (S1),
the divergence from a to the current weights decreases
on this account's update by at least

    eta gamma - eta E_a g - eta^2

in natural logs. Before clipping this follows from
ln(1-z)>=-z-z^2 on |z|<=1/2 and the score guarantee.
Clipping cannot reduce the decrease: log(w'/v) is
constant off the saturated entries and smaller on them,
where a<=w'. Hence its a-mean is at least its w'-mean,
which is nonnegative. Starting divergence is <=ln N.
If the majority errs, including possible ties, on
>=N tau inputs, take a uniform on N tau such inputs.
Their cumulative mean score is <=0. The total decrease
then exceeds ln N, a contradiction. This is the capped
update argument of the linked weight-clipping note; the
interleaving of accounts does not affect it.

Sort the weights to determine saturation. In units of
the cap the remaining total is an integer; rescale
the unsaturated numerators together. With common
denominators the added bits per update are O(n), since
the multipliers have O(n) bits and the new denominator
is a sum of at most N updated numerators. The whole
search uses polynomially many bits in N. The final
majority is a function of actual votes, not the weights.

## 3. Separation allowing errors

Use just **one** group of [one parity](one-parity.md)
Section 2. In detail let c=ceil(2 log2 n), l=2c, M=2^l,
B=n^2. Split the output y=U(x) into an l-bit seed z
and n-l free bits v. Use T independent permutations

    F_j(z,v)=E_(pi_j(z))(A_(j,z) v).

Here E is the product of c three-bit partitions into
the pairs 000/100, 001/011, 110/111 and 010/101, with
all other bits free. It embeds the free address into
the chosen cell. The pi_j are independent uniform
permutations of M cell names and A_(j,z) independent
uniform affine bijections of free addresses. Each F_j
uses poly(n) gates by the construction there. Every
nonzero linear form varies on at least half the cells.
All sampling uses the capped generation there.

Except with probability 2^(-Omega(n^3)) under ideal
sampling, simultaneously for **every** choice of nonzero
u_1,...,u_T, the code

    C(y)=(u_j . F_j(y))_(j<=T)

has the following property: fewer than 4B seeds contain
even one y with a distinct y' at Hamming distance
<=2 theta T between their codes. The count includes
different-seed partners.

To prove it, as in one-parity Section 3 extract B pairs
with different first seeds, no such first seed appearing
as a different-seed partner. Indeed color the seeds in
two colors and keep first seeds of the first color
whose partners are identical seeds or of the second
color; the expected retention is at least one quarter.
For each fixed form and change expose the outside
partners first. At a fresh first seed at most 2B cells
have been excluded; the probability of a varying cell
is >=1/4. There the chance of disagreement is >=1/2
by the independent offset or the nonzero difference
calculation in a common seed. The conditional bound
holds for any subset of required equalities. Thus
allowing up to 2 theta T exceptions per pair gives
the union bound

    2^(nT+2nB) 2^(H2(2 theta) T B)
                    (7/8)^((1-2 theta) T B).

Here H2 is binary entropy, and the bound on the number
of exception sets follows by summing binomial probabilities
of parameter 2 theta, each subset through the cutoff
having probability >=2^(-H2(2 theta) T). Since
H2(2 theta)<.001 and log2(8/7)>.19, the displayed
probability is 2^(-Omega(n^3)). Adaptive selection of
the output forms is therefore allowed. As usual the
negligible capped-sampling exception is separate.

Use Section 2 at each R=F_j U to obtain one observed
sign of that R, with possibly different chosen forms.
Convert signs to bits and denote the vector at x by Y(x).
There are at most T N tau total errors over observations
and points. Thus at most N tau/theta inputs have more
than theta T errors. No independence of their locations
is needed. The fraction whose true y has a bad seed
is <4B/M by bijectivity of U.

## 4. A literal one-bit decoder

At each seed z the code is affine on v. Precompute the
matrix, its offset, a full-column-rank flag and a left
inverse when possible. For every seed with full rank
and every error pattern e of weight <=floor(theta T):

1. Apply that left inverse after subtracting the offset
   from Y(x)+e. Check every equation.
2. Contribute the last bit of the resulting candidate
   y exactly if the check succeeds.

Use the XOR of all contributions. At a true point outside
the two exceptional sets in Section 3, its actual seed
has full rank (a null direction would give a collision).
There is a candidate with the true error pattern, no
other candidate within the radius by separation, and
**no duplicate contribution** for that candidate since
the error pattern must be Y(x)+C(y). Thus XOR is correct
there. The resulting sign has uniform accuracy
>=1-tau/theta-4B/M=15/16-o(1). The algorithm does not
recognize the exceptional inputs.

For implementation, pin the last three input bits of
U to one common pattern. On these pinned addresses
compute each contributing bit as the control of a
toggle of the last physical bit, realized by a constant
number of conditional triples on the eight local
patterns. Include the pinned last bit once by an
unconditional toggle if necessary. The final sign
therefore predicts the last output on **unrestricted**
inputs with the same accuracy as on the pinned slice:
the shift of U ignores all three pinned bits. Choose
the best of the eight slices by the table. The other
two bits are restored. An incorrect use would substitute
the pinned address after a nonlinear vote; here every
actual vote is probed on the original injection.

The q votes per observation use the Q193 Section 3
small counters and Q134 leaf probes exactly as in the
common game Section 5. Their conditional bit price
is 2^o(n) q(h+1). The polynomially many observations
and a fixed syndrome check above them have O(log n)
extra depth by binary parity and test trees. This costs
a polynomial number of copies. Concatenating the XOR
of controls charges one complete such computation per
seed and pattern. There is no depth charge on a giant
disjunction. Total log price is at most

    128 H2(theta) n + 3n/8 + 3r + o(n)
       < floor(n/2)-5r.

Indeed H2(theta)<=theta log2(e/theta)<18/65536
(here e is Euler's number), and
128*18/65536 + 3/8 + 8/128 < 1/2.
This includes the M=poly(n) seed factor, pinned-slice
choice, and every copy of the vote word. A single
output bit suffices; no reversible reconstruction of
the other decoded bits is asserted.

All decisions are from the table of U and public coins
when (S2) is table-only. The changes never enter a
compared output as a spelling-dependent copy of U.
The exception of a bad code affects only expected score;
one can measure the actual correlation and give blank
when it is too small. Under the call guarantee the
mean absolute score is >=2p eventually, with slack.
Q186 then gives the claimed assembly including mandatory
verification, exact fallback and finite conventions.

## 5. Effect on the price alternative

This makes L=N max w_u<=2^20 in **every** call. Thus
the original Q202 inequality has a constant cap factor.
The entropy-panel result can take k proportional to n
since D<=20. An additional common-game certificate uses
the covariance of the current weighted parities, not
an assumed orthogonality at later weights. Neither
certificate has been shown impossible at every all-price
history. In particular (S1) alone does not force any
selector to win. The first unproved step is (S2)
on the stated capped family of calls. This route should
not be read as a constant-density result at the original
polynomial physical depth; the length H was used.
