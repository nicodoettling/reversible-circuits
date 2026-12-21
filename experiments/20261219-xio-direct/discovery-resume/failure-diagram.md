# Learn the failures, then extract an actual word

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](failure-diagram-checkpoint.md), [contract](../plan.md),
[pooled pricing](pooled-search.md). **Unconditional algorithm
and output alternative for arbitrary short reversible words.
The cap-free conclusion is open.** No new assumption. This
uses the multiplication of ordered transition matrices and
a learned diagram on **gate choices**, not a tree acting on
the addresses of the permutation.

## 1. Task and statement

Use the common public endpoint P, N=2^n, any fixed polynomial
source bound s(n), and T=max(1,s(n)) integer slots. The
alphabet consists of positive NOT, CNOT and Toffoli with
distinct wires and sorted controls, plus a blank. Write a
word w in execution order; a chronological matrix product
uses input rows and the (x,y) entry records arrival at y
from x. In functional notation the rightmost permutation
acts first. Write Q_w for the endpoint and

    g(w) = N - sum_x [Q_w(x)=P(x)].

The empty or short witness can be padded **internally** with
blanks. The algorithm is given no spelling. An oracle call
below is an ordinary computation on public tables or on a
word chosen by the algorithm.

Fix a polynomial cap D in N,s and a constant k>=1. Allow
any binary hierarchy of slot sets whose root is [T],
leaves are singletons and children partition their parent
into nonempty disjoint sets. Each set is a union of at most
k intervals in the original slot order. No hierarchy has
to be supplied. The bound on k is needed to contract an
ordinary chronological word operator. For the Boolean-only
version one can specify **any** polynomial list of sets
and legal splits, also highly interleaved ones.

On a partition into slots I and its complement write u|v
for the word given by assignments u inside and v outside
(not necessarily concatenation). In the scalar version a
certificate at I consists of D+1 assignments u_i and
D+1 contexts v_j such that

    all g(u_i|v_j)>0,    det [1/g(u_i|v_j)]_(i,j) != 0.         (F1)

Use rational arithmetic. The algorithm returns either:

1. A spelling w of at most T slots with Q_w=P, or
2. A polynomial list of certificates (F1) such that **every**
   allowed hierarchy uses at least one certified proper
   slot set.

Time is bounded polynomial in N,s,D for fixed k. If the
promise is dropped it can instead prove by an exact
diagram identity that the success set is empty. A missing
allowed hierarchy at the outset is not useful; the
interval menu always includes one.

In particular it suffices that **some** hierarchy has no
such all-failure minor at any cut. No lower bound on the
probability of a good word, order of its gates, rank of
the endpoint, or pilot law is used. Nor is a reciprocal
at a successful word defined. The certificates are about
the indicated auxiliary functions, not a necessity for
all discovery procedures.

## 2. A usable equivalence test

An ordinary matrix product for g has width <=N^2+1:
propagate N states in direct sum, with one initial entry
per input and the final test at its required output,
and include the constant. Equivalently use a contraction
of the ordered product of N by N letter permutations
against the common endpoint. A branching alphabet with
different public choices at different slots also works.

Ask for the value f(w)=1/g(w) at a word. Return that
number on failure; on success **stop with the word**.
For a candidate tensor diagram h, form

    B(w) = g(w)^2 h(w)-g(w),     A(w)=1-g(w) h(w).              (F2)

If B is not identically zero, find a word with B(w)!=0.
Necessarily g(w)!=0 and h(w)!=f(w), so it is a valid
counterexample. If B vanishes, A is exactly the zero-one
indicator of success, no matter what h does at the zeros
of g. Find any nonzero word of A or certify none. On
the promise A cannot vanish in this case. This second
test is essential: a valid inverse on failures need not
give a usable value of h at a sought word.

**Implementation.** A tensor diagram has a vector
at each leaf depending on its letter, a fixed bilinear
map at each internal node combining the two child vectors,
and scalar or vector output at the root. A constant
coordinate can be carried throughout. At a node of
<=k runs additionally carry the ordered transition
matrix of each run as a **tensor product**, on the same
assignment. Include the tensor of two copies for g^2
and the single-copy and constant terms. A union of two
nodes joins successive runs by matrix multiplication
in the original order; unjoined runs remain separate.
On the tensor coordinates this is a fixed bilinear map.
The chronological factors cost at most (N^2+1)^(4k)
coordinates up to a constant. This is not a commutation
of letter matrices when two children interleave.

