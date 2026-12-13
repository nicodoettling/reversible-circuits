# F2Q-O v1 • exact short-turn saving and adaptive-order lower bound at quadratic length

**Author result.** Proved under the [supplementary statement](freeze-f2q-order-01.md) at SHA-256 1395e7200e15c8de5c6514cdd43c561b6657a9744ff8178ca650d278e8b4d2d7. Definitions are [F2Q](freeze-f2q-01.md), SHA-256 eaf22c6c2fc740746d5a247f2d51b75387fe92060ac4416361a84790293a3bfe, and the adaptive slot and message model in [C1 order](../coordinator/C1-order-statement-v1.md), SHA-256 e0bb983624892d9400519f0f59867710b8858d488d2980a6968205dc6f3239f9. I use no assertion about C1. No hardness premise enters this result.

Let \(q=q_0=2^w,\ w\ge2,\ L=rd,\ d\ge1,\ r\ge2\). The alphabet consists of \(2q\) literal maps
\(x\mapsto u e_0+(-1)^b R x\) on \(\mathbb Z_q^d\), where \(Re_j=e_{j+1\bmod d}\). The product acts rightmost first in **index order**, irrespective of write order. For a word put
\[
 c_i=\bigoplus_{\ell<i} b_\ell,\qquad
 y_i=(-1)^{c_i}u_i .
\]
Appending on the right at index i adds \(y_i e_{i\bmod d}\) to the translation. A return is exactly \(c_L=0\) and a zero sum of y in each column \(C_j=\{ad+j:0\le a<r\}\), \(0\le j<d\), since the rotation exponent vanishes and \(1\ne-1\). Given all b this is a bijection on translation data. Thus under U the sign bits are uniform subject to even parity, independent of all y, and the columns of y are independent, each uniform subject to one zero sum. Every proper subset of the sign bits is iid fair. Every proper subset of one y column is iid uniform over \(\mathbb Z_q\), since a missing final entry can always enforce the total. These are counts of all literal words, with no scheduled interior returns.

## 1. Fixed replacement of any complement

For any set I of t past slots put \(J=I^c,\ 0<t<L\). Fix arbitrary literal labels v for J. Define the following event on the complete word, independent of the order in which the sampler might have written it:
\[
 E_{I,v}=\{\text{keep the slots in I, replace J by v, obtain a return}\}.
\]
It is legitimate to test this event on words even if the chosen I never arose during their generation. With \(h=\min(t,L-t),\ u=\lceil h/r\rceil,\ x=2/q\), I claim
\[
 U(E_{I,v})\le x^u+(1-x^u)2^{1-r}=:\Psi_h .                                    \tag{1}
\]

Write m for the number of columns split by the cut, f for the number wholly in I, and g for the number wholly in J. Condition on **all original sign bits**. Replacement determines new sign bits and new prefix parities \(c_i'\). For positions of I the new signed contributions are \((-1)^{c_i'\oplus c_i}y_i\). New contributions in J are fixed. The sign parity test and constraints wholly in J can only decrease the chance of closure, so drop them for an upper bound.

