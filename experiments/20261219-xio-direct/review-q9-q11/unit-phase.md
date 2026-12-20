# Q91: joint audit and one wide call

20 December 2026. [Q91](../unit-phase.md), [December B](../plan.md),
[checkpoint](unit-phase-checkpoint.md). **Keep: positive reduction,
publisher unresolved.** No blocking issue in Sections 1-6. Section
6 needs only **one** (91.10) comparison per column per direction
of the proof, with its exact input law. The extra wide vector can
stay in the simulated columns. Use the original superpolynomial p
throughout except for a formal scale remark at the end.

## 1. Audit of Sections 1-5

Use the stated N=2^n, q=2^ell, p=2^floor(ell/4), M=q/p,
B=2^(n^2), D=p^2. The ordinary terms are exactly Q91's raw and
selection terms for enlarged nonuniform poly(N) sizes. beta and
beta2 denote actual gaps, not security assumptions.

**Rounding.** If the remainders of U and each selected power
coefficient are u0 and a0_l in [0,M), then

    Y-X A = p c + (e0 + sum_l a0_l - u0)/M

for an integer c including all the modular wraps. The last term
is itself integral by the congruence before division. Its absolute
value is <r+2, eventually <p/2, so the centered choice is valid.
The displayed ranges for Y,X A give |c|<=r+3. This works also
for an empty selection. Multiplication by M in (91.6) removes
the entire carry but does not permit dropping it in (91.7).

**Reading.** The two Z S A terms cancel. The error divided by q
is <=(r+2)/p+r p^3/q <=(2r+2)/p. At odd-entry x the scalar
product with the selected uniform row is uniform by the unit
coordinate. The union of the two circular endpoint bands has
size <=4E+4. The possible sign loss is twice their probability
including the all-even exception, whether or not the program
correlates with that event. A fresh uniform cyclic shift at each
record gives the desired average row even at a fixed real address.
One does not first fix a public preprocessing tape and claim
the bias for that tape. The independent repetition count yields
exp(-m delta^2/8)<=exp(-4 n^2) at each address for m records.
Union bound over <=N addresses suffices.

**(91.7)-(91.8).** In the first change the matrix input supplies
the selector responses before the known offset; all real row data
and S are generated without t. Next restart at the numerical
programmed law. Put b_j=Y_a(j)-X_a A_j. It is fixed by the genuine
raw data before any mask. For a slot moving from x_j+h v to
x_j+(h+s)v use the first query as base for s>0, the second for
s<0, and the step |s|. The reduction knows both supplied queries
and the signed cumulative shifts. Subtract the matching cumulative
shift to form the original x_j for K_j. The other columns use their
own independent masks and the indicated stage of their programs.
The comparison averages over its prescribed selector; fixing raw
data independent of it does not fix that selector. Shared public
tapes must be included exactly as in Section 1. A fixed slot
telescope with idle slots gives J(2r+5) beta, not p unit moves.

The precise conditioning at lines 207-214 is on *prior generating
variables*, not on K,R or any printed transcript. At fixed raw
and selector data,

    (S,x_1,...,x_J) -> (S-v X_a, x_1+b_1 v,...,x_J+b_J v)

is a product translation. It preserves the joint independent
uniform law even for nonunits b_j. Recompute K,R with the original
formulas after substitution. The coefficient of v in K is
X_a A_j+b_j=Y_a(j), and the row residual has +eta_i X_a.
Conditional translation of independent D_i boxes costs <=I r B/D.
Only now use the raw comparison with the supplied common matrices,
known other-row coins, and the common truth row. Y is defined even
on inconsistent raw labels; no carry estimate there. Reverse on
the other spelling. This proves the claimed accounting (91.9).

**Price.** A fixed public input at each position is essential.
Each position has a constant number of permutation bits scanned
by j, and one public control scanned by the shifted row, folded
into the truth table of that scan. Concatenate exclusive address
matches, then use constant-many whole-product tests to select the
even permutation as in [Q10 Section 6](../point-slot.md). This
costs poly(n)(I+J), not I J. The public preprocessing may depend
on Z but not on private query data. The (91.6) operand uses o(n)
depth above scans. Thus the price per record is bounded by
(I+J) I^(1-gamma) 2^o(n), with exponent (1-gamma/2)h+o(n).
Counting, comparison and unfolding across the repetitions add
only 2^o(n), including inverse calls. Use a fixed common padded
schedule. Verification is after all repetitions and before
fallback; replacing failing endpoints costs at most twice the
honest failure, not a sum over intermediate hybrids.

## 2. Section 6 as written

