# Statement-only card 17. Exact prefix comparator for the high-rank rotated carry table

For k=O(log s), n=2^k≤s, use the physical table E'(z) and h-drive D_h of statement 16. For any j,l in [0,n−1], k-indexed n-bit masks z,z' and ordinary residuals u,v of length at most ell=O(log s+88), one can decide

    E'(z) D_h^j u = E'(z') D_h^l v

in 2^{O(k+ell+15)} poly(s,n) deterministic time, uniformly on all valid labels. In particular every actual coincidence among prefixes of several full rotated banks is decidable in polynomial time, even though j itself may be Theta(s). Each native prefix can be assigned the presented form with a bounded residual, including partial h-drive transitions.

An exact rotated table with arbitrary prescribed h output vectors (block0/block2 only) can be encoded by per-column lookup functions of the same k high address bits used in card 14. This adds O(k) global address wires; the table precomputation may have O(ns) bits. Comparing the two displays reduces to a learned table E'' times a single power D_h^{l−j} against a short literal delta=u v^{-1}. On the open cone above row 14 each h output of delta in row 15 reads only original h bits in rows 15,...,15+|delta|, provided s>15+|delta|. At t source zero the table is inactive. For |l−j|>|delta| with |l−j|<s, the extreme cyclic-shift coefficient of that power provides two valid differing inputs that contradict equality. If s≤15+|delta|, expanding the power has only O(ell+15) literals. For negative powers check the leading block entry of the inverse two-plane drive and choose an appropriate source block.

The card states a decision comparator and hence the ability to construct actual multirow intersection profiles of this rotated real source. It does not assert computational hiding of those profiles. Distinguish the actual pointwise sparse-table action from a surrogate that assumes surrounding residual words preserve t or the source bit.
