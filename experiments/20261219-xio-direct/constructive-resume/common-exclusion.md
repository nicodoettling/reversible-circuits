# Q204: omit one two-bit value, then orient a balanced bit

Role 2 on 146675c with direct drafts. [Q204](../common-weight.md),
[audit](common-weight-checkpoint.md), [contract](../plan.md).
**Constructive vote and explicit alternative. The coverage
needed for unrestricted comparison has not been proved.**

Use Q204's fixed parameters and one common weight w, including
the specified d-bit output block Y of the actual requested table
R. Use n positive NOT/CNOT/Toffoli wires, distinct wires per
gate, rightmost acts first, N=2^n, all claims eventual. The search
uses only R, w and fixed parameters. No cryptographic premise.

## 1. Balanced read of an arbitrary cheap sign

Suppose G(x) is any unbalanced sign computed by a Boolean circuit
of fan-in two AND and unary NOT, depth O(log n), on x. For
any target sign f there is a literal polynomial-length sign H
with

    E_w f H >= N/(2(N-1)) ( E_w f G - E_w f E_uniform G ).       (E1)

For each nonzero direction t form pairs x,x+t. Use a linear
chart with coordinates (c,j,a), of lengths n-3,2,1, with t
the toggle of a. For either fixed r in {0,1} put

    H(x)=(-1)^(a+r) G(chart^(-1)(c,j,r)).

For fixed x averaging over r gives (G(x)-G(x+t))/2.
Average over nonzero t and scan all choices with fixed ties.
This proves (E1) without an assumption about the bias of G.

There is an implementation detail: flips on an individual
pair of the three-wire register can be odd. At each c take
the four values of G at the four anchors. For each of the
16 patterns choose an **even** permutation of the eight
local labels with the demanded output bit on every label.
There are four positive and four negative signs; after any
compatible bijection swap two destinations with the same
sign if needed. Implement this permutation under the exact
pattern predicate on c. Thus H is a bit on the original n
wires, not a local gadget acting on extra clean bits.

For completeness even permutations here are constant products
of triples: pair up transpositions, decomposing a disjoint
pair via (a b)(c d)=(a c b)(a c d). A context literal
controls a triple by splitting into swaps and using mixed
neighbor swaps of the three bits with an extra control,
a spare context wire restored (n>=5), and NOT conjugations.
A path of neighbor swaps out and back with its last edge used
once swaps just the ends. For AND use the commutator of
(a b c) and (a d e), which is (a b d) in the order
A B A^(-1) B^(-1); if either is absent the result is identity.
For NOT use an unconditional cycle and the inverse of the
conditional one. The recursion costs O(4^depth) copies up
to a constant, including pattern recognition. Affine input
substitutions use depth O(log n) by balanced XORs; the initial
linear chart is printed by elimination. All work and bits fit
poly(N) with fixed bounds. No commutation of context and
an unknown permutation is used.

## 2. A one-sided exclusion sufficient for a real vote

Enumerate the two independent linear forms A on Y as the rows
of a binary 2 by d matrix. Write y=A Y and

    f_u(x)=(-1)^(u.y(x)),     0!=u in F_2^2.

Keep projections with |E_w f_u|<=beta=1/1024 for all three u.
Such projections always exist eventually. For the weighted
law p of Y, max p<=B/M by the cap and balanced preimages.
The sum of squared biases over the M forms on Y is
M sum_z p_z^2<=B by character cancellation. Each nonzero
combination of a uniform independent pair of forms is uniform
nonzero. A union bound gives bad fraction <=3B/((M-1)beta^2).

Seek a cheap rule which on x names **one value z out of four
to exclude**, or abstains. It can be wrong. Put

    a=Pr_w[exclusion issued],   e=Pr_w[issued and z=y].

Then

    a - 4 e >= 3(2 gamma+beta) = 99/1024                       (E2)

suffices. For each u use G_u(x)=-(-1)^(u.z) on an exclusion
and either common sign on abstention. Average over those two
defaults. Averaging over the three nonzero u, a correct
exclusion scores 1/3 and a mistaken exclusion scores -1.
This uses **the same w**. Some choice therefore scores
>=(a-4e)/3. The bias term in (E1) costs at most beta, so a
scan produces H of score >=gamma for the nonzero block mask
A^T u. No true label or exemption bit is needed at run time.

## 3. A table procedure, with arbitrary disjunctions of safe exclusions

Take a polynomial-in-n list of publicly generated Boolean
features phi, including one, each of depth O(log n) with a
fixed bound. For example take all degree <=D squarefree
monomials for a fixed D. At a row region C and value z form
the F2 span

    V(C,z) = span{phi(x): x in C, y(x)=z}.

Issue the first z for which phi(x) is outside V(C,z);
abstain if none. This is safe at every x in C. It tests the
union of **all** affine binary feature equations vanishing
on the z-fiber, not just one trained predictor. Compute by
elimination and check the parity of phi against a basis of
the annihilator, OR over basis members. An empty fiber is
always excluded thanks to the constant. More generally the
features can differ by z and by C.

Optimize the covered w mass over all adaptive input-bit trees
of <=L leaves, L a fixed polynomial in n. At each of the 3^n
ternary restrictions store the best value for each budget
1,...,L. Use the leaf above or split any free variable,
adding the two child optima with positive budgets summing to
the parent budget. These scores are **absolute** masses, not
renormalized conditionals. Induction proves optimality; ties
and unused budget are harmless. The resulting rule has depth
O(log n) after parallel evaluation of all path conjunctions
and OR over the indicated leaf outcomes, regardless of tree
depth. All scans including M^2 projections are poly(N). One
product of the w denominators clears all subtree comparisons.
On a miss of this test, for every retained projection and
every allowed tree, on more than 925/1024 of the w mass
phi(x) is in **all four** corresponding leaf spans (strict
since equality in (E2) suffices).

For example if on a leaf at least one of two unknown binary
degree-D predictions for the respective bits is correct at
each x, then use features of degree <=2D. At a given x the
opposite pair z is excluded: the product of the two indicators
that these predictions differ from z vanishes on the z-fiber
and equals one at x. There is no need to identify the two
predictions, which one succeeds or any preference between
them. Such leaves of total w mass >=99/1024 suffice even
without any promise on the other leaves.

This gives a literal positive vote on a checkable alternative,
not a reason for every short endpoint to exhibit such leaves.
The first gap is obtaining enough one-sided advantage (E2)
or another vote when all four spans persist. This proof does
not assume any extra input promise for comparison B.
