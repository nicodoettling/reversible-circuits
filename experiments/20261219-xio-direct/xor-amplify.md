# Q49. Vanishing computational change suffices for the XOR switch

20 December 2026. **Author proof of a sufficient reduction.**
[December B](plan.md), N=2^n, any fixed polynomial word bound;
all conventions of [Q48](xor-translation.md). This replaces the
negligible comparison in Q48 by an *arbitrarily slowly vanishing*
computational comparison at every nonuniform poly(N) size. It
does not require a statistical bound, a simulator for a program,
or pointwise guarantees on any key or auxiliary value. It still
needs an actual short publisher and proof of this weak comparison.
This is not a new assumption. The ordinary local generator and
the independent downstream inputs remain as for Q48.

The argument combines the sharing and expansion of
[Q14](vanishing-cover.md), the computational parity argument of
[the transfer construction](review-q9-q11/parity.md) Section 2,
and a graph of independent pads. The graph permits both a large
connected set after deletions and many mutually independent
party inputs in a large subset. A complete graph gives the
first property but does not give the second argument below.

## 1. Single comparison

Keep a,b,h,I,J,E,M,k,R,eta of Q48. Write H0 for **Q48's**
generator (48.3). This time F does NOT mean the raw garbling.
For an arbitrary fixed public M-bit vector A, put

    v=(key,mode),   F_A(v)=H0(key) + mode A.                     (49.0)

This is exactly the bit table to publish in Q48. At each address
it reads a constant number of specified private input bits, with
binary degree bounded by a fixed d>=1. The proof below applies
to any such fixed public templates with |v|<=k poly(n).
Here the same A is shared over the I rows at this invocation.
For large n take

    m=ceil(log2(n+1)), P=2^m-1, t=floor((P-1)/d),
    l=floor(t/4),      D=1024 d^2.

Use the binary extension field of size P+1 in a fixed polynomial
basis as in Q14; pi selects the constant coefficient. Lift F_A
by its coordinatewise multilinear expressions to this field,
denoting the vector by F*. Use this **one** generator for all
inner calls at this A:

    H(V,u_1,...,u_(2D)) =
        pi(F*(V)) + sum_{j=1}^{2D} R(u_j).                        (49.1)

Inputs are independent uniform field elements for each coordinate
of V, and 2D independent uniform k-bit strings. K=m |v|+2Dk
bits, at most k poly(n) eventually. Each bit uses O(log n)
selected input bits, with public polynomial-size templates of
depth O(log n): field products have fixed arity and each output
coordinate sums polynomially many bit products. The R's have
fixed locality. One fresh pad proves ordinary generator gap
<=eta as in Q48. No related-key security is used.

Seek the **same program format** as Q48 and some fixed saving
gamma>0. Allow as public controls A at the addressed position as
well as the fixed templates, W and the Q48 preprocessing. Both
requirements below must hold uniformly in the public parameter
A fixed **before** drawing the challenge seeds:

