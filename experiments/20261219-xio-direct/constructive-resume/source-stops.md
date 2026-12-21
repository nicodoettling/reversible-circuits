# Use the price stops at polynomial physical depth

Role 2 on 146675c with direct drafts.
[Q196](../direction-flow.md), [bounded prices](direction-checkpoint.md),
[stopping proof](direction-stops.md), [Q109](../weak-reversible.md),
[Q193](../shared-read.md), [Q185](../sparse-routes.md),
[contract](../plan.md). **Unconditional reduction and search.
One remaining list growth issue.** No new assumption.

## 1. Why change the target

Using (2) of the stopping proof for h=2^(3r) arbitrary
restarts would pay too much error. Instead work directly
with each original bit on the weighted calls for boosting.
Then h=max(1,s(n)) is only polynomial in n. The true final
sign need no longer be b exactly: **nontrivial overlap**
with b suffices to exclude a live terminal. The weight
cap gives such overlap for free. Do not just substitute
an arbitrary biased law in the Q193 three-bit averaging
identity.

Take fixed rational 0<alpha<=1/64 in Q185, N=2^n,
d=floor(alpha n/32), t=2^(-d), e=t^2, K=2^(floor(n/2)-floor(4 alpha n)),
M=2^(floor(n/4)-floor(3 alpha n)). Use e in place of
p throughout the **price** algorithm, not as the density
cap. Eventually M^2/K<=e, M>>h/e, and h sqrt(e)=o(sqrt(t)).
All work poly(N) for a fixed source polynomial and fixed
parameters. All n-wire operations and word conventions as
in the stopping proof.

Let a be the sign of any output bit of either orientation
of the original permutation. Let b be the sign of that
same coordinate before the word. Use any probability w
on original inputs with max_x w_x<=1/(Nt). Set

    A^2=N sum_x w_x^2,    1<=A<=1/sqrt(t),
    F(x)=N w_x a(x)/B,    A<=B<=(1+e)A.

Choose rational B by bisection. Then 1-2e<=||F||^2<=1.
A genuine h-letter padded word U has

    <P_U F,b>=1/B >= sqrt(t)/(1+e).                              (S1)

This is the only use of a true source in the proof of
the search. No input spelling enters the search.

## 2. Two outcomes for arbitrary pooled prefixes

Take the pooled sources of direction-stops Section 5 with
F in place of f. In (A), (B) and the bounded-price proof
only the upper bound one on transported norms is used.
The minimization over the starting simplex remains linear.

On fit, deterministic K-voter unfolding gives W with

    ||F-W||^2 <= (1-64e)^2 + M^2/K <= 1-32e.
    2<F,W>-||W||^2 >= 30e.

Here W=(M/K) sum of signs, negatives or zeros of actual
length-h words. Use the classical threshold with greatest
weighted score, with constants allowed. Indeed

    E_w a clip(2t W,[-1,1])
       >= 2t B <F,W> - t^2 E_w W^2
       >= t (2<F,W>-||W||^2) >= 30 t e.                         (S2)

Use the pointwise clipping bound from Q193, the cap, B>=1
and the now positive inner product. The threshold is of
an integer sum of at most K signed bits, so its threshold
index costs O(n) bits. Its internal use does not require
reading a weighted test as one balanced n-wire permutation
bit against a nonuniform measure. A directly found
candidate with <P_U' F,b> >= sqrt(t)/2 gives weighted score
>=sqrt(t)/2, also more than enough.

On price exit apply exactly the propagation, stopping
and marking algorithms. The conditional score calculation
uses the constant ||F||^2 rather than one for each source.
Inequality (6) holds unchanged with e in place of p,
as ||F||<=1. If a continuation has final vector G with
<G,b> >= sqrt(t)/2, then at a terminal stop
|<v,b>|<=sigma_h/delta=o(sqrt(t)) by the parameters.
Thus ||G-v||^2>=t/16 eventually, **including** v=0
for live terminal. Total terminal mass is <=2144e/t.
It follows that there is still a marked replacement
of distance <=64 sqrt(e) to the transported vector
at an interior cut. The overlap in (S1) drops by at most
64 sqrt(e) on such a replacement followed by the same
true remaining letters, by isometry and Cauchy. Even
h replacements leave overlap >=sqrt(t)/2. This time
one need not add squared distances or assume two-valued
signals. In fact (S1) and the full argument hold for an
arbitrary prescribed rational target of norm <=1 with
the same initial overlap.

