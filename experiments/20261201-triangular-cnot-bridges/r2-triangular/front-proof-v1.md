# Disjoint-row literal switch sampler with a shorter threshold, F1

This supplement replaces only the layout and its statistical estimate in
coordinator/long-proof-v1.md (SHA-256
4a9667d47ff19c60f6a62712f79491d56fd76e3ba902a05d8af89e899237cafe).
The exact fair-bit expected-time E1 theorem and shared-interval ideas are
outside F1. The model T0 and the stated elementary good-skeleton pivot lemma
are its dependencies. The interval scheduler and literal decoder entry point
are given in front_v1.py. This is a new internally proposed theorem pending
nonauthor review. It uses no external mixing theorem.

## Statement and deterministic layout

Fix n≥3, k=n−1, N=nk/2, integer p≥1, H=k+p+6. Put

    S=kH,   T=40 k² H,   F(n,p)=(k−1)(S+T).

For every even L≥F(n,p), the algorithm is strict polynomial bit time in
n,L,p, returns length L and identity on every tape, and has TV distance at
most 2^{-p} from the uniform triangular identity-word law. F(n,p) has order
n³(n+p). For 0<ε<1 use p=ceil(log₂(1/ε)) under the mission's binary
fraction convention. Empty and one-symbol cases, odd rejection and the
length-two direct routine use the original boundary conventions.

Use exactly the canonical disjoint singleton and pair endpoints and solve
order. Each of the k−1 singleton intervals has S letters. Each of the k−1
pair intervals for type i consists of T/2 consecutive disjoint adjacent
pairs, all with gap zero. The remaining letters are arbitrary iid tail
letters. On a good skeleton repair the singleton pivots and then row pivots
in descending i to the identity; on a deficiency use g₁^L. Decode using the
same deterministic map from a dyadically approximated iid word as in the
original strict theorem. No extra literal symbol or random idle is introduced.

## F1a. One fixed annihilator is detected in polynomial time

In a type i interval, write q=i+2, d=n−q. Fix a nonzero column u on the
q,…,n coordinates. Scan the iid interval from right to left in disjoint
adjacent pairs. If the suffix already seen has tail matrix D, y=D u is
nonzero. At the next pair its mark is the event that the ordered letters are
(g_i,g_{i+1}) or (g_{i+1},g_i); if marked, its direction pairs with u as
y_q. Thus detection occurs if y_q=1 at an even scan time (a pair boundary)
and the next two letters form the mark. When subsequent letters are exposed
one by one in this reverse scan the update is y←g_s y restricted to the tail.
Only row s changes, by adding its next coordinate. Letters outside the tail
still consume one literal step.

Consider an infinite independent extension for hitting-time estimates; its
finite prefixes have precisely the required window law. Let r be the
smallest index with y_r=1, put e=r−q, and set b=y_{r+1}, a=y_{r+2} with
out-of-range bits zero. While e>0 define the potential Φ=3e+b (use the same
nonnegative expression at e=0). The letter g_{r−1} moves r left by one and
changes b to 1. The letter g_r if b=1 moves r right by one and changes b
to a. The letter g_{r+1} if a=1 flips b without moving r. Any nonexistent
letter in the latter two terms multiplies a zero trigger. No other letter
changes Φ. Consequently the sum of its changes over all k equally likely
letters is

    (−3+1−b) + b(3+a−b) + a(1−2b)
        = −2+b+a−ab ≤ −1.

This identity uses b²=b. If r=q the process stops for this estimate. For
τ the first time e=0, apply the drift bound to τ truncated at any t:
E[Φ_{t∧τ}]+E[t∧τ]/k≤Φ₀. Nonnegativity and monotone convergence give
E[τ]≤k(3e+1). For d=0 the column already has y_q=1.

We also need the first *aligned* time (even scan time) with y_q=1. An odd
hit persists to the next even time unless the fresh letter is g_q and
y_{q+1}=1; failure probability is at most 1/k and leaves e=1. After any
such failure, the expected time to a further hit and an alignment step is
at most 4k+1 before a possible new alignment failure. Iterating the
conditional estimates at these stopping times, the worst expected aligned
wait from e≤1 is at most (4k+1)/(1−1/k)≤9k. From any e the bound is
k(3e+1)+1+(9k)/k=k(3e+1)+10. This is ≤7k² for all e≤d≤k−2,
k≥2, and ≤12k when e≤2.

