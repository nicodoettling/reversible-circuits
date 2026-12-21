# Cancellation on the actual routing parities

21 December 2026 at 146675c with the experiment delta.
[Implicit pairs](implicit-pairs.md), [latent signals](latent-pairs.md),
[Q150](../branch-capacity.md). **Unconditional reduction and
discovery algorithm in the chosen dictionaries. General price
bound open.** This supersedes the requirement of few false
pairs in (I). There is no charge proportional to their number.

## 1. What can be forgotten simultaneously

Use the [December B](../plan.md) target and the same positive
alphabet, conventions, fixed polynomial bound s, N=2^n,
0<alpha<=1/16, l,b,m,h,L as in implicit pairs Section 1.
Use its deterministic projections and charts in Sections 2
and 4, with one addition. Require at most 8 times 2^(2l)
ordered distinct true edge pairs with identical coarse
coordinates (x0,y0). This is always possible: for each
pair the probability is 2^(-2(n-l)). Add the ordered
pair count divided by 8 times 2^(2l) to the projection
objective of Section 2; expectation is still <1. Fix the
maps by the very same conditional counts. Keep the
no-projected-triple condition as well.

Give each true record the name

    w=(x0,y0,t).

Use t=0 except at a doubleton coarse pair where the later
record in original order has t=1. These names are distinct.
Use the order tag then w **at both ends and all steps**.
The [Q32](../fixed-subcubes.md) balance argument uses only
the coarse tag intervals; ties can be resolved by this same
fixed total order everywhere. Use P7 Sections 3-5 (the
deterministic source and hash specified by Q32) with
projections to the coordinates of w in place of x for
singleton isolation. The proof uses only injectivity of
the names. There are O(n) coordinates, and the bound on
the number of records at a fixed step, address and tag is
K=2^(2 ceil(256/alpha)+3), constant at fixed alpha.

The parity queries before singleton recovery are as follows:

* At step i, fix the tag and any of the name pattern
  restrictions in the singleton decoder. Include the
  deletion predicate. Sum the indicator over the address
  block, optionally multiplied by a name bit or one pile
  bit. At most 2K+1 individual name bits are needed in
  one term: K-1 isolating bits, K more pattern bits and
  a requested coordinate suffice. All quantities are
  binary. Rank and tie comparisons occur **after** these
  parities have been supplied.
* At an endpoint, for a specified actual slot and pin
  setting, use the fixed full side and take the parity
  for each tag and name **bit**, and retention bit, or
  equivalently each required bit of the opposite slot
  string and coarse coordinates. Here there is just
  one true partner, and rank comparisons for insertion
  can be formed after those bits have been recovered.

Use t=0 initially in **all** predicates, obtaining the
linear statistics below. Adjust each parity to the true
t by XORing out the t=0 and in the t=1 contribution of
each distinguished doubleton record, with its fixed
address tests. This costs poly(n) 2^(2l) per parity
outside any completion loop. These changes are for the
true records only, and are made even if the learned
representation has no individual occurrence of a
corrected record. The adjusted singleton proof works
with t as an ordinary extra coordinate.

**Observation.** At i<=h the supplied v portion and
**also v[i+1]** are independent of d: the last h main
positions begin at m-h+1>h+1. The tag and deletion
bits use only slots, also independent of d. The name
at t=0 ignores d. Hence every one of these raw predicates
in orientation X depends only on (x,y0), including the
address. At i>h interchange the sides: a[i+1] and the
supplied a suffix miss the first h main positions, so
the predicates depend only on (x0,y). This includes
endpoint queries in the respective orientations. Had
the tie order used the full x, the Y assertion would
not have followed.

## 2. A linear interface, not an edge decoder

For any binary array Q(x,y), let sigma_j(Q) be the entire
truth table on the external context of one raw parity
above (fixed tag, step, patterns, bit, or endpoint
query). Thus

    sigma_j(Q)[u] = XOR_(x,y) Q(x,y) [address_j(x,y)=u]
                                  test_j(x,y).

Use just matching free bits at specialized endpoint
queries, folding prescribed pins and slots into the
test. All sigma_j are linear over F2; no conditioning on
the output of a previous unknown parity is performed.
One can evaluate them offline at polynomial cost in N
by enumerating pairs, separately for every j. Even
the number of all tags is only polynomial in N.

For each j independently, find a menu of partial proposals
Q_i and coefficients c_i in F2 such that

    sigma_j(P) = XOR_i c_i sigma_j(Q_i) + sparse_j.             (C1)