Hence run up to h passes starting from the empty prefix,
with the direct completion check and l=floor(C log N /
log |G|) consecutive special-source extensions as in
direction-stops. Use any polynomial cap for the number
of ordinary nodes independent of the number of sources.
On a useful continuation with probability >=1/2 of
**any** ordinary interior stop, some such stop is
eligible, marked and accurate: subtract at most
1/16+1/4+134/1024. It advances at least two letters.
Otherwise one can still take the exact next letter
provided the consecutive-extension budget allows it.
If at the limit all useful continuations have that
ordinary mass, the search succeeds. More generally
it suffices that some chain through these choices
avoids exhaustion. A useful continuation within l
of the end is found by enumeration. If no such hit
occurs, some useful prefix at exhaustion has little
ordinary mass and therefore substantial immediate
stop probability (terminal mass is o(1)). There is no
claim that the correct next letter is identified.

The extra price of maintaining many sources is offline:
an emission chooses one of their whole literal prefixes.
Only the resulting h letters are used in each voter.
The polynomial count of starts in Section 5 relies
on not creating a new ordinary menu entry per current
source indiscriminately at every pass. In particular
creating a separate successor accumulator for every
source and every next letter need not honor this bound.

## 3. Physical transfer of successful calls

This spells out why the weighted use really addresses
unrestricted B. Put gamma=t e. For each of the 2n bit
and orientation choices, start w uniform and perform
D=ceil(64(n+1)/gamma^2) rounds. If any call fails to
supply a predictor of w-mean correctness >=gamma,
declare the search unfinished. Otherwise take a majority
of those D predicates. The number of mistakes is <Nt.

For completeness let g_j(x)=a(x) times the chosen sign
and eta=gamma/4. Multiply w_x by 1-eta g_j(x) and scale
to total mass one with upper cap 1/(Nt). For a comparator
u obeying the cap, the divergence sum u_x ln(u_x/w_x)
decreases by at least

    eta gamma - eta E_u g_j - eta^2.

Indeed without capping use ln(1-y)>=-y-y^2 for |y|<=1/2
and -ln(1-y)>=y. Capping cannot increase the divergence:
if q is normalized before the cap and w' after, the
ratios w'_x/q_x are constant off the saturated entries
and smaller on them, where u_x<=w'_x. Hence their log
has u-average at least its w'-average, which is a
nonnegative divergence (by ln z<=z-1). The initial
divergence is <=ln N. On Nt or more mistakes choose
u uniform on Nt of them. Then sum_j E_u g_j<=0, giving
a contradiction. Sort to find the saturated set. Using
weights in units of the cap, each round rescales just
the unsaturated entries to an integer total. Clearing
the common factor denominators and then dividing by the
integer sum of the remaining numerators adds O(n) bits
to the previous common denominator's bit length. All
counts, comparisons and calls are bounded polynomial.

The n majorities define one forward map and one backward
map. They are classical predicates, not additional
physical input wires. Each bit is a threshold of
thresholds with <=D(K+1) literal bit occurrences.
For any Q185 local register of >=3 wires and affine
injection of the other bits, implement a requested
conditional triple by Q193 Section 3's threshold
construction, **without** its Section 2 averaging.
Specifically this is the parity-counter and small
alphabet program for the classical test. If the local
register already holds the whole alphabet, embed it
there, assigning the final three labels as prescribed.
Otherwise borrow O(log n) context bits, as in Q193.
For each fixed borrowed pattern, specialize the affine
injection, still injective on the remaining context,
and assign the final three labels to the required
local patterns with exactly those borrowed values.
All other labels are restored at completion. Use Q134
on the resulting full local register for each supplied
word output test, also for its complement if needed.
The program fixes all other states for every borrowed
input, and the number of patterns is polynomial in n.
The weights have O(n) bits and there are two threshold
layers. This gives per bit cost

    2^o(n) D (K+1) (h+1) <= N^(1/2-2 alpha)

since log2 D<=6d+O(log n). This use of Q193 is for its
inner controlled program only; no new balance claim
on the weighted inputs is made.

Use Q185 with singleton lists and the same forward
map as its large reader. At most 2n Nt<=N^(1-alpha/50)
true pairs miss one of the two answers by bijectivity,
and the forward error alone also fits. Q185 therefore
gives the exact all-tapes n-wire output, public length
2^floor((1-alpha/20000)n) eventually, and the stipulated
whole-word comparison, **if** all required searches
succeed. All the intermediate choices are table-only
even for unequal lengths. This uses just the indicated
internal constructive lemmas; no inference on a
security input or private data is involved.

## 4. Gap

For h<=l one enumerates the entire word and there
is no gap. In general h is arbitrary polynomial in n.
The unrestricted obligation left by this version is
to avoid long consecutive runs of first-step stops
(or to pool them at bounded cost). There is **no**
further need for long average advances, rare masks,
or a guarantee on error after exponentially many
replacements. The correlation and all prices above
are constructive implications, not a premise that
the remaining runs can be controlled.
