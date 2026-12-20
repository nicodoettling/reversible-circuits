# Q108 exact probes: midpoint

20 December 2026. **Keep through Sections 1-3**, with a local
wording correction. Pure implementation audit of
[Q108](../exact-probes.md), positive same-wire NCT, rightmost first.
No experiments or additional premise.

* There are N/2 moved points; their expected same-row partner
  count is <=(N/2)(s-1)/(N/2-1). The stated exclusion cap works.
* A possible marked trial-edge has <=2(1+s^2)sJ possible neighbors:
  some endpoint of the second edge lies within distance two of
  an endpoint of the first. A connected B-set costs at most
  2^sqrt(B) N^(-4) in probability using p>=eta n-1 and rank
  >=sqrt(B). Thus O_eta(N) sets suffice and conditional selection
  uses only linear equalities on the color coefficients.
* At line 121 say **participating** row with no incident defect
  in this color. Other-color or excluded rows might contain
  partners. For participating rows the disjointness argument is
  correct. For [P,Q]=P Q P^-1 Q^-1 and triples meeting only at a,
  the result is (a P(a) Q(a)). This gives both signs in Section 3.
* At most 6+6(B-1) positions in a row can be affected, even after
  union across trials. Powers preserve this common fixed point
  and the correct triples, killing every cycle's two-part.

Checking the finite-word selection and literal expansion next.
A shorter implementation of the color formulas uses the same
two-triple commutator recursively for AND, no 5-cycle conversion.
