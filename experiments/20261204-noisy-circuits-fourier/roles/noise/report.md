# Full-description noisy-circuit audit

Date: 2026-12-04. Starting commit:
`48a1e832deb161c7149af3f08755bc7e632b69bc`.

**Verdict: keep bounded-corruption decoding as an explicitly unresolved
research question; reject the claim that adding ordinary independent gate
noise repairs the audited short-time planted construction.** In particular,
unrestricted Bernoulli noise makes an any-random-tape preimage problem trivial.
No growing parameter regime is certified secure here.

This worker read the project map, HANDOFF, historical GOAL_SPEC, sampler
skill and its sampling/experiment references, the October 29 noisy-bridge
report and LC1-v3 proof, and the December 4 compact-assumption audit. The
user's current request authorizes this cryptographic investigation separately
from the historical mixing-only run. Only this role's checkpoint and report
were written. No package installation, shared edit, commit, push, stochastic
run, or new external theorem was used. The coordinator can independently
check the elementary identities below on tiny groups.

## 1. Models, targets, and conventions

Products act rightmost first. Let S be a finite alphabet of distinct
involutions in a finite group G, with d=|S|. For even m=2h, write

    Omega_m = { (g_1,...,g_m) in S^m : g_1...g_m=id }.

The two relevant instances are all transpositions in S_N, where efficiency
is polynomial in explicit N and m, and compact NOT/CNOT/Toffoli instructions
on n wires, where efficiency must instead be polynomial in n and m.
Conjugation closes the transposition alphabet; it does not generally close
the NCT gate alphabet.

For a source law D on identity words, two distinct corruption channels are:

* R_eta: independently retain each gate with probability 1-eta, otherwise
  replace it by an independent uniform S-gate. A replacement may equal the
  original gate. This is a Bernoulli replacement channel.
* Q_t: choose a uniformly random t-subset of positions, and replace those
  positions by independent uniform S-gates. Again unchanged replacements
  are permitted. This has a hard budget of at most t actual disagreements.

One well-defined hiding target is Q_t(D) versus Q_t(U_m), where U_m is the
global uniform identity-word law. This target differs from iid S^m and from
uniform permutations. A cryptographic reduction requiring fresh U_m samples
must account for whether they can be sampled efficiently in its parameters.
Using the same noise channel does not guarantee identical endpoint laws;
endpoint differences, if present, remain valid attacks.

The compact source in the preceding audit starts at C C^-1 for iid C of
length h, then takes T whole-word heat-bath steps. Its kernel is half-lazy;
otherwise choose r uniformly from feasible {2,3,4,5}, choose a nonwrapping
length-r window uniformly, and replace it uniformly in its same-product
fiber. This is distinct from the original project {3,4,5} transposition
kernel. The current report does not change either kernel.

## 2. Exact transport of faults

**Proved.** Let a clean word be g_1...g_m=G_0 and a corrupted word be
h_i=e_i g_i. Let P_i=g_1...g_(i-1), with P_1=id. Then

    h_1...h_m G_0^-1 = product_(i=1)^m P_i e_i P_i^-1.       (1)

Multiplying the right side telescopes:
e_1 g_1 e_2 g_2 ... e_m g_m G_0^-1. Thus (1) is exact and does not require
commutativity, random faults, or an identity clean endpoint. For identity
words its left side is simply the noisy endpoint.

An inserted error similarly moves across a gate by

    e g = g (g^-1 e g).

Thus moving an error location conjugates it. Conjugation can turn a local
compact gate into a complicated circuit, even though its semantic permutation
is well defined.

For a right Hurwitz move, the clean pair changes as

    (a,b) -> (b,b^-1 a b).

Apply the same Hurwitz operation to the noisy pair (e a,f b). The new pair is

    (f b, b^-1 f^-1 e a f b).

Relative to the new clean pair, its left errors are exactly

    (f, b^-1 f^-1 e a f a^-1 b).                            (2)

If f=id, a single first-position error moves to the second position conjugated
by b. If e=id, the second new error generally contains a commutator involving
f and a. Independent original coordinate faults therefore need not remain
independent after a move. One cannot commute a corruption channel through a
sequence of Hurwitz moves without proving the transformed joint fault law.

