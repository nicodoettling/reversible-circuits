# Public continuation columns for the joint scalar difference

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](path-credits-checkpoint.md), [Q178](../span-noise.md),
[audit](q178-audit.md), [switch chain](switch-chain.md).
**Unconditional column generator and sufficient identities.
No proof of a negligible exceptional probability.** The
construction takes only the ordered public arrays, including
possible dummies, and parameters. The two genuine computations
enter only in the forward proof. No procedure to infer
anything private is needed or proposed.

## 1. Convert the exact lift to a path sum

Use the [December B](../plan.md) contract with fixed polynomial
source bound s, N=2^n, standard positive n-wire distinct-wire
NCT and rightmost gate first. This note changes only the
extra columns of the Q178 scalar at n/4<=h<=n-3, M=2^h,
not the premises, tracks, mask, utility or literal compiler.
Use Q178's q,m0,d1,B. In particular d1 log n=o(n),
m0=poly(n). Expand the fixed AND/NOT circuit into occurrences
as in (178.9); let L<=2^d1 be the number of leaves. Repeated
uses of a bit have distinct occurrence numbers.

Use the following deterministic control graph, a plain
Boolean evaluation device, **not** a different way to
perform the encrypted arithmetic. Give the root two
continuations labelled 0,1. At NOT exchange the
continuations. At AND give the left child the current
0 continuation for false, and the entry of the right
child for true. Give the right child the two current
continuations. Each leaf tests one bit and goes to
one of two later vertices or a final exit. This is
an acyclic graph on L leaves and two exits. Encrypted
occurrences in the proof test the actual bit, a
constant over the address z. Other tests are public.

On track j attach to each encrypted leaf v the public
integer column vector

    q_jv(z)=sign_v W_jv(z) e_last                              (P1)

of length m0, with precisely the matrix order and
NOT signs in (178.9). To public leaves attach zero.
In the proof give v the scalar charge

    c_jv(z) = e_jv q_jv(z),

where e_jv is its genuine initial error row, identical
at repeated uses of the same encrypted input.
An address follows exactly one path. A leaf is
visited iff all left siblings at right turns are
true. Thus (178.9) says **exactly over the integers**

    g_j(z) = sum_(v visited on j) c_jv(z).                      (P2)

The matrices used in (P1) are always evaluated on
the original public arrays, including all skipped
subtrees. In particular we will vary the Boolean
visits below **without recomputing** those matrices.

In the two-genuine-track proof put the same two
arbitrary terminal charges T_0(z),T_1(z) on both
graphs. Equivalence of descriptions implies that
the difference of the two start costs is still
g_1-g_0. There is no equality condition on the
routes that led to their common exit.

## 2. A public generator using continuations with interventions

Take a public list of default policies. A policy
assigns a bit to every encrypted leaf of each graph.
These bits can be different functions of z, supplied
by fixed fan-in-two Boolean circuits of depth o(n)
and constructible in bounded poly(N) time. For
example include the two constant policies, one
copying each of the h input bits, and policies
whose bits are specified digits of the two **public**
evaluations at designated nodes. No correctness
promise on a policy is used. It is not a proposed
description of the input.

For specificity use at most 2^floor(h/64) policies
and a public bank of at most 2^floor(h/64) Boolean
address functions of the same circuit cost, including
the constant one. Set

    D0=ceil(log2(2L+1)),     k=floor(h/(64 D0)).

Then k tends to infinity for the Q167 depth bound.
For each policy, track and start vertex (including
interior starts), override the choices at **any**
<=k encrypted occurrences by any specified constants.
There are at most (2L+1)^k such instructions, by
padding a sorted list. Include in Y:

* Each coordinate of q_jv times the Boolean indicator
  that v is visited from this start after the specified
  overrides, for every encrypted occurrence v.
* Each bank function times the indicator of each
  final exit reached from this start under the same
  overrides.

All columns are supplied literally, with no e_jv and
no hidden control bits. The choices, starts and
overrides can be varied independently for every use
of this bank in a span proof. For quantities whose
public expressions use both tracks keep them in a
fixed order under the public track positions.

**Cost.** The number is at most

    2 * 2^floor(h/64) * (L+2) * (2L+1)^k
        * (m0 L + 2 * 2^floor(h/64))
      <= 2^(3h/64+o(n)).

This leaves room for the original digit columns
and Section 5 below. Each q entry has magnitude
<=m0^d1; no sum over paths is printed as an entry.
From the root a visit predicate is the AND of at
most d1 left-subtree bits. To start at leaf u,
replace every left sibling on the root-to-u path
at a right turn by the constant true. These
discarded subtrees have no subsequent visits.
The first surviving leaf is u; from u the program
uses precisely the unchanged continuations. Thus
the same balanced predicate calculation works,
returning zero for discarded leaves, and the
modified root gives the actual final exit. Starts
at an exit are trivial. Depth above policy inputs
is O(d1+log(d1+2)), even for a long visit sequence.
With (P1) the public bit cost is 2^o(n) by Q178
Section 3. Negative signs can be handled by
fixed-width negation. All counts, including
building the tables on M rows, are poly(N).

