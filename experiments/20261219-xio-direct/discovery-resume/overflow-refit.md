# Refit the entire suffix after every rank choice

21 December 2026 on 146675c with direct drafts.
[Checkpoint](overflow-checkpoint.md), [Q206](../corrected-tests.md),
[opposite pencil](opposite-pencil.md), [two fibers](two-fiber.md).
**Unconditional algorithm, quantified alternative. Coverage open.**
No premise. The search uses just the unlabeled pairs and public
bounds. In particular it never uses an indicator of a hidden
spelling as a basis vector.

The main change from Q206 is that the object being compressed
is a response **modulo the full old zero space**, with an
explicit cost for what the next multiplication sends outside
that space. At each cut one can choose new coefficients on
the old zeros and fit every remaining letter at once, with
no finite feature restriction on that suffix. This also gives
an objective for the moving-model search that is linear in
the trial functions in the numerator, unlike a path reward.

## 1. Two outputs of the fit

Use Q206's parameters: N=2^n, h any fixed polynomial bound,
positive distinct-wire NOT/CNOT/Toffoli and internal blank,
chronological path on Omega=G^h, rightmost gate first in
printed products. Use its J=2^floor(63n/64) opposite pairs,
centered S in (206.1), tau=2^(-ceil(15n/32)), and each
possible designated output wire separately. Inner products
are counting sums on paths. Fix an arbitrary integer k>=1.
Write D for multiplication by S^k, d=tau^k. Thus D is a
self-adjoint contraction equal to the identity on the
promised paths for this wire. All bounds below are eventual.

Start with B={1}, I=I_(2k)(B) as in (206.3), P projection
on I, R=Id-P, Y=R1. Permit any further represented old
zeros in I. They must vanish at every exact path. We
need not close these extra zeros under multiplication.
Abort a wire with Y=0. Define

    T g = Rg - R D P g,
    L g = (Tg,Rg),                   y=(Y,0).                  (Z1)

For any proposed space V define

    q(V) = ||Proj_(LV) y||^2 / ||Y||^2
         = max_g <Y,Tg>^2 / (||Y||^2 (||Tg||^2+||Rg||^2)),    (Z2)

where g runs over V with Lg nonzero, or use zero for
an empty maximum. This depends on the projection of all
the old corrections, including the last k powers. It is
not the fit one would obtain simply by replacing U by I
in (206.7).

**Progress lemma.** For a maximizing g with sqrt(q)>=2d,
either (206.6) on Rg gives a literal exit, or adding the
single zero (Id-D)g decreases the energy ||Y||^2 by
at least the fraction q/16. This applies if the zero is
storable, for example if V is the joint span of a new
batch of allowed generators, enlarged by adding that batch
to B. The exit needs only temporary representability.

Indeed

    R(Id-D)g = Tg - R D Rg.                                    (Z3)

If Rg=0 the error term is zero. Otherwise test for
||D Rg||>=d||Rg||; on success conditional sums of squares
as in (206.6) give |S(w)|>=tau. On a miss the error in
(Z3) is <=d||Rg||. Thus the absolute pairing of (Z3)
with Y is >=(sqrt(q)-d)||Y|| ||Lg||, and its norm is
<=2||Lg||. Orthogonal projection gives the claimed
decrease. Adding a whole batch of generators suffices:
(1-S^k) times their span belongs to the enlarged zero
space by a geometric sum, regardless of earlier added zeros.
Only the elementary generators are stored, not the
corrected trial.

The old reserve U=I_k(B) is contained in ker L, since
D U lies in I. More generally **all** i in I such that
D i belongs to I cost zero. At the other extreme a trial
g in I with R D g nonzero has no corrected amplitude
Rg at all, yet gives the ordinary squared correlation
of Y with R D g in (Z2). This second channel is why
retaining both outputs matters. For a finite proposal
list also try the exact measured energy decrease; it
can be larger than the bound. Run Q206's original tests
on the same books too.

### A pure old-zero alternative

Let K be the kernel within I of R D. Use the extra
exit test on Y. On a miss, since R D1=R1=Y,

    R D P1 = Y - R D Y,        ||R D Y|| < d ||Y||.             (Z4)

Thus the trial g=P1 in I gives sqrt(q)>=(1-d)/(1+d)
before any size restrictions. This is a **known**
direction; the obstacle is storing its effect at the
next round. In particular the pure-zero variant

    q0(V) = ||Proj_(R D (V intersect I)) Y||^2 / ||Y||^2       (Z5)

