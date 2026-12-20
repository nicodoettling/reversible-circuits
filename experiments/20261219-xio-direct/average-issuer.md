# Q66. One random address and a comparison gap linear in the advantage

20 December 2026. **Author proof of a conditional reduction. No
initial publisher yet.** [December B](plan.md), N=2^n, rightmost acts
first. This uses the new [packet code](packet-code.md) and the
public correction of [Q64](four-stream.md). Unlike Q64 the
requirement can be measured at **one uniformly random address**.
The comparison gap may be a small constant times the sign
correlation, not its square. The trade is a fixed sparse linear
encoding on three of the four streams. The two targets are not
the same. No security premise is imposed on the missing algorithm.

## 1. Sufficient task, including price

Use M=2^m and H(s)=Z(s_1)+Z(s_2)+Z(s_3) of [Q53](triple-translation.md).
Use its constants P,C. Fix 0<alpha<=1/8, e.g. 1/16, and an
explicit dyadic delta in (0,1] bounded below by an inverse
polynomial in n. Take A of Q65 at alpha,delta,rho=delta/16.
Write M' for its total output length. Use a fresh independent
ordinary generator R' to M' bits, for example Q9's local
generator extended to this length by a fixed number of
compositions and truncation. Denote its gap by eta. M' and
N remain polynomial in its seed length. Put

    G(s,u) = A H(s) + R'(u).

Draw independent uniform s,t (triples) and u,v (single seeds).
The publisher takes B, one tuple (s,u) or (t,v), and its mode.

* **Accuracy.** For uniform independent B of length M' and
  uniform independent address l, require

      E (-1)^(reading_l(B;s,u,0) + G(s,u)_l) >= delta.             (66.1)

  This averages also over the tuple and all coins. No per-index,
  per-packet, per-key or marked accuracy promise is needed.
* **Comparison.** With B=G(s,u)+G(t,v), give both complete
  tuples and B to the observer. Compare all instructions,
  public data and banks from modes (s,u,0) and (t,v,1).
  Let

      K=ceil((32/rho) ln(64P)),     beta <= 1/(32 C K).            (66.2)

  An integer upper rounding, e.g. using ceil(log2(64P)) in
  place of ln(64P), works everywhere. Require this gap at
  every enlarged nonuniform poly(N) size eventually.

Use bounded poly(N) generation, one fixed whole-product bit reader
with the public preprocessing convention of [paired columns,
Section 6](binary-route/public.md), bank data from B, public
parameters and independent public coins only. Bound the total
number of letter-control choices by M^(1-gamma) 2^o(n) for
some fixed gamma>0, measured against **M**, not M'. Individual
control tables can have M' entries, polynomially many in N.
We never print them verbatim for each compiler row.

**Nonprivate price check.** Given the keys, one can issue an
unprotected evaluator at cost M^(1/2+2 alpha) 2^o(n).
For one coded bit, XOR at most M^(2 alpha) terms. Each term
uses a public coefficient bit and an uncoded H bit at an
address determined by l. These schedules are fixed by A.
At each such address use the Q53 seed scans: constantly
many private bits selected at public indices from strings of
length O(2^floor(b/2)), b as in Q48. The local truth tables,
coefficient bits and indices are public columns, and the same
bound covers R'. Concatenate the whole-product answers in a
fixed involution representation to form parity, converting
back by constant-size Boolean tests (equivalently use Q53's
linear parity rule). Include B_l in mode one. This passes
the **size and accuracy** checks, not the comparison. A
linear-length common answer table would instead fail the
price check. The coding has not made ordinary evaluation
intrinsically as long as the original complete table.

## 2. Selecting packets without any compiler input

For each packet b write c_b for the (66.1) mean conditional
on the address being uniform there. Estimate each c_b with
independent simulations of the ordinary **correctness** event
on fresh known inputs, no selected compiler row, no comparison
data. Use ceil(512 n^2/delta^2) trials per packet. By the
bounded sign inequality and a union bound the estimates are
all within delta/8 except with exp(-Omega(n^2)) probability.
Take the packets with estimate >=delta/2. If estimates are
good, every selected c_b>=3 delta/8. Further at least delta/4
of the packets have c_b>=5 delta/8: otherwise the overall
average is <5 delta/8 + delta/4 < delta. Hence the public
assignment and exception list of Q65 Section 2 apply.

This random preprocessing is **independent** of all actual
inputs to the issuer. Use it once per parent call, shared
across the rows. It is included in the comparison. Enforce
the stated density and size caps; use a fixed dummy output on
public cap failure. A test of an unknown security gap is not
part of this algorithm.

## 3. Parent issuer

To issue a program for Y=H(s)+a W, W a public M-bit column
and a the parent mode, publish the answer Y on the Q65
exception list directly. For each of K trials use independent
public u,v common across rows. Put

    B=A W + R'(u) + R'(v).

Call the new publisher with (s,u,0) when a=0, or (s,v,1)
when a=1. In either case correct its reading by adding R'(u).
The intended corrected table is A Y, by linearity. Now choose
a uniform public anchor location for the trial, common to
all packets and rows, independent of all programs. Include
one exact field value per packet, computed from the actual
Y at that location. Evaluate the Q65 decoder on the assigned
packet of the requested bit. Tally nonabstaining votes over
trials with fixed tie breaking; direct answers take precedence.

No row-dependent selector disclosing a is printed. The common
bank for the call sees B, not the caller's u,v, anchors,
exception answers or other private fields. The **outer** reader
uses the corrections, with the same schedule in both modes.

