# A fair-seed version of Q159 with two or ten extra products

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q159](../balanced-quotient.md) Section 4, [audit](balanced-audit.md),
[absorption](absorbed-bottom.md). **Proved input simplification,
not an issuer.** Independent of [Q160](../fair-tiles.md).
Q160 is cleaner if the desired factors must themselves be dense
uniform arrays. This alternative keeps the original honest edges,
and puts only a constant number of extra products in the balanced
task. It changes no ordinary comparison. It is an approximation
at the *constant-gap* bottom only.

At Q159's absorbed parameters let B=W^2, m=M/B, t=2T,
q=(1-(1-2 delta)^t)/2, lambda=B t delta. Use either

    k_b=2^(2 floor(b/8)),   d=10, or
    k_b=2^(2 floor(3b/8)),  d=2,

with delta=k_b^(-1/2), W=2^floor(b/64), T=2^floor(b/65536),
M=2^(b+o(n)). The second uses the same smaller frame dictionary
as the first, padded with more zeros in (D1). Both satisfy
k_b=o(M/T), (M/W) T R=o(M/T) for the R of the audit. Take
large n, so 2 delta<=1/2. Keep the two independent uniform
width-T R factors per tile. Replace the aggregate private error
in X by the following d additional outer products **per tile**.

Draw independently for each side of the product a 4n-bit uniform
integer a and d uniform W-indices x_i. Use one fixed decreasing
list of integer thresholds H_i for both sides. Write the right
draws as a',x'_i. The contribution at (x,y) is

    XOR_{i=1}^d [a < H_i] [x=x_i] [a' < H_i] [y=x'_i].         (P1)

All primitive input bits are iid fair, independent across tiles,
lists and left/right sides. The derived vectors need not be
uniform; the activations on one side are nested. The distribution
for the two inputs in the literal task is a product distribution
on these bits, and both complete bit lists are included in the
comparison. There is no unknown gate distribution in the task.

## Thresholds and distance

For the proof put rho=-(B/2) log(1-2q) and
p0=(1-2 delta)^(BT)=exp(-rho). Draw a Poisson count with mean
rho and that many independent uniform positions in a tile,
toggling each one. The final bits are independent Bernoulli(q).
Indeed the joint probability of cell counts n_j with sum l is

    exp(-rho) rho^l/l! * l! / (B^l product_j n_j!)
      = product_j exp(-rho/B) (rho/B)^n_j / n_j!.

The odd probability of each count is (1-exp(-2rho/B))/2=q.
Only this identity, not an actual Poisson sampler, is needed.
Replace every count >d by zero at cost <=rho^(d+1)/(d+1)!,
using the expected number of (d+1)-subsets. Thus the desired
tail for the retained count at i=1,...,d is
s_i=p0 sum_{j=i}^d rho^j/j!.

Use rational rho_* = BT sum_{j=1}^{8n} (2 delta)^j/j, and

    H_i = floor(2^(4n) sqrt(p0 sum_{j=i}^d rho_*^j/j!)).

No real arithmetic is necessary; compare squared integers.
The rational p0 is dyadic with polynomial-in-N bit length.
Both lists are decreasing. Since 0<=rho-rho_*<=BT 2^(-8n)
and p0 exp(rho)=1, each tail changes by at most BT 2^(-8n)
before rounding, by the derivative bound. Rounding the square
root and squaring costs at most 2^(1-4n). In (P1) the chance
that the count reaches i is precisely (H_i/2^(4n))^2. The
positions are iid conditional on that count. TV distance of
count laws is bounded by the sum of absolute tail differences
by differencing the mass functions. Consequently for **both**
independent inputs together the TV cost on aggregate error
fields is at most

    tau = 2m [ (2 lambda)^(d+1)/(d+1)!
               + d (BT 2^(-8n)+2^(1-4n)) ],                  (P2)

since rho<=2 lambda. For d=10 the exponent in log2(m lambda^11)
is at most (-1/16+11/65536)b+o(n); for d=2 the exponent in
log2(m lambda^3) is at most (-1/16+3/65536)b+o(n). Thus tau=o(1).
This bound is not claimed negligible in N. It is **not** to be
multiplied by the final signed list length. It is paid in the
initial averaged comparison before squaring.

## Using the new literal task on the actual inputs

The bridge needs more than closeness of two answer distributions.
Here is a bounded sampler for a private *representation* of an
explicit supplied aggregate coin vector, not of any response.
Given the two lists of original packet tapes in the proof, or
one available list in the actual algorithm, take the indicated
XOR of its t supplied error tapes. Conditional on that coin
vector in a tile, draw the additional fair fields of (P1) with
their exact conditional law up to rounding:

* Partition the a and a' ranges by the d thresholds. Enumerate
  pairs of intervals and all B^d position tuples. There are at
  most (d+1)^2 B^d choices, polynomial in N for constant d.
* For each tuple producing the **given private coin vector** by
  (P1), put weight the product of the interval lengths. Sample
  proportional to those integer weights and uniformly within
  both intervals. Equivalently index all compatible bit strings
  by consecutive integer ranges and use one rounded uniform
  index. For no compatible strings return a fixed dummy.
  No table F, U, edge response or product-factor recovery
  enters this sampling.
* The total number of bit strings is 2^(8n) B^d. A uniform
  integer with 8n+d log2(B)+n^2 bits scaled to the required
  range and rounded down costs <=2^(-n^2) TV per draw.

This is conditional generation of auxiliary coins at the
**forward** aggregation step, from private coins already present.
It is never run at the unavailable packet. In particular with
the side-B list all t tapes are supplied on that side. The
procedure is fixed even for capped packets outside the supported
set. The proof may generate both sides' fields and discard one.

To formalize, couple the original pair of explicit aggregate
coin vectors to the pair from (P1) with failure <=tau. On agreement
use the same conditional representation on both. All other
original data are completed by Q159 Section 3 on the explicit
vectors, and on the new side these vectors are deterministic
functions of its supplied fair fields. Thus the coupling covers
**both original private lists**, z, D, U, all restoration,
other programs and any deterministic disabled fields. It is not
a change of a marginal with inconsistent side information.
Equivalently extend both aggregate laws by the same conditional
kernel; the dummy covers missing support. Rounding adds at most
2m 2^(-n^2) plus Q159's own allowances. A proposed issuer on
(P1) with Q159's bounds therefore costs at most its literal gap
plus twice the distance for the two branches; the read overflow
costs at most its bound plus one distance. The remaining slack
to 1/(16C) absorbs these o(1) terms and the ordinary cap costs.

Direct scans for (P1) cost poly(n) d M/W^2 global choices,
including the repeated coordinates, even paying for the threshold
bits. They fit the same menu. The actual clear branch uses the
original honest packet. No cap at d is imposed on an ordinary
upper or bottom edge. The difference between **two** original
endpoints is still handled only by [the ordinary transfer](
absorbed-bottom.md), not by (P2).

**Limit.** This reduces the necessary balanced algorithm to
independent fair left and right seeds and T R+d products in
each tile, d with simple one-point supports. It gives no
comparison for emitting the seeds or any other proposed program.
The first open task is still the literal issuer of the audit.
