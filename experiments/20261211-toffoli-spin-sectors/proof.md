# Fixing spin does not remove the Toffoli freezing obstruction

Date: 2026-12-11. Status: **proved** for the explicit definition of spin
below, using the previously proved path-rigidity lemma.
No assertion that arbitrary gate lifts respect the unrestricted heat bath
is needed. No assertion about mixing in the negative sector follows.

## 1. Definition, target, and kernel

Let S be the ordinary positive Toffoli library, or the full NCT library,
on n wires, N=2^n. Let G=<S> act on all bit strings. Products act rightmost
first and no initial wire values are prescribed.

Fix a central double cover

    1 -> {+1,-1} -> G_tilde -> G -> 1

and choose one lift g_hat for every literal gate g in S. For a word w define
L(w) as the product of those lifts. If eval(w)=id, then

    sigma(w)=L(w) is in {+1,-1}.

This gives a precise meaning to circuit spin. For n>=4 every NCT gate is an
even permutation: NOT, CNOT and Toffoli are respectively products of
2^(n-1), 2^(n-2) and 2^(n-3) disjoint transpositions. The pullback of a
Spin double cover over the generated subgroup of A_N is therefore one
instance of this definition. The argument works for any central double
cover and any fixed choices of gate lifts.

The requested target after fixing spin is uniform on

    Omega_+(n,m) = {w in S^m : eval(w)=id, L(w)=+1}.

If the original heat bath preserves sigma, restrict it to this sector.
Otherwise define a sector heat bath explicitly: hold with probability 1/2;
choose k uniformly from {2,...,min(b,m)} and a nonwrapping contiguous window
uniformly; replace that window uniformly among length-k words with the
same lifted product. Equality of lifted products implies equality of base
permutations. The old block is in the fiber. This kernel is reversible for
the uniform sector law by symmetry of its conditional probabilities.

The same negative result also holds for rejecting spin-changing proposals
of the original heat bath. Rejection and exact sampling from a smaller
fiber are in general different kernels, but neither can unfreeze a word
whose entire base-permutation fiber was already a singleton.

## 2. Two algebraic identities

**Lemma (proved).** For every identity word w:

    sigma(ww)=sigma(w)^2=+1.

Moreover every cyclic rotation of w has the same spin as w.

**Proof.** The first equality is concatenation of the same list of fixed
lifts. For w=(g_1,...,g_m), the lift of its one-position cyclic rotation is

    g_1_hat^{-1} L(w) g_1_hat = L(w),

since L(w) lies in the central kernel. Iterate for further rotations. No
assumption g_hat^2=1 is made; gate involutions may lift to order four.
No conjugacy-equivariant choice of lifts is required. QED.

## 3. Many frozen words in the same positive-spin sector

Dependency: the directed-path rigidity lemma and polynomial order bound in
[the preceding proof](../20261210-toffoli-local-moves/proof.md), sections 2-3.
Briefly, a proper directed Toffoli path with one common control changes k
coordinates. Any equal-length NCT realization targets each once; toggle
frequency forces Toffoli; the z=0 slice forces the common control; z=1
forces each predecessor control and the original execution order. Thus its
full NCT factorization fiber is a singleton.

**Theorem (proved).** Let n>=4, d=n-1, and 2<=b<=d-1. Let z be one wire and
0,...,d-1 the data wires. There is a common even length

    M < 2 d^2 N

at which Omega_+(n,M) contains at least d! distinct absorbing states for the
sector heat bath. The same holds for all positive integer multiples of M.
In particular, its spectral gap is zero.

**Proof.** For every ordered permutation p=(p_0,...,p_{d-1}) of the data
wire labels, form

    V_p = T(z,p_0 -> p_1) T(z,p_1 -> p_2) ... T(z,p_{d-1} -> p_0).

All these permutations have the same order r: permuting the data wire labels
conjugates one to another. The previous proof gives r<2d2^d. Set

    U_p = V_p^(2r),             M=2dr < 4d^2 2^d = 2d^2 N.

Since V_p^r is an identity word, the lemma gives sigma(U_p)=+1, independent
of all choices of gate lifts. Each U_p and each repetition U_p^s is frozen
under every contiguous same-length NCT replacement of size less than d.
Consequently it is frozen for the sector chain as well.

There are d! distinct literal words U_p. The first gate identifies p_0 and
p_1, and successive gates identify the remaining ordered labels. Therefore
the map p -> U_p is injective. This is a fixed-length labeled-word count;
even quotienting only by cyclic rotations would leave (d-1)! directed
cycles, though that quotient is not the target considered here.

With pi_+ uniform on the full positive-spin sector, for any of these states
and every t,

    ||K_+^t(U_p,.)-pi_+||_TV
       = 1 - 1/|Omega_+(n,M)| >= 1 - 1/d!.

The same formula applies at length sM using U_p^s. Distinct absorbing states
also give a nonconstant zero-energy function, hence gap(K_+)=0. QED.

