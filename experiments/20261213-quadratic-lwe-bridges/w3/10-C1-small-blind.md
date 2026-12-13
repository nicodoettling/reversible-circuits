# W3 strengthened C1 space and primary length, v1 blind proof

The exact additional input is input-C1-small-statement-v1.md. This report is before any access to a proposed proof. Take k>=1, p=2k³+4k²+1, a=k², w=4 ceil(log₂(k+1)), q=2^w, N=p^p q^{ak+a+1}, n=ceil(log₂N) and L=p ceil(n²/p). The public library and product order are those in 00-input.md. The target is U on all literal ordered length-L identity words. Fix a positive integer d independently of k, and j=ceil(k^{1/d}). The sampler sees k alone. Only its decision-security premise uses DLWE-S at j.

## A. Exact length using logarithmic workspace

**Proved.** Let H=p ceil(log₂ p), R=4H and u=ceil(log₂ R). These integers are polynomially bounded in k. The auxiliary integer
\[
 P=\operatorname{lcm}(1,2,\ldots,R)
\]
is for the proof only. Its factors m_i are the largest powers <=R of each prime <=R. They are pairwise coprime. A loop over trial divisors generates the primes, and multiplication up to the threshold generates each m_i with O(log k) temporary bits. The machine retains no list of factors.

We need the explicit bounds
\[
 2^{H+2}<2^R/(R+1)\le P\le R^R\le 2^{Ru}.
\]
The right bounds use at most R factors. For each prime l and each binomial coefficient binom(R,x), its valuation is a sum over l^e<=R of
\[
 \lfloor R/l^e\rfloor-\lfloor x/l^e\rfloor-\lfloor(R-x)/l^e\rfloor.
\]
Each summand is zero or one, by taking floors after addition. The formula follows by counting multiples of each prime power in the factorials. Thus each binomial coefficient divides P. Their sum is 2^R, so one is at least 2^R/(R+1). The strict lower bound holds because R=4H and H>=21, for which 4H+1<2^{3H−2}; the latter inequality propagates by increasing H by one.

Compare p^p with 2^t for 0<=t<=H. Write δ=p^p−2^t in the proof. It is nonzero because p is odd and p>=7, and |δ|<2^H<P/4. The machine computes for one modulus at a time
\[
 e_i=\big[(p^p-2^t)\,(P/m_i)^{-1}\big]_{m_i}
\]
as the canonical residue. Use modular powering and a nested rescan of the other prime powers to compute P/m_i modulo m_i. Multiplication by this last residue is a permutation modulo m_i because the factors are coprime; trial multiplication finds the inverse. The integer Σ_i e_i P/m_i is congruent to δ modulo each m_i, hence modulo P, so
\[
 \operatorname{frac}(\sum_i e_i/m_i)=\operatorname{frac}(\delta/P).
\]
This fraction is in [1/P,1/4) if δ>0, and in (3/4,1−1/P] if δ<0.

A coarse fixed-precision approximation could cross the seam at zero. Instead put T=(R+2)u+2 and use the exact conceptual truncations F_i=2^{-T} floor(2^T e_i/m_i). The total downward error is at most R/2^T<1/P by the upper bound. The integer part of the sum cannot change and the leading fractional bit of ΣF_i is zero for δ>0 and one for δ<0. There is **no** stored T-bit number. Use this column algorithm.

    carry = 0
    for l = T down to 1
        z = carry
        for each prime-power modulus m_i <= R as above
            recompute e_i
            z += floor(((2^l * e_i) mod (2*m_i)) / m_i)
        leading = z mod 2
        carry = floor(z/2)
    return leading

The added digit is floor(2^l e_i/m_i) modulo 2. Carrying from the least significant truncated column gives exactly the desired top fractional bit; the last carry is the discarded integer part. Each carry is at most the number of moduli, at most R. The largest arithmetic operands in modular products, counters, exponent loops and trial division are polynomial in k, including the column index T. There are a fixed number of nested polynomial loops. Thus workspace is O(log(k+1)) and bit time polynomial in k. Powers and inverses here are computed by loops on small residues, never by constructing either a giant numerator or a giant modulus.

Find by binary search the first t in [0,H] with the returned bit one. Monotonicity and the strict inequalities p^p>1 and p^p<2^H ensure existence and uniqueness. This gives t=ceil(log₂(p^p)). Return
\[
 n=t+w(ak+a+1),\qquad L=p\lfloor(n^2+p-1)/p\rfloor .
\]
All final operands have O(log k) bits. The last division is exact even when p divides n². At k=1 this gives p=7, t=20, n=32, L=1029. A useful independent surrogate for the exact-division boundary has p=9, a=1, ak=2 and q=2, giving t=29, n=33 and 9|n². No transcendental approximation, advice, precomputed length or external theorem on arithmetic complexity is needed.

## B. Decoder and space

**Proved.** Compute j by integer search for the smallest j with j^d>=k. Here d is fixed. The seed contains the matrix and state of 08-C1R-blind.md with **every expansion parameter** set at j. In particular b_core=4j, W=4 ceil(log₂(j+1)), h_core=ceil(log₂(j+1))², v=ceil(log₂(2h_core+1)), D=b_core v+j and ℓ=jW+D. The slack in that report is at least j(4 ceil(log₂(j+1))−1)>0. Decode exact quantiles using O(j² log(j+1)) space including the arithmetic scratch. This bound includes the original seed, replay copies, control, temporary buffers and counters. At j=1 the slack is 3 and the quantile grid has 512 points. The machinery is defined for j=2 and 3 as well.