**Correct.** Program y first with z uniform. For z use the
ordinary d-dimensional response on L, add the sampled s y, and
generate y on that same L with known t,eta. This is not a
comparison for a supplied nonuniform matrix (L,y). The second
move in (91.11) has the correct signs: changing (t2,s) by
(-b t,b) changes the non-noise part by b(eta-M e_a), so
zeta'=zeta+b Z v retains z. At fixed narrow and genuine raw
data this is a translation of the independent wide variables,
and x'=x+b v is uniform. Restoring fresh boxes at both ends
costs at most 2 tau, since

    ||b Z v||_(q,1) <= M(r+2)+I(r+3)(1+p)B.

Here M p=q annihilates the carry in precisely the marked entry.
Dividing by W=M 2^(2 n^2) gives negligible-in-N cost. Reverse
the supplied comparison based at x' and use x'-b v for K.
No previously changed program depends on the old wide vector
in the author's two-call path. All assertions concern the joint
laws before conditioning on any response or a successful vote.

## 3. One call instead of the two in (91.11)

**Proved improvement with identical honest issuer.** At column
j, keeping every K fixed, switch directly

    P(Z;x_j) -> P(Z;x_j+w+b_j v).

At this one comparison write

    w*=w+b_j v,    t2*=t2+b_j t,    s*=s-b_j,
    zeta*=zeta-b_j Z v.

These are the opposite signs from the second move in Q91.
They retain z exactly. In the actual generation the new t2*,s*
are independent uniform given the narrow and raw data, and the
wide box is translated. With fresh boxes the comparison is
literally (91.10), based at x_j. For **every** earlier column l
form its already switched query as

    x_l + w* + (b_l-b_j) v.

Both vectors are supplied. Later columns are unchanged. The
original K values use unshifted queries. This is why using the
same w for all columns creates no hidden auxiliary input. No
earlier challenge program survives alongside the current output.

Two endpoint TV charges give beta2+2 tau. In fact beta2+tau
suffices: restrict the comparison test to zeta* in the
intersection of the original product box and the translated
one, returning a constant elsewhere. This is computable with
the supplied narrow and wide data. On the intersection the
point masses coincide, with no renormalization. In the actual
law the remaining contribution to a difference of acceptance
probabilities is bounded by the mass outside the intersection,
<=tau. This uses the same translated measure on both endpoints.

After the J changes use the uniform product translation with
x'_j=x_j+w+b_j v and S=S0+v X_a, at fixed *original* numerical
directions and raw data. Then

    K_j = S0 A_j + v Y_a(j) + w - x'_j,
    R_i = M 1[i!=a] X_i - Z_i S0 + eta_i X_a + D_i.

The extra w is known in the raw comparison and has no spelling
dependence. The rest of (91.8) applies unchanged. Reverse using
the other spelling's own b_j. The resulting single-record bound is

    I (2(b_sel+b_wide) + 2 J (beta2+tau) + 2 I r B/D + b_raw).

There is no need to change the honest masks, accuracy statement,
printed length, or Section 6's comparison experiment.

## 4. Fewer raw coordinates

With the same q,p and the same W in Section 6, take blocks of
n^2 bits, g=2^(n^2), r'=d ceil(ell/n^2), X_i the base-g digits
instead of bits. Use floor((g^l w_j(u) mod q)/M) for the matching
coefficients. The same remainder proof gives bounds r'g+2 and
r'g+3 on error and carry. Replace r by r'g in the numerator
of tau, charge I r' g B/D for the row translation, and use
M(r'g+2)+r' D p for the reading error. All normalized error
charges are negligible: in particular g/2^(2 n^2)=2^(-n^2).
The one-call move handles the whole integer b_j without a slot
count proportional to its magnitude. This saves a factor of order
n^2 in S and R coordinates, not in the exponent of the main
program price.

At a **changed** wide comparison distribution one may even take
g=2^ceil(ell/5), r'=5d with leading zero padding, and
W=M 2^floor(9 ell/40). Then W/q=2^(-ell/40+O(1)),
M g/W=2^(-ell/40+O(1)); the remaining terms have strict slack.
This does not infer a comparison at the new width from the old.

**Formal scale variation only.** As in the checkpoint, replacing
p by a power of two above 64(r+3)/delta and D by 2^(2 n^2)
would allow the original two step sizes to use O(r p) unit
moves with an explicit subpower reciprocal bias. The boundary
charge then only needs to be below delta/4. This is not the
comparison used above. For the main superpolynomial p the
ordinary ingredients and the forward changes above still leave
the short publisher itself unresolved.
