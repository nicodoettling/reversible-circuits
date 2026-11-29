# r2 quantitative final report v1

**The actual F1 start has a proved L² bound with exponent O(d²), and its frozen-time convergence reduces to an explicit initial slow-spectrum estimate. That estimate remains unresolved. The universal polynomial-gap route is refuted by r3's separate hyperplane obstruction.**

Verdict: **keep the actual-start variance route; reject the universal polynomial-gap route for this exact kernel.** This role supplies proof progress and a sharper remaining obligation, not a general F2 mixing or security theorem.

## Frozen scope

G=GL_d(F_2), d>=2; the fixed public library is all uniquely labeled transvections I+uc with u,c nonzero and c(u)=0. Products act rightmost first. The target π counts ordered length-m identity words uniformly. Exact uncapped K holds with probability1/2, otherwise selects uniform i<j, transports j to i+1 by descending right Hurwitz moves, exactly refreshes the pair at equal product, then applies increasing inverse transport; no wrap. The actual start is the immutable F1 implementation. Admitted requests are m0,2 and even m>=2d+6, with unchanged T=d²m². Odd identity lengths exist at d>=3 but remain unsupported. No conclusion transfers to the historical S_N local block chain or the strict capped kernel without its separate coupling error.

## Strongest reviewed results

1. **Warm bound.** For actual f0=dμ_F1/dπ,

       ||f0||²₂ <=p_m(I) M^(2d+6) E[M^(-k(P))]
                 <=M^(2d+3-floor(d/2)) <2^(4d²),

   where M=(2^d-1)(2^(d-1)-1), P is the actual iid prefix, and k(P) is the number of independent doubled padding symbols. This follows from an injective raw-word encoding, p_m(I)<=1/M, and L² contraction under conjugation/rotation. It does not say F1 is initially close to uniform.

2. **Surviving exact reduction.** Let P_slow be K's orthogonal projection onto the CLOSED eigenvalue interval[1-2/m²,1], and S_F1=||P_slow(f0-1)||²₂. Then

       TV(μ_F1 K^T,π)
         <=(1/2)sqrt(S_F1+exp[-(4-4 ln2)d²]).

   Thus S_F1<=exp(-2d) would imply negligible error at the frozen schedule. This is **the first unproved inequality**. Additional centered eigenvalue-one modes, if the chain is reducible, are included. No irreducibility or global gap is assumed. The earlier terminal-Rayleigh sufficient condition is retained with a proof but is potentially overstrong; a three-state fixture demonstrates why tiny persistent slow mass should be kept explicitly.

3. **Actual initial mass of the obstruction family.** At m4d,d>=3,

       μ_F1(dim span{image labels}<d)<2^(4-d-floor(d/2)).

   This uses both iid prefix and fresh padding, conditioning on the full prefix before averaging. It shows that r3's hyperplane cuts are initially rare under F1 at that length. It gives no bound on later entry or spectral overlap: an event can be rarer under π still, making its normalized L² coefficient large.

4. **Positive d2 boundary, with r4.** The exact all-even-length d2 kernel has gap1/m and is irreducible. In F3 reflection coordinates it is a translation walk; the character eigenvalue is1-B/[m(m-1)], where B counts unequal pairs in a transformed coordinate list. Every nonconstant list has at least m-1 unequal pairs, and equality occurs. Thus S_F1(2,m)=0 for admitted m>=10. No d>=3 inference follows.

## Exact artifacts and review

The authoritative full proof is[proof-v2.md](proof-v2.md), SHA256
`f86974aa18f6665ed9fb2ee6c0c4540b7450650d687906d12b75f0c1a4eedb3c`.
It contains the complete unchanged[proof-v1.md](proof-v1.md), SHA256
`d6c32fdf99ee800a5e5a912ff277200050c7d013da55b93ff3d8aa2b0c57c454`, plus the explicitly superseding spectral-tail refinement. All failed shortcuts and minority findings remain.

R3 reviewed both full exact versions and requested no repair. Its full v2 review is
[../r3-obstructions/r2-cross-review-v2.md](../r3-obstructions/r2-cross-review-v2.md), SHA256
`35a4134d58813a673fd954194fb202d7cc9cdf088b5462e733018ea4fc5a7b36`.
This retains the full v1 referee report. These are same-model, shared-lineage reviews and are correlated. Review certifies neither unproved ST-F1 nor security.

