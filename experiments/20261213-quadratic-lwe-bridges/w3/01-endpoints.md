# W3 blind reconstruction, first report

Intake and frozen questions are in 00-input.md and plan.md. This report is my own argument before any challenges. The verdicts “proved” are at blind referee scope only. I have seen no proposed proof. A script has not run. Slots r are numbered from zero in printed order. A product evaluates the last printed slot first. In both fixed public models the law is the uniform distribution on all length-m literal words whose product is identity, whenever this set is nonempty.

## C0. Group and length, proved

Write b=ak, D=b+2a+1 and let all data coordinates be mod q. Each C1 tag i has the given clock map C_i. Encode a data action by (v',A,Z,W) adding v' to v, Z to z and A·z+W to w. Clock and data act in direct product. Data multiply by summing components and also adding A_left·Z_right to the scalar W. Thus the inverse negates each component and adds A·Z to the negated W. In particular literal inversion negates c for the data, and the clock inverse applies P^{-1} after subtracting the translation. A literal inverse need not be a literal and in the legal family cannot be one since p>2. Distinct indices differ at clock coordinate zero and for fixed index the maps for different c differ, testing z=e_j for a shear. Each of the pq literals has weight 1/(pq) before conditioning.

The clock group consists of t -> P^r t + T, sum(T) = −r mod p. Indeed C_i C_0^{-1} gives i(e_0−e_1). Conjugating by C_0 furnishes all cyclic differences, spanning the sum-zero submodule over Z/p by telescoping. Powers of C_0 reach any required r. Conversely the sum constraint is preserved. Setting c=0 obtains the whole clock group independently, and dividing it out of each primitive yields all individual data generators. Pure coordinate translations, shears and central increments generate all q^D data actions. Distinct parameter tuples give distinct permutations by testing zero and unit vectors. This argument needs no prime modulus. The clock group has p^p elements, a slice at fixed r has p^{p−1}, and the full group has p^p q^D. The clock imposes p | m on identity words. The empty word works. The cyclic tags i_r=r mod p with all c=0 work at each multiple p (check below), so this divisibility is sufficient. Odd lengths can occur.

## C1. Exact counts and a nonuniform marginal, proved

For h successive slots starting at local position zero, set n_j=#{r<h: r ≡ j (mod p)}, s_j=Σ_{r≡j} i_r mod p. The translation at clock coordinate j equals
\[
 T_j=s_j-s_{j-1}-n_{j-1}.
\]
Subscripts on these sums are cyclic. For h>=p and any T of sum −h, choose s_0 freely and recurse to determine the other s_j. The wrap condition holds by summation. Assign all but one tag in each residue arbitrarily and solve the remaining tags. Hence every such T has p^{h−p+1} tag words. At h=pH>0 and T=0, s_j=s_0+jH. For H=1 exactly the p cyclic shifts occur. For h<p the unused residue s_{p−1}=0 forces all others, giving p^h distinct attainable T, including h=0. Thus the clock endpoint is uniform on its stated support at every h under iid literal sampling.

For each slot, let v'_r,A_r,Z_r,W_r indicate the corresponding single primitive in the data convention above. The total endpoint is
\[
 (\sum v'_r,\sum A_r,\sum Z_r,\sum W_r+\sum_{r<s} A_r\!\cdot Z_s).
\]
Call each signed pair of tags on a common v', A or Z coordinate one type, and the final tag its own central type. For a fixed tag word let u count missing noncentral types, and δ indicate the central type is missing. In each present noncentral type, choose all but its last c freely and solve the last by a unit coefficient for the desired total. Missing types must have zero target. If δ=0, all but one central c are also free and a final central coefficient solves the last equation. This gives q^{h−D+u} coefficient words for every consistent target. In general the number is at most q^{h−D+u+δ}, dropping the scalar equation if δ=1, with equality for full coverage.

An exact formula when δ=1 and the target data are zero follows by solving all the noncentral equations at zero. With x and y the independent remaining shear and z-translation variables, the scalar reduces to x^t M y for a deterministic matrix M over Z/q. For given x the allowed y form the kernel of one homomorphism, whose image consists of multiples of g(x)=gcd(q, all entries of x^t M), taking g=q for an empty row. The trivial kernel ratio in the zero-row case is one. Thus the number of coefficient words is
\[
 q^{h-D+u+1}\ \mathbb{E}_{x}\!\left[g(x)/q\right]
\]
for uniform x. The factor may differ from one. With two shears S(1),S(−1) and two translations Z(1),Z(−1), the order S(1) Z(1) S(−1) Z(−1) produces scalar 1, while S(1) S(−1) Z(1) Z(−1) produces zero. The order sensitivity persists over composite rings. There is no unconstrained scalar pivot if the central tag is absent. Summing these counts over clock-compatible tag words gives the exact full bridge size. The rule also returns one at h=0.

**Refuted** for the universal claim that the uniform literal bridge induces a uniform distribution on clock-compatible tag words. At the legal k=1, p=7, q=16, n=32 since 2^31 < 7^7·16^3 < 2^32, m=1029 and H=147 ≡ 0 mod 7. Both a constant tag stream and 147 cyclic repetitions satisfy the clock. A constant positive v tag permits q^{m−1} coefficient words, versus q^{m−4} at full coverage. The ratio is 4096. Neither cyclic invariance nor a long length makes individual tag fibers equal. At the minimal positive length p, all p rotations cover every type and are equally weighted, giving p q^{p−D} literal words.

## C2. Pointwise estimates at long cuts, proved

Let G_h be the clock slice r=h mod p times all data, of size M=p^{p−1} q^D. For h>=p and T fixed, the h−p free tags above are jointly iid under the exact conditional law of tags given T. Missing any specified set of j types requires avoiding at least j disjoint tags on those free positions. It has probability at most (1−j/p)^{h−p} ≤ ρ_h^j with ρ_h=exp(−(h−p)/p). This uses a single event and the free product law, with 0^0 taken as 1. No independence of missing types is asserted.

Let P_h(g) be the unrestricted iid endpoint probability. By conditioning on T and then on the tag word, and expanding the product q^{#missing}=∏_type (1+(q−1)1_missing), we obtain for each g in G_h
\[
 A_h:=\max(0,1-D\rho_h)\le M P_h(g)
 \le (1+(q-1)\rho_h)^D=:B_h .
\]
The lower bound counts only fully covered tags by the union bound. The upper bound uses the simultaneous avoidance estimate on each subset. If h−p>=D, every endpoint has positive probability by assigning one free tag per type. This support statement is independent of whether A_h>0.

At each feasible m and any cut h, writing a complete bridge as a prefix and suffix with endpoints g,g^{-1}, the exact bridge endpoint law is
\[
 \pi_h(g)=P_h(g)P_{m-h}(g^{-1})/P_m(1).
\]
This follows from iid blocks **before conditioning** and holds at boundaries and on zero-mass fibers. In particular h=0,m give a point mass. At h,m−h>=p and A_m>0 the density Mπ_h is between A_h A_{m−h}/B_m and B_h B_{m−h}/A_m. At short cuts the exact formula still applies with the direct endpoint counts. When the longer side has length at least p+D, every attainable endpoint on the shorter side is completable by that longer side.

For m=p ceil(n²/p), choose h=floor(m/2). Since n>=p log_2 p and p>=7, h>=p+D and ρ_h<=exp(1+1/p−p(log_2 p)^2/2). Also D<=p and q<=16(k+1)^4, so D q ρ_h is negligible in n as n=Θ(p log p). The denominator is positive already at k=1, for example m/p>=p(log_2 p)^2 and D exp(1−p(log_2 p)^2)<1. Both halves admit all M endpoints. The exact support contributes log_2 M=(p−1)log_2 p + D log_2 q bits of cut information. This is Θ(n). Approximate cut bounds follow separately.

A direct restricted reference on fully covered clock-compatible tags has total variation at most (B_m−A_m)/A_m when A_m>0: the covered coefficient counts are constant, its mass in the full bridge is at least A_m/B_m, and conditioning on this event costs exactly the complement mass. This bound is weaker than 1−A_m/B_m but convenient. It gives no claim on space or pseudorandomness.

## F0–F2. Exact formulas, proved

Write Q=q0. The sign and rotation gates alone give −I and R, translations at zero and conjugation by R generate all translations. For Q>=3 the maps x -> y+σR^r x are all distinct for y in (Z/Q)^d, σ=±1 and r mod d. This follows by testing zero and basis vectors. They form the full generated semidirect product with 2d Q^d elements. For a literal, inversion sends x to (−1)^b R^{-1}(x−u e_0). At legal d>2 this is outside the literal library. All 2Q literals have equal weight and are distinct.

Write B_r=Σ_{t<r} b_t mod 2. At length h the endpoint has sign (−1)^{B_h}, rotation h mod d, and
\[
 y_j=\sum_{r<h,\ r\equiv j\bmod d} (-1)^{B_r} u_r .
\]
For fixed bits the signed u's are a bijective reparameterization, so under iid literals they are iid uniform and independent of the entire bit sequence. At h>0 each endpoint with this rotation, either sign and support on the first min(h,d) positions has 2^{h−1}Q^{h−min(h,d)} preimages. The empty word has one endpoint. A positive-length identity exists iff d|m. Exactly 2^{m−1} Q^{m−d} identity words then exist. In particular all u vanish at one period and the bits are uniform even parity. At Q=2 signs merge and these formulas need adjustment. That case is outside the stated legal family.

For 0<h<m and m a positive multiple of d, write t=min(h,d)+min(m−h,d)−d. In a bridge, prefix y must be supported both on the first min(h,d) cyclic positions and on the next min(m−h,d) positions starting at h mod d. These arcs cover all residues. Their intersection has size t. This condition and equality of the two signs are sufficient because the shifted opposite translation is then attainable by the suffix. Thus π_h is **exactly uniform** on 2Q^t endpoints. At m=d, all internal cuts have just two, at the legal m>=2d and h,m−h>=d there are 2Q^d. The latter corresponds to n+1 bits, since N=Q^d is a power of two. At both boundaries there is one endpoint. When d is odd the minimal identity length is odd.

## Rotation check and provenance

Cyclic rotation is a permutation of all literal identity words by conjugation. It leaves the uniform bridge invariant even when a word has a short orbit. A uniform choice of a rotation orbit followed by a uniform position would in general give the wrong weights. Reversal need not preserve C1 or F2. These facts concern identity words and imply no invariance for an arbitrary target g.

Prior message to the coordinator, preserved verbatim.

> T0 frozen in w3/plan.md. C1 at m=pH: residue sums s_j of tags must equal s_0+jH mod p, giving p^{m−p+1} tag words for H≥1. For each endpoint at any h≥p the conditioning on its t translation admits h−p iid tags plus p solved tags. Missing any r data types then costs at most (1−r/p)^{h−p} while completion weight inflates by at most q^r. Thus every length-h endpoint has density ≤(1+(q−1)e^{−(h−p)/p})^{ak+2a+1} relative to uniform, with obvious lower bound via full coverage. F2 m positive multiple d, internal cut h: exact endpoint support size 2 q0^{min(h,d)+min(m−h,d)−d}, uniform. Full arguments and finite reference forthcoming.

The last sentence about F2 assumes m>0 divisible by d, as stated there. The C1 upper bound refers to the unrestricted endpoint law on the clock slice. No other sources beyond the permitted intake were used.
