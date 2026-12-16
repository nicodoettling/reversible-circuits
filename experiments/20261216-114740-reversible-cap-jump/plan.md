# Reversible jumps across component caps

Target the uniform law on ordered words of m transpositions of [N] with
rightmost-first product identity. Study even m>=2, N>=2. Use a fixed
mixture with the half-lazy uniform nonwrapping adjacent pair heat bath.
Propose a simultaneous change of many slots only on a designated set,
with auxiliary codes and null proposals for invalid reverse codes.

Check exact stationarity, identity, per-input escape, complexity of each
jump, and the remaining cuts. Distinguish the balanced transition from
the rare-cap regime and from long words. Test S3 length 4, S4 lengths
4 and 6, exceptional lengths, count bounds, and a nontrivial jump case.
Failure modes include losing labels in the encoding, missing the
reverse probability, or merely moving the bottleneck to a larger set.
Use deterministic Python enumeration and explicit commands in the manifest.
No burn-in or thinning.

Extension during the run. At the long-word base use a random flag from
the Section 24 good-set argument. Test both directions of a symmetric
prefix replacement using a single trial of Section 22. Check a tiny
example with asymmetric flags and rejection, and replay both directions
at feasible trial lengths. This includes fixed products of either sign.
