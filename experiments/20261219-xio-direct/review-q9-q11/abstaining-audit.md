# Q70: audit and a cheaper final vote

20 December 2026. **Keep, conditional. No blocking issue found.**
[Q70](../abstaining-votes.md), [checkpoint](abstaining-checkpoint.md),
[December B](../plan.md), positive n-wire NCT, rightmost first.
The initial proposal remains a construction task, not a premise.

## Checks

* Sections 1-2: r theta E=2^(z-2d). For either sign support
  the initial count mean is <=2^z. The tail exponent at the
  stated u is 2^(z-4d)/64, dominating the program log count.
  Pair rounding preserves the denominator; the branch probability
  is a ratio of integer distances in that grid. Simultaneity
  permits choosing the proposal after T. Pay for bad rounding
  once per round and (1-p)^J on good T, without dividing by p.
* Section 3: capping has the stated KL sign, and lambda times
  the comparator second moment is <=r theta/8. The multiplier
  denominator 2^(2d+3) and renormalization by at most E give
  O(h+d+1) new bits per round. H lambda r theta>=8(n+1).
  The overload count and entropy contradiction follow.
* Section 4: Bernoulli parity separation is >=1/(8B);
  2 R0/(32B)^2>=8 n^2. The carry-save row count minus two
  contracts by <=2/3. The displayed depth allows both final
  ripples and comparison. Even (R0+2)^201 costs poly(n) B^402,
  so B^512 is safe; 512*5+3=2563.
* Section 5: fix history **before** the switched call, hardwire
  T and both sources, continue adaptively from the masked result.
  Never condition on which try succeeds. The uniform nonuniform
  bound costs at most 2 n 2^(n-h) H J beta. Even the full bounded
  histories and later generations fit poly(N). Summing over
  cosets costs 2^(n-h) per bit. Q32 Sections 2-4 apply at
  eta=tau/2 with h= floor(3n/8); endpoint failures, verification,
  padding, finite conventions and repeated calls are as stated.

## Improvement

**Proved:** one may take tau<a gamma/24 instead of /10000.
Keep Sections 1-3 through (70.2), including H. Fewer than E
points have signed total <=H r theta/8: otherwise the same
comparator gives KL decrease >=H lambda r theta/4>log D.
Use B the least power of two >=H theta/r. At most H 2^z/B<=E
points have activity above B. Correct both exceptional sets
directly. The remaining vote counts obey

    m_correct-m_wrong > H r theta/8 >= B r^2/16.

At one leaf choose a fair answer bit j and form one parity
as in Section 4 for that answer, inclusion probability 1/(4B).
Return j on odd, its complement on even. Using Q70's b(m),
the correctness probability at each remaining input is

    1/2 + (b(m_correct)-b(m_wrong))/2 >= 1/2 + r^2/256.

Take a complete majority-of-three tree of independent leaves,
conditional on the fixed votes. Bias x above 1/2 becomes
3x/2-2x^3. Up to x=1/8 this grows by a factor >=47/32>sqrt(2),
so 4d+16 levels suffice to reach 1/8. Up to 1/4 the factor
is >=11/8, hence three more levels suffice. Error q then
obeys q'<=3q^2; another ceil(log2(32(n+1)^2)) levels give
error <= (3/4)^(32(n+1)^2)/3. Union over all inputs suffices.

Use (A AND B) OR ((A OR B) AND C). AND and OR each use two
copies per operand plus O(1) letters by commutation and NOT.
This costs 12,12,4 copies respectively. Repeated occurrences
of a child use the same sampled child, with independence only
between siblings. The overhead is poly(n) 28^(4d) <=poly(n) 2^(20d).
Charging even H positions per leaf gives scalar length

    2^(h-gamma z+23d+o(n)) + poly(n) 2^(h-d).

Now a gamma>24 tau leaves room for eta=tau/2, and the same
rounding union bound still holds. These masks use only fresh
postprocessing coins; the proposal comparison count is unchanged.
