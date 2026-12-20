# Compact identity words at one truth-table length

Started 2026-12-17, commit f6918c46e048339aa330fb67e978da69df5bcb6e.
The target is uniform on the literal ordered length-m identity words of
each named alphabet, acting rightmost first on all bit strings. Put N=2^n
and focus on m=N. No initialized workspace. Keep the existing manuscript,
other experiments, and project map changes separate.

1. Test the proposed cyclic factorization for the alphabet hP, where P
   increments modulo N and h acts on four successive labels. Check all
   products at small abstract sizes by independent counting, test single
   bond fibers and the cyclic boundary, then evaluate compiled instructions
   and sampled words on all inputs. Look for an extra permutation transported
   around the circle or a hidden multiplicity. Distinguish the alternating
   and symmetric group versions.
2. Check the different target of distinct products of two point
   transpositions. Test inverse-multiplicity rejection exactly at S3 and
   S4, including source lengths 4 and 6. The cost argument needs a
   separate moment bound. Test the existing source decoder on fixed seeds.
3. For positive ordinary Toffoli and NCT words test directed-cycle detours,
   the power-of-two order bound, and lengths exactly N. Look for failures at
   block boundaries and compare with short-window rigidity. Separate worst
   starts, typical words and proper-wire rewrites. Check the boundaries
   m=0,1,2, odd lengths and small n analytically.
4. For full-description iO state a conditional implication for compact
   polynomial lengths. Explicitly identify hidden randomness, the public
   view, polynomial verification and where statistical overlap would fail.
   No cryptographic security inference from finite tests.

Use Python standard library, seeds 71, 991 and 1543 for sample tests. Run
from the repository root with

    python3 -B experiments/20261217-140925-compact-bridges/check.py > experiments/20261217-140925-compact-bridges/results.jsonl

The check records exact parameters and file hashes. No burn-in, thinning
or stochastic mixing estimates. Keep proposals only with analytic proofs
or named missing lemmas and record both positive and negative findings.
