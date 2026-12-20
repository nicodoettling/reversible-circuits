# Q9-Q11 review checkpoint, 2026-12-19

Role: internal proof review only; nonblind, no primitive review, experiments
or certification. HEAD 55749c98b892df5026e5db3920b08ad8f8d033fa plus the
working-tree texts in the parent directory. December plan lines 10-25
override the historical November target. No import from the old campaign.

**T0 (conditional implication under review).** For N=2^n, n/4 <= h <= n,
two equal scalar functions given by private fan-in two circuits with the
same public depth bound o(n), use only the independent comparisons stated
in Q9 and Q10 as black boxes. Check the transformation from a *yet to be
constructed* S meeting Q11 Sec. 1 to a bounded poly(N) scalar compiler.
One output is a fixed-length whole five-state program (rightmost first),
exact on every tape after verification, with a constant exponent saving
in h. Compare q0=poly(N) fresh outputs including public data for arbitrary
nonuniform poly(N) observers given both descriptions. Review the finite
losses (11.8), (10.6), (9.4), including bounded sampling. Not an
implication to the entire NCT compiler here, nor a premise that S exists.

**Q9 preliminary result.** The recurrence p_(t+1)=2(1+p_t) and the
leaf-to-root elimination of inactive halves work on fresh formula
occurrences. Truth tables in records are public universal-gate constants;
the raw dependency count is seven. With Q10's smaller m, height is at
most 2^(8dm+O_d(1)), and weighted fanout yields (9.3). The selected row
must discard its ordinary list and its old overflow flag before the light
seed comparison. The uniform-coin midpoint retains only its encoded row
and fields computed from it, not its selected spelling. Keep the public
source pair fixed. Q9:89-90 needs polynomial comparability, not a literal
fixed power for all h.

**Remaining.** Trace Q10's reindexing, placement and shares in both
directions, bounded sampling through intermediate comparisons, and Q11's
signed carries and public preprocessing. Recompute the whole-product
bound and collect endpoint costs. S remains unresolved.
