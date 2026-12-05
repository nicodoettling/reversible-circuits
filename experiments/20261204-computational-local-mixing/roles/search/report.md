# Compact local proof search: structural audit

Date: 2026-12-04. Verdict: **keep the full compact search question open; reject
its literal point-transposition analogue.** No new security claim is made for
the frozen NCT schedule. The current user request is computational and overrides
the older mixing-only run scope.

## 1. A less artificial version of H

The existing H samples a uniform h-gate NCT word C, forms B=CC^-1, runs the
exact half-lazy {2,3,4,5} same-product bath T=m^2 times, with h=n^2 and m=2h,
and publishes the complete resulting word W. A valid answer is any palindrome
and any legal history of at most T steps ending at W. This is a legitimate
candidate one-way-function inversion relation. It is not supported merely by
the difficulty of deciding arbitrary circuit identity.

The exact T cutoff leaves a real interpretation problem: an algorithm producing
a valid route of length 10T would demonstrate easy local explanation without
technically breaking H. A natural stronger assumption is:

> For every uniform classical PPT A, the probability that A(W) returns any
> palindrome B' and any valid local history from B' to W is negligible in n.

There is **no additional verifier cutoff tied to T**. The attacker's polynomial
runtime bounds the length of its output. The alphabet, constant windows,
fixed word length, sampling schedule, and complete-description interface remain
exactly as in H. Every challenge has a T-step witness. Verification is polynomial
in input plus output length, using truth tables on at most 30 active wires per
old/new block pair.

**Proved implication:** this stronger average-case local-proof-search assumption
implies bounded H, hence the existing sampler-map OWF claim conditionally. Any
inverter of that map outputs a supported T-step witness, which also violates
this stronger formulation. The converse is not established. The refinement
removes the arbitrary cutoff objection; it does not establish hardness or
representation hiding. It should be presented as a stronger candidate, not an
equivalent renaming of H.

An error version can accept a polynomial-length history ending at W' with
d_H(W',Y)<=t, retaining the hard repair budget and the exact corruption law.
It inherits the t>=m/2 trivial palindrome-repair attack. It does not become LPN
merely because errors are present.

## 2. A complete polynomial attack for literal point transpositions

**Proved.** Let w be any length-m identity word of explicitly specified point
transpositions on n-bit labels. For even m>=2, a deterministic algorithm finds
a legal adjacent Hurwitz/square-refresh route to a literal palindrome using at
most (m^2-m)/2 moves and time polynomial in n and m. The ambient permutation
degree 2^n never appears in the runtime.

This sharpens, for identity endpoints, the vertex-sweep proof in
`experiments/20261014-111117-nonlocal-graph-lift/proof.md`, Section 3.
Products act rightmost first. Both signed Hurwitz steps are exact pair
equalities, and every adjacent square can be refreshed to a fixed square.

**Proof.** At current prefix length L, choose an endpoint v of its first
factor. Maintain one v-incident factor a while sweeping it right. If the next
factor b avoids v, apply (a,b)->(b,bab). If b contains v but b!=a, apply
(a,b)->(aba,a); the first new factor avoids v. If b=a, stop at the square.
If the sweep never found a square, the resulting prefix would be h(v,u),
where h fixes v. This cannot be identity: it sends u to v. Therefore a square
is found after i<=L-2 moves.

Move that square to the right end by

    (a,a,b) -> (a,b,bab) -> (b,bab,bab).

This costs 2(L-i-2) moves. Refresh it to a fixed transposition s repeated
twice, using at most one more move. The prefix left over still computes
identity. Repeat. At length L the cost is at most
i+2(L-i-2)+1 <=2L-3. Summing over L=m,m-2,...,2 gives
(m^2-m)/2. The final word s^m is a palindrome, and reversing the route gives
the accepted explanation. Only label comparison and transposition conjugation
are needed. QED.

Thus the literal-transposition analogue of **even the bounded** frozen H with
T=m^2 is false. This is a search attack; it does not address mixing congestion
or dispute dense fast mixing. Dense transposition mixing therefore cannot be
used as evidence that local histories are difficult to find. Moving to NCT
changes an essential algebraic property: conjugating one NCT gate by another
need not remain in the alphabet, so this sweep does not carry over.

**Exact checks.** `point_normalize.py` independently verifies every recorded
local equality by evaluating its finite union of endpoints. It exhaustively
normalizes all 27 S_3,m=4, 120 S_4,m=4 and 3,936 S_4,m=6 identity words. It
also checks N=2 at m=0,2,8, and finds no odd m=3 identities in S_3. Three
128-bit-label, length-128 samples generated from palindromes by 4,096 random
Hurwitz/square moves have routes of 4,838, 4,817 and 4,722 steps, below the
8,128 bound. Seeds are 107,211,307. These are implementation checks of the
algebraic proof, not sampling or security evidence. Results, command, Python
version, starting commit and source hash are in `point-results.json`.

## 3. Other distinctions needed for a compact assumption

**Proved finite-support observation.** A list of L explicitly named point
transpositions fixes every n-bit state outside its at most 2L listed endpoints.
One can evaluate the full nontrivial support and cycle structure in
O(nL^2) elementary bit operations. Thus poly(n)-length literal point words do
not acquire hidden exponential semantic complexity merely because their labels
are n bits long. The previous section strengthens this to an actual local
history attack for identity words.

**Proved parity caveat.** On n>=4 wires, NOT, CNOT and Toffoli gates are even
permutations: they are products of respectively 2^(n-1), 2^(n-2) and 2^(n-3)
disjoint transpositions. Hence a single odd point transposition has no exact
all-state ancilla-free NCT implementation on those same wires. An implementation
on a clean ancillary subspace changes the representation/interface and requires
an explicit statement of behavior outside that subspace.

**Existing compact attacks retained.** Pair-only NCT history search is
polynomially solvable by complete trace cancellation and a fixed-length route.
The full {2,3,4,5} bath leaves that trace class even in one step, through an
opposing-CNOT braid. Greedy cancellation alone therefore does not break the
full candidate. A commuting gate family is also unsuitable: sort commuting
gates, pair identical symbols, and use square slides to obtain a palindrome in
polynomial time. The frozen uniform NCT seed source does not impose either
of these restrictions.

Symbolic Boolean-polynomial normalization, decision diagrams and circuit
rewriting remain worthwhile attack families, but none has been proved to
produce polynomial-size accepted histories on the full sampled distribution.
Expanding a generic n-wire permutation table or Boolean algebraic normal form
can cost 2^n. The prior 40/40 finite successes used an exponential-in-n truth
table backend; they neither refute nor support asymptotic compact hardness.

## 4. Claim ledger

| Claim | Status | Assumptions | Evidence | Action |
|---|---|---|---|---|
| Any-polynomial-route hardness implies bounded H and its candidate OWF | proved implication | stronger hardness itself conjectured | definition and inversion reduction | offer as cleaner search formulation |
| Frozen full compact NCT H is hard | unresolved | exact published source | no growing-n attack or reduction here | do not promote |
| Literal point-transposition H with T=m^2 is hard | refuted | explicit point labels, adjacent Hurwitz/square legality | vertex-sweep proof and exhaustive checker | exclude this compactification |
| Full semantics of poly-length literal point words is computable compactly | proved | explicit endpoints | support union argument | retain distinction from NCT |
| An odd point transposition has an all-state n-wire NCT realization, n>=4 | refuted | no extra wires, all-state equality | gate parity | require representation change |
| A local normalization theorem for the full compact source | unresolved | would need growing-n compact proof | trace argument does not extend | central next falsification target |

No shared files, manuscript, map, Git state or sampler logic were edited.
