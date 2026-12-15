# Tensorized instruction comparison at the established dense threshold

Status: **proved by this worker, pending coordinator audit**. This changes the quantitative comparison, not the synchronization theorem or the Markov kernels. The target is global uniform pi_m on Omega(N,m), with rightmost-first composition. Let d=binom(N,2), H=N!/2. All constants below are absolute.

## Claim

For N>=3 and every even m>=C N^4 log N, the original half-lazy adjacent pair heat bath P2 and the project K345 chain obey

    gap >= c/(m^4 d^3),
    conductance >= c/(m^3 d^3).

Consequently their worst-case total-variation mixing time is at most

    C m^4 d^3 [m log d + log(1/epsilon)].

The preceding bounds were c/(m^5 d^4) and c/(m^3 d^4), respectively. The dense length threshold is unchanged. Complexity is polynomial in explicit N,m, not log_2 N wires. Odd identity lengths are empty; m=0 and even-length N=2 fibers are singletons; m=2 for K345 is exceptional. None of these short cases enters the theorem.

## Inputs and notation

Use the common instructions F_s of (DM.3), the marked-forest prescribed-word synchronization theorem, the one-front-square preparation, and the RS.5 encoding calculation from experiments/20261214-143553-fixed-word-coupling/proof.md. Set L=m-2 and let h be the largest even integer at most L/2. Enlarge C so both half lengths exceed the synchronization threshold.

Let mu=mu_1 x mu_2 be product instruction measure on the two halves. Let G_i mean that half i maps every even deck to one deck. These events depend on disjoint coordinates. Each p_i=mu_i(G_i)>=15/16: fix an even starting deck, disintegrate mu_i by its prescribed gate word, and apply the uniform prescribed-word theorem. This use does not condition only on a typical gate word.

For any instruction string s in D=(G_1 x S_2) union (S_1 x G_2), its full composition has a unique even fixed root. Indeed, an even-length synchronizing half makes the complete map constant on even decks. Let Psi(s) be the identity word consisting of the fixed front square u_*^2 followed by the closed gate trajectory in the original order of indices 1,...,L. Write g(s)=f(Psi(s)).

The accepted preparation of an arbitrary input X creates Z=Psi(S), where, when X is uniform, the encoding law nu of S is supported on G=G_1 x G_2 and satisfies nu<=C_0 mu, C_0=16/3. Preparation including front recoloring takes O(m) legal pair moves, with a fixed padded schedule and every stage dominated by C d^2 pi_m. The original input has not been discarded or reweighted: conditioning is separately per input with its success probability bounded below by 3/(16d).

We also use h_m<=2/H, already valid at m>=C N log N.

## 1. Conditional tensorization without deleting exceptional inputs

The following elementary statement is useful independently. Let mu=mu_1 x mu_2 be product measure, each mu_i itself a product of coordinates, and let G_i have probabilities p_i>0. Suppose g is defined whenever at least one G_i holds. Let S^(j) replace coordinate j of S by an independent coordinate with the same marginal. Then

    Var_{mu(.|G_1 x G_2)} g
      <= [1/(2 p_1 p_2)] sum_j E[1_{G_opp(j)}
                                   (g(S)-g(S^(j)))^2].          (A)

Here G_opp(j) is the good event in the half not containing coordinate j; the indicated difference is consequently defined.

Proof. The conditional law on G_1 x G_2 is the product of the two conditional half laws. Its two-block Efron--Stein inequality bounds its variance by the sum of the two expected conditional half variances. For fixed good opposite half, g extends to every configuration in the varying half. For any law lambda and event A of probability p,

    Var_{lambda(.|A)} g <= p^(-1) Var_lambda g,

by evaluating the conditional variance at the unconditional mean. Apply ordinary coordinate Efron--Stein to the unconditional product half, then write the opposite-half conditioning as 1_G/p. The two half contributions give (A). No claim that the coordinate heat bath restricted to G_i has a gap is needed.

Since nu<=C_0 mu and is supported on G, it also satisfies nu<=C_0 mu(G) mu(.|G)<=C_0 mu(.|G). For every g,

    Var_nu g <= C_0 Var_{mu(.|G)} g.                            (B)

