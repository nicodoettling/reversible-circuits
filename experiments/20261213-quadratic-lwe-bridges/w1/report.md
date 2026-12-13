# W1 final role report

13 Dec 2026 UTC. Campaign quadratic-lwe-bridges-20261213, attempt 000001, session 01a2711a-1440-7223-a331-8aba61c3844d. Primary finding **keep** the unchanged C1 law and statistical controls. Uniformly choosing a valid clock schedule and solving its data equations is a negligible-error comparison at the quadratic lengths. The exact law weights schedules by their coefficient counts. A strict one-way statistical sampler attains \(O(n)\) peak state. The separate lower bounds establish the matching order for negligible TV. The statistical work uses no LWE premise. The cryptographic security conclusions reviewed here remain **conditional** on the exact named finite sources. No external certification or general runtime advantage is claimed.

The [role manifest](role-bindings.sha256) has SHA-256 4e0446f934b01ba68e34133bcd62582cc8a3023526224b7d49a4c46e1d13564d. It lists every prior W1 file plus the specific other-role references used at finalization. This report and the manifest are the only new W1 paths beyond that list. Prior unmerged lineage is campaign/orbit-lwe-bridges-20261212 at dea2475d0444c358a4ef885e0f567034ed8a4198, [used paths and hashes](inputs-01.txt). The current [mission](../../../research-campaigns/quadratic-lwe-bridges-20261213/MISSION.md) specifies proper fixed public subgroups and quadratic lengths. It supersedes the older topic allocation and the two old open choices in GOAL_SPEC. The project map predates these computational results. No result is transferred to the full symmetric or alternating group, the transposition model or a generated setup.

## Primary C1 conclusions

[Statement L1](freeze-law-01.md), [E1](freeze-exact-01.md), [V1](freeze-marginal-01.md) and [proof](proof-law-01.md). \(a=k^2,\ f=\lceil\log_2(k+1)\rceil,\ q=2^{4f},\ p=2ak+4a+1,\ M=ak+2a+1,\ N=p^p q^{ak+a+1},\ n=\lceil\log_2 N\rceil\). The alphabet has \(pq\) distinct equiprobable literal gates, rightmost gate acting first. The generated proper nonabelian permutation subgroup has \(p^p q^M\) elements. All lengths \(L=rp\) with nonnegative integer r, and only those, admit returns. The empty return is deterministic. Production \(L=p\lceil n^2/p\rceil\) and every feasible length in a fixed positive quadratic band have \(r=\Theta(p f^2)\). The target U is uniform on every literal return at the given length, with only parameters and complete words public.

At positive r, F draws J and the first \(L-p\) indices independently uniformly, then solves the last row using \(S_j=J+rj\bmod p\). For d signed classes present, W is \(q^{L-d}\) when Y occurs. Otherwise it is
\[
 q^{L-d-1}\Big(1+\sum_{i=1}^{4f}2^{i-1-i\rho}\Big)
\]
where \(\rho\) sums the positive parts of the cyclic B-run counts minus one on each matching B/X projection. The rank chart is an explicit invertible coordinate transformation over the residue ring. \(U_{\rm schedule}/F=(W/q^{L-M})/Z_r\), with
\[
 1\le Z_r=\mathbb E_F[W/q^{L-M}]\le 1+\zeta_r,\qquad
 \zeta_r=(1+(q-1)e^{-(r-1)})^M-1 .
\]
This follows from simultaneous absence estimates on unselected free positions. It costs at most \(\zeta_r\) in TV to use F with the true conditional coefficient fiber. The pointwise conclusion extends to scattered fixed symbols subject to an unused clock pivot per residue, with the bounds of V1. Polynomially many independent draws incur at most the sum of errors. Capped adaptive stopping is postprocessing.

| Candidate | Claimed target and cost | Identity | Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| [L1 standard](c1_law_v1.py) | negligible TV to U, strict polynomial time and space | every tape | direct generator, no orbit kernel | J002 and J003 | keep with cap caveat |
| [E1 exact](c1_exact_v1.py) | exact U, expected polynomial time in quadratic band | every terminating tape, terminates almost surely | direct | J002 and J003, J020 | keep separate |
| [O1 stream](c1_stat_stream_v1.py) | negligible TV to U, strict polynomial time, \(O(n)\) bits | every tape, including after a printed prefix | direct | J018 and J020 | keep |
| Concatenated closed periods, even rotated | proposed full-law or computational comparator | returns | direct | J003 and proof R | reject |
| Analytic adaptive-order end controls | negligible TV to U, low state at prescribed cut, polynomial elsewhere | every tape by proof | direct | no implementation claimed | separate supplement |

