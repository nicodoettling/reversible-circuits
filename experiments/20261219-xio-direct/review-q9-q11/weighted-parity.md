# Weighted parity: audit, fewer parts and a shrinking gap margin

20 December 2026. **Keep, conditional at internal proof level.**
[Checkpoint](weighted-parity-checkpoint.md). [December B](../plan.md),
N=2^n, rightmost first, same wires, complete output laws and
enlarged nonuniform poly(N) sizes. I find no blocking issue in
[Q85](../weighted-parity.md), including the use there of
[Q84](../protected-rows.md). No additional assumption, tests,
or certification of an underlying primitive.

**Advance.** Sections 2-5 give an alternative proof. For fixed
c, a **constant** number of protected parts suffices, with a
multiplicative bottom loss 1+O_c(n^2 sqrt(r)) plus negligible
additive error. Whole-product arithmetic takes R^chi up to
subpowers with chi=log_(3/2)(8)<5.129 instead of R^25.
The ratio margin eta in (85.1) may even tend to zero with
1/eta=o(n), subject to the price condition (W5). This still
needs an actual weighted publisher.

## 1. Audit of the supplied reduction

Use the corrected dimension D0=k^2+2k+2 of [Q83](../parity-reader.md)
for [X | W], as in [the other review](../binary-route/parity-reader.md).
The weighted vote is one joint program with the same comparison,
not one comparison per output bit.

**Protected rows.** Q84 lines 35-90 with the Q85 part sizes:
write x=M/q,y=M-x. Then s=c+x(c-r)/y and h=(s-r)/(1-2r)
lie strictly between zero and one half eventually. The pre-
permutation row mask is zero on I. Conditional on the fixed
parent pattern, outside I its new ones among the former ones
and zeros have the two independent binomial laws of (84.3).
The full permutation really makes the pattern exchangeable.
At fixed transformation the affine matrix change is a
bijection of the respective fibers, so there is no further
likelihood for the supplied child matrix. Sample the count of
surviving off-I ones first, then the positions, then the
individual marks conditional on the required parity, and use
the common neutral z' for V. Unsupported counts give a common
test value. The comparison includes bank tapes as in Q83
Section 6. The uniform matrix and uniform shifted input for
utility are independent of the permutation, so both signed
first and unsigned second moments hold at each retained address.

The interpolation identity in Q84 lines 96-110 has the right
sign: differentiating gives
x(r-c)(X-1)[L(w)-L(v)] times the shortened product, with X
the indeterminate. Splitting the y-1 equal-parameter factors
between two first differences bounds their joint coefficient
one-norm by O_c(1/y). Hence the second TV cost is O_c(1/q).
For q=2^ceil(2a log2 M), xr=M^(4/5-2a+o(1)), and the two
bound terms (n+1)sqrt(r) and 1/q are o(u). Charge the TV
on both endpoints before raising the ratio to a power. The
root weight tails are unconditional and survive a union over q.

**One-copy layers.** In (85.2) the two branches share A.
Given A and the two share values they have independent fresh
public choices, child banks and coins. The released uniform
translations give the same conditional moments independent
of these share values. Thus one obtains E x(A)^2 and E y(A)^2,
not products of unconditional expectations. For y, apply the
ordinary projection variance bound at each fixed permutation
to the conditional second moment in [0,1] and average by
Jensen. The distinct permutations preserve I. The same proof
applies at the concentration layer to both moments. The
dyadic condition means a common grid of step 2^(-L) with
L=poly(n), not a floating exponent of exponential magnitude.
Then |mu|<=2^L v, v>=u 2^(-2L), |mu|>=u 2^(-L).
The projection term is negligible relative to either needed
power. A negative mu is harmless for even K. For the public
confidence example take the number of examples a power of
two, rounding the sufficient count upward. At fixed matrix,
bank and address the calibration examples are independent of
the actual private response; their conditional second moment
is <=g^2+1/L_examples. They can be simulated on the supplied
bank with their own public tapes.