Thus accepted encodings can be compared through (A) with a constant loss.

## 2. A linear-length physical route for one changed instruction

Fix j and strings s,s^(j) for which G_opp(j) holds. Their closed trajectories share an even deck at time 0 when j<=h, or at time h when j>h. Starting cyclically at that common root, they agree up to the changed instruction. Its two outputs are within transposition distance two, and later common instructions are nonexpansive. Every later discrepancy is therefore zero or two. Choose a deterministic two-transposition connector with the requisite discrepancy product, and use u_*^2 when it is zero.

The usual splice replaces

    (connector_old, old_next_gate)
       by (new_next_gate, connector_new)

inside one three-gate window. The products agree. Every state is a physical length-m identity word.

For j<=h, start with the front square, process gates 1,...,L, and return the final square from the end to the front. This takes O(m) triple or pair moves.

For j>h, an explicit O(m) route avoids rotating the whole core by h places:

1. Move the front square to the gap after gate h. Moving a square across one gate takes two inverse Hurwitz moves and leaves that gate and square label unchanged.
2. Process the suffix h+1,...,L using triple splices. The connector is now at the physical end.
3. Move the last two connector gates to the front by two literal one-gate cyclic rotations of the full identity word, each realized in m-1 inverse Hurwitz moves. This does not require the connector to be a square.
4. Process the prefix 1,...,h using triple splices. At the common root the connector is again u_*^2. Move this square back to the front.

To justify step 3: moving the last factor a of an identity word to the front by inverse Hurwitz conjugates the carried factor by the product of the preceding factors. That preceding product is a, so the carried factor remains a. All other factors retain their values and order. The endpoint is the literal cyclic rotation. Performing this operation twice preserves the order of the two moved connector factors.

Each ordinary Hurwitz step is legal for exact pair heat bath and for an appropriate containing triple heat bath. The triple splices are single exact triple-heat-bath edges. All schedules can be padded to length at most A m, where A is absolute and independent of states, j,N,m.

## 3. Density for a single-coordinate splice

All expectations below are unnormalized with the indicator 1_{G_opp(j)}; dropping it only increases upper bounds.

At any main splice stage, for a specified physical identity word z and a specified even root p, the new prefix and old suffix prescribe exactly L reference gates. At every circuit index the test uses precisely one instruction coordinate. At index j it uses either the original or independently replaced coordinate, as determined by the fixed splice cut; all other indices use the shared coordinate once. The tested variables are independent under the joint law of (S,S^(j)). At every tested deck, a specified gate has probability 1/d. Therefore

    P(G_opp(j), Z_t=z) <= H d^(-L)
                           <= 2 d^2 pi_m(z).                  (C)

The second-half physical splices have a cyclicly chosen common root, but this count still tests every original index once. Equivalently, each is a fixed literal cyclic rotation of the usual root-ordered splice. These rotations are bijections of Omega(N,m).

During square movements and the two seam-crossing rotations, each stage is a fixed braid bijection applied to a main-splice or endpoint distribution. Thus (C) remains valid. No extra factor d is paid for triple interpolation, because the comparison is first made directly to the triple heat bath.

For reference, implementing each triple splice with pair paths would inflate (C) by at most 4d. That would already give gap(P2)>=c/(m^4 d^4). The uniform local triple comparison in Section 5 eliminates this unnecessary loss.

## 4. Poincare comparison to the exact triple heat bath

Let Q3 be the half-lazy uniform-scan exact three-gate heat bath. A three-gate endpoint has at most 4d literal factorizations: for its first transposition a, a times the endpoint is either identity (at most one choice, giving d completions), or has at most three two-transposition spellings. Hence every nontrivial legal Q3 edge has probability at least

    p_* = 1/[8(m-2)d].                                        (D)

If a subprobability distribution of a legal route stage is bounded by R pi_m, then

    E[1_E (f(Z_(t+1))-f(Z_t))^2]
       <= (2R/p_*) E_Q3(f,f).                                 (E)

