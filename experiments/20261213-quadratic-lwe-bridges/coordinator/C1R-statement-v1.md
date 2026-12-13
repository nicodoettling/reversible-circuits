# C1R v1 • ordinary one-pass C1, statement only

Use the unchanged fixed library, rightmost-first convention, k,a,p,q,w,R,N,n,M and U of [L1](../w1/freeze-law-01.md), through its parameters paragraph. No earlier C1R variant is intended. Set f=ceil(log₂(k+1)), h=f² and u=ceil(log₂ p). Public k≥1 and L=rp in a fixed positive quadratic band including p ceil(n²/p), or for a k-only family use L=p²u². In all bounds below take r≥2. No setup. The only observations are parameters and complete ordered words. Assume single-challenge DLWE-S at k. Given k, distinguish uniform A in R^(a×k) together with As+e from A with an independent uniform vector in R^a. The secret s is uniform in R^k, each e entry is a sum of h differences of independent fair bits, all primitive randomness independent. Assume negligible absolute difference for every uniform strict classical PPT.

## Algorithm

Use a fair seed consisting of a uniform m×k matrix H over R and an independent uniform ℓ-bit state, where m=4k, v=ceil(log₂(2h+1)), D=mv+k, ℓ=kw+D. Expand by repeating the following deterministic step with H unchanged. Decode the state as k consecutive w-bit residues s and a D-bit integer z. Use the lexicographically ordered product error law on [-h,h]^m and choose the unique vector e whose left-closed, right-open cumulative probability interval contains z/2^D. Serialize Hs+e as canonical w-bit entries, high bits first. Take the first ℓ bits as next state and append the remaining mw−ℓ bits to the expansion. Replaying a seed always regenerates exactly the same stream. The word uses a fixed suffix-truncated expansion, with fields read high bits first.

Read b=u+k+ceil(log₂(L+1))+8 bits reduced mod p for J. Then for each 0≤t<L read b bits reduced mod p for V_t and w bits for c_t. Replace V_t by zero for t≥L−p and set V_t=0 at negative t. Put
\[
 i_t=V_t-V_{t-p}+1_{t\ge L-p}(J+r(t\bmod p))\pmod p.
\]
If no Y occurs, emit these tags with zero coefficients. Otherwise adjust the first coefficient of each present noncentral class so its signed sum is zero, keeping all other coefficients of that class fixed. Adjust the first Y to make its class sum equal the ordered shear-translation contribution to the center. Emit in order.

## Claims for a blind referee

1. Check distinct generators, generated group, lengths, succinct evaluation and inverse, invalid points and clean ancillas. Show the sampler returns a literal identity on every tape in uniform strict polynomial bit time in k,n,L with peak O(k² log(k+1)) bits. The machine is one-pass on fair random bits on demand with irrevocable left-to-right complete symbols. It counts every readable bit including seed, work tapes, counters, control, heads, any timing used later and preprocessing. No external storage, read-back, feedback, advice or shared randomness. k,L (only k in the second family) are read-only input. A complete configuration of size at most s ranges over fewer than 2^(s+1) possibilities in an efficiently measured binary encoding.
2. Define F as the uniform clock-compatible schedule law, ζ=(1+(q−1)exp(−(r−1)))^M−1 and β=F[any class absent]. The same decoder with iid fair expansion bits has TV from U at most ε=2^(−k−8)+β+ζ. For positive efficiently computable polynomial Q and k≥4, let T=ceil((b+L(b+w))/(mw−ℓ)), and J* the least power of two ≥ QT. Check there is a uniform strict single-challenge test with
\[
 {\rm Adv}_{Q}\le J^*{\rm Adv}_{\rm DLWE-S}+QT\,2^{-k}+Q\epsilon.
\]
The word experiment compares Q independent fresh calls at the same parameters to Q iid U. Determine the scope for arbitrary polynomially bounded counts and lengths and stopping. Verify an observable one-word TV lower bound of at least
\[
 1-2^{mkw+\ell}/(p^{L-p+1}q^{L-M}).
\]
3. For any one-pass competitor in the same model with length L on every tape, TV δ from U, identity errors permitted, and any fixed cut after t symbols with p≤t≤L−p, probability of at most s bits there is at most
\[
 2^{s+1}/p^{p-1}+\zeta+2\delta.
\]
Thus Ω(n) bits are required with overwhelming probability at negligible error. Check unchanged transitions with a computationally pseudorandom one-way coin tape, independently generated words, readable seed redesign and free rewind controls. No total-runtime advantage is asserted.
4. Address failure of concatenation at two or more turns, including random rotations and differences between one short return and many. Check k=1,2, ring zero divisors, small error ranks, unused bits, full and missing labels, all-zero and maximal tapes. Identify any dependence on external theorems or unproved steps beyond DLWE-S.
