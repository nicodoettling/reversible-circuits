# Q163: clipped energy and literal signed totals

21 December 2026 on 146675c with the direct drafts.
[Q163](../pool-energy.md), [Q161](../weak-pool.md),
[Q162](../scatter-cycle.md), [literal majority](literal-majority.md).
**Keep, conditional.** No blocking error in the concentration,
selection or counts. The same stated budgets work at
**u >= T^(-1/20)**, with the same beta <= u/(2^24 C).
For the span version replace the sufficient lower bound on
alpha0 by 2 T^(-1/20) as well. This is a calculation on
the proposed transfer, not a weak issuer or independent
certification of the external upwards arguments.

## 1. Position and clipping

Use the Q161-Q163 address and independent padding rules.
In particular there are B=2^(2 floor(v/8)) blocks,
T=2^v, t=T/B, M1=R M. For each fixed address j and
any statistic H_j of the expanded call let f_j be
its mean given all B blocks. Put

    a_ij(w) = E[f_j | block i=w] - E f_j.

In the product space the B centered functions on their
own coordinates are orthogonal; subtracting their sum
from f_j-E f_j leaves squared norm
Var(f_j)-sum_i E a_ij^2. At the *same* w the squared
norm of their average is therefore <=Var(f_j)/B by
Cauchy-Schwarz, not by independence at that w.

At old address x the translation pi sends w to a block
with the identical marginal distribution for fixed pi.
The conditional mean averaged over insertion position
and translation, minus the grand mean, is the pi-average
of these centered averages at (pi(w),pi(x)). Indeed
the pi-average of E f_(pi(x)) is the grand mean.
Jensen and transitivity give the bound
sum_j Var(f_j)/(B M1). There is **no** extra variance
from the differences among address means. The padding,
translation, placement, setup and vote coins must be
fresh for each vote. For one fixed row the corrected
signed outcome depends on the genuine data only through
its block after multiplying by the desired sign. This
uses the common calibration and (161.4); selection of a
clipping level is *not* made inside this calculation.

Apply the bound first to y_j Z_j and then, after fixing
a good clipping level, to y_j clip_H Z_j and to
(clip_H Z_j)^2. Conditional Jensen bounds their average
variances by s,s,H^2 s, respectively. The mean of
the last statistic is <=s. For 4s/mu<=H<=8s/mu,
the clipping loss is <=s/H since (|Z|-H)_+<=Z^2/H.
The clipped grand signed mean is >=3mu/4. The bad
probabilities for conditional mean below mu/2 and
second moment above 2s are therefore bounded by

    16 s/(B mu^2) <= 16/(Bu),
    H^2/(B s) <= 64/(Bu).

On the good event the sum of l=ceil(256/u) independent
corrected scores has mean, in the correct orientation,
at least l mu/2 and variance <=2 l s. Including ties
in failure costs <=8 s/(l mu^2)<=1/32. The 1024 groups
are conditionally independent before selection. At least
512 failures cost <=2^1024 32^(-512)=2^(-1536).
No tail bound on the average conditional error alone
would justify this step.

## 2. Selecting without knowing the moments

Use the fixed common dyadic scale; equivalently rescale
all scores by its positive unit. A p-bit magnitude then
needs at most p+O(1) candidate powers of two plus no
clipping. The minimum positive grid value a obeys
s>=a E|Z|>=a mu. If 4s/mu is in range, the next power
(including equality) suffices. If it exceeds the range,
use no clipping; the fourth-moment estimate uses the
actual maximum in place of H and the mean has no loss.
All this is for **one fixed distribution-dependent**
candidate, not a choice to be found by the reduction.

After constructing all votes, measure errors for each
candidate over all M1 addresses against the actual row
answer and select the first minimizer. This is available
at designation in Sim as well. Pointwise the error count
cannot exceed that of the fixed good candidate. Only
this deterministic inequality is needed after selection:
neither the selected votes nor the candidates need
remain independent. Use fixed alternatives and row flags
without changing any common address function per row.
The selection and all votes are formed before the Q162
outer scattering shifts are used to decode. A vertex
must not be given those shifts, the incoming dictionary
or a shift-dependent layout. As in Q162, the marginal
vertex input conditional on the shifts is unchanged.

For the whole row a single Markov bound suffices at the
M1/1024 cap. The total designated Boolean charge is at most

    81920/(Bu) + 2^(-1526) + 257/(16384 C),     C=2^100.