At every node keep a basis of **actual values** with
their assignments. At a leaf use all letters, and at
a join apply the map to all pairs of retained basis
values. Their span contains all possible outputs by
bilinearity, and each combined assignment is legal by
disjointness. Apply elimination in fixed order. At
the root any nonzero linear output has a nonzero basis
witness. With the constant coordinate and joint tensor
just described this tests (F2). One can specialize
letters first, including pins at arbitrary times.
No enumeration of the product alphabet is involved.

## 3. Interpolation with only failed queries

Give the general construction for vector-valued f as
well. Include a constant 1 in f (the scalar version
can just use its nonzero reciprocal). At every proper
node I maintain lists P_I of actual partial assignments
and S_I of **tagged contexts** (v,a), with a an output
coordinate of f, of the same size, such that

    M_I = [ f_a(u|v) : u in P_I, (v,a) in S_I ]

is nonsingular. Every access to an f entry first tests
success and stops if found. Initialize with one public
word, e.g. all blanks; on failure its restrictions and
the constant tag (or scalar reciprocal) give 1 by 1
matrices. There is no need to have sampled a successful
word. For T=1 just try every letter.

For any assignment u on I define its interpolation row

    L_I(u) = f(u,S_I) M_I^(-1).

It agrees with the corresponding coordinate unit row
on each member of P_I. The candidate diagram uses these
rows for leaves. For an internal proper node I with
children J,K, combine their coefficient rows by the
bilinear map specified on unit vectors p in P_J and
q in P_K by

    (p,q) -> L_I(p|q).

Here p|q denotes the merged partial assignment. At
the root use f(p|q) itself. These tables need just
polynomially many queries, and they define a diagram
h on the whole alphabet. They need **not** make its
actual row at an arbitrary internal node equal L_I(u).

Suppose the equivalence test returns a failing word w
and a coordinate a with h_a(w)!=f_a(w). There is an
explicit way to increase one nonsingular minor:

* Start with the actual word w and that output tag.
  Visit proper nodes in any postorder. On a branch of
  the interpolation expansion replace the assignment u
  currently on I by members of P_I with coefficients
  L_I(u). At leaves u is the original letter; at
  internal nodes u is a merge of two child basis
  assignments. Treat the rest as the fixed context v.
* The defect of this step for the current actual word is

      f_a(u|v) - L_I(u) f_a(P_I|v).                            (F3)

  A nonzero defect is exactly the Schur complement for
  appending u and (v,a) to P_I,S_I. Every entry of
  this enlarged minor has been queried successfully
  **as a failed word**; if a query succeeded we would
  already be done.

The formal expansion need not be traversed. For a
current branch keep the desired actual coordinate
minus its eventual value after the remaining replacements
nonzero. At a step compute (F3) on this branch. If it
is zero, at least one replacement child still has
nonzero discrepancy, by linearity. Try each and keep
the first such child. To compute its eventual value,
treat every already completed maximal subtree as its
selected basis vector and evaluate the remaining diagram
on the untouched letters. The processed subtrees are
disjoint; their actual basis assignments are known.
If there were no more replacements the eventual value
would equal the actual f on the merged root children,
contradicting the invariant. This proves an enlargement
in polynomial time. It does not require the sets P_I
to be nested after an enlargement.

Rebuild the diagram with the new lists. Until it gives
a true word or a valid identity, at most O(T D) such
enlargements occur before a matrix reaches size D+1.
For the scalar case this is (F1); with vector outputs
the columns are tagged. All the entries certify actual
failure on the whole rectangular array, even when
different tags reuse the same outside assignment.

**Choosing the hierarchy.** Mark the offending set
forbidden, not just its place in the current hierarchy.
Its minor depends only on the two parts of the slot set.
Test feasibility from small to large by checking for
two feasible children at some allowed split of a
nonforbidden node. Recover a feasible hierarchy and
restart with singleton minors if possible. There are
O((T+1)^(2k)) possible sets, so restarts and the
final impossibility certificate are polynomial.
One can discard a minor only if the underlying query
function is changed; do not use it to eliminate an
unrelated encoding.

**Precision.** The stored inverses come only from the
original exact samples. Scalar entries have denominators
at most N. Clearing denominators and using minors gives
polynomial bit lengths for every interpolant table,
independently of how many counterexamples have been
found. In the contraction retain actual assignments,
not recursively normalized elimination vectors. Values
on any one assignment are sums of products of at most
O(T) local entries, with numbers of terms bounded by
polynomial dimensions to O(T) powers. A common denominator
is obtained by multiplying denominators once per local
table (a constant number of copies for joint products).
This and ordinary rational elimination give polynomial
bit cost. The Boolean version below needs just F2.

## 4. Local equation version: search for useful responses directly