The strict L1 default k trials per digit can put nearly all mass on its deterministic fallback at small k. J002 observed that outcome at both production examples on both seeds. The adjustable cap \(k+\lceil\log_2(L-p+1)\rceil+c\) bounds exhaustion by \(2^{-k-c}\) for nonnegative c and positive r. E1 corrects the full exceptional mass using a weighted mask proposal, thinning and a center rejection. Its expected number of proposals in the trial version is \(\mathbb E_F q^{H_0}/Z_r\le1+\zeta_r\), where \(H_0\) counts classes missing among the free indices. There is no strict bound on all infinite tapes. The supplied one-turn exact entry bypasses the mask trial.

[O1](proof-stream-01.md) prints a prefix, remembers the endpoint and a bounded tail summary, redraws discarded A indices by exact modular completion counts at dyadic ranks, and solves pivots in the tail. It uses no rewind or rereading. A failed tail summary has an explicit completion even when the prefix is nontrivial. With \(t=\min(r,1+f^2)\), \(\alpha=(4a+1)/p\), its TV bound is
\[
 \zeta_r + M e^{-(t-1)}
 +\min(1,(e(t-1)\alpha/3)^{3p})+2^{-k-7}.
\]
It is negligible at the stated long lengths. The proof counts all coin calls, including a forced rank with one admissible completion. The peak bound charges all mutable state and parameter computation on an abstract bit machine. It makes no practical runtime claim.

At \(r\ge2\) let \(D=p^{1-p}q^{-M}\). The probability under U of r aligned p-returns is \(D^{r-1}/Z_r\), at most \(q^{-(r-1)ak}\). The opposite A shifts give an injection of degree \(q^{ak}\) at two turns, independently of repeated or different offsets. Arbitrary rotation costs at most p alignments. A single fixed cyclic p-window closes with probability \(D Z_{r-1}/Z_r\), so the analogous aligned exponent for one window at growing quadratic lengths is **refuted**. Existence of any such window still costs at most \(L p^{1-p}\), giving a polynomial distinguisher against rotated concatenations.

## State comparisons and their limits

[Sharper diagonal clipping R1](proof-state-01.md) and [V2](proof-cut-01.md) give a chronological lower bound using all \(K=p^{p-1}q^M=Nq^a/p\) possible endpoints of the prescribed rotation. For \(p\le t\le L-p\), let \(D_t\) be the pointwise upper density from V2. For any set B of complete states at the cut, every statistical competitor at TV \(\delta\) from U has
\[
 \Pr[S\in B]\le \tfrac32\delta+D_t|B|/K .
\]
The coefficient \(3/2\) is sharp for arbitrary product mixtures at the uniform diagonal target. For a machine returning surely the coefficient 1 suffices. For negligible TV the state exceeds \(\lfloor\log_2K\rfloor-f^2\) bits simultaneously with overwhelming probability on \(p(1+f^2)\le t\le L-p(1+f^2)\). This result needs independent unread coins and no rereading of prior output.

[O2 statement review](review-order-statement-01.md) and [exact informed review](review-order-informed-01.md) support the coordinator's adaptive-order theorem. With \(h=\min(t,L-t)\ge p\), a competitor may write any previously unused slot and query a past archive later, paying b bits for all incoming answers and signals. At fixed s,b the event of at most s retained bits and at most b such received bits has probability at most
\[
 (2^{s+1}-1)2^b q^{-ak}
   (1+2(q-1)e^{-2(h-p)/p})^{ak}+\zeta_r+2\delta.
\]
Only the final ordered word is observed. Maximizing over lists of slot subsets and required signed sums happens before transferring one fixed public union to U. No per-transcript TV charges are needed. The bound forces a simultaneous linear tradeoff at \(h\ge c n\) for any fixed \(c>0\). Free readback, rewind, answer boundaries carrying information or access to a writing trace materially change the model.

