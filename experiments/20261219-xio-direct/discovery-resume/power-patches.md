# Local coincidences at distinct terminal powers suffice in combination

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](power-patches-checkpoint.md), [Q181](
../corrected-read.md), [audit](q181-audit.md),
[Q178](../span-noise.md), [visits](visit-module.md).
**Unconditional finite composition and column generation.
Whether the needed coincidences can always be induced
within the price is open.** No new input assumption.

## 1. Partial reads

Use the Q181 scalar with N=2^n, M=2^h, n/4<=h<=n-3,
q=2^ell and the full [December B](../plan.md)
positive distinct-wire n-bit NCT target, fixed polynomial
source bound, rightmost gate first. This changes only
the publicly scheduled expressions and which base
coefficient the active issuer uses. Y0 is an integer
binary public matrix on both positions, including the
ordinary top reads and the constant one. In Section 4
we give a concrete common price and layout.

Let a selected issuer have m>=1 reads with its **own
supplied** forward integer identities

    Y0 H_i = X_i mod q,     X_i = S_i f + E_i,                  (B1)
    d_i=v_2(S_i),       sum_i d_i = d < ell.

The S_i are nonzero integers and the E_i have
polynomial bit length, not necessarily small.
Neither H_i nor X_i is printed separately. For
example take functions computing the same f by
different fixed public expressions on the encrypted
input, and use (181.9) on each with its own flag
order. Use the difference of the corrected reads
at two distinct powers j_i<k_i. Then

    S_i = 2^k_i - 2^j_i,       d_i = j_i,
    E_i = F_high((-T_high)^p r_high)
             - F_low((-T_low)^p' r_low).

Here high and low designate the selected powers
and expressions, not necessarily adjacent; the
two p's can also differ. Different expressions
need not share visits. Matching on a subset of
addresses makes E_i zero there, however large
either original residual is. More generally
subtract any integer combination of zero-signal
reads, and of columns of Y0, before declaring E_i.
For matching up to a rational combination of Y0
on a patch, clear denominators first and charge
the valuation of the multiplier **here**. Unlike
the final floor in (181.3), the polynomial below
uses actual integer lifts.

Realize many expressions, for example by swapping
the AND operands at any one gate of the ordinary
tree, propagating each swap consistently, and
including the unmodified expression. Their truth
is unchanged, not their matrices or errors. These
are deterministic evaluations of the very same
encrypted arrays. Neither new independent track
comparisons nor agreement of the chosen powers
across genuine positions are required. No claim
that these swaps alone yield a good family.

## 2. A patch rule and its exact polynomial

For each z put C(z)={i:E_i(z)=0}. Assume only

    C(x) intersects C(y) whenever f(x)=0 and f(y)=1.           (B2)

This depends on the selected input and its actual
evaluation coins. It can be established or checked
from these forward values on all M addresses. It is
not necessary to find a public classifier of C(z),
or to compare the two tracks. In particular (B2)
holds for m=2t+1 if every address has at least t+1
correct differences. There need not be a single
globally correct difference.

For U subset [m] put b(U)=1 iff there is some
true-output address y with C(y) contained in U.
This is a proof and private coefficient calculation,
using the supplied description, not a released table.
With the binary variables indicating U, b is one
on each subcube having ones on C(y) for f(y)=1,
and zero on each subcube having zeros on C(x)
for f(x)=0 by (B2). Conversely disjointness of
opposite such subcubes is exactly (B2).

Take the following **integer** polynomial, linear
in each read separately:

    P(X)=sum_(U:b(U)=1) product_(i in U) X_i
                             product_(i not in U) (S_i-X_i).
    S=product_i S_i.                                            (B3)

On a false address, every surviving term would
have a factor X_i=0 by (B2). On a true address,
every omitted term has a factor S_i-X_i=0. The
sum over all subsets is S by distributivity.
Thus P(X(z))=S f(z) **on all addresses**, even
if the wrong entries are unbounded in magnitude
or negative. This is not a threshold circuit on
the untrusted entries. For the majority case one
can simply take b(U)=[|U|>=t+1].

The public product layout contains the pointwise
products of up to m columns of Y0. Multiplying
their coefficient expressions in (B3) and collecting
terms gives an ordinary integral coefficient H
on it. In computing H, S_i-X_i uses the constant
column. Thus Y H=S f mod q. Scale by 2^(ell-1-d)
as in (181.3), obtaining precisely (q/2) f mod q,
since S/2^d is odd. There is no final error to
match. The patch membership and even b are
absent from the public program. The only modified
field before applying the ordinary mask is the
base coefficient vector.

At a constant output, the corresponding constant
polynomial works, including when a C(z) is empty.
For m=1 with both outputs present the condition
forces global correctness. With two reads a
non-majority example of (B2) has each true address
correct on both, but different false addresses
correct on different singletons. Then X_1 X_2
alone works.

## 3. Valuations rather than zero, and linear combinations

An alternative uses arbitrary proposed bits b(U).
At address z define

    D_z(U) = (U if f(z)=0 else [m] minus U).

For every U with b(U)!=f(z) it is sufficient that

    sum_(i in D_z(U)) v_2(E_i(z))
       + sum_(i not in D_z(U)) v_2(S_i+(2 f(z)-1) E_i(z))
       >= d+1,                                                 (B4)

where v_2(0)=infinity. Indeed this is exactly
divisibility by 2^(d+1) of that term of (B3).
In the false case the second factors are S_i-E_i,
and in the true case the first factors outside
D_z are S_i+E_i. The sign of a negative factor
does not matter. Sum the offending terms, using
the all-subset identity on a true address. Then
P(X)=S f mod 2^(d+1), enough after the same
scaling. This does not require the unscaled
residual to belong to the real public space.

For instance it suffices to define C(z) by
E_i(z)=0 mod 2^(d+1) and use (B2). When all
E_i(z) are divisible by 2^d_i at every address,
one may instead require only 2^(d_i+1) in this
definition: all other factors already contribute
their respective d_i. The stronger common modulus
should not be silently reduced without this check.

For a fixed list one can choose b publicly in
syntax but privately in values by the following
rule. If a term of (B3) has valuation at most d
at z, require b(U)=f(z). If a conflict occurs
the separate-term proof fails; otherwise any
completion works. This tests all 2^m subsets
but no private inputs outside the active issuer.
One may of course compare the resulting whole
polynomial with the required value directly.

There is a larger, still linear, use of these
products: supply as candidate reads the individual
products of selected X_i, signal product S_i,
with actual error the product minus that signal
times f (f^r=f for r>=1). Also permit products
including complements with nominal Boolean value
zero as zero-signal reads. Use (181.2) on this
expanded list with the enlarged public Y. This
can exploit cancellation of the terms that
were individually charged in (B4). In the
exact case (B2), every term of (B3) except
the all-in term has zero nominal signal on
binary f when it contains both kinds of factors.
If both outputs occur, (B2) excludes the empty
term, and includes the all-in term. Hence (B3)
already gives a particular relation of the form
(181.2) on the product bank.

### A strict algebra check

On the three-bit cube put X_i=x_i and let f be
majority. Formal power-one and power-two reads
are x_i and 2x_i, with errors x_i-f and 2(x_i-f);
their difference has signal one and is correct
on at least two coordinates at every point.
There is no nonzero-signal linear combination
of these reads with residual in the real span
of 1,x_1,x_2,x_3: it would place f in that
span, whereas f is zero on zero and all three
unit vectors but one at 111. In contrast

    x_1 x_2 + x_1 x_3 + x_2 x_3 - 2 x_1 x_2 x_3

is exactly the required polynomial. This checks
strictness for supplied formal reads, not a
claim that a particular track produces them.

## 4. A bounded search and the cost of the product layout

Take P fixed expressions of depth at most d1 with
log P=O(d1+log n), including all individual AND
swaps if desired. Count u0 distinct encrypted inputs
once per position, A=u0 m0, and let p be a common
maximum correction depth. The public signed-power
bank of Q181 Section 3 on these expressions has
width, including the constant,

    w0 <= 1 + 2 P m0 ell (1 + sum_(b=1)^p A^b).

Use the right side as an upper bound when padding.
Form on the public data alone the products of m
entries with repetition, using 1 to pad a shorter
product. Each bit is a balanced AND of m old bits.
There are at most w0^m columns; the idempotence
of a binary column permits discarding repetitions.
This construction works also on the dummy arrays.

For example put B0=ceil(log2(16(P+1)(A+2)m0 ell))
and p=m=floor(sqrt(h/(64 B0))) at sufficiently
large n. Use the actual Q167 common depths here.
Then log2(w0)<= (p+2) B0 and m(p+2)B0<=3h/64.
Both p,m are Omega(log^3 n) under Q181's depth
bound. One can decrease m by one to make it
odd. More generally any positive p,m with
m ceil(log2 w0)<=floor(h/8) suffice. Bit cost
is 2^o(n), and the w^(23/5) total of Q178
fits the original literal budget even with
w=2^floor(h/8). For m modest compared with
ell the choice j_i=0 on the low side of each
pair always meets the valuation budget.

An explicit search forms the list of differences
of the corrected reads at all selected powers,
expressions and depths within these bounds.
For each difference also try recentering by
each distinct entry of its supplied residual
using the constant column. A candidate covers
exactly the opposite-label pairs for which both
residual entries after recentering are zero.
One can add analogous recentering within each
class of a public one-hot bank if charged in
w0. For a common maximum valuation j with
m j<ell, greedily take the largest uncovered
pair set at most m times. If at every stage
some candidate covers a fraction beta of the
remaining pairs and (1-beta)^m M^2<1 then
this completes (B2) by integrality. The
condition is sufficient only; measure actual
coverage. A list shorter than m needs no
extra reads. No cover is inferred from good
average behavior on individual addresses.

The list, all supplied forward residual tables,
the M^2 pairs, 2^m subsets and w0^m products
are bounded poly(N). One can expand the
polynomial directly by distributivity with
polynomial-bit integers, reducing coefficients
mod q at the end. Use the resulting coefficient
only on a certified success, otherwise the
original top read. Use the Q178 mask on the
same product bank in either case. Utility and
the bound (181.5) carry over with failure of
the actual rule at either genuine position;
the exact (B3) and divisible (B4) procedures
have zero unmasked error on success. No
separate observation of a choice, residual
or patch is permitted.

**First gap.** There is no uniform cover bound
for these proposals. In particular, different
expressions of the same bit need not have
matching residuals at two specified addresses.
The construction and the algebra check do not
give the required negligible failure probability
or an unrestricted B compiler.
