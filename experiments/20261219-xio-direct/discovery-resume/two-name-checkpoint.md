# Two transported names: checkpoint

21 December 2026, 146675c with direct drafts. See
[arc issuer](arc-issuer.md) and [Q220](../arc-balls.md).
New direction after the adjacent-pair audit. In the binary
template write H_r for the prefix strictly before r. An arc
with transported name t changes each H_r either by left
multiplication by t or not at all. For two fixed involutions
t,u, the set B_L of products of length <=L has size <=2L+1:
only alternating strings are needed. This makes a bounded
uniform noise on every prefix feasible even without listing
the whole subgroup.

Use the first occurrences i,k of the names as pivots. Freeze
earlier bits; up to k permit only changes at name t; use
the pair t and the canonical choice from {u,t u t} to define
all later balls. This makes the anchor data invariant. Observe
one independent uniform element of B_L H_r at each later cut,
and resample the whole word under these constraints and the
fixed endpoint. There are only O(L) prefix candidates per cut.
Shifting a prefix by a word of length s costs O(s/L) in TV.

This is intended as a block refresh for arbitrary crossings,
not a stationary sampling claim. Check the joint law of the
observations, including changed pivots, and use of common
outputs rather than hitting the other spelling. The unsolved
issue is how to handle many different names on a single
comparison path. No assumption or security experiment.
