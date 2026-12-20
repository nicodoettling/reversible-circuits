# Partial slices at the effective address price

20 December 2026. **Keep, constructive conditional transfer.**
[Checkpoint](partial-slices-checkpoint.md), [December B](../plan.md),
N=2^n, original positive NCT conventions, rightmost first. No new
premise. The unrestricted proposal algorithm is not supplied.

## 1. Review of Q69

**No blocking issue found** in [joint-slices](../joint-slices.md).
I checked [Q32](../fixed-subcubes.md) Sections 2-4 and the cited
P7 charts-v1.md Sections 3-6, uncommitted campaign/xio-pairing-free-20261219,
base 1172f72, as identified in Q32.

* The success variable is for the **whole tuple**. The first
  incidence variance is at most 2^(-z) mu since the conditional
  mean on a flat lies in [0,1]. Given enough successes the first
  D are iid from the success law by conditioning on the flags.
  The fewer-than-D miss event is a subset of missing in all L
  unconditional draws. With the stated constants these give
  exp(-16 n^2) and exp(-8 n^2), respectively, per nondeficient
  point. There is one cover per orientation, not a Cartesian
  product of n separate covers.
* Splitting at z' multiplies both counts and physical program
  costs by 2^(z-z'), not by another parameter count per query.
  Condition on the entire cover before drawing Q32 maps. The
  probability estimate for a bad projection needs no independence
  between repeated flats. Its mass bound divided by N^(1-eta)
  is poly(n) 2^((a'-1/2+eta/32+eta)n+O(1))=o(1).
  Take the zero constrained subspace, so the unrestricted joint
  invertibility lower bound 1/16, W and Z tests fit together.
  Both deleted mass and 4 N 2^(-z)/p fit the singleton budget.
* The fixed longer address piece contains the whole designated
  projection, also after endpoint pins. A left inverse proposes
  **at most one** surviving record per flat, after testing all
  constraints. Each occurrence gets its own flag index. Parity
  masks detect nonemptiness even when duplicates are identical;
  deterministic conditional expectation is valid for this finite
  set of nonzero flag vectors. Existence plus uniqueness on every
  bit of original x isolates the distinct records since P is a
  permutation. One can enumerate the patterns and both extensions
  in parallel, then deduplicate by first occurrence and rank,
  at depth O_K(log n) above presence. No quadratic list cost.
* P7 needs ranks among retained records of the full tag **before**
  testing the two pile bits. Endpoint insertion compares original
  slots with retained priority, including deleted records in the
  order. Q69 does both. Thus the literal Q32 costs N/sqrt(M),
  M^5 B_lab and M 2^l B_lab up to polynomial factors apply; the
  last two exponents save at least eta-5 eta/16 before rounding.
  Neither the common postprocessor nor the 2L switch comparison
  conditions a challenge on cover selection. The joint comparison
  must include the success flag (blank on rejection).

## 2. Arbitrary shapes within a slice

Here is a price-sensitive extension of [the lift](slices-audit.md).
Use [Q67](../random-slices.md)'s scalar proposal at width v with
Z=floor(v/8). Fix rationals 0<a<=1/8, 0<gamma<1 and C>0.
Let w=floor(a v). A successful restriction now only needs a set
T of **at least 2^w** addresses in the Z-cube. It can have density
2^(-(1/8-a)v+O(1)). No affine shape, common direction, intersection
pattern or rule for splitting T into flats is required.

The following sufficient interface is **proved below**.

1. The proposal on one uniform affine injection F and a supplied
   word may succeed with probability only 2^(-ceil(C v)). Compare
   (F, accepted data or blank) as in Q67, including any membership
   program, choices and all retained public data. Use bounded
   poly(2^v) work. On success supply two whole-product programs on
   the original Z variables: membership in T and the requested
   scalar answer on T, arbitrary outside. Verify by the known
   table. Their **combined price** is <=2^((1-gamma)w+o(v)).
   Equivalently a saving linear in v below log2 of the guaranteed
   valid count suffices. No 2^(Z-w) copies of these programs.
2. T may be a fixed public set, or picked after seeing F and all
   other data from a predetermined family of <=2^o(v^2) possible
   sets. This is a count in the proof, not an enumeration by the
   compiler. It may also be an arbitrary random public set drawn
   independently of F before the trial, with success averaged
   jointly; condition on this independent draw in the concentration
   estimate, **not** in comparison. More adaptive cases are below.
   The family can depend on fixed source data for the probability
   argument; any use of such data in printed choices must still
   satisfy the joint comparison.

**Conclusion.** This suffices for December B at the original width,
using the task at a slightly larger width and polynomially enlarged
source bound. In particular with w=Z-ceil(c v) up to rounding,
0<c<1/8, one needs just a fixed fractional saving relative to
2^w, however small, independent of c and C. This improves the
needed success *domain*, not a claim that a program long enough
to tabulate T can be afforded.

## 3. Transversals in the proof only

Use the lift of Sections 2-4 of [slices-audit](slices-audit.md),
changing d to floor(gamma a n/64). As there m=ceil(log2 n),
r=m+2d, v=n+r, l=floor(3n/8). A record is (x,j) of n+m bits.
On the v-bit input (x,j,t) the projection is pi=(x,j)+G(t),
where G is the bilinear field map there. The lifted source's first
bit gives the output bit of the projected index on the projected
input, defaulting to the first bit for padded indices. Use one
lift for each orientation, never extra wires in the actual output.

Fix a routing space S, a fixed subset A of the records, and let
f=1_A composed with pi. In the graph sampling description first
sample tag rank k, affine tag image E and the ambient graph W
of dimension l+k. Then F is a uniform injection to W subject
to projecting onto E. Use the Fourier estimate of that note
**stopped at W**. Except with probability 2^(-Omega(n^2)), its
mean differs from the full mean by <=2^(-d/64) and the maximum
nonconstant Fourier coefficient is <=2^(-d/64). Indeed the
initial maximum is <=2^(O(1)-d), the rank tail k<r/2 is as
there, and every normal through this stage has >=2^d choices.
The same bounds hold after the change of d since r<<Z.

The new statement, with the same type of tail, is

    | mean_(u in T) f(F(u)) - mean f | <= 2^(-d/256).             (1)

To prove it, condition on such a W, identify it with a binary
affine coordinate cube, and initially take F an unrestricted
uniform affine map into W. Conditioning on injectivity and tag
surjectivity at the end costs a bounded factor since l>Z and
Z-r grow with linear slack. Start with **any fixed** T. Put
s=floor(w/4), J=2^s. There exists a rank-s linear quotient
H on the address space such that its counts c_y on T satisfy

    sum_y (c_y-|T|/J)^2 <= |T|.

Indeed the chance a uniform rank-s quotient identifies a fixed
distinct pair is (2^(Z-s)-1)/(2^Z-1)<=1/J; expand the square.
Use any splitting u=(y,b), y=Hu. Decompose T into min c_y
complete transversals, each one point (y,b_y) for **every** y,
and leftovers of relative mass <=J/sqrt(|T|)<=2^(-w/4).
This can require exponentially many different transversals;
none need to be constructed or printed.

Write F(y,b)=L(y)+D b with L uniform affine and D independent
linear. Fix D and one transversal. Define on W times the y-cube

    h(q,y) = f(q+D b_y) - mean_W f .

Every Fourier coefficient with zero W frequency is zero. At
nonzero W frequency it is a coefficient of f restricted to W
times an average of signs, hence <=2^(-d/64) in magnitude.
This is true for entirely arbitrary offsets D b_y. The desired
centered average on the transversal is exactly the mean of h
on the graph q=L(y).

Restrict one q coordinate at a time to an independent affine
function of y. There are J possible normals at every step in
the current coordinates. At threshold u0=2^(-d/64), Parseval
and |h|<=1 give at most u0^(-2) coefficients above threshold.
The conditional chance of pairing two such frequencies is
<=u0^(-4)/J. On a noncollision the nonconstant maximum grows
by <=u0; on a collision by a factor <=2. The mean changes by
at most the preceding maximum. As s>=d eventually, the chance
of >=d/256 collisions is <=2^v (u0^(-4)/J)^ceil(d/256)
=2^(-Omega(n^2)). Otherwise the mean changes by at most
v 2^(d/256)(v+1)u0 <=2^(-d/128) eventually. This estimate
is uniform given D. Union over the <=2^Z transversals, then
over the allowed family of T; neither requires independence.
Add the leftover fraction and the change through W to obtain
(1). The bound is for each fixed A, not simultaneously over
all subsets of records.

## 4. Paying for the valid part

As in the earlier lift let p=2^(-ceil(C v)). At least p/2
of S have conditional success probability >=p/2. For each
such S, the law of pi(F(u)) for a success followed by uniform
u in its T is within TV

    e <= 2^(-d/256) + 2^(-Omega(n^2))/(p/2)

of uniform on records. Apply (1) before taking the supremum
of the **conditional expectation** differences over A. At
most 2e N 2^m record labels have probability below
1/(2 N 2^m). Each other label is hit by one retained T with
probability >=2^(w-r)/(2 N 2^m), since fixing the r tags
leaves at most one preimage in the injection.

Preallocate ceil(16 v^2/p) independent S choices per direction,
ceil(4 L0/p) trials at each, keeping only the first

    L0=ceil(16 v^2 N 2^m 2^(r-w))

successes. At a good S, shortage costs <=exp(-L0/4), each
nondeficient miss <=exp(-8v^2), by the conditional iid argument
in the earlier lift. Select the first choice with enough hits
and <=N 2^(-d/512) actual missed labels among the n valid indices.
This threshold absorbs the deficient count. Failure is negligible.

Pin the tags of each retained F in at most 2^r ways. Each
nonempty branch is contained in an affine (Z-k)-flat in one
S-coset with one fixed output coordinate. On this flat obtain
the original Z-bit parameter by affine substitution, and AND
its T test with the flat test. Use this flag and its AND with
the supplied answer as the two programs for Q67 Section 4.
They agree on all repeated records. The remaining labels cost
one literal point each. Thus the Q32 sum is

    2^o(n) [ L0 2^r 2^((1-gamma)w) + N 2^(-d/512) + 2^(n-l) ].

The first exponent is n+m+2r-gamma w+o(n). For example
eta=gamma a/65536 gives fixed slack throughout. The price
does not depend on the number, direction or complexity of the
transversals of T. The scalar proposal comparison is still
on **one uniform F**: use the same posterior S containing
dir(F) intersect X, generate all other proposals in hybrid
order, and process only the whole masked array. All trial
counts are polynomial in N at fixed C. Apply Q67 Section 5
and Q32's same-wire routing, verification, exact fallback,
finite cases, public padding and repeated-call comparison.

## 5. More general proposal pairs

* **Nonlinear embeddings.** A proposal can instead work on w
  parameters indexed by any injection phi into the Z-cube with
  an allowed image T. Test membership on Z bits and evaluate
  a left inverse only on that image (totalize it elsewhere).
  If the reader price on w bits is L, membership price B and
  maximum inverse-bit price D, the charge is
  poly(n)(B+(L+1)(D+1)), by whole-product substitution.
  Use the theorem whenever this fits Section 2. In particular
  for phi(y)=(y,g(y)) the inverse costs one per bit, so even
  a large graph test is paid **additively**, not once per
  answer letter. A nonlinear g need not be invertible. Q67's
  coded alternative can be applied on the w-bit parameter
  domain first: the known message is the table at F(phi(y)).
  Q67 Section 2 uses only w=Theta(n), not its affine origin.
  Comparison includes all retained embedding and reader data;
  success and injectivity can be checked on the actual tables.
* **Adaptive graphs.** For a fixed quotient H of the addresses
  of rank w, allow T to be any graph (y,b_y) selected from
  the entire restriction of the linear part of F to ker H,
  the source and independent coins. No bound on the number of
  graphs across those inputs is needed. Indeed use s=w and
  the single given transversal in Section 3: condition on W
  and D first under the unrestricted map experiment, then
  the graph can be completely arbitrary before drawing L.
  The same applies to unions of equally many members per
  fiber. For instance in systematic coordinates the graph
  function may use all the embedded *differences* inside
  a fiber, with an arbitrary bounded algorithm to choose a
  short graph test. It may not use the offset or the remaining
  columns in this version. Any numerical verification or
  success decision can still use all F and P afterwards.
* **Small adaptive descriptions.** The count in Section 2
  also permits fully adaptive masks with o(v^2) description
  bits from a fixed public interpreter, including e.g.
  o(v^2/log(v+2)) ordinary one-bit five-state letters.
  Alternatively a fixed public mask may be much longer up
  to the combined price. The probability proof needs only
  the count of distinct possible **sets**, not of answers.

**Limit of this proof.** A short test with arbitrary access
to F is not automatically a fixed mask. For example under
the lift, the predicate that the projected output index is
zero has polynomial-size tests by the bilinear formulas.
Its density is typically about 2^(-m), by applying the
unmasked concentration estimate to that index. It can miss
all other indices. This is a boundary check on the coverage
argument, not a negative result about other compilers. It
explains why no unrestricted adaptive-mask theorem follows
from cardinality alone. The availability of useful proposals
for all polynomial sources remains open.
