# Long triangular bridges with a length threshold independent of precision

This supplement uses only the one-block flat-fiber lemma and iid bad-skeleton probability bound in coordinator/long-proof-v1.md. It addresses very high precision p, where that proof's length threshold can increase with p. Author proof, awaiting nonauthor review.

## Statement and block assumptions

Use n>=3, k=n-1, N=n(n-1)/2, t=N-1, c=2^{1-N}. Let m be the literal length of the certified single-block layout B(n,1) of the coordinator's proof. For every even L>=t m and every integer p>=1, the sampler below uses strictly polynomial bit time in n,L,p and returns a length-L upper nearest-neighbor CNOT identity word on every fair tape. Its TV distance to the counting-uniform bridge law U is at most 2^{-p}. The polynomial length threshold t B(n,1) depends only on n. The existing L>=B(n,p) theorem often has the smaller threshold at moderate accuracy. Empty alphabets and elementary boundaries are inherited from the coordinator's theorem. For a promised valid positive binary fraction 0<epsilon<1 its leading 1 position p suffices.

On an iid equiprobable block of m letters, write b for the probability of a deficient skeleton. The proof needs b<=1/8; B(n,1) supplies this. Goodness depends only on the block skeleton, and there is a deterministic repair map to any prescribed parity-compatible endpoint. Each such element has conditional probability exactly c under the iid block on any given good skeleton. The output of repair on its originally iid hidden bits is uniform among that skeleton's literal words with the prescribed endpoint. Use t consecutive disjoint blocks of m positions. Remaining letters are an unrestricted iid tail. At even L and for arbitrary fixed external words A,C surrounding a selected block, the required block endpoint A^{-1} C^{-1} has the correct parity because ordinariness of all other literal letters fixes its parity sum to m mod 2.

## P1. Doubling a rare block submeasure

Let a fresh ordinary block Y have law mu_m and let Bad(Y) be a deterministic test of mass b<=1/8. We need a subprobability sampler with output mass 2 mu_m(y) for every bad block y, and all other mass interpreted as rejection. First define an independent up/down step as follows. Draw a uniform ticket in {0,1,2}. If ticket 0 appears, step down. For ticket 1 or 2 draw Y: if it is bad, step up and save Y, otherwise redo the ticket race. Each ticket race terminates with probability (1+2b)/3>=1/3 on each fresh draw. Thus the up-step probability is theta=2b/(1+2b), and its saved block has exactly mu_m conditioned on Bad whenever b>0. Given the signs of finitely many steps, their saved up-step blocks are independent with that conditional law because fresh races factor by step. This remains true for the last step on any first-hit path, as the event depends only on the signs.

The infinite walk starts at integer 0. Return the last saved up-step block on first hitting +1; if no hit ever occurs this defines rejection mathematically. No infinite wait is executed. Write rho=theta/(1-theta)=2b<=1/4. For b>0, the probability of any path ending at its first hit of +1 equals rho times its probability under the walk with reversed up/down probabilities. The net displacement of such a path is +1, which proves this factor for each path individually. Under the reversed, positive-drift walk, on failure to hit by step J the step sum S_J<=0. For s=log((1-theta)/theta)/2,
\[
 \Pr_{\rm rev}(S_J\le0)\le E_{\rm rev}\exp(-sS_J)
 =(2\sqrt{\theta(1-\theta)})^J\le(4/5)^J .
\]
This tends to zero, proving the reversed walk hits almost surely. Therefore the original eventual hit mass is rho. The mass of eventual hits later than J is at most rho(4/5)^J. The truncated implementation takes at most J steps and returns rejection on reaching its horizon without a hit. It loses at most (4/5)^J of desired submeasure, with no bias inside a saved successful block. At b=0 every step is down and P1 must always reject, so no undefined conditioning or missing saved value arises. This is a finite simulation of a subprobability kernel. Its use does not turn the infinite no-hit event into an executable waiting loop.

## P2. Balanced trial on the full word

