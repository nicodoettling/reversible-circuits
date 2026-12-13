# W1 supplementary C1 adaptive-order profile, statement only

13 Dec 2026 UTC. Use exactly [the O2 channel and statement](../coordinator/C1-order-statement-v1.md), [C1R](../coordinator/C1R-statement-v1.md) and [L1](freeze-law-01.md) in a fixed positive quadratic length band. Let \(h=\min(t,L-t)\), \(f=\lceil\log_2(k+1)\rceil,\ w=4f\), and define
\[
 G(h)=
 \begin{cases}
 h\log_2(e n/h),& p\le h\le n,\\
 n,& h>n .
 \end{cases}
\]
Claims are unconditional. They supplement O2 and do not enter any computational comparison.

1. For negligible word TV, \(|S|+\) received past bits at the cut is \(\Omega(G(h))\) simultaneously with overwhelming probability over all cuts with \(h\ge p\) on a common run. In particular \(\Omega(n)\) holds simultaneously at \(h\ge c n\) for any fixed \(c>0\). The lower bound allows identity errors and the O2 interaction.
2. At any predetermined uniform efficiently specified early cut \(t=h,\ p\le h=o(n)\), there is a uniform strict polynomial bit-time statistical sampler with negligible word TV and exact identity on every tape, using \(O(G(h))\) state there on every tape with no past help. It may use polynomial storage at other cuts. This is the construction of [the statement-only review](review-order-statement-01.md), §4. For \(h=\Omega(n)\), [O1](proof-stream-01.md) suffices for the matching order.
3. Separately, the same existential upper bound at a predetermined late cut \(t=L-h,\ p\le h=o(n)\) holds via storing only a rank of the unprinted positions, their clock sums and the missing A displacement. This late statement has an independent proof and no application to 1 or 2.

There is no assertion of a single low-state algorithm achieving every cut upper bound at once. In particular these claims concern a state at a prescribed instant and permit larger space before and after it. First falsifiers are a fully selected clock column, a smaller side of exactly p slots, concentrated orders, a late active column with just one slot, a missed A class despite positive column counts, zero or maximal bits, a chargeable end signal, and any misuse of unconditional independence after selecting positions.
