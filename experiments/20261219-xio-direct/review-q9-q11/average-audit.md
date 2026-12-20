# Q66 audit: refreshing the received errors

20 December 2026. **Keep, conditional; no blocking issue found.**
[Checkpoint](average-checkpoint.md). [December B](../plan.md),
N=2^n, original positive NCT conventions, rightmost first.
[Q66](../average-issuer.md) supplies the two [Q53](../triple-translation.md)
rates and packed schedule **if** its initial issuer is constructed.
I take [Q65](../packet-code.md) including Section 4's line guarantees
as given. No assessment of external primitives or new premise.

## Checks

* Lines 77-95. Equal packet lengths are essential. The sign
  concentration failure is <=2 T exp(-4 n^2) for T packets.
  The stated density and 3 delta/8 selected-mean bounds follow,
  including ties. Use fresh ordinary simulations, not the live
  banks. Choose the same effective delta,rho in Q65 and Q66
  (round once before setting K, not separately inside the decoder).
* Lines 99-130. The corrected marked target at parent key t is
  G(t,v)+B+R'(u)=A(H(t)+W). Thus for W=H(s)+H(t) the two
  *uncoded* Y tables also agree, which justifies releasing exact
  exceptions and anchors. With both tuples the test regenerates
  W, the shifts, every other trial in its current mode and the
  other rows with the same public preparation tape at the changed
  call. The actual bank maker receives only B and independent
  public coins. All decoder copies reuse the one challenge.
  The cost K beta<=1/(32C) meets Q53's 1/(16C).
* Lines 134-171. The Q64 argument works as written: in the two
  ordinary pad replacements drop v on the ordinary side and u
  on the marked side, using the equal target at the switch.
  The factor two converts event gaps to sign gaps. In particular
  2 beta<=delta/(8192 C ln(64P)); with C=64 L(P+1)^2 the
  4 eta+4/N slack fits. Markov at separation delta/8 gives
  1/(64P). Nonuniformity permits a worst packet index, with
  fresh samples on the given s, not conditioning the comparison
  on a particular s.
* Lines 173-207. Only the mean over the random received packet
  must be >=2 rho. Conditional on missing the node the expected
  line mean is >=2 rho-2/q>=rho. A variable bounded above by
  one then clears rho/2 with probability >=rho/2. Normalized
  lines leave a uniform nonzero anchor parameter, so
  p_plus >= (1-q^(-t))(rho/2)(1-rho/32) >= rho/8 and
  p_minus<=rho/32 (t is the grid dimension). This uses the
  line statement, not just Q65's packet-level vote bound.
  The signed moment and nonpositive-tail calculation include
  ties. The two 1/(64P) charges plus preprocessing and K eta
  fit 1/(8P). Common locations across packets cause no loss.
* Lines 209-243. Hardwire a padded probe/decoder network. Supply
  the target node, normalized line data, location, equality and
  exception flags as public columns. Each physical base letter
  has its own reindexed control list; its row instruction is
  copied, never freshly issued. Private anchor and exception
  scans are separate disjoint-hit products with fixed padding,
  not multiplied by the number of issuer letters. Q65 depth,
  vote counting and all repeated copies cost 2^o(n). Thus with
  g=min(alpha,gamma), [packing Section 6](../binary-route/public.md)
  costs (I+J) M^(1-g) 2^o(n)=2^(h-g b+o(n)) at Q48 sizes,
  permitting any fixed scalar saving below g/2. For the optional
  unprotected price example explicitly take R' with Q48's k-bit
  seed and constant locality. Separate its gap from Q53's base
  pad gap. Array, outer and exact fallback obligations are unchanged.

## Simpler accuracy proof

**Proved replacement for lines 134-171.** Work only with the
ordinary final bit error event. First replace the K unused v
pads by uniform for K eta; v appears nowhere else in this event.
Now each B is fresh uniform. For one trial let D_s be the law
of the entire ordinary error vector reading+G(s,u), with fresh
uniform B,u and coins. The decoder sees A H(s)+D_s, meaning
addition of a draw, with true anchors from H(s).

For uniform s the pair (s,D_s) compares within beta+2 eta to
(s,D_*), where D_* is independent of s and is the marked
error reading+G(t,v)+B for independent uniform t,v,B. Program
B by G(s,u)+G(t,v) using the v pad, switch, then uniformize
the u pad. At the switch the two error *definitions* agree
on the target term. Retain s and use the marked error definition
before dropping u. This is an event-gap bound, not a sign bound.

Discarding s gives the same comparison for the marginal error.
Hence (s,D_s) can be replaced by (s,D_{s'}) for fresh independent
s' at cost 2(beta+2 eta). Telescope over trials: given s the
test generates all contexts and the true anchors, feeding the
decoder A H(s) plus the challenged error. Never replace the
parent message. This uses only uniform s, not a fixed-key result.
In the final law the errors are independent draws of the ordinary
marginal. On any selected packet their mean agreement sign is
c_b>=3 delta/8. Apply the same line and vote proof directly.
Total parent error is at most

    2 T exp(-4 n^2) + 1/(64P) + K(2 beta + 5 eta) < 1/(8P)

eventually since 2 K beta<=1/(16C). This removes the conditional
mean estimator and atypical-triple loss. It does not replace any
released bank or program in the actual comparison proof.
