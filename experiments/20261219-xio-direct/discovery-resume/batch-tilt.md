# After-draw reciprocal pricing of entire programs

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](batch-tilt-checkpoint.md), [Q175](../log-price.md),
[Q174](../zero-fold.md), [cyclic zero](cyclic-zero.md),
[history identities](history-rewrite.md).
**Unconditional reduction in the price for a batch.**
The reduction is controlled by disagreement of accessible
marginals; it need not suffice on arbitrary reached diagrams.

## 1. Different order of operations

Use the positive-price search of Q175 for every fixed
polynomial bound s in the December [B contract](../plan.md),
N=2^n, standard positive distinct-wire n-bit NCT, chronological
execution order, functions rightmost first. Use internal
blanks to fill T=max(1,s(n)) slots. A genuine word w has
Q_w=P for the public endpoint. As in Q175 take the direct
signed-price exit before trying any changes, and use only
trial layouts permitting this exit and subsequent extraction.
Here M=||A||^2>1/4 is current squared counting mass.

This optimization is **after** the random choices and
**before** retaining a program. It can be applied on top
of a choice of phase radii. It also works without phases.

Draw a batch of m>=2 programs Y_i, m a polynomial power
of two (i.e. a power of two of polynomial size), all
from the current state. The draws can be coupled; e.g.
use a common phase and different fixed rotations. Need
only the following aggregate property for each fixed
genuine w, with h_a(y)=log max(a,|y|):

    E (1/m) sum_i h_g(Y_i(w)) >= h_g(A(w)) - 1/(64J).         (T1)

The small floor g is given below. The ideal statements
of Q174 and (C2) hold at *every* floor. The Y_i here
are already rational realizations to suitable accuracy,
but need not have undergone the permanent storage reset.
Take all their normalized squared masses <=2^H0 with
public polynomial H0>=1 independent of the final accuracy.
No hypothesis on their normalized log price is needed.

After observing the entire batch choose a partition of
the nonzero entries of **each** program into labels j
from a common set of size <=W. Require:

1. For a common label j and each i one can rescale all
   entries with that label by an arbitrary scalar, doing
   this for all labels simultaneously in the permitted
   storage. Zero entries remain zero. The squared masses
   S_ij of the classes divided by M are computable.
2. At every genuine word at which all m programs are
   nonzero the labels agree. There is **no** agreement
   condition on words failing a public record. At a
   genuine word with a zero the condition is unnecessary.

Use certified partitions, not estimates of these conditions.
An example is the actual letter at a chosen site, even
when programs use different orders of the letters.
Section 3 gives several more constructions.

The decisive number for the batch is

    R_* = sum_j (product_i S_ij)^(1/m).                        (T2)

This is not the geometric mean of the total masses.
It is **at most** that mean. Indeed, divide each row by
its total, apply geometric <= arithmetic mean inside
each column, then sum (zero rows are immediate).
For m=2 with nonzero totals r_i and normalized marginals
p_i on the labels, it is exactly

    R_* = sqrt(r_1 r_2) sum_j sqrt(p_1j p_2j)
        <= sqrt(r_1 r_2) (1 - TV(p_1,p_2)^2/2).                (T3)

The inequality follows by Cauchy-Schwarz on the
difference and sum of square roots. The algorithm can
choose the smallest R_* from a polynomial list of
partitions, including the trivial one. Use exact
comparisons of the achieved rational prices, or
approximate the roots with a prescribed small error.

**Claim.** For any rational inverse-polynomial
0<epsilon<=1/16 and delta=2^(-c) as in Q175, one
can return a uniformly chosen, rescaled and reset
program Y satisfying (175.1), and on **each** draw

    log max(delta, ||Y||^2/M)
       <= log max(delta, R_*) + 3 epsilon.                     (T4)

Use H=H0+5 for (175.2). All operations take bounded
poly(N,s) time with polynomial size, bit and precision
caps as below. No new rank is paid if the underlying
partitions admit the indicated rescaling in place.

For comparison, log max(delta,R_*) is bounded above
by the average of log max(delta,r_i). Thus the operation
is also useful when the individual rows would have been
clipped. For example, on nonclipped pairs the extra
decrease before numerical loss is at least TV^2/2
unless clipping intervenes at the output. A sufficient
test for the negative log drift is

    E log max(delta,R_*) <= -2 gamma - 3 epsilon.              (T5)

