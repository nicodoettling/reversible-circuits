# R1 connectivity final report v1

2026-11-14. Frozen before the 21:00:36 claim deadline. Role verdict: keep the new qualitative exposure lemma and its dimension-two corollary; general irreducibility remains unresolved. Separately, retain the reviewed hyperplane obstruction in its exact stated scope: this kernel has no uniform inverse-polynomial worst-case gap. No security verdict for the actual F1 start follows.

## Assigned scope and execution

The authorized target is the GL_d(F_2) pilot with the full uniquely labeled transvection library, counting-uniform identity words and the exact uncapped transported pair-refresh kernel, with rightmost-first products and no wrap. This is explicitly separate from the historical S_N {3,4,5} objective. Frozen Sample admits m=0,2 and even m>=2d+6 and uses T=d²m²; none of the work changed the sampler, schedule, library, target or strict fallback.

The full task and model/tier distinction are preserved in task-v1.md. Requested model/effort/tier were gpt-6-astra/ultra/default; the coordinator states that this context inherits that configuration, but this role has no provider execution verification. No descendant, second CLI/model session, numerical mathematical job, network request, installation, Git operation, configuration change, or edit outside this role directory occurred.

All required project, campaign and exact F2 inputs were read, as were the sampler skill and mathematical-proof-audit skill, audit protocol and probability regressions. The immutable intake was not edited. No literature theorem was used.

## Main constructive result

The frozen full proof is connectivity-proof-v1.md, SHA256
`8e819030aa6f2162f4485d755f8b370594ee9c25405dff5404942c521970abb4`.

C1 shows that transported K and adjacent complete pair refresh have identical communicating classes. C2 proves that any transvection word with dependent image vectors reaches an adjacent rank<=1 pair in at most m² legal K moves. C3 proves every nonempty identity word satisfies that dependence, using the exact product expansion U(I+A)^(-1)C and the inequality rank(U)+rank(C)<=m. Thus no communicating class can avoid all rank-zero and rank-one refresh opportunities.

This is an existence/path-length result. The stationary frequency of these opportunities can be exponentially small, so no probability or conductance lower bound follows.

C4 proves irreducibility for d=2 at every even length because a two-factor rank-one endpoint is impossible there, so C2 exposes a square. Square sliding and induction then connect all words to one doubled-symbol word. The fibers m=0,2,4 are connected in every dimension by elementary arguments. These boundary statements are not presented as growing-d evidence.

The first remaining sufficient lemma is SQUARE-EXTRACTION: for every d>=3 and every even m>=6, every identity word reaches an adjacent repeated transvection by adjacent same-product pair moves. If established, square sliding/removal would prove full even-length connectivity. C2 exposes a rank-one product, which may be a nonidentity transvection rather than a square. This is the exact remaining gap in this route. A theorem only above the Sample threshold would still need shorter residual fibers classified before this induction closes.

## Retained failures and boundary checks

The distinct common-image identity triple (u,c),(u,e),(u,c+e), with u=e_1,c=e_2*,e=e_3*, refutes square extraction at odd length. Every length-three identity word lacks an equal pair. Concatenating two such triples provides an even square-free displayed word but is not claimed to be a reachability obstruction.

The exposure proof genuinely uses a complete rank-two replacement when a commuting pair has independent image and covector labels; pure Hurwitz merely swaps that pair and does not supply the image addition. The proof therefore does not repeat the historical global-uniformity error for pure Hurwitz walks.

supplement-v1.md proves a variable-length reduction of every identity word to empty using pair replacements plus rank-one fusion and square deletion. An even initial word uses an even number of fusions, but turning paired fusions into fixed-length paths requires a lifting lemma that is absent. The report preserves this failed route, rather than implying that parity or group generation fills the gap. A central-square monoid idea is recorded only as unproved.

No numerical experiment was requested or run by this role. r4 supplied an algebraic check of the elementary pair identity. Full finite-check status and exact-version certification belong to the coordinator's ledger.

## Exact-version review of the hyperplane obstruction

The frozen r3 artifact reviewed was hyperplane-obstruction-proof-v1.md with SHA256
`d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577`.

The complete referee reconstruction is hyperplane-referee-v1.md with SHA256
`b06872fe518948e62236343200602a9d44e4acf6ccbb111a7bdda08ab61e006e`.

I found no defect in the restricted-alphabet counts, exact nonlocal segment action, rank-two invariance, restricted-bridge conditioning, even return-moment ratio, stationary cut mass, indicator Rayleigh quotient or parameter substitution. The exact d=3 iid exceptional fraction is 11/27. The d=2,m=2 and d=3,m=2 hand controls recover the actual half-refresh Rayleigh quotient 1/2 and do not conflict with the deliberately loose theorem bound.

The proof gives gap(K)<2^(3-d/2) along m=4d. In particular d=32,m=128 refutes gap>=1/(dm), and the infinite admitted subsequence refutes every uniform inverse-polynomial worst-case gap in d,m. The reviewed proof permits reducibility and does not presuppose it. The cut's possibly tiny global mass prevents any inference that F1's actual start occupies it; actual-start convergence and computational security remain open.

An optional separately marked stationary first-exit union-bound corollary is included in the referee report, but is not needed for the reviewed r3 claim. It must receive its own fresh review before promotion. All review here is nonblind and correlated same-model work, not independent statistical certification.

## Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| K and adjacent pair moves have same communicating classes | proved by author; review pending | exact uncapped K and complete fibers | connectivity-proof-v1 C1 | elementary expansion; same-model review requested | keep |
| Dependent image vectors imply <=m² path to rank<=1 pair | proved by author; review pending | binary full transvection library | connectivity-proof-v1 C2 | r4 checked local identity algebra; full fresh review pending | keep |
| Every nonempty identity word has dependent images | proved by author; review pending | rightmost-first ordered product | connectivity-proof-v1 C3 | direct expansion and rank inequality | keep |
| All d2 even fibers and all-d m0/2/4 fibers connected | proved by author; review pending | C1–C3 plus elementary base cases | connectivity-proof-v1 C4 | boundary algebra; no new computation | keep |
| General even irreducibility | unresolved | would follow from SQUARE-EXTRACTION | connectivity-proof-v1 open lemma | odd-triple regression forbids blanket version | do not promote |
| Variable-length reduction implies fixed-length connectivity | unresolved implication | missing lift/cancellation lemma | supplement-v1 | parity alone explicitly insufficient | retain failed route |
| Universal inverse-polynomial worst-case gap | refuted if r3 theorem accepted | frozen exact K; admitted subsequence m4d | r3 proof v1; hyperplane-referee-v1 | full same-model reconstruction; no defect | recommend reject gap claim |
| Actual F1-start forgetting by frozen T | unresolved | cannot infer from rare cut alone | scope statements in both reports | no discrepancy lower bound for actual F1 | preserve open status |

## Files created by this role

- task-v1.md
- checkpoint-v1.md
- connectivity-proof-v1.md
- supplement-v1.md
- hyperplane-referee-v1.md
- report-v1.md

All are within experiments/20261114-f2-convergence/r1-connectivity/. Immutable v1 files were created by writing temporary files and renaming. Any later review response will use a new version or separate response artifact. This role did not run Git because the coordinator owns repository status and commits under the explicit campaign contract.
