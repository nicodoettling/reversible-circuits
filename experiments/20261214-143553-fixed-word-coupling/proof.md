# Uniform prescribed-word synchronization by marked forests

Status: **proved**, with coordinator reconstruction, an analytic worker audit,
and exact finite falsification checks. This is correlated internal review, not
independent human certification. The resulting dense sufficient length is
**C N^4 log N**, improving the preceding C N^5 log N theorem by a factor N.
The hoped-for C N^3 log N theorem remains unresolved.

## Model, dependencies and statement

The eventual target is the uniform law on ordered transposition identity words
Omega(N,m). Products act rightmost first: mul(p,q)[i]=p[q[i]]. The original
lazy pair chain is P=I/2+[2(m-1)]^{-1} sum_i H_{i,2}. The project K345 chain
holds with probability 1/2, chooses uniformly among feasible lengths 3,4,5,
chooses a nonwrapping window uniformly, and exactly refreshes its product fiber.
No sampling kernel is changed in this argument.

Proved inputs used from the manuscript are common-instruction nonexpansiveness
(DM.4), the instruction encoding and two-slot comparison (DM.8--DM.9, RS.5),
endpoint return smoothing (CB.7), and the pair-to-K345 form comparison. We replace
only the synchronization/preparation premise in that comparison.

Fix ANY deterministic sequence of reference transpositions a_1,...,a_L and a
reference entrance deck. Draw the compatible instructions independently,
conditional on these gates. If another entrance deck has positive even
transposition distance b, then, with L=N^2 and N>=3,

    P(distance drops by at least two by time L) >= b^2/(512 N^2).       (1)

Consequently the mean first-drop time for an infinite prescribed sequence is
at most 512 N^4/b^2, uniformly over its tail and entrance states. Applying the
same common maps to all entrance decks of the reference parity synchronizes
all of them within C N^4 log N physical gates with probability at least 15/16.

## Relative kernel

Normalize the current reference deck to identity and write q for the relative
permutation. For reference a=(u,v), the two ordinary orientations (u,v),(v,u)
each have probability d/N^2, d=binom(N,2), with a uniform auxiliary eta. For
orientation (u,v), put x=q^{-1}(u):

    q' = a q (x v),  if x != v;
    q' = a q eta,    if x == v.                                (2)

The second case is called an ordinary reset. A reference fallback at j has
probability 1/N^2 for each j. It gives a q a when q fixes j, and otherwise

    q' = a q (q^{-1}(j),j).                                    (3)

The latter cuts j out of its q-cycle before left multiplication by a. All
common instructions are nonexpansive and preserve even relative parity.
Let T be the first time D(q) falls below its initial even value b.

An ordinary encounter means that u and v belong to the same nontrivial
q-cycle. If this cycle has length at least three, at least one of the two
orientations gives an immediate drop by two. Any orientation not doing so is
a reset. If the cycle has length two, both orientations reset. The residual
a q then has distance b-1, and uniform eta splits one of its cycles with
probability at least

    h=(b-1)/d,                                                 (4)

because sum_C binom(|C|,2) >= sum_C (|C|-1)=b-1.

## A backward voter identity

Independently at each time t, let M_t be either a fair oriented collapse along
a_t with probability alpha, or the full swap a_t with probability 1-alpha.
A collapse (u,v) sends v to u and fixes other vertices. Put
F_{t+1:L}=M_L o ... o M_{t+1}. Then

    sum_t P(F_{t+1:L}(u_t) != F_{t+1:L}(v_t))
        <= (N^2-N)/(2 alpha).                                 (5)

Proof: run backward from N distinct vertex colors. The color at x at time t
is F_{t+1:L}(x). Precomposing with a swap preserves the sum of squared color
class sizes. If endpoint colors differ, their sizes A,B change by either
(+1,-1) or (-1,+1). The corresponding energy increments average exactly 2.
Thus the expected increment is 2 alpha times the endpoint-disagreement
probability. The initial energy is N and the final energy is at most N^2.
Telescoping proves (5), without assumptions on the reference edge sequence.

