# Checkpoint: asymmetric omission, not the simultaneous fair printer

Role 2, 21 December, [B](../plan.md). The user clarified the
design constraint. Retire the simultaneous fair-bank proposal
of [certificates](certificates.md) for this job. A single bank
of o(r M) bits cannot be budgeted for arbitrary independent M-bit
strings in all r slots. Use actual keys on r slots at once,
including all r-1 companions even at simulation.

For four-stream answers Y_i introduce one auxiliary M-bit U.
Real uses U uniform. Sim given missing Y_t picks a fresh seed
tuple s_0 and uses U=F(s_0)+sum_{i>0}Y_i, with Y_0=F(s_0).
The use of an independent ordinary pad makes this programming
legitimate with all r supplied keys fixed, provided the Real rule
never needs s_0. Retain the r+1 aliases in the proof, with
Y_0 also determined by U and the other answers.

In several independent projections per slot let P_i be a
short polynomial evaluation from a genuinely masked key and
its private expansion. It equals Y_i plus sparse E_i, in the
sense of a small error probability per address. The public
masked input at an omitted slot can be installed from an
ordinary decision comparison if that projection's private
witness is not needed downstream. Omission o=0 in Real, t in
Sim. Use P_i at i different from o and fill P'_o by U plus
the other P_i. Then

    P'^(0) + P'^(t) = (unit_0+unit_t) Delta,
    Delta = sum_{i=0}^r E_i.

This is one common scalar error per address and projection for
**all** switches. Even the simulated missing row has a short
witness; it uses the real private projections at all companions.
It suffices to compare only the issued programs, not the
witnesses. The identity alone does not compare any coefficients.
Aim: exploit this shared discrepancy for certificate choices,
accounting for the price of all cross-products and any exceptions.
No additional premise. Unrestricted result pending.
