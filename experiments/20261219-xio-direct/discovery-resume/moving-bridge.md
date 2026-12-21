# Constant-factor wrapping and a moving-line comparison bound

21 December 2026 on 146675c with direct drafts.
[Checkpoint](moving-bridge-checkpoint.md), [Q217](../marker-bath.md),
[spatial issuer](spatial-issuer.md), [contract](../plan.md).

**Proved path, amplification improvement and quantitative
comparison inequality. No general estimate of the required
moving bridges.** This uses the private spelling on every
actual run. The additional lines below are comparison devices;
they require no second source at issuance. Positive n-wire
NOT/CNOT/Toffoli, distinct wires, unordered controls, rightmost
acts first, N=2^n, any fixed polynomial initial bound s(n).

## 1. A flat frontier

Use the Q217 three-bit shape C and T=(0 1)(3 4) on every
row. Replace the prefix tree alphabet by the following A:

* identity and all elementary gates;
* all double swaps of four points;
* T on the rows <j, or on rows >=j, for 0<=j<=R=N/8,
  called U_j and V_j respectively.

Merge identical letters by table. Every letter is involutory
and |A|=O(N^4). Prefix and suffix intervals are disjoint
unions of O(n) binary prefixes, so these labels have actual
poly(n) cost by the Q217 Section 1 construction. At R=1
the whole operation is sparse; we use n>=4 eventually.

Take ANY A-spellings W,Z of the same C with at most m
letters. No bound on their lengths in elementary gates is
needed at this point. Set l=4m+4. Start at W^(-1) T W,
padding to l by identities. Keep a final T outside. In
the proof consider the words

    Z^(-1) U_j Z W^(-1) V_j W,                0<=j<=R.        (M1)

At j=0 the extra Z^(-1) I Z is obtainable by inserting
matching pairs into blanks. At j=R cancel W^(-1) I W.
Between successive j write D_j for the double swap on row j.
Split V_j into D_j V_(j+1). Slide D_j to the left through
Z W^(-1), changing it by conjugation at each letter. The
letter at the other end is exactly D_j, because Z W^(-1)
is the identity. Fold U_j D_j to U_(j+1). There is no
recursive representation of a completed or pending sibling.
This proof does not commute a permutation through a whole
word in a single heat-bath move.

Even the following smaller two-slot classes suffice: take
the equivalence closure on A^2 of identity slides, insertion
or deletion of equal letters in two blank slots, the two
interval edits with the appropriate blank, and

    g D <-> (g D g^(-1)) g,          g in A, D a double swap.

All replacements preserve the exact product. One spare blank
can shuttle along the middle window: extend V on the left,
move D to U, fold, and move the released blank back. The
interior costs at most 2(2m+2)+2 slides or edits per j
with packed sides. To avoid any packing convention one can
allow l^2 slides before each edit, giving the safe path
bound L=100 N(l+1)^3. All intermediate states fit l, including
insertion at the ends. Equalities of products with a blank
or a marker that is itself a double swap introduce no problem.
No data in (M1) is required to generate a single trial.

For the actual emitter use uniform adjacent-pair heat bath
on these classes or the full product classes as in Q217.
One can also use the positive weighted version in
[spatial-issuer Sections 3-4](spatial-issuer.md). The path
condition required there holds also for the new starts.
Run the selected kernel for a public bounded poly(N) number
of steps and concatenate the held T. The resulting **A-word**
still implements C by (217.1). Do not expand any letters yet.

## 2. A vanishing one-round gap suffices

Set m_0=2^ceil(n^(3/4)) eventually as in Q217; elementary
words are also A-words. Put

    m_(j+1)=4m_j+5,       h=floor(n/16).

The largest m_j is at most (m_0+2)4^h=2^(n/8+o(n)).
The number of rounds is linear, not logarithmic. Expand the
alphabet canonically **only after** the last round. The
price is still <=N^(1/2-2/64) eventually. The fixed factors
for Q134 initialization, affine relabeling and its reversal
fit these bounds. This works with all A words of the given
length, not by assuming later starts contain only elementary
gates.

Suppose that, for every two eligible A starts at stage j, the
line distributions have distance <=delta_j, with common step
bound polynomial in N. More generally the bound can hold on
the support of a stated coupling. Same C, no common syntax
or common length required. Maximal coupling at each stage
until meeting and equal coins afterwards give distance

    <= product_(j<h) delta_j                                  (M2)

in the ideal chain. Thus a uniform delta_j=o(1) already
suffices: the negative base-two log divided by n tends to
infinity. It even suffices for a positive fraction of the
stages, using bound one elsewhere. A fixed constant <1 on
all stages would not suffice in this argument. Capped
rational draws add negligible error over all stages. Every
hold preserves correctness. Poly(N) work includes even
explicit alphabet enumeration and the (possibly exponential
in n) line lengths.

