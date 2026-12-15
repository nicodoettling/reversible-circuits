# Coxeter benchmark audit

Coordinator transcription of the worker's final analytic report. The worker
reported unavailable tools and wrote no separate checkpoint or role file.
No worker numerical execution or filesystem inspection is claimed.

**Verdict: connected restricted benchmark; universal target unresolved.**

NOT on wire 1 and adjacent wire SWAPs faithfully realize B_n, the signed
coordinate-permutation group. Its braid lengths are at most four. By Tits
word reduction, identity words reduce by braid changes and pair deletions
without insertions. Simulate deletion by moving aa to the stored suffix
using aa b <-> b aa, then refreshing aa to the chosen reference square.
Every fixed even length therefore has one connected component under
windows 2,3,4. The proof does not supply a polynomial gap.

The representation is faithful, detected at zero and the coordinate
vectors, but the group size is only 2^n n!. This cannot be accepted as the
user's requested A_(2^n) computational model.

For all three-wire reversible gates, generation of A_(2^n) is supported by
the NCT synthesis theorem, but the worker found no fixed-length connectivity
or constant-component proof. The first missing input is a bounded-rule,
length-nonincreasing complete reduction or an equivalent idle-creation
theorem. A finite presentation alone does not provide the required length
control; it may require intermediate insertion of gates.
