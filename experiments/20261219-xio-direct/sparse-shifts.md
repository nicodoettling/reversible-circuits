# Q30. Sparse boundary corrections and one Hamming-distance bit

20 December 2026. **Proved reduction, still missing the short issuer.**
Same [target](plan.md) and source arithmetic as [Q29](shift-bit.md).
This is an independent alternative to [the review, Sections 7-8](
review-q9-q11/half-turn.md). Both give operand width roughly the square
root of the number of rows. Here the honest row, apart from its source
secret, uses only its index and random linear maps independent of the
scalar circuit, column data and all readings. No choice of a shift for
one row depends on a different row's secret. Even a single fixed bit
of the Hamming distance of balanced strings suffices. That bit need
not be the *highest* bit of the entire distance.

## 1. Data-independent row maps

Keep Q29's r=2d ell+2, and use powers of two

    D=2^ceil(a/2),  t=first power >= max(n^2, 2r+8),
    p=64 t D,      g=q/p,      Bc=2^16 D.

Thus E0+H<g eventually. The Bc here counts buckets, not noise values.
We give a new shift rule in place of (29.4). In units of g, call row
i close in column j for shift s if

    dist(U_i(j)/g + s, (p/2) Z) <= 2t.                             (30.1)

Choose the first s_j in {0,...,p-1} minimizing the count. Write S_j
for its set of close rows. For each fixed i, at most 2(4t+1) shifts
place it in the band, also at wrap and for nonintegral U_i(j)/g.
Averaging gives

    |S_j| <= I (8t+2)/p <= D.

Independently choose t binary linear maps h_l on a-bit row addresses,
each with log2 Bc independently uniform output rows. Public randomness
here is fresh internal randomness, not external setup. At column j,
map l, mark precisely the buckets h_l(S_j). Let c_ij be the number of
maps whose bucket for i is marked. Close rows have c_ij=t. For i
outside S_j a map hits with probability at most D/Bc by the union
bound on nonzero binary differences. Independence across maps gives

    Pr[c_ij >= t/8] <= 2^t (D/Bc)^(t/8) = 2^(-t).

The bound is conditional on the readings; there is no need for
independence across i or j. Reject the shift construction on any
nonclose pair with that many hits. The generator can actually test
this. For **every** fixed array of readings the rejection probability
is at most I J 2^(-t), negligible in N. On rejection use a bounded
dummy for this intermediate generation; the usual verification with
true fallback is still required. No sampling until success.

Define the effective, publicly evaluable shift in grid units by

    s_ij = s_j + 8 c_ij.

For a close row translate a value within 2t of the boundary by 8t.
This places it between 6t and 10t from that boundary in the forward
direction, still at least 6t from every other one since p/2>=32t.
For a nonclose row the translation is less than t, so the final
distance to every boundary is greater than t. In both cases the
margin is greater than r+2. The public correction depends only on
the U table modulo Delta and the maps, not on f or on any alpha
given separately.

## 2. Unweighted and balanced versions

Start with Q29's r selectors, including the final one. Take the
first r-1 coefficients rounded as in Q29 to the **new** p grid; use
the integer s_j as the last. For each selector use a block of p
identical copies opposite a unary prefix of the coefficient's length.
This uses rp coordinates. For each l add Bc blocks of eight bits:
on the row side set just the block h_l(i) to ones; on the column
side set exactly the marked blocks to ones. The added overlap is
8 c_ij, exactly the additional shift, with no second rounding.
Both row alternatives have the same bucket and constant parts.
The relevant bit is T_p of the total unweighted overlap. The width is

    R = r p + 8 t Bc = 2^(a/2+O(log n)).

Pad R up to a multiple of 2p with zeros. Write X,Y for the resulting
strings. To make the predicate a Hamming-distance bit use

    x = (X, X, 0^R),       y = (1-Y, 0^R, Y).

Pointwise, dist(x,y)=R+2 |X intersect Y|: the first block counts
equal bits and the other blocks count the two weights. To balance
both sides append their own complements. Both resulting strings have
length 6R and weight 3R. Their distance is 2R+4 |X intersect Y|,
so T_(4p) of that distance is the desired bit. Equal overlap bits
do not assert equal distances. If desired, apply **one common**
uniform coordinate permutation to every operand. This preserves all
answers and makes the marginal of each operand uniform on its weight
slice, not a law of independent operands. Ideal uniform permutations
can be coupled to bounded fair tapes by sequential uniform ranks using
n^2 attempts per rank with a default on exhaustion, charging at most
6R 2^(-n^2) at each endpoint. No permutation is needed for the proof.

## 3. Complete use

With no rejection, the margin above is more than r+2 in the new
units. The same calculation as Q29 (29.5) gives, on both ordinary and
programmed data, exactly

    T_(4p)(dist) = T_q(U_i(j)+g s_ij) XOR f(i,j).

The extra bucket contribution has **no** floor error. The bound rg
on discarded remainders is for the original r numbers, not R.
Simultaneous equality therefore holds for the entire query schedule,
on the programmed law, even though the number of close rows need
not be zero. Conditional on the original choices up to issuance we
need just the comparison of the two lists on these equal answers.
On rejection the comparison is identical because neither list is
issued. At the P11 comparison generate all S_j, bucket marks,
rejection decisions and corrections from the supplied readings with
the same rules, recomputing them at each endpoint. No secret-dependent
check of the changed row persists. The new scalar gap bound is (29.7)
with rho increased by I J 2^(-t) and the missing comparison and
correctness parameters now those for the distance-bit issuer.

The generator enumerates the array for (30.1) in poly(N) bounded work.
It does not print that array. To evaluate c_ij, a map index l costs
a binary matrix-vector product on i followed by a lookup on the
concatenation of j and the bucket bits. An address equality test and
these linear forms have poly(n) five-state price. The price for all
marks is poly(n) J Bc; the sum over t and the modular addition to U
have O(log n) Boolean depth above the lookups. Together with Q29's
original U cost this gives 2^(3h/4+o(n)). As in Q29, with an issuer
saving xi take any fixed scalar saving below min(xi,1/4).

In particular, for a separated encryption implementation a decoder
costing at most R^(2-epsilon) five-state operations on the issued bits,
0<epsilon<=1, would suffice by substituting row and column lookups.
This is a cost allowance, not an available primitive. Merely printing
even the balanced operands has no comparison proof. The public part
of the construction, including maps and marks, is defined without
the missing algorithm.

## 4. Optional weak square

For the unweighted square variant in [the review, Section 8](
review-q9-q11/half-turn.md), this shift rule can replace (F). Recompute
D,p,Bc with a=l and I=M there. The square issuer sees only the actual
encoded operands, not the unrounded correction data. In its random
task compute those operands on noiseless readings, with independent
maps and a common dummy on rejection in the comparison. Count any
rejection as zero success in the weak correctness requirement.
Every test determining s_j and S_j has boundaries at multiples of g;
shifting by Delta f does not change it. Thus the same z charge in
Section 8 transfers **all** choices, including rejection, to the noisy
readings. There is no conditioning of the challenge on the maps, no
need for generation access to a secret during (29.3), and no further
loss for a list of hypothetical rejected trials. Each square's public
cost uses M Bc times polynomial overhead instead of its full area.
The review's final scalar exponent bound is unchanged. This option
still requires the sampled comparison on the **whole** publication,
not a comparison of individual predictions.

**First open step.** Construct the joint short issuer for the one
distance bit, or its weak square version, and prove its complete
comparison. No security follows from balancing, sparsifying or
uniformizing the one-operand marginals.
