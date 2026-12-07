# Additional sampling regimes: source-scoped integration

Deliverable: `proposed/additional_sampling_regimes.tex`.
Verdict: **keep as an explicitly imported overview**, not as newly proved
results or a claim that the manuscript reproduces all source proofs.

Read exactly the four requested core source statements. Also inspected the
precise acceptance and scope lines in their four existing adjudications.
`additional-source-checks.json` records that all eight current files match the
project catalogue's pinned SHA-256 values. This binds the reviewed statements
to the existing documentary map; it is not a new proof certification.

## Claims retained

| Record | Target | Schedule and resources | Error and qualifications |
|---|---|---|---|
| S-SHORT | Uniform arbitrary feasible endpoint fiber | Expected exp(O(sqrt(min(m,N)))) poly(N,m) bit time; polynomial for m <= a(log N)^2 at each fixed a | TV 0; bounded-time variant adds O(log(1/epsilon)+log(m+1)+1) overhead and TV <= epsilon, with exact endpoint |
| S-DENSE | Uniform arbitrary feasible endpoint fiber | N>=5, q=floor(m/[2N(N-1)]) >=4ceil(log2 N); expected polynomial bit time/space, O(N^4m^3) arithmetic operations on polynomial-bit operands | TV <=min(1,3N^2exp(-q/144)); N=2..4 exact; error improves by increasing allowed length, not runtime at fixed length |
| S-SPARSE | Global uniform identity fiber, approximated by a uniform allowed-component subset | Even m<=N^(2/3)ln N/4; expected O((N+m+2)^20) bit time and O((N+m+2)^10) storage | eta=exp(-ln^2 N/(48lnln N)) for N>=2^2048, else bound1; endpoint and length exact; fixed original cutoff |
| S-GENUS-FPT | Connected identity fiber on all N labels; auxiliary connected arbitrary-endpoint fiber | Identity length 2N-2+2g; endpoint length N+c(sigma)-2+2g; expected A C^(g+1)(N+g+2)^15 bit time | TV0; polynomial for each fixed logarithmic-genus range; exponential genus cost prevents an automatic global all-length conclusion |

Every source uses explicit labels, rightmost-first multiplication, and ideal
independent fair bits. Polynomial degree means permutation degree, not wire
count. Feasibility/boundary exceptions are stated in the proposed section.

## Source dependencies and review scope

- **Short:** positive cycle split/join recurrence, defect-type state bound,
  labeled transitions, rational integer sampling. Source supplies a
  self-contained proof. Existing internal audit accepts its exact scope.
- **Dense:** stable-sort factorization, Feray star counts, CLR spectral input
  with parity normalization, retained floor calculation, and endpoint-conditioned
  branch tail. Existing internal audit accepts Theorem D and its epsilon
  corollary relative to these specified imports.
- **Sparse:** DYZ-derived factorial genus bound, exact marked-component counts,
  incidence comparison, finite genus sum, and unchanged exact H0/H1 decoders.
  The exact-version referee accepts the displayed smaller extension, not the
  separate m^4<=N^3 benchmark. H1 avoids the extra genus-zero/one decoder needed
  by H0. Both retain K from the original input.
- **Connected genus:** published ELSV/GJV enumeration inputs with source-checked
  fixed-permutation normalization, effective coefficient recovery, joint
  allocation, and literal decoding. The original theorem file deliberately
  retains its provisional banner. The exact reconciliation accepts T0.v1 and
  AUX-ENDPOINT-MARKER.v1 for internal mathematical use. External/operator
  review and the separate structural allocation conjecture are not promoted.

The theoretical reports contain experimental checks, but no experiment values
are copied into this added main-text overview. No experiment was rerun.

## Required frontier repair

Replace the broad next_steps claim that extension beyond 2N^3 is open with:

> The sharper length-dependent theorem covers further dense schedules.
> Polynomial sampling at all lengths, and arbitrary accuracy at a fixed
> uncovered length, remain unresolved.

The connected primitive has C^g cost; a polynomial expected-cost global
assembly is not established by that theorem. The unreviewed newer exact sparse
candidate is not imported.

## Syntax validation and ownership

The added section compiled alone with pdflatex without TeX errors or overfull
boxes. Cross-references to the main paper are intentionally unresolved in the
standalone harness. Generated build files were removed after the check.
Only this role directory was edited: the proposed section, this report,
additional-source-checks.json, check-additional.tex, and final-common-review.md.
Coordinator manuscript edits visible in git status were not changed here.
