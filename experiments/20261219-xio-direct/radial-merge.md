# Q173. A random strength for merging two blocks

21 December 2026 on 146675c with the direct drafts.
[Tail merge](discovery-resume/tail-merge.md) Section 2,
[log projection](log-projection.md), [price and clipping](
biased-tangent.md), [contract](plan.md). **Unconditional
improvement of the storage step.** For relative squared
tail mass e the price here is 1+O(sqrt(e) log(2/e)),
rather than 1+O(e^(1/4)). The merge works even at retained
width one. It need not preserve matrix means. No uniform
bound on the needed tails is proved.

## 1. Corner averaging at a random radius

Let X=C+L R+U V=C+H+E at a bond, with an arbitrary protected
part C and head and tail of widths k and at most k, k>=1.
Pad the latter to k. The capital letters are matrix factors
of two parts of the stored function at that cut. The
protected part has its own cost. For an integer m>=2,
a power of two, choose an index j uniformly in 1,...,m.
Put

    i=min(j,m-1),       p=i/(m-i),        s=m/(m-1).

Take independent uniform circle variables z,w, independent
of p, and at that bond write through just k unprotected
coordinates

    Y=s [ C + (L + a z U)(R + b w V) ],        a b = p,        (173.1)

with a,b positive and allowed to depend on p. For
h(v)=log max(f,|v|) and any f>0, at every individual entry

    E h(Y) >= h(X).                                            (173.2)

**Proof.** At a fixed entry put A=|(C+H)_ij| and
B=|E_ij|. For fixed p the two circle means are at least
the clipped log of either s A or s p B, by the constant
and opposite corner argument of tail merge. For the latter
replace (z,w) by their inverses and multiply by zw, which
does not change the distribution of magnitudes. Thus
it suffices to control the average log of max(A,p B).
The case A=B=0 is immediate.

For t uniform in (0,1) and P=t/(1-t),

    E log max(A,P B) = log(A+B).                              (173.3)

Indeed the crossing is t=A/(A+B); integrate log t minus
log(1-t) on its upper interval. This also covers a zero
coefficient by taking the endpoint of that interval. Couple
the fair index by j=ceil(m t). Before t=1-1/m the rounded
p is at least P. Thereafter the log loss is at most
log(P/(m-1)); its integral on that interval is
log(m/(m-1)), exactly the charge supplied by log s.
Clipping can only increase the integrand, and also gives
the independent lower bound log f. Now |X_ij|<=A+B. This
proves (173.2) with no assumption that the two blocks
are orthogonal or that they have the same phase.

The same gain holds with a protected C canceling H exactly.
The random p is common to the entire bond. No step selects
it by the unknown true entry. The two independent circle
variables need not be shared between different bonds.

## 2. Price, including bounded coins

For fixed p and any chosen scalings, the conditional mass is

    s^2 [ ||C+H||^2 + p^2 ||E||^2
             + a^2 ||U R||^2 + b^2 ||L V||^2 ].                (173.4)

This is the actual squared counting norm in expectation,
by averaging the four distinct monomials. The two elementary
estimates for the bounded radius are

    E p = sum_(j=1)^(m-1) 1/j <= 1+log m,
    E p^2 <= 3m.

For the first sum use p=m/(m-i)-1, with the largest index
repeated. For the second, sum m/(m-i)^2 over the unrepeated
indices and add at most m for the repeat; the full inverse
square sum is at most two by integral comparison. Evaluate
the estimates without a loop of m iterations: log2 m is
a bit bound, and m itself may be exponential.

For a concrete rational rule let F1=||U R||^2 and
F2=||L V||^2. If both are positive take a power of two
a in the interval [a0,2a0), a0^4=p^2 F2/F1, and b=p/a.
Then the last two terms in (173.4) sum to at most
5 p sqrt(F1 F2). A vanishing mixed product can instead
use a scaling making the other term arbitrarily small
with polynomially many bits at any specified inverse
dyadic tolerance. If both vanish use a=1. The proof
only uses the *upper bound* on this expectation; never
infer E Y=X from the clipped-log comparison.

