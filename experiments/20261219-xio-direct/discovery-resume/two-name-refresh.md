# A heat bath along two transported names

21 December 2026 on 146675c with direct drafts.
[Checkpoint](two-name-checkpoint.md), [arc notation](arc-issuer.md),
[Q217](../marker-bath.md), [Q220](../arc-balls.md),
[contract](../plan.md). **Proved block update, simultaneous
local comparison, and moving-flow bound for paths in two names.
No unrestricted comparison rate.** Positive NOT/CNOT/Toffoli,
distinct wires, unordered controls, rightmost acts first.
N=2^n. This is a spelling-dependent sampler on the binary
template, including the repeated wraps of the arc note.
No assumption on the initial permutation or spelling.

## 1. What can be refreshed

Take any line of l>=2 fixed nonidentity involutions g_r
on the original n bits. The mask b specifies their product
in displayed order. Use counting measure within any one
full action fiber. Put

    H_r(b)=product_(a<r) g_a^b_a,       t_r(b)=H_r g_r H_r^(-1).

H_(l+1) is the action. An arc (a,d), a<d, toggles both
bits when t_a=t_d. It then left multiplies exactly the
prefixes H_r with a<r<=d by this common name. In particular
the name along an arc is the same at both ends.

Fix **two distinct nonidentity involutions** t,u as tables. Consider
the subgraph of the arc graph in which a legal arc can be
used if its CURRENT name is t or u. There is no restriction
on any other names on the line. In this subgraph take any
radius-s ball X about b, s>=1, using ordinary edit distance.
There is a choice of two indices i<k, common throughout X,
such that a single explicit update K_ik satisfies

    K_ik(x,.) >= nu_X(.)      for every x in X,
    |nu_X| >= 1 - 3 l s/L,                                   (D1)

for L>=3s an integer. The measure nu_X may depend on the
ball but the update takes **only** the indices, L and its
current spelling, not t,u, the ball, a path or a second
spelling. It has polynomial cost in N,l,L. Thus one may
use L=3 l s N^c for any fixed positive integer c and any
polynomial edit budget; the gap for this block is <=N^(-c)
simultaneously for all pairs in X. This is a comparison
of actual refreshed outputs, not of uniform laws on balls.
Outputs need not belong to X.

The version with uniform random pivots assigns this common
part weight at least 1/binom(l,2) of (D1). Every pair of
arcs legal at a common state, including all noncommuting
crossings, is covered with s=1 and an appropriate pair of
names. So is an arbitrarily long sequence restricted to
the indicated two names, at the price linear in s in L.
Here and below the same-name case can use just one name
and a redundant second pivot, as detailed in Section 3.

## 2. Kernel and exact conditional drawing

Fix i<k independently of the current word. For this kernel
retain the following data:

1. The endpoint and all bits strictly before i. This fixes
   t=t_i. From i through k-1, record which sites have name
   t and record the bits of the remaining sites. Leave the
   t bits free. In particular site i is free.
2. Set h to the lexicographically earlier permutation table
   of t_k and t t_k t. This datum is redundant: the choices
   at free sites can only conjugate t_k by t. Indeed on a
   scan up to k, changing a free bit multiplies the prefix
   difference on the right by t. A prefix difference in
   {1,t} preserves the classification of every later site
   as t or not t. Nonfree bits are held. Conversely every
   choice of the free bits gives the same recorded data.
3. Form B_L, the set of distinct tables of words of length
   at most L over t,h, including identity. For each cut
   k<r<=l independently record a uniform

       C_r in B_L H_r(b).

Given these observations draw a uniform binary word with
the recorded data of steps 1-2, the endpoint, and

       H_r in B_L C_r     for k<r<=l.                         (D2)

This is the whole update. Balls are closed under inverse.
Every compatible word has the **same** likelihood
|B_L|^(-(l-k)) for these observations. The set is nonempty
because it contains the initial word. Thus this really is
conditioning the uniform law on the whole endpoint fiber.
In particular K_ik is reversible and positive semidefinite:
its bilinear form under that law is the inner product of
the two conditional means. No assumption of regular degrees
or of closure under shifts of all prefixes was made.

The ball B_L has size <=2L+1 because adjacent equal letters
cancel. Enumerate the alternating words and merge identical
tables. Before i the prefix is fixed, through cut k there
are at most two prefix candidates each, and at every later
interior cut at most 2L+1 by (D2). At the final cut there
is just the recorded endpoint. Connect layers by multiplying
on the right by 1 or g_r according to the allowed bits at r.
Count completions backwards and draw forwards proportional
to the completion counts, counting paths rather than only
distinct products. Counts use <=l+1 bits. Even pairwise
table comparisons throughout cost poly(N,l,L). The same
algorithm also works when k=l and there are no random cuts.

This update works without computing the order of t h,
without requiring a full subgroup list and without extra wires.
For literal bounded sampling use the Q217 capped binary
integer draws and keep the original spelling on exhaustion.
Over polynomially many draws the change in law is negligible
in N. All tapes have exactly the original action. It changes
no slot count in [the repeated wrapper](arc-issuer.md).

## 3. Proof of the simultaneous bound

If b has both names, swap t,u if necessary so the first
occurrence of either is i with name t. Let k be the first
subsequent occurrence of **either** u or t u t. This
exists. Through any path of allowed arcs the prefixes up
to i remain fixed, and before k only names t can be used.
Indeed by induction no active arc can begin before i,
and in [i,k) conjugation by t cannot create a named u
from an original name outside {u,t u t}. A t site stays
t, and the other bits there are never changed. At k the
name is u or t u t. Thus the retained deterministic data
are common to every state in this connected subgraph and
u is either h or t h t. The indices are held, not their
bits; the name at k need not be the same at every state.

