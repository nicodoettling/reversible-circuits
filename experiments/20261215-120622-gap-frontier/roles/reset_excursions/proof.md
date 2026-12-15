# Uniform reset contraction at distance two

Status: **proved; independent dense_preparation audit passed**. See ../dense_alternatives/reset-audit.md and its independent literal-instruction checker. This is an auxiliary common-instruction coupling theorem, not yet an improved all-root dense threshold.

## Statement and conventions

Products act rightmost first. Let N>=3 and d=binom(N,2). Fix a deterministic reference word a_1,...,a_L of transpositions, L=N^2, and use independent compatible common instructions exactly as in (DM.3)/(MF.4). Normalize the entrance reference deck to identity. Fix a transposition r, independently draw a uniform transposition eta, and start a second deck at q_0=r eta. Include the event q_0=id as immediate success. Then

    P(q_t=id for some 0<=t<=N^2) >= 1/(256 N).

The statement is unconditioned in eta. In particular it applies at an actual reset before its fresh auxiliary transposition is exposed. It does not assert that eta remains uniform after conditioning on reset survival.

Dependencies: nonexpansion of absolute transposition distance under every common instruction; parity preservation; the independent compatible-instruction law; the backward copying identity (MF.2). All are proved inputs in the current manuscript. No literature or empirical hypothesis is used.

## 1. A uniform odd middle deck

Introduce a third entrance deck z_0=eta and apply the same instructions to all three decks. Initially D(id,z_0)=D(z_0,q_0)=1. Nonexpansion and odd parity imply that both distances remain exactly one. Thus R_t=p_t^{-1}z_t is always a transposition; before the second deck coalesces, it is a geodesic transposition of the relative discrepancy q_t=p_t^{-1}Q_t (where Q_t denotes the physical second deck): D(R_t q_t)=1 and D(q_t)=2. Its two endpoints consequently belong to one nontrivial q_t-cycle.

For every prescribed gate a, the Markov kernel K_a of R has the following entries. Put w=(N-1)/(2N). All omitted entries are zero.

* From R=a, K_a(a,a)=(N+2)/N^2 and K_a(a,s)=2/N^2 for every other transposition s.
* If R is disjoint from a, K_a(R,R)=1-2/N^2 and K_a(R,a)=2/N^2.
* If R and a share one endpoint, writing R*=aRa,

      K_a(R,R)=w,
      K_a(R,R*)=w+(N-2)/N^2,
      K_a(R,a)=2/N^2.

These follow directly by summing the two ordinary orientations and N reference-fallback labels. The column of a sums to 1/N+2d/N^2=1. A disjoint column sums to 1-2/N^2+2/N^2=1. An overlapping column sums to 2w+(N-2)/N^2+2/N^2=1. Thus K_a is doubly stochastic. Since R_0=eta is uniform, R_t is uniform at every deterministic time, including on trajectories where the second deck has already coalesced.

This exact invariant is what removes the earlier-reset bias.

## 2. Three-mark births

Let T be the first coalescence time, allowing T=0, and let p=P(T<=L). Before T, q is either a three-cycle or a product of two disjoint transpositions. Let R be its geodesic transposition supplied above. There is at least one moved vertex j outside R's two endpoints. Cutting such a j out of q leaves exactly R. Therefore a reference fallback at such a j gives q'=aR.

Call this a birth if a and R share exactly one endpoint. Its output is a three-cycle, whose three vertices are the union of the endpoints of a and R. Mark all three, and distinguish the pair consisting of the endpoints of a. A birth itself does not contract.

For uniform R, the probability of sharing exactly one endpoint with a fixed a is

    c_N = 2(N-2)/d = 4(N-2)/(N(N-1)) >= 2/N.

At time t, the probability of a birth is at least

    N^{-2} P(T>=t and R_{t-1} overlaps a_t exactly once)
       >= N^{-2}(c_N-p).

If c_N-p<0 the eventual lower bound is automatic, so only the nonnegative case matters. The subtraction uses the unconditional uniform marginal of R; no survival-conditioned uniformity is claimed.

## 3. Virtual certificates

For each birth, continue its three marks on an unconditioned virtual future using the ordinary oriented collapse and reference-fallback full swap. Kill its certificate if a fallback selects any of the three distinct marks before their first collision. Stop the virtual certificate at the first collision.

Before collision, killing has constant probability 3/N^2 per step. Conditional on avoiding a kill, the map law is independent of the mark locations, with

    r_3 = 1-3/N^2,
    alpha_3 = (N^2-N)/(N^2-3)

for survival and ordinary collapse respectively. The remaining probability gives the full swap. Let h_t be the probability that the two distinguished endpoints of a_t coalesce by time L under this normalized map law. A collision of any of the three marks occurs no later than their distinguished-pair collision. Therefore the certificate succeeds with probability at least

    w_t = r_3^L h_t,

