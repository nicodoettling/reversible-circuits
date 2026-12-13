# F2Q-O v1 • statement-only supplementary challenge

Use the unchanged fixed library, products and target U in [F2Q](freeze-f2q-01.md). Let \(k\ge2,\ d=k^4,\ w=\lceil\log_2(4k)\rceil,\ q_0=2^w,\ n=dw,\ L=rd\) with \(r\ge2\) and polynomially bounded \(L\). The finite question may instead take arbitrary integers \(d\ge1,\ w\ge2,\ r\ge2\), independently. No computational assumption.

Extend to the adaptive write model of [C1 order](../coordinator/C1-order-statement-v1.md) using the F2Q public inputs. Each literal index is written exactly once on every tape, in any adaptive order. Observe only the final word, no write history. Charge the full retained state S at a cut after t writes. The output device gives no uncharged readback, header, success or timing signal. The execution continues with independent fresh fair bits and the state. Allow arbitrary questions to a helper with all past records provided every bit received from the past is charged, including every flag, timing or readback signal. Future requests are free for the lower bound. Answers are binary or unambiguously delimited, with no free length or termination channel. Let B be the number of such charged bits after the cut. In the plain version B is zero. The machine returns a complete ordered length-L word on every tape, possibly failing identity, with TV error \(\delta\) from U. Every measured state of length at most s has one of at most \(2^{s+1}-1\) injective encodings. The charge applies even if the remaining local workspace and computation are unlimited.

1. For integers \(0<t<L,\ h=\min(t,L-t),\ u=\lceil h/r\rceil,\ s,b\ge0\), test
\[
  \Pr[|S|\le s,\ B\le b]\ \le\
  (2^{s+1}-1)2^b\left[(2/q_0)^u+
       \big(1-(2/q_0)^u\big)2^{1-r}\right]+2\delta.
\]
If all tapes close, can the last term be reduced to \(\delta\)? Test adaptive schedules, variable stopping rules, nonunit ring factors, repeated queries and arbitrary subsets of completed positions.
2. At every feasible length in a fixed positive quadratic band, does this force \(|S|+B=\Omega(n)\) simultaneously at all middle-third cuts with overwhelming probability for every negligible-TV competitor? Check a midpoint threshold \(n/2-o(n)\). Can the fixed F2Q samplers be used unchanged in this model?
3. For shorter r, test existence of an exact statistical one-way-coin, no-readback sampler using \(O(r+\log(k+L))\) live bits in the adaptive order model. Characterize which lengths can actually save order of space by changing the output order. Distinguish asymptotic statements and very small r.

This supplement does not change the earlier primary freeze, proofs or role report.
