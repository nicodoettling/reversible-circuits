# R2 immutable halfway checkpoint H1

2026-12-01, first mathematical handoff. Status: author derivations awaiting
independent reproduction and audit. T0 and proposed checks are in plan.md.

For base word b of length h in UT_{n−1}, let P_t be its prefix product and
v_t=P_t e_{n−1}, 0≤t≤h. A unique interleaving inserts x_t copies of g_{n−1} in
the t-th gap, sum x_t=k=L−h. Block-matrix multiplication gives endpoint
(P_h, sum_t (x_t mod 2)v_t). For P_h=I the number C_b(k) of identity
extensions is the sum over z in ker[v_0,…,v_h], |z|≤k and |z|=k mod 2, of
binom(h+(k−|z|)/2,h). The target base marginal weights each b by C_b(k),
including h when h is random. Uniform over bases of the same length can be
wrong. In n=4,k=2, g₂g₂g₁g₁ and g₂g₁g₁g₂ both have endpoint I, the same
base gate totals and the same vector span. The five gap vectors split 4:1 vs.
2:3 between e₃ and e₂+e₃. The respective multiplicities are 11 and 9.

Syndrome DP can sample a uniform fixed-base lift, but the explicit syndrome
space permits 2^{n−1} values and it does not sample the tilted base law.
A different construction exposes independent fair switches in an iid literal
word. Distinct slots for row i use (g_i,g_{i+1}) versus the reverse. The
matrix difference is E_{i,i+2}. As prefix and suffix vary, the difference
at row i is suffix row i+2, and all later rows agree. Within its own block
all row-i switches have zero cross term, since upper triangular Q has
e_{i+2}ᵀQe_i=0. Different i use separate contiguous windows, so the part of
the suffix after a block is a common invertible postmultiplier. Reserve a
prefix with independent single-letter choices g_j versus g_{n−1}, one
interval per j<n−1, which give full first-diagonal parity freedom on
successful skeletons. Good skeletons have constant literal endpoint
multiplicity across the permissible parity coset.

Fresh independent gaps preceding already exposed suffixes send row i+2 near
uniform on its affine trailing-bit cube in polynomial time. For a pinned row
q, right multiplication by I+E_{q,j} flips coordinate j unconditionally.
For j≥q+2, use the product of two conjugates of g_{j−1} by
A=g_q…g_{j−2} and B=g_{q+1}…g_{j−2}. The corresponding columns differ by
e_q and the product equals I+E_{q,j}. Both conjugates together take at most
4n nearest-neighbor letters. Uniform cube Poincaré and path comparison give
relaxation ≤8(n−1)n³, and the fresh gaps possess a positive holding
probability on this row quotient. This leads to a self-contained polynomial
rank threshold without a literature mixing assumption.

Next: full normalizations, explicit failure budget and implementation of
the extension-count/unranking recurrence plus independent exact small checks.