For comparison use W=H(s)+H(t). Then B=G(s,u)+G(t,v).
The two Y tables are exactly equal, so are all anchors and
exception answers at common positions. Switch one trial at
a time. The comparison supplies both tuples; recompute W,
the public shifts, the auxiliary calls, any other rows
under the same bank, the positions and the identical
additional information. The changed trial has exactly the
distribution in (66.2). Every step costs <=beta and total
gap is <=1/(32C). This is a comparison of complete programs,
not just a comparison of the votes.

## 4. Accuracy transfer

Fix an original address. Condition on good public preprocessing.
An exception is read perfectly. Otherwise its assigned packet
b is now fixed independently of all inputs and trials. For
this packet let p_b(s) be the correctness-sign mean in (66.1)
on a random address **in b**, conditional on s, with u,B
and all publication coins fresh. Write m_b for the marked
correctness mean against G(t,v)+B on the same address law
with B,t,v independent.

Exactly the proof of Q64 Section 3 gives

    |m_b-c_b| <= r,      E_s |p_b(s)-m_b| <= r+4/N,
    r=2(beta+2 eta).

For clarity, program one B by G(s,u)+G(t,v) using R'(v),
switch using the supplied keys, and replace R'(u) by uniform
in the marked experiment. In the last step the desired bit
is computed via G(t,v)+B. The retained sign mean conditioned
on s is now m_b. Multiplication by any bounded test sign on
s is allowed. Using the sign of the difference of two fresh
N^2-sample means on this packet gives the absolute bound,
as in Q64. The estimate is uniform over all packet choices,
using nonuniform tests hardwiring b. There is no union bound
over packets in this step.

With (66.2), eventually r+4/N<=delta/(512 P). Hence
m_b>=delta/4 and the probability that p_b(s)<delta/8
is <=1/(64P). For this accuracy calculation alone replace
R'(v) by uniform in each of the K public columns. As in Q64,
the ordinary program and correction and the evaluation of
the **actual final answer** need no v key, even though it
can be public in the comparison. The acceptance probability
changes by <=K eta. Given W,s and the fixed assignment, the
trials in the last law are independent. In each trial the
mean over addresses of the corrected signs on this packet
has expectation p_b(s). Indeed the public column is now
fresh uniform independently of the ordinary tuple. Use the
corrected signs against A H(s), since parent mode is zero.

Fix a good s with p_b(s)>=delta/8=2 rho. The chance a trial
has actual packet correlation >=rho is at least rho by
boundedness above by one. For such a trial the Q65 lower
bound on a correct vote is rho/8. This first calculation
alone would give a **quadratic** rate. We need the following
slightly more precise averaging, which does not discard the
surplus correlation:

* For each fixed received packet let c be its actual
  correlation. Conditional on the anchor differing from the
  requested node, the expected line correlation is >=c-2/q.
  This inequality holds for all c, not only c>=rho.
* Average **first over received packets**, then over lines.
  The mean line correlation is >=2 rho-2/q. Thus the
  probability that it is >=rho/2 is >=rho/2. On these lines
  the Q65 reconstruction is correct except with probability
  <=rho/32. The anchor position on a line is uniform nonzero
  independently of the received word.
* Including the equality case of anchor and node gives
  p_plus>=rho/8. For any received data and line the chance
  of a wrong answer is <=rho/32, so p_minus<=rho/32.

Count the vote V as +1 if correct, -1 if wrong and zero if
abstaining. Then E 2^(-V)=1-p_plus/2+p_minus<=1-rho/32.
Independence conditional on s,W gives probability at most

    (1-rho/32)^K <= 1/(64P)

that the total is nonpositive. Add the atypical triple
probability, public estimation failure and K eta. The total
is eventually <=1/(8P), the required Q53 **per-address**
error, despite the single average in (66.1). No independence
across the bits in a trial was used. This proof specifically
requires the anchor to be sampled separately from the received
programs; feeding it to the publisher is not justified.

## 5. Printed size and remaining step

At every probe of the decoder, precompose the public letter
controls from M' addresses to M by the chosen query map,
one public column per control option. The map uses only the
assignment, requested address and public locations. All
available columns come from actual public data. On exceptional
addresses use any bounded placeholder probes. The number of
probes, copies after expansion of the decoder, trial votes,
and the cost of the fixed whole-product tests are all 2^o(n).
The shared tables R'(u) can be included as additional public
columns after the same reindexing.

Anchor bits for a requested packet are looked up from the
issuer's private row by a scan of all T=M^(1-alpha+o(1))
packets with a public equality flag per packet. Exception
answers are read by an analogous padded indexed scan of
M^(1-alpha+o(1)) entries. The doubled indices and controls
of these scans have that same price up to 2^o(n): one
can put each equality flag at its own position with
bounded selection. Disjoint hit conditions concatenate in
the whole-product model. There is no scan of the entire
packet collection at each letter of a base publication.
Thus the combined control budget on M addresses is

    2^o(n) [ M^(1-gamma) + M^(1-alpha) ].

The actual generation, including complete A and public
estimates, is bounded poly(N), independent of the final test
size. Enlarge comparisons for the surrounding calls as in
Q53 and Q64; everything above is polynomial in N after
context. Q53 now gives the scalar reduction with any fixed
saving below min(alpha,gamma)/2. This retains the separate
[ordinary array](binary-route/array.md) and [outer](review-q9-q11/outer.md)
terms, verification, exact fallback and finite conventions.

**Verdict.** Q65 and the accuracy transformation are explicit;
the missing step is the short publication algorithm with (66.1)
and (66.2) on the specified G. The procedure does not provide
that algorithm and is not an assumption about it. At fixed P,C
the reader need only correlate on a random bit. Any positive
constant delta works given a sufficiently small constant beta,
and for inverse-polynomial delta the ratio beta/delta need
only be a sufficiently small constant. Neither rate by itself
establishes the conclusion.