This follows by bounding each conditional neighbor choice by one and comparing with Q3(x,y)/p_*. It applies to the indicator event used in (C); no conditional normalization is omitted.

Combining (C), (E), route length A m, and Cauchy--Schwarz only along this single-coordinate route gives

    E[1_{G_opp(j)} (g(S)-g(S^(j)))^2]
       <= C m^2 d^2 p_*^(-1) E_Q3(f,f).

Sum over L coordinates in (A) and use (B):

    Var_nu g <= C m^3 d^2 p_*^(-1) E_Q3(f,f)
              <= C m^4 d^3 E_Q3(f,f).                         (F)

It remains to include the original endpoints. If X~pi_m and Z is its accepted preparation output, then

    Var_pi_m f <= 2 E[(f(X)-f(Z))^2] + 2 Var(f(Z)).             (G)

The O(m)-step preparation route has stage density O(d^2), so its first term is at most C m^2 d^2 p_*^(-1) E_Q3 <= C m^3 d^3 E_Q3. Its second term equals 2 Var_nu g and is bounded by (F). Hence

    gap(Q3) >= c/(m^4 d^3).                                   (H)

The gain of a factor m is precisely from replacing Cauchy--Schwarz across all L coordinate routes by the product-measure variance inequality. This does not require a restricted-product-chain gap on the synchronizing set.

For conductance, retain the prior independent-endpoint full interpolation route, but perform triple changes directly. Its fixed length is O(m^2); main stages have density O(d^2), and fixed braid stages preserve this bound. Preparation also has density O(d^2). The ordinary boundary-crossing estimate with (D) therefore gives

    Phi(Q3) >= c/(m^3 d^3).                                   (I)

## 5. Transfer to P2 and K345: a uniform local comparison

An existing self-contained project result gives gap(P2) >=1/12 on every nontrivial length-three endpoint fiber. It is proved in experiments/20261015-adjacent-gap-proof/proof.md, Section 2; the source states the weaker K_A bound 1/24 after its additional factor-two comparison. Here is the full dependency interface.

Write E_i for pair heat-bath projections. On a triple, I-P2=(2I-E_1-E_2)/4. The maximal correlation of the two outer gates is at most 2/3, so the unnormalized generator has gap at least 1/3 and P2 has gap at least 1/12. The possible endpoint types are (2), (4), (3,2), and (2,2,2). For endpoint (2), the incidence matrix has one universal central gate, two-vertex complete blocks of degree three for overlapping gates, and singleton blocks of degree two for disjoint gates. The normalized arrowhead matrix has second eigenvalue <=2/3 and lowest eigenvalue >-1/2, by the explicit Schur complement in that proof. The other three endpoints are minimal: no unused ambient labels may occur, so the calculation reduces completely to 4,5,6 labels. The recorded exact rational certificates, reproduced by this role's checker, give squared nontrivial singular values <=4/9. This is a finite completeness argument, not an extrapolation from small N.

Consequently, conditional on the outside of any triple,

    Var(f | outside triple) <= 3 <f,(2I-E_i-E_(i+1))f>.

Average over triple positions:

    E_Q3(f,f) <= [6(m-1)/(m-2)] E_P2(f,f)
                <=12 E_P2(f,f).                              (J)

Indeed every pair term occurs at most twice. Also K345 retains the Q3 branch with weight at least 1/3, so E_K345 >= E_Q3/3. Applying these form comparisons to all functions and to indicators transfers (H) and (I) to both original chains.

## First unresolved threshold improvement and negative findings

The new argument retains the pointwise preparation/encoding success bound. An average-word synchronization theorem alone does not provide that input: very small stationary bad-input mass cannot be deleted in a worst-case spectral-gap proof. A valid replacement would need local transport from those inputs with bounded joint edge demand, or another inequality controlling their variance. No such replacement is proved here.

A merely unique fixed root, without a common synchronizing half, also does not immediately supply the shared root needed to keep connectors at distance at most two under coordinate replacement. The proof above deliberately keeps that property.

The threshold C N^3 log N therefore remains unresolved by this role. The improved quantitative comparison is independent of any proposed reset-excursion improvement.
