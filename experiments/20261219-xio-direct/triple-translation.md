# Q53. Three interchangeable streams, one translation, no other columns

20 December 2026. **Author proof of a conditional reduction.**
[December B](plan.md), through [Q48](xor-translation.md) and
[the paired-column construction](binary-route/public.md).
This combines the single public column there with the pure
three-stream component of [the additive note](review-q9-q11/publish.md).
It does not need the additive note's dense query matrices. No new
assumption, no assertion of a publisher. The generator is specified
below: this is **not** an implication from a publisher for an arbitrary
unrelated generator.

## 1. Task

Use Q48's split, M,k, the single common local garbling F(v), and
ordinary generator R with nonuniform enlarged-size gap eta. Define

    Z(v,u) = F(v) + R(u),
    H(x_1,x_2,x_3) = Z(x_1) + Z(x_2) + Z(x_3).

Here x=(v,u); one key s for H consists of three strings of the
**same** length and type. Each Z input uses O(k) bits. Z has fixed
binary locality and degree d>=1 bounded independently of n. A
uniform Z or H has ordinary gap <=eta by the individual fresh pad.
There is no assertion about related seeds. Set

    l=2d+1,  B=2^l-1,  P=4B+3,
    L odd with exp(-L/8)<=1/(4P),   C=64 L (P+1)^2.

Seek a Q48 program publisher Pbl(W,s,e), where e is a bit. Use
bounded poly(N) generation, public fixed format and total packed
control budget M^(1-gamma) 2^o(n), fixed gamma>0, as in Section 6
of the paired-column note. It suffices to attain:

* For independent uniform W and s, at each address the reading on
  e=0 disagrees with H(s) with probability <=1/(8P).
* For independent uniform s,t put W=H(s)+H(t). Given s,t,W,
  the programs Pbl(W,s,0) and Pbl(W,t,1) have comparison gap
  <=1/(16C) eventually at every nonuniform poly(N) size.

There are no public query matrices, extra coefficient bits, special
positions, or private input chosen by the test. In particular W is
the XOR of **six** independently generated Z strings and the two
presentations select complementary triples. The issuer knows
only its triple and the mode. It is not given the other triple.
A fresh issuer is used on every call. The sums are binary, and
the application is to indistinguishability of complete words,
not the uniform law in a fiber.

## 2. Transfer of the recursive proof

Apply Sections 1-4 of [paired columns](binary-route/public.md)
with A identically zero, no v field in the vertex keys and with
every R there replaced by Z. Use d for the degree bound of Z.
There is no requirement that Z be independent of F as a function:
each invocation with a freshly sampled random input is independent
as a random variable. For clarity, the following are the specific
checks needed for this substitution.

* The marked ordinary error is at most 1/(8P)+1/(16C)+2 eta.
  A one-address error test on programmed W uses the **same**
  target because H(s)=H(t)+W. Programming on each side uses
  a fresh triple only through its output. This yields <=1/(4P)
  eventually, even though no separate marked utility was requested.
* The doubled cycle has P vertices, of which exactly 3B have two
  edge instances after the alternating duplications. Use the
  remaining slots at those vertices for quadratic l-cube shares
  of the three x_i, one group of B vertices per string. No share
  on a larger cube is needed. A degree-d bit of Z on the shares
  has degree <=2d<l in the binary cube coordinates, so the sum over
  nonzero points gives exactly its original value. Other slots
  are shared edge seeds in both incident positions. Consequently
  all three slots have the same type and all edge terms cancel.
  Up to four exposed cube evaluations have the joint uniform law
  at fixed parent inputs, by the point-isolation proof in Section 2
  of the paired-column note. There is still just one common seed
  per exposed edge instance, not two independent ones.
* Choose the two pair bits with sum the mode. In each pair the
  two columns differ by W and the two initial modes are its pair
  bit. Switching exactly the child indexed by that bit gives the
  two fixed final modes (1,0) in printed order. Program the active
  columns by the original and a fresh H value, regenerate the
  mates, and use the fresh input upon switching. A switched
  original input now occurs only through its H contribution.
