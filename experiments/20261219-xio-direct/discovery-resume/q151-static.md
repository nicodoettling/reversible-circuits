# Q151 static identity and utility only

21 December 2026 on 146675c with the experiment delta.
[Q151](../anchor-issuer.md) SHA-256
29ae3bb585559f495bea00d187b87ef2dd4d10629de653e9cc6e96f4558588cd.
**No blocking error found for the fixed common order.** This
is a single-reader check of the binary identities, (151.2)
and (151.3) only. No review of the surrounding changes or
premises, or claim on the size of the remaining probability.

Use the notation of [omission Sections 1-3](
../constructive-resume/omission.md) and Q151. All calculations
are conditional on the specified fields where appropriate.

* With omission t>0 the companion rows have individual error
  bits E_j. The completed t row has error XOR_(j!=t) E_j,
  even for arbitrary supplied Y_t, by the definition of U.
  Once all actual companions are correct this reduces to E_0.
  With omission zero only the actual individual rows matter.
  Thus exactly the claimed nonomitted tests suffice. Nothing
  at the omitted slot needs to be drawn to choose a teacher.
* At one address, one projection, at most (r+1)D input
  incidences need be error-free. A union bound gives q.
  Independence across projections gives q^T at that address,
  not a product across addresses. Union over M suffices,
  also for the all-populated joint clean event. For each
  omitted initialization this sufficient event need not be
  necessary.
* Given the pre-anchor fields and a successful full teacher,
  (151.1) is consistent at the incumbent. A fixed proposed
  refit with >B failed addresses has an immutable set of
  >B addresses at which **even the teacher** fails for it.
  None can appear among the h independent anchors. The
  union over the 2^(rTd) possible refits gives (151.2)
  without conditioning on a learned refit. At the specified h
  the exponent is <=rTd(ln 2-1)-2n. Since k=2^(8v),
  r=2^(2v), T=2^v, d=2+(r+1) sum_(j<=D) binom(k,j),
  rTd<=2^((8D+5)v+O_D(1)); h costs at most another
  factor 2^v up to rounding and lower order terms. This is
  a fixed-power saving on M>=2^b. All-address anchoring at
  B=0 instead gives exact agreement at every teacher.
* For the rank refinement one must use **the union of
  teacher mistakes**, not count final failed addresses
  as invariant within a reading class. Every tuple in a
  class has the same vector of teacher mistakes. If any
  member fails at >B addresses, that union has size >B,
  and every member is excluded on sampling any such mistake.
  The number of classes is bounded by the product of image
  sizes of the binary row maps. Final answers need not be
  identical across a whole reading class.
* On G, at an anchored m the only allowed successful columns
  before c_m under omission o have S_ml={o}. For two distinct
  omissions the first such earlier columns cannot coincide.
  Hence the teacher vectors agree exactly when both indices
  are outside J. Empty holder sets, duplicate anchors and
  two different earlier columns at one m need no exceptions.
  Refitting and rescanning with common ties then agree also
  at nonanchors. Converse agreement of refits is not asserted.
* Under the stipulated iid slots the individual error arrays
  are exchangeable **before** fixing the keys. A fixed public
  order (possibly different at different m) preserves this.
  On G and |J|=j, a given distinct ordered pair avoids J
  with probability (R-j)(R-j-1)/(R(R-1)), by symmetry.
  Multiplication by the joint masses of G,|J| and summation
  gives (151.3), with no division by Pr[G]. This is not a
  statement conditional on arbitrary realized keys. If
  allowing a data-dependent order, require joint slot
  symmetry or independence of the errors and keys; just
  choosing an order before noise would not alone imply
  exchangeability for a slot-asymmetric function of the keys.
  There is no such issue for the stated fixed order.

The override list only needs the actual target answers.
On absence of excess it restores all rows, with fixed flags,
padding and recomputation off the anchors. Initial failure or
excess is a separate branch, not an interpolation success.
Neither (151.2) nor the static identity bounds the middle
change by the required small constant for arbitrary incidence.

Rechecked the specified scope at SHA-256
c57105544125c167e61bd3cf8bcc12646627d6d096c389db061e6ed57238167e.
Section 5 now explicitly states independence of the fixed
orders from keys and errors, resolving the qualification.
