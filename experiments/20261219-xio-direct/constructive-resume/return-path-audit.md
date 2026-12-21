# Q140 audit: sparse corrections before decoding

21 December 2026. Role 2, base 146675c with shared drafts.
**Keep. No blocking error found in the parity correction or in the
path argument.** This is an independent proof read at the scope of
[Q140](../return-path.md), not a security or mixing conclusion.
[December B](../plan.md), N=2^n, any fixed polynomial source bound,
positive n-wire NOT/CNOT/Toffoli, distinct wires, rightmost first.

Files read (SHA-256):

    7a01dec1c04426cc5a5296ef40add2770b3ccb2b388dfa1dbfb58073830aade3  return-path.md
    434e58e349e30f85b5c0ef779d412254059714b177ed30275b1444c29705f663  fixed-subcubes.md
    4728912d91ea5d45c631d4e2d8ce81a68ded5480f2f0014a966994f95941f284  component-probes.md
    cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77  publisher/charts-v1.md

The last is P7 in the uncommitted campaign/xio-pairing-free-20261219
worktree of the plan at base 1172f72. I checked its Sections 3-5
consumer of the parities directly. I use [Q134](../component-probes.md)
for exact injective probes and [Q32](../fixed-subcubes.md) for the
chart choice, sweep and sparse even repair, not any private issuer.
I checked the interfaces, not the entire dependency chain of Q134.

## 1. Identity for each predicate

Let T be the final even permutation to be printed, including a
specified output swap if applicable. Choose Q32 charts A,D from
**T**, not from either approximate function. At a transition set
m=n-b. The context has m-1 bits. Put its longer piece first in
notation, writing it as (p,q) of lengths a,c with a>=c and
a+c=m-1. Let C be the selected input or output chart, R the
corresponding orientation of T. Thus (C,R) is either (A,T) or
(D,T^(-1)). Write pi and barpi for extraction of the supplied a
positions and the ordered remaining n-a positions of that chart.
They need not be consecutive. For j' in {0,1}^(n-a), define r_j by

    pi C r_j = p,
    barpi C r_j = j' + (q,0^(b+1)).

There is one such physical point for every j', by affine
invertibility. At fixed j' it is an affine injection of the
**whole** context: read p and recover q by undoing the translation.
At fixed context the list without repetition is precisely
{r : pi C r=p}. These are distinct facts, both needed. If c=0
the translation is empty and the assertions still hold.

Let H(p,q;r,y) be *one bit of one record test*. Interpret the
ordered input/output pair in H as (r,y) in the forward case and
(y,r) in the inverse case. In particular x in the P7 projections,
tie order and singleton test is the **original input**, which in
the inverse proposal is y. Include the remaining address, tag and
retention checks and all additional pattern, coordinate or pile
bit restrictions for that parity. H may depend on the context;
it does not depend on the enumeration index j'. For a total
approximation R0 let B contain every differing argument of R.
The required identity over F2 is

    sum_j' H(p,q;r_j,R r_j)
      = sum_j' H(p,q;r_j,R0 r_j)
      + sum_(r in B) [pi C r=p]
          ( H(p,q;r,R0 r) + H(p,q;r,R r) ).                    (A)

This follows by regrouping the first sum by its argument r. The
correction accounts for the unique index barpi C r+(q,0^(b+1))
*without* testing it. After fixing an exceptional record, each
H is just a small predicate on the context. In particular the
other-side address, deletion and tag tests must be recomputed
for **each** partner and must not be factored out as if common.
The sum costs poly(n)|B| per parity, not that times 2^(n-a).
Use a set for B; if both a late point and a swap change apply
there, correct directly to the final partner once. A superset
of the discrepancies causes zero extra parity there.

## 2. Why the decoder can consume (A)

Apply (A) to all the parities at P7 Section 3: count mod two,
each of the n input bits, the pile bits, and every further
pattern indicator at up to K coordinates, after each initial
filter on <=K-1 coordinates. Keep the tests separate. Only
**after** these equalities use the nonlinear operations.

For the resulting true set F of filtered original inputs, Q32
gives |F|<=K and T makes records distinct even in the inverse
orientation. If the count is odd and the input-bit parities
give z, agreement of all pattern parities with a singleton at
z forces F={z}: in a nonempty symmetric difference of size
<=K+1, fix one point and choose one coordinate distinguishing
it from each competitor. Conversely every required singleton
is isolated by an initial filter of at most K-1 coordinates.
Its pile bits, deduplication and rank tests are therefore
those of the true routing. The approximate inverse can collapse
many proposals to one original input; they are still summands
by argument before (A), not deduplicated records. No cardinality
bound or singleton conclusion is used on them. These details
justify Q140 lines 118-130.

On the n-wire implementation use whole conditional triples on
the b+1 local bits. Convert truth to a common double swap for
each sum and convert back at constant copy cost (a double swap
is a product of two triples, and two appropriately relabeled
double swaps sharing one transposition give a triple). All
copies preserve the context on every local state. The remaining
fixed-K AND/OR logic has O_K(log n) depth and polynomial overhead.
The empty set, a singleton, or a retained count changing from
even to odd under correction do not require exceptions.