Here is a version with no exceptional scaling rule.
Choose nearly orthogonal **coordinates** as follows:
take orthogonal columns of L and of U with norms in
[1,2), using the rational Gram procedure of Q169 and
padding with zeros. Apply one common cyclic shift to
the columns of U and rows of V. One of the k shifts has

    F1/r0 + F2 r0 <= 4 (||H||^2/r0 + ||E||^2 r0)

for any fixed positive rational r0, by averaging along
the orthogonal columns, as in tail merge (B9). When
H,E are nonzero use a dyadic r0 in
[||H||/||E||,2||H||/||E||). Choose a^2 in
[p/(2 r0),2 p/r0] using a power of two and b=p/a.
These choices give a cross price at most
24 p ||H|| ||E||. If H=0 use the tail factors instead
of the zero head, with no compression to do. At E=0
keep the head. All these changes of basis use the
available factors on their respective sides; the
operations at this bond do not require a separate
decision on every entry.

Suppose C+H and E are orthogonal in the counting inner
product, ||H||<=||X|| and e=||E||^2/||X||^2>0. Choose
m the smallest power of two >=max(2,1/sqrt(e)), so
1/m<=sqrt(e) and m<=2/sqrt(e). Then

    E ||Y||^2 / ||X||^2
      <= s^2 [ 1-e + 3m e + 24(1+log m)sqrt(e) ]
      <= 1 + 128 sqrt(e) (1+log(2/sqrt(e))).                   (173.5)

For the second inequality use s^2<=4,
s^2-1=(2m-1)/(m-1)^2<=6/m for m>=2 and
3 m e<=6 sqrt(e). The expressions involving roots and
logarithms are descriptive. A rational test can use the
dyadics above, 1+log2 m, and a rational upper approximation
to each product of norms, or directly use
4 (||H||^2/r0 + ||E||^2 r0) with the factor 2p.

## 3. What is required to use the saving

One may first use the marked or tangent trial from Q170,
Q171 or Q172, then conditionally merge blocks. For each
step test (173.4) in expectation by the bounds above on
the actual incoming data. For example, with initial
gain gamma in (0,1/4], it suffices to have deterministic
conditional multipliers 1+c_t at all merges with
sum_t c_t<=gamma/4. The total price is at most
(1-gamma) exp(gamma/4) <= 1-gamma/2. If the decisions
are adaptive one needs a bound on **every** branch, or
an explicit calculation controlling the bad branches.
It is not legitimate to inspect the outcomes of a
proposed random update and discard the expensive ones
while retaining its unconditional log guarantee. An
alternative is a predetermined single-bond move on a
deterministic trial with a directly computed price.

The finite radius uses just log2 m fair bits. Positive
nonzero rational norms of polynomial bit size give
log2 m polynomially bounded. Use the independent circle
discretization and rank-preserving evaluation of Q172
Section 5, with a bound on the actual dyadic factors
and their inverses. For preplanned independent bonds,
all factor bit bounds can be fixed before sampling.
Reset the realized whole product at the passing tolerance
as there; reset and price intermediate products explicitly
if recomputing bases adaptively. No enumeration of the
largest radius is needed. The cost is search work, not
a change to the n-wire output circuit.

If a linear pencil of correction magnitude r has tail
norm O(r), (173.5) gives an O(r log(1/r)) charge, still
not automatically smaller than an order-r mass gain.
The outstanding issue is how to budget that charge on
arbitrary prescribed P, or to avoid such merges. Nothing
here supplies a new computational assumption or an
unrestricted comparison.

## 4. Checks

Python 3.14.4, standard library, deterministic inputs,
from the root at 146675c with the drafts:

    python3 -B experiments/20261219-xio-direct/check_radial_merge.py

[Record](radial-merge-results.json): 8,190 radius entries,
2,187 second moment identities and 256 tail inequalities.
The finite signs in the cost check are for second moments
only. [Q174](zero-fold.md) treats the stronger condition
that a whole auxiliary product vanishes on genuine words:
it can avoid the radius altogether in that case.