Here P denotes the incidence matrix. The error is measured
on **context bits of the answer table**: allow at most
N 2^(-l/2) nonzero entries of sparse_j. Require that the
sum of actual costs of the chosen conditional triple
programs computing sigma_j(Q_i) be <=N 2^(-l/2+o(n)).
Each Q_i may be dense and need not be functional. A
proposal may be a function just on the projected pairs,
with sigma_j interpreted as summing once per projected
pair. Equivalently lift it with a single zero choice for
the omitted block. A proposal may also be specified
only by its resulting parity program. The programs need
not fit across j; it is the **answers** in (C1) which
agree with the common graph.

Print the XOR by the common double swap rule. Correct
the sparse table by a scan of external address equalities,
then correct t as above. No false-pair count or testing of
singleton sizes on the proposals occurs. From this point
the parity decoder literally gets the same Boolean inputs
as on P. Its subsequent nonlinear operations therefore
work. This reasoning would fail if (C1) were imposed
only on unrestricted bucket parities and not on all
the required projections.

The resulting price per label is

    2^o(n) [N 2^(-l/2) + 2^(2l)].

The sweep and both endpoint sorts cost at most this times
2^(5b+o(n)), plus N 2^(-b/2+o(n)), by implicit pairs
Section 6. This still fits 2^floor((1-alpha/256)n).
Use the same verification, public maximum with s(n)+6
for n>=2, padding, startup, n=0,1 conventions and fallback.
On deterministic public success the full output agrees
identically, also on unequal spellings and repeated calls.

## 3. Concrete partial proposals

1. **Affine fibers with arbitrary nonlinear right sides.**
   Take any public list (I), with the coefficient price
   of implicit pairs, or its latent-signal extension at the
   stated price. Do not select one preferred completion d.
   The contribution to a raw test at each (x,y0) is its
   raw value times the parity of the number of solutions.
   A consistent system of nullity t has 2^t solutions;
   the parity is one exactly at full column rank. Thus
   no count of the false solutions is required. In
   particular rank-deficient fibers are **free zeroes**
   for these statistics. The Section 5 XOR completion
   and rank calculation apply verbatim, omitting the
   solve for d itself. More generally one may use any
   cheap Boolean weight on (x,y0), including a matching
   test of two partially specified intermediate signals.
   The cost per such term is at most
   2^(n+b+1-l) L 2^(b+o(n)), with the extra b for the
   deep latent implementation. The same holds for Y.
   The method can afford 2^floor(alpha n/8) such terms
   per raw client since 1-1/4-2/32-1/8>1/2.
2. **Actual words and partial masks.** For any actual
   short word Q use the [Q140](../return-path.md) longer
   side enumeration and complete the other live bits
   injectively by XOR. Read the other endpoint by Q134
   on Q or its reverse. Include any extra inexpensive
   mask on the given side. The two orientations can
   use different words on the same pair of charts.
   The price per term for polynomial-size words and
   shallow masks is 2^((n+b)/2+o(n)) at transitions,
   and 2^o(n) at endpoint slots. Hence a common per-client
   budget of 2^floor((1/2-alpha)n) such terms fits (C1).
3. **Linear constraints on the entire pair.** Take any
   public affine equations on (x,y), e.g. partial match
   of affine intermediate words. The address, fixed tag,
   name projections with t=0 and requested bits are
   affine equations when testing their indicated values.
   For retention, exclude the two reserve slots on each
   side. This is a fixed XOR expansion of complements
   of affine patterns: on each side the two excluded
   slots are disjoint. Thus split into at most nine
   systems. Each has odd count exactly at consistency
   and full column rank on (x,y), tested by elimination
   offline on fixed coefficients and affine consistency
   tests on the context. No enumeration of completions
   is necessary. A further partial spelling cell can
   include hidden binary choices and trajectory variables
   if **the joint constraints are affine in all those
   variables**; parity then counts with multiplicity.
   An unknown selector times a live control is not affine.
   Nonlinear sites may instead be branched on explicitly,
   charging all branches.

For any polynomial number of candidates at a fixed
per-column price, (C1) without sparse_j is decidable by
binary elimination. A basis of the projected columns is
enough, and the price is the **actual support** of the
chosen solution times the price, not a requirement on
the rank of the full space. Sparse repairs can be found
by including individual address columns or fitting on a
prescribed subset, then counting the actual remaining
errors. Try the available budgets and orderings; no
optimal sparse solve is asserted.

### Integrating every short path before support selection

