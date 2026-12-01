# Blind referee H1 and REF-01, 2026-12-01 17:43 UTC

Before unblinding I froze all role input, the unconditional and dense targets, blind assessments and planned tests in 00-blind-freeze.md and 01-blind-long-freeze.md. I then finished the reserved job under coordinator authorization.

## REF-01 raw observations

At repository commit ce9ddd8843a50d89b562c7d3742af120f74247f4 with Python 3.14.4, no nonstandard dependencies and no random seed (deterministic), I issued

```sh
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 60 --memory-gib 0.25 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r3-reference/reference.py > experiments/20261201-triangular-cnot-bridges/r3-reference/.ref-01-results.1.tmp && mv experiments/20261201-triangular-cnot-bridges/r3-reference/.ref-01-results.1.tmp experiments/20261201-triangular-cnot-bridges/r3-reference/ref-01-results.json
```

Exit 0. The output is ref-01-results.json (18,545 bytes, SHA-256 b0222b5f58789f87f17f972b258fbd9abfb1ccb2f6ca2ddf3404deddff525dd7); reference.py SHA-256 db232964abd04f506edcf4ef544be4ec519db05320cc479099ca209b42a649e6. Cases A n=1..4 and B d=0..2, L=0..6. All A point actions agree with direct scattered-factor parity calculation. All B completions from all literal prefixes agree with a per-coordinate local group, shuffle-and-XOR count implemented before unblinding. The B d=2,L=6 fiber has size 400, from 4096 words, with 1081 positive prefixes. The two local XYXY central bits on distinct coordinates cancel in the full group. Rightmost-first order gives (1,2) and (2,1) different chosen point images in both families. Code and raw data record the specific inputs. No stochastic claim, external dependency, or inference to untested cases enters these measurements.

## Star S1 audit after release from blindness

Reviewed author proof star-v1.md at 3dc9e7308eb7d133965ae8cfab5102c006b7ccee926ee359cfb8256db4a2c2b5 and code star_v1.py at 296b514f59535bf2f54187e38e5160529807a93f4ad0f93cfb5e9dad06ded78d. Independent corroboration is the shuffle count and literal truth-table calculation above.

* A1 is proved. In particular the bilinear term b·a' belongs to prefix after right multiplication; XY gives no center, YX gives center. Distinguish triples by evaluation at the origin and at each control basis vector. The central flip is realizable when d>0.
* A2 is proved. The point stabilizer of each occupied coordinate-type class acts transitively on its coordinate indices. The class multiplicity multiplies a *representative's* continuation count, and the identity orbit is a singleton. Multiplicities survive coincident successor histogram states. d=0's second central label is unreachable, which the DP safely handles. Odd lengths, every feasible length two and zero are classified correctly.
* A3, A4 are proved on the fair-bit interface. Lexicographic gate intervals concatenate to the full completion interval at every reachable labeled prefix; rank falls in exactly one positive interval. Fresh equal-width rank blocks have the same probabilities even after every prior rejection. Exhaustion in the capped sampler has probability r^k, and on this event the doubled-X fallback is feasible. A finite worst-case fair-bit bound for an *exact* sampler on general non-dyadic, nontrivial fibers would fail (e.g. d=3,L=2 has size six); the two promised resource modes have the correct scope.
* A5 has polynomial bit costs. The dense allocation has O(d^3) cells, each valid orbit has eight or fewer transitions, ranks and counts use O(1+L log(2d+1)) bits, all indices fit logarithmically in table size. The literal state uses O(d) coordinate labels. The correspondence between first-one bit position and exactly ceil(log2(1/epsilon)) assumes canonical fractional digits for dyadic epsilon. With noncanonical .0111...=.1000... the code uses one extra bit of precision. The bound and polynomiality still hold under either promise.
* Code review checks right-appending center update, both XOR class toggles, initial orbit slot 0, skip-zero intervals, generation of every weighted edge, feasible fallback and empty alphabet. Empirical validation of actual author source is a separate job; this blind run tested a different algorithm.

Verdict: promote the all-length star mathematical statement under its stated expected/strict distinction and canonical dyadic encoding convention. The reviewer is a separate same-model agent; agreement is repeated internal review. The one encoding observation concerns the equality of parameter values, without a change to the law or main theorem.

## First triangular row checks

R2 halfway at 5f322d9f593104d8770680c592a5835aa8610d8003c4c986bb1e9e6b8a706566 and extension_v1.py at 814961a7fc8614649fa4303c33d95b199c7b0bc40f4525c89931c50148d48a3e. Under ordinary multiplication, each inserted terminal gate adds the current base's final column into the global final column. Given a parity vector z of gap insertions, the remaining pairs of terminal gates are distributed arbitrarily across h+1 gaps, producing binomial(h+(k-|z|)/2,h). For the two proposed bases the gap column multiplicities are 4,1 and 2,3. There are five same-gap choices for k=2, with six or four additional unordered equal-vector pairs, respectively. Their extension counts 11 and 9 verify an explicit discrepancy for uniform base sampling at fixed base length. Equal span does not determine the code weight enumerator. The implementation's toggle recurrence adds one gate or advances the gap; the final-column index update is correct for appending the adjacent matrix on the right. The all-length growing-parameter polynomial algorithm remains unresolved on this approach.

## Dense candidate hand regression

In n=4 with literal word template (12)3(12)(23)2, the three parentheses have independent orientations. Use bit alpha=1 or beta=1 for the corresponding 12 orientation and gamma=1 for 23. First superdiagonal always vanishes. The 23-subsequence constraint forces gamma=1; the 12 constraint then reads alpha+beta+1=0. The 123 constraint is beta+1=0. The unique solution alpha=0,beta=1,gamma=1 gives 21312232, which evaluates to identity by canceling repeated symbols and commuting 1 with 3. The row-1 contribution vectors span their two-dimensional tail, and the row-2 contribution spans its one-dimensional tail. This regression tests row ordering, cross-layer interaction and exact conditional multiplicity. For the deficient n=4,L=2 template with fixed word 11, parity vanishes and no switch exists, so conditioning on identity can increase bad-template mass. The expensive factor in a general good-template argument must be paid.

The dense theorem still awaits the canonical proof and complete adversarial audit. No further mathematical code was launched.
