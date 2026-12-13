# C1P • finite probe bounds

Applies to [C1P v2](C1P-statement-v2.md) at the [v1 interface](C1P-statement-v1.md) and [corrected construction](C1P-proof-v2.1.md). The statistical sampling result is unconditional. The supplied-view transfer uses DLWE-S. This proof uses a threshold integral as independently reconstructed by [W3](../w3/03-C1P-v1-blind.md), with antecedents in the pinned Dec 12 overlap arguments. No hardness theorem or communication lower bound is imported.

## P5. Adaptive transcripts with a variable public field

Write P for the publicly transmitted tag schedule and raw A entries. The header must coincide with these actual positions, including padding. For every Good header P let ρ=ρ(P), H=q^ρ. Project the literal word to P, the ρ-vector of cyclic B prefixes, the ρ-vector of X sums and the unsigned sum Y of all Y coefficients. This extraction makes sense even on incorrect data, since the positions and cuts depend only on P. Only the server determines P and B. Only the client, given P and replies, determines X,Y. Under the ideal law, by Core L and P3 each P has some mass λ_P, and given P the inputs B,X are independent uniforms and Y=BX. Do not condition the competing sampler on any success event.

For nonnegative integer t, pad terminal runs with T≤t using the same fixed legal address repeatedly to t reads, ignoring all extra answers. For any fixed P and complete padded record of addresses and answers, the set of tape pairs producing it is a rectangle. On the first side constrain P and the static answers at precisely the displayed addresses. On the second side feed the answers in order and require exactly those addresses, stopping by t with the prescribed padding. Induction on reads proves sufficiency as well as necessity, even for inconsistent repeats (empty event) and records attainable with several stopping times. The random stopping decision after the supplied answers is a client-side condition. This proof handles any private tapes with well-defined terminating behavior. There are at most K=(Dq)^t records for that P. Raw unpadded records need not obey that count. Independence of the original tapes now gives a product **subprobability** a_b c_{x,y} on each such rectangle with b,x in R^ρ and y in R. Its total mass μ includes the probability of P. One can take a and c to be the unnormalized measures of the two restrictions. No transcript is exposed to the ideal observer.

## P6. Clipping and Fourier estimate

Fix one record and let c_x=Σ_y c_{x,y}, ν_x(y)=c_{x,y}/c_x for positive c_x and arbitrary otherwise. Set u=λ_P/H² and
\[
 e=\sum_{b,x}(a_b c_x-u)_+,\qquad
 d=\sum_{b,x}a_b c_x\Pr_{\nu_x}[y\ne bx].
\]
Summed over all short records with Good P, the e terms cost at most δ. At each projected atom (P,b,x), the sum of individual positive excesses over its ideal mass u is at most the positive excess of the whole output distribution, since any nonempty contributing set subtracts at least one copy of u. Projection cannot increase TV. The d terms also total at most δ since the mismatch event is impossible for U. They are charged separately. This avoids the false subtraction of marginal overflow from clipped invalid mass. At mass 2u and conditional correctness 1/2, clipping to u leaves mismatch u/2 even though initial mass minus valid overlap minus overflow is zero.

Let ω=exp(2πi/q). The matrix W_{b,x}=ω^{bx} has operator norm √H by geometric summation over b (distinct columns differ somewhere, even for nonunit differences). Consider
\[
 S=\sum_{b,x}\min(a_b c_x,u) W_{b,x}\,\mathbb E_{\nu_x}\omega^{-y}.
\]
Its real part is at least μ−e−2d because clipped mismatch is at most the original mismatch. For an upper bound insert the identity
\[
 \min(a_b c_x,u)=\int_0^\infty {\bf1}_{a_b\ge z}\,c_x{\bf1}_{zc_x\le u}\,dz .
\]
For each z apply the norm bound to the row indicator and the clipped column vector including the phase expectation of modulus at most one. Cauchy–Schwarz in z gives
\[
 |S|\le\sqrt H
 \left(\sum_b a_b\right)^{1/2}
 \left(\sum_{x:c_x>0} c_x^2 u/c_x\right)^{1/2}
 =\sqrt{Hu\mu}.
\]
The integrals are just finite step-function sums. Zero atoms contribute zero. Using √(Huμ)≤μ/4+Hu yields μ≤(4/3)(e+2d+Hu).

Summing, the Hu terms total at most Σ_P K λ_P/q^{ρ(P)}≤K/q^{R0}. Bad schedules have competitor mass at most γ+δ. Thus
\[
 \Pr[T\le t]\le\gamma+5\delta+\tfrac43 (Dq)^t q^{-R0}.
\]
This implies the frozen bound and allows errors anywhere on the support. Since R0=Θ(ar) asymptotically and log₂(Dq)=O(log k) for any fixed polynomial storage bound, there is a constant rational α>0 for that bound such that t=floor(αar) gives K≤q^(R0/2) eventually. Negligible δ implies Ω(ar) reads with overwhelming probability. In particular this is a worst-case and expectation lower bound as well. Addresses and replies on the charged channel then total Ω(ar log k) bits at fixed-width encoding, versus o(ar log k) in the construction. The free L u+ak w header is substantial. These claims concern charged reads with this very interface, not total communication including the header.

