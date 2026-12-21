# Five-cube cycle checkpoint

Role 2 on 146675c with direct drafts.
[Q160](../fair-tiles.md), [absorbed bottom](absorbed-bottom.md),
[bilinear bottom](bilinear-bottom.md), [signed proof](report.md).
**Keep for a conditional transfer with explicit parameter choices.**
The new terminal whole-publication comparison is not proved.

* Use one **connected** cycle of 248 vertices, eight groups of
  31 punctured five-cube points. Split the parent summands among
  the groups, not the XOR of one parent answer across eight
  separate cycles. Every public entry is shared once across all
  I rows; all private entries are shared independently per row.
  Use fresh polynomials also on zero padding and at repeated
  dictionaries. At most two exposed evaluations per group are
  needed. Keep the public constant matrices in the dummy trial.
* With W=2^floor(b/64) and M=2^(b+o(n)), take
  k1=2^(2 floor(5b/16)) on intermediate edges. Retain up to
  three iid sparse hits per tile, replacing an overflowing tile
  by zero. The probability of any change in one target stream
  is <=(M/W^2)(W^2/sqrt(k1))^4=2^(-5b/32+o(n)).
  This particular argument would not justify rank three at
  the original k_b=2^(2 floor(b/8)): its displayed exponent
  would instead be +19b/32. Use the Q238 terminal weight cap
  for actual generation; the comparison goal uses iid bits.
* Use s=ceil(log_8(4 n^2)) intermediate cycles and one
  terminal cycle, reducing the earlier seven-cycle count by
  s+1 so their sum remains m0=ceil(log2(12n)). A padded
  q0<=4n^2 at the Q160 output suffices eventually. The
  recurrence ceil(q/8)+6 ends at <=8; the final split gives
  one product. Split the linear columns too, padding each
  group to k1 and appending the two new k1 blocks. The last
  leaf then has two iid dictionaries of width M/W, a linear
  dictionary of width 3k1, independent uniform coefficients
  and two independent rate k1^(-1/2) errors.
* For signed estimates at these new levels, 2^s=O(n^(2/3))
  so the rank-three cost beats even the full signed expansion
  there. At later, higher steps use the existing negligible
  ordinary and cap terms, not that same rank-three rate. The
  old C=2^100 suffices by keeping L<=1+2^(-90) in the
  stopped estimate instead of bounding all 248 factors by
  three. Total list length stays <=N^40.

See [the full calculation](cube-cycle.md) for proof details,
including a direct splice before Q160. This replaces the
currently open single-block publisher obligation by a different
one, not by an additional assumption.