* A completed term exposes at most two consecutive active original
  keys and the two inactive originals. The separated triples of
  positions ensure at most one pair is touched. Its bit is uniform
  regardless of the parent mode; the other pair's inactive key is
  independent of all the exposed keys outside it. The fresh keys
  and that inactive key have the same triple type. The active
  complement is connected. Replacing a spanning tree's Z streams
  makes its table contributions uniform subject to the one sum,
  at cost <=(P-1) eta per side. In particular the conditional
  public columns depend only on the pair constraints and equation
  (P1) there, which uses the **fixed final modes**. At a differing
  active vertex use its fresh key for (P1) even in an unsigned
  term printing the original program: the two targets agree at
  the programmed column. This avoids inferring the untouched
  pair's private mode from the final ordering.
* The first nonneighbor pair of differences instead has two
  independent triples, with no common edge. Interpolate the
  degree-two shares conditional on the supplied ordinary inputs,
  generate the remaining data including mates, and use the
  two-record estimate, reversing the sign and supplied key order
  at a switch starting in mode one. No supplied selector is
  inspected in generating the context. The orientation is fixed
  before drawing the independent challenges.

Thus the same two bounds C(eta+b^2+Q^(-1/2)) and C(eta+b)
hold for one layer from next gap b, with Q direct proof samples.
The proof of [Q50 Section 4](xor-recursion.md) gives negligible
gap for fixed equal parent tables with the same public W after
2 ceil(log2(n+2)) levels. The enlarged circuit sizes are polynomial
in N separately for each desired decay exponent. The issuer itself
does not use that exponent. The ordinary per-address error bound
holds for each fixed parent input after one or more layers. All
shared public columns are regenerated through the actual parent
column, as in Q48. No uniformity conditional on bottom seeds was
used in this step.

## 3. Top use and exactness

An extra step is required. Simply taking one special triple whose
value is F(v) would not compare the two differently garbled source
descriptions: their tables F(v) need not be identical.

Instead, take B vertices on a cycle. Give their first slot the
quadratic l-cube evaluations of x=(v,0^k). Fill the other two
slots by independent incident Z edge seeds. Thus at every tape

    sum_j H(s_j) = Z(v,0^k) = F(v)+R(0^k).

Remove the fixed last term by a public bit control. Use one fresh
public column per vertex, shared across the rows, and the amplified
issuer in ordinary mode. Its fixed-input utility suffices even
though the sharing constant was special. The error of the XOR
at a fixed address is <=B/(4P)<1/4. Use 2n^2+1 independent copies
at the same v, then majority. This gives exp(-Omega(n^2)) error,
before verification. As in Q48, one garbling seed inside v is
common to all copies in a row.

Change one row. Program each column by H(s_j)+H(t_j) with a fresh
uniform triple. Switch to the fresh marked presentations using
the amplified equal-table comparison; the two inputs and their
common column can be fixed in this step. Replace the Z edge streams
on a tree by independent uniform strings. Conditional on the fixed
total this gives an exact uniform split in each copy. Thus the
only remaining use of v is via one F(v), and its R garbling coins
can be replaced once by independent raw coins. The proof of
[Q9 Section 3](common-affine.md) then applies. Undo on the other
side. Even with all other rows regenerated, the loss per side
per row before the final endpoint check is at most

    (2n^2+1) [B (eta+b_*) + (B-1) eta] + eta,

where b_* is the negligible amplified gap at the required sizes.
The union bound over IM readings and the fresh-call hybrid are
unchanged. All polynomial multipliers retain negligibility in N.

Apply the packed cost of [paired columns Section 6](binary-route/public.md).
The top fixed R(0^k) is another single public column. Total scalar
length is <=2^(h-gamma b+o(n)) before padding, hence supports any
fixed saving below gamma/2. Full verification and the same-length
exact fallback are used only at the endpoints. Q48's array and
outer dependencies and finite-size conventions remain separate.

**Status.** This makes the initial publication target symmetric
among three identical streams. One can choose Z=A(v)+R(u) with
the conjunction A of the paired-column note instead: use a cycle
group per monomial as there, and remove the public copies of R(0)
from the sum. The target still requires an actual short algorithm
and an admissible proof of the second bound. The ordinary generator
premise is not that proof.