This changes only the reader step of Q217 Section 3: use
Q134 on the original word or inverse as requested, wrap
the conjugated shape, restore coordinates and apply its
Q185 singleton assembly at alpha=1/64. Thus conditional on
(M2) being negligible, the eventual length is
2^floor((1-1/(64*20000))n) on n wires. The polynomial union
over readers is valid by taking common histories up to first
disagreement; include both inputs and polynomially many
fresh words. Use the same verification, sparse repair,
padding, fallback and finite conventions. These are imports
of the indicated internal compiler lemmas. There is no B
oracle or assumption about a stationary word law here.

## 3. Replace transformation entropy by a cost for evolving lines

Let K be any finite Markov kernel. A and B in this section
denote two initial **states**, not alphabets. Fix an integer
horizon t. Couple two walkers starting at A and B, and run any
number of auxiliary walkers. They need only have conditional
next-state law K given the whole past and present; their
next steps need not be independent or use a common permutation.
They can be recruited at adaptive times at arbitrary states
and retired. Never retire the two endpoints before t.
All births, including duplications, and retirements at time u
precede the draw for transition u to u+1; a retirement can
also occur on arrival at u+1. Charge one per walker ever
started. Let B0 be an upper bound on the expected total
charge, including the two endpoints. Use bounded processes
here.

At time u<t form the undirected graph on states with
conductances, for z!=w,

    c_u(z,w) = sum_(active a) K(X_u^a,z) K(X_u^a,w).           (M3)

Any state can be a vertex even when no walker occupies it.
In particular one walker pays for the **whole clique of its
possible next states**. On a good event determined at u,
let there be a unit flow from X_u^1 to X_u^2 of cost

    R_u = sum_{unordered z,w} flow(z,w)^2 / c_u(z,w)

using positive conductances, with zero flow at coincident
endpoints. Take R_u=0 on the bad event. With U independently
uniform on 0,...,t-1, write delta=Pr[bad at U]. Then

    TV(K^t(A,.), K^t(B,.))
         <= delta + sqrt(B0 E R_U / (4t)).                    (M4)

This is a **root bound**. No assertion about a global gap,
coupling all possible starts or the entropy of an induced
permutation group is required. The construction of walkers
and events can even be for each fixed terminal test.

Proof. For f in [0,1] put f_u=K^(t-u) f. On each active
trajectory f_u(X_u) is a martingale from its birth until
retirement. The expected sum of its conditional one-step
variances, given the information at birth, is at most 1/4:
telescope second moments until stopping; the final variable
is in [0,1] with its original conditional mean. Thus

    sum_(u<t) E sum_a Var_(K(X_u^a,.)) f_(u+1) <= B0/4.       (M5)

For any function g the inner variance sum is exactly
sum_{z<w} c_u(z,w)(g(z)-g(w))^2. The flow estimate therefore
bounds |f_(u+1)(X_u^1)-f_(u+1)(X_u^2)| on good events.
This compares **one step earlier in the time exponent**:
at every u its signed expectation is
K^(t-1)f(A)-K^(t-1)f(B). Average over u, charge one on
bad events and use Cauchy-Schwarz and (M5). This proves
the stronger t-1 version of (M4); applying K once more
cannot increase TV. This indexing avoids assuming
f_(u+1)(X_u)=f_u(X_u).

For a lazy choice with self-loop probability >=1/2 and
every allowed neighbor probability >=1/(2D), a path of
length L' along occupied states costs <=4D L' by taking
a simple path. Indeed each edge needs only **one** occupied
end, and a unit flow has no squared length loss. For uniform
Q217 take D=(l-1)|A|^2 and mix in an extra half hold.
Disconnected values with no usable path can be charged
to delta. In particular with a fixed polynomial pool and
fixed polynomial path bound, a uniformly random evolving
time being good with probability 1-o(1) suffices once
t is a sufficiently larger polynomial. Alternatively one
can recruit and retire over time with B0 E R_U=o(t).
It is the product averaged in (M4), not merely separate
statements of polynomial size, that matters.

The path (M1) gives a pool **at time zero**. Refreshing
every path independently at every time or re-inserting its
middle states afresh each time need not meet (M4). The
entropy of a single evolved line cannot just replace H_t
in Q217 (217.3). The variance argument tracks precisely
which intermediates have been paid for and does not
silently assume a closed action on that initial pool.

## 4. Fractional renewal, with no tracking of labeled walkers

