"""Prepare an editorial copy; never write the manuscript source."""
from pathlib import Path

root = Path(__file__).resolve().parents[4]
source = root / "papers/transposition_identity_samplers/sections/rank_recursive_sampler.tex"
target = Path(__file__).resolve().parent / "proposed/rank_recursive_sampler.tex"
text = source.read_text()
edits = [
(r"""This section gives the main positive result.  It does not analyze a Markov
chain on identity words.  Instead, it recursively separates transpositions
that avoid the largest label from star transpositions incident to that label.
Approximation enters only when long endpoint walks are replaced by their
parity-uniform limits and when a negligible set of recursively short branches
is discarded.  Every sampled word still has exactly the prescribed length and
endpoint.""",
r"""We give a direct sampler for dense bridges. At each recursive call, it
separates transpositions that avoid the largest label from those incident to
that label. We call the latter \emph{star transpositions}. The recursion
reduces the number of labels, which we call the \emph{rank}.

The sampler has two sources of approximation. It replaces sufficiently long
endpoint walks by the uniform law on their reachable parity class. It also
discards a negligible mass of branches with short recursive children.
Every output still has the prescribed length and endpoint. No mixing bound
for a chain on identity words is needed."""),
(r"""For $g\in S_r$, write""",r"""For $r\ge2$ and $g\in S_r$, write"""),
(r"""The fiber is nonempty exactly when""",r"""This set is the length-$L$ endpoint fiber at $g$. It is nonempty exactly when"""),
(r"""from sign and cycle count.  Sufficiency follows by writing each cycle as a
minimal product of transpositions and padding by adjacent pairs.""",
r"""from sign and cycle count. For sufficiency, write each cycle as a minimal
product of transpositions. Insert adjacent identical pairs to reach length
$L$. Rank one has only the empty word and is handled separately."""),
(r"""In particular, taking $g=\id$ gives a polynomial-time statistically uniform
sampler for dense identity bridges.""",
r"""In particular, taking $g=\id$ gives a polynomial-time sampler whose law is
statistically close to the uniform dense identity bridge."""),
(r"""The proof is organized around four ingredients: an exact rank
disintegration, exact star completion, a pointwise-smoothed one-rank lift, and
a retained-length telescope.""",
r"""The proof has four steps. We first decompose the target by its old and star
factors. We then give an exact sampler for the star factors. Pointwise
endpoint estimates yield an approximate sampler for one rank. Finally, a
length cutoff controls the accumulated error over the recursion."""),
(r"""\subsection{Exact rank disintegration}""",r"""\subsection{An exact decomposition by rank}"""),
(r"""a \emph{star} transposition.  In the group algebra put""",
r"""a \emph{star} transposition. We use formal sums in the group algebra: products
are expanded linearly using group multiplication. For a formal sum $A$, the
notation $[g]A$ denotes the coefficient of $g$. Put"""),
(r"""Each rewrite reduces the number of star--old inversions by one, so the
procedure terminates in at most $k(L-k)$ steps and preserves the product.
It is stable: no two old ancestors and no two star ancestors are exchanged.""",
r"""An inversion is a star factor placed before an old factor. Each rewrite
removes one inversion and preserves the product. There are at most $k(L-k)$
inversions. The sort is stable: it preserves the relative order of the old
factors and the relative order of the star factors."""),
(r"""Every summand counts actual words.  Thus an exact sampler could draw $(k,h)$
proportionally to the summand, sample the two endpoint fibers, choose a
uniform binary pattern, and apply the inverse stable sort.  The difficulty is
to draw the labeled branch $(k,h)$ without enumerating $(r-1)!$ possibilities.""",
r"""Every summand counts words and is nonnegative. It therefore defines an exact
sampling procedure: draw $(k,h)$ with the displayed weight, sample both
endpoint fibers, choose a uniform old/star pattern, and undo the stable sort.
The difficulty is to sample the labeled endpoint $h$ without enumerating
all $(r-1)!$ elements of $H$."""),
(r"""The following proposition turns these coefficients into an exact conditional
sampler.  Its enumerative input is the positive transitive
star-factorization formula of F\'eray \cite[Proposition 1.1, Theorem 1.2, and
Lemma 3.1]{Feray2012}.""",
r"""The coefficient $B_{r,k}(q)$ counts the star words with endpoint $q$.
We compute it using F\'eray's formula for transitive star factorizations
\cite[Proposition 1.1, Theorem 1.2, and Lemma 3.1]{Feray2012}. Here
\emph{transitive} means that the factors connect all labels in the declared
support. The resulting counts give an exact conditional sampler."""),
(r"""and
\[
  F(x)=\frac{2\sinh(x/2)}{x}""",
r"""where $\ell(\mu)$ is the number of parts of $\mu$. Define
\[
  F(x)=\frac{2\sinh(x/2)}{x}"""),
(r"""Indeed, on its exact used-label set the star factor graph is connected, so
F\'eray's transitive formula gives (RR.6); conversely every transitive
factorization on that set uses exactly those labels.  This is a disjoint,
positive decomposition.""",
r"""To see this, fix the set of lower labels used by the word. Its star graph
is connected, so F\'eray's formula gives (RR.6). Conversely, a transitive
factorization on this set uses every declared label. The support choices are
disjoint, and every term in (RR.7) is nonnegative."""),
(r"""All series may be truncated at degree $k$.  There are $O(r)$ factors and
$O(r)$ support choices, so schoolbook polynomial multiplication evaluates
(RR.7) with polynomially many operations on polynomial-bit rationals.""",
r"""Truncate every series at degree $k$. There are $O(r)$ factors and $O(r)$
possible values of $z$. Ordinary polynomial multiplication therefore evaluates
(RR.7) using polynomially many operations on polynomial-bit rationals."""),
(r"""every word has probability $1/B_{r,j}(q)$.  Exact integer range draws make
the procedure Las Vegas.  A conservative implementation uses
$O(r^3k^3)$ exact-rational operations, and all intermediate integers and
rationals have polynomial bit length.""",
r"""every word has probability $1/B_{r,j}(q)$. Sampling an exact uniform integer
from a finite range uses rejection on fair random bits. The procedure is
therefore exact and has polynomial expected runtime. A conservative
implementation uses $O(r^3k^3)$ exact-rational operations. All intermediate
integers and rationals have polynomial bit length."""),
(r"""\subsection{A positive one-rank lift}""",r"""\subsection{Sampling one rank from nonnegative weights}"""),
(r"""We need pointwise, parity-aware estimates rather than ordinary total-variation
mixing.  The following form will be used twice.""",
r"""We need a relative error bound for each endpoint count. A total-variation
bound alone does not provide this. The following pointwise estimate keeps
track of the walk's parity."""),
(r"""Let $K$ be the normalized random-transposition operator associated with the
edges of a connected graph, acting on the corresponding symmetric group.
Suppose its nontrivial absolute spectral radius, after removing the constant
and sign eigenvectors, is at most $\rho$.  On the parity class reachable at
time $t$,""",
r"""Let $G$ be the symmetric group on the vertices of a connected graph, and
let $e$ be its identity. Let $K$ be the normalized walk that applies a
uniformly chosen edge transposition. Suppose the absolute values of its
eigenvalues are at most $\rho$ after removing the constant and sign
eigenvectors. On the reachable parity class, consisting of the permutations
with sign $(-1)^t$,"""),
(r"""For the old and star walks at rank $r$, respectively,""",
r"""For the old and star walks at rank $r\ge5$, respectively,"""),
(r"""\label{lem:one-rank-comparison}
Let""",r"""\label{lem:one-rank-comparison}
Let $r\ge5$ and put"""),
(r"""Project the two point masses in the matrix coefficient $K^t(e,x)$ away from
the constant and sign eigenspaces.  Cauchy--Schwarz and the operator norm on
the remaining space bound the absolute remainder by
$(1-2/|G|)\rho^t$.  Dividing by the parity-uniform mass $2/|G|$ gives
(RR.10).""",
r"""Remove the constant and sign components from the point masses at $e$ and
$x$. The remaining matrix coefficient has absolute value at most
$(1-2/|G|)\rho^t$, by Cauchy--Schwarz and the operator-norm bound.
Divide by the uniform mass $2/|G|$ on the reachable parity class to obtain
(RR.10)."""),
(r"""For an edge-transposition walk, the interchange-process spectral gap equals
the one-particle graph gap by Caputo--Liggett--Richthammer
\cite[Theorem 1.1]{CLR2010}.  The unnormalized one-particle gaps of
$K_{r-1}$ and the star $K_{1,r-1}$ are $r-1$ and $1$; division by their
numbers of edges gives (RR.11).  Multiplication by the sign character
anticommutes with every transposition operator, so positive and negative
eigenvalues are paired and the same bounds hold in absolute value.""",
r"""The edge-transposition walk is the interchange process: an edge update
exchanges the labels at its endpoints. Its spectral gap equals the gap for
one label moving on the graph, by Caputo--Liggett--Richthammer
\cite[Theorem 1.1]{CLR2010}. The unnormalized one-label gaps of $K_{r-1}$
and the star $K_{1,r-1}$ are $r-1$ and $1$. Dividing by the number of edges
gives (RR.11). Multiplication by the sign character anticommutes with each
transposition operator. Eigenvalues therefore occur in opposite pairs,
giving the same bounds in absolute value."""),
(r"""The positive lift flattens only the longer side of (RR.9).  Let
$x=g^{-1}(r)$, and let $Z_r(k,x)$ be the number of length-$k$ star words with
endpoint $q$ satisfying $q(x)=r$.  These are exactly the endpoints for which
$h=gq^{-1}$ fixes $r$.  The count has the two-state recurrence""",
r"""We approximate only the longer part of (RR.9). If $s\ge k$, we replace the
old endpoint count by its parity-uniform approximation. If $k>s$, we do the
same for the star endpoint count. Call these the \emph{old-long} and
\emph{star-long} cases, respectively.

Let $x=g^{-1}(r)$. Write $Z_r(k,x)$ for the number of length-$k$ star words
whose endpoint $q$ satisfies $q(x)=r$. This condition is equivalent to
$h=gq^{-1}$ fixing $r$. The count satisfies the two-state recurrence"""),
(r"""The same completion
counts give an exact backward sampler for a uniform star word satisfying the
token condition.""",
r"""The same completion
counts give an exact backward sampler, conditional on $q(x)=r$. We call the
result a star token bridge."""),
(r"""After multiplying by one harmless common factor, use the integer $k$-weights""",
r"""Multiply all approximate weights by the same positive factor to obtain
the integer weights"""),
(r"""If $s\ge k$, sample the star token bridge, let its endpoint be $q$, set
$h=gq^{-1}$, and recursively request an old bridge with endpoint $h$.  If
$k>s$, sample the old word unconditionally, let its endpoint be $h$, and use
Proposition \ref{prop:star-completion} at endpoint $h^{-1}g$; this branch does
not recurse.  In both cases choose a uniform binary pattern and invert the
stable sort.""",
r"""In the old-long case, sample the star token bridge and let $q$ be its
endpoint. Set $h=gq^{-1}$ and recursively sample the old bridge at $h$.
In the star-long case, sample an unconditioned old word and let $h$ be its
endpoint. Use Proposition~\ref{prop:star-completion} to sample the star
bridge at $h^{-1}g$; this branch does not recurse. Finally, choose a uniform
old/star pattern and undo the stable sort."""),
(r"""In the old-long half, (RR.12) compares every exact old endpoint count with
the flat value used in (RR.15), while the star-coset weight remains exact.
In the star-long half, (RR.13) compares every exact star endpoint count with
the flat value, while the old-word weight remains exact.  Thus every exact
unnormalized branch weight divided by its approximate counterpart lies in
$[1-\Delta,1+\Delta]$.  The same interval contains the ratio of normalizers.
The standard likelihood-ratio estimate then gives""",
r"""In the old-long case, (RR.12) bounds the relative error in the old endpoint
count. The star token-bridge weight remains exact. In the star-long case,
(RR.13) bounds the relative error in the star endpoint count, while the old
word is sampled exactly. Thus the ratio of each exact branch weight to its
approximation lies in $[1-\Delta,1+\Delta]$. This interval also contains the
ratio of the normalizing constants. Let $P$ and $Q$ be the exact and
approximate branch laws. Write their weights as $w,\widetilde w$ and their
sums as $Z,\widetilde Z$. Then"""),
(r"""One-rank smoothing is not enough: a recursive old child could be too short.
The following explicit floors retain enough old length at every rank while
discarding only negligible bridge mass.""",
r"""A recursive old child may be too short for the pointwise estimate at the
next rank. We therefore impose a minimum length at each rank. The cutoffs
below remove only negligible mass from the exact bridge law."""),
(r"""Rank five needs no
truncation, and ranks at most four have exact elementary samplers.""",
r"""A call $(r,L,g)$ is in the \emph{retained domain} if $L\ge B_r$ and its
endpoint fiber is nonempty. Rank five needs no truncation. Ranks at most four
use exact elementary samplers."""),
(r"""Moreover, for every $6\le r\le N$, every $L\ge B_r$, and every feasible
$g\in S_r$:""",
r"""For every $6\le r\le N$, $L\ge B_r$, and feasible $g\in S_r$, the
following bounds also hold:"""),
(r"""This unconditioned estimate must still be transferred to the bridge.  Let
$M_r=\binom r2$.  Lemma \ref{lem:pointwise-smoothing}, applied to the full
transposition walk, gives on the feasible parity class""",
r"""To transfer this estimate to the bridge, we lower-bound the probability
of its endpoint. Let $M_r=\binom r2$, and let $P_r$ be the normalized walk
using all transpositions in $S_r$. Lemma~\ref{lem:pointwise-smoothing} gives,
on the reachable parity class,"""),
(r"""The number of discarded words ending at
$g$ is at most the total number of unconditioned words satisfying the tail
event.  Dividing by (RR.24) and using $r!\le N^r$ in (RR.23) proves""",
r"""The number of discarded words ending at
$g$ is at most the total number satisfying the tail event. Divide by the
endpoint probability in (RR.24), then use $r!\le N^r$ in (RR.23), to obtain"""),
(r"""The third assertion
is immediate from the retention rule $s\ge B_{r-1}$; star-long branches do
not recurse.""",
r"""The retention rule $s\ge B_{r-1}$ gives the third assertion. Star-long
branches do not recurse."""),
(r"""Ranks at most four are exact: $S_2$ has one feasible word; the old parity
classes at ranks three and four are singletons or exactly uniform, and the
remaining all-star case uses Proposition \ref{prop:star-completion}.""",
r"""Ranks at most four are exact. At rank two there is one word of each
feasible length and endpoint. At ranks three and four, the old parity
classes are singletons or have an exactly uniform endpoint law. The
remaining all-star case uses Proposition~\ref{prop:star-completion}."""),
(r"""Comparing first with the exact bridge conditioned on retention and
then using Lemma \ref{lem:one-rank-comparison}, Lemma
\ref{lem:retained-rank} gives""",
r"""First compare with the exact bridge conditioned on retention. Next apply
Lemma~\ref{lem:one-rank-comparison} to the retained weights. Together with
Lemma~\ref{lem:retained-rank}, this gives"""),
(r"""Along one
recursive path there is at most one star-long branch, hence at most one call
to the $O(r^3L^3)$ star sampler.  Summing over ranks gives the stated
conservative $O(N^4L^3)$ exact-arithmetic bound on polynomial-bit operands.
Exact fair-bit range rejection accounts for the expected-runtime qualifier.""",
r"""A star-long branch terminates the recursion. There is therefore at most one
call to the $O(r^3L^3)$ star sampler along a recursive path. Summing over
ranks gives the conservative $O(N^4L^3)$ exact-arithmetic bound on
polynomial-bit operands. Exact range sampling by fair-bit rejection gives
the expected-runtime guarantee."""),
(r"""The dense target itself contains every transposition with overwhelming
probability.  This is a bridge-conditioned statement, not an ordinary coupon
collector estimate.""",
r"""The uniform dense bridge contains every transposition with high probability.
The following estimate accounts for conditioning the endpoint to be identity."""),
(r"""Theorem \ref{thm:dense-rank-recursion} is not an exact sampler and not an
arbitrary-accuracy scheme at fixed $(N,L)$.  Its error is a negligible
function of the scheduled parameters, but additional runtime does not lower
the bound below (RR.2).  The remaining standalone problem is to sample the
positive labeled branch law (RR.9), exactly or to arbitrary requested
$\epsilon$, in time polynomial in $r,L,$ and $\log(1/\epsilon)$ without
enumerating $S_{r-1}$ or partition-scale endpoint types.""",
r"""Theorem~\ref{thm:dense-rank-recursion} gives an approximate sampler. Its error
is negligible along the schedule $L=2N^3$, but this analysis does not give
arbitrary requested accuracy at fixed $(N,L)$. A sufficient next step would
be to sample the branch law (RR.9) exactly, or within any requested error
$\epsilon$, in time polynomial in $r,L$, and $\log(1/\epsilon)$. Such a
procedure must avoid enumerating $S_{r-1}$ or all partition-indexed endpoint
types."""),
(r"""This proof is a streamlined consolidation of a multi-agent derivation.  Its
algebraic identities and finite boundary cases passed independent exact
implementations, and the retained-length estimates were separately audited.
The section is nevertheless newly assembled and should receive ordinary
human referee review, with particular attention to (RR.22)--(RR.26), before
being treated as a final external theorem.""",
r"""The \href{experiments.pdf}{experimental supplement} records the finite
checks and internal proof audits. The theorem statements above give the
claimed scope; the checks do not replace their proofs."""),
]
for old, new in edits:
    count = text.count(old)
    if count != 1:
        raise ValueError(f"Expected exactly one occurrence, found {count}: {old[:90]}")
    text = text.replace(old, new)
target.write_text(text)
print(f"Wrote {target.relative_to(root)}; {len(edits)} editorial replacements")
