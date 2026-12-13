# C1 at many turns • group, fibers and controls

Author arguments for [C1R](C1R-statement-v1.md), [C1P](C1P-statement-v2.md) and [L1](../w1/freeze-law-01.md). No cryptographic hypothesis is used here. The old unmerged one-turn argument and the failure registry are pinned in the campaign's inputs.sha256. This proof includes the additional steps for long words.

## G. Public family and literal costs

Take k≥1, a=k², f=ceil(log₂(k+1)), w=4f, q=2^w, R=Z/q, p=2ak+4a+1, M=ak+2a+1. Use all pq equally weighted letters in L1. Ordered products act rightmost first. Coordinates of the domain are a p-vector over Z/p, an ak-vector over R, an a-vector z over R and a scalar over R. Thus N=p^p q^(ak+a+1), n=ceil(log₂ N)=Θ(p log p)=Θ(k³ log(k+1)). No extension to all n is assumed. The alphabet and its rule are fixed from k. Every symbol moves the clock nontrivially. Its offset at coordinate zero distinguishes its tag and its data operation distinguishes its coefficient, testing at z_j=1 for a shear.

Write a clock element as (t,j) acting by rotation P^j followed by addition of t, with sum t=−j mod p. These elements form a group by the multiplication (t+P^j t',j+j'). Zero-coefficient letters act only there. The ratio at indices 1 and 0 yields the pure displacement e₀−e₁. Conjugation rotates it, so all zero-sum displacements are present by telescoping even for composite p. Powers of one clock letter cover the rotation coordinate. Ratios at fixed tag with coefficient zero removed yield the individual data actions. Besides all ak translations, they generate the group on z and the scalar
\[
 (x,B,y):\quad (z,v)\mapsto(z+x,v+Bz+y),\qquad
 (x,B,y)(x',B',y')=(x+x',B+B',y+y'+Bx').
\]
Indeed the separate x, B and y generators suffice. Inversion gives (−x,−B,−y+Bx). Zero and unit inputs recover the action parameters. A unit shear and its matching translation do not commute. The full direct product has order p^p q^M = N q^a < N² < N!/2. These are proper nonabelian permutation subgroups.

For evaluation a packed clock has p fields of u=ceil(log₂ p) bits. Fix every invalid point having some field ≥p. Rotate and add the two constants of the tag, then apply the specified signed data update. Invert by negating that data update and subtracting the clock displacement before rotating back. For **exactly n wires**, use the fixed bijection indexed by the clock number in base p as high part and the concatenated data fields as low bits. Fix clock numbers ≥p^p. Decode and encode by p successive small divisions or multiply-adds, respectively. Grade-school Boolean circuits of O(n³) size suffice including comparison, the two conversions, all modular arithmetic and a final selection of the original input on invalid points. Computing constants such as p^p for circuit generation takes polynomial time. For either representation record a Boolean computation into clean work bits with NOT, CNOT and Toffoli, XOR its result into a zero second register and reverse. Swap point registers and XOR the inverse in the same manner to erase the old point. This uses O(n³) gates and at most that many clean ancillary bits, returned to zero. This implementation cost does not increase the number of literal symbols. A sampler emits symbol labels only. It never needs a point register or a circuit description in its streaming state.

## L. The full identity law

For L=rp the clock displacement at coordinate j is S_j−S_{j−1}−r where S_j is the sum of tags at slots congruent to j mod p, numbered from zero. Each earlier clock factor rotates the current displacement once. At any length the linear part is P^L, so only multiples of p can return. The empty word works. At every positive multiple one can repeat the increasing period with all coefficients zero. This includes odd multiples and excludes lengths 1 and 2. At r=1 every schedule is a rotation of the increasing period. At general r≥1 the complete condition is S_j=J+rj mod p. Choosing J and the first L−p tags freely determines the last p uniquely, with no division by r. There are p^(L−p+1) choices. Call their uniform law F. Every literal word has exactly one such representation if its clock closes.

Combine signs within each of the ak A, a B and a X classes. Linear closure requires zero total signed coefficient per class. For each present class any one raw coefficient is solved uniquely from the others. The remaining scalar equation is
\[
 \sum_{Y\text{ slots}}c_t =
 \sum_j\sum_{s<t,\ B_j\text{ at }s,\ X_j\text{ at }t} b_s x_t
\]
where b and x are signed. If Y occurs solve one Y uniquely. Let H be the number of absent classes including Y. The count W of valid coefficient words for this schedule is q^(L−M+H) in the Y-present case. With no Y it is at most that number. It is always at least q^(L−M). Indeed without Y the scalar on the linear fiber is bilinear between the remaining independent B and X variables. For each B its zero set on X is the kernel of a homomorphism to R with image size at most q. This loses at most q while H≥1. No field or full rank assumption occurs.

For the exact dimension, retain only the cyclic subword of one j. The different j groups commute with one another. With both signed totals zero, this subword's product is central, so rotation preserves it by conjugation. With either type absent its scalar is zero. Otherwise start at an X-to-B transition, sum each of the m alternating run pairs as b_i,x_i, and write P_i=b₁+⋯+b_i. Since P_m=0 its scalar is
\[
 \sum_{i=1}^{m-1} P_i x_i.
\]
Every prescribed run sum leaves all raw coefficients but its last free, as a sign is a unit. The b_i are recovered by differencing prefixes with both boundary prefixes zero, and x_m by subtraction. Thus this is a bijection on each linear fiber including m=1, with all within-run free coefficients unaffected. A cycle with only one type uses just a single linear equation on that type. Concatenating the active pairs gives dimension ρ of L1, exhibiting a unit minor in independent coordinates. For absent Y the proportion with zero dot product is
\[
 q^{-1}\left(1+\sum_{i=1}^{w}2^{i-1-i\rho}\right).
\]
To see this, average the characters exp(2πij·/q) over all j to indicate zero. There are 2^(i−1) characters of order 2^i. For each pair, averaging over its second entry survives exactly when its first entry is 0 mod 2^i, of probability 2^(−i). The pairs are independent in these coordinates. For ρ=0 this proportion is one.

Write Z_r=E_F[W/q^(L−M)]. For any specified h classes the chance all are absent is at most (1−h/p)^(L−p) ≤ exp(−h(r−1)), by the iid free slots, using one distinct tag per class. Expand q^H as a product of 1+(q−1) times each absence indicator (that is, each factor is 1+(q−1)1_absent). Summing subsets gives
\[
 1\le Z_r\le1+\zeta_r,\qquad
 \zeta_r=(1+(q-1)e^{-(r-1)})^M-1,\qquad
 |\Omega_{rp}|=p^{L-p+1}q^{L-M} Z_r .
\]
Thus the U schedule is a mixture with at least 1/Z_r of F. In particular its TV from F is ≤ζ_r. This is a joint argument before any selection on ranks. Also β=F[H>0]≤M exp(−(r−1)). On full coverage the conditional law is exactly uniform over the free coefficients, independent of how each pivot was selected from the tags. For any acceptance set of full-coverage schedules of F-mass 1−β', the F sampler using that conditional law on acceptance and **any** correct fallback on failure is within β'+ζ_r of U. Couple first to a conceptual F sampler with exact conditional coefficients everywhere, which is within ζ_r. All these errors are negligible for r=Θ(p log² p), since M,q are polynomial in k. Digit fields of width u+k+ceil(log₂(L+1))+8 reduced mod p add at most 2^(−k−8) for up to L+1 fields by the sum of the per-field bounds p/2^width. The residue counts differ by at most one. These are TV bounds on all words, with no conditional security conclusion on a rare schedule.

At any cut, literal concatenation partitions the bridge into Cartesian products of prefix and suffix fibers at g and g^{-1}, so the mass is C_t(g) C_{L−t}(g^{-1})/|Ω_L|. Conditional halves are independent uniforms whenever that mass is positive. Under F the prefix clock displacement is uniform on the p^(p−1) vectors of sum −t mod p for p≤t≤L−p. All prefix tags are free iid, so the p column sums are independent uniforms. The difference map has kernel the constant vectors, and subtracting the deterministic previous-column counts gives the asserted affine slice. Under U the TV error of this marginal is ≤ζ_r. No uniformity of arbitrary reachable endpoints is needed.

## NEG. Why closing short words fails

At one period the count is p q^(p−M) and Z₁=1. The rotations have distinct first tags. For any concatenation of two one-period returns, independently change each A+ coefficient of the first by any entry of a vector in R^(ak) and its matching A+ in the second by the opposite entry. A translations commute with everything. The prefix displacement recovers the vector exactly, so the mapping of ordered pairs and vectors is injective into length-2p returns. This works for arbitrary relative offsets, even equal ones, and for rotations crossing the displayed A lists. Hence the chance the first p positions close under U is ≤q^(−ak), as then the remainder must close. For r periods, use r−1 independent vectors and compensate their sum in the last. The aligned event that **all** blocks close has probability at most q^(−(r−1)ak).

More precisely put C=p^(1−p) q^(−M). Counting gives exactly C^(r−1)/Z_r for all aligned blocks, and exactly C Z_{r−1}/Z_r for just the first p letters to close at r≥2. Each fixed cyclic start has the same probabilities by rotation, which conjugates the product and permutes the literal return set even for periodic words. For an arbitrary rotation of concatenated blocks, the event of some alignment with all blocks closed is certain, with U probability ≤p C^(r−1) by union over the p alignments. Use L starts for the existence of just one closed p-window, with upper bound min(1,L C Z_{r−1}/Z_r). These events are polynomially decidable from the words. Uniform blocks, random relative offsets, random rotations and repeated offsets all fail. For a single specified window the all-block exponent cannot be extrapolated. Already k=1, r=147 gives C=7^(−6)16^(−4) and Z_r≤16^4 by H≤4, so C/Z_r>16^(−146). For growing quadratic lengths the ratio Z_{r−1}/Z_r tends to one as well. This is a rejection of these constructions, not of C1.