Take any explicit acyclic fan-in-two Boolean verifier
of polynomial size in N,s on the letters. The target
is to find **one accepted word**. For a rejected word
return f(w) consisting of a constant and all the
verifier wire bits. Use interpolation over F2. For
equivalence check *each defining equation* on the
candidate outputs. Input letters are local tables;
an AND is multiplication, NOT adds one, XOR is
addition. Constants are tested too. At the root all
defects are linear outputs of two synchronized copies
of the candidate diagram, including letter features
as needed. This costs polynomial work for any one
tree: product states are indexed by pairs of coordinates
and combined on the **same letters**. One need not
contract the entire Boolean circuit as a tensor network.

Find an assignment violating any gate equation by
the basis algorithm. Accept it if its real verifier
accepts. Otherwise compute the real transcript; at
least one candidate coordinate differs, yielding
the counterexample for Section 3. If all equations
hold, acyclicity gives the real transcript everywhere.
Test the acceptance bit for nonzero by the same
basis algorithm. This implements the equivalence
test using no positive examples and permits an
arbitrary polynomial menu of slot sets, not just
k runs. The cap certificate is (F1) with entries
replaced by the tagged transcript bits over F2.

**Application to the pooled round.** Use the current
normalized C,b,e,K0 from pooled search Sections 3-4.
When b>0 choose any legal cut partition, even the
single cell. For each spelling compute the cell
totals c_A and masses d_A, and accept iff

    K0^2 sum_(A:d_A>0) (c_A)_+^2/d_A >= 4(b+e)^2.              (F4)

Inputs to the verifier include the public price
as constants. The trajectory table, atom tests,
ordered integer sums, rational comparisons after
clearing denominators, and (F4) are all polynomial
size in N,s. For example compute each point's image
by T letter applications, accumulate over the
polynomially many points and cells, and use ordinary
binary arithmetic on the polynomial-bit numbers.
Keep the earlier grid rounding for the price updates.
The verifier is **not** printed. Only the successful
word and the cheap level flags of its actual fitted
scores are used. The unknown true spelling passes
even with the single cell since it gives c=mu,
b<=2mu, e<2mu and K0 grows. Thus at every round
we may seek an arbitrary high-energy response, not
an exact spelling. The empty-response rule at b<=0
is unchanged.

This tests the true nonlinear criterion on actual
paths and does not divide its gain by their mass
in any pilot. Its unresolved cost is measured by
minors on **failed** candidates for this price.
The same method applies to other polynomial Boolean
verifiers with a proved witness before searching.
Changing a verifier changes the gate-transcript
minors; all reachable choices of *one* verifier must
be covered when invoking the bound for that choice.

## 5. A grouping example

On two banks of n/2 wires for even n, take l=n^2/4
distinct control-target pairs from the first to the
second bank. Give one optional CNOT slot to each pair,
then repeat the list. An identity endpoint means the
two l-bit option strings are equal: these shears add
their binary coefficient matrices and the coefficients
are independent. Use a verifier with one equality
bit per pair and a binary conjunction on those bits.

The success indicator has rank 2^l at the central
chronological cut. Even the failed-only transcript
can have huge minors there: take a conjunction wire
testing the first l/2 pairs (round down). On both
sides vary those bits freely, fixing the last pair
to disagree. The resulting tagged matrix is identity
of size 2^floor(l/2) and every entry is a failure.
By contrast, first pair corresponding singletons and
then join adjacent groups of pairs. Each node is at
most two time intervals. On a cut of whole pairs,
each conjunction output factors into a function
of the inside and one of the outside, as do the
individual equality bits and the input bits. Hence
the tagged rank is at most the number of wires of
the verifier including the constant. At a singleton
the rank is at most two. The parse search allows
this hierarchy. The example illustrates the distinction
between the certificates; the all-blank word already
solves this particular endpoint, so it is **not** an
example requiring the algorithm to run slowly.

## 6. Scope

For the exact word version choose fixed public ties,
omit blanks and use the Q142 verification and finite
padding conventions, e.g. length 2^floor((1-eta/400)n)
eventually for any fixed rational 0<eta<=1/32. The
same n-wire positive word is then returned on all
equivalent spellings including unequal lengths, with
zero gap even for full outputs given both descriptions
and polynomially many fresh calls. On (F4) success
in every round use the pooled transfer instead.
On unresolved inputs the padded source preserves
correctness only. Generation with any fixed polynomial
caps is bounded poly(N,s); no private source choices
are used for discovery.

**First gap.** Show that some public verifier and
polynomial menu admit successful discovery on every
short endpoint, or convert the explicit obstructing
minors to useful responses without that bound. The
short promise gives existence of an accepted word,
not a bound on these minors. This is not a solution
of unrestricted comparison B.
