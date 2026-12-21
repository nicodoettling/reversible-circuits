# Q237 independent forward audit and a smaller short-call count

21 December 2026 on 146675c with direct drafts.
[Q237](../one-block-law.md) Sections 1-5, [Q234](../linear-deletion.md),
[Q228](../selector-keys.md). **Keep at author scope. No blocking
error found.** This is a conditional transfer, not the two
required issuers. Proof review only. Use the Q237 B contract
with all its quantifiers; no change to the goal.

## 1. Availability and common tapes

The identity in (237.3) uses (A+U)B+U(1+B)=AB+U1.
The map on (A,U) is invertible before imposing any conditions
on the masks. In particular every new left column remains
fair and independent even given B and all the switches.
Use **the same U** for that slot and tile over every y.
The actual missing-side issuer draws U itself; it knows the
requested modified table, not a factorization. U1 requires
one bit per (t,x) per slot, not one full table. All-zero B
still selects R second-half lanes, including when R=1.

At the change of a missing masked lane in Delete, draw the
original A,U, right tape and flags first and form the actual
left column of A'. It is a known translation in the Q234
proof. After all missing fills have been changed, condition
on the mask coefficients and noises. The full A' translates
to fair masked columns independently of the base; the hidden
invertible change of basis therefore gives fair P independent
of the full frame. Passing to iid H costs <2^(-k) on each
tile, since p-2lR=k. The capped basis cost in Q237 suffices.

The reverse order of generating the proof context after this
change is essential. On a tile generate A'=P H+e, then take
U=A'_(second) and A=A'_(first)+A'_(second). Use those very
arrays for the correction and outside aliases. This is a
joint-law argument, **not** a fresh independent correction
after fixing P,H,e. In particular if a selected lane for a
short call is in the second half, its supplied noise column
also contributes to U. Nothing in the outer computation needs
the basis-change coins once the original aliases are supplied.

## 2. One challenged block

For long, c=z+I s is fair and independent of s and f. Drawing
s then setting z=c+I s and regenerating all other quantities
gives the joint law. For short at b=(t,y), put x=H B'[:,y]
per slot. Given any right tape there are 2^(p(2R-1)) matrices
H with that value of x, because the selector is nonzero.
The rule fixing one selected column is uniform on those
matrices. Thus one may draw the right tape independently of
the supplied x. The R selected e columns are independent of
it and each other; routing the first R given columns in pair
order and using the last one as f_b is exact. This assigns
the full joint tape, not just its parity.

Use the same H,e on all other y of t, one s per slot on all
tiles, the supplied P_t across that tile, and the same G_b
inside D in long and short. Other D entries have independent
fair completions. A repeated selector can force two x's to be
identical; the one-block proof never samples them independently.
The earlier calls in the telescope have the designated record
zero, later calls have it present. Their requested answers
stay unchanged. The proof test gets all true tapes so can
regenerate the surrounding calls with fresh independent coins
and all the specified aliases. No conditional comparison at a
fixed dictionary or simultaneous comparison on iid blocks is
needed. This also handles correlations with the other groups
by their generation given D.

Only **after** zeroing all designated records do s_i and f_i
occur externally solely in L_i. The Q237 Section 4 switch
can use one response everywhere, since A,U and the original
answer can be generated without either variable. Translating
one fair table by D z_i leaves a fair Z0, with Z1=Y'+Z0.
Restore the original framing and fill convention on Delete
only after this step. The counts in (237.6) are correct:
one long, mW short, one M-row ordinary charge, 2mR W-row
ordinary charges and two input-law losses d0. Only one d0
is needed for honest utility. The union bound on short errors
can indeed be replaced by Markov: (mW)W/(8192 C T) divided
by M/(4T) equals 1/(2048 C). The combined error budget leaves
at least M/(2T) spare before Q228 correction. Fallback on
the actual packet is available only in Real at the designation.

## 3. Literal counts