Every same-product heat-bath move applied to the already corrupted word
preserves its noisy endpoint exactly, just as a Hurwitz move does. It may
change the syntactic location or representation of faults, but cannot repair
or conceal an endpoint statistic. Applying noise after randomization is a
different experiment from applying noise first and then preserving its
endpoint.

## 3. Sparse transposition faults give a semantic obstruction

**Proved.** If the clean and replacement gates are transpositions, then
e_i=h_i g_i^-1 is supported on at most four points. Only replaced coordinates
contribute nonidentity e_i in (1). Conjugation preserves support cardinality,
and the support of a product is contained in the union of the supports of
its factors. Hence t replacements of an identity word satisfy

    |supp(noisy endpoint)| <= min(N,4t),
    number of fixed points >= N-4t.                        (3)

The noisy endpoint is also a product of at most 2t transpositions. With t
inserted transposition faults instead, the corresponding bounds are 2t
moved points and transposition length at most t. These deterministic bounds
persist after arbitrarily many product-preserving rewrites of the noisy word.

Consequently comparing this noisy identity source with an iid word whose
endpoint is near uniform is easy when t=o(N): its endpoint fixes almost every
point, whereas a near-uniform endpoint does not. This comparison requires the
stated null endpoint regime. It is not a universal attack on every short iid
word: a short transposition word itself moves few points. It is also not an
attack obtained from (3) alone when both worlds are corrupted identity words;
both then obey (3).

For compact NCT gates, (3) has no analogous 4t bound on inputs. A NOT gate
moves all 2^n inputs; a CNOT moves 2^(n-1), and a Toffoli moves 2^(n-2).
A replacement can therefore have relative fault support exponential in n.
Using the point-support statement from S_N without accounting for this
different gate representation would be invalid.

The trace of the natural permutation representation equals the fixed-point
count, so (3) is also a low-dimensional character obstruction in the explicit
transposition model. Sign and cycle data must be checked too, but should not
be presented as attacks if shared by both declared worlds. For example even
length replacement words are even permutations in both worlds.

## 4. Constant-rate replacement does not erase the existing local attack

**Proved, with no independence assumption on the source word.** For two
distinct positions i,j, define p_D=Pr_D[g_i=g_j]. Conditional on their clean
values, both are retained with probability (1-eta)^2. If at least one is
replaced uniformly, equality has probability 1/d. Therefore

    Pr_(R_eta D)[g_i=g_j]
      = (1-eta)^2 p_D + (1-(1-eta)^2)/d.                   (4)

For any two source laws D,E, the equality-test bias is multiplied exactly
by (1-eta)^2. Under Q_t the factor is instead

    alpha_2 = (m-t)(m-t-1)/(m(m-1)).                       (5)

In particular the preceding compact audit proved a first/last equality
advantage at least 53/220 for even m>=6, n>=4 and T<=(m-4)/4. Corrupting both
worlds by R_eta leaves advantage at least

    (53/220)(1-eta)^2.                                    (6)

A fixed eta<1 leaves a constant advantage. More generally, an inverse-
polynomial retained fraction leaves inverse-polynomial advantage. Independent
uniform noise is not a repair for this short-time construction. Equations
(4)-(6) do not assert an attack on unexamined longer schedules.

The same principle holds for any fixed-coordinate statistic. Let E_j be
uniform averaging in coordinate j and decompose f on s public coordinates as

    f = sum_(A subset [s]) f_A,
    f_A = product_(j in A)(I-E_j) product_(j notin A) E_j f.

The Bernoulli replacement operator satisfies

    R_eta f_A = (1-eta)^|A| f_A.                            (7)

These are functions centered in each coordinate of A, sometimes called
degree-|A| components. This decomposition concerns the product-alphabet
noise channel, not the nonabelian Fourier transform on G.

An arbitrary f may have several degrees whose noisy biases cancel. The
correct universal statement uses an inverse-filtered test: for eta<1 set
g=sum_A (1-eta)^(-|A|) f_A. If 0<=f<=1, then
||g||_infinity <=3^s(1-eta)^(-s)=C, and (g+C)/(2C) is a valid randomized
test whose noisy expectation difference is exactly

    ((1-eta)^s/(2*3^s)) (E_D f-E_E f).                     (8)