Indeed 1024 l <= 1024*257/u, each vote uses one raw
change including setup, and selection, inversion, all
copies and clipping levels are common postprocessing
of these same votes. Use the same dummy at designated
overflow during the vote changes. Only the Real-side
verified overflow requires the utility charge. At the
new bound B u >= T^(1/5)/4, so the total is eventually
<1/(16 C). There is no charge per address or per row
in this last comparison. The deterministic Real error
cap still needs its clear overflow branch.

## 3. Five-state cost with signed scores

Use two nonnegative p-bit magnitudes per clipped value
(positive and negative parts), with p=poly(n) including
any guard for absolute value of the most negative input.
Thresholding, sign correction, magnitude conversion and
clipping have bounded-fan-in depth O(log(p+2)); a sign
correction can also just interchange the two parts.
Use one common scale. Retain
p+ceil(log2(l+1))+1 bits per unsigned total. All partial
integers are nonnegative and their sum is invariant,
so no high bit of a shifted carry can be lost.

Apply the literal schedule **to l integers**, not to
bits as l p unweighted votes. Each output bit of a
triple is either parity (three copies) or the carry
at the previous position (twelve copies). In the
notation of literal-majority, w and v commute and
v^z w^x=v^(x XOR z) (wv)^x, so the carry identity
continues to hold bitwise. At each stamp combine only
equal stamps, send parity to s+102 and carry to s+230.
The potential sum of 2^(5s/1472) starts at l and cannot
increase, since 2^(510/1472)+2^(1150/1472)<3.
The 2^(s/64) cost bound therefore gives l^(23/5)
per retired bit independent of p. There are O(log(l+2))
retired integers per total. Reduce them by ordinary
carry-save and finish with parallel carries, compare
the two totals and take the outer majority. This
costs poly(n) copies: the finishing depths are
O(log log(l+2)+log(p+2)+log n), including all bits
needed for comparison, and 1024 is constant.
Both totals use the same l draws. This works even
at zero total and with deterministic ties.

Thus the multiplier on the largest per-vote budget
is poly(n) l^(23/5), **not** another l times this.
This includes simultaneous global and batch schedules,
and polynomially many clipping alternatives. As
l <=257 T^(1/20), the exponent loss is 23/100:

    global  <= poly(n) M1 / T^(27/100),
    group   <= poly(n) T^(48/100).

These are inside the draft's 1/4 saving and 1/2
group exponent. In particular with t>=T^(3/4) the
group term also saves 27/100 before subexponential
factors. The R readdressings and outer majority are
polynomial; the original weaker (161.8) follows.
For reference the same two advertised intermediate
budgets allow any fixed exponent up to 5/92 in place
of 1/20, since (23/5)(5/92)=1/4. No wider-alphabet
interface or borrowed selectors are needed.

## 4. Energy and independent exact counts

The orthogonal projection identity holds for whichever
span was selected on that outcome, not only a fixed
one. In the joint L2 norm a uniform rounding error
e0=2^(-n^2) gives mu>=alpha-e0 and
sqrt(s)<=sqrt(alpha)+e0. If alpha>=alpha0>=2 T^(-1/20)
then (alpha-e0)^2/(sqrt(alpha)+e0)^2 >= alpha0/2
eventually. Use u=alpha0/2 and its corresponding beta
requirement. Offline rational elimination alone does
not pay for reading or storing the rounded projection.

Independent derivation of the [finite counts](../pool-energy-results.json)
in the [script](../check_pool_energy.py), without running
a campaign:

* Of 7^4=2401 ordered quadruples, zero sum requires
  balanced signs at each nonzero magnitude since each
  larger magnitude exceeds three times the previous.
  There are 1+3*12+3*6+3*24=127 such quadruples
  (zero, one pair, two equal-magnitude pairs, two
  different-magnitude pairs). Thus 1137 have positive
  sum, plus 12 outlier laws gives 1149. No quadruple
  is clipped: at maximum absolute magnitude A,
  4s>=A^2 and mu<=A.
* For c copies of 1 and one power-of-two outlier a,
  the upward-rounded level changes a iff
  4(c+a^2)/(c+a)<=a/2, or (a-8)c>=7a^2. For
  c=128,512,2048 this holds for 0,3,4 outliers,
  respectively, including equality at c=512,a=64.
  Total changed: 7.
* The partition loop counts 2^5 3^5=7776 ordered
  sign and cell assignments. On a nonempty cell with
  total S and size k both inner products get S^2/k
  before the 1/5 normalization. Empty cells contribute
  zero. The two-block inequality in the script is
  the first orthogonal calculation at B=2.

The first missing input remains a genuine short
issuer with the joint estimate and energy on the
specified law. Nothing here asserts its existence.
