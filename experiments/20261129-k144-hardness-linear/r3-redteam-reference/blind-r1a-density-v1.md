# Ambient return density under K144-M1

**Blind input.** R1.A extension, available by 13:49:06 UTC on 29 November 2026, exact message SHA-256 ac7338afcdb2c151e3e1801ecf17cd76677f434397aa6b08932f4a86bf68f099. An elementary exp(−Ω(s^{1/5})) proof had already been derived and communicated when the stronger exp(−Ω(s)) goal was relayed. The stronger card is input-r1-density-v2.txt, SHA-256 19889da024830b773fe3a5a38a3272af2d02c442adf021e37383c0c9325fbcd0; first clock acknowledgement 13:52:55 UTC. The following independent proof of the stronger claim uses only primary M1 arithmetic and elementary finite-dimensional spectral theory. No current author proof, code or experiment was viewed.

**Conclusion.** For m=36s, s≥15, there are absolute c,C>0 such that Z_m/144^m≤C exp(−c s). The setting is return density of the ordinary iid walk. No mixing-time claim follows.

## Three bounded involutions with a tree neighborhood

Take a fixed axis and blocks 0,1,2. Write U(p)=e₀₁(p) and V(p)=e₁₀(p) as formal elementary matrices over F₂[t] in the upper-left two-dimensional block. Put u₀=I, u₁=U(t), u₂=U(t²), v=V(t), and g_i=u_i v u_i for 0≤i≤2. These are involutions. Consider a nonempty freely reduced product of k of the g_i, successive indices distinct. Between consecutive v factors one obtains u_i u_j = U(p_i+p_j) for distinct polynomials chosen from 0,t,t². This is an upper shear with a nonzero polynomial of positive degree. The v factors are lower shears with coefficient t. Discard possible identity factors at the ends. In the resulting alternating upper/lower product, the single term of total maximal polynomial degree in its matrix expansion is obtained by picking the off-diagonal contribution from *all* factors. Its coefficient is a product of monic polynomials over a field and its matrix unit is nonzero (successive roots alternate). Every omitted nonconstant factor strictly reduces degree. Thus the formal product differs from I. Its entry degrees are bounded by 5k because each g_i has degree at most 5.

M1 evaluates t as the cyclic permutation matrix B on s bits. The first s powers I,B,…,B^{s−1} are linearly independent: their images of a basis vector are the s distinct standard basis vectors. Therefore for every k with 5k<s, a nonempty freely reduced product here still gives a nonidentity matrix in M1. A nonzero difference moves some nonzero coordinate, hence a valid grid point. Conversely each immediate identical-symbol cancellation among g_i is valid. At lengths k<s/5, return probabilities for the symmetric g_i-walk Q are precisely those on the three-regular tree. If ρ=2√2/3<1 and f(x)=2^{−dist(root,x)/2} on that tree, Qf=ρf off the root and Qf(root)≤ρf(root). Since 1_{root}≤f, the k-step return probability is ≤ρ^k. This includes k=0.

Each g_i is a bounded-length actual word at this s. V(t),U(t) are single B-coefficient symbols. U(t²) is [e₀₂(B),e₂₁(B)], using the elementary commutator and costing four symbols. Consequently the three g_i have lengths 1,3,9. A fixed size-five identity word [e₀₂(I),e₂₁(I)]e₀₁(I) pads each to even length. They are paths of at most ℓ=7 pair-steps in K=P², where P averages over the 144 original involutions. All padding is uniform in s.

## Transfer through the return probability

Use the finite regular representation of the M1 group G with right translations R_a. For any function F and any one of the d² ordered pair steps y, d=144,

    ||R_y F−F||² ≤ 2d² ⟨F,(I−K)F⟩.

Indeed 2⟨F,(I−K)F⟩ is the mean squared displacement over pairs. Telescope each word for g_i and use unitarity to obtain ||R_{g_i}F−F||²≤2d² ℓ² ⟨F,(I−K)F⟩. Average and divide by two to get I−K≥a(I−Q) in quadratic-form order, a=(d²ℓ²)^{−1}. Write n=m/2. The spectrum of K=P² lies in [0,1]. The identity diagonal of any convolution operator is its normalized trace, so

    Z_m/d^m = Tr(K^n)/|G|
            ≤ Tr(exp(−n(I−K)))/|G|
            ≤ Tr(exp(−an(I−Q)))/|G|.

The first comparison is scalar t^n≤exp(−n(1−t)); the second follows from the min–max principle for each ordered eigenvalue. The argument does not assume matrix exponential is operator monotone. The last normalized trace equals the Q-return averaged at H∼Poisson(an). It is at most E[ρ^H]+Pr[H≥s/5] ≤ exp(−an(1−ρ))+exp(an(e−1)−s/5). The second bound uses Markov on exp(H). Since n=18s and 18a(e−1)<1/5, both terms decay as exp(−Ω(s)). Thus one explicit choice is C=2 and c=min(18a(1−ρ),1/5−18a(e−1))>0. Constants are far too small to imply a useful numerical estimate at the minimum s.

## Width-w mirror condition

Let D=144^{m/2} and let a deterministic one-pass recognizer for an envelope have at most w middle states. Partition all D prefix half-words by their state, and let n_j be the number in class j whose mirrored suffix is accepted. For each such suffix the automaton accepts it after *every* prefix in class j. Consequently the envelope contains at least Σ_j n_j²≥(Σ_j n_j)²/w ≥α²D²/w literal words when it contains α fraction of all D mirrors. Division by D² proves the card's lower bound. The real cover may discard every mirror with exponentially small loss: the fraction of all length-m literal true bridges consisting of a full mirror is D/Z_m≤4^{54}(12/72)^m by the 72-tag finite-subalphabet bound. Hence near-full *ideal* coverage alone implies no mirror-density premise. The rectangular-envelope statement concerns deterministic one-pass languages and the ambient iid rank measure only. It is not a lower bound on arbitrary samplers or on all rankable envelopes.

## Decisive boundaries

Degree truncation explicitly requires 5k<s, accounted for by the upper Poisson tail. The quotient map F₂[t]→M_s(F₂) is not asserted faithful at higher degrees. A proof using just two involutions would produce an infinite line with nonexponential return; the three conjugate choices are essential to this derivation. Right multiplication, finite regular traces and universal full-grid validity enter at separate steps. No hard instance distribution or oracle for identity appears in the asymptotic theorem.
