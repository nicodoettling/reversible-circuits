# Q148 audit: filtering and the hidden label reset

21 December 2026 at 146675c with the experiment delta.
[Q148](../witness-envelope.md), Sections 1-5, SHA-256
6541a5f17708d5a018f4898308f2af11f703bb62ff7eff888e737946cd6a3fc3.
**Keep the stopping alternative. No blocking error found.**
Single-reader proof check; no certification of universal success.

Use the [December B](../plan.md) target for every fixed polynomial
size bound s on positive distinct-wire n-bit NOT/CNOT/Toffoli words,
rightmost gate first, N=2^n, a letters including blank,
T=max(1,s(n)) integer, b=T ceil(log2 a), 0<eta<=1/16 rational,
W=2^floor((1/2-eta)n)>=8, D>=2 polynomial in N, R=D(1+N^2).
The result concerns one exact compiler, not uniform words.

## Filter and issue

1. In the possibly singular positive semidefinite inner product
   of mu, the retained expression Z=1-sum c_xy r_xy has value
   one on every true description, including those omitted by
   any choice of basis on the support. Orthogonality to each
   r_xy and to 1-Z gives both (148.1) identities. Thus m is
   the signed mass, not its square root. At m=M/W^2 equality
   the first branch has absolute price <=W. A zero value of
   m is excluded by the witness floor below.
2. Padding the site label alphabets by zeros means each path
   has the same counting factor in the final uniform extension.
   The zero paths contribute zero to all four displayed
   nonconstant moments. It is necessary to preserve whole
   tensor prefix vectors before extension, including the
   common letter and label for the two copies of A. A
   dependence on these columns preserves every further
   linear extension. After division by the preserved signed
   mean the actual supported words sum to P, and the second
   moments pay for the absolute price. Integer dependences
   from minors of actual path coordinates give additive
   polynomial bit charges to the common denominator.
3. Use [Q142](../frequency-transport.md) with absolute weights
   normalized to probabilities and their signs. The signed
   signal is exactly P divided by that absolute total.
   T<=N^(eta/4) eventually. The stated length, public maximum
   with s(n)+6, verification, positive padding and startup
   exceptions are the Q142 ones. With public ties this gives
   zero full-output gap on passing tables, also given both
   sources, unequal lengths and repeated calls. No comparison
   claim on failed tables.

## One cut and stabilization

4. On a real scalar pair (G,C), domination of (G+C)^2 by
   u^2 G^2+v^2 C^2 holds because the difference has positive
   diagonal and determinant (u^2-1)(v^2-1)-1>=0. Orthogonality
   of L gives sum_j ||V_j||^2<=e and sum_j ||U_j||^2<4t
   when t>0. This verifies (148.2)-(148.3); use exact
   compression at rank <=D. The dyadic normalization is
   possible even at a power-of-four boundary.
5. At X=B F each chosen column and projected residual column
   is in col(B); its coefficient row obtained by projection is
   in row(F). Thus the left and right changes can indeed be
   absorbed at the adjacent sites only. On mixed new labels
   the two supported state sets are disjoint. On a nonzero
   pair the common extra state gives v U_j V_l, not a sum
   over an unremembered index. Old labels stay common when
   squaring. Summing over the new labels then the old labels
   proves pointwise monotonicity on the visible descriptions.
6. Rebase by actual prefix states **before** local label
   factorization. The determinant exchange argument of
   [description projection](description-projection.md) Section
   4.3 applies to extended letters; a nonzero amplitude has
   nonempty reachable spans. For matrices A_j of one visible
   letter the flattened Gram entry with indices (p,q),(p',q')
   is sum_j A_j(p,q) A_j(p',q'). This is exactly the local
   doubled transfer after reindexing. Its preservation at
   every site therefore preserves mu(d) for *each* d, not
   merely total mass or the moment on a training sample.
   No later operation assumes the same hidden paths survive.
   Flattening requires at most R^2 components, and positive
   Schur complementation (skip zero rows) uses independent
   square roots of rationals only. Round before doing any
   subsequent products with these radicals.
7. Rebasing bounds each old entry by 2^(b+2) when stabilization
   is called. Each new component is bounded by the square
   root of a sum of <=H such squares, hence by the stated
   C=H 2^(b+2). The bound H=R^2(R+1)^2 suffices since the
   alphabet is reset after every operation. Per extended
   word, telescoping costs T R^(T-1)(C+1)^(T-1) 2^(-F).
   Multiply by twice R^(T-1)(C+1)^T for the square, then
   by (a R^2)^T. The stated choice of F dominates, with
   polynomial log sizes. This includes any zero padding.
   Gram bases, projections and dyadic scalings within a
   step may use exact minors on the original input factors;
   iterating an unreduced bound across cuts is unnecessary.

## Budget and certificate

8. Each true d starts at one, is unchanged by the filter,
   never decreases at the exact resets and loses at most
   zeta per stabilization. Thus its lower bound is
   1-1/(64 W^2)>1/2. For the upper budget, errors occurring
   at step j are multiplied by the **actual subsequent**
   mass ratios on that run. Each ratio is >=1, so every
   such subproduct is at most the allowed full product.
   This is a deterministic recurrence, not a product of
   marginal success probabilities. It gives (148.4) and
   hence halving. Even b+1 halvings would leave <=1/2.
   T=1 has an empty product and at most one stabilization.
   Read the 2^(b+2) intermediate bound as applying to inputs
   of stabilization, **not** to the prospective envelope
   which triggers an abort. That envelope is never stabilized;
   (148.3) bounds its additional factor by O(TR), still
   polynomial in bit length.
9. At a positive residual, conditional selection on the
   extended suffix maintains the ratio in (D8); all-zero
   branches have zero denominator and numerator. For k>=1
   the decrease e/(4k) iterates to a factor <=exp(-(D-1)/(4k))
   <=theta. The original approximation projects at no greater
   cost. With t<=R, v^2<=64T the tail term is <=1/(8T);
   u^2-1=1/(8T)+1/(256T^2). Their sum is <1/(2T).
   Thus an abort implies at least one expensive recorded
   operation, not necessarily the final one. Its rank
   statement is about that current extended amplitude.
   At k=0 no nontrivial tail guarantee follows.

The missing bound remains the cost of the sequence on promised
inputs. Nothing in this check infers it from the existence of
a true spelling or the small description of one such spelling.

**Appended check.** At SHA-256
ce2207bfe3d9a65ad6f8648816aeba6a9b8760c660633f10d52db0eef4ca1767
the new Section 6's standard library Python 3.14.4 command
`python3 -B experiments/20261219-xio-direct/check_witness_envelope.py`
reproduced [the counts](../witness-envelope-results.json)
byte for byte. 3,294 entries passed with 1,632 losses for
head alone, plus 2,916 rounded-label and 1,000 budget checks.
