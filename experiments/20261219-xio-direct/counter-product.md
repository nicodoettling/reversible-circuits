# Q54. A two-sign comparison with correlated public records

20 December 2026. **Author proof.** A positive comparison lemma for
[December B](plan.md), used by [Q55](counter-recursion.md).
This is a distributional calculation for two calls of a proposed
publisher. It makes no cryptographic assumption. It extends
the independent-record estimate in [the parity note](review-q9-q11/parity.md).
The dependence allowed here is important because two publications
inside one array share the same parent data.

## 1. Conditional product lemma

Let (X,Y) be a pair of finite records, with a sign S attached to X
and a sign T attached to Y. The signs are **not** contained as
separate fields of the visible records. For specificity, first
draw a correlated pair of visible public labels (A,B). At X, draw
an independent fair S and all remaining visible fields from a
channel depending only on A,S. Independently given the labels,
do the same at Y with a fresh fair T. Labels have bounded-time
conditional samplers in both directions. All extra context inside
a test must be generable given X,Y without the two signs.
In particular one can draw a fresh (Y,T) conditional on X
and a fresh (X,S) conditional on Y.

Assume that for every [0,1]-valued function f of A,

    E_B | E[f(A)|B] - E f(A) | <= rho.                              (54.1)

This is about the distribution of public labels, with no bound
on the complexity of f. Suppose each individual call has signed
expectation <=b in absolute value against the required sizes of
[-1,1]-valued tests on its visible record. For the usual two
modes and a fair sign, this is precisely a bound b on the
difference of Boolean acceptance probabilities between modes:
write a signed test as twice the Boolean test minus one and
take mixtures. There is no bound conditional on a specific label.

Then for a [-1,1]-valued test D on the pair, with independent
extra context randomness, at any integer proof budget Q>=1,

    |E S T D(X,Y)| <= b^2 + 4 rho + 2/(Q+1) + 2/sqrt(Q).            (54.2)

The single-record tests need O((Q+1)^2) copies of the given
test and the bounded auxiliary samplers, plus polynomial-size
counters and comparisons. This is a linear dependence on the
size of the given circuit. One can take D sign-valued by mixtures.

### Proof

Put g(x)=E[T D(x,Y)|X=x]. Given x, average Q fresh independent
signed conditional trials to obtain ghat. The conditional expected
absolute error is <=1/sqrt(Q) by variance. In this calculation
use fresh contexts for every trial. No knowledge of S is needed.

First consider an event H determined by X and new coins alone,
computable with the cost of one such estimate. Put p=Pr(H),
h(y)=Pr(H|Y=y). The conditional independence of the two channels
and (54.1) give E|h(Y)-p|<=rho: average the event over its coins
and the entire X channel given A. Put
s(y)=E[D(X,y)|Y=y,H], zero if h(y)=0. Given Y alone one can draw
up to Q fresh X records conditional on Y and take the first
satisfying H, testing with D; return zero if none succeeds.
Its conditional mean is s(y)(1-(1-h(y))^Q), also conditional
on T. Hence

    |E[1_H T D]| <= p b + 2 rho + 1/(Q+1).                         (54.3)

Indeed the desired conditional weight is h, and replacing it by
p(1-(1-h)^Q) costs at most 2|h-p|+h(1-h)^Q pointwise.
The last term is <=1/(Q+1). The sampler does not need to know p
or evaluate h. It is not unbounded rejection sampling.

Apply (54.3) to H={ghat>b} and H={ghat< -b}, negating D in
the second bound without changing how ghat was formed. Use
an independent conditional Y,T for the D outside the event.
Subtract p b in each bound and use the exact estimate

    E[(|ghat|-b)_+] <= 4 rho + 2/(Q+1) + E|ghat-g|.

To see it, on the two disjoint events use the **same** ghat in
sign*ghat-b and replace just that occurrence of ghat by g.
For the remaining event indicators use (54.3). This requires
only one estimation error over the union of the events.

