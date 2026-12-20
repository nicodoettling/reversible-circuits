# Test of the conjugate split assumption

2026-12-18, commit f6918c46e048339aa330fb67e978da69df5bcb6e.
The primary target is the joint law of public H = U^{-1}V and the full
randomized word starting from W(U,V)=(P U Q)^{-1} D (P V Q), or after
privately refreshing a uniformly chosen half at the same product. H is
uniform over all eight-gate identities on n−1 data wires. All gates are
ordinary positive Toffolis. Words act rightmost first. D is the fixed
four-letter relay for T(7,2→0). The whole input has k letters. Append k
copies of T(0,1→2). For M=2k run M³ attempted updates. Hold with probability
1/2, else redraw uniformly at the old product on a uniform one of M−3
four-gate windows, including self. No wrapping, thinning or burn-in.
The intended scale k=n^4 at n≥26 is beyond direct cubic experiments.
Separate any real-scale early-time bounds from finite experiments.

Use exact conditional simulation in C++ with the previously audited
pattern library. Preserve the context and chosen relay detector of the
last study. Add a direct public challenge test by stratifying on the
relay product and estimating a known event under the exact law, without
giving hidden data to a test. Keep the public test separate from selected
diagonal comparisons. Check a longer input at n=26 and k=40, and different
gate positions. Seek a preprocessing rule independent of the hidden
position, prove its scope, test if deliberate overlaps defeat it and
retain the conditional iO reduction. Use disjoint seeds and predeclare
validation. Include null and failure cases. Unresolved means no
asymptotic conclusion about the original schedule.

Initial public test. Use Q empty, P the path from the previous study.
Accept on H=(u^{-1},u) for the chosen relay u and presence of either
of its two letters in the final output. Compare the original with an
actual hidden half refresh, keeping self. Use four seeds 8311–8314,
256 independent trials per arm per seed at k=26 and 64 at k=40.

## Repair chosen for analytic testing

Treat a distinguished data wire t (start with t=i=7) as an additive target
between uses as a control. Reduce the remaining word by cancelling identical
pairs. Log each t toggle as an XOR label at the reduced data prefix in
execution order. Move quadratic labels toward the root by substitution,
and move cubic labels up until their first dependence. Synthesize the
remaining labels deterministically and pad to a public polynomial bound.
Check this construction on random short dirty contexts, deliberate
overlaps, both orientations and every 25-data-wire representative of
the attacked relay product. Compare shifted edits, control separators and
a relay aimed at an unprotected target. No knowledge of the hidden
location, no varying public output size. The test target is exact equality
of normalized starts, which implies equality after every subsequent walk.

## Shift the target

Test the same public event on a different target, 9. Use Q empty,
P starts T(1,9→2) followed by T(1,j→j+1), j=10,...,15. This P avoids
wire 7. At k=26 compare the original cubic walk in the two conditioned
worlds with seeds 8401–8404, 192 per arm per seed. The 7-normalizer alone
can leave these words unchanged before its length padding. Distinguish
between testing a syntax difference, testing the original walk and
claiming an attack after adding extra padding. Goal for the next version
is to remove these shifted examples at preprocessing.

## Residual test after the compact normalizer

The compact version contracts alternating relays left-to-right, reduces
commuting pairs and chooses a canonical order, with exactly the original
length. Test a deliberate overlap. Prefix P ends F A F where F=T(10,11→3)
and A=T(3,4→5). Then P u contains two different relay products sharing A.
Use target 9, P=(T(1,9→2),T(1,12→13),T(1,13→14),T(1,14→15),F,A,F).
Test for presence of T(5,6→9) after the full compact preprocessing and walk.
Compare W(u,u), W(u,v), W(v,v). Four seeds 8501–8504 and 128 samples
per arm per seed at k=26. This is separate from the targeted public test.

## Overlap-safe replacement rule

Try invariant decomposition of possible four-letter relay substitutions.
Saturate per-position sets over all relay witnesses, merge intersecting
possible windows, then explore each actual regional orbit up to R² words,
R=6(d−4) implementations on d data wires. Normalize small orbits exactly.
Afterwards apply the original compact pass as an optional fallback against
simple cancellation and commuting changes. Verify region invariance,
preservation of the entire permutation, all 126 choices and all positions
in the fixed contexts. Sanity-check the cap on three consecutive equal
relays where independent choices give at least R³ words. The security
game should directly probe residual cases and have a constant hybrid
loss. Do not equate exact removal of a subfamily with security.

## Final candidate and validation

The naive projection search can include globally incompatible labels. Use
an exact merger of independent interval orbits instead, freezing an
oversized part. Claim orbit invariance only when no part overflows.
Then use compact reduction and pick one half fairly before rebuilding a
symmetric start. The choice is independent of the attack position. Test a
remaining braid, T(3,4→5) T(3,5→4) T(3,4→5) versus the opposite braid
with common fourth letter T(12,13→14) and original seven-gate cycle path.
The frozen detector counts at least three copies of T(3,4→5) in the final
word. Compare the two surviving diagonal laws, as the modified hidden
switch gives their equal mixture. n=k=26, four seeds 8701–8704 and 256
per arm per seed. The test only addresses the indicated residual pair.

## Additional residual holdout

The threshold three count on the surviving braid never fired. Keep it
and use a more sensitive second detector on fresh seeds 8801-8804 with
256 per arm. Test the presence of A (at least once) for the same braid
and observe an additional aggregate count. This is exploratory validation,
not an asymptotic security test.
