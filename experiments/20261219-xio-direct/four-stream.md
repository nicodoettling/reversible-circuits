# Q64. One extra stream for weak accuracy and weak comparison together

20 December 2026. **Author proof of a conditional reduction.** Unlike
[Q63](grid-correction.md), this version does not require the initial
short program laws to compare with negligible gap. It works with
the fixed local stream [Q53](triple-translation.md), without a group
grid. [December B](plan.md), N=2^n, rightmost acts first. This
still does not construct the required initial program.

## 1. Single missing construction

Use exactly Z(v,u)=F(v)+R(u) of Q53 with its ordinary gap eta, M
output addresses and k-bit pads. A fresh stream has an exact,
unprotected k poly(n) 2^o(n)-letter reader: use the Q48 private
bit scans at the constantly many public positions for one bit
of F and R, then combine with the specified truth table. Write

    H(s)=Z(s_1)+Z(s_2)+Z(s_3),   J(s,u)=H(s)+Z(u),

where s is a triple, u a further **whole stream key**, and J here
is a function, not an address count. All sums are XOR. Set P,C
as in Q53. Fix an explicit 0<delta<=1, delta>=2^(-o(n)).
Let K be the next odd integer at least

    8 ln(32 P) / delta^2.

Seek the same fixed short publisher as Q53, but for **four**
identical streams instead of three, with the following two rates:

1. On independent uniform column B and quadruple (s,u), the
   mode-zero reading has mean correctness sign at least delta
   at every fixed address j. The intended bit is J(s,u)_j;
   the sign is +1 on equality, -1 otherwise.
2. On independent uniform quadruples (s,u),(t,v) with
   B=J(s,u)+J(t,v), the entire mode-zero and mode-one programs
   from these respective quadruples compare with gap

       beta <= 1/(32 C K)                                        (64.1)

   eventually at each nonuniform poly(N) size. Give the observer
   B and both quadruples. The publisher sees only B, its own
   quadruple and its mode.

These constants are choices of slack, not optimized. At fixed
delta this asks for a small **constant** gap; in general it is
enough to have gap <=c delta^2 for a fixed sufficiently small c
depending on Q53. As in Q53, include the public bank, tapes for
its preparation if public, the complete instructions and any
public parameters in the comparison. Bank coins must be independent
for different calls, shared across compiler rows at a call.

## 2. A public correction

Build a Q53 publisher for W,H(s),mode a. At each of K independent
positions choose two **public** independent stream keys u,v. Set

    B = W + Z(u) + Z(v).

Publish using (s,u) at mode zero, or (s,v) at mode one. In either
case XOR the reading with Z(u), using the unprotected exact reader
or a public column lookup. Take majority over K positions. For
perfect readings the two branches compute, respectively,

    J(s,u)+Z(u)=H(s),      J(s,v)+B+Z(u)=H(s)+W.

All public shifts and corrections are chosen once per position
across the rows, independent of modes and private inputs.

In the Q53 comparison W=H(s)+H(t). At the position being changed
one has B=J(s,u)+J(t,v) with **independent** quadruples. From both
quadruples the reduction regenerates W, both public shift keys,
the same correction and all other calls in their current modes.
At other rows regenerate the programs using the given public bank.
The one-output gap is at most K beta <=1/(32C). No comparison for
calls sharing one private pad across the two challenge keys is used.
The use of Z(u) on **both** branches is essential.

## 3. Why repetition is legitimate

This requires a proof; the common triple s may be atypical, and
the shifted columns are not information-theoretically uniform
conditional on W.

Fix an address j. In the actual ordinary reading experiment for
the triple, first analyze the probability of an error in the
majority, not the distribution of issued descriptions. The K
keys v enter that event only via the columns B. Replace their
streams by uniform one at a time for K eta. This is possible even
though the v keys are public in the comparison: the accuracy
calculation just evaluates the calls on (B,s,u,0) and corrects
with Z(u), ignoring v itself. Given W,s, the columns are now
fresh uniform independently even given all u. Define

    p(s)=E sign(ordinary(B;s,u), J(s,u)_j),

with fresh uniform B,u and all publication coins. The signs in
the last experiment are independent conditional on s, of mean
p(s), and the correction preserves each sign. We know E p >=delta.
What is needed is a bound on the mass of small p.

**Conditional-mean lemma.** Let m be the correctness-sign mean
of a marked reading with uniform independent B and marked
quadruple (t,v), against J(t,v)_j+B_j. Here expectations include
the bank. For every bounded poly(N) randomized binary test on s,
or indeed for a sign test b(s) in {-1,1},

    |E b(s)(p(s)-m)| <= 2(beta+2 eta) = r.                         (64.2)

To see this, multiply the correctness sign by b(s). Program B
with an independent J(t,v) for eta, switch for beta, and replace
Z(u) by uniform in the indicated target column for eta. In
the last step the marked program uses only the other quadruple
and B; compute the target as J(t,v)+B. The ordinary u is **not**
needed. Now B is uniform independent of all retained keys, and
the sign mean conditioned on s is m. The probability-to-sign
factor is two. This argument uses a single uniform random s, not
security for an adversarially fixed triple.

Taking b constant shows m>=delta-r. To get absolute values, take
an independent average p' of Q fresh ordinary signs at the given
s, and an independent average m' of Q fresh marked signs. Set
b=sign(p'-m'), resolving ties arbitrarily. This is a bounded test
on s alone. A wrong sign costs at most twice the additive estimation
error. Each mean has expected absolute estimation error at most
1/sqrt(Q) by variance. Hence

    E |p(s)-m| <= r + 4/sqrt(Q).

We may take Q=N^2 for the proof; these samples are not generated
by the actual compiler. This argument does not estimate security
parameters or test any underlying cryptographic premise.

Eventually r<=delta/4 and r+4/N<=delta/(128P), since
C=64 L (P+1)^2, K>=delta^(-2), eta negligible in N. Thus by
Markov,

    Pr_s[p(s)<delta/2] <= 4(r+4/N)/delta <= 1/(32P).

On the remaining triples the K-vote error probability is at most
exp(-K delta^2/8)<=1/(32P). The original error is therefore
<=1/(16P)+K eta<=1/(8P) eventually. This is the ordinary Q53
reading promise, with neither a per-key nor a marked-branch
accuracy hypothesis.

## 4. Composition

All K shifts are public-data preprocessing on W and fresh public
tapes. At a compiler row the mode-dependent private use of one
key or the other is inside the four-stream publisher. Do **not**
print a row-dependent selector that reveals the mode. Its bank
can be generated from B alone. The extra correction is one
public column per copy, and majority and extraction above the
calls use depth O(log(K+1)) with bounded fan-in. Counting
every physical copy multiplies the packed budget by at most
poly(K,n)=2^o(n). All auxiliary reductions, including the Q=N^2
test, have polynomial size in N. The publisher is bounded
and has the same positive exponent saving with arbitrary
fixed slack. Thus Section 2 and Section 3 supply both Q53
rates, and Q53 supplies the amplification and eventual SC
conditional on its stated independent inputs. This leaves the
array and outer comparisons and exact verification provisions
unchanged.

The proof works more generally with distinct fourth-stream and
base generators whenever the fourth has an ordinary comparison
and an inexpensive correction. The four-equal-stream version is
specified to keep the missing construction simple. It is not
enough to output a short evaluator with no comparison proof,
or to achieve (64.1) only against tests missing a public key.