For fixed s, polynomial alphabet size, and a public efficiently evaluable
rational f of polynomial bit length, this test is efficient. This is the
Bernoulli counterpart of the already accepted October LC1-v3 fixed-weight
theorem. The latter has eigenvalue alpha_|A|=binom(m-|A|,t)/binom(m,t).
Neither statement assumes independent source coordinates or grants an
adversary a hidden-key-dependent statistic for free.

## 5. All identity words do not form a good-distance code

**Proved, worst-case statement.** For d>=2 and even m>=2, the Hamming minimum
distance of Omega_m is exactly two. Two words cannot differ in only one gate:
cancelling their common prefix and suffix forces those gates equal. But
(a,a) followed by any even identity suffix and (b,b) followed by the same
suffix differ in two positions for a!=b.

Moreover around W=(a,a)^h, replacing j chosen doubled pairs by arbitrary
(b,b), b!=a, gives

    binom(h,j)(d-1)^j

different identity words at distance exactly 2j. Thus radii proportional to
m can have exponentially large lists. An assertion that one can recover the
original clean identity word from arbitrary sparse noise cannot follow merely
from membership in Omega_m.

These facts do not refute average-case decoding for a separately specified
source or a subcode with appropriate distance/list bounds. They require a
careful distinction between recovering the original word, recovering a
secret message shared by many encodings, finding any nearby identity word,
and recovering any valid generator history. Those are different tasks.

## 6. A decisive noisy-preimage pitfall and the viable bounded relation

**Proved attack on an unrestricted Bernoulli-tape preimage formulation.**
Suppose a generator Gen(rho) produces an identity word and then independently
replaces every gate with positive probability eta. Given any target word Y,
choose one known seed and any allowed easy history, take the replacement
mask to be all positions, and set its fresh values to Y. This is a valid
preimage of Y. Its probability under genuine sampling is tiny but irrelevant:
ordinary preimage inversion accepts any input producing the output. Thus
allowing all masks makes noisy any-history inversion trivial. This argument
does not attack secret-message recovery in LPN.

The natural corrected search relation imposes a hard budget. Fix explicit
polynomial schedules m(n)=2h, T(n), and integer 0<=t(n)<h. Sample

    C = Gen_(n,m,T)(rho),
    Y = Q_t(C).

Give the adversary the complete Y and all public parameters. Its task is to
find rho' and a set J of at most t positions such that Gen(rho') agrees with
Y outside J. A certificate includes a palindrome seed and at most T legal
same-product updates; lazy steps pad a shorter history. With fixed-size NCT
windows this certificate is polynomially verifiable by local truth tables
and explicit history, even though arbitrary circuit identity testing is not
silently treated as easy. The generator and its finite randomness encoding
must be fully specified before this is called a one-way function.

This is a **well-defined candidate average-case search assumption**, not a
proved hard problem and not a reduction from LPN. Its hard budget matters:

**Proved second trivial regime.** If t>=h=m/2, every Y can be inverted. Keep
the first h gates of Y and mirror them to form a palindrome, which differs
from Y in at most h positions. Choose zero nontrivial rewrites. If the channel
requires exactly t marked positions, mark all disagreements and pad the mask
with unchanged replacements. Therefore t<m/2 is a necessary condition for
this particular any-history relation.

Even for t<m/2, the construction is unvalidated. Noise only enlarges the
accepted inverse set, so it need not strengthen history hardness. A useful
next attack is to find an identity word within the budget together with a
short legal route to any palindrome, rather than recover the original random
tape. Another is to exploit the distance-two local relations to combine
many small repairs. Constant m is easy by whole-word enumeration. The earlier
constant-T noiseless inversion argument does not automatically give an
efficient noisy inversion algorithm when t grows; it additionally needs to
locate and repair the corruptions.

If both t and T are constant, a direct attack enumerates the at most
`sum_(j=0)^t binom(m,j)(d-1)^j` clean candidates within the budget and searches
each one's predecessor graph to depth T. The predecessor branching is at
most `1+sum_(r in {2,3,4,5}, r<=m)(m-r+1)d^r`, so this is polynomial in n,m
for fixed t,T in the NCT alphabet. This establishes another easy regime,
not a lower bound for growing budgets.