One may just apply Q175's diagnostics to the **whole**
actual operation, not estimate this last expression.

## 2. Equalization, zeros and bounded tapes

For positive entries in the mass array the ideal
amplitude factor would be

    b_ij = sqrt( (product_k S_kj)^(1/m) / S_ij ).

Then product_i b_ij=1 at each j, and each resulting
program has normalized mass exactly R_*. Conversely
any positive factors with that product have geometric
mean of the new masses >=R_* by the same inequality
as in (T2). This is an exact optimum for fixed labels
without clipping. Choosing the **least** of the
equalized programs instead of a uniform one is not
justified by this argument.

Here are explicit parameters for zeros, rounding, and
the floor. Take W>=1 an a priori bound, and set

    p=ceil(log2(W/(epsilon delta))),  b=m(H0+1+p),
    tau=2^(-b),  L=b+H0+4,  g=2^(-1-m L).

Use the ideal formula on S_ij+tau. The increase of
(T2) is at most W [tau 2^((H0+1)(m-1))]^(1/m)
<=epsilon delta. Indeed every factor is increased by
a ratio at most (s+tau)/s for the smallest entry s>0.
Hence the root increases by at most

    (s+tau)^(1/m) 2^((H0+1)(m-1)/m) tau/(s+tau)
    <= tau^(1/m) 2^((H0+1)(m-1)/m).

For s=0 the same bound follows directly. Each ideal
factor and reciprocal is <=2^((b+H0+1)/2). Approximate
the first m-1 in a column by positive rationals within
a multiplicative exp(epsilon/(8m)) in both directions
and set the last to the exact reciprocal product.
Use rational comparisons of powers and dyadic bisection,
never a test on a floating-point root. Each actual
factor b'_ij lies in [2^(-L),2^L], with squared error
factor <=1+epsilon. Hence on the actual unsmoothed
program every resulting normalized mass is at most

    (1+epsilon)(R_* + epsilon delta).                          (T6)

In particular (T6) holds for a zero mass row and
there is no division by the mass of an actual word.

At a genuine word where all outputs are nonzero use
q_i=log b'_ij with their common j. Otherwise use the
actual log factor on each nonzero and **assign only
in the proof** log factors to zeros to make sum_i q_i=0,
putting the compensating log factor on just one zero.
Always |q_i|<=m L log 2. With f=1/2, in either case

    h_f(exp(q_i) Y_i(w)) >= q_i + h_g(Y_i(w)).

Indeed f>=exp(q_i)g. Sum before averaging over the
batch. If |A(w)|>f then h_g(A(w))=h_f(A(w));
otherwise the output floor suffices on its own.
This proves (175.1) before reset with half the
allowed loss. In particular no truncation of negative
log factors at the incoming floor was used. Requiring
(T1) at g, not merely at 1/2, matters.

Take J from Q175 with the stated H,c,gamma. Couple
the initial raw outputs to their ideal versions to
absolute counting norm error <=g/(64J) per program
for an ideal nondecreasing clipped-log motion; h_g
is 1/g-Lipschitz. This suffices for (T1). All selection
and linear algebra after this draw can be discontinuous:
the product argument works on the rational programs
themselves. The raw polynomial log bound H0 is chosen
first using the normalized factor bounds of Q175 with
room for rounding. Thus no precision parameter enters
its own growth bound.

Reset just the uniformly chosen output to absolute
counting norm error <=min(1/(128J),epsilon delta/2^(H0+6)).
The final h_f costs at most 1/(64J). Since M>1/4,
the normalized norm error is at most twice this
absolute error, and by (T6) the normalized squared
mass increases by <=epsilon delta. This proves
(T4), using (1+epsilon)^2+epsilon<=(1+epsilon)^3
and log(1+x)<=x, and the bound 2^H.
The reset procedure of history rewrite Section 7
applies with the Q175 bound on the running norm.
All exponent sizes above are polynomial. Use fresh
batches for actual steps independently of diagnostic
batches. Any tie and cap rules must be part of the
tested procedure. Q175's stopping and retry argument
then applies with no change.

## 3. Finding labels rather than prescribing them