## 3. One boundary coefficient rather than every visit predicate

Fix a genuine pair and one default policy per track.
At each encrypted occurrence v write b_v(z) for its
default and s_v for its true bit (suppress the track).
At a real formal parameter t, route by linear
interpolation: take the default successor with
weight 1-t and the true successor with weight t.
Public leaves always use their one true successor.
At each leaf add c_v once. Set the terminal values
to the common T_0,T_1, taken for now in the real
span of the bank. This defines a polynomial P_v(t,z)
of degree <=L by backward recursion. In particular

    P_v = c_v + P_def + t (P_true - P_def),                    (P3)

where def and true designate successors, not the
values of the leaf bits. Public leaves have no
difference term. True bits, errors and terminal
coefficients may be used here only for the proof.

For every start and every 0<=r<=k the function
[t^r]P_v belongs to the public column span. Indeed
on the full set of encrypted occurrences let P_v[S]
denote the cost with the policy overridden at S by
the actual constants. Preselecting an override
independently at every occurrence with probability
t gives exactly P_v for 0<=t<=1 by acyclicity.
By polynomial equality,

    [t^r]P_v = sum_(|S|=r) sum_(J subset S)
                       (-1)^(r-|J|) P_v[J].                  (P4)

Each P_v[J] is represented by (P1) and the bank
with that intervention. Its coefficients are
independent of z. Repetitions of an encrypted
input cause no issue: overrides are indexed by
occurrence and the same genuine constant can be
chosen at several occurrences.

Let U_v=sum_(r=0)^k [t^r]P_v. At each nonterminal
the exact discrepancy is

    c_v + U_true - U_v = [t^k](P_true - P_def).                (P5)

This follows by summing (P3), including k=0.
Summing on the actual path telescopes, so

    g_1-g_0 = U_start,1 - U_start,0 + D_1-D_0,
    D_j = sum_(v visited on j) [t^k](P_true - P_def).          (P6)

In particular (178.7) follows if the two displayed
boundary sums agree for all addresses. It suffices
that there exist bank coefficients and a listed
policy on each side for which this holds. **Neither**
sum has to vanish. The policy need not be correct on
most visits, and there is no degree restriction on
the untruncated P_v. One stronger, local condition
is that at each visited fork with a different default,
the two downstream values have identical kth coefficients.
The criterion concerns continuations *after* the
decision, not representations of the prefix events
needed to reach that decision. The individual visit
predicates and D_j need not be supplied to the reader.

## 4. Switch representations independently at all cuts

There is a larger sufficient condition than using
one policy and one order on a whole track. At each
vertex choose a real linear combination V_v of
the coefficients in (P4) from any of the policies
and orders up to k, with costs obtained using the
actual e rows and any bank terminal charges. These
are public-span functions, though their linear
coefficients are not public. One can in particular
use different truncations or references at every
vertex. Keep the two terminal functions common to
both tracks. For a visited leaf define

    a_v(z)=c_v(z)+V_true(z)-V_v(z).                            (P7)

The sum along the two paths still differs by
g_1-g_0 minus the two start values' difference.
One useful **local** certificate is as follows:

* Match the two paths in any forward schedule of
  pairs of current vertices; each step advances
  one or both along their true successor. It ends
  at the common output. The schedule can depend
  on z in the proof.
* On every reached pair in that schedule require
  the two a_v values for the advanced sides to
  be equal, counting zero for a held side.

Then all increments cancel, giving (178.7).
For a fixed choice of reached pairs these are
linear constraints on the coefficients of the
V_v across **all** addresses. No per-address
selection of a different vector of coefficients
is allowed. One may require identities only on
the relevant subsets; an expression is allowed
to be wrong everywhere else. A stronger, entirely
one-sided rule sets a_v=0 on the reached set of
each side with common terminal functions.

For example a change of truncation from r at v
to r' at its true successor, at the same policy,
adds to (P5) the signed difference of the two
partial sums at that successor. At r'=r-1 the
defect is just -[t^r]P_def, independently of
the true successor. At r'=r it is (P5) with k
replaced by r. Thus an order can be **reset**
or spent at different occurrences under distinct
local identities. The bank size does not count
the number of possible schedules. This is a
sufficient certificate, not an algorithm given
either real path.

## 5. Generate high orders without enumerating their overrides

This second public algorithm does **not** use a
small bound on the number of hidden choices or
on the order r. It computes the exact real spans
of a family of mixed responses of every order
0,...,L in polynomial time in N. Use the actual
increment in printed dimension to select which
ones to retain. The large internal bases are
planning data only.

Fix a policy on one track and a start u. Use as
payoff channels:

1. For a description bit index i and row coordinate
   j, put the jth coordinate of (P1) at **every**
   occurrence of i, zero at other leaves.
2. Put one bank function at just one designated
   final exit and zero at all other positions.