Use the same fixed short schedule on every b. A per-block
coefficient is selected by (t,y), P by (t,x), and a prescribed
G bit by one column of the shared D. Thus mW=M/W alternatives
suffice per first-kind operation; (W/T)(M/W)=M/T. At a fixed
group-address operation the short array is concatenated in
address order **before** rendering, so there is no mW factor
in the group bill. A block-dependent choice of a new column
would not be covered. U1, clear reads, branches and corrections
fit the same caps. Long cubic width is O(2^(3b/4)); short
degree 64 uses at most T^(13*64) one-axis terms eventually.
The grouping of the bucket controls outside the parities
matters; [the collision-space calculation](collision-space.md)
also works for this syntax with nu=(1+R)delta on short and
nu=delta on long. Its missing comparison would have to meet
the corresponding **one-block** budget. Small support alone
does not give it.

## 4. Fewer comparisons by rectangular tiles

**Conditional variant with proved counts**, not an improvement
of a product bound for a fixed input law. The factor mW counts
actual invocations. It can be reduced if one changes the
one-block sizes upstream. Here are parameters retaining the
full cubic long layout and degree 64 short lift. Keep b,T,M,
R, the frame lengths, l and the local k,p,delta of Q237. In
the second option of [last-cycle absorption Section 3](
../constructive-resume/absorbed-bottom.md) set

    k_up=2^(2 floor(b/13)),     k_b=2^(2 floor(4b/25)),
    X=2^floor(b/16),           Y=2^floor(b/72).

Use X by Y tiles in place of W by W everywhere in this option,
including the frame, upper edges and [Q160](../fair-tiles.md).
Here Y denotes a side length, not an answer. These powers divide
the address grids eventually. Check the dependencies:

* XY/sqrt(k_up) <= 2^(-b/1872+O(1)), since
  1/13-1/16-1/72=1/1872. Thus the original upper cap bound
  uses XY in place of W^2 and is still negligible. The
  dictionary to be absorbed has size at most
  2^((4/13)b+o(n)) < k_b. The bottom cap/convolution has
  XY/sqrt(k_b) exponentially small as well. All these are
  changes only to dimensions of the same upstream inputs.
* In [bilinear bottom](../constructive-resume/bilinear-bottom.md)
  (3) the two one-hot vectors have lengths X,Y, respectively.
  The rank counts and bilinear interpolation use only their
  indicated coordinates. Each tile product record now costs
  M/X+M/Y axes instead of 2M/W. The Q160 action is by
  independent invertibles of orders X and Y. Rank orbits are
  still transitive by row and column elimination. In the
  intersection and rank failure bounds use min(X,Y) in the
  denominator exponents; both sides exceed 4n^2 eventually.
  The rank tail uses weight on XY positions, so the same
  convolution proof and negligible total loss apply.
* Q237 uses X rows for the new masks, corrections and short
  calls, with Y columns per tile. The number of tiles is now
  m'=M/(XY), and the number of short comparisons is

      B'=m' Y=M/X=X^(15+o(1)),

  in place of W^(63+o(1)). The charge is (237.6) with m',X
  for m,W, using (237.2) with H=X and B'. This saves a factor
  2^(3b/64+O(1)) in the number of changes as a function of b.
* One must **split** the first-kind budget. Allow poly(n) X/T
  uses of block coefficients, but only poly(n) Y/T uses of
  panel P entries. They cost M/X and M/Y respectively. The
  simpler common cap poly(n) Y/T suffices for both. Prescribed
  G columns cost one each. Since 13*64/65536 < 1/72-1/65536
  even the smaller cap permits degree 64. The new long cubic
  price is 2^(24b/25+O(1)), below M/T. Group controls still
  stack once and the scalar exponent is unchanged.

For a variant keeping the original **square** schedule and all
ordinary dimensions other than the tile heights/row counts,
take X=Y=2^floor(b/41) and the original k_up,k_b. Now
2/41<1/20 and the short count is X^(40+o(1)); there is no
split cap. Neither alternative gives a constant short loss.
For the identical original parameters the one-block proof
still pays mW gaps. An available stronger *coupling* with
joint control of failures, or a many-block hypothesis as in
Q236, is different from the standalone Boolean guarantee.
No independent recertification of the outer signed recursion
or assessment of any premise is intended.