The following finite-dimensional calculation gives **all**
diagonal multipliers preserving a linear chart, not just
letter indicators. Use one chart S per realized program;
it contains that program and every element is evaluated
with the same width bound. For example fix all tensors
except one matrix table for a grouped input. A basis of S
comes from the elementary replacement entries, deleting
linear dependencies by Hermitian Grams. Keep the explicit
map from basis coordinates to the replacement table.
Use any polynomial list of such charts, one per program
per proposed comparison. Rejection of a chart on a bit
or size cap is harmless; the trivial partition suffices
to define the fallback within the batch.

Write ev(w) for the row of basis values of S. Find a
basis of actual rows ev(w_1),...,ev(w_r). While the
span is not full take a nonzero column in the kernel
of all rows chosen so far, and locate a nonzero entry
of its function by conditional squared mass. Invert
this r by r matrix. In the new coordinates write
ev(w)=sum_k a_k(w) ev(w_k); each a_k belongs to S.
Join k and j when

    sum_w |a_k(w) a_j(w)|^2 > 0.                              (T7)

Thus every nonzero evaluation row uses exactly one
connected component of this graph. All tests are by
constant-fold products and contractions. No enumeration
of the words is required.

The diagonal multipliers taking **all of S** into S
are exactly the arbitrary constants per component,
with no condition at all-zero rows. In fact if the
multiplier is d(w), the induced linear operator on
coefficients has each ev(w) as left eigenvector of
eigenvalue d(w) when nonzero. Expanding in the row
basis forces equality of d(w) with d(w_k) for all
k with a_k(w)!=0. Conversely such equality suffices
by the same expansion. For the actual Y in S, its
part on component C is the explicit program

    Y_C = sum_(k in C) a_k Y(w_k).

Multiplying these parts by arbitrary constants is
one new element of S, **not** a direct sum of the
programs. A possibly finer partition suited only
to the observed output is allowed as well. E.g.
for any prescribed public Boolean partition B_j(w)
of polynomial-width indicators, check each Y B_j in
S separately by solving and testing a zero squared
residual. Use the resulting coefficient vectors.

### Matching components of different realizations

Make a vertex for each nonzero part of each program.
Between two different programs join each pair of parts
unless their product is certified zero on genuine words.
Always allow omission for zero product on all words;
in one order this is just a squared norm. Further
omissions can use the certified annihilator of history
rewrite, or zero product after a necessary record
filter. In unequal orders omit only for a proved identity;
one can simply include uncertain edges. Use the
connected components of this second graph as labels,
coarsening the parts by summation within each program.
If all outputs on a genuine word are nonzero, its
active vertices are a clique, as required. Use only
their actual disjoint-support masses. If a program is
zero it can be retained as zero with no nonempty
vertex. This procedure gives the finest coarsening
subject to the retained equalities, not a claim that
all necessary identities have been found. For m>2 a
pair equality can itself be unnecessary when some
other program is zero.

One can repeat the transformation on a new partition
of the **same realized batch**, possibly after changing
layouts independently. For a fixed polynomial bound k
on the number of such transformations use g=2^(-1-k m L)
and a fixed H0 large enough for the successive pre-reset
normalized mass bounds (at most a constant factor per
step by (T6), independent of L). The log factors add.
Apply (T4) to the last step, and charge the actual
whole procedure in Q175. For polynomial bit complexity
either keep a fixed cap on each new rational chart
and its outputs, skipping any refused step entirely,
or take just one transformation before the reset.
No discontinuous decision may be made on an unrounded
real number.

## 4. Checks and first gap

For two formal words a,b with only a protected, let
the initial squared entries be (1,1) and the two
proposed rows (1,9),(1,1/9). Before equalization their
geometric total is 10/3>2; afterwards the optimal total
is 2, not less than 2. Thus removing a reciprocal
fluctuation by itself need not give strict gain.
Changing 1/9 to 1/36 instead gives 3/2<2 while the
unmodified geometric total remains above 2. Exact
zeros require the bounded version, not a literal
reciprocal of zero. These examples check the price
algebra only. In particular at a single label (T2)
is just the geometric mean.

**First gap:** no proof that an available public motion
produces enough *accessible* disagreement, after paying
for its own mass and clipping, at every reached state.
The label algorithm can return one component, and
disagreement alone does not ensure (T5). No unrestricted
comparison B conclusion follows.