Our[exact cross-review](cross-review-v1.md), SHA256
`b48fa6355589dd3e80eedac8f5c59cb0f7b391c955122e2939afe331897e8c67`, reads and checks the entire r3 hyperplane proof, r4 exact script/raw artifact, and the weaker prefix-only initial-mass bound. No error was found. In particular GAP-F2 is refuted at admitted d32,m128, and exponential worst-case gap decay holds along m4d. This leaves actual F1 convergence open.

## Verification and regressions

No mathematical computation was launched by r2; only read/write/hash/status operations were run. R4's coordinator-reserved deterministic standard-library check used Python3.12.3 and bound its exact code and intake hashes in[../r4-finite/raw-v1.json](../r4-finite/raw-v1.json). The full script was inspected. At admitted d2,m10 it checked19683 character cosets and1350 basis transport-refresh cases, with exact gap1/10, initial chi-square40, initial Dirichlet12 and initial Rayleigh3/10. The chi-square40 also has a separate hand proof by intersecting the two cyclic doubled-matchings. These are finite exact checks, not growing-d evidence.

The coordinator's separate reserved[referee-checks-v1.json](../coordinator/referee-checks-v1.json), Python3.12.3, records20 exact rational terminal-Jensen checks, a refutation of the invalid one-step Rayleigh-squaring shortcut, and a replay of the small-slow-mass fixture. At t10 its terminal quotient is below1/50 while TV is below1%; the initial slow mass is exactly1/5000. This verifies the claimed distinction between a sufficient terminal quotient and a necessary mixing condition. It does not validate ST-F1 for GL.

CP-1 remains rejected:21/2000>1/100 despite the selected posterior21/221<1/10. Our proofs explicitly declare the terminal spectral weights and condition on the entire prefix before using padding independence. No product of adaptive marginal hit bounds appears. The old F1 cyclic-duplicate rejection remains fully valid. Boundary m0,2 controls, d2 parity, d>=3 unsupported odd words, and strict-versus-uncapped sampling remain separated.

## Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| R2-WARM norm²<2^(4d²) | proved, scoped internal review | exact frozen F1 | proof-v2 full v1 section | r3 exact-version proof reconstruction; d2 hand/raw check | retain |
| R2-SPLIT frozen-time bound | conditional | explicit S_F1 bound needed only for small-error corollary | proof-v2 new front | r3 full v2 review | retain implication; do not assume premise |
| ST-F1<=e^-2d | unresolved | actual frozen density and kernel | standalone inequality in proof-v2 | no proof or refutation | first next obligation |
| TE-F1 terminal quotient suffices | conditional | terminal quotient>=2/m² | proof-v1/v2 | r3 review; coordinator exact regression | retain as sufficient, potentially overstrong |
| F1 initial hyperplane-union mass | proved, scoped internal review | m4d,d>=3, exact initialization | proof-v1/v2 | r3 conditioning audit; compatible r4 weaker bound | retain without spectral inference |
| d2 even-length gap1/m | proved boundary theorem | exact frozen kernel, even m>=2 | proof-v1/v2 plus r4 | r3 full proof review; exact admitted d2,m10 check | retain positive boundary |
| Universal polynomial worst-case gap | refuted | exact frozen K, m4d family | r3 hyperplane proof | r2/r4/r1 reviews and finite fixtures | retire global-gap premise |
| General actual-F1 convergence/security | unresolved | no missing assumption silently filled | all reports | not established by finite checks | no security promotion |

The independent-check column denotes distinct calculations or reviewers, not statistical independence of model-based review.

## Role files and handoff

All r2 writes are confined to `experiments/20261114-f2-convergence/r2-quantitative/`:

- `task-v1.md`
- `checkpoint-v1.md`
- `proof-v1.md`
- `proof-v2.md`
- `cross-review-v1.md`
- `report-v1.md`
- `report.md` (entry pointer to this immutable report)
- `bindings-v1.sha256` (artifact hashes)

No intake, shared manuscript, HANDOFF, skill, configuration or other worker file was edited. No Git mutation, package install, descendant or separate model session was started. `git status --short` was inspected before delivery; other concurrent role/coordinator changes are not r2 edits. Current inspected checkpoint was c7cdb602925bf290e73aaa6a03ad7a6a1fbc7b9b; the coordinator owns subsequent commits and the complete campaign-wide changed-file inventory.

The next mathematical target is to bound actual F1 overlap with slow eigenfunctions, with stationary normalization included. Connectivity paths and small initial cut mass do not provide that bound. General d>=3 irreducibility is also still open according to r1; the spectral projection deliberately retains that possibility. No further in-scope quantitative closure is claimed.