## Tagged forest and transport

Before T maintain a forest of tagged edges on [N], each edge having both
endpoints in one q-cycle. Start with no edges. An edge's tag records its birth.
The forest therefore has at most b edges.

* Ordinary update between different q-cycles: transport every vertex by the
  collapse v -> u corresponding to its orientation. The actual operation
  merges those cycles after deleting v. Identifying vertices of distinct
  forest components preserves acyclicity and distinct edge tags.
* Reference fallback at a moved j: delete every edge incident to j; transport
  all remaining vertices by the full swap a; add a new tagged edge a, unless
  this step is T. Cutting j preserves the other within-cycle relations. If
  there is no drop, left multiplication by a joins distinct resulting cycles,
  so the added edge joins distinct forest components.
* Reference fallback at a fixed j: transport all vertices by a, as the actual
  permutation is conjugated by a.
* Ordinary encounter: erase all tagged edges in the encountered q-cycle. If
  the update is a noncontracting reset, retained tags are outside that cycle;
  multiplication by eta joins residual cycles and leaves those tags valid.
  A length-two encounter erases at most one tag; any longer encounter erases
  at most b. At a drop stop the real forest.

In addition count a virtual birth if the first-drop step is a moved-label
fallback. There are then at most b+1 tags to charge to the first drop.

For one newly born edge a_t, independently of whether it is later erased,
follow two virtual marked vertices from its endpoints using ordinary collapse
and fallback swap. Kill this virtual certificate if a reference fallback
selects either current mark before they meet. While the marks are distinct,
this killing probability is exactly 2/N^2 at each step. Conditional on avoiding
that kill at one step, the map law is independent of the current marks:

    r=1-2/N^2,
    alpha=(N^2-N)/(N^2-2),
    P(swap | not killed)=(N-2)/(N^2-2).                        (6)

After real-tag erasure or T the virtual marks still use the future independent
instructions. Until erasure, their positions agree with the real endpoints.
In particular, a useful virtual certificate cannot be lost to a fallback while
its real tag is active. An ordinary reset in another cycle fixes both marks;
its collapse also fixes them. Their first virtual meeting must therefore be
preceded by real-tag erasure at an encounter, or by T.

Call a birth useful when the virtual marks meet by time L without a prior
kill. Let w_t be this future-event probability for a birth at t; it depends
only on the prescribed suffix. With h_t the coalescence probability under the
normalized map law (6),

    w_t >= r^(L-t) h_t >= r^L h_t.

This inequality follows by weighting an auxiliary meeting at time k by r^k;
no avoidance condition is imposed after the marks meet. For L=N^2, (5) gives
sum_t h_t >= (N^2+2)/2. Since r^(N^2)>=1/16 for N>=2,

    sum_t w_t >= N^2/32.                                      (7)

## Counting useful births without survival conditioning

Write p=P(T<=L), and let U be the number of useful births at times t<=min(T,L),
including the virtual birth at T when applicable. Before T the support s is
at least b+1. A moved-label fallback occurs with probability s/N^2. The future
virtual event is independent of this birth and its past. Therefore

    E U = sum_t E[1_{T>=t} s_{t-1}/N^2] w_t
        >= (b+1)(1-p)/32.                                    (8)

The use of a virtual future is essential: we do not condition its law on no
later discrepancy contraction.

Let R count ordinary length-two encounters and H ordinary longer encounters,
up to and including T or the horizon L. The forest rules imply pathwise

    U <= R + b H + (b+1) 1_{T<=L}.                            (9)

The estimate can overcount a final contracting encounter, which is harmless.
At a longer encounter, its cycle and ordinary status are known before the fair
orientation is drawn. At least one orientation contracts, so E H<=2p. At a
length-two encounter the reset eta is still fresh, so (4) and disjointness of
first-drop events give p>=h E R. Thus

    E U <= E R + (3b+1)p,
    p >= [(b+1)h/32] / [1+(3b+1)h+(b+1)h/32].                 (10)

