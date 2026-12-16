# Local mixing at and below quadratic length

**Verdict — promote.** This is a new author proof with single-session
internal review and finite falsification tests. Independent mathematical
review is still needed. The project decision is **continue-local-chain**,
classified as **proof-progress**.

## Proved result

[Theorem 21.1](../../papers/transposition_identity_samplers/sections/lazy_clock_mixing.tex)
proves polynomial worst-case mixing from length
$B N^2/\log N$ for the original pair and project walks. See also
[the compiled paper, pp. 59–67](../../papers/transposition_identity_samplers/main.pdf#page=59).
Take $N\ge3$, $d=\binom N2$, $B$ a sufficiently large absolute constant
and any product $g\in S_N$ with sign $(-1)^m$. The target is uniform
on all ordered transposition words of length $m$ and product $g$, with
rightmost-first composition. Both walks hold with probability 1/2.
On active steps P2 chooses a pair and K345 chooses uniformly among
feasible lengths in {3,4,5}. Each start is uniform and nonwrapping.
Resampling is uniform at fixed ordered window product.

For $m\ge B N^2/\log N$ the new bounds are

$$
\Phi\ge c/(m^{10}d^8),\qquad
\operatorname{gap}\ge c/(m^{14}d^8),\qquad
t_{\rm mix}(\epsilon)\le C m^{14}d^8(m\log d+\log(1/\epsilon)),
\quad 0<\epsilon\le1/2.
$$

For identity take even $m$. In particular the result covers each fixed
positive multiple of $N^2$, with even rounding and sufficiently large $N$.
The previous map front page stopped at $N^4\log N$, while the handoff,
catalogue record HB-DENSE-MIDDLE and Theorem 20.1 already gave
$N^{7/2}\log N$. Using that stronger baseline, the sufficient length
improves by a factor of order $N^{3/2}(\log N)^2$. Retain the previous
$m^4d^3$ mixing prefactor in its own longer identity regime.
All complexity statements use explicit $N,m$. No wire-count guarantee
or practical value of the absolute threshold constant follows.

**Unchanged.** The established identity slow band reaches a small
constant times $N$. The ratio of sufficient fast length to that upper
slow edge is now of order $N/\log N$. The transition, the all-endpoint
$N\log N$ question, the sharp quadratic mixing time and the behavior of
other cuts between the regimes remain unresolved. No monotone transition
is assumed. The project kernel already has a whole-word branch at $m=4$.

## Proof audit

1. **Square supply.** A list of $k$ gates with few repeated pairs has
   at least $k/2$ distinct edges. For $h_i=1+N\deg_U(i)/k$, an edge
   weight $1/\sqrt{h_i h_j}$ has weighted adjacency Rayleigh quotient
   at least $k/(3N)$ on the vector of square roots. The fourth trace
   pays for the repeated-vertex walks because $k^4/N^4\gg N^3$.
   This bound is uniform over the other block $U$. In any order, a
   simple four-cycle reduces to a product of length two. Even a
   triangle on three of its vertices with a fourth missing label
   therefore causes no loss of a physical slot.
2. **Reverse counting.** The missing vertex in that triangle case
   creates up to $N$ original label choices. Choose a residual spelling
   with a minimum-degree common endpoint $v$. At fixed output the
   candidate insertions of its first edge have ranks $j$ from the left
   among edges incident to $v$. The input has at least $j$ incidences
   there because all earlier entries are unchanged. The factor
   $(1+Nj/k)^{-3}$ costs $O(k/N)$ in total, so the two residual
   positions and labels cost $O(k^2)$ even in this case. Earlier
   occurrences outside the insertion block are irrelevant.
3. **Stationary preparation.** A first proposal, completed by its
   transpose and a diagonal, gives a conditional uniform branch of
   order $q=k/N^2$. The [checkpoint](checkpoint.md) gives the earlier
   $N^2/\sqrt{\log N}$ route using this alone. A preliminary sweep now
   supplies a list through which to carry the partner of the exposed
   gate using independent random Hurwitz moves. Test the list left
   behind. Its pair-averaging product controls the fraction of all reverse
   coins that can return a prescribed gate. No uniformity of reverse
   coins conditional on the endpoints is assumed. The gain from
   $1/(k+1)$ to $2/d$ makes the new column sum constant. The accepted
   forward subkernel has row mass at least $1/(2d)$ for each first gate.
   Adding its transpose preserves a constant uniform branch after
   scaling. Pre-sweep histories sum by stationarity. Even on reversed
   paths the intermediate bounds follow from the forward subprobability
   masses. This is the most useful step to review externally, especially
   Lemmas 21.4–21.5 and their dependence on the output test.
4. **Synchronization.** Erase lazy placement holds in the physical
   trajectory. Expose successive stationary steps only when the
   reference needs a real gate. The set of possibly wrong positions
   loses a point with probability at least $a s^2/N^2$ at size $s$.
   The first half of each block reaches $J=O(1/q)$ with constant
   probability. The next $J$ descent probabilities multiply to at least
   $\exp(-O(J))$. For both blocks this is inverse polynomial.
   Condition per original input on the joint sweep, root, instruction
   and capacity event. The result does not assume the same probability
   given each individual core. The finite set of smaller $N$ is handled
   by enlarging $B$ and using holds alone.
5. **Random stopping index.** Each full block that is constant on all
   decks gives a unique closing root after the seam map $p\mapsto p g^{-1}$
   for each allowed horizon. The gate count increases by zero or two
   on extending the horizon and differs by at most two on a single edit.
   Two first hits may be far apart. Traverse ties in the earlier array
   until one step before the later hit. Counting all stopping indices
   in (LC.5) covers the original, potentially noncanonical stop.
6. **Physical comparison.** Orient the comparison from the longer
   instruction prefix to the shorter. The new trajectory has only one
   exceptional gate, the old one at most two. The two signed prefix
   discrepancies plus transposition distance bound the connector
   between zero and four. The local rewrite has width at most five,
   even when the connector length changes. Rotation across a nonidentity
   endpoint conjugates by $g$ as written in the proof. At a fixed stage
   only the exterior masks are tested. Their Bernoulli factors sum
   to at most one because the tested index sets are fixed. The product
   of the window in the observed word fixes the old suffix's entry
   deck. This leaves at most five untested physical slots.
7. **Accounting.** Preparation takes $O(m^3)$ steps at density
   $O(md^7)$ after conditioning. The independent array cost is
   $O(m^4d^2)$ for the pair. There are $O(m^2)$ possible comparisons.
   Per comparison the two terms in (LC.8) account for the $O(m)$
   main splice steps at density $O(d^5)$ and $O(m^2)$ rotations with
   $O(m)$ choices of the real cut at density $O(d^2)$. Thus visits
   cost $O(m^9d^7)$, path length $O(m^4)$ and inverse minimum edge
   $O(md)$. Apply the variance comparison to the unchanged pair kernel
   and the triple containment bound to K345.

**Inherited proved inputs.** Equation (CB.7) and the all-endpoint
pair connectivity lemma in
[the conductance section](../../papers/transposition_identity_samplers/sections/conductance_obstruction.tex)
supply (LC.2) and the bounded local rewrites. The character-ratio
bound there uses the parity class of size $N!/2$ for both $m$ and
$m-2$. A fixed union of at most twenty labels suffices for local
connectivity. The conditional-variance comparison in
[the dense section](../../papers/transposition_identity_samplers/sections/dense_local_mixing.tex)
and the lazy spectral-to-TV inequality use the same normalizations.
No classification of Hurwitz orbits or all-endpoint base gap is assumed.

**Proved limitation.** Proposition 21.7 tracks free positions and labels
exactly under product instructions. Reaching one free position costs
probability at most $\exp(-cN^2/t)$ on a short block of $t$ placements.
Thus polynomial density on $O(m)$ such instructions cannot force a
constant interval for $m=o(N^2/\log N)$. This limits the encoding.
It implies no slow mixing result for the physical walks. The separate
DM.3 fallback maps still have their historical synchronization question.

**First unresolved comparison lemma.** For
$r=\lceil8N\log(N+1)\rceil$, does there exist an absolute $A$
such that, on every feasible product at length $r+1$, independent
uniform endpoints admit pair routes of length at most $N^A$ with
expected visits at most $N^A$ times uniform? The existing
single-base-length reduction would then give polynomial mixing at
longer lengths. A route based on placements would have to bypass the
constant-interval requirement or its product-density argument.

## Falsification tests

The [run manifest](run_manifest.md) gives commands, parameters and seeds.
The small cases exercise identities used by the proof. They do not
extrapolate a finite spectral gap. No production sampler was changed.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Weighted square preparation and random passage | Auxiliary stationary fixed-product steps | Yes at identity, preserves general product | Square recoloring allowed | [Supply](supply.json), [passage](carry.json) | promote |
| Variable instruction count and local comparison | Global uniform identity and fixed-product P2/K345 | Yes | Inherited square refresh and global comparison | [Clock](clock.json), [literal pair routes](interpolation.json) | promote |
| Same constant-interval proof below $N^2/\log N$ | Product-dominated auxiliary law on linearly many placements | No physical change | No sampler proposed | Free-set images and Proposition 21.7 | reject at this scope |

The identity smoke counts are 27, 120 and 3,936 at S3,m4 and S4,m4,6.
Odd identity lengths are impossible, $m=0$ gives the empty word,
$m=2$ has only a doubled gate and no project window, and $N=2$
has one word at every feasible length. Near-minimal connected words
are outside this asymptotic result. Exact and seeded checks, including
unsuccessful short passage lengths, are retained in the raw files.