**Context and constants.** Q84 lines 159-169 use the
[Q54](../counter-product.md) one-incident bound. At each
telescope term the label is the child matrix, image difference
and transformed pattern; the channel contains the neutral
input, bank and all the bit programs. Its fair sign is the
input choice, not a reported vote. The even-minus-odd law
has factor 1/2, canceling the factor two for a Boolean test
of the tensor of two differences. This gives coefficient
one on b_child^2. The reverse lifts choose a permutation
taking the fixed pattern to the child separately on each
part, and an injection with prescribed image of d0. This
is the same quotient-space calculation of Q83 Section 4:
two reverse projections share their prescribed line, and
meet beyond it with probability <=2^(-2D_i). Given either
label, complete a **fresh incident** experiment, using the
supplied bank throughout that experiment. Other repetitions
have fixed telescope modes. Do not retain the old parent
matrix when estimating a fresh conditional mean. Reusing the
same parent in the actual algorithm is accounted for by the
projection estimate, not by an independence claim.

At fixed K, Q=M^4 in the s one-copy layers costs polynomial
size at every prescribed outer exponent and contributes
o(u^K). With R=ceil(1024/u^K) the nonpositive-sum probability
is <=1/128 plus the vanishing moment exception. The proof
multiplies by the true sign only for analysis, so both tie
orientations are covered. The unfixed input choice in the
single-share layer is handled by R additive comparison terms.
The factor 1025 uses u<=1. Q83's remaining depth and proof
budgets cover a larger fixed target exponent before the union
over parts, with all word and source contexts included.

**Arithmetic.** Q85 lines 169-192 are conservative. Use
sufficient signed width including K fractional blocks, all
unit endpoints and sign extension; modular addition then gives
the correct final sign. Triples reduce the count m by
m_new-2 <= (2/3)(m-2), giving <=2 log2 R+O(1) stages.
A full adder fits six layers (XOR may use the two AND/OR
expressions for unequal bits and their negations). The
Barrington cost and even the extra R allowance fit since
(2+25K)a < min(gamma,1/5). The ordinary matrix correction
cost must be included at every copy, as in the draft. No
claim on a selected public matrix or eligibility event is
needed at any stage.

## 2. A constant number of protected parts

Use the Q83 widths, r=M^(-1/5+o(1)), and fixed 0<c<1/2.
Choose **any fixed power of two q** with 1-1/q>2c.
Let x=M/q, y=M-x, and protect the x addresses of the current
part I. Keep the two typical weights of (84.2) with x,y
in place of a,b. Keep all lifts before the final mask as in
Q84: permutations preserve the two parts at these lifts.

Modify only the bottom transformation. Put

    h=(c-r)/(1-2r),       L0 ~ Bin(M,2h),    L=min(L0,y).

Choose L distinct positions uniformly **outside I**. Use
independent uniform D-bit mask rows precisely there, zero
elsewhere. Keep the marks in public data, even when a random
row happens to be zero. Apply the full uniform permutation P
and invertible Q as in Q84, so

    A'=P(A+B) Q^(-1),     z'=Q z + V.

In particular L0 counts trials on *all M*, not just the y
eligible rows. The probability of clipping is exp(-Omega_c(M))
for the chosen fixed q. No address in I is touched. Therefore
the first and second utility moments at each protected position
are still exactly mu and v under the ideal law.

Fix the comparison data d0 nonzero, z and f satisfying (84.2).
Suppose L rows are marked. Let H be the number of the w2 ones
outside I selected, U the number of unmarked ones, and J the
number of ones after masking at marked positions. Then

    H ~ Hypergeom(y,w2,L),       U=w1+w2-H,
    J ~ Bin(L,1/2) independently of H,      W=U+J.              (W1)

Here W is the full child weight. The uniform row permutation
makes the output pattern conditionally uniform at this weight.
The law of the image difference d'=Q d0 is uniform nonzero
independently, and the child matrix is uniform on the required
fiber at fixed transform.