For the second family with no mask the supply need not
be an explicit preselected list. At a Q150 cell propagate
a basis of actual prefix permutation matrices over F2
through each letter and eliminate. With a deterministic
cell recognizer do this at each current state. Future
extension by a fixed letter is linear in the matrix.
Consequently one obtains a polynomial-size list spanning
all allowed endpoints, and after applying sigma_j and
eliminating, all projected columns for that client.
This works even for an endpoint of frequency 1/a^T.
Use a synchronized product with a fixed number of other
linear-state features if adding their masks. The full
unrestricted root always has a solution of (C1) before
the price constraint by the genuine spelling. One can
also generate extra actual paths with a prescribed
nonzero projected linear price: retain any passing basis
representative, or resolve letters by rechecking span on
each continuation. This latter operation does not impose
several nonzero values separately by linearity.

## 4. How much can cancel?

Here are two exact checks on the scope of the interface.

* In the joint coarse coordinates, take any array on
  (x0,y0), repeat it over **all** c,d. Adding this to a
  proposal changes neither orientation's raw parities,
  even across every step. Indeed sum over d in X or c
  in Y. For the all-one array, XOR with P changes all
  N^2 entries.
* Even the projected graph need not be reproduced.
  At one X step choose K'=2K+2 independent translation
  directions on the output chart main bits **after**
  i+1, independent modulo D S_Y. There are at least
  m-i-1-l such directions, eventually sufficient at
  fixed alpha. For any actual word Q take the family
  formed by posttranslating its output by each linear
  combination of these directions in chart coordinates.
  Every resulting graph is a permutation, implemented
  by Q and a translation. Each x sees 2^K' distinct
  **coarse** outputs. All fixed-address, tag, slot,
  retention and pile conditions are unchanged for
  this x. Each name-pattern term is a Boolean polynomial
  in the translation selector of degree <=2K+1: the
  tested name bits are affine and the extra t is zero.
  Its parity over all 2^K' selectors is zero, since
  every monomial omits a variable. Thus this whole sum
  is invisible to every raw parity at that step. The Y
  case uses pretranslations of x in the omitted main
  prefix of a, avoiding the pile bit and A S_X. At an
  endpoint use opposite-side main directions. For Q=P
  the nonzero translations alone therefore supply a
  list of completely wrong permutations whose projected
  parities are exactly right. This example explains the
  cancellation, **not** how to discover these translates
  without P's spelling.

### One family for all clients, with few coincidences

The cancellation can be simultaneous, without just
repeating the omitted bits. Write p=floor(alpha n/16).
For all sufficiently large n there are two p-dimensional
spaces U,V of translations in the original coordinates,
mapped respectively inside the first h main coordinates
of A and last h of D, disjoint from S_X and S_Y on the
respective sides. Take the family

    Q_uv(x)=P(x+u)+v,    u in U, v in V.

At **every** X client, fix u and sum over v. Only the
name tests vary; the argument above gives zero since
p>2K+1. At every Y client fix v instead, change variable
to x+u, and sum over u. This includes both end sorts.
Hence deleting just (0,0) gives the correct raw parities
for all clients in a **common** list of 2^(2p)-1 words,
well within the word budget if their spellings are given.
This statement applies before the public t corrections.

One can ensure that on all but o(N) inputs the entire
2^(2p)-element list including P gives distinct outputs.
Take any permitted U. On nonzero differences z put

    C(z)=#{(x,u): 0!=u in U, P(x+u)+P(x)=z}.

Its total mass is N(2^p-1). Extend V_j of dimension j
from zero by greedily adding a generator g in the allowed
h-space outside V_j+S_Y minimizing C(g+V_j), the total
on the new coset. Each z occurs for <=2^j choices of g.
Summing the mean bounds gives

    C(V minus {0}) <= N (2^p-1)^2/(2^h-2^(p+l)).

If two outputs coincide their input shifts differ and
one of the shifted inputs was counted by this sum.
There are at most 2^p times this many bad original
inputs, o(N). All choices cost polynomial time in N.
Thus each nontrivial word agrees with P on only o(N)
inputs; even after cancellation the full binary array
differs from P in (1-o(1)) N 2^(2p) entries. This is
an existence proof about short realizations, **not** a
public way to print P hidden inside those translations.

**First gap.** There is no proof that an affordable set of
actual projected columns, partial relations or their
mixtures can be found for all short P. Full spanning on
the table or at a client does not guarantee inexpensive
coefficients on the retained basis. The advantage of
(C1) is that it asks only for the parity observables,
and lets disjoint parts of the search cover different
observables, with no price per false pair.
