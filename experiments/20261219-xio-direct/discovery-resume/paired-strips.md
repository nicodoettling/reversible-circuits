# Quotient both end sweeps exactly

21 December 2026 on 146675c with direct drafts.
[Checkpoint](paired-strips-checkpoint.md), [Q227](../strip-pivots.md),
[audit](q227-audit.md), [one strip](one-strip.md).
**Unconditional forward reduction, not a publisher with a
proved middle comparison.** Use Q224 sizes and supplied
trials, binary arithmetic, and the Q159 whole-program
interface. N=2^n, any fixed polynomial bound on the input
positive NOT/CNOT/Toffoli words (distinct wires, rightmost
acts first). No hidden values need to be supplied by an
endpoint other than its own packet.

## 1. Keep the two actions, not the table

Suppress the tile and endpoint subscripts. Use V=B[:,J],
W0=A[I,:] of sizes d_s by q and q by d_s respectively
on the active lanes. Here W denotes tile side and W0
denotes a matrix. Put

    L(c)=P+(H c)[:,J]=A V,   R(c)=Q+(H c)[I,:]=W0 B,
    K(c)=P[I,:]+(H c)[I,J]=W0 V.                            (P1)

Use the actual supplied c. At V G W0=I put

    D=V G,       C=G W0,     J0=G K(c) G=C D.               (P2)

D W0=I and V C=I. Conversely every such pair occurs:
G=C D has exactly those two actions. All preimages are

    C D + E,            V E=0,    E W0=0.                    (P3)

This is the **exact** quotient by the two simultaneous
annihilators. In particular J0 is invariant, has rank
d_s, satisfies J0 K(c) J0=J0 and K(c) J0 K(c)=K(c).
The equalities V J0=D and J0 W0=C hold even at zero
rank. In contrast a difference satisfying only V E W0=0
need not preserve either action.

A directed sweep therefore draws C and D **independently**,
each uniformly on its one-sided inverse space. For example
with fixed right inverse Cb of V, take a fair q by d_s
array M and set C=Cb+(I+Cb V) M. Use the transposed rule
for D. This uses precisely one trial and bounded work.
It gives the projected endpoint law of Q227: (P3) has
2^((q-d_s)^2) elements for every pair, by bases adapted
to ker V and im W0. If needed, a uniform completion in
(P3) adds (I+C V) Z (I+W0 D) for a fresh fair square Z.
All these calculations use the supplied factors.

## 2. One simultaneous change instead of a telescope

Use s=0,1 again and write W_s for the two thin left
factor matrices. In the proof only, on the good event
of Q224, choose independent uniform rectangular arrays
T_01,T_10 of dimensions d_0 by d_1 and d_1 by d_0.
Conditional on them, draw all four one-sided inverses
independently and uniformly subject to

    D_s W_s=I,        V_s C_s=I,
    D_0 W_1=V_0 C_1=T_01,    D_1 W_0=V_1 C_0=T_10.          (P4)

The only dependence **across** endpoints in this coupling
is through the two arrays. Indeed the completed coordinates
X=V G W of Q227 identify D_s W with block row s and V C_s
with block column s. The two diagonal blocks are prescribed;
the other parts of those rows and columns are disjoint
except at the two off-diagonal blocks. The uncovered
square is entirely free. This proves both that (P4) is
sufficient for a common G and that the uniform common
G gives exactly this law. Marginally the two inverses
at either endpoint are independent uniforms, exactly as
in Section 1. This includes empty dimensions.

Consequently one can ask for **one** comparison on the
paired coordinates of (P4), with no full G anywhere at
issuance. An algorithm using just c, the common fields
and J0 instead of G has identical inputs at every end
edit of Q227, even simultaneous ones across all tiles.
It suffices to compare its two complete outputs at

    (c_0, C_0 D_0)             versus       (c_1, C_1 D_1).

This is one comparison at cost <=1/(128 Ccycle) minus
the negligible joint rank charge; for example 1/(256
Ccycle) suffices eventually, Ccycle=2^100. It includes
both original lists, the common data, z, and any allowed
outer context. Do not expose the proof coordinates.
The endpoint utilities and fallbacks are separate as
in Q224. Since the comparison is of marginals, the
coupling provides identities for a proof, not a proof
that these outputs are already close. Independent
resampling of (P3) at both ends likewise pays the
end changes exactly, but it does not preserve literal
equality of a common completion through the middle.

## 3. Price, first-order invariance and common linear motion

The actual read can use

    H c + L(c) J0 R(c).                                        (P5)

It is exact by (P1)-(P2). Store J0 directly at m q^2
bits per row. The rank-one lift is unnecessary for this
read: use two affine strip scans and the J0 entry for
each pair of indices. The global alternative charge is
poly(n) [q^2 (M/W+K) + K] with K=2 k_b+1 the dictionary
width (not the corner K(c)). Only the direct H c term
needs the full U, costing poly(n) g subbank alternatives.
The single selected product is evaluated after the long
parities, with a constant number of fixed-depth copies.
The bound is <=poly(n) M/T since q<=T^2, W>=T^1024 and
K<=2^(b/6+O(1)). The corner and inverses are not extra
M-length public controls. In particular this removes the
end steps without increasing the Q224 budget. Printing
the displayed data verbatim is only an implementation
of the **read**, not the desired middle comparison.

For any change h of the coefficient, the read difference
between G+E and G at c+h is exactly

    (H h)[:,J] E (H h)[I,:].                                (P6)

The constant and both mixed terms vanish by (P3). Thus
the full affine first variation at c, computed before
reducing repeated variables as Boolean monomials, is
preserved. Equivalently use a formal variable t and
substitute c+t h: the change is divisible by t^2.
This does not declare the degree-two part zero over
binary inputs. In particular the following smaller
motion is exact in the comparison:

    J0_0 + J0_1 = G (H(c_0+c_1))[I,J] G.                     (P7)

Use the common G in (P4) and cancel the two copies of
P[I,:]. Thus (c,J0) moves on the graph of a **linear**
map at the middle, even though (P5) uses three factors.
This is a proof relation, not a way to assume the
linear map known at an endpoint.

For another way to view the same quotient put X=L(c) G,
Z=G R(c). Then X=A D and Z=C B, computable even with
G replaced by J0. In the middle coupling the exact
cross identities are

    X_s R(c_j) = L(c_s) Z_j     (all s,j in {0,1}).          (P8)

In particular a single-arm read H c + L(c) Z or
H c + X R(c) is also exact at its endpoint. These
two one-sided records separately lose the cross coupling:
the two D's alone, or the two C's alone, are independent
between the endpoints under (P4). It is their paired
use that retains (P8).

**First gap.** The two annihilators permit a deterministic
representative of each local quotient, independent fair
coordinates for its exact law, and no end comparison.
They do not give a common literal representative across
the global motion (P7). That motion is correlated with
the actual endpoint variables. A sampler receiving an
independent map in place of its proof-only G would not
be justified. I have no general bound for that remaining
joint publication.