For the incident reverse sampler, given W draw L,H with masses
proportional to the clipped binomial mass for L, the indicated
hypergeometric mass, and the fair binomial mass at W-U. Draw
L0 conditionally if needed. Pick H off-I ones and L-H off-I
zeros uniformly to mark. Choose the J final ones among these
L uniformly. This specifies f+B d0. Draw each marked row
uniformly with the required parity against d0, all other
rows zero. Draw P uniformly carrying that pattern to the
supplied one, Q uniformly taking d0 to d', then take

    A=P^(-1) A' Q+B,       V=z'+Q z.

This sampler uses the neutral input, not the chosen endpoint.
Use a common test value on unsupported weights. The finite
draws have poly(N) bit descriptions and use Q83's conditional
tape rules also for public tapes. This is a fixed-index
construction, not a resampling of a particularly favorable
weight.

## 3. Multiplicative transfer of the gap

Here is a useful stronger bound than small TV alone. For any
0<=g(j)<=1 on counts 0,...,M,

    E g(W) <= (1+O_c(n^2 sqrt(r))) E g(Bin(M,c))
               + exp(-Omega_c(n^2)),                            (W2)

uniformly over the two typical weights. The constants may
also depend on the fixed q.

For comparison only, use L0 without clipping and set
U*~Bin(M-L0,r), J*~Bin(L0,1/2) independently given L0.
Then U*+J* has exactly the Bin(M,c) law: mix M independent
choices of rate r or rate 1/2 bits with respective probabilities
1-2h and 2h, and forget the choices. In particular no PGF
comparison between two different variances is needed.

For (W1) keep |L0-2hM|<=n sqrt(M); then L=L0=Theta_c(M)
and M-L=Theta_c(M). Keep also

    |H-L w2/y|<=n sqrt(M r),     |J-L/2|<=n sqrt(M).

The discarded probability is exp(-Omega_c(n^2)). For the
hypergeometric estimate one can expose the w2 positions of
the ones in a random ordering of y positions with L marks.
The conditional-expectation increments of the final hit count
are bounded by one: changing the next hit to a miss changes
that conditional expectation by at most one by swapping two
positions. The bounded-increments tail at w2=O(Mr) suffices.
The other two tails are ordinary binomial bounds. On these
events, (84.2) gives

    |U-(M-L)r| <= 3 n sqrt(M r).

Conditionally on the retained L0, all but exp(-Omega_c(n^2))
of the U* mass has |U*-(M-L)r|<=n sqrt(Mr), by the binomial
tail and Mr exponential in n. For any such u*, and every
retained U,J, compare the probability at J for a fair
length-L binomial to its probability at J+U-u*. The shift
has magnitude <=4 n sqrt(Mr), and all intermediate indices
are within 5 n sqrt(M) of L/2. Adjacent mass ratios there
are (L-j)/(j+1) or its reciprocal, hence their logarithms
are O_c(n/sqrt(M)) in absolute value. The total factor is

    exp(O_c(n^2 sqrt(r))) = 1+O_c(n^2 sqrt(r)).

Sum against g(U+J), extending the shifted sum to the whole
binomial. Average over central u* and divide by their total
mass, then average the retained U and L0. Restoring the
discarded probability proves (W2).

Apply (W2) to the absolute conditional signed gap at weight j
of the completed test from Section 2, using zero off support.
Given weight j the transformed pattern is uniform and the
rest of its joint context is exactly the indicated conditional
kernel. Under the original iid leaf law, the average of these
**absolute** conditional gaps is at most beta: a nonuniform
test can hardwire one orientation bit for each of the M+1
counts and complement its output as necessary. The count is
in the disclosed pattern and the advice costs poly(N). One
does not estimate the gaps or condition the leaf premise on
one count. Consequently the bottom cost at every typical pair
is at most

    (1+O_c(n^2 sqrt(r))) beta + exp(-Omega_c(n^2)).              (W3)

