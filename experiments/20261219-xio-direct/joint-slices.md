# Q69. Successful vector slices need not be parallel

20 December 2026. **Author proof of a direct reduction**, for
[December B](plan.md) with the same conventions as [Q67](random-slices.md).
No initial algorithm or assumption for the general case is supplied.
This variant allows success probabilities just above N^(-1/2) for
arbitrarily small fixed savings on slice prices. The cost is that
all bits must work **together**, unlike [Q68](slice-cap.md).

## 1. Sufficient task

Fix rationals

    0 < kappa < a < 1,   0 < gamma < 1,   (1-gamma)a < 1/2,
    z=floor(a n),        p=2^(-ceil(kappa n)).

For example, a=.49 and kappa=.48 work for every fixed gamma>0.
Given R and a uniform affine injection F from z to n bits, propose
a tuple of n whole-product programs for the bits of P(F(x)).
Use Q67 Section 1, including its polynomial generation bound and
price 2^((1-gamma)z+o(n)) per program. Require success on at least p
of trials, meaning either all bits correct everywhere, or each bit's
prediction correlates as specified there with its own encoded table.
As before it is enough to compare **one** draw of (F, accepted tuple
or blank) with negligible gap against nonuniform poly(N)-size tests
given both equivalent inputs. Use each source and its reversal for
the two orientations. Separate marginal guarantees on the n bits
need not give either joint success or joint comparison.

## 2. Arbitrary cover

Write mu>=p for the true success frequency in the orientation at
hand. By the point-flat calculation alone in Q67 Section 3, with
h(x) the success probability conditional on the flat containing x,

    E_x (h(x)-mu)^2 <= 2^(-z) mu.

At most 4 N 2^(-z)/p points have h(x)<mu/2. Draw

    L=ceil(16 n^2 2^(n-z)/p)

independent unconditional trials per orientation. Retain the first
D=ceil(32 n^2 2^(n-z)) successes, or all if fewer. On any nondeficient
point the unconditional hit-and-succeed probability is at least
2^(z-n) mu/2 and the hit probability given success is at least
2^(z-n)/2. As in Q68 Section 3, a miss with fewer than D successes
costs at most exp(-8n^2); a miss with D or more costs at most
exp(-16n^2). Thus except with negligible probability all points
outside the stated allowance are covered. Test the actual uncovered
count. Decode and verify retained programs by Q67 Section 2; abort
the pre-fallback calculation on any failure.

Choose a fixed rational a'<=a with (1-gamma)a<a'<1/2, z'=floor(a'n).
Partition each retained flat into flats of dimension z' by fixing
the last z-z' parameters, specializing its bit programs. No split
is necessary for a<1/2. Counting repetitions, in either direction
we have at most

    O(n^2) 2^(n-z') flats,    2^(n-z'+(1-gamma)z+o(n)) total letters.

The directions can be arbitrary. In particular their span need not
fit into a common half of the wires.

## 3. Routing a cover

Use [Q32 Sections 2-4](fixed-subcubes.md) with

    0 < eta < min(1/8, (a-kappa)/2, (a'-(1-gamma)a)/2, (1/2-a')/4).

In Section 2 of that note take the constrained subspace to be
zero, **not** the span of the cover. Thus A and D (here D denotes
the inverse-side map) are independent unrestricted random affine
maps. Keep b,m,h,d,K and all bucket and tag definitions there.
Require also the following, separately on each side.

