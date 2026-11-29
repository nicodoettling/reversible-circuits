# Computational analogues of Hurwitz and heat-bath moves: loop brief

Date: 2026-11-13, Europe/Berlin. Base commit: `3299ecd`.

Status: **design only; nothing has been run.** This file is the durable brief
for a self-paced `/loop` run. Every mathematical statement in the "Seeds"
section is `conjectured` and written from memory unless it says otherwise; the
run must verify or refute it before use. No hardness assumption is endorsed.

## Objective

Find a sampler for identity circuits whose output is *computationally*
indistinguishable from the uniform identity-word law, whose security rests on
an explicit decoding-type assumption generalizing sympLPN/LSN
(`Literature/2603.19110v1.pdf`, Definitions 3.4 and 3.6), and whose running
time is sublinear in the permutation degree `N`; ultimately polylogarithmic in
`N`. The intended route is through computational analogues of the two
statistical moves this project already uses:

- Hurwitz move `(a,b) -> (b, b^-1 a b)`: a public product-preserving bijection;
- heat-bath move: replace a block by a uniform block with the same product.

The user's working hypothesis, to be tested and not assumed: transposition
gates are too local for sublinear time, so the gate library must change.

## Target, conventions, cost model

- Library `S` of gate symbols with declared permutations of `[N]`,
  `G=<S>`, products act rightmost first,
  `Omega_S(m;g) = {(s_1..s_m) in S^m : s_1...s_m = g}`, `U_S(m;g)` uniform on it
  (same language as `notes/research-questions-2026-11-06.md`).
- Target label **computational-global**: output `≈_c U_S(m;id)` against
  probabilistic polynomial-time distinguishers in a named security parameter
  `lambda`, with the relation between `lambda`, `log N` and `m` stated. A
  statistical result is labelled **statistical-global** and kept separate.
- Cost is bit operations as a function of `(log N, m)`. Milestones:
  `M-sub` = `N^(1-delta) poly(m)` for a fixed `delta>0`;
  `M-polylog` = `poly(log N, m)`.
- **Nontriviality criterion (proposed here, to be confirmed or replaced in
  WP1).** A regime counts only if `m` is at least the pointwise mixing time of
  the unconditioned `S`-walk on its reachable coset, so that the identity
  constraint is global and prefixes look like generic group elements. For
  transpositions that time is of order `N log N`, which already forces
  `Omega(N)` work; short sparse words that touch few points are trivially
  sublinear and are recorded as controls, not as milestones.
- Every claim carries one of `proved | conditional | empirical | conjectured |
  refuted | unresolved`, and every complexity claim names `(N,m)` versus
  `(n=log2 N, m)`.

## Definitions to fix first (WP1)

Write these as precise games with boundary cases before any construction.

- **D1 computational heat-bath.** An efficient `R(B) -> B'` in `S^r` with
  `eval(B')=eval(B)` always. Separate the notions: (a) pseudo-uniform refresh,
  `R(B) ≈_c U_S(r; eval(B))`, and state whether the distinguisher sees `B`,
  only `eval(B)`, or the surrounding word; (b) factorization form, where `R`
  depends on `B` only through `g=eval(B)`. Mandatory control: a deterministic
  canonical factorization forgets `B` perfectly and is far from uniform, so
  forgetting is not the property wanted.
- **D2 computational Hurwitz.** Candidates: (a) pseudo-conjugation when `S`
  is not conjugation-closed (the conjugate is recompiled into `S`; if length
  changes, the target changes and must be redeclared); (b) orbit
  pseudo-uniformity, where polynomially many random Hurwitz moves are assumed
  to give a word computationally indistinguishable from uniform on its orbit.
  For (b), any provable bottleneck statistic is an attack; list the public
  orbit invariants that leak regardless.
- **D3 assumption template: decoding in reflection length.** Group `G`,
  generating class `T`, `ell_T(g)` the `T`-word length. Public `A_(i,b)`,
  secret `x`, noise `E` with small `ell_T(E)`; distinguish
  `(A, A_(1,x_1)...A_(k,x_k) E)` from `(A,U)`. This is the AGENTS.md baseline
  with the noise metric made explicit.