begins near one with V unrestricted, has no d-error
in its decrease, and can be optimized in parallel with
(Z2). Search in V intersect I, not in I intersect the
list of individual candidate vectors. A vector in that
intersection can require cancellations across many
proposals. If a batch spans it, the same storage
argument applies. The useful object is the class modulo
K; a representative of enormous norm in K may be discarded
with no charge. When K=I, (Z4) instead forces an exit.

## 2. Arbitrary suffixes at polynomial cost

Here is an exact calculation of both ratios on an
exponentially large space. Fix any represented orthogonal
projector Q onto V such that Qf can be computed as a
polynomial-size matrix product for each member f of

    F = span(1, I, D I).                                       (Z6)

It suffices to do this on the listed generators of F.
In particular, at a cut choose any polynomial-dimensional
represented prefix space E, and take

    V = E tensor {all real functions of the suffix}.

Form the prefix Gram matrix on independent columns of E.
For f contract its prefix with each column and apply the
inverse Gram, leaving functions of the **entire** suffix.
Reattach the prefix columns to get Qf. The same applies
with two fixed end spaces and an unrestricted central
interval, even a very long one. No matrix indexed by
all the suffixes or all central strings is created.

**Exact reduction.** In (Z2) one can replace V by QF.
Indeed write g=g0+g1 orthogonally in V with g0 in QF,
g1 perpendicular to QF. Then g1 is perpendicular to F,
so Lg1=(g1,g1), orthogonal to y. Also Tg0 and Rg0
belong to g0+F, so Lg1 is perpendicular to Lg0.
Discard g1. The optimum is therefore computed by one
ordinary rational Gram solve on the polynomial list
L Qf, removing dependencies. Return a maximizing g by
taking the same coefficients on Qf. The analogous
calculation in (Z5) uses the null space of the Gram
of (Id-Q)i over i in I: a combination belongs to V iff
its residual norm is zero. Use R D on that null space
and project Y. Both maximizers have polynomial temporary
descriptions, even when the unrestricted suffix has
superpolynomial cardinality. Test (206.6) on any such
temporary space as well. This does not allow storing
its suffix without charging width.

Thus the correction can be optimized **after** each
change in prefix. This is not a sequential truncation
of Y or even of one chosen representative of (Z4).
For example, after a prefix is fixed, any part of an
old multiplier whose program never reaches that prefix
may disappear from the optimum, while coefficients on
the other old zeros can be completely refit.

## 3. A constructive rank search

Choose a fixed polynomial bond cap W in N and group the
letters into blocks of length at most
max(1,floor(c n/ceil(log2 |G|))) for fixed positive
integer c, as in Q206. Start E with the empty prefix,
and try both orders, all block offsets, and polynomial
lists of other public choices. Only chronological cuts
or their reversals are needed. At a new block extend
E by its full block alphabet, **without** changing V.
We describe choices of a subspace of dimension <=W:

1. For the current optimizer g in (Z2), and separately
   for that of (Z5), take up to W physical columns by
   Q206 (206.9) on the extended prefix versus the whole
   suffix. Try also the minimum physical norm optimizer
   with the same Lg, obtained by subtracting the projection
   on V intersect K. This intersection is computed as
   in (Z5). Refit using (Z6) for the actual new E. Keep
   the best measured child; run separate sweeps optimizing
   q and q0.
2. One can instead start with the whole extended basis
   and try deleting each single direction, refitting both
   the zero coefficients and **every remaining suffix**
   to evaluate a deletion. Take a least costly deletion
   and repeat to W. This uses polynomially many solves.
   One may add changes of basis between deletions,
   for instance a column basis of the fresh optimizer
   completed by the old coordinate vectors. For an
   implementation with no rebasing inside this loop just
   delete original coordinate directions. These are
   choices of spans; the Gram metric need not be diagonal.
3. Use a central free interval and shrink from either
   end according to the same test. The opposite end
   stays in its retained span. Reshape the temporary
   optimizer at the cut including the established
   opposite end space on the remaining side. Its actual
   physical norm is used for column selection. One may
   stop at a single block and propose all products of
   the two retained coordinates with one block symbol
   indicator. There are polynomially many, and their
   ordinary letter widths are at most W times the
   block alphabet size.

