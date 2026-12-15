# Final role report

Verdict: promote the fixed-gate theorem only at its stated scope. For N>=6 and positive even b, E T_drop<=9N^3/(b+1). The conservative arbitrary-word voter argument also audits, but alone gives O(N^4/b). A random marked vertex after a reset may improve distance-two progress by N; joint conditioning and earlier encounters remain unresolved. No uniform N^3 theorem is certified.

Review is correlated internal analysis, not independent human certification. Coordinator reran the smallest decisive checks.

Final follow-up: the random marked vertex N^3 route remains unproved. The missing
lemma is that after a uniform-transposition reset, every deterministic suffix
of length C N^2 gives a drop with probability at least c/N. Avoiding fallback
at the mark and its cycle predecessor keeps the mark moved, and an insertion
incident to it creates a long cycle. However, earlier ordinary encounters can
reset without dropping, and stopping/restarting there biases the marked-vertex
and insertion-time distributions. Marginal uniformity under deterministic
collapse/swap maps does not resolve that joint conditioning. Commit only the
audited N^4 log N theorem.