The stronger all-\(h\ge p\) linear extrapolation is **refuted**. The separate [profile](freeze-order-profile-01.md), [lower and early proofs](review-order-informed-01.md) and [late proof](proof-order-late-01.md) give order \(h\log_2(e n/h)\) for \(p\le h=o(n)\), then order n at \(h=\Omega(n)\). Lower bounds hold simultaneously, upper controls at the two ends are separate machines optimized for one prescribed cut. They may erase larger working storage before the cut and resume larger computations later. No sublinear peak statistical sampler follows. The late proof charges missed active classes under F before conditioning on an observed summary and uses one reserved slot in every occupied column for deterministic correction. These optional constructions are analytic, without new executions.

## Additional nonauthor check of W3's sharper end profile

[W3 17](../w3/17-C1-order-profile.md), SHA-256 135913ba1e196de9e12d0f0788c8a6f7e2eb38cc7db3e794c4cd0788b62a2acd. I read it after publishing my profile. Same-lineage informed check, with shared origins in my earlier §4 and the coordinator's O2. **Proved** at reviewed scope for \(p\le m=o(n)\), in the sense of a lower threshold \(m\log_2(n/m)-O(m)\) with overwhelming probability and an every-tape upper \(m\log_2(n/m)+O(m)\) at a prescribed end cut. This sharpens the constants of my supplement.

* At \(m<r\) there is a complement pivot in every column, leaving all m smaller-side indices iid. A failure on the larger side costs \(\exp(-\Omega(pf^2))\). If the number of smaller-side A classes is j, its contributing weight is at most \(q^{-j}\) times the probability of using only those j classes and non-A tags. Union over the j-sets. Maximizing \((j+(4a+1)/2)^m q^{-j-(4a+1)/2}\) and summing the binomial factors gives the bound printed there. Both \(ak\) and \((4a+1)\log_2 q\) are \(O(m)\). Thus the logarithmic error is \(O(m)\), and a sufficiently large negative constant times m absorbs the polynomial union over budgets and cuts.
* In the early online construction, forcing is triggered only if even all remaining successes could give at most m total marks. Coupling to complete independent potential draws charges at most \(\Pr[Y\le m]\). On normal paths the fact of no forcing is fixed by the selected positions. Redrawing skipped tags from the unmarked alphabet is therefore legitimate. Sorting by maximum index proves the colex rank recurrence. For at most m marks its fixed field is bounded by the m-subset rank since \(C\ge2m\) eventually. The column and active sums cost \(O(m)\) additional bits. This gives the stated upper throughout the first m writes with the common m threshold.
* At the late cut W3 uses a disjoint anchor block retaining a guaranteed tag and pivot for each active A class. The anchor miss probability per class is at most \(\exp(-32 f^2)\), by the two permissible signs per class among at least \(16pf^2\) free slots. The active count is \(O(m/f)\) so retaining all those records still costs \(O(m)\). Conditional on the displayed fixed records, anchor indices and outside tags, ordinary selected indices have no restriction beyond their active alphabet and column sums. The untouched-row pivot event does not filter ordinary choices. Outside coefficients are independent of them since every active class has its fixed pivot among unprinted slots. Thus the product of column completions is valid and the retained anchors always permit data closure. This is a different remedy from my smaller active set with deterministic correction.
* Fresh dyadic grid ranks stay in admissible intervals even on the extreme tapes. Erasure of work bits and recovery by binomial unranking can occur outside the prescribed state instant. Polynomial time and the additive error union are sufficient at the declared sizes. The common conclusion does not assert one program optimizing all near-end thresholds at once and is not a peak-space improvement.

## Evidence and reviews

[Commands, seeds and limits for J002/J003](evidence-01.md), [J009](review-f2q-01.md), [J016/J018](evidence-stream-01.md), [campaign ledger](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json). Python 3.14.4 standard library. The coordinator ran all math jobs with exclusive bounded reservations. J002/J003/J009 used baseline 4b5cb79bf83783255d84557a24dc89490fa559d1 and their result JSONs were byte-identical in [J012](../coordinator/clean-01.json) from 51c77ea3582bed82492ca6880cd51af0549ef99b. J016/J018 used that latter baseline with separately hashed O1 bytes. J012 does not replay them.

