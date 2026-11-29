# Computational identity-word candidates: reconciled delivery

**F2 is an executable candidate with reviewed exact functionality and a uniform
stationary kernel. Its convergence and security remain unresolved.** F1 padded
completion and K1 iid seed-bank reuse are rejected by explicit efficient attacks.
The fixed-library and generated-library contracts remain separate. No secure
identity-word generator, polynomial mixing theorem, or general impossibility
result is claimed. The exact-version [reconciliation](reconciliation-v1.md) records the final scoped review.

## Model, games, and output cost

The primary group is G_d=GL_d(F_2), d>=2, acting on N=2^d vectors and fixing zero.
The fixed public library S_d consists of the distinct labels (u,c), nonzero
vectors/covectors with c(u)=0, representing I+uc. Its size is
M=(2^d-1)(2^(d-1)-1). Matrices and labels use polynomially many bits in d;
products act rightmost-first. This is neither S_N nor the symplectic variant.
The target U_d,m is counting-uniform on ordered length-m words with product I.

The F game gives public d,m and q independent sampler outputs under the same
fixed S_d, and compares them to q independent U_d,m words. q and m are
polynomially bounded in d for the computational-security question. Algorithms
use ideal fair random bits in the mathematical model; seeded Python Random is
only a diagnostic source. Expected exact sampling and strict polynomial-time
approximation are distinguished throughout. Runtime polynomial in d,m is
output-sensitive, and is sublinear in N when m=poly(d), not for arbitrary m.

For K, Setup outputs pk,sk and a declared library law; both games use the SAME
pk marginal. Real online calls share sk and use fresh call randomness. Ideal
calls are independent uniform bridges conditional on pk. A one-output equality
averaged over sk is insufficient for this repeated-call game. No library-hiding
game, LPN assumption, or unavailable ideal sampling oracle is smuggled into a
construction. The operator's library preference remains unanswered.

Empty length has its unique empty word; length1 is infeasible. GL2 has no odd
identity lengths. GL_d, d>=3, has identity words at every length m>=2, including
odd lengths via a length3 relation. The F candidates implement only m=0,2 and
even m>=2d+6. Other feasible lengths are explicitly unsupported.

## Candidate comparison

| Candidate | Claimed target | Identity and length | Crosses pure Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| F1: iid prefix, exact inverse completion, doubled padding, basis change and rotation | F, full S_d | yes in admitted regime | global conjugation can change labeled subgroup; a cyclic duplicate survives | full GL2/3 factorization checks; return-moment proof and finite replay | reject nontrivial polynomial-length regime |
| F2: F1 start followed by nonlocal exact pair refresh | F, same full S_d | yes in admitted regime, including strict fallback | yes, explicit generated-subgroup/image-span witness | complete pair fibers through d4; complete kernels on 27/84/1953 states; matched GL2/3 diagnostics | keep executable candidate; security inconclusive |
| K1: generated transverse-star library and iid hidden t-seed bank with exact family refresh | K, generated library, m=3; controls m0,2 | yes | refresh changes subgroups within a family but preserves selected seed's rank family | all28 d3 keys, exact triple laws and exact bank games | reject repeated security for polynomial t |
| Balanced K1 control | same K short-word target | yes | fresh exact within-family sampling and balanced family weights | exact all-query law proof; finite q checks | retain exact m3 control; no longer-word claim |

## The retained F2 algorithm

The smallest implementation is
[candidate_v2.py](../../experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/candidate_v2.py),
which imports the frozen F1 arithmetic and initialization from candidate_v1.py.
The full [proof](../../experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/proof-v2.md)
and [author report](../../experiments/20261114-computational-sampler-candidates/r1-fixed-candidate/report-v2.md)
are immutable. Call `sample(d,m,strict=False)` for exact expected-time randomness
or `sample(d,m,strict=True)` for bounded rejection. Leave `steps` unspecified:
its optional override is only a diagnostic interface, not the frozen candidate.
The [clean-process check](../../experiments/20261114-computational-sampler-candidates/coordinator/final_exact_checks_v1.py)
shows an executable invocation and independently validates its output.

Initialize with F1: draw an iid prefix of length m-(2d+6); factor its inverse
using rank-lowering transvections; fill the reserve with an optional identity
triple and doubled gates; uniformly conjugate and cyclically rotate. The factor
algorithm uses at most d gates and polynomial bit operations, with no group
enumeration. For m0,2 the uncapped version uses the exact trivial bridge controls; strict m2 may take a fallback, while m0 remains exact.