At a P7 endpoint insertion the two *original* slots compared
are fixed constants. Fix also a pattern of the three additional
borrowed main bits. All m-3 remaining main bits together with
these constants enter one inverse chart; the address is injective.
The controlled triple has b+3 local bits. Correct the approximate
scalar by matching the full proposed point to each differing
argument before the comparison, not after the insertion count.
Replicating the conditional increments on all eight local
patterns in P7 is legitimate: the specialized test depends on
none of the b+3 local inputs. This is separate from iterating
over the eight possible external patterns.

## 3. Price, path and qualifications

The first-return arcs from retained points partition the arrows
of cycles meeting the retained set. Thus the late sets have size
<=N/H separately for A and A^(-1); do not use the same domain
list for both. The outside identity term is on the complement
of S, and exactly one first-hit term contributes inside if the
time is <=H, including equality. A singleton retained from a
long cycle may be late even though its true answer is itself.
A final output swap tau changes T at the preimages of its two
points and changes T^(-1) at those two points. For S empty the
answer is identity before that swap; for S full the return time
is one. The two orientations satisfy (A) independently.

For b=floor(n/1024), h=floor((n-b-1)/2), z=floor(n/3), Q32's
h-z and eta=1/64 constraints hold eventually. One power probe
uses (1+H s')2^o(n), and a balanced AND over H tests uses O(H^2)
copies at fixed polynomial overhead. Summing H terms and all
completions gives the exponent

    (1+1/1024)/2 + 4/64 + o(1) < 1-1/64.

The exceptions outside that sum contribute O(N^(1-1/64)).
The larger of the two label replication exponents is 5/1024,
so even it leaves saving 11/1024 before the balance repair,
whose exponent is 1-1/2048. Floors cost constants. These are
bounds for every actual copy, not shared subroutine sizes.
The only use of the target table is bounded poly(N,s') work
including chart choice, exception lists and final repair.

Deletion commutes with inversion and nested deletion by cycle
restriction. The two changed arrows under a left swap can first
affect at most two return paths. Insertion into an already
represented cycle joins a singleton to that cycle; the first
point of an unrepresented cycle is a hold. After omitting holds,
every second insertion on an even target gives equality in the
distance-two step bound. Changing Z_i to B Z_i changes the two
chronological blocks to B U,V B^(-1) only. Thus the sum of
prefix distances divided by two is both attained and a lower
bound in this **semantic** update metric; no optimality for
literal gate edits follows. Empty and one-slot layouts need
no move, and all prefixes are even for n>=4.

The local telescope requires one single-input rule, uniform
negligible bounds over the permitted edges at every enlarged
nonuniform polynomial size, and a known polynomial for the
root success lower bound (or a fixed polynomial chosen from
its existence proof). Repetition and first verified selection
then work as stated. Neither the parity identity nor the
geodesic supplies that comparison: Q134 may still use the
entire supplied spelling. No unconditional solution to B is
claimed here.

## 4. Addendum on the later Section 6

Second read of return-path.md, SHA-256
19cf1c99d45eee0b6a9f7882446431413ed2e03ffcfde1360c5291a324d5032b.
No new premise is used. Section 6 is a sufficient task with a
different size and descriptor interface. Its calculation checks
out, with the following details:

* If insertion is not a hold, put R=(j v). The corrected relative
  permutation is tau^(1-e) R tau^e, e the old parity. A hold
  leaves the correction alone. This includes R=tau, not a
  mandatory nonidentity change. The telescoping includes the
  endpoints even if only a format changes. At a root the missing
  last letter can be recovered in canonical syntax from P times
  the inverse of the next-to-last prefix, allowing identity.
  At a nonroot P is only a table; no general short last block
  should be presumed from P in isolation. If printing the given
  path, use either stored spelling through L-1 and find that
  spelling's last gate in the same way, using L>=2.
* Ignoring j is a permitted test. Its mean signed difference
  times N is exactly the endpoint difference, including blank.
  With R0=ceil(n^2 N^a), R0 N^(-(a+c)) + 2 exp(-n^2)
  is eventually <=N^(-c/2). At most O(log n) levels, tending
  to infinity, fit even for constant s. For the oscillation
  argument choose rounded extrema in [0,1] on a dyadic mesh
  (use 2^(-C n) with C a fixed integer for the desired final
  power). Clipping the sample mean to this enclosing interval
  cannot increase absolute error. The mean error is <=h/2;
  rounding the normalized probability costs <=h in original
  units. The width is <=d_next+2h, giving the stated +6h
  recurrence. Use fresh independent suffix simulations and
  hardwire both roots; no adaptive oracle for the extrema is
  needed. The estimates are uniform at each enlarged size.
* Use the dummy only for the one-stage comparison, then pay the
  failure probability for the real retained word; the latter is
  a valid next-stage input. If rational ceilings in the proof
  are needed in an implementation, use fixed-power integer
  comparisons. This verifies the accounting, not the algorithm
  requested there.
