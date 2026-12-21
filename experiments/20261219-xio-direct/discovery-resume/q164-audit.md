# Q164: integer products, lift conventions and literal read

21 December 2026 on 146675c with the experiment delta.
[Q164](../rank-shift.md), [tracks](../constructive-resume/tracks.md)
Sections 1 and 5, [Q159](../balanced-quotient.md) Section 3,
[Q160](../fair-tiles.md), [signed totals](q163-audit.md).
**Keep the stated partial result.** I found no blocking
arithmetic or implementation error. The small public list
condition (164.5) is still a missing construction, not a
consequence of the rank bound. Scope: forward identities
and accounting with the cited ordinary estimates used as
given. No independent review of the upper reductions.

## 1. Sizes and use of the group

With the second absorption layout the dictionary width
has log2 at most 4b/25+o(n); the limiting gap to b/6
is b/150 before floors and lower terms. Since b=Omega(n)
this suffices eventually. The two W^2/sqrt(k) ratios
have exponents at most 1-7b/800 and 1-5b/96, respectively.
In particular use the **new** negative exponent when
applying the rank convolution, not the old numerical
3b/32 saving. All that argument needs is h0 lambda=o(1)
and the stated exponential tail. The new dimensions
still have square roots powers of two.

Each list has T R2+2T n^2 columns on the left per tile,
including all switched positions, active or not. There
is no multiplication of the number of switches into
the number of secret components. The same D acts on
every packet, so on the first list

    V(w_i)+U0 = F(X_first) + D z_first,

and on the second it is F(X_second)+D z_second+U.
The second statement also holds with an arbitrary
supplied target in place of V(w_i) if that target is
used to construct U. Applying P_H gives the same
normalization without a private designated packet.
The external correction must indeed use V(w_i)+U0,
not the list that happened to be used. Group peers can
stay on their first lists: they require no designated
packet. This is a joint-group change, not T invocations
of an independent single-row comparison.

## 2. Arithmetic on the two tracks

For large n, 0<=l0-6 ell<=11. Thus q^6<=Z<2^12 q^6
and S q=Z. Odd ell gives the exact integer p and
p^2=q/2. Use centered integer representatives of the
given box samples for bounds; all products in (164.2)
before taking those bounds are congruences. In the
active blocks, matrix order matters:

    (pA+e)(-f) + pA(pB+f) = p^2 AB - e f.

This is the result of the left and right contractions
in (164.1). On a tile the left coefficient is j by W
and the right coefficient W by j, j=2 T d (d0+1).
The global coefficient has 2k_b+1 entries, not that
many per tile. The fixed binary pivot evaluated on
F(X) before any publication works because multiplying
by Delta kills every integer multiple of two mod q.
No commutation of e and f is needed. With v0=h_1-h_0
using canonical lifts, the sign in (164.3) is correct;
the integer product [e_0 | -e_1] times the vertical
stack of f_0,f_1 has inner size 2d and entries of
magnitude <=2d B0^2. The assertion is about this
specified integer product, not every lift of Y0 v0.

In the reader the two uniform-mask contributions cancel
identically, leaving

    S h_i^tr Y0^tr + rho_i Y0^tr - E2_i Rbar^tr - V_i N0.

The leading term contributes Z/2 times Y and the
residual -S e f. A row of A0 has norm <=q 2^o(ell),
and each row of Cplus/q has norm <=w'+1. Thus the
same asymptotic norm bound applies to Rhi. On dividing
the five absolute error contributions by Z one gets
at most

    d B0^2/q,  w/q^3,  q^(-1/4+o(1)),  q^(-1/2+o(1)),
    a0/q,

respectively. All tend to zero uniformly. In the
canonical Z representative the stated circular test is
just Z/4 < value < 3 Z/4; the all-tape margin is ample.

## 3. Modular and integer bookkeeping

Choose fixed public pivot ties and normalize the odd
part of each pivot by a unit. Entries in the remaining
block are all multiples of the smallest present power
of two; clearing the pivot row and column preserves
that divisibility. For U1 A0 V1 diagonal modulo q,
put the diagonal kernel generators through **V1**
in the original variable space. A unit pivot gives
the zero generator, a missing or zero pivot gives
the unrestricted coordinate. This also covers a
rectangular matrix with more columns than rows.
Choose the lifts of Cker once. For the given kernel
element x, with b in [0,q)^w', the correction has
absolute value <=2+w'(q-1)^2/q per coordinate. Hence
the claimed b' bound. Use the same integer A0 in
Rhi and in the high read, not a fresh lift chosen
after taking the modular kernel.

