# Q209: one anchor and soft interpolation, independent check

21 December 2026, 146675c with direct drafts.
[Q209](../anchor-checksum.md), [contract](../plan.md).
**Verdict: keep at stated conditional-transfer scope.** No blocking
error found. This is a proof and source read, not a rerun of Section 7.
No conclusion that the bank supplies a response.

* **Slots and exactness.** For integer h>=1 and n>=4 I get
  m=h(2n(n-1)+6n binom(n-1,2)), hence 96h for n=4. In the
  two-Toffoli switch the second product differs by enable times
  the first control, and the spare is restored. The four-operation
  switch then adds (c+enable*a)b+cb to t, including when c starts
  dirty. The two switches use six mandatory gates in all. Permitting
  arbitrary shifts thereafter is valid as a widening, not an
  assertion about the original word length.
* **Gauge.** Each gap shift is forced by its incoming and desired
  outgoing anchor states, including the end gaps. In the difference
  action the anchor product uv cancels, leaving (209.3); ignoring
  other anchor coordinates therefore costs exactly the indicated
  multiplicity in translation space. Recentring by d is an
  involution on strings: changing (u,v) to (u+p,v+q), where the
  running difference controls are (p,q), changes the increment
  on that same difference by pq+qp=0. This proves synchronization
  for the whole sequence, not just for the final permutation.
* **Isolation.** Two constrained minima for bit j, with all other
  weights fixed, have slopes zero and one in w_j if both exist.
  A tie of distinct global minimizers needs such a tie for at least
  one j. The bound l/R applies without independence of tie events.
  It does not bound the number of nonsolutions at that cost.
* **Lists.** With l=2m>0 and the stated q, pq>=6. The rectangle
  has more than D^2/(4l)>=p^2 q^2/(36l)>qL coefficients,
  and D<pq. In the soft case (q-1)^2/(4l)>4qB/rho^2;
  M(M+1)/2<=M^2 also at M=0. Rounding down loses less
  than one per correct argument, so the sum of orders is at
  least q. Formal substitution along Z=F_b(X) preserves those
  orders because F_b(t+U)-F_b(t) is a multiple of U.
* **Repeated roots.** After division by the common X power, a
  root of order s at X=0 gives X order at most s after
  Z=a+X Z', witnessed by the Z'^s coefficient. All larger
  powers have greater order. Summing the child reduction degrees
  thus costs at most the parent degree, and the number of new
  nodes is also at most that degree, even counting constant
  reductions. No simple-root or separability hypothesis. At most
  l levels are needed; verify the entire action of each survivor.
* **Normalization.** Under the ordinary Euclidean inner product
  chi_z/sqrt(q) is unit, so (209.8) costs exactly the dimension.
  Similarly the Fourier coefficients in (209.7) use 1/q, not
  1/sqrt(q). Absolute values and independent per-t real spans
  do not allow changing b with t. For the arithmetic assertion
  read B,rho,A and the responses used to form A as having
  polynomial-bit effective descriptions (e.g. rational responses,
  rational B and the stated square roots for A). Arbitrary
  mathematical real responses satisfy the inequality but by
  themselves do not specify a finite algorithm. Exact floors use
  comparisons of squares; no sum of radicals need be evaluated.
* **Bank and transfer.** At fixed k the largest displayed tensor
  uses at most k+1 copies of a point and summation indices, hence
  dimension at most N^(2k+2) before the cost accumulator. Sum
  over each shared letter only once. The magnitudes before Fourier
  normalization are at most 4^m N^k. The isolated restriction,
  gauges, per-t bases and all candidate verifications have bounded
  polynomial work in N. The eventual common length has at least
  six surplus positions both for the 3m+2n lift and the source.
  Identities of lengths two and five suffice. Coupling all
  table-dependent attempts gives a discrepancy probability at
  most the common exhaustion probability, at most exp(-n^2)
  under the stated repetition condition. This controls polynomially
  many calls and includes unequal input lengths. Keep the finite
  conventions of Q32, not the n>=4 schedule, for smaller n.

First gap unchanged: an effective answer bank with the required
average against a **single** solution for every promised table.