For strict polynomial programs and efficient t, a uniform monitor given k,L and both complete proposed polynomial coin tapes can run the samplers and test the short event. Jointly pseudorandom forward-tape replacement in unchanged programs therefore preserves the lower bound (with an additional negligible term). The same public inputs must be available to the tape monitor, or be efficiently computable. No argument assumes that replaced tapes still form rectangles. Marginal pseudorandomness of each tape alone would be insufficient. For example, give both writers a shared X for the control. Then on Good the first can store BX in one cell and the client reads just that cell. At q=2, ρ=5 and a fixed public field, a one-cell response and uniform common X achieves the exact diagonal relation with 1 read, exceeding even 3·2/32. This is a reduced dot-product example. Reading earlier B slots for free also destroys the separation. A table written after seeing X can store the answer instead. Exposing a selected error address to the word observer can disclose the error, violating the simulation. All these interfaces differ from the declared one.

## P7. Supplied noisy view, a distinct problem

Fix a good schedule with rank ρ and first give independent uniform A,B,X as in v1's supplementary challenge on its uniform side. The server sees A,B, while the client sees A,X and no witness. Fix A and all random tapes (including any independent public coins). Inputs B and X remain independent uniform, and each padded cheap record restricts them to a rectangle S×V with client response a deterministic function y(x) there. Treat refusal as error and map its answer to an arbitrary residue for analysis. Write H=q^ρ and P=Pr[T≤t] in this paragraph.

For j mod q, let l=q/gcd(q,j), the order of the character, including 1 at j=0. The matrix of ω^{j b x} has Gram entries H when x and x' agree mod l and zero otherwise. The blocks have H/l^ρ identical columns. Its norm is H/l^(ρ/2). Thus a record's contribution to E[1_{T≤t} ω^{j(BX−Y)}] has modulus at most
\[
 H^{-2}(H/l^{\rho/2})\sqrt{|S||V|}
 =\sqrt{\Pr[S\times V]/l^\rho}.
\]
Sum by Cauchy–Schwarz over at most K records, then average the square root over A and tapes by the same inequality. The bound is min(P,√(KP/l^ρ)). For j=1 the real part is at least P−2η where η is the error probability. Using √(KP/H)≤(P+K/H)/2 proves P≤4η+K/H. For cheap correct answers even at high error, average over all characters to indicate equality. Exactly l₀ characters have order ≤l₀ for any power of two 1≤l₀≤q. Hence
\[
 \Pr[T\le t,\ Y=BX]\le l_0/q+\sqrt{K/(2l_0)^\rho}.
\]
At l₀=q discard the second term. If t=o(ρ) and D polynomial use the next power of two ≥K^(1/ρ), eventually ≤q. The result is ≤2K^(1/ρ)/q+2^(−ρ/2)=q^(−1+o(1))+negligible. This ceiling is deliberately not 1/q. At q=4,ρ=1 the zero guess has probability 8/16. The j=2 Gram entry between 0 and 2 equals 4, so treating every character as primitive fails. More generally storing d low bits of every entry of B and guessing remaining output bits gives 2^d/q success for ceil(dρ/w) reads of packed cells, allowing growing factors at sublinear cost.

On the actual supplied noisy input take a uniformly efficiently chosen good schedule, PPT preprocessing and client with independent coins, and efficient threshold. A simulator can generate all challenge-independent inputs (including B) and all internal randomness. By the same hybrid as P4 on the c full blocks of X, with J the next power of two ≥c, a uniform decision test can measure the change in the expectation of the bit with conditional probability
\[
  (1_{T\le t}-4\,1_{\rm error}+4)/8
\]
using three fair bits. Thus
\[
 P_{\rm noisy}\le 4\eta_{\rm noisy}+K/H+8J\,{\rm Adv}_1 .
\]
The cheap-and-correct event itself instead costs J Adv₂ added to its uniform ceiling. These are uniform PPT single-challenge advantages. All table construction, checks of the true dot product and simulation of the trace are efficient here even though a word observer does not see the trace. There is no need to physically pad to an excessively large t. At negligible error, Ω(ρ) reads are necessary with overwhelming probability by choosing t a small fixed fraction of ρ. A client given the very s,e generating each block has the exact program witnessed of P3 on the identical view X and same table, with o(ar) reads. Giving these witnesses to the no-witness client or sharing its view-selection coins would invalidate the reduction. Unrestricted computation from a noisy view is not covered. The unconditional lower bound of P6, which lets the client choose X, is logically separate.