For 2<=b<=N-1, (3b+1)h<=6, (b+1)h/32<1/16, and b^2-1>=3b^2/4.
These imply the conservative bound (1). The proof is uniform in every fixed
suffix, so block restarting gives the stated first-drop mean bound.

## Synchronization of all current images

Use deterministic radius phases r=R,R/2,...,2, with R the least power of two
at least N. Conditional on the entire phase-start history, if preceding phases
succeeded, there are at most 2d^r<=2N^(2r) distinct current deck images.
Coincident images remain coincident. In any block of N^2 reference gates,
until a representative reaches distance at most r/2, (1) gives a decrease of
at least two with probability at least r^2/(2048 N^2).

Allocate ceil(131072 N^2 log N/r) blocks to this phase. At most ceil(r/4)
successes suffice, while Bernoulli thinning gives mean at least 64r log N.
The binomial lower-tail failure bound is at most N^(-8r). A union bound over
current images gives at most 2N^(-6r), and summing over phases is less than
1/16. The final radius is at most one and is even, hence zero. Since
sum_r 1/r<1, the total physical length is O(N^4 log N).

The entire shared history may be conditioned on: all future compatible
instructions remain independent with their prescribed gate laws. No separate
root-dependent coupling is used.

## Transfer to the original circuit chains

Only one front square is now needed. From a word of length m>=2d, choose
positions i<j uniformly. Bring the j-th gate b to the front by fixed right
Hurwitz moves, then bring the shifted original i-th gate to the front. If that
original gate was a, put c=b a b. The resulting front pair is (c,c b c),
equal exactly when c=b, equivalently a=b. If gate multiplicities are n_e, the equality probability is

    sum_e n_e(n_e-1)/[m(m-1)]
      >= (m-d)/[d(m-1)] >= 1/(2d).                            (11)

For each chosen position pair this is a fixed bijective braid schedule of
O(m) legal pair moves, padded by holds; it preserves the uniform law at every
unconditioned physical stage. The prepared core has identity product whenever
the front pair is equal.

Draw a uniform even reference root and compatible core instructions. If both
core halves have length at least C N^4 log N, they synchronize with joint
probability at least 7/8, pointwise in the prepared core and root. Condition
the whole preparation/root/instruction experiment per original input on the
front square and both synchronizations. Acceptance is at least 7/(16d), so
the previous conservative delta=3/(16d) remains valid. The RS.5 encoding
calculation uses only stationary final-word marginals, this acceptance bound,
and unique even fixed root; no invertibility of random preparation histories
is assumed. Thus its density bound 16/3 and all subsequent comparison estimates
are unchanged.

For N>=3 and every even m>=C N^4 log N, the pair and K345 kernels therefore
satisfy

    conductance >= c/(m^3 d^4),
    gap >= c/(m^5 d^4),
    t_mix(epsilon) <= C m^5 d^4 [m log d+log(1/epsilon)].         (12)

These are worst-case statements for the global uniform identity law. The
explicit sparse slow band is unchanged. Odd m gives an empty identity fiber;
m=0 and N=2 at even m are singleton cases; at m=2 K345 has no available window.
Those small and near-minimal regimes are not covered by this sufficient dense
threshold. Complexity is polynomial in explicit N,m, not log_2 N wires.

## First unresolved improvement

The forest proof uses only the reset splitting probability (b-1)/d. Replacing
it by a controlled multi-step mechanism with effective probability of order
b/N could yield N^3 log N after staging. A favorable fixed-gate excursion has
that extra factor N, but changing prescribed gates invalidates its fixed-buffer
classification. A reset's surviving pair cannot simply be declared uniform
conditional on avoiding earlier encounters. No uniform N^3 log N theorem is
claimed here.