For finite precision the coordinate-deletion version
uses only dyadic or indicator core entries. For column
selection use Q206's bounded pivot rows in the extended
coordinate system, identity on pivot rows, rounding
other entries at its stated precision. Use the **actual**
rounded subspace for the new evaluation by (Z6). An
internal exact choice is recomputed from the stored
generators and current dyadic core list, not the last
optimizer. No stability of a rounded determinant or
preservation of the dimension of V intersect I is
assumed. It is useful to keep the separate exact
coordinate-deletion version for this reason. At the
last block store the entire elementary list, not any
rational projection coefficients from this step.

### What losses the procedure measures

On any nested sweep let a_j be the squared norm
of the projection of y on LV_j divided by ||Y||^2.
For a pure-zero sweep use (Z5) instead. These sequences
are nonincreasing by nesting. For the former a_0>=1/2
since g=Y gives LY=(Y,Y); for the latter use (Z4).
If a previous value is positive, measure retention
p_j=a_j/a_(j-1), putting product zero after a zero.
This is the product of **new least-squares responses**,
not of physical squared norms. If there is no progress
or exit at the final batch then

    product_j p_j < 4 d^2 / a_0 <= 8 d^2                       (Z7)

eventually. Every family is tried with its own refits
on the **same current I**. The first inequality uses
the common progress threshold 4d^2 on q or q0.

For an additional estimate, take g with Lg exactly the
current projection. For any proposed smaller V' and
any h' in V', by nesting and orthogonality the drop
times ||Y||^2 is exactly

    min_(f in V') ||L(g-f)||^2 <= ||L(g-h')||^2
          <= 3 ||g-h'||^2.                                    (Z8)

Here ||Rg-RDPg||<=sqrt(2)||g||. In particular one
can transfer the column projection estimate to this
fit on a chosen lift, **without** paying for any part
of the lift that can be changed by V intersect K.
The first minimum can be much smaller than the raw
tail charge. The uncharged equality in (Z8) is for q,
not for the pure-zero search with its extra membership
condition.

## 4. Move the outside tensors too

Apply the window method of opposite-pencil Section 3
to scalar g instead of vector tables u, with objective
(Z2) or (Z5) in place of (O2). Every fixed outside
chain gives a linear trial family on the window, so
the Gram and null-space procedures above apply directly.
One can test all new chains, all elementary replacements
at all windows, and all their scattered restrictions
**jointly**. For the joint exit or progress test store
the elementary generators if needed, not their sum.
Even the internal ranks in a full block table now cost
at most a fixed alphabet multiplier on the outside
width when the elementary table entries are stored.
Intermediate numerical chain refits can use a separate
width cap and measure the objective again after rounding;
accept such a change only on measured progress, with
a polynomial trial cap. No assertion that a nearly
singular quotient is stable under coefficient rounding
is needed.

For a fixed book use polynomially many such sweeps
and joint probes. Upon a passing batch restart the
search with the enlarged book. Every progress step
lowers energy by at least the fraction d^2/4. The
same bound ceil(8(h ceil(log2 |G|)+1)/d^2) as Q206
on the number of additions is enough since energy
at a witness is at least one. All deposited chains
have fixed width and bit caps; powers and corrections
are temporary. Recompute the rational projections
from the list each time. Since all the displayed
products and moments have fixed order for fixed k,
tensor contraction, exact elimination and prefix
conditioning cost bounded poly(N) at any fixed h
polynomial and all stated caps. A successful response
is a real path from the Q206 ratio test; never print
the fitted matrix product. The two-fiber concentration
and checked transfer in Q206 Section 1 apply unchanged.

## 5. Boundaries

If the whole word fits one block, the exact unrestricted
maximizer can be used, giving progress or an exit on
every nonempty witness choice. If I=0, (Z2) is half
the ordinary squared projection fraction. If I is
invariant under D and contains 1-S^k, (Z4) forces
the exit on Y. Conversely a vector in K is useless
even with arbitrarily large physical norm. One cannot
replace K by all of I, since (Z4) gives an almost
perfect response **in I** on a miss.

**First gap.** For some fixed caps and k, prove an
exit or cumulative retention above (Z7) at the needed
rounds, or find a way to use the temporary suffix
before the losses occur. The unrestricted optimizer
exists and is accessible at every cut; its compact
continuation is not assured. In particular a good
temporary fit is not a new bounded-width generator,
and k cannot be increased after fixing the residual.
