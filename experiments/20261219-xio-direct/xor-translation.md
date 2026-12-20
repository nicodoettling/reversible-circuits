# Q48. Hiding a single XOR translation of a local generator

20 December 2026. **Author proof of a general reduction. Missing
short algorithm.** [December B](plan.md), N=2^n, positive NCT on the
given wires, rightmost acts first. This bypasses matrix paths,
programmed transvections, the two-vector inner product and its
rectangular decoder. It directly supplies SC of the
[array handoff](binary-route/array.md) **if** the one-bit publication
task below is solved. Do not treat this task as an assumption.
The only security input used here is the ordinary Boolean local
generator of [Q9 Section 2](common-affine.md). The other, independent
bounds in the array and [outer](review-q9-q11/outer.md) proofs
are still required. No use of Q9's LPN step.

## 1. Target algorithm

Set a=floor(h/2), b=h-a, I=2^a, J=2^b for n/4<=h<=n-3.
Use M=2^(b+o(n)), k=2^floor(b/2). The same public local generator
H for every row and party takes K=O(k) uniform bits to M bits.
Its exact form is in Section 2. Take it public before seeing either
source description. The following comparison has no message choice,
matrix, point index, neighboring slot, or private function parameter:

    s,t independent uniform K-bit strings, W = H(s) XOR H(t).
    Given (s,t,W), compare the complete programs
              Pub(W,s,0)     and     Pub(W,t,1).                   (48.1)

A call knows only W and its own key and bit. The two indicated
bit tables H(s) and H(t) XOR W are identical. The distribution
of the *instructions* is the issue. Require gap beta negligible
in N for nonuniform poly(N)-size tests, and a single program
of public length <=M^(1-gamma) for some fixed gamma>0 (poly(n)
factors harmless), generated in bounded poly(N) resources.
Only one orientation of (48.1) is needed. There is no comparison
of Pub on an arbitrary pair of keys with adversarially chosen W.

Use A5 letters controlled by individual address bits or public
columns at that address, as in [Q45 Section 4](row-transfer.md).
The M addresses are the b-bit column j and a fixed record offset.
One may include W there and the O(poly(n)) public bits specifying
the constant local truth table and its seed indices. A bounded
2^o(n)-size public list of additional M-bit columns precomputed
from W and public parameters is also fine, if computable by the
reduction with no private input. A public Boolean test of the
whole five-state permutation gives the reading; see
[Q47 Section 3](redundant-frames.md) for conversion to a
whole-product bit.

**Utility.** For every fixed address l require only

    Pr[reading of Pub(W,s,0) at l is wrong for H(s)_l] <= p,       (48.2)

over independent uniform W,s and publisher coins. There is no
utility condition at all for the marked branch. For the simplest
version p<1/(2P) with fixed slack suffices, where P is a fixed
constant below. No guarantee conditional on a seed, no joint
success on all addresses, and no correctness on a programmed W
is required. Only public, bounded syntax is required everywhere.
The conditional conclusion holds uniformly over the public sizes.

## 2. One fixed generator for all calls

Use the common padded universal Boolean formula of
[Q9 Sections 2-3](common-affine.md) for SC with public depth o(n).
The circuit description and fixed row form an input z of length
2^o(n). All wiring, column choices and gate types are public.
Let R be the ordinary polynomial-stretch Boolean NC0 generator of
Q9 with constant-many compositions, from k bits to M bits,
truncated to length. The sum eta of the ordinary enlarged-size
gaps is negligible in N since N is polynomial in k and all
intermediate lengths are polynomial in N. Use M=J E for a
public power of two E=2^o(n) sufficient for the raw coins and
record offsets in each column, as in Q9. Put

    F(z,x) = the M garbling bits for z with raw coins R(x).

With uniform independent raw coins in place of R(x), the entire
garbling law depends only on the J true output bits; this is the
inactive-record argument of Q9 Section 3. With *any* coins the
decoded outputs are exact. Each bit F_l has a public multilinear
description of degree <=d, for a fixed d>=1: the record uses
at most seven bits before expanding the coins; each such coin
reads at most a constant number of seed positions. It is important
here that the public gate is fixed even at a universal selector.
We use locality in the combined private string v=(z,x).

Let m=d+1, P=2^m-1. Index parties by nonzero m-bit vectors r.
Let D be the space of binary multilinear polynomials of degree
<=d in m variables and zero constant term. Restricted to nonzero
points, D is **all even parity vectors of length P**: each monomial
has even weight over the full cube and is zero at 0, and the
dimension is 2^m-2 by uniqueness of the multilinear representation.
There is a simpler mask for this space than a polynomial basis:
order the P parties in a cycle and use the P cycle edges. The
incidence columns span D, since a spanning tree already produces
every even vector by leaf elimination. Each party sees two edges.
Use the same generator throughout:

    H(v,u_1,u_2) = F(v) XOR R(u_1) XOR R(u_2).                     (48.3)

Here K=|z|+3k, eventually <=4k. H is uniformly local. On independent
uniform inputs it is an ordinary PRG with gap <=eta: replace just
the first pad by a uniform challenge, keeping everything else
independent. In particular no security property for evaluations
at related seeds is being invoked.

## 3. Honest sharing and correction

In a row sample one uniform garbling seed x. For each of L=2n^2+1
independent repetitions conditional on v=(z,x), sample m independent
uniform vectors r_i of length |v|, and take

    v_r = v + sum_i r[i] r_i.

