# Algebra role: final analytic report

Status: coordinator transcription of the worker's analytic report and final
follow-up. The worker had no functioning filesystem/tools in its execution
context; it did not execute experiments or write a halfway artifact. This
deviation from the role protocol is recorded rather than claiming otherwise.

## Promoted result

The worker supplied the directed-cycle construction in proof.md. Every proper
contiguous segment is a directed CNOT path. Target counting, toggle frequency,
and the forced precedence order prove that its full NCT fiber is a singleton.
Using one common control lifts the construction to pure ordinary Toffoli.
Repeating a cycle to its order gives an identity; all repetitions remain
frozen. A minimal-polynomial argument bounds the order by 2 d 2^d, so the
identity length is polynomial in N=2^n.

The coordinator reconstructed the proof and checked concrete orders and full
replacement fibers using frozen_check.py. The two other analytic workers
reviewed the argument separately. Verdict: **promote at exactly the scope of
proof.md** (fixed length, contiguous windows, full permutation equality).

## Additional local relations retained

For involutions a,b,c, aa can be replaced by cc, and aa b by b cc. A visible
square can therefore be transported using three-gate windows. Commuting
gates can swap. These relations require a usable local pattern; they do not
produce such a pattern inside the frozen family.

Four-gate relations can change gate-type count parities that survive all
two-/three-gate fibers in the exact n=3,4,5 checks. The concrete tested
four-gate relation is recorded in check.py and results.json. This explains
why some small instances connect when four-gate windows are enabled, but
does not contradict the larger frozen family.

The worker also proposed bounded-window reductions for identity words using
at most two distinct gates. These restricted reductions were not needed for
the final theorem and are not promoted to full-library connectivity or
mixing claims in this experiment.
