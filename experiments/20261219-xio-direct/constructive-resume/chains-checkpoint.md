# Q199 audit and changing the path law after prices

Role 2 on 146675c with direct drafts. [Q199](../selector-chains.md),
[Q198](../whole-history.md), [signed variant](signed-history.md),
[contract](../plan.md). **Keep Sections 1-4 as a conditional
route and all-price alternative.** Proof audit, not a check
of the scripts. No premise and no universal success claim.

## 1. Checks

Use the graph convention of Q199: ordinary sum pairing on
D0=N^2 physical entries, N=2^n, cut columns move by L_g,
f=[P]_w, b=[id]_w, c=([P]-d)/2 where d is the conditional
rival array. The weighted graphs are nonnegative of l1 norm
one. Chronological distinct-wire positive NCT letters G and
internal no-op, rightmost gate first in products; length
h>=1 is a fixed polynomial in n. The graph coordinates and
price states are offline only.

* The root price still pairs to 1/2. Pullback of b along
  a path is the graph of the inverse word, weighted by the
  **original row**. In the numerical score contraction start
  with w_x c(x,z) and use an unweighted terminal equality,
  or start with c and end with b; do not do both weightings.
  Absolute prefix mass bounded by incoming mass and duality
  between l1 and maximum norm give (198.3) unchanged.
* The linear vertex calculation uses the unsymmetrized
  coefficient in (198.2). The root scalar is fixed. With
  J an upper bound on the number of interior price nodes,
  the initial Euclidean diameter from zero is at most
  sqrt(J D0). Interior gradient norm is <=2h by counting
  both incidences per layer. With Q198's step and J D0
  replacing J the regret contributions before rounding
  sum to <=1/1024. The indicated grid costs at most
  (4 J D0 mesh + J D0 mesh^2)/(2 eta') per step in
  the averaged bound. The common denominator claim uses
  inward rounding **every step**, not exact unbounded
  iteration. The root c itself can instead keep its input
  denominator; it is not a projected variable.
* In the process proof the pre-trial state is the index
  of the price test, not the next state or the emission.
  Positivity holds since |eta Delta|<=1/64. A zero row
  cannot contribute on updating; conditional on a nonzero
  row, (199.2) holds for each emission of the just chosen
  kernel. Averaging over that kernel gives (199.4). The
  expansion uses the same fixed public price history at
  all random trajectories, including those not traversed
  by any numerical sample. A merger sums each column
  separately and does not normalize the columns to a
  common conditional state law.
* At any step the deterministic denominator needed for
  the array can be multiplied by the product of the
  kernel entry denominators and a common factor for
  prices and eta. Its bit length adds over T. The
  explicit bit cap on feedback kernel descriptions is
  important. One cannot iterate arbitrary rational
  functions of the unrounded arrays for free.
* Conditional Jensen with the positive factors is valid
  separately for every event and column. The sign of
  the selector cost in (199.6) is correct. The total
  overhead from h applications of 4 eta and the B+2n
  term is at most 1/32+1/256; the initial comparison
  minus 1/64 still leaves >3/8. The root process has
  zero loss. At h=2 this rules out an all-price exit
  without an interior selector, consistent with direct
  enumeration. In the switch example a particular
  switch has probability >=1/(mT) and each unchanged
  transition >=1-1/T. The product bound is valid also
  for fewer than R switches. The horizon increases
  with B, so the example does not give free labels
  at every trial.

## 2. A more flexible transfer

Fix an all-price history and one process with law Q on
its paths, one cut j and g. Take **any** later chosen path
law R supported by Q, and let d(R||Q) be relative entropy
in bits. Define

    U(R) = E_R (1/T) sum_t u_t,
    V_g(R) = E_R (1/T) sum_t q_(t,a_t,g).

Both means use the same path law. Then entrywise

    L_g U(R) - V_g(R) <=
      mean sigma_(j+1) + 4 eta + (d(R||Q)+2n)/(eta T).           (C1)

Indeed for Y=product_t(1+eta Delta_t(l)), (199.4)
bounds E_Q Y by D0 exp(eta sum sigma). Restricting to
the support of R and taking the log bounds
E_R ln Y - d(R||Q) ln 2 from above by the same log.
Now use ln(1+y)>=y-y^2, |Delta|<=2 and ln 2<=1.
This includes the event calculation, as well as many
laws not obtained by conditioning on any single event
of comparable mass. In particular it costs the entropy
of **changing** the law, not the entropy of drawing it.
The choice of R may use all T prices. What is required
causally is the reference process Q and its price arrays,
not the competitor R.

For preserving these two means one may take R Markov
with time-dependent kernels. Copy its initial distribution
and conditional pair (next state, emission) law at each
pre-trial state. Induction reproduces all single-step
occupancies and both means. By expanding the log ratio
over the initial and conditional probabilities, the new
relative entropy is

    d(r_1||q_1) + sum_(t,a) r_t(a)
                        d(R_t(.|a)||Q_t(.|a)).                  (C2)

This is no larger than the original: averaging the old
conditional laws given the same state only decreases the
divergence by convexity of x log x. Zero occupancies use
any supported row and cost zero. Thus full hidden-memory
competitors do not enlarge the attainable **pair of
means** at a fixed information cost. This conclusion is
about one process at one cut, not about efficiently
finding a useful R on the unknown true path.

## 3. Two-sided arrays

For a uniform bound on the actual error, replace the
D0 columns by 2 D0 columns (l,+),(l,-) initialized in
the same way. Insert the signed direction

    v_a(l)=(A(a,l,+)-A(a,l,-)) / sum_(m,s) A(a,m,s)

or zero on an empty row. Its l1 norm is <=1. Keep the
same q maximizing on this direction and update the
two columns with factors 1 +/- eta Delta(l). The two
terms in the total growth combine to the pairing with
the one listed v_a, so (199.2) still suffices even in
the **positive** game. No second direction is needed.
Now with C1's last numerator increased by one,

    ||L_g U(R) - V_g(R)||_infty <=
       mean sigma_(j+1) + 4 eta
                      + (d(R||Q)+2n+1)/(eta T).                (C3)

Keep q in the original positive hull. In particular
this bound alone does not symmetrize the **terminal**
test on b. For that purpose one may use the separate
[signed plurality](signed-history.md) version, replacing
interior residual norms there by l1 and using box
prices. Absolute value in the mass coefficient, both
orientations of non-root prices, and a cap A on every
layer give A sum sigma<1/64 on each miss. The bound
2hA on gradients replaces 2h, and the separated word
has score of magnitude >=1/(64A). The proof of C3 is
unchanged. For A polynomial in n, Q110 still applies
to the signed plurality of those positive words in
O(n A^2) successful rounds, with polynomial-bit weights.
No auxiliary states are supplied to its physical
selector.
