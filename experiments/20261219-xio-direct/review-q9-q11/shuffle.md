# Full-deck shuffle input to comparison B, 2026-12-19

**Keep, conditional on the cited mathematical theorem.** B2/thorp-v1.md:7
quotes the needed conclusion correctly. Its elementary amplification
(:11-33) and the version in G1:65-83 check out. This supplements
[outer.md](outer.md):238-265; same campaign paths and base as :14-29
there, all 15 freeze-v2 entries rechecked OK. No external proof audit.

## Source and match

No local paper located in the checkout or original project tree. The
[OpenAI preprint listing](https://github.com/openai/math/tree/main/preprints/Signed-tensor-densities-and-diagram-budgets-for-coordinate-sweeps-September-26-2026)
matches the title and date. I checked the [109-page PDF linked by G1:71
and theorem-v1.md:23](https://www.emergentmind.com/openai-math-explorer/papers/475.pdf?v=adc7f12#page=2):
OpenAI, *Signed tensor densities and diagram budgets for the Thorp
shuffle*, September 26, 2026, Corollary 1.2 (p. 2), conventions in
Sec. 2.1 (p. 6), proof located in Sec. 4.9 (pp. 19-20). Adequate to
identify the statement. B2's GitHub main PDF was not directly accessible
here; no byte match, pinned commit or interpretation of the mirror query
parameter as a revision is claimed. The freeze covers the notes, not the PDF.

Set paper d=m, paper n=M=2^m, G=S_M and U uniform on G. If B is the
one-sweep law, the input is: for some absolute positive integer L,

    E_U |M! B^{*L} - 1|^2 -> 0 as m -> infinity.

This is the entire permutation, not a few cards or just a TV threshold.
Input positions map to outputs, rightmost factor first. Removing the
physical cyclic rotations visits bits 1 through m in order, with no
rotation remaining after m layers. In G1:69 and D13:49 the chronological
layer and other m-1 current bits identify one fair switch per pair
in the ideal array. Both endpoints share it; distinct addresses are
independent. Reverse the layers with the same bits for the inverse.
Corollary 4.3 (p. 20) also describes the path queries but is unnecessary.

## Elementary implication

For h independent sweeps with h eventually at least L, the centered
density f has uniform L2 norm at most one eventually: further independent
sweeps average translates. Its mean is zero, and conditioning on all but
one fair switch balances parity. For A v(x) = E_{z~U} f(x z^-1) v(z),
the matrix in normalized delta functions has entries f(x z^-1)/|G|.
Thus the sum of squared singular values is ||f||_2^2. A kills constants
and sign and commutes with right translations, as does its adjoint.

Each positive eigenspace W of A* A is therefore translation invariant
and orthogonal to constants and sign. Restrict to r=M/2 disjoint swaps,
commuting unitary involutions. If every joint sign string present is
constant, every product of two chosen distinct swaps acts trivially on W,
hence by conjugation so does every double transposition. For M>=8,
(ab)(de) times (bc)(de) gives (abc) using two spare labels. This forces
invariance under the alternating group, leaving only parity-class
functions, impossible. A nonconstant string of weight j gives at least
binom(r,j)>=r orthogonal joint spaces by permuting the pairs. Hence
||A||_op^2 <= 2/M without self-adjointness. Convolution drops the uniform
cross terms, so k independent blocks give centered density A^(k-1) f
and TV at most (1/2) 2^(-(m-1)(k-1)/2).

* B2:13-29: h=ceil(log2 n), k=ceil(20nh/m). Since m<=n, k-1>=19nh/m
  and mhk<=21nh^2. For m>=2, (m-1)/2>=m/4, giving TV <= 2^(-4nh).
* G1:69-77 and D13:53-59: h=ceil(log2(n+2)), k=1+ceil(20nh/m).
  The extra block gives v_m <= 2^(-5nh) and mhk<=20nh^2+2nh<=24nh^2.
  Use w=ceil(n/h^10), not B2:33's older cutoff. Child width
  m-floor(2m/5) ensures all final widths lie in [3w/5,w] eventually.
  Thus the two thresholds on h and m hold uniformly without knowing L
  or a rate. Width one mixes exactly; no small-width multiplicity bound
  is needed. Even 2^O(n) times v_m is negligible in N=2^n.

For G1:79-83 the cost is at most 2v_m to translate on either side by
a fixed swap, via invariance of U. Fix only independent exterior data;
use the effective permutation and its matching inverse everywhere,
including in weights. This allows bounded postprocessing, not conditioning
on a selected outcome or retaining the original switches. The guarantee
starts at the independent-bit table comparison. It proves nothing about
the actual seed distribution, array replacement or uniformity of words.
