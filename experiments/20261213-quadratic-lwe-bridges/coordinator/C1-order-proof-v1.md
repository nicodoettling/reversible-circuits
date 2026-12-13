# Arbitrary output order and information from the past

**Proved** by author for [the frozen statement](C1-order-statement-v1.md), SHA-256 e0bb983624892d9400519f0f59867710b8858d488d2980a6968205dc6f3239f9. The lower bound is unconditional. The primary C1-small program uses the more restrictive chronological model and its word comparison remains conditional on DLWE-S.

## O2a. A bound for fixed subsets

Use [Core G,L](C1-core-v1.md). Index the word by its **final** positions. For a fixed subset I of size t and a word W define \(x_I(W)\in R^{A_*}\) to be the sum of its signed A translations on I. It is defined on nonreturns too. Put \(h=\min(t,L-t)\ge p\) and \(A_*=ak\). Use a comparison law V selecting the schedule uniformly under F, then its actual uniform return fiber even on a schedule missing Y. Each such fiber is nonempty by the all-zero assignment. V is a mathematical comparison requiring no efficient sampling. Its TV from U is at most \(\zeta_r\) by Core L. We will apply this error **once** to one union of events.

Conditional on any schedule under V, write D for the number of A classes missing from I or its complement. For each of the other classes the signed sum on I is uniform despite global closure. Choose one pivot on the complement, take all other coefficients of that class uniform, and use one inside I as a free residue with unit coefficient. The sets of A variables are independent across classes and independent of the other data given this schedule. Every missing-side sum is zero by closure, even when both sides are empty of that class. Thus the conditional maximum atom is \(q^{D-A_*}\).

For a specified j of the \(A_*\) classes to be missing on some side, take a union over the \(2^j\) assignments of a forbidden side per class. For one assignment with i classes forbidden inside I, the independent uniform free positions in I and its complement number at least h−p each, and each class forbids two distinct tags. The chance is at most
\[
  (1-2i/p)^{h-p}(1-2(j-i)/p)^{h-p}
  \le \exp(-2j(h-p)/p).
\]
Using more or fewer forbidden last-row tags cannot invalidate this upper bound based only on free positions. Expanding \(q^D\) in subsets as in Core L now gives, uniformly in I and x,
\[
  \Pr_V[x_I=x]\le q^{-A_*}\eta_h,\qquad
  \eta_h=(1+2(q-1)e^{-2(h-p)/p})^{A_*}.
\]
This need not be informative for short sides. It does not assert an atom bound on the distribution *conditional* on the algorithm having written I.

## O2b. Counting the guesses

Model the cut at exactly t irrevocable writes with distinct positions and complete literal values. The actual history determines the set I written so far and the signed sum x on I. This pair can be unknown to the machine. Let S include every readable retained bit and the state required to resume, with the injective encoding of C1R. The random input after the cut has its original iid law conditional on any history by the disjoint stopping-cylinder argument of [R5](C1R-proof-v1.md). Any additional randomness internal to a past-record service can be included on the past side or sampled separately. No independent common tape between the sides is available. The only other possible channel out of the past is charged incoming bits, with lengths and signaling unambiguously encoded as in the statement. In particular a service that can freely decline to answer or delay on some histories sends information and is excluded unless these signals are charged.

Fix a state v and a realization u of the independent future tape. Ignoring computational expense, simulate the future algorithm from v with tape u against each of the \(2^b\) binary answer strings of length b, stopping any simulation that would need more bits. Shorter replies can be padded with arbitrary unused bits. The receiver's own decisions, including questions, output slots, and whether to request another answer bit, are determined by v, u and the bits received so far. Fake replies need not be globally consistent with any past. Retain only simulations completing the L−t remaining distinct slots with legal labels. A fixed polynomial time bound for the actual machine may be used on impossible simulations. Each retained simulation supplies **one** guess for the past pair, namely the complement of the written suffix slot set and the negative of its signed A sum. A return on a real run using at most b bits requires its actual past pair to lie in this list. The argument charges all feedback about the device, including which slots could be written. The model requires one write per slot, not a series of overwrites with hidden previous values.

By independence given S=v, the chance that the past pair is in this random list is bounded by the largest conditional mass of a **fixed** list of at most \(2^b\) pairs. Such a list exists by finiteness, and no efficient selection is required. Choose one per positive state of encoded length at most s. Their union has size at most \((2^{s+1}-1)2^b\). Let E be the **word** event that for at least one pair \((I',x')\) in that union the word has \(x_{I'}=x'\). Forget which slots the program actually wrote first. If P is its word law then
\[
\begin{aligned}
 \Pr[|S|\le s,\ \text{received}\le b]
 &\le \Pr[\text{nonreturn}]
   +\Pr[|S|\le s,\ \text{received}\le b,\ \text{return}]\\
 &\le \delta+P(E)
 \le 2\delta+U(E)\\
 &\le 2\delta+\zeta_r+(2^{s+1}-1)2^b q^{-A_*}\eta_h.
\end{aligned}
\]
The second line is a probability inequality after maximizing separately per state. It makes no claim that every successful path belongs to E. There is no union bound over all possible adaptive orders or a TV comparison of traces. For samplers returning surely, the first δ is zero.

## O2c. Consequences and limits

In a fixed positive quadratic band, take \(h\ge p(1+f^2)\). Then \(\eta_h\le \exp(2(q-1)ak e^{-2 f^2})=1+\mathrm{negl}(k)\). Sum the bound over pairs \(s+b=akw-f^2\) of nonnegative integers and over these polynomially many cuts. Since \(2^{-f^2}\) and \(\zeta_r\) are negligible, every competitor at negligible word TV has
\[
  |S|+\text{bits received from past}>akw-f^2=\Theta(n)
\]
simultaneously with overwhelming probability. Here the right side is a lower threshold. State includes preprocessing retained by the machine, counters, addresses kept locally, control, and any accessible coins. One can also charge all stored bits and both directions of communication. The comparison deliberately allows a stronger adversary with free past archives and free outgoing queries to prove a lower bound just on the specified sum. No stand-alone storage lower bound is inferred if replies are free. The cut may be used separately at each t, with all retained state charged and actual information crossing that cut measured by that run. No sum of costs across different cuts is claimed. Without the extra service this gives an ordinary workspace result for adaptive random-access **writes** at each deep cut. At chronological cuts [V2](../w1/proof-cut-01.md) gives a stronger bit threshold by using the whole group.

[C1-small](C1-small-proof-v1.md) writes consecutively, sends no query, and retains only its stated state including seed. The address counter is already charged. Thus even the enlarged competitor class cannot eliminate the asymptotic gap for this sum. The observable word law and proof of security are unchanged. If a fixed efficient statistical machine and service receive a pseudorandom forward tape instead, a monitor of the joint efficiently observable cost still transfers under the same conditions as R5. The proof for fresh coins cannot simply be applied to that tape. If rewind of an external random tape is fully free then the earlier fields can be recomputed by scanning those bits, defeating a pure space comparison. With unlimited interleaved writes to the same slot, reading back a slot without charge, a free earlier random head or unmetered timing, the simulation used above no longer applies. No transfer from the C1 commuting translations to F2 is asserted.
