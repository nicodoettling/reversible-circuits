# Q145: independent check of rare hits and literal price

21 December 2026 at 146675c with the experiment delta.
[Q145](../bundle-hits.md), SHA-256
f238e38a2347b72632698f4e7e4cd2c695c97e3d0a1acedee4216b9bdf01785d.
**Keep the transfer. No blocking error found.** Single-reader
independent audit of the stated calculation. The required
proposer is not furnished by the proof or by the smaller
[codebook guarantee](bundle-codebook.md).

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound s, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, N=2^n. As in the note, allow three extra
gates to select one desired coordinate in either orientation.
Fix rational 0<beta<=1/64 and 0<lambda<=1/4. Use exactly
r=floor(beta n), k=floor(n/2)-2r, l=k+r, h=k-r,
J=2^r, H=2^h, K=2^floor(lambda r), gamma=2^(-floor((1-2 lambda)r)),
L=H/J and T=ceil(256(n+1)^2/gamma). The target is a word for
P, not uniformity on a fiber. The proposal's XOR convention
uses the z input bits; any register order can be fixed in
advance. These bits must also be read after the address shift.

## Laws and probabilities

* Lines 74-110. The binary map (A,v)->(A+v e_i^T,v) is an
  involution of the product space, including v=0. Given the
  first component and the response with its address, the
  other label is a fixed vector plus an independent uniform
  v. The address shift was independent of both and of the
  response. The wrong membership probability is exactly
  E|C|/J, not the number of proposals with multiplicity
  divided by J. Repetitions, an empty list and coincident
  votes give no exception. The argument conditions on this
  response, not the siblings, the base A or the reference.
* Lines 112-157. For the conditional rate g, averaging the
  parameterized row before the point walk and averaging at
  a fixed point before the direction walk are contractions
  by conditional expectation in squared norm. In the first
  walk the centered eigenvalue is (N/J-1)/(N-1)<=1/J.
  The second costs <=2^(k-l) by [Q135](../flat-vote.md)
  Section 3 (all intermediate dimensions below n/2).
  The two deviations are orthogonal after conditioning on
  x. Thus the relevant second moment bound is 2 mu/J by
  g^2<=g, not a constant times 1/J alone. The lower tail
  below mu/2 has probability <=8/(J mu). Since J gamma
  >=2^(2 lambda r), Markov after the bit union costs at
  most 8n 2^(-lambda r) for the stated bad-record cap.
* For fixed x,S,z0, the trials have independent coins;
  no independence of correct and incorrect votes is needed.
  The two Markov exponents at T gamma/4 are bounded by
  -(1-ln 2) T gamma/4 and -(ln 2/4-1/16) T gamma,
  respectively, since K/(J gamma)<=2^(-lambda r).
  This pays for all records, z0, orientations, spaces and
  bits. Checking all z0 **before** choosing the routing
  completion is essential. The override uses a whole record
  when any tested vote is bad, not an unverified claim about
  all addresses conditional on a successful space.

## Execution and price

The [Q135](../flat-vote.md) Section 5 common injection works:
in the selected affine side the rank on the l live coordinates
is >=l-3; completing the kernel in n-l bits before any trial
works since the context has dimension <=n-b0 and b0>=3.
For each fixed candidate slot, the **actual** i,t,z0 plus
shift is still live along with u. Gating by equality to
that slot only outside the word is therefore valid even
on the inactive substitutions. This justifies [Q134](
../component-probes.md) calls at cost (L+1)2^o(n).

Pad internally to K by blank flags. Per candidate the actual
slot picks exactly one response position, so disjoint OR or
XOR is valid for each label bit and presence flag. Then test
equality with the two reference values, AND with presence
and OR over entries. **This last OR is not disjoint**;
use the threshold construction as specified. The comparison
of counts can use a centered sum of magnitude <=T with
enough bits for the full integer. [Q141](q141-audit.md)'s
residue calculation costs poly(n) times the sum of input
prices, including for zero and ties. There are a constant
number of such large levels and O(log n) depth for the small
tests; b0+1 local bits eventually supply all needed labels.

The H-entry reference must appear after slot selection.
Then J L=H and

    log2(T K) <= (1-lambda)r+O(log n),
    2^(n-k) T K (H+J(L+1)) <= N 2^(-lambda r+o(n)).

The override charge is outside this product. With
eta=lambda beta/8, b0=floor(eta n/16) the chart dimension
constraint holds and the two final exponents including the
[Q32](../fixed-subcubes.md) sweep are at most

    1-lambda beta/256+o(1),
    1-(123/128) lambda beta+o(1).

Both have slack to 1-lambda beta/2048. Verification and
positive padding by pairs and length five, public maximum
with s+6 and Q32's finite n=0,1 conventions preserve
all-tape exactness even outside the successful event.

## Comparison and single-word variant

For each fixed call, the independent quotient shift in
Q135 Section 6 is needed to give a uniform offset. Given
the challenged F, draw a uniform containing l-space,
complete the frame and recover the quotient shift. Given
A_i, draw v_i uniformly to recover A; draw other v's and
all address shifts independently. The challenge is not
reused as a new independent response at any sibling.
Preallocation includes failed candidates and the fixed
positions of rejected spaces. The joint comparison thus
survives polynomially many switches, including unequal
lengths and fresh calls with both spellings given. Charge
capped rejection failures and actual fallbacks separately;
table-only responses do not imply identical distributions
of the actual padded-source fallback.

For Section 7 a best entry scores at least the union rate
divided by K pointwise in the resulting list, averaged over
addresses first. The floor sum on (1-2 lambda)r and lambda r
is <=floor((1-lambda)r); the reverse direction uses
lambda=nu/2. With chronological matrices the partial price
<D,U G M_child> uses the appended edge on the correct side.
Dropping zero-probability edges is harmless. No general
positive price is guaranteed by this conditional maximization.

## Reproduction

Standard library Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_bundle_hits.py

[Script](../check_bundle_hits.py), SHA-256
c8d5f414ffbf28eb709fb019551d0b9c46fdd156f97420d8677bca18716c0865,
reproduced [the data](../bundle-hits-results.json) byte for
byte. There were 128 count identities, 1,048,576 individual
column trials, 40,320 frames, 16 address bijections and 99,728
rounding checks. The measured mean 1/14 and variance parts
1/784 and 13/10584 agree. These checks do not certify the
asymptotic proposer or the entire synthesis dependencies.
