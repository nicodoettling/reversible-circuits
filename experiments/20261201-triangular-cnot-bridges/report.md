# Nearest-neighbor triangular CNOT identity bridges

**Internally proved.** For every n≥3 and every even L≥1024 n⁶, the public sampler returns a literal length-L identity over the adjacent one-direction CNOT alphabet. It offers exact counting-uniform sampling in polynomial expected bit time and polynomial worst-case workspace. For any positive binary fraction ε<1 it also offers a strict-time sampler with total variation at most ε in time polynomial in n,L,log(1/ε). The threshold is independent of ε. The same two guarantees hold on the sparse range 16L≤n−1. The proof gives smaller mode-specific dense cutoffs. Some intermediate lengths at growing n remain unresolved. [Theorem and eligibility formulas](coordinator/integrated-theorem-v1.md) · [Public implementation](bridge_sampler.py)

The size parameter is n wires on a domain of 2ⁿ points. Here write D=n(n−1)/2 for the number of strictly upper matrix bits. The proof files denote this exponent by N. There are k=n−1 equal-weight literal gates. Letter i adds coordinate i+1 into i. Products are written in literal order and act rightmost first. The group is UT_n(F₂), of order 2ᴰ. Each first-superdiagonal bit records the parity of that label count. The empty alphabet at n=1 admits only the empty word, n=2 has one word at every even length, and at every n≥2 the even lengths are precisely the feasible lengths. [Model proof](coordinator/long-proof-v1.md)

## How the dense algorithm gets the word law

Start with an iid word. Prescribed positions allow two kinds of hidden fair choices. At a single position the choice between g_j and the final generator controls the first superdiagonal. At a marked neighboring pair the two orders of g_i,g_{i+1} differ by the matrix unit E_{i,i+2}. In the whole word this changes row i by a known suffix row and preserves every lower row. The visible information defines a *skeleton*, the collection of fixed letters and unordered marked choices. Conditional on it, its hidden assignments are equally likely. On a skeleton with enough independent row directions, solve binary linear systems in descending row order and retain all nonpivot bits. Every compatible endpoint has exactly the same number of assignments. This is the reason repairing a random word reproduces the desired **literal** fiber weights. [Flat-fiber proof](coordinator/long-proof-v1.md) · [Exhaustive skeleton checks](r3-reference/ref-02-results.json)

For closely spaced pairs, scanning a suffix backwards turns a possible missing direction into a walk on a nonzero binary column. A potential built from the position of its first one and the next bit bounds the expected detection time by 20k² literal steps from every start. Across disjoint row intervals the ranks have independent deficiencies under the original iid law. Their exponential moment bounds how much conditioning on identity can increase the probability of insufficient rank. This gives strict sampling already at L≥(k−1)(k+40k²)(k+p+6), with p the leading-one position of ε. [Shorter-threshold proof](r2-triangular/front-proof-v1.md)

Two different constructions close the resource bounds above a length independent of precision. The strict sampler uses several disjoint blocks. A first-good-block repair supplies the words with a good block. A second trial mode draws the all-deficient words with the matching mass, using a truncated biased-walk construction. Every trial and fair-bit cap carries an explicit TV allowance and any global fallback is a true identity. The exact sampler reserves a second certificate to bound the accepting probability at every first-block skeleton. On a rare deficient first block it counts literal completions by splitting at a midpoint and enumerating the intermediate matrix depth first. Its exceptional cost is exponential on some tapes. Its occurrence is rare enough to pay for that cost in expectation. [Strict arbitrary-precision construction](r1-star/accuracy-independent-v1.md) · [Exact expected-time proof](coordinator/long-exact-v1.md)