For b=O(log n), the required b<=n-2 holds for all sufficiently large n.
Given any positive polynomial-in-N threshold H(N), use a multiple sM with
H(N)<=sM<H(N)+M. The bad lengths remain polynomial in N and can lie above
any claimed eventual polynomial dense threshold.

**Concrete instance.** On d=6 data wires the preceding exact audit found
r=21. Thus n=7, N=128, M=252 gives at least 6!=720 distinct frozen words,
all with spin +1, for windows of sizes 2,3,4,5. The positive spin is proved
algebraically by squaring; it is not inferred from a numerical spin program.

## 4. What this settles, and what it does not

**Refuted:** a general worst-case fast-mixing theorem for every spin sector
of the fixed-length contiguous O(log n)-window NCT/Toffoli heat bath. The
positive sector already supplies counterexamples.

**Unresolved here:** mixing in the negative sector, its nonemptiness at a
particular length under a particular lift convention, typical-start mixing,
and efficient direct sampling. A separate construction would be needed to
prove the same obstruction in the negative sector. The proof does not claim
that any positive-sector pair can be connected after adding larger moves.

**Proved distinction:** a spin fiber need not be a communicating component.
For a finite half-lazy symmetric heat bath, restricting to an actual
communicating component gives uniform stationarity and convergence within
that component. It does not by itself give a polynomial mixing bound.
Singleton frozen components mix trivially to their own singleton laws,
which are different from the uniform positive-spin law above.

Even without a definition of spin, a two-coloring of d! frozen words places
at least ceil(d!/2) in one color. Thus no binary label can classify all
connected components for d>=3. The central-lift definition gives the
stronger conclusion that all squared constructions lie specifically in +.

## 5. The all-wires premise and external source scope

Defining a lift sign does not automatically make it invariant under every
local same-permutation relation. The required compatibility statement is:

    For every allowed pair of equal-length blocks B,B' with eval(B)=eval(B'),
    L(B)=L(B').

If true, it makes sigma invariant under the original chain. A splitting of
the cover over each local subgroup is insufficient without compatible gate
lifts. This obligation is separate from connectivity inside a spin sector.
The negative theorem above does not depend on resolving it.

**Boundary counterexample (proved): one untouched wire is not by itself a
universal spin-preservation criterion for full NCT.** On four wires, let
T=Toffoli(0,1 -> 2) and C=CNOT(0 -> 2). The valid equal-length replacement
TT <-> CC touches only wires 0,1,2. Nevertheless it changes the Spin lift
sign for every choice of lifts. Indeed, T is two disjoint transpositions
of the 16 inputs, whereas C is four. In the Euclidean Clifford construction,
disjoint transpositions have orthogonal unit root lifts u_i, satisfying
u_i^2=1 and u_i u_j=-u_j u_i. Thus a lift of q disjoint transpositions has

    (u_1 ... u_q)^2 = (-1)^(q(q-1)/2).

For the even values q=2,4 these are Spin lifts, with squares -1,+1
respectively. Multiplying a lift by -1 does not change its square. Hence
sigma(TT)=-1 and sigma(CC)=+1 despite the untouched fourth wire. This
counterexample concerns full NCT at n=4; it does not refute a separately
specified large-n or pure-Toffoli compatibility theorem.

The repository previously left this compatibility question unresolved in
experiments/20261204-local-hiding-test/roles/theory/report.md, section 4.
The older CP-133/L-0246 result concerns reduced Pin descriptors for aligned
transposition tuples and does not settle the present NCT spin definition.

For background, Fried's [Alternating groups and moduli space lifting
invariants](https://arxiv.org/abs/math/0611591), section 1.1.4, defines the
Spin lift sign for odd-order factors. Theorem 1.3 identifies exactly two
components in a specified generating 3-cycle Nielsen class. Its factor
library and Hurwitz action differ from ordinary Toffoli equal-length heat
bath. Toffoli gates are involutions and do not have the same distinguished
odd-order lifts. No component-classification or mixing theorem from that
source is used as a dependency here.

## 6. Boundary and proof checks

- n=1 (N=2): no pure Toffoli gates; the theorem does not apply. The stated
  nontrivial range starts at n=4, b>=2.
- m=0: the empty word has spin +1 and is a singleton. m=2 consists of gg;
  its spin is g_hat^2, which can depend on g. A sector heat bath can refresh
  between precisely the gates with matching square lift. No frozen-cycle
  assertion is made for m=2.
- The construction uses even M by design. Odd lengths may occur in the
  original NCT/Toffoli identity space but are not needed for this theorem.
- At b=d the path-rigidity input no longer applies. No assertion follows
  about whether linear-sized windows suffice.
- At d=3, three cyclic rotations are distinct and the full d! construction
  gives six words; this verifies the first nonvacuous range b=2.
- Lift choices, order-four lifts of involutions, cycle seams, spectator
  wires, and arbitrary repetitions are accounted for in the algebra above.

No new numerical experiment is required: the new step is the exact central
algebra identity. The previous exact cycle-order and singleton-fiber outputs
are retained as finite checks of the inherited construction.