Conditional on (164.5), H1<q eventually and v0 has
norm <q, so x=(v0,-t) has the required bound. The
exact integer equalities are

    Y0 v0 - R t = A0 Cplus b' = q Rhi b',
    Y0 v0 = Rbar (t, q b').

In particular the added shift contributions to K0
cancel before any modulus reduction. Start **both**
branches of the middle calculation at the old H0.
After the uniform translations of P0 and Theta the
j'=1 update changes this row by S v0; the high
part S q b' vanishes mod Z. The residual translations
are e' v0^tr in rho, (e'+j' S unit_i)t^tr in the low
E2, and e' q (b')^tr in the high E2. Entrywise
translation cost divided by the box width and summed
gives the bracket of (164.6), including the **single**
S contribution in the low part. Relative to q the
three terms are <=q^(-1+o(1)), q^(-3/4+o(1)) and
q^(-5/2+o(1)). The outside factor two pays both
ordinary sides. The V gadget has a0=d0 l0 binary
columns at Z; the ell-bit tracks use dimension d0
with m W d samples per array. The four inactive
changes are two installations and two erasures.

**Conditioning details.** The updated draft makes
independence of the two tracks conditional on the active
position and supplied lists; the position is private.
In the middle calculation the bounded witness rule
and any exception event are to be fixed from the
two honest tapes, lists and public data before the
fresh comparison input and mask coins. Additional
independent coins for this rule can be drawn afresh.
Then the same default is used on both sides of the
middle proof, with one exception probability for the
difference of Boolean expectations. No conditioning
of an ordinary comparison on success is needed.
R must still be a bounded public function on all
inactive and intermediate inputs. The calculation
does not supply a witness rule for compact R.

## 4. Physical implementation

For the high vector c take u=Cplus c^tr mod (Z q).
At address m' use the canonical remainder

    r0 = A0[m',:] u mod (Z q).

Since A0 Cplus=q Rhi as integers, r0 is divisible by
q and r0/q equals Rhi[m',:] c^tr mod Z. This holds
also for negative entries of R. Use the same fixed
signed lifts of R, reduced modulo Z q for the high
product and modulo Z for the direct one. Reducing
the high data or a partial high sum modulo q or Z
alone before the division would not justify the rule.
All sums can use nonnegative residues, enough guard
bits, and then the prescribed power-of-two truncation.

* j=poly(n) T^2, so the two tile contractions and
  the two T^8 lists have O(poly(n) T^8) terms in
  each of constantly many sums. Each addressed
  factor or coefficient scan has m W alternatives.
  At exponent 23/5 this costs at most
  poly(n)(M/W) T^(184/5), not that times a further
  T^8. Since W>=T^1024 it fits. The entire vector
  position for a reading row is available as
  precomputed action constants; the address test
  for that position is common. Pad varying public
  list sizes to the stated fixed maxima.
* For D, log2(k_b^(23/5))<=23b/30. Handle the U
  term outside this long sum in **both** the direct
  and high products. Combine the resulting few
  totals before the high division. The a0 length-M
  K0 controls are its **rows** in the displayed
  a0 by M shape; K0[:,m'] is the column selected
  at an address. The updated draft has corrected
  the earlier transpose wording.
  U0 is used in the binary restoration. These batch
  terms have only poly(n) copies each.
* Distinguish the raw per-row constants from the
  much larger list after literal replication. The
  claimed raw bound follows from w'=O(poly(n)
  ((M/W) T^8+k_b+1)); the replicated option counts
  are the ones charged above. Shared K0 is not a
  per-row length-M vector. The dense Cplus and
  intermediate matrix products are generation-only.

Finally g/r=1/T, r<=J and M=2^(b+o(n)), so the
two terms in the final display fit 2^(h-v+o(n)).
The exponents therefore survive as conditional
accounting. The compact switch, not the price of
the integer sum, is still outstanding.
