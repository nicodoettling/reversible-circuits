# Checkpoint: gauge differences and mandatory pairs

21 December 2026 on 146675c with direct drafts.
[Q209](../anchor-checksum.md), [audit](q209-audit.md).
Only positive table synthesis. No coverage claim.

Write a candidate in Q209 coordinates (u_i,v_i). For any
difference d, prescribe the binary update sequence w_i to the
running point, with the public end check

    sum_{i:c_i=j} w_i = d_j + P_x(d)_j      for every j.

This determines every intermediate difference by prefix XOR.
If its two reads are p_i,q_i, the remaining constraints are
exactly q_i u_i+p_i v_i=w_i+p_i q_i. Hence a prescribed
trajectory gives a product of affine flats, including the
empty option when a zero pair is asked to move. Arbitrarily
many such prescriptions may be intersected slotwise. A
uniform d has uniform reads at every fixed step for a fixed
candidate. With r independent d's, failure to force both
bits somewhere on their true trajectories has probability
at most 3m/2^r by a union over the three nonzero linear
functionals at each slot. This does not supply the trajectories.

One issue with integrating them out in the unweighted Q209
bank is already local. Two consecutive mandatory copies
with the same controls and target act by the two XORs of
the corresponding bits. Simultaneously flipping either bit
in both copies preserves the entire endpoint. Therefore a
character sum against **any endpoint-only statistic** is
zero unless the two masks on the copies agree, without
isolation. This is an exact pairing of terms. Starting a
search on a quotient (or restricting to a section) removes
this cancellation; just taking higher powers of H does not.

Next: collapse the switches, use the reference change on
the quotient, and try to extract actual responses using the
full graph of the visible endpoint instead of prescribed
paths. First gap is still a common solution across queries.
