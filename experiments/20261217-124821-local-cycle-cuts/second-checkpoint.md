# Beyond square root

New target m <= N^(2/3-epsilon) for every fixed positive epsilon.
Use active components other than isolated doubled edges and four-letter
connected words on three labels. Keep up to B = ceil(A m²/N) of the
latter. If there are more, split one uniformly into two disjoint pairs.
Its column cost is O(m²/(N(B+1))). Otherwise work on the active core
of length r. Each release increases the free-pair count. At most two
new small components arise.

Separate successful fair carrier mass R (both labels remain) and D
(one lost). If R >= constant, the reverse cost is O(m³/N²).
If D >= r^(3/4), the lost old color must have its other endpoint in
the active output or a four-letter component. A doubled edge would
have come from an excluded triple. Cost O(m(r+B)/(N r^(3/4))).
For smaller R and D, improve (SP.3) by deleting a single path history
from each possible loss collision. The two trajectories stay on a
fixed z and follow all swaps on the other wire. Delete the less
probable of these trajectories at each loss, only if the collision
starts during the first H decisions. Total deleted mass averaged
over random starts after each gate is at most H sqrt(vD)/r.
Then the two-copy bound needs only R. Consequently a random braid
ordering discards o(r) or a small constant fraction of incidences at
high-degree vertices. Its expected number of repeats equals R+D.
SP.1 forces mean degree Omega(log r).

Among low-degree vertices use any short length k with >= r^(3/4)
cycles, or delete all short cycles and find k=O(log r/log log r)
with >= (log r)^k exp(-O(k_max)) cycles having no fixed vertex in
their ordered product. Concatenate paths of fixed size with two
rises and two falls, using a directed-edge norm to bound bad runs.
Write each output as a uniformly ordered path forest plus a fresh
square. The two-path case costs m^(3+o(1))/N². A single path requires
a missing vertex, but occurs only in the short abundant case.
The inserted slots are the original selected slots. Throughout the
rewrite the selected support stays connected until recoloring, and
its total degree stays O(k log r). So every intermediate state has
only polynomially many possible chosen slot sets. Randomize edge
orders of the output forest to pay for the k! possible input orders.
Connect the typical set via conditional shuffles and birth/death
of triple components. The number of triples has log-concave weights.
