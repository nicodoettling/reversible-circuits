# Q206 checkpoint: opposite matching and projection audit

Role 2 on 146675c with direct drafts. [Q206](../corrected-tests.md)
Sections 1-3, [two-fiber](../discovery-resume/two-fiber.md),
[contract](../plan.md). **Keep** as an unconditional algorithm
and conditional transfer at the requested scope. This is a
proof check, no new premise and no universal correlation claim.

## 1. Which matching, and what is counted

N=2^n, any fixed polynomial spelling bound h>=1 (integer,
rounded up), n positive NOT/CNOT/Toffoli wires with distinct
wires per gate, unordered controls and rightmost acts first.
Let G be the alphabet including an internal blank; use
chronological paths of h letters and print in reverse order
without blanks. Use the actual designated wire; a global
polarity has no effect on the pair score. At least one of
the n choices has an exact word by the opposite-pair promise.

Use alpha=1/256, nu=1/128, omega=2^(-ceil(nu n)),
J=2^floor(63n/64), tau=2^(-ceil(15n/32)). All estimates
eventual. With e the fraction of unseparated pairs,
S=1-2e+mu^2 with |mu|<=e. Thus -1<=S<=1 and S=1 exactly
when e=0. This is the **negative** of the centered Q205
score; no use is made of the different uncentered acceptance
in the opposite version of two-fiber.

Here is my check of the population implication. The two
target classes have masses p_+,p_- summing to one under
the clipped w. In the nonconstant branch |p_+-p_-|<rho,
where sqrt(tau)/16<rho<=sqrt(tau)/8, so both classes have
mass >=1/4. The maximum atom in either conditional law is
<=4/(N omega)<=1/J, since 4J<=N omega eventually.
Select exactly J distinct points per class by the two-coordinate
rounding in two-fiber. For a fixed sign its plus count has
both exponential moments bounded by the independent Bernoulli
ones: the product on that subset is concave or affine on a
rounding line of fixed sum. For sample means the resulting
two-sided deviation bound at s=tau/16 is
2 exp(-J s^2/16) per class. This does not treat the chosen
points as independent.

Conditional on both selected sets, use a uniform bijection.
The pair product mean has expectation A_+ A_-, for A_+,A_-
the **empirical** means. A transposition of images changes
the product mean by at most 4/J. Revealing the permutation
step by step gives conditional ranges <=4/J by the same
coupling. A centered variable in an interval of length l
has log moment at most t^2 l^2/8, by bounding its tilted
variance by l^2/4. Thus 2 exp(-J s^2/8) suffices for the
third deviation. There is no within-class diagonal correction
for this bijection.

On the joint good event replacing A by population means a
moves the squared grand mean by <=2s and the product by
<=2s. Including the random pairing error gives <=5s<tau/2
in (206.2). The number of answers, even with both polarities,
is at most 2n |G|^h. Since J tau^2=2^(3n/64+O(1)), the
union failure is negligible in N. Consequently every actual
absolute hit there has **positive** S>=tau, and

    |E_w f H| >= |a_+-a_-|/2 - |p_+-p_-| |a_++a_-|/2
              >= sqrt(tau/2)-rho >= rho.

On arbitrary panels or outside the event the absolute hit
alone does not imply this. Verify orientation and correlation
on the table. Sorting the erased matching preserves S. A
lower bound on hit probability per reached call survives
subtracting both negligible tails (concentration and capped
integer sampling); no guarantee averaged over unrelated
earlier histories is being substituted. Fresh attempts with
the two-fiber cap then give negligible exhaustion probability.

Two-fiber's clipped vote count O((n+1)/rho^2), the short
words and its threshold readers cost N^(15/32+o(1)) per
bit. The limit 1/2-2 alpha is 63/128, greater than 60/128.
The error count 2n N omega <= N^(1-alpha/50) and the two
orientations give the stated Q185 interface. With those
physical results as inputs the saving is alpha/20000 =
1/5120000. Uniform polynomial caps, shared coins and table
choices give equal entire words up to the verified padded
fallback, including unequal source lengths, both descriptions
and polynomially many fresh calls with nonuniform poly(N)
tests. This last assertion needs the search success floor.
All tapes are exact by the downstream verification and
finite conventions.

