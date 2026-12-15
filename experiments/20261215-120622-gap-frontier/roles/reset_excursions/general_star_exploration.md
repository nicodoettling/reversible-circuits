# Extension: a uniform reset gives progress at every distance

Status: **proof candidate under independent audit**. This section extends the preceding distance-two proof; its constants are deliberately conservative.

## General reset statement

Let b be positive and even, 2<=b<=N-1. Fix any odd permutation r of absolute transposition length b-1. Draw eta uniformly from all transpositions, set q_0=r eta, and keep the same prescribed suffix of N^2 reference gates. Count |q_0|<=b-2 as immediate success. Then

    P(|q_t|<=b-2 for some 0<=t<=N^2) >= 1/(512N).

Choose the middle deck z_0=eta. Its distance from the reference remains one, and its distance from q_0 is |eta r eta|=b-1, so that latter distance remains at most b-1. Before the first drop T, triangle inequality forces R_t=p_t^{-1}z_t to be geodesic in q_t, i.e. |R_t q_t|=b-1. In particular its two endpoints are in the same q_t-cycle. The uniform marginal of R_t is unchanged from the distance-two proof.

## Star invariant

Maintain a collection of tagged triples with a common core consisting of the two current endpoints of R, and distinct third vertices called leaves. All core vertices and leaves belong to one q-cycle. Start with no tags. At most b-1 leaves are present, since their common cycle has length at most b+1.

* At an ordinary update between different q-cycles, transport all marked vertices by its oriented collapse. This is injective on the common marked cycle and takes the core exactly to the endpoints of the updated R.
* At an ordinary encounter outside the marked core-cycle, the collapse fixes all marks. If it resets without a drop, the new auxiliary transposition only joins residual cycles, so the marks remain together and R is unchanged.
* At an ordinary encounter in the marked core-cycle, erase all tags. Such an encounter is a long-cycle encounter whenever any tags are present.
* At a fixed-label reference fallback, transport all marks by the full swap a; the core becomes aRa.
* At a moved-label fallback at a core endpoint, erase every tag. Each old virtual certificate is killed by that selected core vertex.
* At a moved-label fallback j outside the core, delete its leaf if present and transport all remaining marks by the full swap a. The core again becomes aRa. If a overlaps the old core in exactly one endpoint, make a birth: add a new tag with leaf equal to the old common endpoint and core aRa. If a drop occurs, this is only a virtual birth charged to the stopping step.

For the last rule, cut j out of q first. The core endpoints remain together. If left multiplication by a does not decrease distance, a joins distinct cycles of the cut permutation. Consequently its noncore endpoint is outside the cut core-cycle. If that vertex was an old leaf, it had to be j and was already deleted. After full-swap transport, no surviving old leaf equals the new leaf. The new core and leaf lie in the joined cycle. Thus the distinct-leaf star invariant holds.

The preceding rules agree with the actual updated middle deck. In particular its special ordinary reset happens only when R=a, which is an encounter in the core-cycle and therefore clears the existing star.

## Birth rate and charging

Before T there are at least b+1 moved labels, and exactly two core endpoints. Each moved fallback outside the core is available at probability N^{-2}. For any prescribed a, a uniform R overlaps a once with probability c_N>=2/N. Thus the birth probability at time t, including a virtual birth on the drop step, is at least

    (b-1) N^{-2} P(T>=t and R_{t-1} overlaps a_t once)
       >= (b-1) N^{-2} (c_N-p),

where p=P(T<=N^2).

Each triple uses the same unconditioned three-mark virtual certificate as above, with normalized collapse probability alpha_3 and kill probability 3/N^2. The lower bound w_t=r_3^{N^2} h_t is uniform in its leaf, and sum_t w_t>=N^2/128. Therefore

    E U >= (b-1)(c_N-p)/128.

A successful certificate cannot be erased by a fallback at one of its marks. Apart from the first drop, it must be charged to an ordinary encounter in its real marked cycle. Such an encounter is long and erases at most b-1 active triples. At the drop there are at most b-1 old tags plus one additional virtual birth. With H the number of long-cycle encounters before stopping,

    U <= (b-1)H+b 1_{T<=N^2},
    E U <= (3b-2)p.

As before E H<=2p uses the unexposed fair orientation and disjoint first-drop events. Combining gives

    p >= (b-1)c_N / [128(3b-2)+(b-1)]
      = c_N / [385+128/(b-1)]
      >= 2/(513N) >= 1/(512N).

The final inequality is loose but valid. This proves the claimed b-independent reset bound if the stated star invariant is accepted.

## Uniform one-drop and staged consequence

Stopping the old forest argument at the first encounter or drop gives success probability at least 1/33 in N^2 gates, uniformly in b. At that stopping instruction either there is a direct drop or a reset with a residual permutation of distance b-1 and a fresh uniform eta. Applying the general reset lemma before exposing eta gives

    P(one drop within 2N^2 gates) >= 1/(16896N).

Together with (MF.3), over blocks of 2N^2 physical gates the available success probability at distance b is at least an absolute constant times

    max{ b^2/N^2, 1/N }.

The standard radius phase r, with O(N^{2r}) current images, consequently needs O(r log N / max{r^2/N^2,1/N}) such blocks. Its physical length is

    O( min{N^4/r, N^3 r} log N ).

Summing over dyadic r gives O(N^(7/2) log N), since the two expressions cross at r=sqrt(N), and both tails are geometric. This preserves genuine all-root synchronization, rather than only pairwise coupling. The existing one-square preparation and hybrid-flow argument would then lower the sufficient dense length from N^4 log N to N^(7/2) log N, with the same conductance and gap exponents, subject to coordinator audit and integration.

This does not attain the N^3 log N target. The remaining factor sqrt(N) is concentrated near radius sqrt(N): a block-progress bound of order b/N would remove the polynomial loss. With the present dyadic-radius proof it would give O(N^3 log^2 N), not automatically O(N^3 log N); removing the extra logarithm would need a further scheduling or entropy argument.