* Project each input flat after A to the last h main bits, and each
  inverse flat after D to the first h main bits. A flat is bad if
  this projection is not injective. For a fixed flat the failure
  probability is at most (2^z'-1) 2^(-h), by a union bound over
  its nonzero differences under the unconditioned map.
* Count the mass of bad flats with multiplicity, at 2^z' each.
  Its expectation is at most O(n^2) N 2^(z'-h). Require mass
  <=N^(1-eta). By h=floor((n-b-1)/2) and b=floor(eta n/16)
  this fails with probability o(1) by Markov.

These expectations hold conditional on the entire selected cover.
Joint invertibility has probability at least 1/16. Failure of
W<=128 W0 has probability <=1/128, and Z>0 has probability o(1),
by (32.2)-(32.3). So a constant probability suffices for **all**
requirements together. Try n^2 independent pairs and keep the first
that passes. They can be tested directly in poly(N) for fixed d.
Delete bad flats, then add literal singleton records for points no
longer covered or missed initially, using the true table. This adds
at most N^(1-eta)+4N 2^(-z)/p singletons per side. The two covers
now give every record, with possible repetitions.

At any query in Q32 Section 3 choose the side supplying at least h
of its specified main bits. In each remaining flat, solve for its
unique possible parameter from the designated h positions, using
a fixed affine left inverse. Test consistency and every other
constraint exactly. A singleton simply proposes its fixed record.
As in Q32 this gives the input label x and both sides of the
record with only polynomial substitution overhead per program.
The missing property of Q32 is uniqueness across flats. We replace
its decoding step next.

## 4. Distinct labels and physical cost

For a fixed address and tag the list contains at most K **distinct**
records, though repetitions may be unbounded. For a fixed slot at a
sort there is only one actual record. Use presence queries, not parity
of multiplicities. Ask if a record meets the query and a specified
pattern on <=K-1 coordinates of x, and optionally prespecify one more
bit of either x or P(x). At a sort include the deleted records for
ordering, testing retained status separately. At a transition request
the full retained list before classifying pile bits.

Each query has one flag per flat including singletons. A parity
of a random subset of the flags can never hit an empty list; it
hits any nonempty list with probability 1/2, even if all entries
are copies of one record. OR together n^2 parity answers from
independent masks. The same masks work with overwhelming probability
for all inputs by a union bound: after the maps and covers are fixed,
the number of possible queries including all supplied address values,
patterns, pins and tags is poly(N) at fixed K. All tests are specified
nonadaptively. Alternatively choose masks by conditional expectation:
on all still unhit nonempty flag vectors a fresh mask has half the
vectors hit in expectation. Set its bits in order preserving this
bound (a row has remaining probability 1/2 if an unset bit affects
it, else 0 or 1). Logarithmically many masks in the number of tests,
plus one, suffice deterministically.

For each pattern with at least one match, require a unique answer
on each of the n input bits by testing both possible values. Exactly
then it selects one distinct record. Read all output bits the same
way. Every record is isolated by such a pattern: choose a distinguishing
coordinate for each of the other at most K-1 records. Deduplicate and
rank the resulting polynomially many candidates as in Q32. In particular
one never needs to feed the output of a search back through a second
scan of all the flats. Empty lists simply activate no event.

The flags use the sum of the program prices plus the number of
flats times polynomial overhead. A long parity uses the same true
double transposition for all terms and one conversion. The short
outer ORs, filters, singleton checks and sorting tests have only
polynomial overhead at fixed K by bounded fan-in logarithmic depth.
Thus each required label list costs

    B_lab <= poly(n) (2^(n-z'+(1-gamma)z+o(n)) + N^(1-eta))
          <= poly(n) 2^((1-eta)n).

Q32 Section 4 now applies unchanged including the endpoint sorts,
pile transitions, exact correction, and verification. The final
length is eventually 2^floor((1-eta/64)n) on the original n wires
using only positive NOT, CNOT and Toffoli. See Q32 for the finite
conventions including n<=1. All enumerations fit bounded poly(N)
generation, not necessarily polynomial in n.

## 5. Comparison and a restricted application

Use the pre-fallback postprocessing of Q67 Section 5 with the
entire list of 2L proposals. All remaining steps, including the
choice of maps **after** the flat cover and the true answers on
singletons, are common functions of this list, P and independent
tapes. The surrounding trials in each hybrid are independent.
A gap beta at the enlarged test size therefore costs at most

    2 L beta + negligible in N

including all honest failure probabilities and the bounded sampling
of uniform embeddings. Neither membership in the final cover nor a
rare success is conditioned on in a comparison. The padded original
on any failure gives exact correctness on every tape. Polynomially
many fresh calls with both inputs given multiply this bound by their
count, even for unequal source lengths.

**Example without assumptions.** For a fixed positive integer k and
rational alpha<1/k, suppose at least p of the affine restrictions in
each orientation have, for **each** bit on that same restriction,
a description as arbitrary Boolean processing of some binary
degree-<=k signals taking <=2^(alpha z) distinct joint values.
The signals need not be given or common across bits. Apply
[the arithmetic mask argument](binary-route/issue-patterns.md)
Sections 1-5 on the z-bit domain. Use the fixed-degree feature cutoff
floor(c z), k alpha/2<c<1/2, with slack for its intermediate lambda.
The argument uses only the domain size and therefore also works
for any fixed a>0, not just its stated h>=n/4. Solve the coefficient
systems from the known table, use deterministic first-hit masks,
and accept the tuple when verified within budget. For any fixed
gamma<1-H2(c) the price holds eventually. Take, for instance,
a=.49 and kappa=.48. This gives table-only proposals on this
restricted class and hence comparison B there. For Q68 one may
instead require the analogous density for each bit separately.
No general density bound for arbitrary polynomial-size R follows.