This argument includes all the weighted-vote programs jointly.
The extra masks, permutations and incident sampler cost only
bounded poly(N) work, including any public examples. The
ordinary utility is unaffected even if the leaf votes depend
on the entire bank. Use the same q independent part programs
on the same parent input, comparing by a telescope as in Q84.

## 4. A direct carry-save price

For R signed binary words of poly(n) bits each, suppose each
bit program costs at most H in summed options, including all
its copies below that bit. Sign extend first to a width
sufficient for the final sum, and work modulo that width.
The sign of the sum can be issued at price

    poly(n) H R^chi,     chi=log_(3/2)(8)<5.129.              (W4)

Here log R=O(n). This claim includes allocation of all R
inputs; it does not multiply the answer by R again.

Convert whole-product predicates once to controlled double
transpositions by [Q47 Section 3](../redundant-frames.md)
and simplicity of A5. The price is constant times H.
Thereafter a bit program with this action can control any
conjugate at no further copy cost, by relabeling all options.
Thus XOR concatenates one copy of each operand, and a
controlled three-cycle costs two copies: for example

    (12)(45) (23)(45) = (123).

For an AND of inputs b,c take the commutator of the b-controlled
(12)(34) and the c-controlled (123). It is identity unless
both bits are one, and then the product of two distinct
nonidentity elements of the Klein four group on {1,2,3,4},
hence a double transposition. It costs two copies of b and
four of c, counting inverses. These are literal word operations
with no extra lookup position for conjugating constants.

For each triple of bits a,b,c output the sum a+b+c and the
shifted carry

    maj(a,b,c) = a + (a+b)(a+c)        over F2.

The sum uses one copy of each. The carry uses seven copies
of a, two of b and four of c. The total is thus eight, three
and five copies respectively in the two output words. Group
whole integers into triples at each stage. Order the three
arguments by their **public template costs** to minimize
the weighted sum. Averaging over their six orderings shows it
is at most (16/3) times their original total cost. No choice
depends on a bit value. A high carry is discarded modulo the
width; a missing low digit can be treated as an empty identity
program. Leftovers pass through unchanged.

There are at most log_(3/2)(R)+O(1) stages by the recurrence
on m-2 in Section 1. The initial total is
R times poly(n) H. Multiplication by the per-stage costs
therefore gives exponent **1+log_(3/2)(16/3)=log_(3/2)(8)**,
not just the stage exponent. Taking R=3 and three identical
costs gives 16 copies across the first two outputs, rather
than 16/3 copies overall. Finally a carry-lookahead addition
and sign bit cost poly(n) copies because the width is poly(n).
This proves (W4), including the overhead of fixed signs and
allocation. No new gate library or scratch space is used.

## 5. Margin may shrink

Here is the quantitative version. Use the Q85 leaf task and
ordinary inputs with fixed c. Allow explicit rational sequences
0<eta<1 and 0<u<=1 of poly(n) bit descriptions, with
1/eta=o(n). As before require mu^2/v>=u and beta<=(1-eta)u
eventually at each enlarged size. Let K=2^s>=2 be the least
power of two meeting

    1025 (1-eta)^K < 1/(32 C1),        C1=16 (4097)^2.

One can also take a public larger power K=o(n) meeting the
inequality. For the least choice K=O(1/eta)=o(n), since
(1-eta)^K<=exp(-eta K). Use an explicit uniformly computable
schedule; comparisons on the rational powers need only
poly(n) bits. A sufficient condition on the price is

    limsup [ chi K log2(1/u) / log2 M ] < min(gamma,1/5).        (W5)

All the rates are meant uniformly over the public width
range. For fixed eta, one can take any fixed power a with
chi K a < min(gamma,1/5) instead of the smaller sufficient
choice in Q85. For any constant u>0, even eta=(log n)/n
eventually works for this implication. It is not a claim
that such leaf rates have been attained.