Then perform T=d^2 m^2 Markov steps using fresh independent randomness:

1. With probability1/2 retain the current word.
2. Otherwise choose uniform unordered positions i<j. Apply right Hurwitz moves
   at j-1 down to i+1 to transport position j next to i. There is no wraparound.
3. Replace that adjacent pair uniformly among ALL ordered pairs with the same
   product, using the succinct primitive below.
4. Undo transport with inverse moves at i+1 through j-1.

For h=ab and D=h-I, the exact pair primitive is:

| rank D | Complete fiber and efficient sampling |
| --- | --- |
|0|all pairs (a,a); sample a uniformly from S_d|
|1|write h=I+w f; choose fairly between (I+w c,I+w(c+f)) with c in w-perp excluding0,f, and (I+u f,I+(u+w)f) with u in ker f excluding0,w; each wing has2^(d-1)-2 elements|
|2|first image u lies in im D and first covector c in row D; each two-dimensional space has3 nonzero elements, so inspect at most9 pairs, retain valid transvections a for which ah is a transvection, then choose uniformly|
|>2|no two-transvection factorization; cannot arise from an existing valid pair|

The rank1 wings are disjoint; at d2 this case is empty. Rank2 completeness is
proved from the image/row spans in the product expansion, not inferred from
small examples. Pair refresh is an exact conditional projection. Transport is
a product-preserving bijection, so conjugating the projection by transport and
taking the stated lazy mixture proves uniform reversibility and stationarity.
Neither conclusion requires or proves irreducibility.

A conservative expected bit runtime is
O(md^3+d^5+d^2 m^2(md^2+d^4)); storage is polynomial in d,m. The exact algorithm
has expected polynomial rejection time. Strict mode caps each rejection at d^2
tries. Initialization exhaustion uses F1's fixed valid doubled-symbol fallback;
exhaustion during a later F2 update returns the current valid word. Both preserve
identity and length. Coupling to the exact
algorithm gives total variation at most

    delta2 = [T(d^2+6)+2m+3] 2^(-d^2)
             + (3/4)^(d^2) + T(1/3)^(d^2).

This is negligible for m=poly(d). The proof uses conditional failure bounds
before the first truncation and a union bound. Exact kernel stationarity belongs
to the uncapped kernel; strict mode has the stated approximation guarantee.

## First missing obligation

**GAP-F2 (unresolved sufficient lemma).** For every d>=2 and admitted even
m>=2d+6, the specified lazy transported pair-refresh kernel is irreducible on
the whole identity fiber and has spectral gap at least1/(dm).

Under precisely this unproved hypothesis, the frozen T schedule satisfies

    TV(F2,U_d,m) <= (1/2) exp(-(1-ln 2)dm).

This follows from the elementary finite reversible L2 contraction and
|Omega|<=M^m<2^(2dm). q independent calls multiply the bound by at most q;
strict calls add q delta2. This is a reviewed conditional implication, not
evidence for GAP-F2 and not a cryptographic hardness reduction. The hypothesis
could be false. A weaker quantitative forgetting statement for the specific F1
start could also suffice, but none was proved. No named LPN/sympLPN reduction,
asymptotic irreducibility theorem, or unconditional security result is supplied.

## Checked rejection arguments and retained exception

F1 always contains a cyclic adjacent duplicate at nontrivial admitted lengths,
including strict fallbacks. For a symmetric finite involutory walk and even m,
exact deletion counting and log-convex even return moments give

    U(cyclic duplicate) <= min(1,m |G|^(2/m)/M).

For GL and every admitted even m>=2d+6 this is at most8m 2^(-d). Thus an O(md)
scan distinguishes F1 with advantage tending to one for polynomial m. This
stronger all-admitted-range application was checked separately by r3; the
frozen author's weaker specialization remains unchanged. The result uses no
mixing assumption. It does not reject the exact m0,2 controls or F2 after its
additional dynamics. Full proof and fresh review are linked in the claim ledger.

K1 uses pk=(d,a,b,t), with uniform a!=0 and uniform b satisfying b(a)=1, and

    L_pk = {I+a c : c!=0,c(a)=0} union {I+u b : u!=0,b(u)=0}.

