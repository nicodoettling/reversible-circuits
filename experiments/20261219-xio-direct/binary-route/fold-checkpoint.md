# Q113 check and simplification in progress

20 December 2026. Sections 1-5 of [Q113](../folded-lists.md) check
out. In particular at a fixed level the two child queries together
have multiplicity two over addresses; there is no subtree union.
The OR of paths tolerates duplicate index readings. The repeated
root cost saves alpha/8-alpha/100 before the polynomial and sort.

New route: replace every positive-level call by the same unweighted
subcube XOR of the output of a polynomial-length positive permutation
word. Slice on R reserved input bits. A sparse version of Q108's
first commutator works cheaply on a slice, since few moved points
of the slice hit the slice. Send each conditional triple to its own
summation tag with exactly one point inside the subcube. Its displacement
can be a whole column of the desired weight matrix; different output
bits of the original permutation use different tags. Include extra
reserved summation bits for padding, so every level uses the same
width. Need to charge defects over all slices, replicated addresses,
and the cost of selecting the slice before the path decoder.