The printed fields retain the original width
\[
 b_{\rm tag}=\lceil\log_2 p\rceil+k+\lceil\log_2(L+1)\rceil+8
\]
and w coefficient bits at k. **Do not store a whole tag field.** Scan its bits from high to low, updating a residue by z ← (2z+bit) mod p. Skip any unwanted fields with a binary index counter. A coefficient field needs only w bits. An accessor regenerates expansion positions deterministically from the counted j-seed; all accesses to a common bit give exactly the same value. All queries for J, V_t,V_{t-p}, c_t and all repeated passes through the signed and scalar pivot formulas of 08-C1R-blind.md now use O(log(k+1)) additional workspace. The number of nested scans is fixed, each scan length is polynomial in k and each core invocation costs polynomial bit time in j. A suffix truncation or permanently ignored last-row V digit has no effect on a replayed bit. The fair tape is read once for the seed, which is expressly retained and charged. Symbols are emitted as complete literals left to right with no read-back.

Correctness follows pointwise from telescoping the tag columns and solving the signed and ordered scalar equations, or the prescribed zero-coefficient branch when Y is absent. It uses no randomness assumption after the seed is read. The total strict worst-case workspace is O(j² log(j+1)+log(k+1)). The time is polynomial in k. The constants may depend on fixed d. In particular the k-only input adds no hidden O(n)-bit storage. The group and alignment remain exactly the original ones.

## C. Computational quantifiers under reindexing

**Conditional on DLWE-S at j.** Let T_k denote the number of expansion steps needed by the complete k-level decoder with j-level slack. In the conceptual stream comparison, charging a challenge per replay would count the wrong law. There is exactly one stream per fresh seed. A reduction can materialize it and answer every replay from that same stream. The comparison to iid expansion bits is by earliest-step replacement as in 08-C1R-blind.md. The valid challenge dimension condition is j>=4. Each selected block has additive quantile deviation at most 2^{-j}. At every k the iid-bit decoder is within ε_k of U by the tag coupling in that report. In the stated regime both Q ε_k and QT_k 2^{-j} are negligible for any polynomial cap Q in k, since j>=k^{1/d} and d is fixed.

The point requiring a separate argument is that a uniform decision test at j does not know which of the possible k was intended. For j>=4 all such k lie in
\[
 (j-1)^d < k \le j^d .
\]
This is a polynomially enumerable list in j. Include all batch sizes 1<=Q<=k^c for a fixed sufficiently large c, if a particular polynomially bounded Q(k) is unavailable. The same observer must be uniform on these choices, and both actual and iid-decoder batches are strictly efficiently simulable in j. Suppose an inverse-polynomial absolute gap to U occurs for infinitely many k. After subtracting Qε_k there is an inverse-polynomial gap g=j^{-e} to the iid decoder for at least one pair on infinitely many j; take a fixed large integer e. Estimate every signed candidate-minus-iid gap before using the challenge. With S pairs, at least 256 S g^{-3} trials of each law per pair give simultaneous errors at most g/4 except with probability at most g/16, by variance at most 1/(4·trials) for a Bernoulli mean, Chebyshev and a union bound. Choose the largest absolute estimate and flip the observed event on a negative estimate. On successful estimation the oriented true gap is at least g/2. On the exceptional event its lower bound is −1. This preprocessing is uniform, polynomial and independent of the challenge. The expected oriented gap is at least (1−g/16)g/2−g/16.

Use a common power-of-two padded index range P* covering every QT_k in the menu. The oriented signed decision bias times P* differs from the preceding expected gap by at most max_{menu} QT_k 2^{-j}. This follows by conditioning on the independently chosen pair and using signed telescoping with the common denominator. The result is a nonnegligible uniform decision advantage along that infinite subsequence of j, contradicting DLWE-S. This proves asymptotic security for polynomially many fresh calls at the same parameters, including arbitrary polynomially bounded count sequences under the common uniform observer convention. It requires no nonuniform inversion advice for j. The k with j<4 are finitely many for fixed d. Growing d could invalidate the polynomial menu and the negligible slack; it is excluded.

## D. Information and access

**Proved.** The seed support is at most 2^{b_core jW+ℓ}. The U support has size at least p^{L−p+1}q^{L−M} by L1. Seed-image membership of the observable words gives TV at least one minus the ratio, which is 1−negligible since the numerator exponent is O(k² log(k+1)) while the denominator exponent grows as Ω(L log p). This statistical test need not be efficient.

The prefix-clock mode proof in 08-C1R-blind.md applies directly to any competitor at the same exact length with the charged one-way interface and negligible TV error. It gives the same Ω(n) statistical lower bound with overwhelming probability. Computing L from k does not reveal the unread tape or add an uncharged interface. If the external fair tape may instead be freely rewound and rescanned, the iid decoder can reread real product-distributed fields by index, reducing the long fields one bit at a time and using only O(log(k+1)) counters and residue buffers. It still gives a negligibly close identity law in strict polynomial time, so that modified model loses the stated statistical lower bound. Readable **internal** seed replay remains charged in the present model.
