# Local invariant and frozen-fiber audit

Verdict: **keep two exact negative findings and the padding repair; no break
of the canonical padded hypothesis.** Model and full-description target are
those in the root plan. Products act rightmost first. K is the half-lazy exact
same-product kernel with nonwrapping block lengths {2,3,4,5}. Every possible
local replacement, rather than a sampled subset, is included in the finite
connectivity and frozen-state checks.

## 1. Additive invariants: a failed attack with a general conclusion

For each n and each length r, enumerate every gate word. Within each exact
product bucket, XOR its gate-count parity vector with a fixed representative.
The span of these differences is exactly the constraint space for additive
GF(2) gate-count invariants of all included local rules.

| n | gate count | lengths included | rank | nullity | surviving invariants |
|---|---:|---|---:|---:|---|
| 3 | 12 | 2..3 | 9 | 3 | NOT/CNOT/Toffoli count parities |
| 3 | 12 | 2..4 or 2..5 | 10 | 2 | total length and endpoint sign |
| 4 | 28 | 2..3 | 25 | 3 | NOT/CNOT/Toffoli count parities |
| 4 | 28 | 2..4 or 2..5 | 27 | 1 | total length only |

All 248,832 n=3 length-5 words and 17,210,368 n=4 length-5 words were examined;
the latter have 2,143,642 different products. Metadata and per-length counts
are in `results-n3-r5.json` and `results-n4-r5.json`. The n=3 Toffoli parity
is the sign of the endpoint permutation, so it cannot distinguish equivalent
circuits. Its persistence at n=3 must not be extrapolated to n>=4.

**Proved general statement.** For every n>=4, any additive gate-weight
invariant into an abelian group, preserved by every allowed local rule, is
a function of total word length alone. In particular it cannot distinguish
same-length equivalent descriptions.

**Proof.** The n=4 output supplies 27 explicitly listed length-3/4 relations.
`certificate.py` independently evaluates these relations on all 16 inputs,
without importing the enumeration core, and computes rank 27 over GF(2).
Their difference vectors all have even parity, so they span the entire
27-dimensional even-parity subspace of GF(2)^28. Therefore any GF(2) invariant
has equal weights on every n=4 gate. Embed these relations into every
four-wire subset of n wires. Every gate uses at most three wires, so its
support together with wire 0 fits into four wires. On that subset its weight
equals the weight of NOT_0. Thus all weights coincide for every n>=4.

For an arbitrary abelian group, the rule gg <-> hh implies
2(w_g-w_h)=0. Subtract a reference weight: all remaining weights are in the
2-torsion subgroup, which is an F_2 vector space. The same relation matrix
forces all differences zero. This proves the claimed extension. The proof
uses a tiny finite certificate plus an explicit completeness/embedding
argument; it does not infer asymptotic mixing from numerical observations.

Limit: this eliminates global additive count invariants. Nonlinear,
position-dependent or fiber-specific invariants and slow mixing remain open.

## 2. Exact finite disconnection and a compact frozen witness

`components.py` enumerates all words and all legal local edges, using a
union-find structure. For every fixed window position it joins all words
whose remaining context and window product agree. This enumerates the
connected components of precisely the support graph of K; laziness and
positive selection probabilities do not affect components.

| n,m | words | endpoint products | local components | disconnected endpoint fibers |
|---|---:|---:|---:|---:|
| 2,8 | 65,536 | 24 | 24 | 0 |
| 3,6 | 2,985,984 | 29,490 | 32,308 | 2,540 |

At n=3,m=6, 2,280 endpoint fibers have two components, 246 have three, 12 have
four and two have six. The identity fiber itself is connected (13,092 words).
These are exact finite graph facts, not estimates of asymptotic conductance.

A particularly small example is a two-word endpoint fiber whose two words
are both frozen. Write N_i=NOT_i, C_(i;j)=CNOT with control i and target j,
and T_(ij;k)=Toffoli with controls i,j and target k. Then

    A = N_0 T_(02;1) T_(01;2) C_(1;0) C_(2;1) T_(01;2)
    B = T_(02;1) C_(1;2) C_(2;0) T_(02;1) T_(01;2) N_0.

Both have truth table [1,0,4,6,2,7,5,3]. For each word, every window of each
length 2..5 has exactly one same-product factorization of that length: the
window itself. Hence K holds forever at each word, and their laws have TV
 distance 1 for every time T.

`frozen.py` verifies this short certificate with the exact meet-in-the-middle
fiber routine. It also embeds A,B into n=4 and n=5 and exhaustively checks
all same-product replacements in those larger gate alphabets: both words
remain frozen. The n=4 raw failure therefore does not depend on n=3 sign.
No claim is made here that frozen status persists for all n.

**Refuted finite variant:** common-fiber mixing or equivalent-description
hiding for every unpadded circuit at n=3,4,5,m=6, regardless of T. **Unresolved:**
a growing security-parameter version. A finite counterexample alone does not
refute an asymptotic assumption that excludes these dimensions or uses padding.

## 3. Padding repairs this witness immediately

This obstruction does not survive even one common square pad. In the n=3
alphabet recorded in the raw files, A=[0,7,11,1,6,11] and
B=[7,10,2,7,11,0]. Append NOT_0 NOT_0 (indices 0,0) to both. A legal path is

    [0,7,11,1,6,11,0,0]
    [0,7,1,7,0,10,7,0]
    [7,10,2,10,7,10,7,0]
    [7,10,2,7,11,0,0,0].

Its three replacements have lengths 5,5,4. The path was found by exhaustive
bounded bidirectional search, visiting 570 states; each edge is produced from
an exact same-product fiber. Appending a further common square embeds this
path at m=10. Since these are literal gate identities, the same paths work
when embedding into any larger wire set.

**Proved for this pair:** common square padding of lengths 2 or 4 connects
the endpoints in three local moves. This is only a connectivity repair; it
is not a mixing bound and does not establish a general padding theorem.
Canonical compiler outputs already contain substantial structured redundancy,
so the frozen raw pair must not be presented as a break of their padded M_R.

## 4. Reproduction, dependencies and next obstruction

Commands (all from repository root):

    python3 -B experiments/20261204-local-hiding-test/roles/invariants/invariants.py --n 3 --max-r 5
    python3 -B experiments/20261204-local-hiding-test/roles/invariants/invariants.py --n 4 --max-r 5
    python3 -B experiments/20261204-local-hiding-test/roles/invariants/certificate.py
    python3 -B experiments/20261204-local-hiding-test/roles/invariants/components.py --n 2 --m 8
    python3 -B experiments/20261204-local-hiding-test/roles/invariants/components.py --n 3 --m 6
    python3 -B experiments/20261204-local-hiding-test/roles/invariants/frozen.py

All use Python 3.12.3, the standard library, deterministic enumeration, and
starting commit b96b214f636af3e865bf3eb3bbf44859205d1a13. Source hashes are in
each raw JSON. The frozen-state checks depend on the previously validated
exact NCT core; the independent rank certificate imports no such code.
There was one corrected syntax error while adding compact witnesses to the
component script; the final script was rerun for both recorded cases.
No run was cut off or treated as a security success. No sampler code changed.

The first remaining lemma for common-law reasoning is connectivity of the
specified *padded canonical* starts; then quantitative, negligible-error
forgetting. The raw frozen pair makes padding a real obligation, while its
three-move repair shows why disconnection of unpadded words is insufficient
to reject the proposed useful-range hypothesis.