* Under independent uniform K-bit s,s', put W=H(s)+H(s').
  Given s,s',W, the full publications Pub(W,s,0) and
  Pub(W,s',1) must have gap beta=o(1) at every nonuniform
  poly(N) size. This is a joint experiment, not an expectation
  of worst tests chosen separately for every pair.
* For every fixed address, under independent uniform s,W and
  ordinary coins, error on H(s) of Pub(W,s,0) is at most 1/(4P).
  No marked utility guarantee.

The first requirement is substantially weaker in rate than the
one in Q48, at the price of changing H and the utility tolerance.
Ordinary evaluation uses only k poly(n) whole-product letters
by the public selector argument. This is not a construction
achieving both requirements.

## 2. A fixed graph

On P vertices use D derangements, each giving an edge from a
vertex to its image. Keep distinct edge instances, including
opposite directions. Ignore orientation for connectivity.
Require an edge between any two disjoint l-sets. There are
<3^P ordered pairs. For a uniform permutation the probability
of no directed edge from one to the other is at most
(1-l/P)^l <= exp(-l^2/P). A uniform derangement costs a factor
at most 3 since the alternating partial sums for derangement
probability are >=1/3 at sizes >=2. For large n, l>=P/(5d), so

    3^P [3 exp(-l^2/P)]^D < 1.

There is a deterministic bounded poly(N) choice. For example,
in D independent uniform **derangements** minimize the expected
number of ordered disjoint pairs not hit in the indicated
direction. Fix images in order by conditional expectations.
The number of permitted completions of one permutation given
specified images and a forbidden rectangle, with loops also
forbidden, is computed by subset DP on remaining columns: in
row order choose one unused allowed column. Use the same DP
without the rectangle for the denominator. This costs poly(P)
times 2^P per count and polynomial bit sizes in P; sum over
<=3^P pairs, multiply across the D independent permutations.
Never choose a zero denominator. The final count is zero.
The number 2^O(P) is polynomial in N. Use public deterministic
ties.

Deleting any U of size <=l leaves a component whose complement
in the original graph has size <=t. If the largest component
has size >=l, fewer than l residual vertices are outside it.
Otherwise accumulate whole components to size in [l,2l);
at least l residual vertices remain, impossible. Also every set
of >l vertices contains an independent subset of size

    r = floor(l/(2D+1)) = Omega(n),    r<=t,                       (49.2)

by greedy selection. The implicit constants are fixed. Every
vertex has 2D distinct incident edge occurrences. Assign their
seed positions in a fixed order.

## 3. Sharing

In each repetition choose degree <=t independent Shamir polynomials
with constant terms the bits of v=(z,x), one polynomial per bit,
over the field of Section 1. At each nonzero field point a take
the evaluation V_a. Give each edge an independent k-bit seed;
the private key s_a is V_a and its 2D incident seeds. For each
fixed v, the V_a on any <=t points are independent uniform by
the Vandermonde argument. On an independent set of <=t vertices
the **entire** keys s_a are independent uniform. For any one
party the same uniformity holds conditional on v.

The vector Y_a=H(s_a) has total XOR F_A(v). Indeed each lifted
coordinate has degree at most dt<=P-1 in the sharing variable,
so summing evaluations on nonzero field points retains its
constant term. This follows by scaling the sum of each positive
power by a field element whose power is not one (a polynomial
of degree <P cannot vanish at all P points). In characteristic
two P is odd; pi fixes binary constants. Every edge cancels.

Use L=2n^2+1 repetitions on the same v with fresh independent
shares, public W and publisher coins, with columns shared across
rows for each occurrence as in Q48. Error per address of the
honest XOR is <=1/4 conditional on v after averaging all these
coins. Majority has error exp(-Omega(n^2)). No verification or
fallback is needed inside this step. We compare any two fixed
v,v' with F_A(v)=F_A(v') exactly, **one repetition at a time**.
Other repetitions can be regenerated directly from v or v'.
This equality, not just privacy of a random garbling, is essential:
expanding signed products over all PL parties at once would not
give the polynomial loss needed below.