## 2. Projection order

All norms count the same paths in G^h. Write T=S^k for
pointwise multiplication, lambda=tau^k, I=I_(2k)(B),
U=I_k(B), Y=(Id-P_I)1. The generating functions in I_j
are products of b in B with r_e or 1-S and S^i for i<j.
Each is zero on every promised path for this wire. Hence
Y=1 on those paths, ||Y||^2=<Y,1>, and the energy lies
between one and |G|^h on a promised wire. **Stop a wire
when Y=0** before testing (206.7): its vacuous inequality
would otherwise allow an update of zero decrease. A wrong
wire with Y nonzero is harmless under its cap.

For any proposal C, let V=(Id-P_U) span(B,C). Delete linear
dependencies, test the two Gram forms on V first, and
extract from a nonzero b with ||T b||^2>=lambda^2 ||b||^2
by successively conditioning the two sums on one common
next letter. The ratio is a convex average over positive
denominators; on zero denominators the numerator is zero
pointwise as well. A nonpositive pivot of the negative
difference form, including zero, suffices by completing
squares after prior positive pivots. A zero-dimensional
V supplies no direction. The final ordinary word has
|S|>=tau including equality.

On a failed test, a=P_V Y satisfies <Y,a>=||a||^2. Write
a=g-u, u=P_U g, g in span(B,C). Then (1-T)g belongs to
I_k(B union C) by the geometric sum. Both u and Tu belong
to I, the latter by the reserved k levels. Thus
A=(1-T)a belongs to the **new** ideal. If ||a||>=2 lambda
||Y||>0 then

    <Y,A> >= ||a||^2 - ||Y|| ||T a|| >= ||a||^2/2,
    ||A|| <= (1+lambda)||a|| <= 2||a||.

Therefore A-P_I A is nonzero. Its exact projected energy
decrease is <Y,A>^2/||A-P_I A||^2, which lower bounds the
decrease from adding all C in the sense that the latter
is **at least** this amount. This gives >=||a||^2/16
>=lambda^2 ||Y||^2/4. If C is empty this cannot occur:
after a score miss on that V the gain condition must fail.
The full I is not interchangeable with U here: it can
supply an orthogonal subtraction, but its product by T
is not automatically available in the new ideal.

With b0=h ceil(log2 |G|), after ceil(8(b0+1)/lambda^2)
accepted decreases the energy would be at most
2^b0 exp(-2(b0+1))<1. Hence on a promised wire one
cannot just consume that cap. At fixed k the cap is
polynomial in N and 2 lambda < N^-c eventually for
k>32c/15. This needs the correlation guarantee on
the actual history with that k. It is not legitimate to
take a bound c depending arbitrarily on k and apply the
last inequality afterwards.

## 3. Arithmetic and scope of the cap

For example store S by direct sum over O(J^2) endpoint
comparisons with two moving addresses each, width
O(J^2 N^2+1). A generating product uses a fixed power
of this polynomial width times one bounded test width.
The number of generators is O(k(J+1)|B|), polynomial
for fixed k and fresh menu caps. Sum by direct sum,
multiply by tensoring on the same letter, sum over
letters one layer at a time, also for prefix-conditioned
tests. Fixed polynomial bit caps on stored tests suffice:
clear each layer's denominators once, then the path count
and internal indices add O(h log(|G| times width)) bits.
Form each projection anew from an independent sublist.
Common denominators and minors of polynomial-size rational
Grams give polynomial bit bounds. The sequential projections,
elimination and extraction need only fixed further levels
of this calculation **per round**. Neither projected a nor
a pivot solution is automatically stored with fresh bit cost.
If fresh tests use earlier data they must honor the same cap.

The proof gives a genuine blank alternative. It does not
imply that a fresh small-width generator capturing inverse
polynomial correlation exists at every residual. Followups:
[corrected cuts](corrected-cuts.md) reoptimizes the old terms
at every compression boundary; [full shift](corrected-lift.md)
also accounts for terms outside the multiplication reserve.