- **D4 composition lemmas.**
  - *C-dense:* if the base walk is pointwise near-uniform at length `r`, then
    (iid prefix of `m-r` gates, uniform length-`r` completion to identity) is
    statistically close to `U_S(m;id)`. A pseudo-uniform factorization sampler
    for near-uniform group elements at length `r` would then give a
    computational-global sampler with no mixing theorem for any local chain.
    State periodicity, the exact pointwise bound needed, and what the
    distinguisher sees.
  - *C-local:* `T` steps of D1 at constant block size plus a mixing bound for
    the ideal chain. This inherits the open mixing question; record exactly
    which premise is missing and the `T * epsilon` hybrid loss.

## Seeds (all `conjectured`; each has a first test)

A ladder from the abelian case to the real target. A definition that is
vacuous or false at L0 is fixed before moving up.

- **L0 abelian anchor, `G=(F_2)^n` acting on `N=2^n` points by translation.**
  With the full library `{e_i}`, uniform identity words are hypercube bridges
  and are exactly samplable in `poly(n,m)` by lumping on Hamming weight: a
  statistical `M-polylog` control. With a restricted public library (columns
  of `A`), identity words are low-weight dual codewords; planted relations are
  planted-XOR/sparse-parity structure. *Test:* do D1-D4 specialize here to
  known primitives and assumptions (LPN, planted XOR, trapdoor preimage
  sampling)?
- **L1 Pauli/Heisenberg group.** sympLPN lives here. *Test:* express
  `sympLPN(k,n,p)` as an instance of D3; check the reading "isotropic `A` =
  pairwise commuting generators = planted commutator identities" and whether
  the paper's own steps (sparse symplectic rotation `C`, noise
  symmetrization, interpolation; overview pp. 10-11 and Section 5) act on
  instances the way D1/D2 moves act on words.
- **L2 linear reversible gates.** Transvections `x -> x + (c.x)u`, `c.u=0`,
  in `GL_n(F_2)` (parity-controlled multi-target NOT; CNOT is a special case),
  and symplectic transvections in `Sp_2n(F_2)`. Descriptions are `O(n)` bits,
  the class is conjugation-closed so Hurwitz moves are valid and linear
  (`T_v -> T_(gv)`), products cost `poly(n)`, and the rank of `g-1` plays the
  role of Cayley distance. *Tests:* exact small cases cross-checked against
  the existing harness through `Sp_4(2) ≅ S_6` and `GL_4(2) ≅ A_8`; Hurwitz
  orbit invariants (span of the vectors and what else?); base-walk mixing;
  whether bridge counts depend on the current element only through a statistic
  with `poly(n)` values, given that the number of conjugacy classes is about
  `2^n = N`. Note the attack surface: everything about a *product* is linear
  algebra, so any secret must live in the factorization.
- **L3 wire-local nonlinear gates** (3-bit gates, Toffoli variants). Not
  conjugation-closed; this is where Q2/Q3 of the research-questions note
  apply. Attempt only after L2 yields a surviving candidate or a clear reason
  it cannot.
- **S1 bounded rank over a large field.** `SL_2(F_q)` acting on `F_q^2 \ 0`,
  `N=q^2-1`, about `q` conjugacy classes. *Test:* is the class-chain bridge
  sampler an exact statistical sampler in roughly `sqrt(N)` time at
  nontrivial length? If so it is the first `M-sub` control. Relevant
  computational side: Cayley-hash/factorization assumptions for restricted
  generator sets, including their known breaks.
- **S2 hidden product structure.** `(S_3)^k` in product action on `3^k`
  points (reusing provisional ALT-PRODUCT-S3) and `S_a x S_b` on `[a]x[b]`
  are statistically easy but transparent. *Test:* can the structure be hidden
  by a succinct secret conjugation, and what code-equivalence-type assumption
  would that be?

Literature leads, from memory, each a dependency until source, theorem number
and conventions are checked: Hildebrand (random transvections in `SL_n(F_q)`),
Brown-Humphries and Janssen (orbits under symplectic transvections over
`F_2`), Lewis-Reiner-Stanton and Huang-Lewis-Reiner (reflection
factorizations and absolute order in `GL_n(F_q)`), MinRank/rank-metric
decoding, Petit-Quisquater and Tillich-Zemor (Cayley hashes), Chen (Markoff
triples and Hurwitz-type connectivity in `SL_2(F_p)`), Gentry-Peikert-
Vaikuntanathan (trapdoor preimage sampling).