For the comparison of one repetition, program its P public
columns by W_a=Y_a+H(s'_a), with independent fresh s'_a, at
cost P eta as in Q48. Do not immediately switch all keys.

## 4. The two parts of a signed expansion

Include each programmed W_a in its corresponding record. With
the base keys and fresh s'_a fixed, write R_a for the law of
the original publication on s_a,0, and S_a for that on s'_a,1.
Conditional on these data and W's, publication coins are independent.
For a fixed test, expand the conditional law as the signed sum

    product_a R_a =
        sum_{U subset [P]} product_{a in U} (R_a-S_a)
                               product_{a outside U} S_a.         (49.3)

Average over the data *after* this algebraic identity. Conditional
comparisons on fixed key pairs are not used. All columns are
available to contextual postprocessing; there is no advice fixed
as a function of challenge keys. In particular every other row can
use the W values in the records.

**Small U, size <=l.** Expand its differences as <=2^|U| signed
ordinary terms. For any one term, let B be a largest component
remaining after deleting U, C its complement in the original graph.
Then U is contained in C and |C|<=t. Retain the shares V_a for
C and every edge seed touching C. These data have exactly the
same law for v and v', by Vandermonde uniformity and independence
of the edges. They determine all Y_a and original keys on C.

On B, original keys are no longer used as issuer inputs in
this term. Replace each R(u) on an edge internal to B by an
independent uniform M-bit string in both places, at total cost
<=DP eta. Its seed is not needed for any retained datum. The
resulting Y on B is uniform conditional just on the XOR

    F_A(v) + sum_{a in C} Y_a,

by the connected graph incidence argument of Q48. This assertion
holds even given every retained share, including all boundary
seeds; there is no claim that the original shares on B are
independent. Thus the unchanged, ordinary term can equally be
generated for v' at additional cost <=DP eta. All fresh s' keys
and W's are generated from these Y's. The total small-U loss is
<=2 DP 3^P eta.

**Large U, size >l.** Fix an independent subset T of r vertices
from U as in (49.2). Expand just the differences outside T,
leaving at most 2^(|U|-r) signed products. For one product
the r inputs s_a on T are independent uniform K-bit strings.
Their fresh s'_a and issuer coins are independent too. Give the
test of their records the two labeled keys and W_a **in addition**
to each challenge program. Use a hidden sign per record to choose
R_a or S_a. This is precisely r independent copies of the
comparison in Section 1.

All the other factors are simulatable in bounded poly(N) given
these r labeled pairs and v, **without the signs**. For every
input coordinate sample a uniform polynomial of degree <=t with
the specified constant and the r specified evaluations: choose
coefficients of degrees r+1 through t freely, then use the
invertible Vandermonde system on degrees 1 through r. Set incident
seeds from the given keys, with no conflict by independence of
the vertex set, and sample all remaining edge seeds freely.
This gives the exact conditional law. For every other vertex
sample its fresh key and use its programmed column and already
fixed choice of issuer branch. In particular conditioning on
the r ordinary keys does **not** condition any challenge sign.
Neither step asks for a seed corresponding to a supplied output.

For any fixed integer c>0 the computational parity argument of
Section 5 bounds the absolute contribution of this product by

    2^r (beta^r + r N^(-c)).

The factor 2^r accounts for expanding differences rather than
averaging over fair signs. This applies separately to v and v'.
Summing also over U gives the sufficient total bound
2 3^P (beta^r + r N^(-c)) for large U.

## 5. Why computational error can be powered here

For completeness, take the test in signed form f in [-1,1].
Sample the r independent challenge records using fair signs
sigma_i and average f times their product. Bound the absolute
signed expectation on every suffix of j records for **every
fixed prefix string** by A_j, starting at A_0=1. At the next
record x, the signed expectation g(x) over the remaining j-1
records is bounded by A_(j-1). It can be estimated to expected
absolute error N^(-c) using ceil(N^(2c)) independent suffixes,
evaluating the original test with their signs. This is possible
because these are ordinary independent paired experiments and
the context is generated conditional on their keys as above.

Clip to the bounding interval and normalize by its radius. For a
signed bounded test h of the next record, the absolute expectation
of sigma h is <=beta: write (1+h)/2 as an average of threshold
tests. These tests can use hardwired thresholds and fixed extra
coins by averaging, including when the size bound is nonuniform.
The clipped estimate has only polynomially many representable
rational values, so no algorithm computing an exact real-valued
bound is needed. Take A_j=beta A_(j-1)+N^(-c), with a zero
radius handled directly. Thus A_r<=beta^r+r N^(-c).
The signed calculation for a Boolean test gains a factor 1/2
when r>0, which we dropped in Section 4. The auxiliary tests
use copies of the **original** conditional simulation only,
not iterated estimates of estimates. For each c this enlarges
the nonuniform size by a polynomial factor in N. This is the
reason one needs beta=o(1) at every polynomial size, and not a
power of an unspecified gap for dependent observations.

## 6. Composition and rates

A bound per Q48 publication, including all L repetitions, is

    L [2P eta + 2 3^P (DP eta + beta^r + r N^(-c))].              (49.4)

Here beta is taken at the size needed for c and the final test.
Since P<2(n+1), 3^P is polynomial in N. Since r=Omega(n), any
beta=o(1) gives beta^r=2^(-omega(n)). For each desired power
choose c large enough to absorb all fixed polynomial losses.
The compiler is independent of c. Thus (49.4) is negligible in
N. This is not a reduction to a fixed nonvanishing comparison
gap. The loss of 3^P matters.

Apply this to Q48 with the outer public column named A to avoid
confusing it with the inner W's. At the Q48 programmed pair
A=H0(key)+H0(key'), the inputs v=(key,0) and v'=(key',1)
have exactly the same table (49.0). Both inputs are available
for the Q48 test. For each fixed pair all other outer context
may be simulated by this test; the Q49 gap is uniform over
public A and the two inputs. At ordinary A, Q49's utility is
pointwise even in v, negligible after majority. Q48 uses only
a constant number of parties per repetition, independent of
the P here.

There is one interface detail. The inside W's and any public
columns computed from them must be **shared across outer rows**
for the corresponding party and repetition. For each outer A
draw the whole list of inner W's before issuing those rows.
Treat them as part of the one Q48 publication at a selected
row for the comparison, regenerating all other rows from them.
In Q48 Section 4 step 1 these W's are independent of the two
outer keys; in step 2 the reduction receives them with the inner
challenge and regenerates the other rows. At the end of that
step they again have their ordinary law. Steps 3-4 can reproduce
all marked invocations from their marked keys, the outer A's,
and these independent public coins. No guarantee conditional on
a particular realization of inner W's is needed. All repetitions
and different outer party indices have separate columns.

Assemble the whole-product XOR and majority above the P L inner
lists using depth O(log n), retaining one-bit controls on the
address or public columns available at that address. The number
of controls grows by a polynomial in n times 2^o(n). Their
preprocessing must be bounded by poly(N), including for all
inner and outer invocations. Thus replacing Pub in Q48 costs
only a 2^o(n) factor before its packing. The scalar length is
still 2^(h-gamma b+o(n)), and every fixed SC saving <gamma/2
still works. Whole-product verification, fresh-call losses,
unequal source lengths, and the remaining array and outer inputs
are exactly as in Q48. In particular this is a constructive
implication, **not** a proof of (49.1)'s publication requirements.