- J002 enumerated every p=7 one-turn clock tuple and checked the complete one-turn coefficient fibers on toy q=2,4, the q=16 formula, masks, conditional endpoints, composite p and boundary tapes. The strict one-turn fallback TVs were \(55/448,447/3584,28671/229376\) for q=2,4,16 respectively.
- J003 used direct permutation counting on 823,543 representative two-turn schedules, covering all 5,764,801 by rotations. The total identity counts at q=2 and 4 were 6,370,166,656 and 7,260,208,291,840. U missing-class masses were \(1422705/7109561\) and \(5088327/18086855\), against the same F mass \(16098/117649\). Equal schedule weights are **refuted**. Three-turn slices were partial.
- J009 checked W2 F2Q with 10,752 uniform-mode outputs, cyclic windows, a forced carry-overflow tape and 652,925 separate component inequalities. Independent regenerated noise can break exact cancellation. A single-loss TV bound for approximate mixtures fails even at negligible TV. My [primary review](review-f2q-01.md) and [shared-seed review](review-f2q-s-01.md) with its mandatory [conditioning clarification](review-f2q-s-clarification-01.md) retain the exact primary and supplementary claims at their scopes. Conditional on earlier replaced payloads the H matrix and incoming state are independent uniform. Given H as well, H is fixed and only that state stays uniform.
- [J016](checkpoint-04.md) exposed my invalid fixture omitting a forced rank request. The original source and failed trace remain. J018 used the same O1 sampler with a corrected driver, 112 extreme forced ranks, 56 distinct minimal words, 136 and 155 exact column completions, 12 controlled nontrivial-prefix runs including late failures and 24 production boundary calls. [W3 J020](../w3/cross-01.json) adds 405 column count and 2,790 choice checks and a production p=33 overflow. [Coordinator J021](../coordinator/order-01.json) independently found the same q=2 total identity count with 6,591 missing endpoints and 13,180 zero-mass midpoint pairs. These finite checks support exact identities and boundaries, with no inference of asymptotic computational hardness.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| L1 group, all-turn law and strict sampler | proved | fixed C1, fresh bits for sampling | proof-law G,C,W,Z,S and J002/J003 | [W3 blind](../w3/06-L1-blind.md), [informed](../w3/14-informed-core.md), J012 | keep |
| E1 exact and V1 projections | proved | E1 expected time, V1 unused pivots | proof-law E,V and J002/J003 | W3 informed, J020 for E1 | separate controls |
| Concatenation and one-window extrapolation | refuted | polynomial-length quadratic regime | proof-law R and J003 | W3 blind and informed | reject |
| O1 linear peak reference | proved | chronological one-way model | proof-stream, J018 | [W3 statement](../w3/11-O1-statement-review.md), J020, [coordinator audit](../coordinator/audit-refinements-v1.md) | keep |
| R1 and V2 sharp cut refinements | proved | stated fresh-tail or product-mixture models | proof-state, proof-cut, J009 | coordinator audit and J021 | supplementary |
| F2Q and F2Q-S reviewed versions | conditional for computational comparison | exact DLWE-B and DLWE-S respectively, conjectured | linked reviews and J009 | W1 informed scope only, other records in [W2 report](../w2/report.md) | keep conditional |
| O2 finite assertion and deep region | proved | charged retrospective channel, no other feedback | statement and informed reviews | [W3 reconstruction](../w3/15-C1-order-statement-review.md) and J021 | keep |
| Linear extension to every \(h\ge p\) under adaptive order | refuted | t=p counterexample | early construction | coordinator audit, W3 17 | reject |
| W1 adaptive-order profile | proved by author | O2, pointwise upper controls | profile and three proofs | W3 17 stronger result, exact-version checks to coordinator | supplementary |
| W3 stronger profile | proved in this informed review | same profile, distinct anchors | W3 17 and this report | correlated W1 informed check | supplementary |
| Unrestricted runtime advantage or necessity of nonabelian hardness | unresolved | no such claim established | resource and projection limits | none asserted | do not infer |

No worker Git writes, subagents, extra goal, external messages, resource changes or external theorem dependencies. The coordinator owns integration and any acceptance request. Scope and original assignments are in [plan](plan.md), [role halfway](halfway-01.md), [checkpoint 03](checkpoint-03.md), [O1 evidence](evidence-stream-01.md) and [order statement review](review-order-statement-01.md). Exact closing requests were to include the adaptive-order corollary analytically, keep late conditioning and slot availability separate, and freeze this report. Changes to statements, scheduler, model, observation, hypothesis, code or proof reopen the corresponding review and replay obligations.