Start an attempt at an aligned time with y_q=1. The next two letters are
fresh and detect u with probability 2/k² conditional on every observed
history. Consume these two letters. If they miss and y_q is now zero, at
least one of them was g_q, so that event has probability at most 2/k.
The leftmost 1 can move right by at most one per letter; it is now at
distance ≤2 from q. The expected wait for the next aligned return, conditional
on either-letter result requiring a return, is at most 12k. If still at q,
the next attempt starts immediately. Thus an attempt, including the return
time after its failure when needed, costs at most 2+(2/k)12k=26 letters in
conditional expectation. At each attempt the conditional probability of
another attempt is 1−2/k². Summing the reach probabilities bounds the total
mean cost of attempts and returns by 26k²/2. This calculation uses a
uniform conditional cost; it does not multiply the duration of a trial by
an independent success indicator. Adding the first aligned wait bounds the
mean detection time by 20k² letters from every nonzero initial y at an
aligned boundary.

A fresh deterministic chunk of 40k² letters thus misses u with probability
at most 1/2 by Markov's inequality. Chunks end at aligned boundaries. On
every entire previously exposed suffix, including prior misses, the current
y is some nonzero column and the next chunk is independent. Iterated
conditional expectation through H chunks gives miss probability at most
η=2^{-H}. This filtration is under the unconditioned iid law. It observes
every scanned letter and does not use latent information. The CP-1
support-loss and renormalization objections are addressed in
review-long-proof-v1.md; F1 has fresh iid future letters at each
stopping time and a pointwise uniform bound at every chunk boundary.

## F1b. Deficiency moments under the bridge

For a fixed skeleton let D equal the count of missed singleton intervals
plus the sum, over disjoint row intervals i, of the dimension of the
orthogonal complement of their direction span. This is a sum of independent
integer-valued variables under the unconditioned iid law, since the rank in
each interval is calculated up to that interval's end. External suffix
matrices only apply a common invertible change to the directions. D=0 is
exactly goodness.

Even for deficient skeletons and every fixed compatible endpoint X,
P(W=X | skeleton) ≤ c·2^D with c=2^{1−N}. If a singleton pivot family has
rank r, the parity target is either impossible or is attained by exactly a
2^{-r} fraction of its fair bits. Conditional on all singleton orientations
and on every choice of higher-row bits, a current row of rank r_i has the
same 0-or-2^{-r_i} success probability over its own independent fair bits.
Earlier row conditions are independent of all later-solved types. The
ranks are fixed at that skeleton by disjoint intervals and the common
suffix multiplier. Iterating and summing histories gives the bound because
r+Σ_i r_i=N−1−D. On D=0 one has equality for *each* compatible X, with
uniform pivot decoder for the literal fiber.

A missed singleton interval has probability (1−2/k)^{kH}≤η. If row i has
z=n−i−1 directions of ambient dimension (equivalently z coordinates), the
number of annihilators including zero is 2^{D_i}. Summing the individual
miss probabilities from F1a yields E[2^{D_i}]≤1+(2^z−1)η. The singleton
factor E[2^miss]≤1+η. Independence, 1+x≤exp(x) and z=1,…,k−1 give

    E[2^D] ≤ exp(η ((k−1)+Σ_{z=1}^{k−1}(2^z−1)))
            = exp(η (2^k−2)) ≤ exp(x),   x=2^k η=2^{-p−6}.

Since 0≤x≤1/128, exp(x)−1≤2x. Let δ=P(D>0). Then δ≤E[2^D]−1≤2x,
and E[2^D 1_{D>0}]=E[2^D]−1+δ≤4x. For even L the iid return probability
is at least 2^{-N} by splitting/reversing independent halves and
Cauchy–Schwarz. Therefore U(D>0)≤2 E[2^D 1_{D>0}]≤8x=2^{-p−3}.
On D=0 the target skeleton marginal equals the unconditioned iid skeleton
marginal after each is normalized on D=0, and the repaired orientation law
equals the true conditional identity law. The exact-iid-based algorithm and
U consequently share a submeasure of at least min(1−δ,1−U(D>0)). Its
total variation error is ≤max(δ,U(D>0))≤2^{-p−3}.

Finally, using t=ceil(log₂ k)+ceil(log₂ L)+p+2 fair bits per input letter,
the floor map of long-proof-v1.md generates a word within 2^{-p−2} of iid.
Data processing through deterministic repair and fallback gives total error
≤(1/8+1/4)2^{-p}≤2^{-p}. Bit-time and literal convention are those of
the original layout with smaller parameters. All denominators and accuracies
in this theorem are explicit; no endpoint mixing time is assumed.
