# Halfway checkpoint

**Proved refinement:** remove the exact-history-budget cutoff by asking for
hardness of finding any polynomial-length legal local proof to a palindrome.
This stronger statement is stable under additional known polynomial local
rewrites: reverse the preprocessing history and append it to the recovered
proof. It remains a concrete candidate OWF assumption through the prior
fixed-budget sampler-map implication, but has no known equivalence to the
public-seed hiding game.

**Proved normalization:** all length-m palindromes connect in at most h^2
local moves, h=m/2. With unrestricted polynomial certificate lengths,
any-palindrome proof search is equivalent to routing to one fixed public
palindrome. This makes the problem planted local proof search, not recovery of
the secret original seed or random tape.

**Hidden-point audit in progress:** a borrowed bit makes the exact point oracle
an even permutation, avoiding the NCT parity obstruction. Semantic invariants
are identical for every point. Symbolic Boolean coefficients reveal the point
if efficiently computed, but no polynomial algorithm for computing them from
arbitrary rewritten descriptions has been justified. Ordinary arithmetic
factorization over extension fields is not automatically applicable.
