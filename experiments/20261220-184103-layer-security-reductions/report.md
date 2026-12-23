# Positive security reductions for Assumption B

**Verdict — keep the new reductions for review. The security of the native walk is unresolved.** [Proof, 15 pages](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Results](results.jsonl)

## What is new

The earlier [obstruction](../20261220-172938-additive-transport-bounds/proof.pdf) concerns a proposed sufficient condition for the [fully exposed game in Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex). Here the old circuit is indexed by the representatives of disjoint windows of four gates. Knowing the products and the outside letters, one integer rank identifies the whole circuit. Reversibility lets us study its law conditional on the release.

1. Hiding every marked update reduces to hiding an update at an undisclosed position in a fixed layer. At layer size \(k\) the loss is at most \(2k\) plus an exponentially small truncation term. Hiding the entire layer gives a factor of two. Reversal leaves just two phases to check. Page 4 gives a one-bit formulation.
2. The old rank has \(\Omega(M)\) bits of conditional min-entropy outside \(e^{-\Omega(M)}\) discarded mass. Deferred final updates give an explicit mixture of flat distributions. With unrestricted permutation size, this yields (3) for every fixed source with sufficiently short support.
3. At native time \(T=M^3\), the information loss between consecutive times also controls all the disjoint windows together. The resulting bound on the full-layer statistical error is \(O(\sqrt{\ln n}/n^2)\). It gives polynomial-size permutations at this error level via uniform cyclic translations.
4. For a generator with gap \(\epsilon\), the sufficient upper bound on B is \(2\max_a D_a(G,p)+2\epsilon+2^{1-n}\). Here \(D_a\) is the average distance of the actual conditional rank law to mixtures of permutations of the generator output, under a circuit-size budget. Mixture selection need not be efficient. [Shaltiel and Umans, Corollary 5.8](https://users.cms.caltech.edu/~umans/papers/SU01-final.pdf) provides one possible worst-case input under exponential deterministic circuit hardness in E. It permits a budget of half of the original exponential output length once overhead fits. The representation at the required precision and size is **open** for that generator.
5. The relaxed condition (6) on page 9 allows arbitrary circuits whose combined output on uniform tapes is close to uniform. Both (4) and (6) still have a complexity obstruction for generators secure against nondeterministic circuits, conditional on the 3CNF proof in the earlier note and NP differing from coNP. The original deterministic guarantee leaves this question open.
6. A separate control uses the full physical alphabet, a single phase, and correlated shifts of its vector of ranks. This is a reversible, product-preserving refresh with an exact efficient representation in (4). It gives computational hiding of that phase under a quantitative generator guarantee. It differs from the native schedule. The proof makes no claim that composing four such refreshes handles overlapping phases.
7. For a changed compiler that refreshes the input in fixed disjoint four-gate blocks before padding, the loss from a chosen edge to average B is at most \(5wd^m/((M-m+1)V_D)\), where \(V_D\) counts the untouched choices. An aligned edit has zero gap. Large untouched fibers reduce the loss. For rigid untouched blocks the bound may be five times the old one. The general loss remains exponential.

## Model

Full ordinary positive Toffolis, rightmost gate first, all inputs, \(d=n\binom{n-1}{2}\), even \(n\ge26\), \(M=2n^4+5\), \(w=M-3\). Independent uniform starting letters and independent uniform mark. The walk holds with probability one half. Otherwise it refreshes a uniform nonwrapping window of length four at its old product including itself. The extra initial update in the second law has no hold. Both entire words and the location are public. No noise. The proof target is computational indistinguishability for polynomial-size nonuniform classical circuits with error at most \(2^{-n^\gamma}\) for some fixed \(0<\gamma<1\). This study checks proof identities and does not search for cryptographic distinguishers.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Layer reductions | Proved | Disjoint commuting projections | Theorem 1 and Proposition 2 | 846 finite projection identities | Keep |
| Conditional rank entropy and mixture existence | Proved | Stationary native walk | Theorem 3 and Lemma 4 | Last-touch counts and 13,021 support placements | Keep |
| Generator reduction | Conditional | Quantitative generator security and size-limited approximation | Theorem 5 | Uniform arithmetic and fixed-circuit composition | Keep |
| Generator-specific lemma | Unresolved | Fixed generator and rank convention | Equations (4), (6) | Unrestricted and lower-precision versions proved separately | Inconclusive |
| Single-layer control | Conditional | Quantitative pseudorandomness | Proposition 6 | Full physical product and symmetry checks | Keep only for its phase |
| Improved insertion loss | Proved implication | B and changed preprocessing | Theorem 7 | 6,640 pairs of choices on nonaligned edits | Keep |
| Whole-layer entropy bound | Proved | Stationarity and conditional digit independence | Theorem 8 | Exact transition masses and numerical entropy | Keep |
| General iO | Conditional | B and the Section 53 compiler | Existing manuscript dependency | No independent audit of that compiler | Leave conditional |

## Verification

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Correlated rank shifts | Reversible stationary iid law for a fixed layer | Every product preserved | No Hurwitz requirement | 144 product labels and 6,561 words, three wires | Keep |
| Native kernel, short control | Stationarity and information inequalities | Every redraw constrained to its product | No Hurwitz requirement | All rows at \(M=4,5,8\), three wires, \(T=1\) | Keep for identities |
| Compiler preprocessing | Chosen-word release | Preserves the input product | No Hurwitz requirement | Four aligned, nine crossing and two trailing edits | Keep |

No changes to production sampler logic. All small parameters test identities, with no asymptotic inference from the numerical values. The control table of shifts in the checker is deterministic and is used only to validate arithmetic. No pseudorandomness is assumed of that table.

## Reproduction

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d, with four earlier untracked directories. CPython 3.14.4, standard library only, and pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025. Fixed exhaustive controls with no random seeds. All 17 output records reproduced byte for byte. Run from this directory.

~~~sh
out=/tmp/reversible-20261220-layer-184103
mkdir -p "$out"
python3 -B check.py > results.jsonl
python3 -B check.py > "$out/replay.jsonl"
cmp results.jsonl "$out/replay.jsonl"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/1.txt"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" proof.tex > "$out/2.txt"
cp "$out/proof.pdf" proof.pdf
~~~
