# Q210 relative traces: main proof check

21 December 2026 on 146675c with direct drafts.
[Q210](../relative-traces.md), [Q209 audit](q209-audit.md).
**Keep the decoder, exact probability identity and conditional
transfer. No blocking error found.** Proof and source review only;
no rerun. No premise or general success estimate.

* **Local update.** On adding the two changes at s and s+r,
  the two copies of s_a s_c cancel. The surviving terms are
  r_a r_c, s_a r_c, s_c r_a, u r_c and v r_a. Inductively
  the prescribed XOR string advances the actual difference
  on every surviving branch, whether or not its final table
  is correct. The two-bit coefficient rows depend only on
  the proposed strings and initial XORs. On the prefix of
  a fixed compatible b there are exactly 2^(2-rank_i)
  choices. This proves (210.2) with no assumption that
  siblings survive later. A repeated address contributes
  the zero row on its true all-zero string. With no
  information D=2m and one obtains ordinary uniform guessing.
* **Lists and rounding.** The mean of the per-t absolute
  coefficients dominates the absolute signed mean. Thus
  Q209 includes every string at threshold. For L>0 kept
  distinct strings the Gram estimate gives
  L theta^2 <= 1+L theta^2/128, so L theta^2<=128/127
  and also sum c^2<=128/127. For L=0 there is no draw.
  The floor subtracts at most theta^2/4 from c^2/2;
  the resulting mass is between c^2/4 and c^2/2 for
  kept entries. Failure gets the leftover probability.
* **Exactness.** Condition on the shared bank coins.
  For each b, compatibility on all draws has mass W_b^r
  and the conditional pair law is the product of nu_b.
  The **selected complete words**, not their compatible
  proposal events, are disjoint. This justifies summing
  (210.2) to get (210.4), including overlapping lists and
  draws with replacement. Do not retry failed steps in this
  formula. The union over three nonzero functionals for
  uniform pairs is correct but does not apply under nu_b.
* **Lower bound.** The number of nonzero null vectors at
  a step of deficit d is 2^d-1>=d. Under nu_b^r a fixed
  functional is missed with probability (1-delta)^r.
  Convexity of 2^(-x) gives (210.5) in the stated direction.
  With 0<eta<=1 and theta^2<=eta J/2 one has
  (J-theta^2)/4<=W_b<=J/2 and crossing mass at least
  (eta J-theta^2)/4. These give J/8 and eta/4 respectively
  after normalization. As stated, the lower bounds must
  hold for the actual field choice.
* **Product responses.** Multiplication of the signs uses
  linearity of the polynomial evaluation and the pairing.
  On squaring, introduce an independent second mask, not a
  duplicate of the first one. Uniform independent x,y
  then give B(1), and multiplying by l(x)l(y) gives B(l).
  Crossings have indicator (1-l(x)l(y))/2. A bank tied to
  a single read class may have positive B(1) but zero
  crossing there, so the subtraction cannot be omitted.
* **Transfer.** Trial coins, including initial bank coins,
  must be independent across repetitions of the unconditional
  estimate, as specified. The contraction uses only a fixed
  number of tracks and a polynomial-size cost accumulator.
  The polynomial-bit and bounded-draw provisos apply also
  to the pair chooser. Translating the final action by P(0)
  gives P. The padded fallback and common-coins comparison
  then work as in Q209, with negligible exhaustion exp(-n^2).

First gap: jointly sufficient true proposals. None of the
finite checks or the rank estimate for independently uniform
pairs yields those probabilities for the table-derived bank.