If b has t but no u, take the first t and use the same
rule when a later t u t exists. Otherwise u can never
be created: before the first hypothetical u arc all
changes are by t, with no possible t u t after the first
t. Use k=l in that case, with no noisy cuts. A t u t
strictly before the first t is irrelevant, since no arc
can start there. A missing t is handled by relabeling.
If there is no nontrivial edge, X is a singleton and
any pivots suffice. If the first t is at l and no u is
present there is also no nontrivial edge. For paths using
only one specified name simply use its first occurrence
and k=l.

For each x in X and each noisy cut, H_r(x) H_r(b)^(-1)
is a product of at most s copies of t,u, hence belongs
to B_(3s) for the common t,h. Consequently

    B_(L-3s) H_r(b)  is contained in  B_L H_r(x)

simultaneously for **all** x in X. The size of B_a is
min(2a+1,|<t,h>|). To see this when t,h differ, put
p=t h. Every word is p^j or p^j t. The two sets are
disjoint: if t belonged to the cyclic subgroup then so
would h, whereas a cyclic group has at most one element
of order two. Thus the connected graph by the two right
multiplications is a cycle of length 2 ord(p). For t=h
the two-element case gives the same size formula.
It follows that |B_(L-3s)|/|B_L|>=1-3s/L even in the
saturated case. Use the common submeasure that assigns
the original per-tuple likelihood to all tuples in the
product of these smaller sets. Its mass is at least
1-3(l-k)s/L. The final conditional drawing rule on it
is identical for all x. This proves (D1).

There is a useful broader version: retain any set of
words with the same deterministic data for i,k such that
all H_r(x) H_r(b)^(-1) at noisy cuts lie in B_d. Then
replace 3s by d above. In particular no edit path is
needed. For instance one can flip **any** subset of
positions originally named t or u at b, subject only to
endpoint equality. In that case the prefix difference is

    product_(a<r : x_a != b_a) t_a(b)

in displayed order by successive insertion. The same
pivots work with d=3l even if these flips are not reachable
by the two-name arc graph. If only one name occurs, use
the single-name choice of pivots.

## 4. A quantitative use without adding XOR chords

Write K for the average over the p=binom(l,2) index pairs.
Assign sets X with (D1) to appropriate pivots, each with a
nonnegative weight w_X such that at each word the sum of
weights of sets covering it **for the same pivot pair** is
<=1. Write E_X F for the arithmetic mean on X. Then in
counting measure on the endpoint fiber

    <F,(I-K)F> >= (1-3ls/L)/p
                     sum_X w_X sum_(x in X) (F(x)-E_X F)^2.   (D3)

Indeed for a fixed tuple of observations the conditional
variance contribution is a common likelihood times the
sum over compatible words of squared differences from
their conditional mean. On any set X for which that tuple
is in the common submeasure, restricting the sum to X
and using the best constant for X can only decrease it.
The load condition permits summing these lower bounds.
Sum the likelihoods, then average the pivot pairs. No
factor |X| is lost. For example take a disjoint packing
of two-name balls separately for each pair of pivots.
One can add K at half rate to the original arc walk
or to any other reversible binary-template move set;
then its contribution is half of (D3).

This addresses an issue in [the triangle budget](arc-issuer.md):
it can charge an entire family of interfering paths to
one conditional draw, even when the number of endpoints
is large and enumerating all XOR chords would cost too
much. No new estimate on conflicts involving the added
generator is needed to retain (D3), since this compares
Dirichlet forms directly, not the square of their sum.

## 5. Skipping unoccupied intermediates in a moving bridge

Take the lazy version J=(I+K)/2. Put a=1-3ls/L>0.
At time u of [the moving estimate](moving-bridge.md)
use supply w(x) at each state and conductances

    c(z,v)=sum_x w(x) J(x,z) J(x,v)       (z!=v).

Form any auxiliary graph of links between states x,y
in a common X of (D1), allowing **different** name pairs
and pivots for different links. Assign each link e a
capacity b_e>0 with sum_(e incident x) b_e<=w(x).
Then a signed flow f_e on these links can be implemented
in the conductances c with the same divergence and cost

    R <= (8p/a) sum_e f_e^2 / b_e.                             (D4)

Indeed for a particular link the two J rows both dominate
(a/(2p)) times one probability law r, by normalizing the
common part in (D1). Allocate b_e of the x supply to
that link. The hold at x pays conductance at least
b_e a r(z)/(4p) on {x,z} for each z!=x. Send f_e r(z)
from x to each z, omitting self edges, and do the reverse
at y with the y allocation. The two legs cost at most
4p f_e^2/(b_e a) each. They have the desired net divergence
even if r puts mass on x or y. Combine allocations by
Cauchy-Schwarz, since the used conductances sum to at most
c on each edge. This proves (D4).

In particular a simple chain of q such links on occupied
states with one unit of supply each costs <=16p q/a by
using b_e=1/2. All interior **edits** within each two-name
segment cost no additional walkers, even when the original
route there had polynomial length. This estimate needs
neither an occupied representative of the conditional draw
nor any knowledge of that route at issuance. It applies
at every time for which such links exist. One may keep
the ordinary arc update at half rate by using (J+K_arc)/2
instead; the bound then holds with a factor four increase
by retaining the J part in both factors of c.

**First gap.** The Q220 path uses many different names
in general. The common part after averaging pivots has
only inverse-polynomial weight for one designated block.
The endpoint-preserving updates elsewhere can alter the
names. Neither a product of those weights along a long
path nor (D3) by itself yields the needed o(1) one-round
TV on all wrapped starts. I do not have a bound assembling
the blocks at polynomial cost, or a full B proof.