Each split column costs \(1/q\) because the I entries are a nonempty proper subset, hence independent uniform, and every coefficient is a unit. A full I column with constant relative parity \(c_i'\oplus c_i\) closes surely. A full I column with nonconstant relative parity closes with probability \(2/q=x\). Indeed the sum of its y entries in the nonempty proper set of flipped positions is uniform, and twice this sum must vanish. The kernel of doubling has exactly two residues even at \(q=4\). These conditions are independent across columns for the fixed original signs. If N counts the constant full I columns, the conditional probability is at most \(q^{-m}x^{f-N}\).

If \(g=0\), all the \(L-t\) complement slots lie in the split columns, so \(m\ge u\) and (1) follows immediately. Assume \(g\ge1\). For any full I column j and each \(0\le a<r-1\), constancy across consecutive occurrences requires the xor of the original and replacement bits in
\[
 J\cap [ad+j,(a+1)d+j)
\]
to be zero. There are exactly \(r-1\) such conditions. Each set contains an occurrence of any chosen full J column because its interval consists of d consecutive indices. The sets are disjoint, and the original sign bits on J are jointly independent fair under U since I is nonempty. The replacement bits are fixed. Thus this column has constant relative parity with probability exactly \(2^{1-r}\). This calculation concerns the original signs before testing the replaced word's parity. No conditioning on that test is made. The events for different full I columns may coincide.

When \(f>0\), \(\mathbb E N=f2^{1-r}\). By convexity in \(0\le z\le f\) the function \(x^{f-z}\) is bounded above by the line segment joining its endpoint values. Therefore
\[
 \mathbb E[x^{f-N}]\le x^f+(1-x^f)2^{1-r}.
\]
For \(f=0\) the same bound is an equality with both sides one. Since \(m+f\ge\lceil t/r\rceil\ge u\),
\[
 q^{-m}\left[x^f(1-2^{1-r})+2^{1-r}\right]
 \le x^u(1-2^{1-r})+2^{1-r}.
\]
This proves (1), including cuts whose two sides have arbitrarily many interleaving runs. In particular neither an assumption of independent relative masks across columns nor a union bound over all possible I is used.

## 2. Turning adaptive execution into one event on words

Write \(\mathcal R\) for the actual word law with \(\operatorname{TV}(\mathcal R,U)\le\delta\). Charge every future-readable part of the retained state, including any coin cache, counters, indices, timing or schedules. Fix the cut after t complete writes. The past consists of all writes and private records up to the cut, whether retained by the sampler or by the allowed helper. Independent unused bits remain fresh after the cut. For a stopped one-way tape this follows by partitioning by the finite consumed prefixes that first reach the cut. These are disjoint cylinders, beyond each of which the tail has the iid law. Mixing those tails conditional on any past information or the state preserves the law. A helper can be given all past records including any independent private coins for its replies.

For each positive state value z of length at most s, average over the future tape, independently of the past conditional on z. Fix one future tape with conditional probability of both closing and receiving at most b bits, over the remaining past distribution, at least the original conditional probability. Existence follows from averaging a bounded function. Equivalently choose within arbitrarily small error and then take that error to zero. This deterministic choice is for analysis only. It can depend on z and the target cutoff b, but not on the particular earlier history with that state. It is not a step taken by either writer.

With this tape and z fixed, all future local computation and queries are determined by the sequence of received bits. Every completed run with at most b received bits has one of at most \(2^b\) distinct terminal paths, by padding to b with ignored zeros. Indeed a terminal binary prefix cannot be extended by a different path with the same observations before termination, since even a variable answer boundary or refusal is either unambiguously inferred from received bits and fixed data or charged. Arbitrarily long queries, repeats and adaptive stopping do not increase this count. We need prefix-freeness **only after fixing the future tape and z**. Counting all private stopping records across all possible future tapes by \(2^b\) need not be valid.

Each feasible terminal path fixes a list of \(L-t\) distinct future positions J and their literal values v. Its complementary set I is then fixed, since every past and future together must write all slots exactly once. Discard paths never consistent with a past. A past for which this fixed future tape closes cheaply must already satisfy the constraint tested by \(E_{I,v}\) on its written I entries. Let \(\mathcal E\) be the union of all these events for all such paths over all small z. There are at most \((2^{s+1}-1)2^b\) members. For **every** past counted as successful with the selected tape, the word completed on the **original random future** still lies in \(\mathcal E\). Its earlier slots survive unchanged on that same I, even though its actual future values and the order of its future writes could differ from the selected path. In particular \(\mathcal E\) is a predicate on the word alone. It never consults a hidden write trace or auxiliary communication.

Summing the averaged conditional bounds over z gives
\[
 \Pr[|S|\le s,\ B\le b,\ \text{return}]
 \le \mathcal R(\mathcal E)
 \le U(\mathcal E)+\delta
 \le (2^{s+1}-1)2^b\Psi_h+\delta .
\]
Only one word-level TV charge is made for this entire union. The probability of a nonreturn is at most \(\delta\), giving
\[
 \boxed{\Pr[|S|\le s,\ B\le b]\le(2^{s+1}-1)2^b\Psi_h+2\delta.}
\]
On every-tape closure the last term is instead \(\delta\). For \(b=0\), each state and fixed tape have a single possible future. This also covers a plain adaptive writer with no helper. If output readback, repeat-write detection, elapsed time signals or length hints are free one no longer has this bound on future paths.

## 3. Tradeoff and asymptotic regimes

For integer \(z_*\ge0\), union over the \(z_*+1\) pairs \(s=0,\ldots,z_*,\ b=z_*-s\) gives
\[
 \Pr[|S|+B\le z_*]\le(z_*+1)(2^{z_*+1}\Psi_h+2\delta).
\]
Since \(\Psi_h\le2^{-(w-1)u}+2^{1-r}\), the tradeoff follows wherever
\[
 \min\{(w-1)u,r-1\}-z_*=\omega(\log k)
\]
for polynomial schedules and negligible TV in k. A further union bound is available over polynomially many cuts of a single run, provided each cut has the specified future interface and charges. With only write-once output and independent forward coins this is automatic.

In production \(d=k^4,\ w=\lceil\log_2(4k)\rceil,\ n=dw\). In a fixed positive quadratic band \(r=\Theta(dw^2)\). For all middle-third cuts \(u\ge d/3\), giving \(\Omega(n)\) simultaneously with overwhelming probability. At \(t=\lfloor L/2\rfloor\) we have \(u\ge\lfloor d/2\rfloor\). One valid threshold for all large k is
\[
 z_*=(w-1)\lfloor d/2\rfloor-\lfloor\log_2 k\rfloor^2
      =n/2-o(n).
\]
The lower bound concerns total state plus bits received after that cut. In the no-query model it concerns state alone. Both previous signed-rotation candidates already write once in fixed ascending order without any future assistance. Allowing adaptive order preserves their pointwise correctness, costs and the conditional security conclusions of their original proofs, since the observer still receives only the completed word. Giving a word observer the internal trace or free side information is a different claim. A uniform PPT monitor with polynomial public inputs and complete proposed tapes can also test the integer thresholds for unchanged PPT implementations. No assumption of fresh future bits after pseudorandom substitution is necessary for that latter transfer.

More generally if \(r=\Omega(n)\), the midpoint bound is \(\Omega(n)\) with overwhelming probability. If \(r=\omega(\log k)\) but smaller, it gives \(\Omega(\min\{r,n\})\) with overwhelming probability. No such concentration is asserted from this estimate alone when r is bounded. An infinite subsequence with \(r\ge c n\) for any fixed \(c>0\) already obstructs \(o(n)\) worst-case space on the whole sequence.

## 4. Exact short-turn sampler

Use [stream_f2q_order_v1.py](stream_f2q_order_v1.py), SHA-256 5d5b99ba346aa9a911688319ae93b2b43ac9c49f3c1667ca74f74520e68acbe1. It imports the public parameters and basic types of [stream_f2q_v1.py](stream_f2q_v1.py), SHA-256 dd7aaa1a03a3f89f04056a03103adfd5c76c6e214406a7ba0de8b3a685ec3f21. The interface yields pairs consisting of one slot index and one complete symbol, with no future access to that output. The order is deterministic column first, permitted by the enlarged interface.

Take \(c_0=c_L=0\) and draw all other prefix parities independently fair, exactly once. Keep the r starting values \(c_{ad}\) and final zero. Keep a second vector of the r current parities, initialized to the starts. For column j in increasing order and each row a in increasing order, the current parity is \(c_{ad+j}\). Draw a fresh fair next parity unless \(j=d-1\), when the previously saved next row start \(c_{(a+1)d}\) must be used. Emit the sign bit equal to their xor and update the row parity. This samples every even sign string uniformly by the invertible prefix transform. It is essential to retain the row starts until the last column.

Independently within each column take \(r-1\) fresh uniform y entries, keeping a single running sum. Force the last contribution to be its negative. For each slot \(i=ad+j\) emit the literal translation \((-1)^{c_i}y_i\) with that slot's sign. The calculation in the introduction proves exact U, including every-tape closure. Total fresh bits for \(r\ge1\) are \(L-1+(r-1)dw\). The indexing, sign retention and sum take \(2r+O(w+\log(k+L))\) live bits in a packed representation. The implementation uses byte arrays for the two sets of signs, hence the same asymptotic bound \(O(r+\log(k+L))\) in production. Elementary modular operations and even sequential scans of the two arrays at every slot take polynomial bit time in \(k,n,L\). There is no hidden storage of emitted data. The code permits the empty word with zero bits and one turn with all zero contributions, outside the lower-bound regime.

For \(r=o(n)\) this exact statistical competitor uses \(o(n)\) space, disproving an order-independent \(\Omega(n)\) claim for such lengths. For fixed r it needs only \(O(\log k)\) bits. Together with the subsequence argument, \(r=o(n)\) is precisely the condition on polynomially bounded \(r\ge2\) for a no-feedback \(o(n)\) worst-case statistical implementation under this interface. Choosing the better of this sampler and the earlier fixed-order statistical control gives the order \(\min(r,n)\) up to additive logarithmic costs. This statement concerns order of growth, not a sharp additive peak at all parameters.

## 5. Falsification points

The small-group targets are the direct rightmost-first literal product, all assignments of complete words, all past subsets including scattered subsets, and fixed label replacements. Explicitly compare split-only, full-column and mixed partitions, near-halves and very small r. Replacing the doubling coefficient by \(1/q\) can be wrong because \(q/2\) has order two. Treating every constant-mask event as independent can also fail. With \(d=3,\ I=C_0\cup C_1,\ J=C_2\), the sets of J bits governing constancy for the two full I columns coincide. Completely dropping the sign dependence would permit constant-memory column sampling by a single sum plus counters on every r. The retained signs and their imposed parity across the rows are the substantive obstruction for this particular library. The bounds do not assert intrinsically nonabelian hardness.
