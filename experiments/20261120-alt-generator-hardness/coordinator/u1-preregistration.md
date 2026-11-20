# U1 coordinator pre-registration (sealed before workers start)

Written 2026-11-20 by the coordinator before any U1 worker was spawned.  Kept
outside the repository until the U1 blind phase ends; its SHA-256 is recorded
in run_manifest.md.  These are the coordinator's own predictions, status
`conjectured`, used as audit checks.  They were not shown to any worker.

## Statement A

- P-A1.  A1 is true as stated.
- P-A2-exact.  For m = 4 and N >= 4:
  |Omega(N,4)| = M^2 + 3N(N-1)(N-2) + N(N-1)(N-2)(N-3)/2, M = N(N-1)/2,
  |A(N,4)| = 3N(N-1)(N-2)(N-3)/4,
  TV(U(N,4), D(N,4)) = N(N-1)(8N-15) / (2 |Omega(N,4)|).
  Check values: |Omega(3,4)| = 27, |Omega(4,4)| = 120, TV(4,4) = 102/120 = 17/20.
  Derivation: Omega(N,4) = sum over g of r(g)^2 with r = number of ways to
  write g as a product of two transpositions; the only non-A identity words of
  length 4 are a single connected 4-block: M words tttt plus 24*C(N,3) words
  on exactly three points.
- P-A2-shape.  A bound C m^2 / N for m^2 <= cN is true.  Expected proof
  shape: decompose a word by support-graph components; each component with v
  vertices and k edges has k even and k >= 2(v-1); exponential-formula bound.
- P-A4.  Sharp.  For fixed even m, lim N * TV(U(N,m), D(N,m)) = 2m(m-2)/3.
  (m = 4 gives 16/3.)  So the pure doubled-matching law stops being negligible
  around m ~ sqrt(N).
- P-A3.  Q(Omega^c) is of order m^2/N (crossing matched pairs whose
  transpositions share exactly one point), so TV(U,Q) is also Theta(m^2/N).

## Statement B

- P-B1, P-B2 true with undirected distance; holds for m <= 2r+1.
- P-B3.  Radius optimal: Z_(2r+2) versus Z with generators +1, -1 have
  isomorphic balls of radius r, the same identity words up to length 2r+1, and
  differ at length 2r+2.
- P-B4.  Equality for all lengths <= m iff ker(pi) contains no nonidentity
  element that is ev of an identity-in-H word of length <= m; for symmetric S
  this is: ker(pi) meets the ball of radius m (word length) only in e.

## Statement C

- P-C1, P-C2 true as stated (C2 needs exact-identity output).
- P-C3.  Efficient recognizability of T (or of some efficiently testable
  superset with noticeable U-mass outside) is needed; without it a keyed
  pseudorandom subset gives a model counterexample.
- P-C5(ii).  With T = words reducible by tt = empty and commutation of
  disjoint transpositions: for fixed m, lim N * delta = m(m-2)/3, half of the
  A4 constant: of the 24 length-4 identity words on exactly three points, 12
  have letter counts (2,2) and are in T, 12 have letter counts (2,1,1) and are
  not.
