# Q201 and Q203: audit, normalization and a candidate price

Role 2 on 146675c with direct drafts.
[Q201](../linear-advice.md), [Q203](../address-fit.md),
[Q198](../whole-history.md), [contract](../plan.md).
**Keep both as algorithms and conditional transfers. No
unrestricted success conclusion.** Proof audit, not a check
of the scripts. No assumption.

Take N=2^n, a fixed polynomial source bound h (rounded
up, h>=1), g the size of the positive distinct-wire NCT
alphabet with no-op. Chronological words, reversed on
printing for rightmost-first action. Q201 follows Q198
with the reverse padded source in the proof. Q203 uses
the forward permutation and forward candidate throughout.
Do not score the inverse candidate on the unchanged rival
law in Q203. All choices use the table, not a spelling.

## 1. Linear advice

The complete unfolded path mass is charged at the last
layer alone. At a visited node the sum of incoming
magnitudes is at most the recorded mass; this suffices
even when the local outgoing multipliers sum to more than
one. Hence interior caps A and terminal cap one really
do suffice for a positive 1/64 score (with the stated
game tolerance). The step norm bound 2hA includes all
interior incidences, and the penalty on the last slack
is just one.

The matrix inner product of R with the proposed change
is the sum over selected a of the ordinary dot product
of R^T phi_a with Delta_a. If that first vector is zero,
the term vanishes regardless of the reply. Otherwise
(199.2) applies since the normalized direction was
inserted **before** the trial. Its l1 norm before
normalization is <=N ||R||_F ||phi_a||_2 by the N^2
entries. The change norm bound is 2 N W. Completing the
square and using sqrt((x+y)^2+b^2)<=sqrt(x^2+b^2)+y
for x,y>=0 proves the displayed induction. Testing
against theta and the true weighted graph uses
||s_i||_2<=||s_i||_1=1. The root needs the stipulated
unit coefficient, not missing mass on an unavailable
zero. At other cuts it is important to keep the residual
weight on zero, since there is no guarantee of exact
normalization of the retrospective coefficients.

With T=(128 h N W U)^2 the cumulative square-root term
is <=1/64. Since A=8 N W U, all scaled slacks together
with the final slack cost at most 1/64. Thus (201.4)
has slack. For the assignment example the advice vector
has squared norm the number of sets, so the proposed U
is safe. There are polynomially many assignment positions
at the stated k. For polynomials of graphs the coefficient
and probability restrictions are substantive, including
the pre-price availability of features. Coordinates for
every newly observed price, chosen without an a priori
size bound independent of T, are not automatic.

## 2. Address fit

For positive rows of Q the bounds on F and mean score
are valid, including the direction of Jensen in (203.1).
Under R_Q each x retains its original weight; the
normalizer is p_x(Q) separately on that row. Taking
the log ratio to w times Q on the hit event proves
(203.2). For any zero-hit x of positive w one should
restrict the identity to positive p_x before writing
R_Q: the left cost is infinite in the zero case and
the optimizer used by the algorithm always has positive
hits. With q^*_S every positive S path has positive
q^*_S mass, so the same issue does not arise there.
The conditional entropy expansion uses deterministic
pre-letter states and conditioning on x and the prefix,
not an assumption of conditional independence given the
new state. Minimization over S has a zero comparator
by a single genuine word; it is not joint convexity.

In (203.4), G_U is a sum of row-frequency divergences,
weighted by the **posterior** occupancies. A new V
can lose even with a good endpoint score. The count
rule loses at most h ln(1+2g/L)<=delta/32 in expected
log density, including rare edges. Error <=delta/8
in measured decrease gives >=3 delta/8 on acceptance
and <5 delta/8 actual decrease on a failed test.
Thus (203.5) holds with room, but only the sum there
is bounded for a general V. The stated logarithm
expansion works on a mantissa in [1,2], with enough
precision for the binary exponent. All rounding is
after evaluating the unrounded proposal, and the next
policy has fresh prescribed count denominators.

For (203.6) the base comparison in a cell is still
w times q conditioned on that word cell, **not**
the conditioned address marginal of S. Relative
entropy on the cell dominates minus log hit mass
there. Some occupied cell has D_c at most the
displayed mean, so the threshold gives cell hit
probability >=65/128 including equality. Its score
is therefore >=1/64. Using q_c rather than s_c to
average the D_c would not justify this step.

## 3. One further identity on the actual law

Set H_Q(W)=sum_x w_x [W(x)=P(x)]/p_x(Q). The W-marginal
of R_Q is Q(W) H_Q(W). For any proposed path law B,

    -d/dt F((1-t)Q+tB) at 0 = E_B H_Q - 1.

In particular the proposal consisting of the full
posterior word marginal has directional gain
Var_Q(H_Q). The score and this second moment are
computable by two synchronized addresses. A low
variance or small gain for one fixed memory is not
a bound for a separated proposal outside that law.
A useful price therefore asks for new words with
large H_Q, while keeping only the hit vector of the
current law. The [mixture proof](address-mixture.md)
develops this operation and the certificate obtained
when it stalls.
