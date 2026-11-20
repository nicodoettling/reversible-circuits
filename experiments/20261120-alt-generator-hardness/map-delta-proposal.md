# Map delta proposal

Proposed changes to `notes/project-map/catalogue.json` for a later
integration under `notes/project-map/UPDATE_PROTOCOL.md`.  Nothing here is
integrated.  The run stopped after unit U1, so only U1 results are proposed.
Sources are pinned by SHA-256 in `claim-ledger.md`.

## New records

1. **S-DOUBLED (global sampler, transposition model).**  For even `m >= 2`
   and `N >= 4m^2`: `TV(U(N,m), D(N,m)) <= 2m(m-2)/(3(N-m+1)) < (2/3)m^2/N`,
   with the constant `2/3` optimal and `lim N*TV = 2m(m-2)/3`, where `D` is
   uniform on words of `m/2` disjoint transpositions each used twice.  `D` has
   an exact sampler with expected cost about `lambda * m` fair bits, and a
   truncated worst-case polynomial variant.  Evidence: `roles/u1-author-a/proof-a.md`;
   adjudication: `roles/u1-blind-referee/review-a.md`.  Proposed status:
   accepted (internal cross-family review: Fable author, Opus reviewer).
   Relation to existing records: valid at every `N` with an explicit
   constant, unlike S-SPARSE (vacuous below about `N = 2^160`); not exact,
   unlike S-SHORT; does not follow from the statements of S-SPARSE or
   S-SPARSE-OLD.
2. **AUX-LOCALITY (all libraries).**  Identity words up to length `2r+1`
   are determined by the undirected ball of radius `r`, optimally; laws up to
   length `m` are determined by the relations of length at most `m`;
   comparison with a model group via kernel length (B6).  Evidence:
   `roles/u1-author-bc/proof-b.md`; adjudication: `roles/u1-reviewer-bc/review-bc.md`
   (partial review that covers every numbered statement).  Proposed status:
   accepted, with the two errata recorded in the ledger.
3. **ALT-FINDER (alternative generators, contract F).**  Sampler implies
   finder of identity words outside a declared trivial set; under a fixed
   public library the matching hardness assumption must be uniform, and with
   an efficiently decidable trivial set it rules out good samplers.  Evidence:
   `roles/u1-author-bc/proof-c.md`; adjudication: `review-bc.md`.  Proposed
   status: accepted, with the errata recorded in the ledger.  Link it to
   ALT-CRYPTO and ALT-EXPANDER as a scope constraint.

## Changes to existing records

- **ALT-CRYPTO / ALT-EXPANDER.**  Add: at word length `poly(lambda)` only
  relations of length at most that length matter (AUX-LOCALITY), and a fixed
  public library cannot ground a sampler on short-relation hardness when the
  trivial set is efficiently decidable and its complement carries
  non-negligible mass (ALT-FINDER).
- **Targets.**  T-ALTERNATIVES now has a concrete next step: U2 of this run's
  brief (pin Kassabov's generating set and decide succinct point evaluation).

## Not proposed

The coordinator's three-way reading in `report.md`, rows marked conjectured,
empirical or unresolved, and any statement about Kassabov generators.
