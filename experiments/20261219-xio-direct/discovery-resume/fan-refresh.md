# Coupling all mirrors across a center

21 December 2026 on 146675c with direct drafts.
[Checkpoint](fan-refresh-checkpoint.md), [arc moves](arc-issuer.md),
[two-name blocks](two-name-refresh.md), [Q220](../arc-balls.md).
**Exact star update and weighted whole-star algorithm. Comparison
inequality proved; uniform bound for the full marker open.**
Use the positive n-wire NOT/CNOT/Toffoli conventions of Q217,
rightmost acts first, N=2^n, any fixed polynomial initial bound.

## 1. Move the orientation out of the acceptance test

Let J=(g_1,...,g_m) be the current binary template and T the
involutory marker. Use two mirror blocks with exactly one center
on, both arms in each block using the same mask in opposite
orders. The line before the held marker has fixed action B.
Call the active code x, its trajectory X:

    X_0=T,  X_i=g_i^x_i X_(i-1) g_i^x_i,  X_m=B.              (F1)

The other mask is completely free. Thus for two identical
templates the orientation is fair, the dormant mask uniform,
and x uniform among the H successful masks in the uniform
component law of Q220 Section 2. In particular one may
**always** redraw orientation and dormant mask independently
after each update of the active mask. This is a joint update
of both sides: if orientation changes, copy the new active
mask into the other block, not the old dormant mask. It
preserves B exactly. There is no H/2^m factor. Of course
moving the same active code alone does not forget it.

The same decomposition works for two different public
subcubes of masks on the two sides. With sizes d_L,d_R and
successful counts H_L,H_R, the two weights are H_L d_R
and d_L H_R. Draw accordingly and use the exact conditional
laws. A zero weight need not be sampled. This argument
does not assume uniformity of a code conditioned on an
arbitrary number of marker tests is easy.

One exact update counts paths at each distinct X_i using (F1),
adding multiplicities even when both branches agree. Backward
drawing proportional to the predecessor counts samples the
conditional law. This couples a center crossing arbitrarily
many **different** mirror names in one step. At a double
swap, every X_i is among 3 binom(N,4) permutations; there
is no dependence exponential in the number of crossing
conflicts. At full T use the following bounded variant:
build the same forward diagram, initially {T}. If allowing
either bit would make the next layer exceed a public cap D
in union size, record the actual bit there and advance by
only that choice. It is a bijection so the cap is met.
Otherwise retain both. Decisions depend only on previously
recorded data, not an unrecorded suffix. Thus the active
mask partition is invariant under the conditional redraw;
the beam contains its supplied path. The endpoint still
has to be imposed. If two starts record the same data they
give the very same output law. This rule can expose many
bits on a large marker.

## 2. Keep the path but not its pinned bits

Here is an alternative for arbitrary T,B. The randomness
is **shared across all partial paths reaching the same
image**. It works even when no predetermined small group
contains the prefix differences. Internal cuts i=1,...,m-1
have arbitrary public positive rational scores r_i(Y) on
images. Use polynomial cost and bit sizes; e.g. integer
scores of polynomial bit length. Take W>=2 polynomial in
N,m. Start with unit prefix mass at T. At each internal cut:

* Propagate both choices in (F1), adding masses, giving a(Y).
  Put p(Y)=a(Y)r_i(Y)/sum_Z a(Z)r_i(Z) on the support.
* Draw W slots from p independently except that one uniform
  slot is **forced to the supplied X_i**. Denote multiplicities
  by c(Y). Keep mass a(Y) c(Y)/(W p(Y)).

At m propagate and keep B. Draw a whole path proportionally
to its retained weight by backward sampling as above. Nothing
is printed about the forced positions. The planted path
always survives. At most 2W images occur before each draw.
There is an exact small arithmetic implementation: after
the draw masses are proportional to c(Y)/r_i(Y). Discard
the common scalar; backward probabilities use the previous
layer's stored ratios and the incoming labeled edges. Thus
there is no recursive denominator explosion. Rational draws
use Q217 capped sampling with the input retained on failure,
adding negligible error over polynomially many calls. Every
tape has the same B. The repeated Q217 wrapper is unchanged.