**Comparison budgets.** Number the one-copy layers j=1,...,s
upwards and write b_j for the charge after j squarings.
By (W3), b_0/u <= 1-eta+o(n^(-4)), since (W5) gives
u^K >= 2^(-O(n)) and sqrt(r)=2^(-Omega(n)). Use the proof
budgets

    Q_j=ceil(n^16 u^(-2 * 2^j)).

Q84 Section 3, before rounding up the tensor coefficient,
gives for x_j=b_j/u^(2^j)

    x_j <= x_(j-1)^2 + O(n^(-8)).

Indeed each 1/sqrt(Q_j) is <=n^(-8) u^(2^j), and the
projection term divided by u^(2^j) is smaller still.
For large n, x_0<=1-eta/2 and the same cap propagates by
squaring plus this error, since eta is much larger than 1/n.
On [0,1] the squaring map is 2-Lipschitz. Thus

    x_s <= (1-eta)^K + o(1)

by adding at most K times the initial and per-level errors.
The descent budget satisfies

    sum_j log2(Q_j+1)
      = O(s log n + K log(1/u)) = O(n).

This is why a fixed budget M^4 at **every** one of a growing
number of levels is not used. Q54 is linear in the incoming
test size apart from the polynomial factors in Q_j and
auxiliary work. The single telescope at the concentration
layer costs at most polynomial size since R=ceil(1024/u^K)
is poly(N). The remaining Q83 schedule adds O_A(n) log
budget for any fixed desired decay exponent A. Conditional
tape rounding adds poly(N) 2^(-n^2) in total. Intermediate
bounds use the full prescribed child label marginals, and
the weight-dependent incident sampler may hardwire the
fixed parent data. The construction itself does not use any
proof budget, count-specific test, or gap-dependent advice.

**Concentration.** The Q85 second-moment recursion on [0,1]
gives v_s<=v^K+O(K 2^(1-2D0)); the mean is >=|mu|^K.
Both v^K and |mu|^(2K) are at least 2^(-poly(n)) by the
grid bound, K=o(n) and (W5). Thus the additive terms are
still negligible relative to the targets. The next lift has
the same conditional variance bounds. Q85's Chebyshev estimate
gives error <=1/128+o(1), and the comparison is at most
1025 (1-eta)^K+o(1) <= 1/(16 C1) eventually. There are
l-s-1 >= log2 n + omega(1) higher levels since K=o(n).
Hence Q83's required ceil(log2((A+4)n)) strong levels
fit for every fixed A. The linear comparison telescope for
any levels left over and the part union cost poly(n);
atypical parent weights retain the Q84 tail.

**Printing.** Products of K signed dyadics, including
correction signs, have poly(n) bit width. Even a balanced
tree of K multiplications of depth O(log n) each adds only
O(log^2 n) Boolean depth, so whole-product expansion costs
2^o(n). Each child path is public; precompose its lookup
options with the path permutations as in Q83. The D_i
parity corrections, all bit programs and conversions together
cost at most 2^o(n) (M^(1-gamma)+M^(4/5)) per repetition.
There are R repetitions with all their disclosures, not R
independent comparisons with one common public tape. Use
(W4) on their exact signed sum, then the Q83 constant-copy
rules up the remaining O(log n) levels, and a constant number
of part programs and their membership tests. The result is

    2^o(n) R^chi (M^(1-gamma)+M^(4/5)),

with strict fixed saving by (W5). The size of the offline
generation including examples and the complete bank remains
poly(N). Apply [two legs](plain-iid.md) with d=1/2, Q80 and
the unchanged separate array and outer qualifications. As
in Q85 this would give exact word action on every tape by
the honest verification and fallback, and negligible-in-N
comparison for both sources and polynomially many emissions.

**Unresolved.** Supply the actual short publisher satisfying
the weighted ratio and complete comparison simultaneously.
Neither (W2) nor the estimate for a public weighted example
is a proof of that missing property.