Write mu(w)=k^{-L} for every literal word. Each trial chooses a fair mode bit.

* In good mode draw an iid complete word. If all t blocks are bad, reject. Otherwise use the first good block and repair it to A^{-1} C^{-1}, where A,C are products of its external prefix and suffix. Return the full repaired word. For any fixed identity word w with a good block, its per-trial mass is mu(w)/(2c). To see this, fix the external letters and the candidate first-good skeleton. All earlier bad statuses are fixed; the candidate's repaired literal target word has 1/c times its iid conditional mass; its goodness is preserved. No other chosen block can map to w.
* In bad mode sample t independent copies of P1's exact mathematical doubled submeasure in sequence, rejecting the entire trial if any copy rejects. Independently sample the original iid tail, and accept only when the whole product is identity. For every identity w with all these blocks bad the per-trial mass is (1/2)2^t mu(w)=mu(w)/(2c). Each bad-mode complete word is an ordinary literal word, even if the algorithm rejects it.

Both formulas have the same literal density, so the accepted law is exactly U. The success probability of an ideal trial is at least (1-b^t)/2 >=7/16>1/4 from good mode alone. All calculations use joint submeasures. There is no separate approximation to the unknown proportion of bad skeletons under the bridge.

## P3. Strict caps and fair bits

Set R=3(p+4) trial opportunities and D=tR walker invocations. Let ceilLog(x)=ceil(log2 x) for positive integers. Use
\[
 J=4(p+\operatorname{ceilLog}(D)+5),\qquad
 C=2(p+\operatorname{ceilLog}(DJ)+5)
\]
for the walk length and maximum tickets per step. The ideal exact U repeated-trial process fails to output by R with probability <=(3/4)^R<=2^{-p-4}. In its coupling to the J-step walk, at most D independent-or-adaptively-reached walkers are requested, and each requested walk loses <=(4/5)^J. The union error is <=2^{-p-5} using (4/5)^4<1/2. If any reached step exhausts C null tickets, abort to the known g_1^L word as a global fallback. The probability of this abort is <=DJ(2/3)^C<=2^{-p-5}, using (2/3)^2<1/2. These bounds hold conditionally after every reached history because the simulation only invokes fresh iid blocks and tickets.

Every uniform draw from an a-element alphabet is realized by ceilLog(a)-bit rejection, and singletons use no bits. At most
\[
 V=R(2L+2)+DJC(m+1)
\]
uniform integer or mode draws are made. This bounds all original words, tail calls and block proposals; each race ticket uses at most one ticket draw and m letter draws. Cap each rejection draw at K=p+ceilLog(V)+5 fresh blocks, aborting globally to g_1^L if exhausted. Conditional on the draw being requested, its probability of cap failure is <=2^{-K}, so total error <=2^{-p-5}. All other exhausted outer loops return the same genuine fallback. A joint coupling to the exact mathematical trial law therefore gives TV <=(1/16+3/32)2^{-p}<2^{-p}. In particular no approximate or exact conditional mass of a particular rare endpoint is needed as a numeric input.

The operation bound is polynomial since t<=n², m<=L, R,J,C,K and V are polynomial in n,L,p, and each full block validity/repair uses the coordinator's polynomial algorithm. Each simulated ticket coin and step counter has polynomial bit length. The implementation uses bounded live storage on every tape. The expected number of mathematical good-mode trials is bounded, but P1 here is implemented with deterministic truncation. No exact expected-polynomial output theorem is claimed by this supplement.

## Further refinement

A single full layout might suffice with a precision-independent threshold of the order of B(n,1), by choosing a canonical deficient row/annihilator witness and amplifying its conditional miss probabilities from right to left across its windows. Each window has miss probability <=1-1/(2k²); small per-window factors whose product equals 2^{N-1} times the witness count allow the same path-change-of-measure argument with polynomially smaller drift. This needs a separate measurable canonical-witness decoder, verified adaptive normalization, and implementation. It is not a dependency of P1–P3.
