# Independent conceptual attack audit

Verdict: **keep the interface distinctions; no security promotion**.
This is the coordinator's faithful summary of the worker's returned analysis.
The worker had no filesystem, web, or collaboration tools and did not inspect
the cited project evidence. The coordinator must supply source verification.

1. History recovery, source identification, and iO are distinct. Failure to
   recover a full history does not rule out a one-bit source classifier.
2. Explicit point transpositions have at most 2m named support points. Compute
   the permutation on that support, sort its nontrivial cycles canonically,
   and output a fixed transposition factorization. This is polynomial in m
   and log N even if N=2^n. Equal permutations give identical encodings.
   The minimal factorization length is at most m and has matching parity;
   square padding gives a common requested length when N>=2. This semantic
   canonicalization does not itself construct a local rewrite certificate.
3. If all inverse local steps are public and efficient, the final word and
   program reveal the initial word by reverse replay. Mere heat-bath window
   locations and newly sampled blocks need not specify an inverse.
4. A private history can support a zero-knowledge proof, under suitable proof
   assumptions. Neither witness indistinguishability nor zero knowledge hides
   a source label explicitly present in the public statement, or removes a
   source signal already visible in the circuit.
5. Universal polynomial-length, polynomially verifiable equivalence paths
   place equivalence in NP. For a class with coNP-hard equivalence this implies
   NP=coNP. Compact reversible gates require an actual reduction with correct
   work-register semantics; explicit transpositions do not have this barrier.
6. If t updates each change at most b fixed positions, at most 2bt initial
   adjacent edges are touched. This explains short-time scars but only becomes
   a distinguisher with a suitable source/null comparison; it does not refute
   every polynomial schedule.
7. An invariant distinguishes only sources with different invariant values.
   Hurwitz component invariants need not survive richer same-product updates.
   Common length/sign alone does not distinguish an equivalent pair.
8. Global relabeling preserves equality patterns, multiplicities and support
   graph isomorphism type. It cannot alone erase those signals.
9. Arbitrary substitution faults require a correctness analysis. A correction
   segment can itself leak. Exact, input-distribution, and noisy-evaluation
   correctness must not be conflated.

Suggested target: chosen equivalent sources of the same public size, a fully
specified polynomial-time randomizer, a complete public-view decision game,
and a separate account of who knows a local certificate. Random-source
security and chosen-source security remain different targets.
