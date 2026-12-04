# Independent rare-trap and escape audit

Coordinator transcription of the final analytic report. Worker saw supplied
excerpts and had no tools; this is correlated internal review, not a blind
full-source or human audit. The coordinator owns all executed checks.

Verdict: promote subject to the supplied CB inputs, the k>=2 sum, and
reversible-only ordinary gap assertion. No filesystem tools were available.

The full band and constants independently check. For Am<=N<=a0m^1.5/log²m,
N>=m witnesses positive mass by doubled disjoint edges; rarity follows from
[C N log²m/m^1.5]^m<=2^-m. A b-slot update, even with state-dependent
noncontiguous slots, joins at most b+1 old components. This proves the claimed
threshold sb and delta<=C N4^-sb. N/sqrt m>=sqrt(A N), so the prefactor is
uniformly absorbed at large N.

Under pi_A, stationarity gives mu_s<=pi/pi(A), and a union bound gives
Pr(exit by t)<=t delta. At least 1-sqrt(t delta) of conditional starting
states therefore have TV>=1-sqrt(t delta)-pi(A). This proves the root's
strong conditional-start assertion and worst-case exponential lower bound.
The ordinary eigenvalue gap statement is valid for reversible kernels only;
for generic stationary kernels one may discuss additive symmetrization,
not silently use the same eigenvalue conclusion. The main draft properly
restricts the ordinary gap claim. Optional pseudo-gap extension was supplied
but is not needed or promoted here.

The capped counting sum must start at k=2, with doubled edges handled by D.
Including Lambda_1 would invalidate the O(m²/N) bound. The root draft was
confirmed by coordinator to sum k=2..K. All endpoint inversions are correct;
at lower-band length the exponent is N^(2/3)/log^(2/3)N and at the upper end
it is sqrt N. No typical-global-start or direct-sampling hardness conclusion.
