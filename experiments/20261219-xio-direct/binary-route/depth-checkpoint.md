# Depth pass: checkpoint

20 December 2026. December B, positive same-wire NCT, rightmost first.
Only known endpoint tables or full Boolean witnesses. No premise.

**Candidate (proof in progress).** Use one variable per *distinct*
bottom signal in a real span computation, not one per use. The two
costs are squared norms of a representation of the target on active
columns and a separating functional evaluated on all columns. Reflect
in a fixed nullspace and a variable coordinate subspace. A finite
average of powers should give a bounded polynomial of degree of order
the geometric mean of the costs. Its coefficient bound can be taken
after merging repeated variables. Substitute short formula pieces
only in the resulting low-degree monomials; split the *joint* product
of each such monomial once using the cylinder construction. The
returned program must be fixed from actual tables by Q32, not from
the chosen representation.

**Open at checkpoint.** Check the two spectral estimates, the cost of
the joint splitting including arbitrary reuse, and how far this goes
for general Boolean DAGs. No unrestricted transfer claimed.