These disjoint wings each contain h=2^(d-1)-1 symbols and generate GL_d.
For d>=3 every identity triple is in one wing; each family contains h(h-1)
words. Image-span rank1 versus rank2 recognizes the families efficiently.
Setup stores t iid uniform triples. Each Sample selects a uniform saved seed
and independently samples exactly within that seed's family using an explicit
hyperplane sampler. There is no hidden ideal oracle. The exact one-output law
conditional on pk, after averaging over sk, is ideal. Yet the test that two
ranks agree has real probability1/2+1/(2t), ideal probability1/2, and exact
word-pair TV1/(2t). Polynomial t therefore fails repeated security.

The mechanism fails because the secret bank retains random class weights.
With exact conditional class means and calls independent conditional on the
full (pk,sk), the general equality-test advantage is
2 E_pk Var_sk(P(pk,sk)|pk); the expectation over public keys is essential.
The immutable [clarification](../../experiments/20261114-computational-sampler-candidates/r2-generated-candidate/clarification-v1.md)
corrects the original general wording and supplies a rare-bad-key counterexample.
The concrete K1 attack is identical at every pk and is unaffected.

An exactly balanced bank with perfect within-family refresh, or a fresh fair
family choice on every call, gives independent EXACT ideal triples for all q.
This positive exception is retained. K1 rejects iid bank reuse, not generated
libraries in general, and the m3 control supplies no arbitrary-length sampler.

## Exact evidence, adverse observations, and review limits

Independent row and column arithmetic match EVERY GL2/GL3 endpoint count through
length12. GL2 full transvections match S3 (C4=27); GL3 has C3=84,C4=1953,C6=548541.
The fresh permutation moment check retains S4 counts C4=120,C6=3936. Full-group
DP is an exponential-in-d finite reference method, never part of F2's sampler.
Pair classification was checked on all9,441,11025 ordered pairs at d2,3,4.
Full kernels are stochastic, symmetric and connected on GL2,m4 (27 states),
GL3,m3 (84), and GL3,m4 (1953). These lengths are BELOW the admitted nontrivial
F2 threshold; they validate the kernel and do not verify an instance of GAP-F2.

Default-schedule correctness and matched observables were checked at admitted
GL2,m10 and GL3,m12. GL4,m14 sampled checks establish only functionality, with
no exact matched reference. One original GL3,m12 seed produced cyclic repeats
in15/20 samples versus exact probability924198353801/2085196986093 (about0.4432).
That adverse row is preserved, along with its excess pair-collision/image-label
observations. A predeclared final replication used300 outputs at each of new
seeds2411,2417,2423, the unchanged default T=1296, and six fixed observables.
Repeat rates were0.4800,0.4067,0.4467. The pooled rate0.4444 did not reproduce
the original large excess. All900 outputs had correct identity/length. Raw
individual observations and all per-seed effects remain on disk. Neither the
original row nor the replication supplies an asymptotic security verdict.

R3 froze its proof-blind reference report at20:09:05 UTC before seeing candidate
algorithms/proofs; its input/exposure manifest is immutable. Nonblind r3 review,
r2's full F2 cross-review, and coordinator clean-process checks followed. All
four contexts used the same requested model, so these are correlated reviews,
not independent statistical confirmation. Exact-version hashes, reports, claim
dependencies and retained negative findings are in the linked ledgers.

## Reproduction and operational scope

Python3.12.3 and standard library only; all nine mathematical jobs completed
exit0 under individual coordinator reservations and the current bounded helper.
The inert sandbox smoke also passed. Each receipt records its exact command,
run context, output and applicable caps; plans estimate state space/memory.
No mathematical job is left running. No package installation, model/tier change,
extra research session, descendant worker or outside-root research edit occurred.

For any future authorized replay, read its CURRENT sealed cap/run and live job
lease, reserve a single bounded job, and use the actual helper at
`/home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py`.
Archived receipts are provenance, not authority to reuse an expired run lease.
The present attempt has no automatic continuation or quota-refill authorization.

Read [RECOVERY.md](RECOVERY.md), [claims.json](claims.json),
[claim-ledger.md](claim-ledger.md), [source-dependency-ledger.md](source-dependency-ledger.md)
and the complete raw worker reports before any separately authorized next work.
The next mathematical priority is one named F2 irreducibility/forgetting
obligation, not a third recipe or a repetition of rejected padding/bank ideas.