uniformly in the third vertex and independently of the birth history. The virtual future continues after real-tag erasure or after T, so there is no conditioning on real survival.

By backward copying,

    sum_t h_t >= L-(N^2-N)/(2 alpha_3) = (N^2+3)/2.

For N>=3, (1-3/N^2)^{N^2} >= (2/3)^9 >1/64. Consequently

    sum_t w_t >= N^2/128.

Until real-tag erasure, its three vertices remain in one cycle. An ordinary update between different cycles transports them injectively by its collapse. A fixed-label fallback transports them by its full swap. A moved fallback selects one of the three current support vertices and kills the certificate. An ordinary encounter in that three-cycle erases the real tag; at least one fair orientation contracts. Thus every successful virtual certificate is charged to a long-cycle encounter or to the first distance drop.

## 4. Counting and contraction

Let U count births before T whose virtual certificates succeed by time L. Conditional independence of future certificates gives

    E U >= (c_N-p)/128.

At D=2, a new moved fallback kills any previous active triple: an active triple is the complete support of the current three-cycle. Hence distinct useful births cannot remain simultaneously active. Each long-cycle encounter erases at most one useful triple. At most one active useful triple can instead be charged to T. If H counts long-cycle ordinary encounters up to T, including a contracting final encounter, then

    U <= H + 1_{T<=L}.

At each such encounter the orientation is fair and still unexposed, and at least one orientation contracts. First-contraction events are disjoint, so E H<=2p. Therefore

    (c_N-p)/128 <= 3p,
    p >= c_N/385 >= 2/(385N) >= 1/(256N).

This proves the stated reset lemma.

## 5. Consequence for arbitrary initial distance two

The existing forest argument, stopped at the first ordinary encounter or drop rather than the first drop, gives probability at least 1/33 of reaching such a stop within N^2 prescribed gates. Indeed its useful-birth expectation is at least (b+1)(1-p_*)/32, whereas at the stop at most b+1 useful births can be charged, so p_*>=1/33; use b=2.

At an encounter either the current instruction contracts directly or it resets with a fresh uniform eta and residual r of distance one. Applying the reset lemma before exposing eta, with the following N^2 gates as its suffix, proves for every initial distance-two deck and arbitrary prescribed reference word of length 2N^2:

    P(coalescence by 2N^2) >= 1/(8448N).

Restarting at deterministic blocks gives

    P(T > 2kN^2) <= (1-1/(8448N))^k,
    E T <= 16896 N^3.

This proves uniform distance-two coupling in O(N^3), including changing prescribed gates. It does not by itself prove all-root synchronization in O(N^3 log N); larger distances still require an argument.

## Boundaries and exact falsification checks

N=2 has no distinct same-parity distance-two deck. For N=3 the proof and constants apply, including the reset's immediate-success mass 1/d. Odd m, m=0 and m=2 are global-fiber cases outside this auxiliary lemma; no new claim about those fibers is made.

The exhaustive checker verify_reset_middle.py verifies all K_a rows and column sums and all displayed transition formulas for N=3,...,8. It also checks every distance-two q=r eta, every geodesic r so generated, every moved j outside r, and every overlapping birth gate a. Output is reset_middle_checks.json. These finite checks support the algebra but are not the proof.


## 6. Geodesic lifting and the accepted phase improvement

For any entrance discrepancy q at positive even distance b, choose an even middle deck z on a geodesic from p to q with D(p,z)=2 and D(z,q)=b-2. Apply the same prescribed-reference instructions to p,z,q. When z coalesces with p, nonexpansion gives

    D(p_t,q_t)=D(z_t,q_t)<=b-2.

Therefore the distance-two block theorem gives, uniformly at every even b,

    P(one drop within 2N^2 gates) >= 1/(8448N).

This argument needs no uniform law for the auxiliary middle deck and does not change the prescribed reference. It is the clean lifting observation from the independent dense_preparation audit.

Together with (MF.3), over blocks of 2N^2 physical gates the available success probability at distance b is at least an absolute constant times

    max{b^2/N^2, 1/N}.

In the standard radius phase r, until an image reaches radius r/2 its success probability is at least a constant times max{r^2/N^2,1/N}. There are at most 2N^{2r} current images and O(r) successful drops suffice. Thus O(r log N / max{r^2/N^2,1/N}) blocks give the usual N^{-8r} per-image failure probability. The physical phase length is

    O(min{N^4/r,N^3 r} log N).

The expressions cross at r=sqrt(N). Summing over dyadic radii gives O(N^(7/2) log N), with geometrically decaying tails on both sides. This preserves all-root synchronization and therefore the unique-root instruction encoding. The existing one-square preparation and hybrid-flow comparison apply unchanged.

The more involved general-reset star argument is saved separately in general_star_exploration.md. It passed local exact checks and an analytic audit, but is unnecessary for this accepted N^(7/2) argument.
