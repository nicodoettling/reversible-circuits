# Q58. Comparing a fixed number of public calls by independent erasures

20 December 2026. **Author proof.** A positive comparison tool for
[Q59](erasure-counters.md), independent of any cryptographic premise.
It uses the common-parent labels of [Q54](counter-product.md), but
allows any fixed number of modes and a single-call gap close to one.
The statement is about the expectations of one test at a time,
not a public algorithm for simulating a publication.

## 1. Statement

Fix a **constant** m. Draw a public root A. Independently given A,
draw m edges (T_i,X_i), with T_i the edge decorations and X_i
the child label. Conditional on the labels and on a fixed string
b in {0,1}^m, draw the remaining child fields independently, each
from the channel at its own X_i in mode b_i. Write Z_i for this
record including X_i, not A or T_i. The observer D sees the whole
draw including A and every edge, and may use extra independent coins
and postprocessing, but does not get b as a separate field.

Assume bounded samplers both for a fresh edge given A and for
(A,T_i) given X_i, and for each channel in either mode given X_i.
For all functions f from child labels to [0,1] assume

    E_A | E[f(X_i) | A] - E f(X_i) | <= rho.                       (58.1)

For Q54's (54.4) one can use rho=2^(-d) by the one-edge
conditional expectation norm, also with a fresh XOR permutation
in the edge. For each i, tests on **Z_i alone** under its marginal
label law have acceptance gap at most beta in [0,1] between modes
at the enlarged sizes specified below. There is no pointwise
promise at fixed A, T_i or X_i.

Let E_beta(b) independently reveal each bit with probability beta,
otherwise returning a special blank at that position. For every
Boolean test D of size S there is a function g_D into [0,1] with

    | Pr[D accepts | mode vector b] - E g_D(E_beta(b)) | <= eps     (58.2)

for **all** b simultaneously. Here 0<eps<=1. It suffices that
rho<=1/poly_m(1/eps) for a sufficiently large polynomial and that
the individual gaps hold up to size

    poly_m(1/eps) ( S + A_cost + 1 ),

where A_cost includes bounded auxiliary sampling and field lengths.
These are nonuniform circuit sizes, linear in the original size plus
cost. The function g_D need not be efficiently computable. In
particular, weighted mixtures of mode vectors may be compared by
the ordinary variation distance of the corresponding erasure laws,
plus 2 eps. No simultaneous simulation claim for different D is
needed. All independent flags that flip the mode conventions can be
fixed first and averaged back.

## 2. First-record categories

Induct on m, the empty case using the constant acceptance probability.
At a given first record z, define the vector v(z) of conditional
acceptance probabilities for the 2^(m-1) settings of the other bits.
The conditional draw of everything else uses X_1 alone: draw a
fresh incident root and decoration given the label, then the
remaining edges and records. In particular there is no need to
know the mode producing z. Use this same definition even when z
has positive probability in just one mode.

Choose a dyadic mesh lambda in (eps/128,eps/64]. With r=2^(m-1)
put R=(1+1/lambda)^r, eta=lambda/R, zeta=lambda eta.
Estimate each coordinate with ceil(r/(zeta lambda^2)) fresh
Bernoulli trials and round to the grid. The resulting category C
is a randomized function of z alone. Conditional on any z, its
grid vector differs from v(z) in sup norm by at most 2 lambda
except with probability at most zeta, by variance and union.
Crucially use **new edges** for this procedure, independent of
the draw on which the original D is being evaluated, given z.

Write p_s(c)=Pr[C=c | b_1=s]. Every subset predicate on this
finite grid can be hardwired at polynomial cost in 1/eps for
fixed m. The single-record bound thus gives

    TV(p_0,p_1) <= beta.

Randomized tests are allowed by averaging over their coins. The
category can therefore be generated in law from the first erasure
alone. Allocate a common submeasure of mass 1-beta from the
pointwise minimum of p_0 and p_1. On a blank use this submeasure
normalized, and on a revealed s use the remaining mass of p_s
normalized by beta. Omit unused zero-mass cases. This construction
is for the existence of g_D only.

## 3. Continuing without learning the first bit

Discard categories with p=max_s p_s(c)<eta, giving them test
value zero; their union has probability at most R eta in either
mode. For each remaining c, fix a maximizing s as advice. For
each string of remaining modes we want the c-coordinate prediction
for that string, up to small error, **without** access to b_1.

Define a test D_c of the remaining joint experiment. At its actual
root A, try Q=ceil(1/(lambda eta)) independent first edges and
channels in the advised mode s. In each trial run the fresh category
procedure. On the first occurrence of c use that actual edge and
record with the remaining experiment in D. Return zero if no trial
succeeds. The remaining records are not used in the category trials.

Let h(A)=Pr[C=c | A,s]. Then E|h-p|<=rho by (58.1), since the
category is computed from Z_1 and fresh coins alone. The conditional
acceptance mean of D given A,c,s at the remaining modes is a number
in [0,1], taken as zero when h=0. For the conditional expectation
given c,s it receives weight h/p against the original root law.
In D_c the weight is 1-(1-h)^Q. The mean absolute discrepancy
is at most

    (rho + 1/(Q+1)) / p,

since |h-p(1-(1-h)^Q)| <= |h-p| + h(1-h)^Q. Thus if
rho<=lambda eta this costs at most 2 lambda. This is bounded
sampling, not an instruction to draw from an exact posterior.

Under the advised mode conditional on c the coordinate of v has
mean within 2 lambda+zeta/p of the grid value, by the estimation
bound and conditional independence of the fresh category coins.
Consequently D_c predicts that grid value within 5 lambda,
uniformly in the remaining modes. The original unconditional
expectation in **either** first mode was within 2 lambda+zeta
of its mean grid prediction before discarding rare categories.
No comparison conditional on a rare category in the original
mode has been used.

Apply induction with eps/2 to each D_c on the remaining m-1
records. Draw the category from the first erasure in law as in
Section 2 and use its inductive test on the independent remaining
erasures, taking the expectation over the category coins. This
is a single g_D independent of b, and the total error is at most

    2 lambda+zeta + R eta + 5 lambda + eps/2 <= eps.

Take the minimum rho allowance over the m stages. All grids and
numbers of trials are polynomial in 1/eps for fixed m. At each
stage both a subset test and a continuation test use only a
polynomial number of copies of the given circuit and the bounded
samplers, with polynomial additional arithmetic. Iterating m
times preserves the stated **linear** size dependence. Each
continuation can have its own advice. No circuit is required to
compute a posterior probability, a maximum over tests, or g_D.

**Scope.** The proof does not give a dimension-free bound when
m grows. It also does not replace the label condition with a
claim that the public edges are hidden. The observer sees them;
only the single-record experiment excludes them. The case beta=0
uses just the common law; beta=1 is immediate by revealing all
bits.