The following can charge much less than transporting any one
chosen path. For example, mass can merge and split at will,
and intermediate states with zero net demand may be used in a
flow even if not yet reached by either endpoint. Let

    p_u = K^u(A,.),     q_u = K^u(B,.).

Choose arbitrary nonnegative finite row measures w_0,...,w_(t-1)
and charge

    b = |w_0| + sum_(1<=u<t) |(w_u-w_(u-1) K)_+|,              (M6)

where bars denote total mass. A portion of the old supply
can be discarded without cost; a change in allocation is
charged only for what the propagated old mass does not cover.
At time u replace (M3) by

    c_u(z,w)=sum_x w_u(x) K(x,z) K(x,w).

Send any signed flow with divergence p_u-q_u-r_u, with
sum r_u=0 and ||r_u||_1<=2 delta_u. Charge its squared
flow cost R_u in these conductances. Then

    TV(K^(t-1)(A,.), K^(t-1)(B,.))
       <= (sum delta_u)/t + sqrt(b sum R_u)/(2t).              (M7)

Indeed let g_u=(f_u-1/2)^2<=1/4. The energy from (M5) with
these masses telescopes by the exact identity

    sum_u w_u Var_K(f_(u+1))
      = sum_u (w_u K g_(u+1) - w_u g_u).

It is at most [|w_(t-1)| + sum_(1<=u<t)
|(w_(u-1) K-w_u)_+|]/4=b/4, using conservation of total
mass. Pair each divergence with f_(u+1); the omitted term
costs <=delta_u. Average and use Cauchy-Schwarz as before.
This proof does not require conditional independence of any
random transformations on a component.

In particular one can give every state of the initial flat
frontier path unit mass, propagate the *sum* by K and never
recruit. The charge is at most L+1. If at uniform time U a
flow for these evolved demands of mean cost o(t/(L+1))
exists up to mean discarded mass o(1), the required
comparison follows. This is a sufficient estimate, not
deduced by translating the old path independently on every
edge. At the opposite extreme a fresh unit-weight path of
length L each step can cost order t L in (M6).

## 5. A local way of propagating the variance budget

Here is a different sufficient route for the specific spatial
kernel, involving no laws of long lines in its inequality.
Write k=l-1, P_i for the stochastic update on pair i, and
K=sum_i P_i/k. Take positive rational weights on the letters
as in the spatial proof or use the uniform law. Write

    V_i(g)(x)=P_i(g^2)(x)-(P_i g(x))^2,   V=sum_i V_i.

For each adjacent i,j=i+1 ask for the pointwise inequality
on the three slots, for every real table g there:

    V_i(P_j g) + V_j(P_i g)
     <= P_j V_i(g) + P_i V_j(g) + a_ij V_i(g)+a_ji V_j(g).    (M8)

The a's may vary with the two sites. A sufficient budget is
sum_(j adjacent i) a_ij<=1 for every i. This is a separate
test from the singular-value criterion: (M8) is pointwise,
not integrated against a stationary law. For specified rational
parameters it is just PSD of one rational form for each starting
triple, by expanding the local variances. It can also be grouped
on longer windows by adding the forms before testing.

Indeed V_i(Kg)<=sum_j V_i(P_j g)/k by convexity of variance.
The j=i term is zero by projection. For a disjoint j use
V_i(P_j g)<=P_j V_i(g) by the same convexity with a common
external update. Sum (M8) over neighboring pairs. The terms
P_i V_i(g)=V_i(g) saved on the diagonal pay the indicated
budget. This proves V(Kg)<=K V(g), hence by induction

    t V(K^(t-1) f)
     <= sum_(u<t) K^u V(K^(t-1-u) f)
     <= k (K^t f^2 - (K^t f)^2) <= k/4.                       (M9)

For the middle inequality use V(g)/k<=Var_K(g) and telescope.
Thus local inequalities keeping the variances from growing
already suffice; no strict contraction in (M8) is needed.
If the least conditional mass of a class member is a>0, the
values of K^(t-1) f at two states in that class differ by at
most 2 sqrt(k/(4ta)) by subtracting the class mean. A path
of length L gives TV <= L sqrt(k/(ta)). Here a>=|A|^(-2)
for the uniform rule, so a polynomial t suffices. Another
option is pointwise allocation of the diagonal slack per
triple, with the budget still holding on every four-slot
configuration. The calculation does not assume every
pair heat bath automatically satisfies (M8).

**Remaining obligation.** I have not established the
moving-flow or local variance bounds for a rule set
connecting all required starts. These are inequalities to
prove for an actual construction, not new hypotheses on
cryptography. The unrestricted path and flat-frontier
wrapper lower the required single-round accuracy, but do
not by themselves control the rate.