The elementary projected-walk and rank estimates are proved locally. The literature inspection checked the lazy unconditioned upper triangular walk in Peres and Sly, Theorem 1. The literal bridge constructions require the separate fiber and change-of-measure arguments above. [Source obligation](coordinator/source-obligation.md) · [Peres and Sly, Theorem 1](https://arxiv.org/pdf/1105.4402)

## Other covered inputs

| Candidate | Claimed target and scope | Identity, length and literal coverage | Exact diagnostic | Verdict |
| --- | --- | --- | --- | --- |
| Star orbit counts and unranking | All feasible star CNOT+NOT lengths | The exact decoder bijects ranks onto every word. The strict fallback is a doubled-label identity. | Every full-group state through the stated depths at d=0,1,2,3 | Promote |
| Triangular spatial runs | Even 16L≤n−1, plus elementary cases | Every bridge occurs in the uniform proposal. Full endpoint rejection preserves uniformity on acceptance. | All proposal ranks in 36 small cases and explicit switching counts | Promote in range |
| Triangular dense block solvers | I1 and the individual cutoffs | Exact mode reaches every bridge. All strict outputs meet literal length and endpoint, including fallback. | Full tiny skeleton laws, independent direct actions, mixed-branch weights | Promote in range |
| Column-deletion recursion | All feasible lengths as a finite reference | Exact global unranking is available with explicit exponential enumeration. | Equal summaries yield 11 versus 9 lifts. | Keep conditional law and obstruction |

These are direct word samplers. A Hurwitz-orbit transition kernel is absent from both libraries' algorithms. The finite diagnostics include all positive and zero prefix counts on the stated ranges, per-position gate frequencies, multiplicities and repeats, midpoint matrix entries or ranks, and row/column correlations. [Star and sparse report](r1-star/final-star-sparse-v1.md) · [Column and switch report](r2-triangular/final-v1.md)

In the star control the affine group law has the cross term b·a′. For a fixed prefix, four counts of the pairs (a_i,b_i) and the central bit c suffice for exact suffix counts. Each of the 2d *labeled* next letters receives its own completion count. There are 2 binom(d+3,3) compressed states for d≥1. In the sparse triangular sampler, disjoint active runs act on disjoint wires. Count interleavings exactly, enforce identity on short runs, then test the whole endpoint. A switching bound under the actual proposal gives acceptance at least 1/2 before the fair-rank draw. The count tables have polynomial worst-case sizes in this range, potentially with a high polynomial degree. [Star proof](r1-star/star-v1.md) · [Sparse proof](r1-star/sparse-v1.md)

## Use

From the experiment directory, the following calls return tuples of zero-based gate labels. A triangular label j adds wire j+1 into wire j. Star labels 0,…,d−1 denote the X gates and d,…,2d−1 denote the Y gates.

~~~python
from bridge_sampler import triangular, star

approximate_word = triangular(4, 4096, epsilon="0.001")  # TV at most 1/8
exact_word = triangular(3, 4096)                         # exact, expected time
star_word = star(2, 6)                                   # uniform among 400 words
~~~

The strict API takes a promised valid positive binary fraction below one. It need only read through its first 1. An infeasible length raises ValueError. OutsideProvedRegime identifies a feasible triangular input beyond the proved polynomial cutoffs. Experiments use seeded generators for reproducibility; the theorem uses independent fair bits. [Interface](bridge_sampler.py) · [Boundary and dispatch checks](coordinator/integrated-raw-v1.json)

## Remaining mathematical obligation

Delete all occurrences of the terminal generator, obtaining a closed base word z of length h. Let v_j be the last base column after j prefix letters. If K=L−h terminal letters are reinserted with gap parities a, the final column constraint is Σ_j a_j v_j=0. The contribution of a feasible parity vector is binom(h+(K−|a|)/2,h). Summing those contributions gives C_z(K). The required base marginal assigns mass proportional to C_z(L−h) across both h and z. Even with the correct base distribution, the generic conditional lift currently uses a potentially exponential syndrome table. [Lift law and proven limitations](r2-triangular/extension-proof-v1.md)

At n=4,h=4,K=2, base words 2211 and 2112 in one-based labels have the same counts, endpoint and gap-column span. Their exact lift counts are 11 and 9. More generally, an oracle giving the exact lift count for every specified closed base computes counts of exact covers by triples by a polynomial-time interpolation reduction. This result is scoped to arbitrary-base exact evaluation. The global polynomial sampling question in the uncovered range remains open. [Independent reduction audit](r1-star/extension-referee-v2.md) · [Finite reduction checks](r2-triangular/reduction-results-v1.json)

One next investigation is to bound the tilted base law on typical prefixes and sample their conditional lifts efficiently. A sufficient pair of statements would give TV ≤ε/3 for the base draw and average conditional-lift TV ≤ε/3 under the true base marginal, with a polynomial-time implementation and feasible fallback. The joint TV is at most the sum by contraction of a common lift kernel and averaging the conditional distances. Neither of these estimates is established in the missing range.

## Verification and corrections

All 13 verification programs reproduced their recorded mathematical JSON payloads from committed sources at `e74ee4f0896417e37a3a421023bd0bfc32e665f8`. Each ran in a fresh Python process under the single bounded job. Only command paths and base-commit metadata were normalized. Counts, exact rationals, seed-specific outputs and stored source hashes all matched. The independent coordinator reference used full endpoint closure and direct rightmost-first action on every input, including n=5 and d=3 cases. At L=6 it found 20, 111 and 352 triangular bridges for n=3,4,5. An exhaustive n=3 mixed-branch test assigned each of its 20 bridges one-trial mass 1/32, giving acceptance 5/8. Production interface checks reached n=5,L=600000 and verified the returned words on those calls. [Clean reproduction](coordinator/clean-reproduction.json) · [Independent full-state reference](coordinator/coordinator-raw-v1.json) · [Exact branch weights](r3-reference/ref-03-results.json)

An exact retry counter in the first star and sparse implementations could grow indefinitely on a run of rejected ranks. The v2 files used by the public API bound the live workspace on those tapes. The initial reviewer endorsement was qualified, all affected executable claims were reopened, and a fresh test forced more than 8,400 rejections in each corrected sampler. The original code and rejection witnesses are retained. [Correction](r1-star/space-repair-v1.md) · [Recheck](r3-reference/supplement-a-v1.md)

The four contexts used the same model. The blind referee froze its own model assessment and candidate dense proof before access to the proposed proofs. It subsequently reviewed the exact versions, including informed reviews of later refinements. The campaign requests operator review of the positive long regime; native G4 remains unresolved. [Final referee supplement](r3-reference/final-supplement-v1.md) · [Second integration review](r2-triangular/integration-review-v1.md) · [Claim ledger](claim-ledger.md)