Finally approximate E S g(X) by E S ghat at cost <=1/sqrt(Q).
Clip ghat to [-b,b]. The discarded expectation has magnitude
at most the last displayed excess bound. On the retained part
a single X test has signed expectation at most b^2 by scaling
its range. This proves (54.2), including b=0 by the zero clip.
For nonuniform circuits the comparisons against b are thresholds
on integer counts. The clipped function divided by b, when b>0,
is a mixture of threshold signs on that finite grid. There is
no algorithm for evaluating a security gap inside a test. Hardwire
the needed thresholds, coin strings or other auxiliary inputs by
averaging. The nested search in (54.3) uses only Q estimates of
the original pair test, not of a recursively defined estimator.

For a product of two **differences** of channel laws evaluated
by a Boolean test, the factor multiplying (54.2) is at most two:
the four signed terms are four times the fair-sign expectation
for the Boolean test, and converting that test to a sign gives
a factor of one half since E S T=0. Either orientation can be
reversed.

## 2. A public distribution with exactly samplable conditionals

Let R=Z/2^v Z, v>=1, and let A0 be a uniform L by d matrix.
To draw a visible label A, choose S0 uniform of size 3d by d
and X0 uniform of size L by 3d independently. Use

    U=[I_d ; S0],              A=[A0-X0 S0 | X0].                  (54.4)

Then A U=A0. The label is A, not S0. Sample B from the same
A0 with independent S1,X1. A and B have uniform marginals.
Given A, sample S0 independently uniform, set A0=A U and
draw B as above. Conversely use the symmetric sampler. Given
both challenges through a joint draw, the data S0,S1 are
required in the simulation. The next paragraph details what
is needed here: exact conditional sampling of *these extra
fields* from two bare matrices is **not** required.

For labels A,B drawn this way (54.1) holds with
rho=2^(-2d). Indeed for any centered b0(A0), averaging b0(AU)
over independent S0 at fixed A gives an operator with squared
L2 norm at most 2^(-2d) times E b0^2. Expand using two
independent S0,S0'. The columns of [U|U'] are independent
modulo two except with probability <=2^(-2d), by union bound
over nonzero binary combinations of the d columns of S0-S0'.
A full minor mod two is invertible over R; on success the
two projected matrices are independent uniform, and on the
exception each is still uniform. Apply Cauchy-Schwarz.
The reverse conditional expectation has the same operator
norm by transposition in the probability inner products.
The two-label conditional expectation on centered functions
is the composition through A0, of norm <=2^(-2d).
The L1 bound follows. This is the [Q19](phase.md) projection
argument applied twice.

**Joint edge context.** The proof of Section 1 still works with
a public edge label E (here A0,S0,S1 and any other data) used
by D, jointly drawn with A,B. The two private channels must
still depend only on their own visible labels and signs.
One needs only samplers for (E,B) given A and (E,A) given B,
both just given above. In computing ghat or in the conditional
trials for (54.3), draw the entire incident edge with the
opposite label. In (54.3), H must use independent fresh edges
from X, not the edge already connecting X to the current Y.
All formulas then hold with D evaluated on the genuine joint
edge; in s(y) integrate over that edge as well. This does not
assume an efficient conditional draw of E given both endpoints,
nor do we include E in the one-record advantage.

[An independent check](binary-route/counters.md) Section 1
improves 4 rho+2/(Q+1) in (54.2) to rho+1/(Q+1) using one
absolute-value event. We retain the weaker bound below.

For later use the same one-channel
V=[A0 | z0] uniform (one extra column) and

    G=[A | z0+A r],        T0 = [ U  -r ]
                                  [ 0   1 ] ,

with r independent uniform of length 4d. Then G T0=V, G is
uniform independent of T0, and the same squared-norm bound
is <=2^(1-2d): in addition to the d difference columns there
is one extra independent uniform difference in the lower
3d rows after eliminating the top d rows. Thus for any [0,1]
observable F on G, the conditional mean given V has variance
<=2^(1-2d). This statement is about a fresh lift at each
trial, not a guarantee for every chosen V.