For an actual LPN-like message-recovery assumption, a public encoder and a
secret message should be added explicitly. Its subcode/list structure must
make message recovery identifiable, and the full description must not print
the secret gate choices. This is a different design obligation from local
mixing. A construction that encodes ordinary LPN samples in reversible gates
can inherit LPN hardness, but then that hardness comes from LPN itself rather
than from the transposition mixing theorem.

## 7. Named obligations before proposing a secure regime

1. **Representation and target.** Fix S, n versus N, m,T,t, the exact
   corruption law, all public setup, and whether the task is distinguishing,
   message recovery, or bounded-history preimage search. State one-shot or
   repeated samples under a reused secret.
2. **Endpoint attacks.** Compare sign, cycle type, fixed points, support,
   characters and observable evaluation behavior in the actual two worlds.
   Do not compare sparse noisy identities to an inappropriate iid reference.
3. **Local syntax.** Test first/last equality, adjacent repetitions, short
   relations, gate-type frequencies, wire-support biases and their noise
   attenuations. The prior October relator and path/star attacks remain
   relevant; pure Hurwitz moves preserve their support obstruction.
4. **Decode/list attacks.** Search for efficient repair plus a short route to
   a seed; test minimum-distance and list-size obstructions; distinguish any
   accepted witness from the original witness.
5. **Meet-in-the-middle.** Charge enumeration in both corruption locations
   and legal histories, and check whether endpoint equations admit a more
   efficient split attack. Exponential generic upper bounds are not evidence
   of hardness.
6. **Randomness syntax.** A compact description assembled from public
   choice-labeled blocks may reveal the choices directly. The full gate list
   is the adversarial interface; evaluation-only intuitions do not suffice.

## 8. Boundaries, evidence, and claim ledger

* m=0 has one empty identity word and trivial decoding/history.
* m=2 consists of doubled gates; there is no growing-length hardness.
* N=2 transpositions give d=1 and a singleton alphabet, so all equality-bias
  claims have zero source gap and there is no coding content.
* Odd transposition identity length is impossible. NCT can have odd identity
  relations; this report restricts planting to even m and does not transfer
  transposition parity statements to arbitrary NCT words.
* eta=0 is the clean channel; eta=1 makes the output iid, independent of the
  source, and eliminates all secret recovery information. Equations (7)-(8)
  use eta<1 for inversion. For Q_t, t=m has the same iid conclusion.
* Near-minimal connected transposition words have additional support
  constraints, but no claim here assumes an unproved connected sampler or
  Hurwitz transitivity theorem.

| Claim | Status | Assumptions/dependencies | Action |
|---|---|---|---|
| Fault transport (1)-(2) | Proved by group multiplication | Declared rightmost-first convention | Use as exact model identity |
| At most 4t moved points | Proved | Transposition replacements of identity source | Require an appropriate null |
| Compact NCT lacks that bound | Proved by NOT/CNOT/Toffoli action | Standard full-domain semantics | Do not transfer explicit-domain support claims |
| Equality bias attenuation and surviving short-time attack | Proved | Same independent uniform noise in both worlds; prior audited short-time bound | Reject fixed-rate noise as that repair |
| Fixed-coordinate inverse filtering | Proved | Public efficient statistic, polynomial alphabet, fixed degree | Attack obligation, not security theorem |
| Identity-word minimum distance two | Proved | d>=2, even m>=2 | Separate code design from identity constraint |
| Bernoulli noisy any-preimage formulation | Refuted | All replacement masks allowed | Impose a hard budget or change recovery goal |
| Budget t>=m/2 | Refuted for any-history search | Palindrome seeds and lazy history padding | Restrict t<m/2 |
| Bounded noisy-history hardness below m/2 | Unresolved | Fully fixed polynomial schedules and generator | Keep only as a candidate search problem |

The statements above have complete elementary proofs; they do not depend on
new literature or on finite spectra. The prior reports supply scoped internal
audit evidence, not external certification. No new sampler was proposed, so
the sampler diagnostic table and S3/S4 sampler-validation protocol are not
claimed to have been rerun by this worker.
