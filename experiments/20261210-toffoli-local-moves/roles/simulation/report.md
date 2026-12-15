# Simulation role: final analytic report

Status: coordinator transcription of the analytic worker's findings. Tools
were unavailable to this worker; no independent numerical run or halfway
artifact is claimed.

## Gate-set transfer

Polynomial functional compilation does not alone transfer uniform literal
word laws or bounded-window heat-bath mixing. A fixed-length injective code
identifies source words with its image, not with all target words. A length-a
code replaces a k-position source block by ak target positions. Balanced
encoding fibers and a bounded-congestion simulation of source transitions
would be sufficient ingredients for a quantitative comparison; neither
follows just from polynomial circuit simulation. Additional target moves
can also remove a slow source cut, so slow mixing requires separate control.

Verdict: retain this distinction; do not infer a full target-chain theorem
from functional universality.

## Separate audit of the frozen theorem

The worker separately reconstructed both path-rigidity arguments. It checked
the target-count lower bound, uniform intermediate-state toggle probabilities,
and forced order. For the common-control lift, conditioning on z=0 forces
the common control to appear; conditioning on z=1 recovers the CNOT proof.

It also verified the minimal-polynomial order bound: if the factors have
degrees d_j and multiplicities e_j, the order divides
lcm_j(2^{d_j}-1) times the smallest power of two at least max_j e_j. This is
less than 2 d 2^d. Distinct cyclic shifts supply at least two identity states,
so an absorbing state proves zero gap for the global uniform target.

Verdict: **promote** proof.md at its stated scope. No assertion for arbitrary
changed positions or variable-length moves is supported.

## Restricted positive direction retained, not used as a full-library claim

For gates with one fixed target and distinct positive control monomials, all
generators commute and are independent involutions. Identity words are
exactly the words with every letter count even. Pair heat bath can exchange
unequal adjacent letters and replace equal pairs by any other equal pair.
The worker developed a count-projection/adjacent-swap comparison route and
proposed a conservative polynomial gap bound for this restricted model.
The coordinator did not carry that full quantitative argument into the
present deliverable, since the user selected unrestricted ordinary gates
and the frozen-family theorem decides the requested worst-case question.
No full-NCT positive gap bound is claimed on its basis.
