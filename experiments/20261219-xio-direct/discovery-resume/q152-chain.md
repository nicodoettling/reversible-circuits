# Q152: finite chain and adaptive selection

21 December 2026 on 146675c with the experiment delta.
[Q152](../last-fit.md) SHA-256
d6459d21b35b6a29cb4e59e413b5e78e48a482e1763d5b285945cb107af0da39.
**Keep. No blocking issue in the identities, chain, selection
or utility.** Independent single-reader check. The calculation
here is combinatorial; no outside premise, assessment of such
a premise or claim on the outstanding probability.

## 1. Checks

Use the fields and bounds in Sections 1-3 of Q152. Work on
the common fully populated instance. Retain indexed copies,
not just distinct vectors.

* Each error equation is linear on the ambient vector x,
  even the helper's: its label is the sum of the actual
  labels and the U coordinates of the T blocks. Summing
  those r+1 error functionals cancels every actual label
  twice, leaving exactly d0. This works at a=0, for even
  nonzero a, and with arbitrary repetitions. Erasing test t
  therefore adds only vectors of defect one. Substituting
  the XOR of all companion coefficient rows and the U row
  gives a common linear map for all equations after erasure.
  In particular span B_t is consistent and its dimension is
  at most T d. Nothing needs span A to be a hyperplane
  section of span B_t.
* Write F_C(W)=#(C in W)-s dim W. For W,Z the reward
  at the intersection plus sum gains all inputs in the sum
  in neither original space; there is no rank penalty change.
  This proves the claimed lattice inequality including zero
  vectors. Intersection gives a least maximizer. Shrinking
  to the span of retained indices cannot decrease score,
  hence leaves this least space unchanged, also at zero.
* If G=F+g with g increasing, and U,V are the least F,G
  maximizers respectively, then

      F(U)+G(V) <= F(U intersect V)+G(U+V) <= F(U)+G(V).

  Thus U is contained in V. Use this once for added
  equations and once for decreased price. If V=K_B lies
  in ker d0 the two scores at V coincide. Since the B
  maximum dominates A's and F_B>=F_A, both maximal
  values coincide and K_A is also B-optimal. Necessity
  uses that K_A is spanned by defect-zero vectors. So
  (152.4) is exact and agreement persists upwards.
* The index minimization with multiplier #C+1 is valid:
  after denominators are cleared the primary integer
  objective dominates the cardinality perturbation.
  A primary optimum includes every occurrence lying in
  its span (adding one reduces the objective), and any
  two different nested optimal spans give strictly nested
  retained index sets. Thus the secondary choice really
  gives the least space. For the prefix algorithm include
  the empty prefix in recording the minimum. The increment
  vector paired with a cube point is the average of prefix
  values with weights the successive coordinate drops and
  remaining mass at empty. Its sum on any set is at most
  that set's value by submodularity. If no prefix is optimal
  the integer gap is at least one, so the projected step
  decreases squared distance by at least 1/H. Initial
  squared distance is at most #C. The increments are
  polynomially bounded integers since each rank increment
  is zero or one and the list numerators and denominators
  are polynomial. The grid and round counts suffice even
  with tied coordinates. Empty C gives the zero space.
* Different-slope score lines intersect only at the given
  fractions when nonnegative. At any tie the least maximizer
  has uniquely smallest dimension, so survives immediately
  to the right. Equal parallel lines do not change this:
  two distinct minimizers of the same dimension would have
  an optimal intersection of smaller dimension. At H0+1
  any nonzero space loses to zero. Use "largest successful"
  **on the list**; a right-open interval of successful real
  prices need not have a largest element.
* If any successful A price has agreement, the largest
  successful A price and all higher ones have agreement.
  The higher ones all fail on both sides, the selected one
  succeeds on both, even if the successes below are disconnected.
  This requires common ties using only the optimizer and
  common fields at that price, identical recomputation of
  repairs and no dependence on earlier private searches.
  Unsuccessful comparisons at smaller prices are immaterial.
  The converse in the note concerns agreement of optimizers,
  not equality of the final answers. If randomized secondary
  choices are used they should use coupled coins indexed
  by price, not a cursor depending on the private solver.
* A clean unit at every address suffices at zero. The
  failure bound M q^T uses independence over projections
  for one address, not over m. Here q<1 eventually. Real
  success and its selected price use no designation t.
  For a uniform independent designation the fraction of
  disagreeing optimizers on success is therefore exactly
  |Bad|/r conditional on the populated fields; failure
  costs at most M q^T separately. No bound on a fixed
  worst-case designation follows. No extra decisions need
  be printed. This checks only the common-field part of
  the comparison, not any external change of input law.

## 2. A more local equivalent test

At any price write K=K_A, H=ker d0 and let C_t denote
the added copies. **Disagreement is equivalent** to existence
of K subset U subset H and b outside H such that

    #(C_t in b+U) > s + F_A(K)-F_A(U).                        (D)

In fact if a B score strictly beats F_A(K), the least B
optimum W contains K and leaves H. Put U=W intersect H.
Then W is U together with one coset b+U. Its score is
F_A(U)-s plus exactly the left side. Conversely any such
coset gives a strict improvement, and if no improvement
exists, K is B-optimal and least by monotonicity. Equality
in (D) is **not** enough. If d0=0 the test has no candidates.
Equivalently one can take U inside the common zero set of
all the error functionals and b with error vector e_t:
the least B optimum is spanned by equations with errors
zero or e_t. This formulation distinguishes a large count
of added copies from their concentration on a single
extension; the latter still has to repay any lost A score.
It does not bound that concentration in general.

For unit-only lists this test can be made independently
on each projection at the **same chosen global price**.
Indeed within either consistent span the spaces generated
by different projections sum directly: their input blocks
are disjoint, and the graph of a linear map contains no
nonzero pure label. Every least optimizer is spanned by
retained units, hence splits over these spaces. Its score
is the sum of their individual scores, so each piece is
the corresponding least optimizer. Agreement is equivalent
to agreement on every piece (intersect with vectors having
other input blocks zero). This does not separate the
restoration test, which can use all projections together.
General combination lists need not split.

Boundary checks: two distinct independent added defect-one
vectors with no A rows can span an extra defect-zero
direction. Their sum need not be a retained A equation;
(D) charges expanding U to include it. With just m copies
of a single defect-one vector and no A rows the change is
present exactly at s<m, absent at equality. Zero vectors
contribute constants, including at the largest price.

The version with appended Section 5 has SHA-256
f065c98cb6ff8a78564c97a699e437258574e73acc6cafe4e597936514cccb98.
Ran its deterministic standard-library check under Python 3.14.4:

    python3 -B experiments/20261219-xio-direct/check_last_fit.py

[Script](../check_last_fit.py) SHA-256
db5cc2ad070987c3990abfc6a7f5ef9501cfca4ad8dca4e3e28c582597dfaf3d.
[Output](../last-fit-results.json) reproduced byte for byte,
including 144144 price checks and 6020 nonmonotone witnessed
decision laws. The script tests the abstract chain, not (D)
or the submodular implementation.
