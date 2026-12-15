# Are Spin the only two heat-bath components?

Date: 2026-12-11. User-authorized follow-up on A_3(n), the full alphabet of
distinct <=3-wire permutations with one idle. Fixed length m, rightmost-first
composition, uninitialized wires, and nonwrapping contiguous windows <=b
remain mandatory. The target is uniform on the full identity fiber, or on
one explicitly specified canonical Spin fiber when studying sectors.

Kernel: hold with probability 1/2; otherwise choose k uniformly from
2,...,min(b,m), a starting position uniformly, and a uniform equal-length
same-product replacement. The component question is separate from rates.

Primary objective: prove that Spin classifies components, or find a genuine
additional invariant, for some absolute b and suitable growing lengths.
Previous result: Spin is invariant at n>6b and both signs occur at all
m>=m_0(n)=O(n^2). Absence of isolated states is also established.

Three analytic roles pursue local presentations, same-spin obstructions,
and fixed-length/slack arguments. Each owns only its role directory. The
coordinator audits reports and runs exact checks; unavailable worker tools
must be disclosed rather than counted as independent computational review.

## Named falsification target

Check a path-rigidity lemma for three-wire gates whose every output depends
essentially on every input. An output of a k-gate circuit can depend on at
most 2k+1 inputs. A specially arranged path saturates this bound and may
force every equal-length factorization to have the same ordered supports,
with only one-wire NOT gauges between factors. Verify all induction steps,
including replacements that introduce previously unused wires.

If valid, arrange the paths into a periodic support cycle longer than b,
raise its permutation to a finite order, and square the resulting identity
word. Check whether the rigidity survives every later update. Count
components under wire relabeling and use repetition, not idle padding, to
reach growing lengths. Do not silently assume polynomial length if b grows.

## Exact checks planned before execution

- Verify a concrete full-dependence three-bit permutation and the claimed
  output dependency sets along short paths.
- Enumerate complete two-gate factorization fibers on five and six wires,
  over all three-wire gate descriptions, including a spectator wire in the
  latter case. Deduplicate accepted global permutations.
- Enumerate cycle permutation orders at a stated small range; validate
  identity powers and predicted gauge moves. Treat finite order as a
  constant only when b is fixed.
- Compare a tiny complete component with the predicted gauge orbit when
  feasible; do not infer general classification from finite checks.

Expected failure modes: propagation cancellation, an unjustified saturated
dependency-cone inference, new support choices after one update, a hidden
ancilla, incorrect treatment of seams, or superpolynomial length when the
window bound grows. Preserve any valid conditional positive lemmas even
if the global conjecture fails.

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Baseline: six untracked experiment directories, no tracked edits.
Use Python standard library and deterministic exhaustive checks; no seed
is needed. No manuscript/map/skill integration is implicit in this run.