Each genuine cost in Section 3 is a real linear
combination of these channels with constant
coefficients. In particular identical occurrences
of one encrypted input are not assigned independent
error coordinates in this calculation.

Write R(a,v) for the public indicator that a
default run from a visits v, and H(a) for its
total charge in a fixed payoff channel. For an
encrypted leaf v let a_v(b) denote the successor
for choice b, and d_v the default successor.
For a fixed bit b define public functions

    Q(v,b,w)=R(a_v(b),w)-R(d_v,w),
    E(v,b)=H(a_v(b))-H(d_v).

Let v_1<...<v_r be a nonempty subsequence of
encrypted leaves and b_1,...,b_r arbitrary
constant overrides. The mixed response, i.e.
the inner alternating sum of (P4) with these
specified choices, is exactly

    R(u,v_1) product_(i<r) Q(v_i,b_i,v_(i+1)) E(v_r,b_r).      (P8)

To prove this take the difference first in v_1,
holding all later overrides fixed. If the run
does not reach v_1 the difference is zero. Otherwise
its past and its own payoff cancel, leaving the
difference of the two successor costs. Apply the
same argument at v_2 to each of those two costs;
reachability of v_2 is measured on the default run
since remaining overrides are strictly later.
Iterate. This proves (P8), including the signs
and r=1. The overwritten choice may happen to
equal the default at some addresses; the zero
there is retained.

**Public computation.** For each u and (r,v) store
a basis of prefixes of (P8) ending at v, *before*
the last E and last bit choice. Initialize r=1
with R(u,v). To go to (r+1,w) multiply the
stored basis vectors at every earlier v by each
Q(v,b,w) pointwise and keep independent vectors.
Select basis members from the candidates, never
replacing a retained vector by a row-reduced
linear combination. Bilinearity with each fixed
multiplier proves by induction that the span is
exact. Multiply these bases by the final E(v,b)
for all payoff channels and reduce on all M
addresses once more. This generates the exact
order-r response space for start u. Order zero
is just the list of H(u). It is important to
measure dimension **after** the last multiplication.

The basis at each stage has <=M vectors. The
recursion length, number of starts, policies,
leaves, payoff channels and the number of candidate
products per basis member are polynomial in N.
Prefix factors are in {-1,0,1}; final columns
have absolute value <=2 L m0^d1+2, within the
height cap. Exact elimination has polynomial
bit cost by minors of the candidate tables.
Every retained expression still has form (P8).
A balanced product of its ternary factors costs
O(log(L+1)) Boolean depth above the public tests.
The signed sum in each H has O(log(L+1)+d1 log m0+1)
bits and uses parallel triples and final carries.
Thus even an order-L representative costs 2^o(n)
as a five-state bit program. Neither an unbounded
coefficient nor an arbitrary vector in a computed
subspace has to be printed.

For example, after Section 2, test the spaces
in descending order of r, interleaving the two
tracks and all starts in public order. Include
the basis extension whenever its added rank fits
the remaining cap 2^floor(h/8), counting the
reserved and base columns too. Keep the actual
representatives above. One can try other
public orders or insert a partial basis. Pad by
zeros. The low-order bank can itself be replaced
by the basis method: ordinary override costs
with <=k changes are sums of their mixed responses
by subset inversion. The full public high-order
generator is deterministic even for dummy arrays.

If all orders at the starts fit, (P4) alone
proves (178.7) for any two populated tracks.
More generally in Section 4 allow arbitrary
linear combinations of the retained orders at
each vertex, including noncontiguous ones.
Membership in their **joint** printed span
suffices. For example take

    V_v=sum_i p_(v,i) [t^i]P_v

with coefficients supported on retained orders
and with the terminal values fixed. Write
P_(v,i)=[t^i]P_v. The exact local discrepancy
for a fixed policy is

    (1-p_(v,0)) c_v
       + sum_i (p_(true,i)-p_(v,i+1)) P_(true,i)
       + sum_i (p_(v,i+1)-p_(v,i)) P_(def,i).                 (P9)

This is just (P3) with p zero above the available
range. Formula (P9) gives an explicit version of
the switching criterion using scattered orders.
The proof parameters p are not inputs to the
public algorithm. The entire signed aggregate
can also cancel when the two local discrepancies
do not match individually.

## 6. Scope

At L=1 and for a leaf used directly as the
output, changing its own choice cannot change
its own charge. Indeed (P8) involves only its
successors and vanishes for zero terminal
charges. With no hidden leaves (P2) is zero.
With a nonconstant terminal charge the additional
term cancels only because of actual equivalence;
it cannot be dropped from each truncated expansion.
Nothing licenses recomputing (P1) using the
counterfactual Boolean visits.

**First gap:** the full response spaces need
not have a proved small printed dimension. There
is also no general proof that a retained collection
permits the boundary cancellation (P6) or the
local schedule of Section 4 on the required joint
law. If the latter holds except with probability
rho, Q178 may charge p_bad<=rho; no negligible
bound on rho is claimed here. The real span and
cost statements are forward identities, not a
new assumption or an unrestricted B conclusion.