For the proof use the **unforced** experiment as base
measure, retaining all scalars. A successful code v has
weight A_v=product_i c(V_i)/(W p(V_i)), with zero after
disappearance. Let Z=sum_v A_v over successes. Forcing v
has likelihood A_v, by conditioning at each step. The final
draw has probability A_y/Z. The ideal kernel is therefore

    K(x,y)=E[A_x A_y/Z],                                      (F2)

using zero when Z=0. This proves reversibility for the
uniform successful law. It needs no enumeration of this law.

## 3. Two trajectories, with a bound on all false supply

Force x and y into **distinct** uniform ordered slots at
every cut, even where X_i=Y_i. Write E_xy for this experiment,
D=m-1, and q=1-2/W. For m>=1,

    K(x,y) >= (1-1/W)^D E_xy[1/Z]
           >= (1-1/W)^D / E_xy Z.                            (F3)

Indeed at a single step the likelihood for the two slots is
c(X)c(Y)/(W(W-1)p(X)p(Y)) for unequal images; for equal
images replace the numerator by c(X)(c(X)-1). In either
case the product of the two single likelihoods dominates
1-1/W times this quantity. Both paths remain present.
The first inequality permits clipping: a huge expectation
of Z on rare trials need not be paid.

There is a linear formula for the last denominator. Let
P_ij be unweighted propagation from i to j acting backwards
on functions by summing over all intervening bit choices;
h_i=P_im 1_B, h_0(T)=H. Use all internal cuts, without the
deterministic cap of Section 1. At i the conditional mean
row of retained masses is exactly

    q a + (a r_i)/W [ delta_(X_i)/r_i(X_i)
                         + delta_(Y_i)/r_i(Y_i) ].            (F4)

Hence the expectation is the deterministic transfer with
these rank-one additions. Only the two supplied trajectories
need serve as reset states. As a quantitative consequence put

    D_j(x,y) = max (P_ij r_j)(z) h_j(v) / (h_i(z) r_j(v)),     (F5)

over 0<=i<j, z=X_i or Y_i, v=X_j or Y_j. Denominators
are positive. Then

    E_xy Z/H <= product_(j=1)^D (q+2 D_j(x,y)/W).             (F6)

Expand (F4) into resets and unaltered propagations. From a
reset z at i (initially T at 0) to a reset v at j, the
factor apart from q's and 1/W is (P_ij r_j)(z)/r_j(v).
The h ratios telescope with the final h at the last reset.
There are two choices per reset even at a coincidence.
Summing over subsets proves (F6). No h_i or D_j is needed
at issuance. In particular a separate arbitrary scaling
at each cut cancels. An absolute upper proxy approximation
on every layer is not required.

For example, if all pairs have sum_j max(1,D_j(x,y))<=C
for a public polynomial C, take W>=16(C+1). Equations
(F3)-(F6) give K(x,y)>=1/(2H) for every pair, since the
numerator is at least 1-D/W and the denominator divided
by H is at most exp(2C/W). Repeat n^2 times to get
negligible TV, using the common half-uniform component.
It even suffices for each x that at least 3H/4 choices
of y have the bound: two good sets intersect on >=H/2,
giving pair overlap >=1/4 at every step. This applies to
any original mask, including unequal source lengths. An
empty template is trivial. All assertions concern the
same binary line and no added physical wires.

One explicit score option counts continuations matching B
on a fixed tuple of points. It is computable by propagating
the tuple and the target images backwards through the same
conjugations, with at most N^(2k) states for k fixed points;
at the starting cut test that the incoming image sends the
resulting tuple to the required tuple. Add a positive tiny
rational to avoid zeros. One may also minimize such counts
per image or use the Q150 Gram proxy with the conjugated
permutation matrices as features (simultaneous row and
column action is linear). Formula (F5) is a statement
about the actual chosen scores, not a claim that one
particular tuple always works.

**First gap.** For the full Q217 marker I do not have a
uniform bound on (F5), or enough pair trials with Z=O(H)
in (F3). Excess continuations distinguished only jointly on
many rows can enter (P_ij r_j)(z). For constant scores the
first reset from T alone already compares 2^j with the
true completion counts. Neither knowing one valid path nor
orienting the fan for free disposes of that loss. This is
an unconditional forward algorithm with a conditional
comparison estimate, not a proof of B.