## Work packages

Ordered; a later package may start early only when the earlier one is blocked.

1. **WP1 Formulation.** D1-D4 as games; prove or refute C-dense; confirm or
   replace the nontriviality criterion; instantiate everything at L0.
2. **WP2 Source audit.** Exact statements of Definitions 3.4/3.6, the
   reduction chain and the scrambling steps of the paper, translated into D3.
   Write `source-audit.md`. PDFs: `mutool draw -F txt` works on this host;
   `pdftotext` is not installed.
3. **WP3 Model table.** For L0-L3, S1, S2 and the transposition baseline:
   description size, conjugation closure, product cost, base-walk mixing,
   visible invariants, class count, and which milestone is conceivable.
4. **WP4 Statistical controls.** What is already free without any assumption
   (L0 full library, S1, S2, short transposition words), with exact
   small-case checks. These bound what an assumption needs to buy.
5. **WP5 Candidates.** One named construction at a time: library, sampler,
   assumption, claimed reduction, parameters. Smallest exact implementation
   first.
6. **WP6 Attacks.** Each candidate faces, before any `keep`: sign, cycle
   type, fixed points, support, low-dimensional characters, repeated gates and
   short relations, meet-in-the-middle, syntax leakage (AGENTS.md hardness
   standard), plus for matrix groups rank of `g-1`, fixed space, spans of gate
   vectors, and Hurwitz-orbit invariants.
7. **WP7 Synthesis.** `report.md` with the claim ledger, the candidate table
   and one verdict per candidate.

## Iteration protocol

Each `/loop` firing does exactly one bounded unit:

1. Read `STATE.md` here (first firing: read AGENTS.md's listed sources as far
   as relevant, then create `STATE.md`, `claim-ledger.md` and an empty
   `results.jsonl` from this brief).
2. Take the first open item in `STATE.md`. State its success check before
   working.
3. Do it. Proof notes go in `proofs/`, scripts in `scripts/`, raw output in
   `results.jsonl` with command, seed, parameters, Python version and commit.
4. Update `claim-ledger.md`
   (`claim | status | assumptions | evidence/artifact | independent check | action`)
   and `STATE.md` (done, next items in order, open decisions for the user,
   iteration count). Keep negative and minority findings.
5. Before a proof or candidate is marked `keep` or `promote`, give its
   artifacts, without the conclusion, to one fresh-context reviewer agent and
   record the review. Same-model review is correlated; say so.
6. Schedule the next firing with the minimum delay; nothing external is
   being waited on.

## Guardrails

- Work only inside `experiments/20261113-computational-moves/`. Do not edit
  `HANDOFF.md`, `AGENTS.md`, `GOAL_SPEC.md`, the manuscript, the project skill
  or the project map. Do not commit, push, install packages, or resume any
  campaign under `.campaigns/`.
- Python standard library for exact small cases; Magma only for group spot
  checks; SAT only for a named finite encoding.
- Web access only to verify a named literature lead attached to a ledger
  claim; no survey. Put no project or user identifiers in outside requests.
- An assumption that merely restates "the sampler's output is pseudorandom"
  is recorded as circular and does not count as grounding. An assumption
  needs an independent statement, a falsification attempt and the L0 sanity
  check.
- Finite checks can refute; they do not prove asymptotic security or mixing.

## Expected failure modes

Drift into literature review; a non-uniform target passed off as
`U_S(m;id)`; confusing `N` with `n=log2 N`; relying on the open local-chain
mixing bound; a "secure" candidate that was never attacked; linear-algebra
attacks in L2 making every natural candidate transparent (a useful negative
result if scoped precisely).

## Stop conditions

Stop the loop and write `report.md` when any holds:

- a candidate reaches `keep` with explicit assumption, conditional reduction,
  attack record and review, at `M-sub` or better;
- WP1-WP4 are complete and every WP5 candidate so far is rejected with a
  scoped reason and no new candidate is named;
- the next item needs a decision that is the user's (for example choosing
  between gate families once the model table exists);
- two consecutive iterations change no ledger status;
- 12 iterations have run (default cap; the user may change this line).

The final iteration also writes `map-delta-proposal.md` describing what a
later integration under `notes/project-map/UPDATE_PROTOCOL.md` should record.
It does not perform that integration.