Sample independent k-bit edge seeds on the cycle. Give each party
s_r=(v_r,u_in,u_out), with the two incident seeds in fixed order.
The K-bit input of **each individual party is uniform conditional
on v**. The different parties are not independent. In each column
the function r -> F_l(v_r) has degree <=d in r, including when
several variables use the same r_i bits. Hence XOR over the
nonzero points is its value at zero. Each edge occurs twice, so

    XOR_r H(s_r) = F(v)                                           (48.4)

exactly. In particular the entire shared row has the indicated
total even for deterministic bad coins of a generator.

Give each party and repetition a fresh independent uniform public
W of length M, shared across the I rows. Everything private is
fresh across rows. Invoke Pub(W,s_r,0) with fresh independent coins.
Take XOR of the P readings, then majority over repetitions, at
each address. For a fixed row, v and address, the chance of an
incorrect XOR is <=P p<1/2 by the union bound. At that row the
repetitions are independent *given v*, including the fresh public
columns, so the majority error is exp(-Omega(n^2)). Sum over IM
addresses, without requiring independence across them. Decode
the garbling, check SC everywhere, and fall back at the same
public length as in Q45 on failure. Only the two endpoint failure
probabilities are charged.

## 4. Proof of the complete comparison

Change one entire row between the two descriptions, with common
shape and the same function on its columns. Work before endpoint
verification. In a repetition let Y_r=H(s_r).

1. For each selected-row invocation separately, program its
   public column W=Y_r+H(t_r) with a fresh independent t_r.
   Do this for all repetitions. The cost is <=P L eta: a
   reduction knows all ordinary inputs and the already programmed
   columns. An independent uniform challenge translated by Y_r
   is uniform given everything retained. The dropped t_r is
   needed nowhere while the selected invocation still uses s_r.
   Generate every other row under the *same* public W.
2. Change each selected invocation to Pub(W,t_r,1) by (48.1).
   The price is <=P L beta. The comparison test must generate
   all other parties, including programmed W's which depend on
   their ordinary inputs. Given the selected s_r, choose v
   with the ordinary garbling seed, independently, because
   s_r is uniform conditional on v. Choose any coordinate i
   with r[i]=1; sample every other r_j independently and solve
   for r_i from v_r. This gives exactly the conditional law.
   Set both incident seeds as given in s_r and choose all
   remaining cycle seeds independently. Generate all remaining
   repetitions with that same v, and all other independent t's.
   Generate the other rows as before. This uses only given
   comparison data, with no conditioning on a successful call
   and no conditioning on a generator output.
3. **Discard the selected ordinary keys.** They now occur in
   the whole observation only through the Y_r in W=Y_r+H(t_r).
   Replace R on each cycle edge by a fresh uniform M-bit string,
   in both incident entries. This costs <=P L eta. Each step
   needs only the supplied edge string, not its seed. A shared
   public W in another row is regenerated after this replacement.
   Conditional on v, the Y's now have independent uniform
   splits of F(v) across repetitions, by (48.4) and the edge
   incidence calculation. Simulate them by choosing the first
   P-1 strings independently and fixing the last by XOR.
4. Only one F(v) is needed per row, regardless of L. Replace its
   garbling coins R(x) by a uniform challenge at cost <=eta.
   No share of x remains. The garbling law is then identical
   for the two sources. Reversing all changes completes this
   row comparison.

There is no need to evaluate the marked branch correctly during
the proof. The public columns correlated with a changing row are
always *regenerated*, not fixed as advice. At most

    2 I [P L (2 eta + beta) + eta] + 2 I M exp(-Omega(n^2))         (48.5)

suffices for the one-call scalar comparison. This covers all public
columns, the program lists and all deterministic postprocessing.
All enlarged tests include the source descriptions, the complete
context of I P L invocations and all computations outside the
one challenge. Costs are polynomial in N. For q fresh calls
multiply by q and include the remaining regenerated calls in
the tests. No key is reused between complete compiler calls.

## 5. Printed length

At a fixed offset of the garbling, a public M-bit control
restricts to a J-entry column lookup. Use Q45 Section 4 to pack
each program letter by row selectors and column flags. The cost
is <=2^o(n)(I+J) per letter, even for row-dependent selections
from the stated public list. The offset copies, party count,
repetitions, XOR, majority and decoding together charge only
2^o(n): the number of copies is 2^o(n), and the fan-in-two
depth above them is O(log n)+o(n). All five states see the
correct whole product on successful verification. Thus

    length <= 2^o(n) (I+J) M^(1-gamma)
           = 2^(h-gamma b+o(n)).

Every fixed final SC saving below gamma/2 works after padding.
Costs including exhaustive verification and the short original
whole-product fallback are bounded by poly(N). The small finite
cases and the separate array and outer bounds are unchanged.
This argument bypasses the need for the stronger simulator of
[Q14](vanishing-cover.md), but **does not** amplify a weak beta.

## 6. What remains

Given W and (s,a), form a short issued description; it is enough
that on the ordinary branch it estimates H(s) reliably and on
(48.1) the two descriptions compare as required. The special H
has only one fixed local evaluation rule per output, with
ordinary independent keys in (48.1). Printing the full M-bit
answer H(s)+a W gives identical publication in the comparison
and perfect utility at linear or greater price. Direct short
evaluation by public seed-address lookups costs k poly(n) per
program but has no proof of the required comparison. In particular
the ordinary PRG comparison neither supplies (48.1) nor allows
switching a raw seed in the presence of that seed. No conclusion
for the unrestricted sampler without a short protected publication.
