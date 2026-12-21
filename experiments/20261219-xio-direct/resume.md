# Direct comparison B, resumed after Q133

**Paused 21 December 2026 at the user's request.** The last coordinator
checkpoint is [Q240](#next-questions-at-q240). The general comparison
remains open. See [the final worker drafts](#worker-drafts-at-pause)
before resuming; these are not additional coordinator verdicts.

20 December 2026. Base 146675c, experiment checkpoint 14fc7f8.
[Original contract and plan](plan.md), [prior report](report.md).
The prior freeze-v2 manifest was checked again in the directory in
the plan: `sha256sum -c freeze-v2.sha256`, 15 entries OK. This
identifies prior versions only. The excluded premise is not used.

**General result: unresolved.** Seek an exact same-wire compiler for
arbitrary positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost first), with any fixed polynomial source bound. N=2^n,
bounded poly(N) generation, common length Theta(N^(1-epsilon)),
negligible-in-N complete-word comparison for nonuniform poly(N)
tests given both equivalent spellings (including unequal lengths)
and poly(N) fresh calls. This is not a uniform endpoint sampler.

## Plan and ledger

Try to avoid requiring short formulas for the public questions by
working directly with equivalent descriptions and actual permutation
words. In parallel check whether a representation can be found for
the public questions, and whether an independent constructive
comparison can dispense with the excluded publishing premise.
Count all substitutions into words, not only compact descriptions
of circuits. A correct probe is not a hiding mechanism.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q134 simultaneous probe correction | unconditional implementation, internal scope | supplied word, Q108 raw trials, finite group selection | [proof](component-probes.md) | [finite identities](component-probes-results.json); [role audit](discovery-resume/q134-audit.md) found no blocking gap | use for nested calls, not as a proof of comparison
Q135 one random flat vote | conditional transfer, internal scope | algorithmic task in Section 1; Q32 and Q134, Q130 for formulas | [proof](flat-vote.md) | [incidence checks](flat-vote-results.json); [role audit](discovery-resume/q135-audit.md) found no blocking error | construct the weak predictor on all short sources
Q135 unmasked variant | conditional transfer, author scope | receiving one short reader with frequent repeated row errors | [two directions with different rates](discovery-resume/q135-unmasked.md) | [checks](discovery-resume/q135-results.json) | score the entire row together, not marginal advantages
Q135 visible signals | restricted construction, author scope | bounded total predecessor count and visible intermediate signals | [reader](discovery-resume/q135-reader.md) | [checks](discovery-resume/reader-results.json) | visibility not supplied by an arbitrary source
Local coefficient covers | restricted structural lemma, author scope | Q121 recorded question and local rank budget | [role 1](discovery-resume/report.md) | [finite checks](discovery-resume/results.json) | global translation rank alone fails as a route there, local coverage open
Two missing vertices | conditional transfer, author scope | required leaf algorithms, independent generator and separate handoff | [role 2](constructive-resume/report.md), [four streams](constructive-resume/four-stream.md) | full reconciliation pending | do not infer comparison at a leaf
Plaintext label publisher | candidate, joint comparison unresolved | PP Sections 1-4 | [actual algorithms](constructive-resume/plaintext-publisher.md) | algebra used in Q136; further review needed | comparison for modified columns does not give the actual comparison
Q136 pivot-address publisher | author construction and conditional security reduction | PP Sections 1-4 with the new source arrays; still need joint proof with selected errors | [new issuer](pivot-columns.md) | [coordinate and reader checks](pivot-columns-results.json) | exact lifts from at most s selected errors, no proof those errors can be attached
Q136 Section 5 | author equivalence and tag-free issuer | fixed matched laws, common answers in the proof | [section](pivot-columns.md#5-how-much-does-that-save-a-tag-free-alternative) | finite section check | pivot errors recover all errors in this view; representation saving only
Aggregate roots and randomized columns | two conditional transfers, role 2 | PP ordinary comparisons, additional joint proof still needed | [role calculation](constructive-resume/error-attachment.md) | coordinator checked the reindexing and the two error terms | (6) changes the payload in a programmed law, not the first tag switch (7)
Public transport | unconditional discovery, restricted use | cheap path between public restriction tables | [role 1](discovery-resume/public-transport.md) | [finite identities](discovery-resume/transport-results.json) rerun | no cheap public path guaranteed
Four alternating layers | author proof, fixed shared alphabet | bounded number of register types | [recognition](discovery-resume/alternating.md) | coordinator review pending | longer paths open
Q137 union of local maps | unconditional synthesis on passing endpoints | Q24 assembly; need actual low-price cover | [proof](rectangle-union.md) | [role audit](discovery-resume/q137-audit.md) of original synthesis found no blocking error; [checks](rectangle-union-results.json) | also allows polynomially many maximal rectangles; Section 7 added after review
Q138 fixed charts | refuted sufficient coverage, author argument | any fixed family with log cardinality <=n^c, source polynomial may depend on c | [proof](rectangle-charts.md) | [finite cases](rectangle-charts-results.json) | investigate products of cheap edges or richer charts instead
Weighted support | restricted author proof, role 1 | stronger product budget on the two list totals, Q52 and Q137 machinery | [working note](discovery-resume/weighted-support.md) | [finite checks](discovery-resume/weighted-results.json) rerun | bypasses maximal rectangles at this budget; does not yet cover the sum budget
Factored ports | restricted author proofs, role 2 | compatible port equations and controlled middle cost | [three variants](constructive-resume/factored-ports.md) | review pending | not an unrestricted method of finding intermediate actions
Q139 partial one-bit exchange | unconditional base, internal scope | arbitrary partial injection, even bank sizes | [proof](sampled-cut.md) | [audit](discovery-resume/q139-audit.md), [checks](sampled-cut-results.json) | use only on the indicated partial tasks
Q139 recursive comparison | conditional transfer, internal scope | overlap on the sampled middle equivalences on all needed partial tasks | [proof](sampled-cut.md#4-a-sufficient-operation-and-the-precise-unproved-step) | same audit | find the update; fresh samples do not automatically work
Unordered samples | conditional transfer, role 1 | smaller path alphabet and weak prediction rounds | [note](discovery-resume/unordered-samples.md), [alignment](discovery-resume/packed-alignment.md), [thin rows](discovery-resume/thin-rows.md) | coordinator checked the basic set argument and Q110 price; [finite tests](discovery-resume/time-results.json) | middle set operation still open
Q140 sparse path | unconditional path and printing at internal scope | n>=4, given both spellings, transfers measured on block permutations | [proof](return-path.md) | [audit](constructive-resume/return-path-audit.md) of original Sections 1-5, [checks](return-path-results.json) | not a move on individual gate letters or a comparison algorithm
Q140 simultaneous rate | conditional transfer | inverse polynomial comparison including j and short output at all scheduled sizes; Q38 | [Section 6](return-path.md#6-a-weaker-quantitative-task-with-one-common-insertion-address) | [extended review](constructive-resume/return-path-audit.md), finite insertion checks | no such efficient update yet
Q141 partial gate laws | conditional transfer, internal scope | public signed bit margin, both orientations; Q32 and Q134 | [proof](prefix-laws.md) | [review](discovery-resume/q141-audit.md), [checks](prefix-laws-results.json) | linear feasibility alone does not give the score
Q142 frequency routing | conditional transfer, internal scope | forward signed whole-image signal, Q134 and Q24 | [proof](frequency-transport.md) | [review](discovery-resume/q142-audit.md), [checks](frequency-transport-results.json), threshold regression fixed | obtain the graph from P; do not print the supplied spelling
Second moment compression | role 1 author construction | public path graph, bounded signed mass after fitting | [dictionary](discovery-resume/moment-dictionary.md) | reviewed the feature elimination and scope | choose graph using P before pruning; see Q143
Q143 simultaneous records | construction and limit, internal scope | fixed k, polynomially many independent blocks, single-time marginal constraints | [proof](tuple-laws.md) | [audit](discovery-resume/q143-audit.md), [finite rational checks](tuple-laws-results.json) | higher fixed tuple order alone cannot force a good choice of solution
Joint tag | role 2 candidate, unrestricted compact proof unresolved | ordinary generator and decision LWE as stated, separate outer dependencies | [proof](constructive-resume/joint-tag.md), [new attempt](constructive-resume/tracks-checkpoint.md) | coordinator read the changed interface, independent audit pending | full version too large, compact version still needs the inner step
Q144 local winners | constructive transfer at internal scope | (144.1) relative separation at both endpoints, Q142 and Q134 | [proof](local-winners.md) | [guard tests](local-winners-results.json); [review](constructive-resume/local-winners-audit.md) | no global cutoff or reverse experiment; still need public paths
Q145 one-sided bundle hits | constructive transfer at internal scope | (145.2) average list success plus whole-response comparison; Q135, Q134 and Q141 | [proof](bundle-hits.md) | [checks](bundle-hits-results.json); [review](discovery-resume/q145-audit.md) | no bounds on wrong labels for this different target; actual list generation at required rate open
Higher moments | role 1 algorithm and limitations | fixed moment order or specified linear features | [extension](discovery-resume/moment-extensions.md) | [checks](discovery-resume/moment-results.json) rerun | cannot infer success by fitting a tuple-uniform pilot
Adaptive search | role 1 author alternative | public price, word bound, polynomial cap on separated inequalities | [search](discovery-resume/adaptive-price.md), [partial match](discovery-resume/adaptive-overlay.md) | [finite checks](discovery-resume/adaptive-results.json) rerun; finite suffix test is not the weak feasibility algorithm | no bound on cuts at diffuse prices
Two encrypted tracks | role 2 partial proof | stated ordinary black-box premises and outer dependencies | [proof](constructive-resume/tracks.md), [rounded stream checkpoint](constructive-resume/stream-checkpoint.md) | coordinator checked the two-key identity and outstanding cost, independent audit pending | comparison of the long publication does not give a short one
One rounded stream | role 2 conditional transfer | ordinary premises as stated, separate program comparison still needed | [derivation](constructive-resume/streams.md) | coordinator read the changed offset and scope, full audit pending | table of signs is not a short compared circuit
Q145 deterministic baseline | role 1 author proof | arbitrary labels, not using the short spelling | [codebook](discovery-resume/bundle-codebook.md), [alternate path search](discovery-resume/bundle-paths.md) | [checks](discovery-resume/bundle-source-results.json) rerun | growing logarithmic advantage does not reach the fixed exponent; fitting the path sketches remains open
Q146 rare good rows | conditional transfer at internal scope | enumerated bank satisfies (146.1), Q117 and Q135 geometry, Q32 | [proof](rare-rows.md) | [checks](rare-rows-results.json); [role audit](discovery-resume/q146-audit.md) | finite deterministic route; no general bank at this density
Q146 baseline and count | role 1 author proof | worst case over arbitrary raw rows in a frame | [algorithm](discovery-resume/rare-bank.md), [count](discovery-resume/rare-scale.md) | [checks](discovery-resume/rare-bank-results.json) rerun | shows need for a cross-row property of the promised class
Q147 list of polynomial rules | author search and conditional compiler | (147.1), packed labels, measured marked fraction and Q146 Sections 3-4 | [proof](row-curves.md) | [exhaustive sample comparison](row-curves-results.json), proof review pending | exhaustive inside family only, no guarantee every short program gives enough fits
Description projection | role 1 author search | compact correlated tests or measured success | [proof](discovery-resume/description-projection.md) | [checks](discovery-resume/description-results.json) rerun, Sections 2-4 used in Q148 | original spelling supplies a floor; no universal control on tails
Q148 pointwise envelope | deterministic stopping alternative at internal scope | Q142, rank budget in Sections 1 and 5 | [proof](witness-envelope.md) | [audit](discovery-resume/q148-audit.md), [checks](witness-envelope-results.json) | preserves each true spelling; no general mass budget
Q149 random cuts | stopping alternative at internal scope | Q148 filter, (149.1) and Q142 | [proof](random-cuts.md) | [checks](random-cuts-results.json), [review](discovery-resume/q149-audit.md) | strong enough if probability of budget halt <=1/2, not proved
One projection | role 1 author stopping alternative | same factors, fresh angular perturbation | [sphere and normal versions](discovery-resume/sphere-survival.md) | [checks](discovery-resume/sphere-survival-results.json) rerun | about half the excess cost at a fixed cut, no universal budget
One-sided certificates | role 2 candidate, unrestricted utility unresolved | fair issuer on given answer tables; separate ordinary assumptions only in restricted analysis | [proof](constructive-resume/certificates.md) | coordinator checked the fair comparison, no complete audit | comparison before overflow is not enough; investigate asymmetric publication
Q150 branch capacity | conditional compiler at internal scope | Q148 filter, Q142 and the success estimate in Section 3 | [proof](branch-capacity.md) | [checks](branch-capacity-results.json); [review](discovery-resume/q150-audit.md) confirms exact exit and capacity accounting | genuine witnesses protected, no general control on false branches
Integrated prefix layer | role 1 author construction | Section 2 majorant or Section 3 scalar fits in both orientations | [proof](discovery-resume/branch-layer.md) | [checks](discovery-resume/branch-layer-results.json) rerun, independent proof review pending | some false branches usable; no general fit bound
Omission | role 2 candidate | stated ordinary local generator and decision LPN, separate higher-level inputs | [proof](constructive-resume/omission.md) | coordinator checked helper identity, early rank estimate and slot count; no full audit | utility at short price, comparison outside early interval unresolved
Q151 private anchors | proven utility and static bound, internal scope | omission bank, ordinary terms there | [proof](anchor-issuer.md) | [checks](anchor-issuer-results.json), [static review](discovery-resume/q151-static.md), [shared-rank improvement](constructive-resume/anchor-audit.md) | use one-sided version, no bound yet on total sensitive labels
Projected masks | role 2 partial proof | stated ordinary binary decision input for unchecked publication, genuine parity helper from outset | [proof](constructive-resume/projected-masks.md) | coordinator checked one-sided switch, rank optimizer and integrated charge, not the full transfer | comparison price and guaranteed utility price do not meet
Q152 adaptive fit | selection and utility at internal scope | one-sided bank, individual equation rewards, (152.5) | [proof](last-fit.md) | [finite chains](last-fit-results.json), [chain review](discovery-resume/q152-chain.md) confirms agreement, utility and ties | last successful price suffices; no universal bound on exceptional slots
Implicit pairs and latent signals | role 1 unconditional algorithms with conditional transfer | affordable atom spaces in both orientations | [implicit pairs](discovery-resume/implicit-pairs.md), [closure](discovery-resume/latent-pairs.md) | coordinator inspected projection and closure arguments, full routing audit pending | use table-only auxiliary signals without printing them
Parity clients | role 1 conditional transfer | actual clients of the Q32 sweep, affordable observable representations | [proof](discovery-resume/parity-clients.md) | independent proof review pending | cancellation can replace graph accuracy; cost of discovery remains open
Two profile repair | role 1 conditional construction | inexpensive invariant cells and low disagreement after projection | [proof](discovery-resume/orbit-repair.md) | [abstract counts](discovery-resume/implicit-results.json) reproduced | no coverage guarantee from short descriptions
Q153 publication center | internal overlap and constructive comparison | explicit proposals, one-sided ordinary input and (153.3) | [proof](publication-center.md) | [review](constructive-resume/center-audit.md), [counts](publication-center-results.json) | use whole printed outcomes, no universal overlap estimate
Free core and rank repair | role 2 candidate | protected coordinates, synthetic equations and small local residual ranks | [proof](constructive-resume/free-core.md) | coordinator inspected core and suffix charging, no full audit | general residual bound open
Q154 two encoded columns | author partial construction | ordinary field and group gaps at the exact sizes and a column routine | [proof](sparse-columns.md) | new comparison and physical conversion not established | handle the joint displacement or replace those fields
Grouped omissions | role 2 candidate | ordinary binary term, collision or activity estimates | [proof](constructive-resume/group-collisions.md) | coordinator checked the conditional entropy and deletion steps, not full transfer | inverse-polynomial collisions at fixed keys suffice; not yet proved
Q155 inactive coordinates | author bound at the group interface | certain core and restoration or certificate identity | [proof](inactive-groups.md) | [finite rules](inactive-groups-results.json), review pending | removes alphabet factor, still need small active fraction
Slope-free column | role 2 candidate | Q154 field terms, auxiliary mask and a specific modular group representation | [proof](constructive-resume/slope-mask.md) | coordinator checked (D1)-(D3), physical pricing not independently certified | missing simultaneous utility and mask translation
Scalar-free tags | role 1 conditional identity | ordinary DDH and common compact (S1) representation | [proof](discovery-resume/scalar-free-tags.md) | coordinator checked programmed translation, not full transfer | aggregate correction suffices only with obtainable representations on both sides
Difference dictionary | role 1 conditional construction | common subspace containing aggregate and joint choice of representative | [proof](discovery-resume/difference-only.md) | coordinator checked coset equality and partial specification, not graph approximation | utility does not follow from matching cosets
Activity filtering | role 2 conditional construction | certain core, unseen-slot bounds and sample filter | [proof](constructive-resume/activity-filter.md) | coordinator checked (H1) and direction of upper-set inclusion, full audit pending | removes activity obligation for accepted trials; need (H7) or other success proof
Q156 paired validation | author conditional comparison | independent decoys and orientation-free lists | [proof](paired-validation.md) | [small counts](local-replay-results.json), review pending | no general hit rate
Q157 local replay | author conditional comparison | block-local lists, (157.1) with original ordinary input | [proof](local-replay.md) | [counts](local-replay-results.json), review pending | preferred over paired validation; prove frequent local replay or change the issuer
Local pieces and pricing | role 1 conditional coverage | weighted signed pieces, public classifiers, terminal matching and lower envelopes | [construction](discovery-resume/local-load.md), [search](discovery-resume/endpoint-search.md) | coordinator checked conflict and cost sums and logic of (5)-(6), no full pricing audit | need to bound enrichment or supply useful responses
Q158 load bands | unconditional transfer on passing inputs | public weighted margins (158.1), Q134 Q141 Q142 Q144 and local pieces | [proof](load-bands.md) | [counts](load-bands-results.json), [review](discovery-resume/q158-audit.md) | no output-load limit, average input limit, general public discovery still missing
Two-scale product and absorption | role 2 conditional constructions | ordinary binary decision input at indicated dimensions, upper transfers, last publisher | [product](constructive-resume/bilinear-bottom.md), [absorption](constructive-resume/absorbed-bottom.md) | coordinator checked product expansion, two-color completion, XOR and conditional input counts; full signed transfer not recertified | prefer absorption second choice at bottom
Q159 balanced quotient | conditional reduction | homogeneous or absorbed product and whole-input comparison in Section 2 | [proof](balanced-quotient.md) | [counts](balanced-quotient-results.json), [review](constructive-resume/balanced-audit.md) | a single issuer on one of two iid lists suffices
Q160 fair tiles | positive distribution transformation and conditional reduction | ordinary independent binary decision input at the new bottom; Q159 and earlier dependencies | [proof](fair-tiles.md) | [counts](fair-tiles-results.json), [transfer review](constructive-resume/rank-transfer.md), [rank review and uniform sampler](discovery-resume/q160-audit.md) | preferred product law, no issuer yet
Coupled tile maps | role 1 restricted algorithms | specified contraction, alternating or quadratic kernel and affordable layout | [morphisms](discovery-resume/tile-morphisms.md), [alternating](discovery-resume/tile-alternating.md) | coordinator inspected stated scope, independent proof audit pending | no general representation of the Q160 dictionary
Q161 weak pooling | conditional reduction | weak average signed vote and full-program comparison at (161.3) | [proof](weak-pool.md) | [counts](weak-pool-results.json), [review](constructive-resume/weak-pool-audit.md) | position averaging and known-answer calibration, no pointwise accuracy premise
Q162 scatter | conditional reduction | expanded fair inputs with (162.1), or the direct constant-error child | [proof](scatter-cycle.md) | [counts](scatter-cycle-results.json), [review](constructive-resume/scatter-audit.md) | removes the growing comparison loss at constant signal; exact after parent verification
Q163 weighted pool | conditional reduction | scored literal programs meeting (163.1) at M1 with revised u>=T^(-1/20) | [proof](pool-energy.md) | [counts](pool-energy-results.json); [review and price improvement](discovery-resume/q163-audit.md) | supports abstention, calibrated confidence or energy, no adequate issuer yet
Q164 rank shift | author partial construction | Q160 group, new dimensions, ordinary inputs of tracks and (164.5) for the conditional step | [proof](rank-shift.md) | [arithmetic](rank-shift-results.json); [review](discovery-resume/q164-audit.md) incl. corrected orientation and conditioning | exact read and paid inactive changes, missing compact switch
Occasion bank | role 2 positive partial result | Q163 law, ordinary binary input | [proof](constructive-resume/occasion-bank.md) | coordinator checked (O4)-(O6); not independently certified | scores on too small a fraction; the alternative lacks full comparison
Pooled endpoint discovery | role 1 unconditional on passing tests | (P1) or (S1), public search only | [transport](discovery-resume/pooled-transport.md), [search](discovery-resume/pooled-search.md) | coordinator inspected the load and RMS price tests, full audit pending | no general guarantee of finding a response
Polarized pair | role 2 candidate | genuine two-track inputs, forward known-factor calculation and ordinary binary input | [construction](constructive-resume/polarized-publisher.md), [calibration](constructive-resume/polarized-calibration.md) | coordinator inspected (5), (10) and the separate utility claims | comparison and useful signal are on different algorithms
Majority and tree | role 1 restricted and cost results | tree row-span price or larger working alphabet in the physical variant | [tree](discovery-resume/tree-envelope.md), [literal](discovery-resume/literal-majority.md), [physical](discovery-resume/physical-majority.md) | [literal carry checks](scatter-cycle-results.json); no complete physical audit | Q161-Q163 use conservative five-label pricing; tree not yet at full width
Q165 one shared relation | partial construction | actual Q164 ordinary inputs with single-packet positions and one helper | [proof](one-relation.md) | [counts](one-relation-results.json); [review](discovery-resume/q165-audit.md), [second review](constructive-resume/live-factors.md) | reduces all possible designations to the same difference in the honest middle; compact change open
Q166 cross masks | reduction, internally reviewed arithmetic | two-scale independent arrays and explicit outstanding beta, not a premise | [construction](cross-masks.md) | [arithmetic](cross-masks-results.json); [review](constructive-resume/cross-forward.md) | eliminates public correction list; requires (166.2) or replacement
Q167 direct scalar | partial construction | ordinary decision input, existing array and outer transfer, unresolved beta_h | [construction](direct-cross.md) | [arithmetic](direct-cross-results.json); [physical review](discovery-resume/q167-physical.md) Sections 1-2 | no local generator or binary decision input in this version, needs negligible (167.2)
Live factors and one-column option | role 2 partial reductions | two live arrays or independently sampled small pads | [live](constructive-resume/live-factors.md), [forward](constructive-resume/cross-forward.md) | coordinator inspected one-column translation and full-price loss | no compact simultaneous change
Failure diagrams and powers | role 1 unconditional on passing tests | public descriptions, bounded ranks or successful price responses | [failures](discovery-resume/failure-diagram.md), [moving charts](discovery-resume/moving-diagrams.md), [powers](discovery-resume/signed-powers.md) | coordinator inspected scalar certificate and moment cutoff, full audit pending | no bound on all intermediate charts

## Checks

Python 3.14.4, standard library, deterministic, no random draws.
From the repository root at 146675c plus this experiment delta:

```sh
python3 -B experiments/20261219-xio-direct/check_component_probes.py
```

Of 64 two-row trials 32 change when both participants are selected
together. All 56 component majority checks pass, 48 with a raw
permutation not preserving that component. A single word of length
52 gives three prescribed output values across Alt(5) and Alt(6),
also under relabeling, including two losing children jointly generating.
These small simple groups exercise the interpolation identity; they
are not the actual row sizes used in Q134. No test establishes an
asymptotic bound or a security guarantee.

Same base, Python 3.14.4, standard library, deterministic:

```sh
python3 -B experiments/20261219-xio-direct/check_flat_vote.py
```

In dimension four (slice dimension two, live dimension three, one
slot bit), 40,320 ordered affine frames give 3,360 injections as
the challenged slice. Each has three possible ambient spaces with
four completions per space. All 53,760 mask and dummy-address
identities agreed. Variances in the two directions were 1/1225 and
1291/423360 for the specified data. The script also checks the
finite products in the incidence estimate and the leading price
inequalities separately. These are small identities, not the
large-dimension compiler or unrestricted predictor.

Same base, Python 3.14.4, standard library, deterministic:

```sh
python3 -B experiments/20261219-xio-direct/check_pivot_columns.py
```

All 256 two-by-two matrices over Z/4 and two signed rectangular
cases gave 12,288 exact reconstructions and 3,189 reader checks.
89 matrices had a nonunit pivot. Reducing the dot product mod T
instead of T Q before shifting disagreed in 731 cases. The
canonical section changed 9,317 vectors, preserving the base
read on all 12,288. These are algebra checks of (136.3)-(136.5)
and Section 5, not security tests.

## Next questions at Q138

21 December. The new unconditional compiler works when the graph
can be covered by product maps at small total cost. Even arbitrary
affine chart pairs are **not** enough in a single step on every
short endpoint. Yet a polynomial number of cheap steps exists
for every supplied spelling. The next question is how to recover
suitable intermediate tables independently of the spelling, or
how to compare genuinely different choices of such tables.
Q137 uses only deterministic D2/D2.1 from the freeze tree; the
hashes were checked again at the paths in Q24 Section 2.

* Can an endpoint by itself supply the intermediate signals needed
  for the whole-row reader? [Transport checkpoint](
  discovery-resume/transport-checkpoint.md) proposes finding
  successive renamings of the state by matching suffix tables.
  Keep the actual costs of evolving the state, not just the
  matching work. The free order and repeat structure of the
  original circuits is important.
* Can one compare a concrete complete publisher under the
  independent premises? Q136 Section 5 gives an actual tag-free
  reader and a precise accounting of what information the
  pivotal-error route would still require. Do not equate
  fewer coordinates with an easier proof. An alternative is to
  prove comparison of the actual fields without that additional
  transcript. No hardness assessment or security tests.
  The new aggregate version has at most d pivots, but Section 5's
  equivalence still applies. The second version removes the error
  attachment using one low and one high box per address. The tag
  comparison without the correlated field is proved. The missing
  full comparison must not be posited as a premise.
* The entire general construction remains open on both routes.
  Reconcile the independent role drafts before using them as
  dependencies. No claim has been promoted to the map.

## Next questions at Q140

21 December. The new results apply to the full input class as
reductions, not as solutions. In particular the change of
research direction at Q138 did not require a stronger premise.

* **Q139:** sample just over sqrt(N) executions. The same records
  survive all recursive updates. A uniform counting bound then
  controls the repair needed on the full table just once, even
  if many candidate paths were considered. The one-exchange
  completion from partial records is explicit. The open task
  is aligning a middle partition of the records under the
  two-bank operations. The two paths need only agree *on the
  records*, not elsewhere. See the [time checkpoint](
  discovery-resume/time-checkpoint.md) before changing samples.
* **Q140:** every two original spellings of the same P can be
  connected on n wires through short exact circuits. Only one
  prefix changes at each step, by at most four points. A different
  schedule inserts one common point across all prefixes. A small
  per-step comparison error could suffice if the output stays
  short enough to iterate. We can print the mathematical
  intermediate permutations given both spellings; we cannot
  yet do so in a way that hides the spelling. The next constructive
  question is a single-input update insensitive to these sparse
  changes, including the two changes of representation at the ends.
  The nonexpansion property concerns tables, not words.
* Check the two possible uses of first returns separately:
  deleting points from a pair of different words can align their
  prefix tables, but deleting all those points merely leaves a
  single block for P. That block must still have a compared
  implementation. Independently, the parity correction in Q140
  allows using noninjective *answers* to injected address queries
  with sparse errors before the candidate decoder runs.

In addition to the prior eleven checks, the four new scripts ran
from the same root with python3 -B, no random draws or nonstandard
dependencies, and output matched the recorded files. Commands and
exact scope are in [Q139](sampled-cut.md#6-check-and-limitation),
[Q140](return-path.md#5-checks), [alternating](discovery-resume/alternating.md)
and [weighted support](discovery-resume/weighted-support.md).
The sampled base check covered 89,778 partial injections.
The path check used 9,616 equivalent ordered pairs. Neither
tests a security assumption or the open update.

## Next questions at Q143

21 December. **Unrestricted comparison B remains open**. There
is a new way to use very weak forward predictions, not just
whole correct programs. A signed experiment is a public rule
generating a short permutation word and a sign. In Q142, if
each correct image has signed probability >=1/W and each wrong
image <=1/(4W), then we can compile exact identical words at
W=2^floor((1/2-eta)n), with the other stated bounds. No separate
prediction in reverse is needed. The rule must be found in
bounded poly(N) time from the table; a private candidate with
the right average does not work. The proof does not assert such
a rule for all short sources.

* **Generation.** Fit a target-dependent path distribution
  before reducing it to a list. The [dictionary method](
  discovery-resume/moment-dictionary.md) can retain the complete
  two-execution matrix with polynomially many actual words.
  [Q143 Section 6](tuple-laws.md#6-when-to-compress-the-dictionary)
  shows why a fixed list of this size cannot work for all short
  sources by reweighting alone. The unknown is which transitions
  to keep or tilt **using P**. Constraints on low-order moments
  may help choose the law, but Q143 gives a feasible uninformative
  choice even when every fixed-size record set is considered.
* **Mechanism.** Q141 implements a weighted threshold with
  essentially linear cost in the number of votes. Q142 chooses
  fewer proposals for more frequent answers, paying for the
  extra votes needed to check them. Only trajectories selected
  for actual inputs are charged against the helper regions.
  A review found a non-strict comparison in the first script.
  The proof already used strict comparison. The script now
  tests the exact boundary and the original outputs still agree.
* **Independent constructive track.** The new tag proof compares
  the large publication on the stated premises. The proposed
  compact version covers the outer errors but has a missing inner
  comparison. Do not treat either as a completed security proof.
  Check the two-track variant against both obligations.

The four new checks are documented with commands and scope in
[Q141](prefix-laws.md#6-deterministic-alternatives-and-checks),
[Q142](frequency-transport.md#6-check-and-first-gap),
[Q143](tuple-laws.md#7-finite-checks) and
[time sampling](discovery-resume/unordered-samples.md).
The first three include 8,177 CRT checks, 31,356 helper choices,
and 18,816 conditional tuple distributions respectively. They
exercise the finite identities, not the existence of the
general signed experiment or the full security proof.

## Next questions at Q145

21 December. **Unrestricted comparison B remains open.** The newest
positive target needs just one word per random question. See
[Q145 Section 7](bundle-hits.md#7-a-single-positive-linear-objective).
There is a table with H rows, each labeled by an r-bit projection
of J=2^r true bits. At price H/J, the goal is to predict the
label on fraction J^(-1+nu), up to rounding, averaged over the
questions and addresses, for any fixed small nu>0. This beats a
blind guess by J^nu. The algorithm must use public data or prove
the whole-response comparison. It is not enough to compute the
right answer on one given row in the offline compiler.

* Try a public path search scored by this one **nonnegative**
  objective. Each proposal may depend on the target and the
  random projection. Reusing the same table at every physical
  slot would be too costly; Q145 multiplexes before comparison.
  The adaptive search on the original Q142 task can deal with
  concentrated prices by forcing a partial matching, but it does
  not yet control the number of cuts in the diffuse case.
* [Q144](local-winners.md) is a different option for the original
  full images, with no averaging over questions. It suffices to
  separate each true image in its own row and column. The guard
  must test that modifying a proposal still reaches its original
  destination. Dropping this check lost 1,448 retained matches
  in the finite tests.
* For the separate two-track publication, [the current proof](
  constructive-resume/tracks.md) removes the unused encrypted
  payload without attaching inner errors. It gives a full switch
  at excessive cost. The next checkpoint asks whether one rounded
  stream can be published succinctly, preserving comparison of
  its description, not just of the values it computes.

The new checks in [Q144](local-winners.md#5-check) and
[Q145](bundle-hits.md#6-check) plus the moment and adaptive
search scripts were rerun with python3 -B and matched their JSON
records. The Q145 check counts 128 vote identities with over
one million underlying cases. No finite check establishes
coverage in general, or tests a cryptographic assumption.

## Next questions at Q147

21 December. **Unrestricted comparison B remains open.** There
are now two distinct ways to exploit rare successes.

1. For Q145 a proposal may get most answers wrong and always
   repeat a particular wrong label. The [direct list](
   discovery-resume/bundle-codebook.md) improves on blind guessing
   by order log(n)/log log(n) on arbitrary tables, not J^lambda.
2. [Q146](rare-rows.md) instead needs correlation on the *same*
   row across many small questions. A fraction about J^(-1+lambda)
   of such rows suffices; the good rows can be flagged by enumeration.
   All frame, anchor and trial choices are finite, deterministic
   and polynomial in N. On arbitrary raw tables the [baseline](
   discovery-resume/rare-bank.md) covers order log(n)/(J rho^2)
   at inverse-polynomial rho. The [count](discovery-resume/rare-scale.md)
   is for arbitrary data on one frame. It says nothing about whether
   a particular short circuit gives greater coverage.

[Q147](row-curves.md) finds entire matching rows in a specified
family by polynomial interpolation with unmarked outliers. It
can feed exact readers directly into the second half of Q146.
Its scope is limited by the choice of abscissae and polynomial
family. The [sketch alternative](discovery-resume/bundle-paths.md)
is interesting because the original spelling is a genuine witness
for every training instance, rather than a promise about a fit
in a chosen chart. The first unproved step there is finding a
small enough collection of paths; a large interpolating XOR
need not generalize to rows not used for fitting.

Prioritize using the source promise during discovery. An algorithm
that improves constants only for arbitrary tables does not address
the exponential gap. On the separate publication track, [one
rounded stream](constructive-resume/streams.md) has a literal
table comparison and an inexpensive evaluator on supplied private
coefficients, but still lacks comparison of an adequately short
printed description. No new cryptographic premise is used.

The four additional checks on this pass were rerun with
python3 -B from the repository root at 146675c plus this experiment
delta, and stdout matched their JSON records. Q146 includes
21,760 point-space pairs and a vote example still failing after
64 steps, fixed by continuing to step 71 within the proved bound.
Q147's seven all-solutions lists matched enumeration of 1,011
samples. The other two scripts cover the dirty selector, codebook
and finite weighted votes. None certifies unrestricted coverage,
the full proof chain or a cryptographic assumption.

## Next questions at Q149

21 December. The new [adaptive projection](discovery-resume/description-projection.md)
and [deterministic envelope](witness-envelope.md) make genuine use
of the promise of one short spelling. At any iteration an inexpensive
solution to the image equations gives Q142 immediately. Otherwise a
single scalar filter, equal to one on every correct spelling, drops
the total squared weight by a large factor. Multiplying such filters
forever would cost too much. Q148 discards part of the current
amplitude at each cut between gate positions and pays for a
pointwise upper bound on the discarded weight. It is the mass of
this replacement, not the number of iterations, that remains open.

[Q149](random-cuts.md) instead follows one unknown correct spelling
in the proof. Two complex random projections preserve a clipped
logarithmic score in expectation, even at a cut where two large
terms almost cancel. The price is now proportional to the residual
rank **divided by the projection width**, times the residual
fraction of squared mass. A run that neither succeeds nor declares
an expensive cut has probability at most 1/4. It does **not** follow
that success has probability 3/4. It would suffice to bound the
expensive-stop probability by 1/2, or otherwise obtain inverse
polynomial success. No such bound has been proved in general.

* Work on the cost in (149.1), not just on sampling the random
  projection. Can the filtering equation be chosen jointly with
  the order and factorization of the cuts? Can growth at a high
  rank cut be offset by growth at the true entry, using a relative
  logarithmic potential rather than absolute preservation?
  [Independent variant](discovery-resume/sphere-checkpoint.md).
* On the other track, the [certificate issuer](constructive-resume/certificates.md)
  can use nothing but the answer tables and fresh common data for
  its fair variant. The complete comparison then holds before
  overflow, but this uses no extra information from the supplied
  keys. In particular no short encoding could cover arbitrary
  independent tables in all slots by counting. Seek a construction
  that makes genuine asymmetric use of the companion inputs. Do
  not add a premise about this issuer; no security testing.
* The calculations with smaller arithmetic moduli were exploratory,
  not proof steps. The carries still affect the complete printed
  record. No unconditional solution, replacement assumption or
  security claim has been added.

The three new deterministic Python checks on this pass reproduce
the role 1 projection identities, Q148's pointwise inequalities
and Q149's fourth-moment and budget calculations. The last check
uses finite values for a moment identity, **not** as a substitute
for the continuous-law proof of the log bound. See each note for
exact commands, coverage and limitations.

## Next questions at Q150

21 December, base 146675c with the experiment delta. The full
goal remains open. On the unconditional path there are now
three distinct costs. Do not equate any of these:

1. [Q149](random-cuts.md) controls loss at an unknown correct
   description, including cancellation. The [review](
   discovery-resume/q149-audit.md) found no blocking issue at
   that scope. A [one-sketch alternative](
   discovery-resume/sphere-survival.md) reduces the charge on
   the same input factors, without yet bounding the full
   sequence of charges.
2. [Q150](branch-capacity.md) does not carry the product of
   successive fit weights. Each node gets an integer upper
   bound on the number of short descriptions still possible.
   Refine the cell, refit independently and choose a child in
   proportion to its bound. The sum of new bounds can only
   drop. Equation (150.2) accounts exactly for the benefit of
   these drops on paths to actual solutions. The open question
   is how often positive but infeasible nodes absorb too much
   of this sampling probability. An inverse-polynomial lower
   bound suffices, not concentration on the source spelling.
3. [Whole layers](discovery-resume/branch-layer.md) can be
   sampled with polynomially represented **upper bounds** on
   individual capacities. A separate scalar test could use a
   prefix even if no valid short spelling extends it. Try to
   make either cost pay for the other; there is not yet a
   theorem that they are complementary.

In the two-wire checks, the reference search without probes,
four single slots, had minimum success 6/11 across 24 targets.
The one-point menu and grouping the first two slots separately
gave probability one in this finite example. This is a reason
to track the effect of deleting false nodes, not an extrapolation.
The other layer test found 300 instances of *unfloored* false
positive capacity and checked the separate modular sign decoder
on 1,504 inputs. All three new script outputs matched the records
on this pass, including the independent sphere calculation.

**Different remaining issue on the comparison path.** Prefer
[omission](constructive-resume/omission.md) to the earlier fair
issuer. It uses actual companion keys even in the simulation. The
parity helper allows the two initial coefficient arrays in the
middle proof to differ in just the designated row, with the
same vector of changes for every possible designation. At a
column, enough clean projections imply an exact solution by
linear equations, and feasibility is maintained after each
accepted replacement. This gives the utility calculation even
with arbitrary incidence patterns.

The rank argument compares updates only in the first T/4
positions in a batch of r=T^2. A uniformly chosen designation
is there with probability just 1/(4T), not close to one.
Taking T larger than r would lose the necessary saving in
the shared column tables. Thus (9) is not a successful bound.
Control the full law in (11) or change the issuer. A joint
solution at each address alone does not hide different printed
row choices. The erasure variant in Section 8 would work with
a small common cover found without the excluded input; neither
side of an ordinary switch may require the omitted errors.
No new assumption is made.

## Next questions at Q152

21 December, continuing in the same fork, not a new experiment.
**The general goal remains open.** No use of the excluded
comparison or any replacement assumption about the publication.
Keep the fixed-price proof and the adaptive proof distinct:

* [Q151](anchor-issuer.md) fits on a private sample and recomputes
  the final column choices. Its [sharper version](
  constructive-resume/anchor-audit.md) uses just one common training
  rank and starts with a genuine helper. The resulting change of
  a single private test needs no new pad replacement. The number
  of sampled columns still does not ensure the required coupling.
* In [projected masks](constructive-resume/projected-masks.md)
  the assigned score counts **whole bundles** of constraints.
  A sufficiently high random price gives the needed comparison
  before the clear fallback. At that price (16), the excess
  repair event, is unresolved. A joint feasible system alone
  does not control that event.
* Prefer [Q152](last-fit.md) for a new calculation: price
  **individual proposed equations** instead, always including
  all units. Solve from scratch and recompute repairs. The
  difference between the two data sets is exactly one linear
  test common to all addresses. The least maximizing subspaces
  agree above a threshold, so try all distinct prices in descending
  order and pick the last successful fit in increasing price.
  Real has utility unconditionally up to an explicit negligible
  fallback probability; the complete-word comparison at this
  leaf still needs a bound on the exceptional fraction in (152.5).
  The [review](discovery-resume/q152-chain.md) gives the exact
  strict coset inequality (D), including loss of score for extra
  dimensions and independent splitting by projection for unit
  lists. Bound the number of designations meeting (D) at the
  chosen price, or use a different assignment. A rank-one
  change of one equation system is not that estimate.

On the public discovery route, [implicit equations](
discovery-resume/implicit-pairs.md) can test a proposed input
and most of a proposed output, solving for a small block of
the remaining bits by linear equations. [Latent signals](
discovery-resume/latent-pairs.md) permit a second representation
used only during learning. [Parity clients](
discovery-resume/parity-clients.md) need only the particular
binary sums used by the routing, even allowing cancellation of
many wrong pairs. The translated example uses the unknown
spelling and is not a discovery guarantee. The outstanding
issue is cost of *finding* expressions for the required sums,
not the number of true graph edges or the dimension of a full
unpriced span.

Both new scripts matched their records byte for byte under
Python 3.14.4, no randomness, standard library, run at 146675c
plus these drafts from the repository root:

```sh
python3 -B experiments/20261219-xio-direct/check_anchor_issuer.py
python3 -B experiments/20261219-xio-direct/check_last_fit.py
```

528,860 ordered omission pairs and 8,704 refits checked the
first counting argument. The second enumerated 10,296 pairs
of lists over the three-dimensional binary space and 107,644
acceptance rules on the resulting chains, including ties and
nonmonotone acceptance. These are finite linear algebra checks,
not validation of an asymptotic probability estimate.

## Next questions at Q155

21 December, same fork and contract. **Not a solution of comparison
B.** The current candidates give three different types of progress.

1. [Q153](publication-center.md) compares complete programs, not
   private fits. With genuine projection fields, Real can form all
   designated proposals before selecting one. The sorted overlap
   formula gives an optimal distribution for that coupling. It
   costs only private polynomial time, not one publication per
   trial. It still needs enough overlap.
2. On the binary route the [free core](constructive-resume/free-core.md)
   installs certain equations before pricing, and reuses correction
   tables over address intervals. The [group proposal](
   constructive-resume/group-collisions.md) has two different tests:
   a collision of complete programs on independent omission patterns
   of a shared bank, or control of dependence on the omission choices.
   For the former use (G8) with an inverse-polynomial success lower
   bound at fixed keys outside small mass. For the latter prefer
   [Q155](inactive-groups.md). In the full price search a vanishing
   expected active fraction suffices, with no factor log of the group
   size. For rare successful trials (155.3) charges the entropy of
   *which groups* matter, without counting each of their symbols on
   the inactive coordinates. The missing calculation is how many
   groups really affect a usable fit, not the raw failure probability
   at zero price.
3. [Q154](sparse-columns.md) uses sparse errors and a group test
   returning the correct bit on clean projections. The recognized
   ordinary changes still leave a plaintext displacement. Do not
   use a hidden slope as a scalar during the tag comparison.
   [Slope mask](constructive-resume/slope-mask.md) reduces the
   displacement to a single translated auxiliary mask and gives a
   separate implementation argument for multiplicative subgroups.
   Uniform masks hide the translation but do not give utility;
   sparse masks need a joint coupling. [Scalar-free tags](
   discovery-resume/scalar-free-tags.md) program a direction only
   *after* the tag comparison. Their input requires a pair of
   consistent representations giving a common table in (S1).
   A rank count, the existence of an aggregate direction, or a
   transmission of the whole error table does not supply these
   short representations. The two tag calculations are not a
   combined proof. Never identify an ordinary field comparison with
   its binary counterpart, or a group circuit with a priced read.

[Orbit repair](discovery-resume/orbit-repair.md) is a separate
unconditional direction for two cheap views of a routing parity.
The repair argument does not yet provide those views on arbitrary
short circuits. The [finite checks](discovery-resume/implicit-results.json)
include 8,192 injection calls, 384 register cases and a translated
list with zero common edges. They do not prove cheap discovery.

Commands at 146675c plus these drafts from the repository root,
Python 3.14.4, standard library, deterministic. All three stdout
records matched byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_publication_center.py
python3 -B experiments/20261219-xio-direct/check_inactive_groups.py
python3 -B experiments/20261219-xio-direct/discovery-resume/check_implicit_pairs.py
```

The first two check abstract finite measures and omitted-coordinate
rules, respectively, not any security premise. The 8,707 center
instances include weighted abstentions. The 24,122 nonempty rules
with usable certificates include 230 succeeding on at most one
fourth of the patterns.

## Next questions at Q158

21 December, same fork and contract. The two paths below are
constructive reductions, not a proof of unrestricted B. The
original exclusions and the ordinary inputs have not changed.

* **Constructive leaf.** [Q157](local-replay.md) lets a
  validator use all the private keys in its small block.
  Sim skips a trial touching the target group, at a relative
  cost <=q m/g; the unconditioned cost is smaller by the
  actual success probability. With m of order n^2 and q=n^2
  inverse-polynomial acceptance at the individual good keys
  suffices. The active fraction may equal one and independent
  full replays may almost never agree. Try to prove the local
  hit bound in Section 3 on actual literal proposals, or build
  a proposal with short lists when all but one block of
  omissions are given. [Q156](paired-validation.md) is a
  different rule using unordered pairs; there the validator
  lacks both keys, even inside its block. Neither variant
  permits passing the candidate into the list constructor.
* [Activity filtering](constructive-resume/activity-filter.md)
  has a different advantage: intersecting the least optimum
  with a failed test hyperplane saves one dimension, so an
  active symbol costs strictly more than the chosen price in
  individual failures, including ties. (H5)-(H7) test a small
  activity certificate, not a replay certificate. At a high
  enough price the same optimum is available omitting *all*
  actual tests; a useful contribution from private keys then
  needs a different device. [Difference-only](discovery-resume/difference-only.md)
  moves Q154 to common affine table selection. Approximate
  agreement with the desired answers is a separate issue.
* **Unconditional.** [Q158](load-bands.md) and [local pieces](
  discovery-resume/local-load.md) give table-only compilation
  on the stated price and margin test. Total conflict cost
  uses the sum of input loads, not a maximum output load.
  Apply the two adjacent pilot tests only per final occurrence.
  [Endpoint search](discovery-resume/endpoint-search.md)
  includes all true spellings among possible paths. This does
  not put them among the actually priced paths. Formula (6)
  on reaching a cap gives separation from the earlier
  continuations, not true intermediate permutations, two-sided
  separation, or a bound on the number of additions. A useful
  next target is a representation or pruning argument using
  the common endpoint beyond this separation property.
  [Interval search](discovery-resume/interval-search.md) adds
  simultaneous constraints on the same histories using two
  input trajectories. Its longest-interval step does not bound
  the number of additions. This is a role 1 candidate; the
  interval score and extension rule were inspected, not the
  full implementation. [Correlated bottom calls](
  constructive-resume/coded-checkpoint.md) are an ongoing
  role 2 proposal, not an available input.
  The Q35-Q36 local-matrix route still needs control along
  its entire derivation, not just a small cost per move.

Reproduction on 146675c with the experiment delta, standard
library, Python 3.14.4, no randomness. Both stdout records
matched byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_local_replay.py
python3 -B experiments/20261219-xio-direct/check_load_bands.py
```

[Replay counts](local-replay-results.json) cover 19,760 finite
rule/parameter combinations; [load counts](load-bands-results.json)
include 678 pilot assignments and exact signed probabilities at
three rates. Neither is an experiment on a security premise or
an asymptotic coverage or validation estimate.

## Next questions at Q160

21 December, 146675c with the direct drafts. **No unrestricted
sampler yet.** The main new target is [Q160 Section 4](fair-tiles.md)
with [Q159 Section 2](balanced-quotient.md) prices. It has a
single positive algorithm, no slot labels, and ordinary fair bits
as the two private inputs. The proof does not assume the security
of the missing algorithm.

* The public data are D,U. Take two independent collections X0,X1
  of tile factors and switches, and independent uniform D,z.
  The public column U is the sum of the two product tables and
  D z. On input D,U and **one** X, return a short reader of its
  table modulo the columns of D and U, with a fixed representative.
  The reader can have M/T errors except on a small constant mass.
  Its entire issuance must compare given **both** X's and z.
  A procedure that receives both X's, assumes z, or changes the
  comparison to one with no supplied inputs would miss the target.
* The [two extra controls](balanced-quotient.md) are shared over T
  actual rows. Each ordinary list has T entries, and at the
  designation only, one can issue from its disjoint complement
  of the same size. This is a joint comparison with exactly one
  changed program. The [audit](constructive-resume/balanced-audit.md)
  checks completion and layout. [Last-cycle absorption](
  constructive-resume/absorbed-bottom.md) removes the inherited
  dense contribution by a two-color XOR, not by resampling an
  arbitrary fixed matrix. [Q160](fair-tiles.md) changes the honest
  last-cycle input. The private basis changes and the small rank
  convolution belong to the proof only. [Transfer review](
  constructive-resume/rank-transfer.md) checks aliases and frame
  boundaries; it does not certify the convolution. At a stop,
  both full input tapes are needed; at a completed change, the
  target edge is used only via its two values.
* The [pulse alternative](constructive-resume/uniform-pulses.md)
  keeps the original last-cycle law of Q159. Its thresholded
  address products are not the dense fair switches of Q160.
  [Coded bottom](constructive-resume/coded-bottom.md) and
  [enlarged replay](constructive-resume/enlarged-replay.md)
  are earlier alternatives if approaching the slot problem via
  repeated local validation. Their success criterion remains open.
* [Coupled tiles](discovery-resume/tile-morphisms.md) and
  [alternating tiles](discovery-resume/tile-alternating.md)
  use rank allocation under special public maps. They do not
  imply a normal form at the general Q160 interface. For the
  other, unconditional program, [family pricing](
  discovery-resume/cap-compression.md) can charge one family
  for many separated replacements. Separating a chosen member
  from its history is a further issue, and no global count
  or propagation theorem was found.

Reproduction from the repository root, 146675c plus this draft,
Python 3.14.4, standard library, no randomness. Both stdout records
matched byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_balanced_quotient.py
python3 -B experiments/20261219-xio-direct/check_fair_tiles.py
```

[Q159 counts](balanced-quotient-results.json) include 32,768
group/designation cases, 828 exact parity lifts and singular
pivot checks. [Q160 counts](fair-tiles-results.json) include
18 rational inverse laws and all 1,024 binary 2 by 2 factor
products with two switches. These are finite checks of algebra,
not security experiments or proofs of the asymptotic claims.

## Next questions at Q163

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The most useful targets are now a short positive *weak* vote
[Q162](scatter-cycle.md) or weighted score [Q163](pool-energy.md)
for the enlarged M1=R M address law. All parts of the public
comparison, the actual prices and the prior assumptions remain
in force. The new statements do not estimate the hardness of any
comparison, and no new assumption is proposed.

1. [Q161](weak-pool.md) places the genuine input at a random
   one of B positions among independent copies. The backend
   has smaller group size and two smaller last-cycle matrices;
   after padding the vote sees exactly the original Q160 dimensions.
   (161.5) gives variance <=1/B of the conditional mean of a
   bounded sign over the genuine input. An independent address
   translation makes the mean the same for every address. The
   oracle need not predict well at every address or input.
   The [review](constructive-resume/weak-pool-audit.md) checks
   calibration and the full comparison including peers; public
   shared setup must be available to regenerate the other rows.
2. [Q162](scatter-cycle.md) repeats the parent addresses only
   *inside* the last seven-cycle. Use fresh independent XOR
   shifts per copy, repeat the input constants but not the
   sharing coins, and do not expose the shifts to any one child
   before its error set is fixed. Conditional on just that
   child's full error set, a given original cell sees independent
   error indicators across the shifts. Use a union bound after
   removing the conditioning. This converts the deterministic
   1/1024 child error cap to negligible parent failure. The
   exhausted check and fallback make the actual parent exact.
   [Review](constructive-resume/scatter-audit.md) checks both
   the stopped and completed terms and why the signed list does
   not grow with the number of copies. This is a result for the
   enlarged address count M1, not an appeal to a voting bound
   only known at M.
3. [Q163](pool-energy.md) uses the same position inequality
   twice after clipping scores. In the ternary case, p fraction
   of votes with conditional signed correlation t count as
   p t^2, not p^2 t^2. The ratio must still pay for the votes:
   see (163.1) and the separate five-state price. A positive
   alternative asks for a candidate span with enough *expected*
   energy and an efficient read of the calibrated projection.
   The whole offered object used for selection must compare.
   [Literal majority](discovery-resume/literal-majority.md)
   may permit a larger set of exponents using the actual carry
   instead of black-box AND gates. The [wider option](
   discovery-resume/physical-majority.md) has further physical
   interface conditions and is not used in Q161-Q163.

**Choice of next construction.** The [polarization](
constructive-resume/polarized-publisher.md) has an explicit short
forward identity a(B+b)+A b=AB+e f with a=A+e and b=B+f.
This is good for utility but does not yet compare at the sparse
paired change. The independently calibrated [probe option](
constructive-resume/polarized-calibration.md) with fair auxiliary
fields gives literal agreement but not enough signal. Do not
combine their endpoint guarantees. Try to make the *same*
publication give a useful weighted signal and compare on the
given pair. [Tree maps](discovery-resume/tree-envelope.md)
permit additional quotient directions but currently require a
price condition on row spaces. Their wider use is unresolved.
For the unconditional direction the Q158 discovery problem is
unchanged.

External lead checked only for scope: [Gay, Jain, Lin and Sahai,
Section 2.3](https://eprint.iacr.org/2020/764.pdf#page=17)
describes the single-ciphertext linear-key component. It does
not supply a claim here about sharing a key across this whole
group of publications. No security result from that paper is
used by these three proofs.

Reproduction at 146675c plus the drafts, Python 3.14.4, standard
library, fixed exhaustive inputs. Stdout matched each JSON record
byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_weak_pool.py
python3 -B experiments/20261219-xio-direct/check_scatter_cycle.py
python3 -B experiments/20261219-xio-direct/check_pool_energy.py
```

[Pooling counts](weak-pool-results.json) include 1,048,576
corrected-vote cases; [scatter counts](scatter-cycle-results.json)
include 16,384 conditional moment checks and all eight literal
carry cases. [Weight counts](pool-energy-results.json) include
2,401 two-block score tables, 12 additional outlier cases and
7,776 indicator-span projections. These are checks on elementary
identities only, not confirmation of the existence of the issuer.

## Next questions at Q165

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The strongest new direct candidate is [one relation](one-relation.md)
using the group issuer and price proof of [Q164](rank-shift.md).
These use M, not the enlarged scatter address count. The two
ordinary dimensions changed; see Section 1 of Q164. Neither
candidate needs an error-tolerant final read. Their arithmetic
decodes exactly at every address on every tape for large sizes.

1. With one helper, take one shared column U equal to the XOR of
   all answers. The real publisher does not need the helper's
   representation. In the simulator one actual representation is
   missing instead. It uses U and **subtracts** all available
   coefficient rows from the U coefficient. This is a joint
   generation for the group, not separate independent votes.
2. Installing the helper track and erasing the other unused track
   on the two sides are proved by the ordinary changes. In between
   one has all T+1 genuine tapes. **Every designation uses the
   very same coefficient difference** v*. Its image mod q is the
   small integer sum E* of products of two error arrays, of
   inner dimension (T+1)(R2+2n^2) per tile. The comparison still
   needs to change the literal whole output, not just the value
   read at one address. [Review](discovery-resume/q164-audit.md)
   checks Q164's arithmetic and cost, not the Q165 change yet.
3. Q164 (164.5) would suffice. A single additional arbitrary
   integer column per group is affordable. Using E* itself
   would need an error that the inactive change does not have.
   The [two-factor checkpoint](constructive-resume/live-checkpoint.md)
   explores carrying those factors separately without leaving
   both cross terms in the actual evaluation. No general
   inactive-compatible shift is proved.
4. The [occasion bank](constructive-resume/occasion-bank.md) has
   a proved comparison for different private choices on the
   two sides, and no wrong nonblank reads. Its scored mass
   Theta(v T^(-99/64)) is still below the [reviewed Q163](
   discovery-resume/q163-audit.md) bound T^(-1/20). Its larger
   version has a different comparison gap.
5. The separate unconditional path now has [linear pool tests](
   discovery-resume/pooled-transport.md) and [public endpoint
   search](discovery-resume/pooled-search.md) via programmable
   regions and the sum of RMS costs. The [two-sided version](
   discovery-resume/two-sided-pooling.md) fits both ends of a
   public path jointly, paying for the actual intersection
   masses. Generating a useful path on every short-circuit
   endpoint is not proved.

Reproduction from the repository root at 146675c plus the
drafts, Python 3.14.4, standard library, fixed exhaustive inputs.
These stdout records matched byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_rank_shift.py
python3 -B experiments/20261219-xio-direct/check_one_relation.py
```

[Q164 arithmetic](rank-shift-results.json): 147,456 coefficients,
124,416 paired differences and 46,656 high divisions. [Q165](
one-relation-results.json): 94,716 individual designations and
376,056 simultaneous row offsets. Using addition instead of
subtraction in (165.2) disagreed in 47,472 individual cases.
Only finite algebra was tested. None of these counts establishes
a security conclusion.

## Next questions at Q167

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The preferred short proof attempt is [Q167](direct-cross.md),
using only the algebra of [Q166](cross-masks.md). It gives a
direct exact compiler at the required scalar interface and a
complete gap bound with **one unproved matrix term** in addition
to the existing ordinary and outer terms. No matrix comparison
is proposed as an assumption.

1. For a shallow h-bit entry, put t=floor(h/7), T=2^t,
   M=2^(h-t). Every row gets its own two arrays evaluating
   the same fixed universal circuit. Given both equivalent
   descriptions, install the new one on the unused array,
   change the coefficient row and erase the old one. The
   first and last steps use ordinary decision comparisons.
   In the middle both evaluations have the same bit on
   **all** M addresses, so their difference has a known
   small lift mod q. [Q167 physical review](
   discovery-resume/q167-physical.md) confirms the literal
   width-five price <=2^(6h/7+o(n)). No wider alphabet is
   needed for this estimate.
2. Q166 hides a row change by shifting a matrix X and
   translating independent boxes at two scales. One handles
   the small lift and the other the integer multiples of q.
   (166.4) gives exact usability on all tapes. The two
   outer steps in the comparison expose only the joint
   auxiliary fields V,R,C,D0 to the reduction. They do
   not supply the hidden matrix A. In the actual publication
   R and D0 are not separately printed. See the [review](
   constructive-resume/cross-forward.md) for the distinction.
3. **Prove or avoid the remaining change:** compare
   (V,R,V A+F,A R-N0) with the same four fields except for
   subtracting S at one fixed entry of the third. All the
   underlying independent draws and sizes are in (166.1).
   No private circuit is involved in this comparison. For
   Q167 the gap must be negligible in N at every enlarged
   poly(N) size. A first-column pad translation with an
   adjusted noise budget is [sufficient](
   constructive-resume/cross-forward.md), but the instance
   with a demonstrated bound costs one entire table per row.
   It is also legitimate to change the construction, keeping
   the actual program count, exact utility and joint proof.
4. Conditional on the missing comparison and the array/outer
   inputs, Q167 gives xi=1/8, chi=1/32, alpha=1/65,
   eps=1/9360. It uses no signed amplifier, local Boolean
   generator or binary decision input in the scalar step.
   The original Q166 use through Q165 has **different**
   dimensions and extra dependencies, but requires only a
   small constant gap. Do not mix the two bounds.
5. The separate unconditional work uses [failed verifications](
   discovery-resume/failure-diagram.md) to interpolate on
   descriptions, [changes the parse](discovery-resume/moving-diagrams.md)
   between operations and [squares signed prices](
   discovery-resume/signed-powers.md) until even one short
   witness suffices for the average. There is still no
   general bound on the diagrams needed before that last
   squaring.

A limited source check did not identify a theorem for (166.1).
[Gay et al.](https://eprint.iacr.org/2020/764.pdf#page=17)
use a single-ciphertext component and [Cheng and Goyal](
https://eprint.iacr.org/2026/1874.pdf#page=1) describe two-sided
primitives for compute-and-compare. Neither is used as a proof
of the matrix change. No conclusion that the literature excludes
a solution is intended.

Reproduction from the repository root at 146675c plus the drafts,
Python 3.14.4, standard library, deterministic inputs. Both
stdout records matched byte for byte:

```sh
python3 -B experiments/20261219-xio-direct/check_cross_masks.py
python3 -B experiments/20261219-xio-direct/check_direct_cross.py
```

[Q166](cross-masks-results.json): 55,296 component identities,
31,104 with nonzero carry, plus 4,096 two-column splits.
[Q167](direct-cross-results.json): 3,456 forward product checks,
all 16 two-input truth tables, 512 swapped-input pairs and
1,018 size checks. Arithmetic checks only, no security tests.

## Next questions at Q169

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The preferred constructive route remains Q167. Q168 simplifies
the input to the missing proof, not the output contract. Q169
is an independent unconditional route using only the truth table
and source bound.

1. [Q168](joint-lift.md) proves a forward simulation. It suffices
   to compare just V,R and W=(F-j S e_i e_1^tr) R + V N0.
   The simulation generates the two dependent fields in Q166
   with fresh uniform coins. At enlarged sizes the extra cost
   is at most 2^(a-T)+2^(b'-M), negligible at Q167 dimensions.
   On the real tapes the original issuer remains exact regardless
   of rank. The dense W belongs only to the proof, not the
   physical list. (168.4)-(168.6) give a more general source
   condition, including a column-image constraint **before**
   multiplying by the public evaluation. The new input is not
   an assumption. Its comparison still has to be proved or
   avoided. [Two programmed tags](
   constructive-resume/programmed-checkpoint.md) is a parallel
   constructive attempt to account for the two large shifts;
   the residual joint step is not settled by the reader identity.
2. [History rewrite](discovery-resume/history-rewrite.md) takes
   a different approach from storing signed powers. Start with
   amplitude one on all descriptions. Shrink the sum of squares
   by a fixed fraction per step while preserving each true
   description up to a small absolute loss. A known genuine
   **existence** suffices as the lower bound. If a price response
   can be extracted, verify it against the actual endpoint.
   Otherwise try constraint-preserving rewrites or replacement
   with a fresh layout. The projection and flow criteria do not
   yet guarantee a rewrite.
3. [Q169](history-frames.md) refactors the two sides together
   at one time cut. Preserve every pair with the same intermediate
   state, average down the other pairs via signed permutations,
   and choose a deterministic outcome by contracting small
   matrices. The first step has a guaranteed decrease whenever
   the price exit fails. For later steps we have a local
   sufficient condition and a precise alternative on failure.
   A rank test is required **at every other cut**. In the
   six-bit example the middle rank stays 2 and squared mass
   goes from 7225/32 to 32, but the neighboring ranks grow
   to 4. The example is not an impossibility result. Need a
   procedure that maintains the storage budget through enough
   updates or extracts the price response from a failed update.

New proof notes are at author scope. The four scripts below
matched their recorded outputs byte for byte, using Python
3.14.4 from the repository root at 146675c with the drafts,
standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_joint_lift.py
python3 -B experiments/20261219-xio-direct/check_history_frames.py
python3 -B experiments/20261219-xio-direct/check_cross_masks.py
python3 -B experiments/20261219-xio-direct/check_direct_cross.py
```

[Q168 output](joint-lift-results.json): 36,864 tiny fiber
identities and 4,096 transport checks. [Q169 output](
history-frames-results.json): 8,736 signed map instances,
79 initial mass tests and the rank example. These are arithmetic
checks only.

## Next questions at Q172

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The strongest new results are unconditional ways to update
the search over short descriptions from the table. The other
track has a smaller comparison, not a proof of it.

1. [Q170](biased-tangent.md) derives a one-variable log
   inequality. Change every site in a stored matrix product
   simultaneously. If just the first variation vanishes on
   all genuine words, a biased phase can decrease the expected
   squared norm without decreasing the expected clipped log
   on a witness. A projected gradient supplies an explicit
   gain whenever it is sufficiently large, by exact linear
   algebra. Sections 3-4 account for the normalization,
   higher coefficients, precision, restarts and stopping
   probabilities. It is a response **or** a failed plan.
2. [Q171](mixed-tangent.md) and [mixed motion](
   discovery-resume/mixed-motion.md) independently derive
   cancellation across proposals. It is sufficient that the
   sum of first derivatives vanish on true histories. Store
   only one sampled layout; different cost centers need agree
   only on those histories. The role note gives a common dual
   and the explicit (M7) decomposition test. Q171 Sections
   3 and 5 extend the calculation to incompatible orders
   using formal polynomial evaluations and individual Gram
   matrices. The two-layout example has no legal individual
   derivative but a strictly improving mixture.
3. [Q172](log-projection.md) uses a complex random projection
   with a nonuniform scalar to reduce **any** bond down to
   k>=2 while protecting the clipped log in expectation.
   The rest of the entry may be arbitrary, including exact
   cancellation. No unique-suffix hypothesis. (172.6) prices
   all bonds together by one doubled contraction. Section 7
   gives a deterministic sufficient bound just from the
   original ranks after prefix normalization. At a failed
   price exit, compress A times the normalized signed price;
   (172.9) pays for a half-mass step without spare channels.
   Need a suitable choice when the product of width ratios
   is too large. [Phase sweep](discovery-resume/phase-sweep.md)
   offers a different cost for marked histories. [Tail merge](
   discovery-resume/tail-merge.md) independently derives a
   spare-width budget for any improving step; its two-phase
   variant is under review.
4. On the computational route [programmed cross](
   constructive-resume/programmed-cross.md) Sections 1,4,5
   expand the scalar map into bit columns, reducing a carry,
   and lift two short windows of a programmed column.
   Equation (12) involves a rank-at-most-two change in
   one product at modulus with O(n log log n) bits. Its
   correlated other product is still present. The two
   windows come from the same programmed vector and no
   independence can be inferred. [Hidden row checkpoint](
   constructive-resume/admission-checkpoint.md) proposes
   admitting an extra random bank first. No additional
   comparison is assumed and no full security bound is
   established. The programmed variant uses **different**
   heights and boxes from (166.1); see (14) for the claim
   on the literal old widths.

At this checkpoint the role review in mixed motion agrees
with the Q170 log and norm calculations. Q171's individual
mixed-layout size bound includes the factor m. The Q172
proof is at author scope. The three new scripts matched
the recorded outputs byte for byte with Python 3.14.4 from
the root at 146675c with the drafts, standard library and
deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_biased_tangent.py
python3 -B experiments/20261219-xio-direct/check_mixed_tangent.py
python3 -B experiments/20261219-xio-direct/check_log_projection.py
```

[Q170](biased-tangent-results.json): 4,923 exact coefficient
tests and separate numerical consistency checks. [Q171](
mixed-tangent-results.json): derivative dimensions 0,0,1 and
2,500 quadratic identities. [Q172](log-projection-results.json):
3,003 projector dimension pairs, 1,458 disk monomials and
36 offset examples. The finite moment ensemble does **not**
replace the continuous log sampler. No security tests.

## Next questions at Q177

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The unconditional work is a search method on the public table.
A planned motion has to protect *every* genuine description
in clipped log expectation, but lower the cost of the whole
search distribution. We have more ways of doing both and a
precise test for fixed proposals. We have no guarantee yet
of finding such a proposal at every state.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q173 radial fold | proved at author scope | orthogonal tail for the rate | [proof](radial-merge.md) | [finite checks](radial-merge-results.json) | charge of order sqrt(e) log(2/e) for tail fraction e, not a global rate
Q174 zero fold | proved at author scope | auxiliary product zero on all genuine words | [proof](zero-fold.md) | [finite checks](zero-fold-results.json); related [role construction](discovery-resume/cyclic-zero.md) | use even with no spare bond, price the switches
Q175 geometric stopping | proved at author scope | conditional log protection and negative clipped log drift | [proof](log-price.md) | [finite checks](log-price-results.json) | response or expensive state, not response alone
Q176 convex phase price | proved at author scope | fixed valid family, bounded box | [proof](phase-radii.md) | [finite checks](phase-radii-results.json) | optimize vertex radii, not arbitrary site matrices
Q177 joint adjustment | proved at author scope | realized batch, certified aggregate cancellation in a fixed feature space | [proof](joint-tilt.md) | [finite checks](joint-tilt-results.json) | optimize after drawing, but pick the retained program uniformly
Hidden rows | conditional reduction by role 2 | ordinary inputs and still unresolved joint comparison | [proof](constructive-resume/hidden-rows.md) | coordinator inspected the remaining terms, no independent certification | (G) leaves a joint inclusion, not an eligible premise

1. [Path slots](discovery-resume/path-slots.md) and
   [cyclic zero](discovery-resume/cyclic-zero.md) extend the
   Q174 idea. At most N vertices per layer suffice for the
   running trajectories; one directed cycle exists exactly
   on incorrect descriptions. Sections 2-4 of cyclic zero
   give a compatible correction with large inner product in
   one of two orders and exact site and strength optimizations.
   The other switch terms can still cost more than the gain.
   The scalar obstruction in Section 5 is important: use
   non-scalar choices, not merely independent rescalings.
2. [Q175](log-price.md) and [Q176](phase-radii.md) remove
   any need for a favorable *arithmetic* expected mass.
   Q175 Section 4 has arithmetic ratio 35/32 and strictly
   negative mean log ratio. Q176 gives computable bounds
   on the best mean log cost for fixed Laurent coefficients.
   The currently missing step is the choice of site terms.
3. [Batch tilt](discovery-resume/batch-tilt.md) balances
   public labels after drawing candidate programs and before
   selecting one. Its Section 3 computes the finest common
   rescaling partitions under specified linear storage and
   certified equalities. [Q177](joint-tilt.md) instead adjusts
   all transitions at once under linear path and history
   constraints. Equations (177.5)-(177.7) characterize the
   cost by aggregate moment agreement and provide an interval
   for its optimum. The two-bit example beats either single
   position alone, not an arbitrary sequence of updates.
   The next test is whether near-agreement in this dual
   yields a new storage choice, or a genuine price response.
4. [Hidden rows](constructive-resume/hidden-rows.md) Section 6
   reduces the missing step to inserting two hidden row terms
   into a joint product, with dependence on the public data.
   An available translation pays for combinations of the actual
   bank rows, not independent ones. [Shear checkpoint](
   constructive-resume/shear-checkpoint.md) uses a row already
   present. The compensating source change is not yet paid.
   No claim that these are new assumptions or that they follow
   from the allowed ones. Do not treat correct reads as hiding.

The following five new deterministic checks reproduced the
JSON files above with Python 3.14.4, standard library, from
the repository root at 146675c with the drafts. These are
arithmetic and combinatorial checks, not security tests.

```sh
python3 -B experiments/20261219-xio-direct/check_radial_merge.py
python3 -B experiments/20261219-xio-direct/check_zero_fold.py
python3 -B experiments/20261219-xio-direct/check_log_price.py
python3 -B experiments/20261219-xio-direct/check_phase_radii.py
python3 -B experiments/20261219-xio-direct/check_joint_tilt.py
```

## Next questions at Q178

21 December, 146675c with the direct drafts. **Unrestricted B open.**
New scalar route: replace the joint comparison of the two product
fields by a representation question over the reals. This is a
different compiler, not a way of assuming the previous gap away.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q178 public noise | proved at author scope | explicit integer column matrix | [proof](span-noise.md) Section 1 | [finite arithmetic](span-noise-results.json), further review requested | handles any small lifted change in the real span
Q178 one-pair scalar | conditional reduction | ordinary input of Q167, negligible failure of (178.7), previous upper transfers | [proof](span-noise.md) Sections 2-3 | full review outstanding | supply public columns for the error difference, not necessarily individual errors
Both tracks masked | conditional proof step by role 2 | ordinary input, both masks already present | [switch](constructive-resume/bank-shear.md) (5)-(7) | coordinator inspected the carry signs, not full audit | (8) not proved; (1) is for a different law
Fresh zero columns | conditional proof step by role 2 | modified issuer (Z1)-(Z2) | [insertion](constructive-resume/zero-switch.md) (Z6) | coordinator checked the two field cancellations | (Z7) still outstanding in this variant
Prefix switches | deterministic improvement test by role 1 | fixed certified spaces, bounded costs | [proof](discovery-resume/switch-chain.md) (S4),(S9)-(S14) | coordinator inspected the Gram recursion and the saturation example | prove affordable backward refits, do not claim temporary gains as stored gains

1. [Q178](span-noise.md) Section 1: sample free coefficients,
   small pivot errors and a uniform element of a finite group
   of integral lifts, then solve and floor. There is a coupling
   for every integer coefficient change whose output has a
   small lift in the **real** column space. No size bound on a
   representation is necessary. A uniform pivot box without
   the finite group need not enjoy this property.
2. In (178.6)-(178.8) use only one pair of encrypted descriptions
   for the entire scalar, no cross-field bank, no address table
   in the output, no additional comparison. The error tables
   may contain a common part of arbitrary complexity. Need
   their difference to be in the span of public, cheaply read
   columns, with negligible failure. The common truth table is
   an eligible generation input, not a free reading operation.
   Formula (178.9) isolates the unknown multipliers as products
   of true sibling values; all matrix products on their right
   are public and have cheap bits. In particular supplying
   those multipliers from one private spelling is not allowed.
   Existence of suitable columns for unrestricted inputs is
   unproved. An audit and new column search were requested.
3. [Bank shear](constructive-resume/bank-shear.md) proves
   the joint change of selected powers with a mask on each
   genuine track using a carry decomposition over the integers.
   [Fresh zero columns](constructive-resume/zero-switch.md)
   achieves an insertion from cold in a **modified** issuer.
   This cannot simply be composed with the switch: the
   compensating bank change leaves (Z7) in the shared table.
   Neither note takes this comparison as a new assumption.
4. [Switch chain](discovery-resume/switch-chain.md) gives
   a different deterministic operation in the table search.
   Use linear equalities of prefix claims only on correct
   descriptions. At each step weighted least squares gives
   a least Gram matrix in positive order, hence a global
   optimum along the fixed path. Section 5 bounds the
   **sum** of errors from refitting to permanent width.
   The temporary solve can always reduce mass at a price
   miss; a uniform bound after refitting is open.

From the repository root at 146675c with the drafts, Python
3.14.4, standard library, no random draws:

```sh
python3 -B experiments/20261219-xio-direct/check_span_noise.py
```

Reproduced [the record](span-noise-results.json): 125
subgroup checks, 80,700 floor operations, 242,100 translation
identities and 1,323 box identities. Only the arithmetic of
the sampler, no tests of cryptographic premises.

## Next questions at Q179 and Q180

21 December, 146675c with the direct drafts. **Unrestricted B open.**
The work here uses no new indistinguishability assumption.
The new statistical result no longer needs the entire small error
difference to have a public real expansion.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q178 review | no blocking issue found by role 1 | Q178 hypotheses | [audit](discovery-resume/q178-audit.md) | internal only | layout remains open
Q179 masks | proved at author scope | agreed real span and affine error class | [proof](private-spans.md) Sections 1-3 | [finite arithmetic](private-spans-results.json), further review needed | private lists may span different integer groups
Q179 scalar | conditional reduction | ordinary comparison as Q178, negligible space failure, upper transfers | [proof](private-spans.md) Sections 4-6 | coordinator checked reverse substitution | prove space equality, not just inclusion of the answer errors
Q180 sufficient certificates | proved at author scope | integer row relations or minor bounds, dimensions as specified | [proof and examples](span-certificate.md) | independent review outstanding | one inclusion plus reverse dimension suffices
Ordered visits | conditional construction by role 1 | public rank (V11) and common images (V7) | [visits](discovery-resume/visit-module.md), [credits](discovery-resume/path-credits.md) | coordinator inspected visit order and basis exchange | prove both costs and image equality
Pivot bank | conditional by role 2 | insertion (P5), not supplied by an ordinary input | [pivots](constructive-resume/pivot-bank.md) | coordinator inspected stated gap | not adopted as a premise
Shared moving bank | conditional by role 2 | cheap routing with (H) | [bank](constructive-resume/private-bank.md) | coordinator checked (C)-(G) signs and (J) | handle centered propagated errors

1. [Q179](private-spans.md) Sections 1-3. Use the same public
   matrix Y. Each position may also have its own private list of
   small integer columns that it can produce by modular reads
   with known coefficients. Form V as their real span together
   with Y. In this space use **all** integer shifts generated by
   Y and q times the integer points of V. Sample a uniform coset
   of a short independent sublist, round from a large integer box,
   and randomize the coefficient preimage. This needs neither the
   same short columns nor the same integer subgroup on both sides.
   Only V and the error class modulo V must agree. Each output
   has the deterministic read bound even off agreement.
2. With the Q178 two-track scalar, twice the selected error
   already has a short modular witness. With just that extra
   vector it suffices to have proportional nonzero errors modulo
   the public span, or both zero there. Section 5 separates
   this criterion from Q178. With more columns the price of
   inserting a true intermediate bit is also inserting its
   error directions. Section 6 gives actual witnesses even for
   products over an entire path; lengths and heights fit, but
   membership of terminal errors alone does not match the extra
   directions. In (179.10) p_space has no general estimate.
3. [Q180](span-certificate.md) (180.1)-(180.4): short integer
   address recurrences of the complete augmented table on **one**
   side imply inclusion of the other space, without access to its
   witnesses. The determinant alternative pays for the public
   rank. A one-way inclusion suffices if the other rank is at
   least as high. Strict inequality in the address test matters.
4. [Visits](discovery-resume/visit-module.md). Compute the flag
   to visit an encrypted leaf by multiplying its left siblings in
   root order, using the old product as the left operand. All
   flag errors then use only **earlier visits**, so on a closed
   public weight space the private generators give the exact
   image by a triangular change of basis. The inverse never needs
   printing. For q a power of two one can retain a subset of
   original columns of size the rational rank: exchange when an
   interpolation has even denominator, strictly decreasing the
   exponent of two in a fixed row minor. All remaining odd
   denominators are invertible. This does not yet bound the
   needed rank, nor identify the two visit images.
5. [Moving bank](constructive-resume/private-bank.md). The
   translation of a single shared table preserves a private
   vector simultaneously for all requesting rows. With explicit
   routing no other row pays anything, and the changed row only
   has to cover the part of its error difference that varies
   across the routing coordinate. Equal answers do not prove
   this. Try combined readings with inexpensive routing or
   nonlinear recovery. Do not assume the separate pivot-bank
   insertion comparison.

From the repository root at 146675c with the drafts, Python
3.14.4, standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_private_spans.py
```

Reproduced [the record](private-spans-results.json): 234,928
integer cell assignments, 49,216 interior point equalities,
156 binary recurrences and 19,656 power lifts. Only the
arithmetic of the proofs, no tests of cryptographic premises.

## Next questions at Q181 and Q182

21 December, 146675c with the direct drafts. **Unrestricted B open.**
Q181 turns the visit calculation into corrections of the reader.
The resulting parity condition suggests Q182, an independent,
deterministic table-only route via the original Q121 law. In
particular Q182 does not require the encrypted layouts, an
assumption about them or a proof of Q179's space agreement.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q181 correction | forward result, scalar conditional | specified list, actual success rate and Q178 inputs | [proof](corrected-read.md) (181.1)-(181.9) | role 2 [arithmetic](constructive-resume/corrected-parity.md), role 1 [order](discovery-resume/q181-audit.md) | no all-position success guarantee
Semantic flags | conditional proof by role 1 | local address identities (A4) | [edges](discovery-resume/semantic-edges.md) | coordinator inspected the common ladder and cycle basis | no uniform incidence proof
Alternative powers | conditional algebra by role 1 | conditions (B2) or (B4) | [patches](discovery-resume/power-patches.md) | checked the product expansion and signs in (B4) | need actual cover and cost
Shared integer banks | conditional calculation by role 2 | admitted mixing and decoder | [bank](constructive-resume/full-bank.md) | coordinator checked the two cancelling shifts in (1)-(2) | nonlinear fit does not yet cover all tables
Q182 phase reader | unconditional for supplied labels and dictionary | known table and actual programs | [proof](phase-labels.md) Sections 1-5 | [role 2](constructive-resume/slot-checkpoint.md) checked Sections 3-5, [arithmetic](phase-labels-results.json) | obtain average prediction at (182.6)
Q182 link rule | proved at author scope | supplied Y and trial error e | [discovery](phase-labels.md) Sections 6-7 | finite checks, including score losses | account for spurious merges on actual questions

1. Subtract weighted visit readings before issuing the
   coefficient. A single integer combination of errors lying
   in the public real span suffices if its signal survives
   modulo q. The floor is **after** scaling. The final error
   is bounded by the printed width regardless of the size of
   intermediate expressions. Ordered initial error letters to
   order K=Omega(log^6 n) fit; one needs residual cancellation,
   not closure. The number of leaves can far exceed K.
2. Any such success implies an integer column with the answer
   parity in the real image. With arbitrary q-multiple nuisance
   columns this is an equivalence; the prescribed list need
   not have the same coverage. Role 2's [local application](
   constructive-resume/corrected-parity.md) allows a different
   successful layout on each mask, still requiring coverage.
3. [Q182](phase-labels.md) allows **any** fractional phase,
   and partitions finer than just the two answer values.
   It computes exactly which labels all such phases identify.
   In particular the binary example with four off-diagonal
   sums works at a third, not a half. Deterministic phase sums
   separate all distinguishable classes. Offset choices keep
   the number of prefix names below three times their count
   even when rounding splits a class.
4. The central saving in Q182 is **additive**. On a given
   Q121 slot its literal address bits can start the computation
   at zero. Calculate and reverse on every slot, localizing the
   answer by a commutator **after** restoring the slot. There
   is no external memory. Prefix transitions on a fixed nibble
   extend to permutations. The price counts the total column
   cost plus the compressed class count, up to polynomial
   factors. The score is exactly (182.4) for the labels used.
5. The link rule does not need the hidden labels. It keeps all
   genuine equalities within a specified error budget. It can
   keep too many others: (182.8) takes the quotient by their
   generated shifts. Try to get coverage using the **source
   promise** on Q121 rather than inferring it from the table
   size. Also exploit the slot for sharing computations that
   would be too costly in a formula. Role 2 is examining paths
   in decision graphs. No unrestricted score bound is known.

From the root on 146675c plus the drafts using Python 3.14.4,
standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_corrected_read.py
python3 -B experiments/20261219-xio-direct/check_phase_labels.py
```

[Q181](corrected-read-results.json) includes 26,244 partial
corrections and 388 fractional corrections. [Q182](
phase-labels-results.json) includes 38,400 label pairs, 4,096
slot cases and 2,688 link comparisons, of which 1,008 lost
score compared with the hidden labels. Neither script is a
security test or verifies general coverage.

## Next questions at Q183

21 December, 146675c with direct drafts. **Unrestricted B open.**
[Q183](slice-pairs.md) replaces the encoded questions by an
unordered pair on the *actual* source. A permitted solution to
B gives the procedure for suitable constants, and a weak
procedure satisfying Section 1 gives B. This is a target for
construction, not a new indistinguishability assumption.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Pair test and compiler | internally reviewed transfer | retained proposal, prior deterministic compilers | [Q183](slice-pairs.md) Sections 1-6 | [role 2](constructive-resume/slice-audit.md), [arithmetic](slice-pairs-results.json) | find a comparable producer, not the raw source
Slot compiler and fits | conditional on coverage for B | path count, physical price, approximation on cuts | [DAG](constructive-resume/slot-dag.md), [fits](constructive-resume/slot-fitting.md) | coordinator inspected frontier intervals and Section 9, full audit outstanding | bound frequency of good cuts
Routed residual | fitting guarantee by role 1 | public charts and density cap (R1) | [search](discovery-resume/row-routing.md) | coordinator checked (R3) and clipping argument | need score on actual questions
Two unknown orderings | conditional on parse quality for B | public states and cheap leaves | [parse](discovery-resume/paired-parses.md) | coordinator inspected center identity and paired recursion | no all-source coverage bound

1. Given a set of inputs u with one rival pair per input, sample
   a uniform affine flat F. Seek a short word W mapping
   {(u,0),(u,1)} to the correct unordered pair more often than
   to the specified rival on the portion in F. Other outcomes
   do not count against it. Only a small positive difference
   on a small fraction of flats is required. The source is
   always a cheap **functional** witness but does not solve
   the complete printed-word comparison. The score is checked
   by the generator; neither a rival nor a score is printed.
2. Q183 learns a mixture of unweighted questions, then uses
   fresh answers in a shared ambient space. The vector version
   of Q135's incidence calculation does not pay for the number
   of labels. Reserve switches avoid odd permutations and
   allow arbitrary collisions in the product. One sparse repair
   per direction suffices. Call hybrids resample other trials
   in a shared space conditional on the challenged flat.
3. [Slot fitting Section 9](constructive-resume/slot-fitting.md)
   gives a different possible route on Q121: with its concrete
   parameters one can ask for lists on only about six logarithmic
   bits of projection rather than all thirty logarithmic bits.
   This statement includes a frequency requirement and two
   cuts. No such coverage theorem is inferred.
4. For further work try to use the actual gate promise and
   the slack off the scoring flat, or fit actual cell matchings
   by optimizing over hidden charts. Exact coverage of every
   output is stronger than the score needed. Avoid changing
   the target to an unproved assumption on a publisher.

From the root on 146675c plus the drafts using Python 3.14.4,
standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_slice_pairs.py
```

[Finite record](slice-pairs-results.json): 51,754 matrix entries,
56,400 affine flags and 185,193 ordered lists, including 126,580
with overlapping images. Exactly 32,008 already give the desired
matching before sparse repair. These are unit checks, not tests
of security, formal certification or a construction of the
proposal generator.

## Next questions at Q184

21 December, 146675c with direct drafts. **Unrestricted B open.**
[Q184](uniform-shear.md) is a second, separate approach. Its
algorithmic problem uses the uniform input distribution over
**all** n bits, with no supplied rivals and no marked subset.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Uniform shears | author transfer | approximate comparable formulas, Q134 and Q135 | [construction](uniform-shear.md) | [finite identities](uniform-shear-results.json), role review requested | construct the weak formula procedure

1. A shear fixes some bits and XORs the other bits with a
   function of the fixed bits. Encode a Q135 question in a
   genuine n-wire input spelling of such a permutation, using
   a different affine restriction at each setting of the other
   controls. For fixed beta<=1/64 the input spelling may cost
   N^(2 beta), not just poly(n). No clean bits are assumed.
2. It suffices to find comparable formulas with weak absolute
   correlation on a single output bit at the size in Q184
   Section 1. Alternatively, predict a short whole string
   correctly on a small fraction of uniform addresses. A random
   nonzero parity pulls back a single Q135 question without
   storing tables of auxiliary answers. The word problem and
   the formula problem are different: free specialization of
   unused inputs is why this argument currently uses formulas.
3. Next test whether the formula route can exploit the actual
   known source spelling without transmitting it. In parallel,
   pursue construction on Q183 where ordinary n-wire word
   responses are allowed. A cheap functional witness in either
   problem does not give a procedure with comparison.

From the root on 146675c plus drafts using Python 3.14.4,
standard library, deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_uniform_shear.py
```

[Finite record](uniform-shear-results.json): 13,440 affine
restrictions, 3,056 controlled flip evaluations, 510 character
vectors and 65,224 mask combinations. No checks of security.

## Next questions at Q185 and Q186

21 December, 146675c with direct drafts. **Unrestricted B open.**
[Q186](uniform-word.md) is the new constructive target. A word
flips one bit by a function of n-r other bits. Find an n-wire
word whose designated output bit has weak absolute correlation
with the actual last output bit on **uniform** inputs. No
marked subset, rival, formula restriction or requirement on
the other outputs. The complete response must still compare.
The unmodified word is within price but does not hide spelling.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q185 routing | internally reviewed transfer | joint supplies, Q110 and Q24 | [route](sparse-routes.md) | [role 1](discovery-resume/q185-audit.md), [arithmetic](sparse-routes-results.json) | use two distinct price bounds
Q185 deterministic route | extension by role 1 | same supplies | [review Section 5](discovery-resume/q185-audit.md) | coordinator inspected conditional probabilities and coverage potential | eliminates route coins, not supply failures
Q186 uniform word | internally reviewed transfer | one-bit procedure, Q134 and Q185 | [proof](uniform-word.md) | [arithmetic](sparse-routes-results.json), [role 2](constructive-resume/word-audit.md) | construct the weak procedure, not an assumption
Q183 switch policies | algorithm by role 1 | entropy or accumulated loss bounds | [switches](discovery-resume/switch-policy.md) | coordinator inspected refit identity (S3) | exact integral lift does not prove its recovery
Q183 pair fitting | restricted algorithm by role 2 | projected rectangle and two additive fits | [issuer](constructive-resume/slice-issuer.md) | coordinator checked the stated interface only | no all-source fit
Q184 differences | audit and restricted fitting by role 2 | qualifying directions, approximation | [audit](constructive-resume/shear-audit.md) | coordinator checked intersection qualification | use subspace variant for restriction, not a basis alone
Q184 three views | restricted utility by role 2 | weak view agreement and public list | [fit](constructive-resume/shear-cubes.md) | coordinator inspected cube correlation and clipping | no general guarantee

1. Q185 allows one list in each direction with potentially
   non-injective maps. For a true edge covered by both lists,
   follow the forward graph until the middle, then the reverse
   graph. The same sparse filter in both views isolates paths.
   Each scan uses only short bit readers. A larger selector is
   applied *after* obtaining honest permutation words. Role 1's
   deterministic version chooses charts minimizing expected
   competition, then fixes the mask maximizing a coverage lower
   bound. No uniformity of a gate walk is used.
2. Q186 implements an actual single-target input word for a
   parity of **all output bits on a row**. Its length is at
   most 2^(3r), potentially exponential in n. Orientation and
   averaging over affine rows spread the weak score. For the
   small maps use pairwise independent masks and guess the true
   parities on their basis. One guess can supply the whole
   correct output at an input, not necessarily on a whole row.
   For the expensive selector pay for one real parity per row
   *outside* the slot choice. All calls to the word use injective
   substitutions. No formula specialization as in Q184 is needed.
3. Next: use the **source promise** on these shears to derive
   a table-only weak learner, or find a genuine constructive
   comparison on the whole responses. The compiler does not
   require a useful response on every shear individually. The
   weaker average score in Q186 Section 1 suffices. The two
   score requirements (absolute signed correlation and comparison
   on full descriptions) should be kept separate.

From the root on 146675c plus drafts using Python 3.14.4,
standard library, deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_sparse_routes.py
```

[Finite record](sparse-routes-results.json): 720 permutations,
26,880 evaluations, 477 isolated and 244 nonisolated eligible
paths. All 4,096 true guesses and 86,016 exact bit reads passed,
with 21 pairwise independence checks. These are unit checks of
the routing and parity identities, not of security or coverage.

## Next questions at Q187 and Q188

21 December, 146675c with direct drafts. **Unrestricted B open.**
Two concrete candidates for Q186 are now implemented. Each takes
the full truth table of the last sign, never the source spelling.
They cover all short spellings in the search space, not necessarily
in the outcomes they can recover. Neither algorithm is an
assumption. The previous Q185-Q186 transfers are unchanged.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q187 signed filter | author algorithm and loss bound | pivoted rank cap with fixed precision, fresh grid | [proof](word-filter.md), [implementation](word_filter.py) | [role 2](constructive-resume/filter-checkpoint.md) Sections 1-3, [finite record](word-filter-results.json) | control the loss at one exact trajectory
Q188 positive filter | deterministic algorithm and alternative | bounded memory, rounded transitions | [proof](word-marginals.md), [implementation](word_marginals.py) | [finite record](word-marginals-results.json), further review requested | bound information loss, including changes of spelling
Color flow | internal rounding result by role 1 | feasible flow and small fluctuation cost | [flows](discovery-resume/color-flow.md), [joins](discovery-resume/color-joins.md) | coordinator inspected variance telescope and cut removal | obtain the cost despite pruning
Word counter | restricted score bound by role 2 | projection mass | [reader](constructive-resume/word-counter.md) | coordinator inspected phase reconstruction and workspace, not full audit | lower bound the score on actual Q186 inputs

1. The squared correlation S(w)^2 is a sum on pairs of
   addresses following the **same letters**. One can contract
   it against many short matrix descriptions of weights on
   words and fix the letters chronologically by maximizing
   a conditional ratio. If the mean square reaches 16 p^2,
   a single literal word reaches absolute correlation 4p.
   Thus success on half the actual Q186 law suffices.
2. Q187 uses signed weights, compresses a pointwise product
   and retains some previous amplitude. On a blank run,
   except with negligible probability, **every** true word
   suffered near-total relative loss in all but O(T/d)
   steps. No inference from small average approximation error.
   The exact powers variant succeeds if all prefix-suffix
   ranks fit; the raw spelling does not supply that bound.
3. Q188 uses a positive distribution. Reweight by S squared
   then retain the state-letter frequencies of a small machine.
   No sampling is needed. The cumulative bound (188.3) applies
   to any exact spelling simultaneously. Formula (188.4)
   permits moving to more probable equivalent paths without
   a penalty. Explore fits retaining conditional information
   at such paths, not just good average posterior likelihood.
   The same positive update was independently considered
   by role 2 in the filter checkpoint.
4. The color-flow approach can join two steps without increasing
   the fluctuation price. Because the intermediate colors are
   not printed, this is a planning identity. Choosing which
   fragments to retain is not resolved. The word-counter
   approach uses a counter with arbitrary initial content;
   small modular residues suffice to synthesize its phase.
   There is no general low-rank guarantee.

From the root on 146675c plus drafts using Python 3.14.4,
standard library and specified deterministic tapes:

```sh
python3 -B experiments/20261219-xio-direct/check_word_filter.py
python3 -B experiments/20261219-xio-direct/check_word_marginals.py
```

All finite arithmetic checks passed. The full-alphabet
score check compared 35,152 paths. On the separate
four-slot three-wire test (16 truth tables), exact search
found 16/16. With rank one the two fixed Q187 tapes gave
8/16 and 8/16, rank two 12/16 and 10/16. Q188 with memory
0,1,2 found 0/16, 2/16, 14/16 in four tests. Both finite
thresholds require absolute score one here. There were
90,000 path-rounds, 18,240 marginal checks and 11,250
exact-path gain checks. These are unit cases, not statistical
evidence of all-input success or checks of security.

## Next questions at Q189 through Q192

21 December, 146675c with direct drafts. **Unrestricted B open.**
All four entries concern selecting literal words from a table,
not a new assumption. No original comparison requirement is
relaxed. The two workers continue with larger moves and with
policies that track physical positions.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q189 local refits | author proof, reviewed at stated scope | uniform start and last-k memory for limitation | [proof](word-refit.md), [implementation](word_refit.py) | [role 2](constructive-resume/refit-checkpoint.md) Sections 1-3; [record](word-refit-results.json) | change initialization or state
Q190 conditional lists | author proof | tractable prefix sums with signed internals, positive word law | [proof](word-quadrature.md), [implementation](word_quadrature.py) | [finite record](word-quadrature-results.json), broader proof review pending | keep higher concentration, not just pair moments
Q191 frame | author proof and explicit family | arbitrary affine moves plus one Toffoli, fourth energy never drops | [frame, limitation, recovery](word-frame.md) | [orbit](word-frame-results.json), [blocks](frame-blocks-results.json), [recovery](frame-recovery-results.json); proof review pending | larger coordinated changes
Q192 top K | author transfer | prior Q134 and role 2 phase calculation; coverage open | [vote](frame-vote.md) | [pinning and arithmetic](frame-vote-results.json), no full compiler check | capture average mass >=5p
Role 1 moving witness | author algorithms; general gain open | lifted local consistency and entropy tests | [joins](discovery-resume/filter-joins.md), [two anchors](discovery-resume/anchor-recoding.md) | coordinator inspected recoding, (F10)-(F12) and scope, not full audit | pack additional trajectories cheaply
Role 2 endpoint update | author algorithms; general gain open | limited state, simultaneous pricing | [worst path](constructive-resume/word-posterior.md), [splicing](constructive-resume/panel-splice.md), [vote](constructive-resume/panel-vote.md) | coordinator inspected the tuple walk, panel identities and vote calculation | turn failed fits into strong score

1. **Do not use the uniform-start suffix filters as the
   all-source answer.** For a single Markov generator
   the exact refit improves the log mean squared score
   by a sum of nonnegative divergences. Rounding can be
   made lossless for this objective. Yet the induced random
   walk on ordered distinct pairs mixes in poly(n) steps.
   At length >=H every local event has a long side, so its
   conditional score stays near 1/(N-1). This persists through
   the specified updates of both Q188 and Q189. The proof
   is about their trigger, not all extraction strategies.
2. **Preserving all pair endpoints is not enough.**
   Q190 uses original conditional suffixes to extend
   [the prior dictionary](discovery-resume/moment-dictionary.md)
   to a signed transfer calculation with nonnegative final
   weights and one favored objective. This allows deterministic
   independent block refits and reductions. Matching just
   pair moments can remove all perfect paths. Q191's affine
   frames have identical pair actions, yet their fourth
   moment can differ enormously; a perfect frame exists.
3. **Selected coordinates matter.** If c is the Walsh
   spectrum of the target sign transported through a
   candidate word, its fourth energy is sum c_a^4. A
   sufficiently high value finds a useful word by appending
   just a parity. The six-bit zero-test family of Q191 has
   an O(n)-gate spelling but no nondecreasing route from
   identity by single Toffolis and arbitrary affine gates,
   even with ties, to a useful individual parity. A table
   computation on autocorrelations recovers the answer
   exactly on this family and its affine relabelings.
4. **Stronger constructive target.** Q192 allows an arbitrary
   table-only preword w of length <=H. Buy the largest
   K=2^(floor(n/2)-10r) coefficients by squared mass B.
   Select a *single* t by the quadratic objective, not
   simply zero. A weighted residue calculation in the
   original n wires gives a word of length <=L with
   signed score >=B/2-p/8. Already the identity preword
   gives constant mass on the six-bit family. The step
   still missing is to get mean B>=5p for the actual
   Q186 queries for each source and orientation, or
   achieve weak prediction by another construction.

New deterministic checks from the root, Python 3.14.4,
standard library, including the seeds specified in the notes:

```sh
python3 -B experiments/20261219-xio-direct/check_word_refit.py
python3 -B experiments/20261219-xio-direct/check_word_quadrature.py
python3 -B experiments/20261219-xio-direct/check_word_frame.py
python3 -B experiments/20261219-xio-direct/check_frame_blocks.py
python3 -B experiments/20261219-xio-direct/check_frame_recovery.py
python3 -B experiments/20261219-xio-direct/check_frame_vote.py
```

All six reruns reproduced the respective JSON outputs exactly.
Q189's finite example with two-letter memory reaches 16/16 by
the third test, Q188's by the fifth. This does not survive the
full-alphabet asymptotics. Q190 checked 131,072 pair-action entries.
Q191 checked 262,144 local masks and its recovery on 148,992
inputs; Q192 checked 4,096 arithmetic cases. These are unit
tests, not security tests or evidence of all-source coverage.

## Next questions at Q193 through Q196

21 December, 146675c with direct drafts. **Unrestricted B open.**
The following are unconditional reductions and word search
algorithms, not a proof of the required success rate, not
new assumptions and not external certification. No change
to the original end goal or comparison.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q193 shared coordinates | author transfer | one preword and an affordable classical read | [proof](shared-read.md) | [role 1](discovery-resume/balanced-frame.md) Section 1 and [finite check](shared-read-results.json) | discover the shared word and read
Q194 partial label routing | author transfer | cheap one-sided labels plus larger forward, backward and selector readers | [proof](prefix-routes.md) | [finite](prefix-routes-results.json); proof review requested | bring down the low price
Q195 split questions | author transfer | success on three different row distributions, no such general guarantee | [proof](split-prediction.md) | prior Q186 arithmetic rerun; proof review requested | choose useful output basis and meet both budgets
Q196 signed flow | author algorithm and alternative | public directions, polynomially many trials | [proof](direction-flow.md) | [finite](direction-flow-results.json); further review requested | control the number of additions or obtain useful actual paths from the prices
Role 1 projected frames | author algorithms | affordable banks and spaces | [balance](discovery-resume/balanced-frame.md), [moving banks](discovery-resume/frame-banks.md) | coordinator inspected flat averaging and the backward trace recurrence; full audit pending | bound cumulative losses
Role 2 cut restrictions | author algorithms | bounded order constraints and lists of intermediate signs | [starts](constructive-resume/cut-starts.md) | coordinator inspected the multiplication and rank criterion; full audit pending | retain a coherent sequence of sign restrictions

1. **Shared read.** Run an actual chosen preword only
   once. In the coordinates after it, a classical test
   of signed score rho gives a bit of score >=rho/8 by
   pinning three output coordinates and reading the parity
   across them. Weighted threshold votes, counted by the
   physical-majority construction, need no clean bits.
   This allows the top 2^(floor(n/2)-6r) Walsh coefficients
   after a preword of length L/2 in Q186. Mean squared mass
   >=16p suffices. Role 1 has a stronger nearly lossless
   variant and also treats polynomial-in-N bit lengths in
   the unpublished projection calculation.
2. **Different prices.** If k bits of forward output can
   be obtained with a cheaper list, write them first. In
   a later forward layer undo the initial write on each
   completion, reducing the guessing cost. Backward
   completions need not call that inverse. The collision
   argument must not condition on the earlier route
   succeeding. The price trade transfers to Q186 questions
   on k forward bits, the other forward bits, and the full
   inverse separately. For beta=1/128, gamma=1/8 the
   respective allowable exponents for weak words are
   0.40625, 0.546875 and 0.546875. These are simultaneous
   requirements, not a sampler in any one regime.
3. **Choosing actual paths.** Q196 uses a signed flow
   through intermediate direction lists of polynomial
   size, with a mass budget *per cut*. A small residual
   gives a deterministic short collection of real words;
   Q193 prints one answer of constant score. Failure
   gives prices which separate some intermediate sign on
   **every** true path from the listed directions. One
   can compute a new separated direction in the subspace
   of necessary equations without finding the spelling.
   The new direction can be spurious and new prices can
   replace the old ones. There is no polynomial bound on
   the number of enlargements established here.
4. The next step is to couple these price violations
   to stronger joint restrictions at successive cuts
   or to a different constructive selection procedure.
   See the two worker notes on tracking forward signs
   and affordable backward spaces. Neither a low cost
   on a single unknown true path nor an expansion that
   is cheap on one isolated cut is sufficient.

From the root on 146675c plus drafts, Python 3.14.4,
standard library with deterministic seeds in the records:

```sh
python3 -B experiments/20261219-xio-direct/check_shared_read.py
python3 -B experiments/20261219-xio-direct/check_prefix_routes.py
python3 -B experiments/20261219-xio-direct/check_direction_flow.py
python3 -B experiments/20261219-xio-direct/check_frame_vote.py
python3 -B experiments/20261219-xio-direct/check_sparse_routes.py
```

All five outputs matched the saved JSON exactly. These
include 1,749,888 choices for the shared read, 148,608
completions in the shortened route, and small signed-flow
cases both with and without cancellation. They check
finite arithmetic, not security or the full compilation.

## Next questions at Q197 through Q199

21 December, 146675c with direct drafts. **Unrestricted B open.**
The following are constructive arguments, not assessments
of any assumption. They do not use a security premise.
Continue from Q199, not the earlier frozen manuscript alone.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q194, Q195 | reviewed conditional transfers | specified weak supplies | [audit](discovery-resume/q194-q195-audit.md) | role 1 checked the cases and insertion counts | respect the restricted precomposition rule
Q196 bounded prices | reviewed dichotomy and stronger role 2 version | public lists | [check](constructive-resume/direction-checkpoint.md) | coordinator checked scalar objective and projected regret | keep unit bounds independent of menu sizes
Q197 repeated pricing | author algorithm | public causal rules | [proof](price-history.md), [check](price-history-results.json) | role 2 [review](constructive-resume/history-frames.md) Section 1 | bound losses on one true path
Q198 whole-image comparison | author algorithm and transfer | success on reached rival laws | [proof](whole-history.md), [check](whole-history-results.json) | role 2 [review](constructive-resume/history-frames.md) Section 1 | avoid assuming any selector is given the true spelling
Q199 merged histories | author proof, unrestricted application open | public finite-state selectors | [proof](selector-chains.md), [check](selector-chains-results.json) | review requested | achieve the probability threshold on some true path
Role 2 price stops | author list theorem | supply, bounds on consecutive early stops | [stops](constructive-resume/direction-stops.md), [polynomial source](constructive-resume/source-stops.md) | coordinator inspected variance, marking and the terminal tests | control width when the very first letter stops
Role 2 change of basis and signs | author extensions | measured coefficient and residual bounds | [frames](constructive-resume/history-frames.md), [signed vote](constructive-resume/signed-history.md) | coordinator checked signed plurality and the missing-rival argument | span alone does not bound coefficient cost
Role 1 two fronts | author conditional transfers | joint supplies | [two fronts](discovery-resume/two-fronts.md), [folded slots](discovery-resume/folded-slots.md) | coordinator inspected the cell collision calculation and scan costs; full review pending | find the two partial projections
Role 1 renewed projections | author conditional transfer | a selectable output subspace per short source, including transformed queries | [renewal](discovery-resume/renew-projections.md) | full review pending | do not assume one easy projection of just the initial source suffices

1. **Q197.** Price the same table repeatedly. A direction
   inserted before pricing controls the cumulative effect
   of a selector even if it reacts to the new prices. A
   miss forces large cumulative loss in following the
   best price indices on every genuine path. Spans and
   anchors give explicit favorable cases, not a guarantee.
2. **Q198.** Return to the original h=poly(n) gates.
   Against any reached distribution of (input,rival),
   a literal word beating the rival by 1/64 in expectation
   is enough. A weighted vote in O(n) calls yields unique
   plurality at every input and Q110 supplies the direct
   exact compiler with alpha=1/4. The graph game transports
   columns only. Its initial price is fixed and its word
   extraction is by conditional means with no inverse query.
   Signed votes also work: a rival not appearing anywhere
   has score zero, so a strict winner is necessarily present.
3. **Q199.** Use l1 directions and bounded entry prices.
   Keep one array per incoming rule and gate, indexed by
   current rule state and physical input/output pair.
   Multiplicative updates retain an exact weighted sum
   over merged histories. For any polynomial B in n,
   conditional on any event of probability >=2^(-B),
   the cumulative discrepancy costs only an additive
   O(B) in the log potential. In particular any polynomial
   number of retrospective rule switches can be afforded
   with a correspondingly longer horizon. It is not
   legitimate to assume a fixed short spelling fits
   in O(n) bits of state, or that its gates can be
   consulted for free in each trial.
4. **Next.** Seek finite-state generation of useful
   response histories, or combine with the signed frame
   test. At one cut and on one physical path a selector
   needs to follow the current supporting price in mean,
   not recover the whole path. A separate favorable
   event is allowed per cut. An all-price execution
   forces some cut to be missed even with this freedom.
   Another route is to exploit the observed stops to
   pool many first-letter branches at bounded cost.

From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness in these four checks:

```sh
python3 -B experiments/20261219-xio-direct/check_direction_flow.py
python3 -B experiments/20261219-xio-direct/check_price_history.py
python3 -B experiments/20261219-xio-direct/check_whole_history.py
python3 -B experiments/20261219-xio-direct/check_selector_chains.py
```

All four matched their records byte for byte. Includes
1,024 small moving-span cases, 243 graph unfoldings,
144 dual vertices and 256 histories of a two-state
process. These test arithmetic only, not the general
selector bound or end-to-end assembly.

## Next questions at Q200 through Q203

21 December, 146675c with direct drafts. **Unrestricted B open.**
The whole-word transfer still needs to win every reached
rival contest or meet the separate supply in another
transfer. No new assumption is used.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q199 trajectories | reviewed conditional transfer | fixed process and event budgets | [audit and change of law](constructive-resume/chains-checkpoint.md) | role 2 checked proof, not scripts | account for law change, do not store the full path in one state
Q200 repeated reads | author algorithm | small bags jointly covering past reads | [proof](advice-factors.md), [check](advice-factors-results.json) | coordinator tested marginals, role 2 uses this in the two-letter game | choose useful reads
Q201 linear advice | author transfer | bounded features and coefficients, more trials | [proof](linear-advice.md), [check](linear-advice-results.json) | role 2 review requested | no restrictions on overlaps of small gate sets, but need useful decisions
Q202 sample selectors | author algorithm | bounded samples and measured score variations | [proof](sample-selectors.md), [check](sample-selectors-results.json) | role 1 review requested | improve the error for one parity under the reached weights
Q203 address fit | author algorithm and identities | tested memory and partition family | [proof](address-fit.md), [check](address-fit-results.json) | role 2 review requested | use both terms of (203.5) on stalls, or exploit (203.6)
Role 1 one parity | conditional transfer | win any one of the separately weighted parity contests each time | [code](discovery-resume/one-parity.md), [common game](discovery-resume/common-parity-game.md) | coordinator inspected the cell directions, simultaneous union estimate, cross-group check and shared residual objective; full audit pending | solve a single account without specifying it beforehand
Role 2 grouped states | author tests | small measured losses or matrix domination | [blocks](constructive-resume/block-frames.md), [routing](constructive-resume/state-couplings.md) | coordinator inspected block mass and (R4)-(R7) | control the pooling error of changing state assignments
Role 2 tape tests | author algorithm | bounded bag scopes | [two-letter](constructive-resume/two-letter.md) | coordinator inspected (T1)-(T4) and the extraction rule; full audit pending | handle repeated enlargements, not just one

1. **Lookups.** Q200 can reserve all h gates in a
   hypothetical assignment and repeatedly query small
   overlapping parts. The computation sums over assignments,
   never reads a true spelling. Q201 instead keeps a matrix
   of errors against linear features. Its trial bound may
   be polynomial in N rather than n. This allows arbitrary
   overlap of queries on O(n/log n) gate positions and
   even dense linear probability measurements. It is the
   last-layer cap, not the larger interior caps, that
   bounds total terminal mass in the word extraction.
2. **A parity of our choice.** Role 1 has a new reduction:
   the next weak vote may concern any one nonzero parity,
   each with its own weight law. Finishing an account gives
   an exact bit. Nonparallel affine cells and multiple
   independent output changes permit decoding almost
   everywhere even when the forms are chosen after seeing
   the changes. One cannot keep the same bit by simply
   undoing a linear output chart. The account requirement
   remains on every requested transformed short source.
3. **Choosing after pricing.** Q202 supplies selectors for
   the current candidates, using one hidden bit per sampled
   parity coordinate. The proof may choose a panel after
   all prices are seen because all its possibilities were
   present at the outset. The estimates use the real
   history, not independence of the prices from the panels.
   On individual graphs only a constant number of whole
   labels can be enumerated this way.
4. **Next: a direct likelihood search.** Q203 conditions
   an actual public word policy on hitting P(x), separately
   for each input x. It fits the conditional letter tables
   back to a policy which does not know x. The cost of this
   operation is a sum of conditional mutual informations.
   Below ln(128/65) nats the true image beats any reached
   rival by the Q198 margin. The fit improves the average
   log likelihood, with bounded iteration and precision,
   or gives the measured inequality (203.5). Partitioning
   paths by intermediate observations can refund some
   cost even at a stall. Neither a fixed point nor a
   successful fit for one weight law settles the goal.
   A useful next test is to exploit the special structure
   of a stalled posterior, potentially using the new tape
   tests or choosing a different parity.

From the root on 146675c plus drafts, Python 3.14.4,
standard library and deterministic choices:

```sh
python3 -B experiments/20261219-xio-direct/check_advice_factors.py
python3 -B experiments/20261219-xio-direct/check_linear_advice.py
python3 -B experiments/20261219-xio-direct/check_sample_selectors.py
python3 -B experiments/20261219-xio-direct/check_address_fit.py
```

All four matched their records byte for byte. The first
three use exact arithmetic. The fourth uses exact
probabilities and numerical log checks to 1e-10. These
are finite tests, not coverage proofs.

## Next questions at Q204 and Q205

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new clean search problem has **no circuit description or
labels in its input**. The implication is constructive and
statistical, without a new assumption. No solution of the
matching search for arbitrary promised panels or every needed
law has been found.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q204 one common weight | internally reviewed transfer | any block parity at the reached common input weights, (204.1) | [proof](common-weight.md), [check](common-weight-results.json) | [role 1](discovery-resume/q204-audit.md), [role 2](constructive-resume/common-weight-checkpoint.md) | replace the parity by a balanced bucket split
Q205 one pair per bucket | internally reviewed transfer | compact matching solver on this panel law at each reached call | [proof](unlabeled-pairs.md), [check](unlabeled-pairs-results.json) | [role 2](constructive-resume/unlabeled-checkpoint.md), probability clarification incorporated | use if only this promise is available
Q205 two classes | conditional transfer | matching search on the two-class draws, parameters (F1) | [role 1 proof](discovery-resume/two-fiber.md), [check](two-fiber-results.json) | coordinator inspected centering, dependent rounding, random pairings, orientation, clipping and route budget, and independently checked finite identities | preferred for worst-case search
Role 1 common game | conditional alternatives | availability of signs on all required residuals or capped accounts | [residuals](discovery-resume/residual-accounts.md), [caps](discovery-resume/capped-parity.md), [entropy panels](discovery-resume/entropy-panels.md) | Q202 internally reviewed there; full alternatives not independently audited | do not confuse the larger shear length with polynomial sources
Role 2 Q203 | author algorithm | usable mixture direction or successful extraction | [audit](constructive-resume/address-checkpoint.md), [mixtures](constructive-resume/address-mixture.md) | coordinator inspected (M1)-(M4), not full certificate | seek a new direction at the separator
Role 2 Q204 | author algorithm | weighted coverage of two-bit exclusions | [proof](constructive-resume/common-exclusion.md) | coordinator inspected the three-character average, borrowing and leaf-span calculation | insufficient for arbitrary tables

1. **Start with the two-class task.** J disjoint unordered
   pairs of n-bit inputs are all that the algorithm gets.
   A polynomial-length positive reversible word has an output
   bit constant within each pair, with half the pairs of each
   bit. Seek *any* sufficiently short sign H with positive
   mean product within pairs **minus its squared mean** on
   the 2J points. Or use a different task: a promised short
   bit opposite on every pair. Seek a short sign with mean
   pair product <=-tau. This just asks to separate at least
   (1+tau)/2 of the pairs. No labels or original word are
   provided. All successes must have bounded poly(N) cost
   and probability at least an inverse polynomial in N.
2. **Why this is useful.** Generate each panel from the
   current distribution by drawing disjoint samples in the
   two true classes of a single output bit. Randomly pair
   within classes (or across them for the second task).
   The limiting centered score is the square of half the
   difference between the two conditional means. Uniform
   concentration over the possible short descriptions
   makes a successful answer usable after seeing the panel.
   Orient the resulting vote by the table. The boosting,
   two-orientation scans and fixed padding use the original
   polynomial promise; there is no need for Q112 on this
   route. As one concrete choice, J=2^floor(63n/64),
   L=2^floor(n/64), tau=2^(-ceil(15n/32)), alpha=1/256,
   nu=1/128 satisfy (F1) with slack. Q185 then gives
   epsilon=1/5120000. These are sufficient parameters,
   not a claimed algorithm or a necessary threshold.
3. **Different distributions.** Q204 uses contests against
   q-subsets of rivals and one weight per input, rather
   than one per parity. It obtains a constant list with
   a cheap membership test. Q205 makes all balanced cuts
   of a smaller exposed block eligible simultaneously
   by dispersing the off-diagonal rival mass. This permits
   one pair per bucket. A solver guaranteed only on those
   draws need not work on the two-class draws. Conversely,
   for an arbitrary promised matching solver the two-class
   route has much better constants and avoids list removal.
4. **Next work.** Focus on actually finding a short sign,
   including the opposite-pair formulation. Exploit that
   there is a *single* short circuit satisfying all the
   structured constraints. A good score of an unrestricted
   coloring is not progress unless the printed length and
   the search price are paid. No statement about other
   security assumptions follows from these reductions.

From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness:

```sh
python3 -B experiments/20261219-xio-direct/check_common_weight.py
python3 -B experiments/20261219-xio-direct/check_unlabeled_pairs.py
python3 -B experiments/20261219-xio-direct/check_two_fiber.py
```

All three matched their JSON records byte for byte. The last
check independently enumerates the rounding distribution for
three inclusion vectors, 1,280 finite exponential moment
inequalities, and the within-class correction and cross-class
product identities for J=2,4,6. The other finite examples and
limits are in Q204 and Q205. None tests an unrestricted learner.

## Next questions at Q206

21 December, 146675c with direct drafts. **Unrestricted B open.**
We now have search algorithms on the unlabeled pairs; none has
a proof of the required success probability. Keep the two
panel laws and the scores separate. No new assumption.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q206 corrected tests | author search and quantitative alternative | (206.7), measured decrease, or actual score exit on enough two-class draws | [proof](corrected-tests.md), [check](corrected-tests-results.json) | role 2 audit requested, coordinator checked finite identities | seek a useful compact proposal modulo the old zero space
Role 1 path-dependent readout | author search | feasible score (G2) | [Gram](discovery-resume/path-gram.md) | coordinator inspected equal diagonals, conditional ratio and rounding with repeated labels; full audit pending | account for the response chosen on the selected path
Role 1 moving readout | author search | reach the ratio from a public start on enough actual draws | [pencil](discovery-resume/opposite-pencil.md) | coordinator inspected (O1)-(O5) and the global width-one witness; full audit pending | seek global progress, not just stationarity on windows
Role 2 pair closure | author search | sufficient coverage in an affordable dictionary | [closure](constructive-resume/unlabeled-closure.md) | coordinator inspected the pairing calculation, sampled constraints and basis/pivot limits; full audit pending | pay the rank after panel restriction and the actual gate cost

1. **Opposite pairs.** A compact candidate circuit gives a
   sign H. The centered score in Q206 is the squared mean
   of H on all panel points *minus* the mean product across
   the pairs. For pairs from opposite sides of the target
   bit this concentrates near the square of half the class
   mean difference. Thus a large **absolute** score on the
   actual draws gives a usable vote, checked against the
   table. Neither a contribution with the wrong sign on
   arbitrary panels nor score on the other panel law can
   be substituted here.
2. **Preserve rare exact answers.** The Q206 search represents
   tests on all possible gate sequences. Subtract functions
   that vanish whenever every pair is separated. A fresh
   proposal is judged **after** this subtraction. Reserve
   enough powers for one further multiplication of the
   subtraction itself. There is no need to store the larger
   corrected function as a new generator. For any fixed
   inverse-polynomial correlation target, a sufficiently
   large fixed power gives a bounded polynomial progress
   calculation. The target function and the cost change
   with the power. The remaining problem is actually
   finding correlated tests on every reached residual.
3. **Other searches.** The Gram calculation can choose a
   different table of responses on every word; its rounding
   pays for repeated bank labels. The pencil uses a
   different objective, with a penalty on the mean, and
   changes whole intervals of its fitted representation.
   A width-one solution with ratio 1/2 is known to exist
   because of the promised word. Its unknown coefficients
   are not an initialization. On the original same-bit
   panel task, the closure calculation uses only visible
   binary feature differences, can sample constraints, and
   pays for a whole pivot set only once. The general
   full-word basis need not be affordable.
4. **Next.** Try to turn the freedom to add old zero
   functions into changes of representation that activate
   paths not reached by local fitting. Retain the actual
   path test and all costs. A statement that a short
   solution has some representation is already available.

From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness:

```sh
python3 -B experiments/20261219-xio-direct/check_corrected_tests.py
```

The output matched its JSON byte for byte. Of 72 individual
site tests, the normalized overlap improved in 40. An additional
3,073-path score-law fixture exercises the progress branch
with one rare exact answer. These check arithmetic, not
general coverage.

## Next questions at Q207 and Q208

21 December, 146675c with direct drafts. **Unrestricted B open.**
We can now pay for a group of selected tests together, even
when none of them gives sufficient decrease on its own.
What matters in the current sufficient condition is the number
of large independent directions plus a sum of the small ones.
No new assumption.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q206 Sections 1-3 | internally reviewed conditional search and transfer | usable histories of the opposite-panel law | [role 2 audit](constructive-resume/corrected-checkpoint.md) | checked the separate event estimates, reserve and gain, no blocking error at this scope | do not apply the pair independence calculation to arbitrary panels
Q207 joint fit | author search and sufficient bound | positive (207.4) or other exit | [proof](batch-lift.md), [check](batch-lift-results.json) | coordinator exact checks on paths and a separate cancellation fixture; no independent proof audit | avoid charging variation in directions already paid
Q208 selecting tests | author search and conditional transfer | capped spectral sum (208.1) affordable on actual histories or other exit | [proof](batch-deflation.md), [check](batch-deflation-results.json) | coordinator exact enumeration on synthetic vector laws; no independent proof audit | seek a bound using the structure of the original path actions or a different approach
Role 1 correction | author search | sufficient retention on a sweep | [checkpoint](discovery-resume/overflow-checkpoint.md), [refit](discovery-resume/overflow-refit.md) | coordinator inspected (Z1)-(Z7) including reduction to QF and rank accounting | the full suffix may be refit but cannot be kept for free
Role 2 correction | author search | sufficient joint correlation or exit | [cuts](constructive-resume/corrected-cuts.md), [lift](constructive-resume/corrected-lift.md) | coordinator inspected the reserve kernel, the shifted projection and (L1)-(L4); full audit pending | account for the component escaping the old span with its actual sign

1. **New proposal.** Use the Q206 residual Y. Unless Y already
   gives a literal sign via the score test, T Y is well aligned
   with Y for T=(Id-P_I)(1-S). Any new raw test g supplies the
   direction T g for *actual energy decrease*. Do not store T Y.
   There is an explicit product-atom expansion with mean T Y.
   It works even for large rational coefficients in Y, with a
   small fixed precision in the stored tests. The coefficients
   used to choose the next tests are temporary.
2. **Choosing them.** Q207 uses one signed quadratic fit for
   independent or coordinated proposals, followed by conditional
   choice of actual raw tests. Q208 first selects tests to
   account for directions of large variation. The proof uses
   Gram determinants of high order but the algorithm needs
   only one- and two-string sums. If the second-moment operator
   has eigenvalues l_i, the sufficient budget is

       q >= sum_i min(1,l_i/||Y||^2).

   Only O(q log(2q)) realizations need to be kept for a constant
   fractional decrease. No eigenspace or solution need be known.
   A failed random trial is not a proof of a large capped sum.
3. **Fixed budget.** At k=1, and with an exit on Y itself
   included, this suffices in O(h log |G|) accepted updates
   on a promised wire. The auxiliary power budgets need not
   grow at each update. It is not legitimate to infer the
   displayed bound from the width of an individual atom or
   to choose q retroactively from histories using that q.
4. **Next.** Seek an actual coverage proof or a different
   construction. In particular consider whether the proposal
   can treat shared transitions of the same gate on different
   addresses together, instead of treating distinct internal
   paths as independent costs. A generic product expansion can
   have large errors in very many directions. Improving the
   constant 1/8 would not address the missing step.

From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness in the checks:

```sh
python3 -B experiments/20261219-xio-direct/check_batch_lift.py
python3 -B experiments/20261219-xio-direct/check_batch_deflation.py
```

Both matched their JSON output byte for byte. The first
compares the grid proposal and batch moments on actual
two-slot paths and checks both individual and combined gains
on a distinct score-law fixture. The second checks (208.4)
on vector laws, including a zero column and rank exhaustion.
No inference about the frequency of good histories follows.

## Next questions at Q209

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new search uses the full table and aims to recover an
ordinary description. It does not need any receipt of the
original spelling. No new premise.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q209 one reference | unconditional normal form, author scope | original class, n>=4 | [proof](anchor-checksum.md), [check](anchor-checksum-results.json) | coordinator four-wire verification, role 1 review requested | exploit the freedom in choosing a control sequence
Q209 soft decoding | author recovery and conditional transfer | (209.5) or (209.6) for one common solution | [proof](anchor-checksum.md) | finite interpolation and repeated-root check, audit requested | get actual signal, not just small computational width
Role 1 resetting | author search and isolation | adequate joint probability of extendible traces | [reset](discovery-resume/trace-reset.md) | coordinator checked the single-letter contraction and terminal entropy argument | isolation given the trajectories is not a way of obtaining them
Role 2 shared products | partial author construction | auxiliary changes not accounted for | [two-axis rule](constructive-resume/product-reservoir.md) | coordinator checked (5)-(8) and requested correction of a false linearity claim, now corrected | seek a whole-output proof, not a premise about the missing changes

1. **One reference in a new alphabet.** Interleave a
   public fixed list of mandatory Toffolis with unknown XOR
   translations. This includes every source for the public
   polynomial bound. For a prescribed input x and its known
   output P(x), every list of intermediate reference points
   determines exactly one such program. Only two bits of
   each intermediate point matter for the other inputs.
   The search is over four choices at each time, with no
   global syntax restrictions. Changing reference is an
   invertible change of those choices computed with n bits
   of state. This is different from role 1's result on the
   original alphabet, where logarithmically many complete
   trajectories suffice for isolation.
2. **Checksum queries.** Write the control bits as coefficients
   of a binary polynomial evaluated over a larger field.
   Small lists containing the correct evaluation at an
   inverse-polynomial fraction of points suffice, with the
   field size chosen as in Section 4. Section 5 even allows
   unsigned projections onto a different space of answers
   at every field point. The proof uses integer multiplicities.
   We can afford all the queries internally and only print
   a fully checked program. The common-solution requirement
   matters. One way to name a particular solution uses small
   additive costs and a unique minimum among true programs,
   not an assertion that the minimum can be found.
3. **Next for discovery.** Determine whether the subspaces
   in (209.8) can capture a control string at the required
   rate. A fixed number of simultaneous tracks with a random
   parity of the controls is affordable. A low-width test
   does not itself give correlation. The role 1 audit and
   subsequent search should be checked here.
4. **Separate conditional proof.** Role 2 now has exact
   equality of the normalized rows in the fully populated
   middle. Normalization is a deterministic function of
   the public coefficient map, not an additive operation.
   The two-axis rule keeps the *sum* of fresh products as a
   public field, which must be included in the comparison.
   Adding the independent pad pays for the preparatory
   changes but leaves that pad in the middle difference.
   Neither version yet gives full comparison.

From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness:

```sh
python3 -B experiments/20261219-xio-direct/check_anchor_checksum.py
```

The output matched its JSON record. The field implementation
and kernel solver are from check_row_curves.py. The checks
include 7,680 reference changes, 4,096 histogram bins and
recovery in the six-control-bit test. No asymptotic coverage
or cryptographic claim follows from those checks.

## Next questions at Q210

21 December, 146675c with direct drafts. **Unrestricted B open.**
Only public table synthesis and the positive proof are in scope;
no new premise. The first open question is production of useful
responses, not decoding a set of responses with good coverage.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q209 one reference and weighted root lists | internally reviewed | effective responses for the algorithm | [Q209](anchor-checksum.md) | [audit](discovery-resume/q209-audit.md), effective arithmetic clarified | no coverage guarantee
Q210 unrelated pairs | internally reviewed decoder and conditional transfer | joint mass (210.4) for the transfer only | [Q210](relative-traces.md), [check](relative-traces-results.json) | [audit](discovery-resume/q210-audit.md), coordinator direct enumeration | supply the differences using the full endpoint
Removing repeated switches and two-ended affine search | author result | low relative codimension for full search | [checkpoint](discovery-resume/gauge-rows-checkpoint.md), [proof](discovery-resume/gauge-rows.md) | coordinator checked switch cancellation and isotropic dimension count | try meeting from both ends on differences
Single-checksum comparison | separate partial construction | see Q209; no estimate for (9) | [role 2](constructive-resume/product-reservoir.md) Section 7 | coordinator checked the single-column subtraction | the extra independent pad still prevents middle equality

1. **Differences.** At each pair (x,y) ask only for the XOR
   of the two target-change sequences. Track x by the actual
   choices so far and the XOR by the proposed sequence. This
   makes the next letter a two-variable linear solve at each
   slot. One can use unrelated pairs, even with no intersecting
   addresses. A rank deficit of one costs one fair guess and
   no extra track. The product-response variant cancels signs
   depending on both field and parity arguments.
2. **Accounting.** The exact probability credits every solution,
   even when their requested sequences agree on some pairs.
   It charges the rank deficit under the pair law reweighted by
   true proposals, not independent uniform addresses. In the
   latter law logarithmically many pairs suffice for full rank;
   after reweighting, a bank with nonzero signal could be
   confined to the same half of a necessary split. See (210.7)
   and the explicit second-moment identity after it.
3. **Moving forward.** For the unconditional route remove the
   switch cancellations before taking votes. Role 1 has a
   two-sided affine search that does not pay separately for
   each input. A rank-r stalled quadratic has an r-dimensional
   row space. When affine on a smaller proposed flat, at least
   r/2 of those forms vanish on its directions; this pays for
   branching on a basis without knowing the flat. Relative
   codimension O(n) suffices; no universal bound is known.
   Try to actually produce proposals, not only count possible
   choices if supplied. For the other route the goal is a
   whole joint comparison, including the actual checksum.
   Small read error alone is insufficient.

From the root on 146675c plus drafts, Python 3.14.4, standard
library, no random draws, both reruns matched the JSON records:

```sh
python3 -B experiments/20261219-xio-direct/check_anchor_checksum.py
python3 -B experiments/20261219-xio-direct/check_relative_traces.py
```

The latter checks 100 proposal combinations on a four-wire
schedule with two solutions, 12 successful disjoint full-rank
combinations and all nine crossings under 4096 field-mask
pairs. These finite checks concern the decoder and arithmetic,
not asymptotic coverage.

## Next questions at Q211

21 December, 146675c with direct drafts. **Unrestricted B open.**
New unconditional search on the whole endpoint table. No new
cryptographic premise. The remaining requirement for this route
is to keep the number of unmerged actions polynomial, not to
bound the number of successful games or available settings.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
End blocks and finite relabeling game | role 1 construction | public lists and frontier cap | [checkpoint](discovery-resume/pair-transport-checkpoint.md), [proof](discovery-resume/pair-transport.md) | coordinator checked (P1),(P5),(P6) orientation | use exact endpoint-specific tests
Q211 implicit replacements | internally reviewed Sections 1-4 | 2-group at terminal, or a translate | [proof](binary-transport.md), [code](binary_transport.py) | [audit](discovery-resume/q211-audit.md), [arithmetic](binary-transport-results.json) | no explicit list bound at intermediate cuts
Q211 constrained trees | author proof, Section 5 | binary choices and polynomial-state necessary tests | [proof](binary-transport.md), [reference](check_binary_transport.py) | exhaustive four-point games, later than audit | exploit public constraints on accepted words
Coarse product panels | role 2 partial proof | same ordinary comparison terms as Q209 | [checkpoint](constructive-resume/one-column-checkpoint.md), [proof](constructive-resume/coarse-products.md) | coordinator checked the interval translation and the factor signs | still no exact representation at the compared law

1. **Merge across both ends.** Grow an interval of actual
   choices, putting the required inverse table between the
   suffix and prefix of the complement. Winning pairs can
   transform one exterior action into another. Work on
   inverse graphs of the interval. Use a single punctured
   graph per node, not one per neighbor, to compose without
   accumulating losses inside the same layer. Exact repair
   is paid on the original wires at the end. Section 2 gives
   the 2-group operations, following Luks 1982, Section 2.2,
   with the required hypotheses and coset argument.
2. **Restrict on the actual table.** Accept only outside
   continuations meeting public observations. Tree matching
   uses a bijection of children and a coset between any two
   states. The trees may be exponentially bigger than their
   decision graphs. In the example of Section 5 just two
   observations permit a new match unavailable for *any*
   terminal offset in the all-raw game. A prefix over two
   passes of commuting monomials illustrates why many
   implicit replacements and few live branches are
   different issues. No arbitrary-schedule bound follows.
3. **Next.** Seek a construction that permits many matches
   *or* forces high rejection on the very same table. Try
   observing a small number of adaptively selected records in
   each local test rather than demanding one global probe set.
   For a positive error budget watch the family-compatibility
   condition in Section 5; a probe that can discard the only
   approximate completion is unsound. On the other route,
   obtaining a small-rank discrepancy at a single slot with
   a proved comparison is already possible; do not treat it
   as the required exact aggregate coefficient.

Deterministic from the root, Python 3.14.4, standard library,
146675c plus drafts:

```sh
python3 -B experiments/20261219-xio-direct/check_binary_transport.py
```

The rerun matched the recorded output. It includes 512
colorings, 375 binary and 28 other coset games, 148
restricted-tree comparisons, 24 exact four-point targets
and 54 n-wire triple constructions. These are arithmetic
and program checks, not a general frontier estimate.

## Next questions at Q212

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new search uses only the permutation table. It groups
many circuit choices together, including choices that have to
change jointly. All successful deterministic compilations
from the table give literal equality of words. No new premise.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q212 coupled block constraints | author proof, audit requested | public 2-group blocks, bounded interfaces for efficient passes | [proof](coupled-blocks.md), [implementation](coupled_blocks.py) | [finite reference](check_coupled_blocks.py), [records](coupled-blocks-results.json) | find a realization when constraints stop shrinking
Q212 processing order | author proof | fixed interval bound b and tuple degree d, polynomial width cap | [Sections 5-7](coupled-blocks.md) | nested six-block reference; proof not independently certified | re-evaluate after each forced change
Filtered tree resets | role 1 construction | polynomial caps on reached orbit states | [checkpoint](discovery-resume/filtered-tree-checkpoint.md), [proof](discovery-resume/filtered-reset.md) | coordinator inspected the inverse graph update; full audit pending | look for a schedule that controls successive tests

The target is not a fast implementation of one more filter.
The central question is whether we can construct a witness
without exploring too many alternatives once forced choices
run out. Even a polynomial number of strict restrictions per
branch need not suffice. The parallel constructive proof still
needs exact representation and comparison on the same small
output. No excluded hypothesis was adopted.

Both commands in Q212 Section 8 matched the recorded JSON,
including after balancing the orbit recursion in
[binary_transport.py](binary_transport.py). The case with
automatic ordering has peak interface width 2 versus 8;
this measures states only, not running time.

## Next questions at Q213

21 December, 146675c with direct drafts. **Unrestricted B open.**

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q212 coupled constraints | internally reviewed at scope | no node bound | [audit](discovery-resume/q212-audit.md) | read by role 1; coordinator reran both checks | do not infer general synthesis from width
Q213 whole-candidate checks vs row probes | author proof | yes/no checker model only for the lower bound | [separation](checker-vs-table.md) | coordinator spot checks below, no independent audit | exploit individual rows, not just whole-word verification
Coupled assignments | role 1 draft | charges in linked note | [checkpoint](discovery-resume/assignment-sets-checkpoint.md), [sets](discovery-resume/assignment-sets.md), [release](discovery-resume/assignment-release.md) | coordinator review pending | inspect the number of retained partial assignment sets

For Q213 we need information from the table rather than just a
faster verification search. The separation even holds for repairable
approximations. For the bisection arithmetic, enumerate all k-subsets
of degree-d monomials on m variables, and every starting point
where their XOR is one. Order bits least significant first,
choose the floor midpoint and keep the endpoints with values 0,1.
For (m,d,k)=(4,2,3),(5,3,2),(5,4,3) all 120,210,40 descents
respectively recover an actual term, including seven nonmonotone
prefix stages in the first case. These check the algebraic step,
not the asymptotic rates. No quantum generation model is assumed.

## Next questions at Q214

21 December, 146675c with direct drafts. **Unrestricted B open.**
The user clarified that one-wayness is a possible obstruction to
the table-only strategy. Prioritize a constructive proof using
the supplied spelling. No new cryptographic premise for B.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Table-only scope | conditional observation | low-depth PRF at full-table scale | [proof](table-only-scope.md) | direct count, not a result on raw uniform gate lists | use the actual spelling
Q214 pair votes | conditional transfer, author scope | productive paired sections or verified votes | [proof](paired-sections.md) | arithmetic and literal audit pending | adapt to compared lists from the short spelling
Ordinary menus | role 1 conditional rate | polynomial lists for ordinary sources | [checkpoint](discovery-resume/menu-reset-checkpoint.md), [proof](discovery-resume/menu-reset.md) | coordinator inspected loading and density factors | retain the spelling-based interface, not a fixed saving yet
Independent slice assembly | role 2 draft | see linked obligations | [checkpoint](constructive-resume/slice-assembly-checkpoint.md), [assembly](constructive-resume/slice-assembly.md), [panels](constructive-resume/panel-tree.md) | review pending | check the positive construction

## Next questions at Q215

21 December, 146675c with direct drafts. **Unrestricted B open.**
Retire general table-only synthesis as a primary route: see
[scope and user clarification](table-only-scope.md). Every new
issuer can use R privately, including all its individual gates.
Use P for verification, choice of public parameters and decoding,
not as the only evidence that a short description exists.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q215 | conditional compiler transfer | a compared spelling-based random proposal with (215.1), or the two split supplies | [proof](xor-slice.md), [check](check_xor_slice.py), [data](xor-slice-results.json) | [checkpoint](discovery-resume/xor-slice-checkpoint.md), [review](discovery-resume/xor-slice-audit.md) of probability and cost; exact Q134 version of Section 6 supersedes F3 | construct an issuer, not a reconstruction algorithm
Scalar alternative | conditional transfer | original compared cover AND correlated XOR vote | [review Section 4](discovery-resume/xor-slice-audit.md) | coordinator checked fair switch when the parity separates and cancellation of blanks | focus on actual publication
Selected examples | role 1 conditional | original cover plus one compared specialized test from fitted examples | [checkpoint](discovery-resume/selected-pack-checkpoint.md), [proof](discovery-resume/selected-pack.md), [earlier count](discovery-resume/menu-price-check.md) | not a solution from ordinary polynomial-source menus | alternative if selected examples can be issued
BP priorities | role 2 conditional | five-stream publication and outer transfer | [note](constructive-resume/inside-priorities.md) | full dependencies not recertified | first publisher still open

Q215 does not use any new cryptographic hypothesis. The compiler
uses a small power of N copies of **one** spelling for the check;
these are not polynomially many in n. Q215 Section 6 calibrates
the task by a converse, not an available oracle for the forward
direction. A new search should construct the compared data from R.
Do not infer comparison from accurate printed answers alone.

## Next questions at Q216

21 December, 146675c with direct drafts. **Unrestricted B open.**
The general table-only approach is retired. Continue with the
actual private word. Each result here is an internal checkpoint.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q216 compact carry correction | partial forward construction | Q164-165; missing (216.4) or equivalent joint change | [proof](carry-slice.md), [check](check_carry_slice.py), [data](carry-slice-results.json) | exhaustive forward identities at the given small parameters, review requested | no carry table may be printed by an inactive change using unavailable tapes
Q215 | conditional transfer | joint uniform seed proposal or split guarantees | [proof](xor-slice.md), [review](discovery-resume/xor-slice-audit.md) | review checked exact Q134 implementation and converse | distinguish fixed-seed exceptions from the averaged threshold in Section 6
Alternative check | role 1 conditional | cover plus a compared check | [paired walk](discovery-resume/pair-walk.md) | coordinator inspected affine injection and pair averaging | not a cover construction
Adaptive accumulator | role 2 conditional | reusable polynomial-source covers | [checkpoint](constructive-resume/adaptive-xor-checkpoint.md), [proof](constructive-resume/adaptive-xor.md) | checked uniform-mask agreement formula | delta must be O(t/K) for twice blind by this bound; inverse polynomial in n is not enough
Spelling-based affine resampling | role 1 proposal | missing polynomial comparison for every initialization | [checkpoint](discovery-resume/line-issuer-checkpoint.md), [algorithm](discovery-resume/line-issuer.md) | coordinator inspected partitions and common cuts | seek quantitative comparison; positivity and reversibility do not imply it

## Next questions at Q217

21 December, 146675c with direct drafts. **Unrestricted B open.**
Previous Q216 is progress on the middle change, not a proof of
the remaining coverage. Both current routes keep the private
input spelling. The local resampler is on conditional triples,
not on the old identity bridges.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q217 repeatable wrapping | unconditional candidate, path and amplification; conditional B | root TV <=N^(-c) at a polynomial time | [proof](marker-bath.md), [check](check_marker_bath.py), [data](marker-bath-results.json) | independently found spatial path on a related alphabet; 462708 adjacent edits checked | seek a quantitative root comparison or improved construction
Q217 two sufficient routes | conditional | small random-action entropy or gap on the reached components | [Sections 4-5](marker-bath.md), [October comparison](../20261015-134144-parallel-hurwitz-layers/proof.md) | matching proof rederived for the line | do not confuse entropy of one state with that of the transformation
Role 1 spatial issuer | conditional | polynomial comparison via local quadratic forms not shown | [checkpoint](discovery-resume/spatial-issuer-checkpoint.md), [proof](discovery-resume/spatial-issuer.md) | coordinator inspected layer criterion and assembly | check whether the sufficient inequalities can hold
Q216 | partial | Q164-Q165 and missing product certificate | [review](constructive-resume/carry-checkpoint.md) | role 2 verified the low-precision identities and costs | moving-bank identity still needs compression of the jointly printed arrays

## Next questions at Q220

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new paths use the supplied spelling. Their length can be
far smaller than the time to distribute mass over their endpoints.
Do not conflate reachable sets, graph balls and output laws.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q218 adjacent edit lower bound | proved at internal scope | Q217 alphabet, n>=12 | [proof](rewrite-balls.md), [check](check_rewrite_balls.py), [data](rewrite-balls-results.json) | [role audit](discovery-resume/q218-audit.md) confirms all cases | distinguish raw and wrapped starts
Q219 local test | proved at author scope; global gap open | Q217 alphabet for exact angle, open line projections for longer criterion | [proof](marker-window.md), [check](check_marker_window.py), [data](marker-window-results.json) | exact local closure and 520 coefficient cases, no general audit | test longer windows only with a plausible route to uniformity
Role 1 nonadjacent pairs | unconditional path; rate conditional | repeatable binary templates | [proof](discovery-resume/arc-issuer.md), [moving path](discovery-resume/moving-bridge.md), [checkpoint](discovery-resume/moving-bridge-checkpoint.md) | Q220 rederives a shorter path | need mass transfer without guessing an entire second spelling
Q220 path and balls | proved at author scope | wrapped starts, two nonadjacent toggles per edit | [proof](arc-balls.md), [check](check_arc_balls.py), [data](arc-balls-results.json) | enumerated both move sets for five templates, 184 path edits | all-radii bound only for restricted arcs above threshold, random-radius bound for enlargement; neither samples a ball
Role 2 joint comparison | partial | earlier constructive transfers | [rounded checksum](constructive-resume/rounded-checksum.md) | role calculation, not independently reviewed | still need comparison on the jointly issued panels

## Next questions at Q223

21 December, 146675c with direct drafts. **Unrestricted B open.**
Q218-220 was progress: it separated space from time and gave the
shorter path. New work retires a particular rate test and constructs
a different way of issuing a common word. No new assumption.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q221 time and window decision | proved at internal scope | uniform Q217 line before printing | [proof](pair-speed.md) | [review](discovery-resume/q221-audit.md), PSD correction incorporated | do not extend Q219 testing on this pair alphabet
Q222 product closure | proved at internal scope; full sweep can exceed cap | bounded arity, growth charges K,D | [proof](product-closure.md), [implementation](product_closure.py), [check](check_product_closure.py), [data](product-closure-results.json) | [review](discovery-resume/q222-q223-audit.md), direct search over 120 starts | unframed all-mask sweep fails the size test, not comparison B
Q223 simultaneous coordinates | proved at internal scope; full width open | commuting generator cuts, production orbit bound needed for total price | [proof](frame-closure.md), [primitive](frame_orbits.py), [check](check_frame_orbits.py), [data](frame-orbits-results.json) | [review](discovery-resume/q222-q223-audit.md), direct enumeration of joint frame choices | remove the dependence on the number of oriented records; do not identify boundary changes independently
Role 1 block renewals | partial | common pivot or bounded continuation score | [two-name proposal](discovery-resume/two-name-refresh.md), [checkpoint](discovery-resume/two-name-checkpoint.md), [fan proposal](discovery-resume/fan-refresh.md), [checkpoint](discovery-resume/fan-refresh-checkpoint.md) | inspected two-name restrictions; no general score bound | seek comparison with the full marker
Role 2 paired changes | partial | earlier ordinary black-box premises, no new ones | [checkpoint](constructive-resume/program-tape-checkpoint.md), [proof](constructive-resume/one-axis-program.md), [joint change](constructive-resume/arc-panels.md) | coordinator inspected the two-axis remaining charges and full-address cost; no end-to-end audit | pay odd changes in compact panel representation, not just full-address paired changes

The next target is still the actual supplied spellings, not the
table-only discovery route. In the grammar, just adding edits to
the unframed full sweep cannot beat the example in Q222. Q223
collapses the example at initialization, but later production
orbits are the real cost. In the joint issuance direction, a
transition on **all** changed inputs with common right coefficients
has a shared high panel. The on-line trajectory realization pays
full price; making those coefficients and the changed address
factors compact is essential. No union bound on constant costs.

Both new check scripts reproduced their results byte for byte
with Python 3.14.4. The Q222 constructor and size calculation
also ran with instance(4, [elementary(4, 1)]*2000), start(0)
and cap 2 (12003 nodes, 8002 leaves, one initial word); this was
a stack-depth check, not saturation at that scale.

## Next questions at Q225

21 December, 146675c with direct drafts. **Unrestricted B open.**
Q221-223 was progress on rate limits and the new stored grammar.
The new bottleneck is specific to the minimal arc set. It must
not be applied to larger blocks, raw heat baths, or the compiled
word. The second direction has a shorter sufficient pair of
linear changes, but still needs one issuer handling both.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q224 strip interpolation | forward algebra and price reviewed, conditional transfer | fair lists and Q159-Q160 upward transfers; joint release missing | [proof](strip-interpolation.md), [check](check_strip_interpolation.py), [data](strip-interpolation-results.json) | [review](discovery-resume/q224-audit.md), 1800 full-rank cases | handle both end edits and the shared middle with one law
Q225 narrow transfer | proved at internal scope | specified ordered optional template and minimal mirror-plus-center graph | [proof](narrow-transfer.md), [check](check_narrow_transfer.py), [data](narrow-transfer-results.json) | [review](discovery-resume/q225-audit.md), complete two example circuits and bypass checks | preserve larger moves or replace the transfer; no rate conclusion for those
Role 1 projected frames | role draft | single-action orbit counts still unpaid | [checkpoint](discovery-resume/seam-projection-checkpoint.md), [projection](discovery-resume/seam-projection.md), [hulls](discovery-resume/seam-hulls.md) | coordinator review pending | seek a bound on remaining action orbits
Role 2 unit bank | role checkpoint | change of only one factor | [checkpoint](constructive-resume/unit-bank-checkpoint.md) | coordinator inspected integer remainder term | try the Q224 shared middle, with fixed opposite coefficients in each step

The new check scripts reproduced both JSON records with Python
3.14.4. No cryptographic security or hardness tests. No compiler
or proof has passed the full goal.

## Next questions at Q227

21 December, 146675c with direct drafts. **Unrestricted B open.**
The narrow-cut conclusion now includes arbitrary pairs on the Q226
template, and even larger subsets in a family. The sweep comparison
is a positive answer on that same example. It does not settle the
universal template or the raw heat bath. The reason for revisiting
the Q224 middle is the analogous count in Q227, not an assumption
about a compiler inheriting the slow mixing of any auxiliary chain.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q226 all arcs | proved at internal scope | specified binary template, uniform r-subset heat bath | [proof and targeted sweep](all-arcs-cut.md), [check](check_all_arcs_cut.py), [results](all-arcs-cut-results.json) | [review and independent direct sampler](discovery-resume/q226-audit.md); 131072 small lines, 1048576 targeted edits | not a lower bound for all moves or samplers
Q227 free strip coordinates | author proof, conditional comparison | Q224 good ranks and pricing, new single-bit and global comparisons still required | [proof](strip-pivots.md), [check](check_strip_pivots.py), [results](strip-pivots-results.json) | all 512 tables each of four dimension pairs; proof review pending | use the double annihilator, not a random simultaneous hit
Role 1 one strip | unconditional forward algebra, joint comparison missing | Q224 with right factors only | [checkpoint](discovery-resume/one-strip-checkpoint.md), [construction](discovery-resume/one-strip.md) | coordinator checked the conditional coupling and compared the two counts | removes K squared at expense of larger simultaneous constraint
Role 2 strip bank | constructive draft, partial comparison | ordinary premises in role note, Q179 and a common binary auxiliary not supplied in general | [construction and prices](constructive-resume/strip-bank.md) | coordinator inspected the two different auxiliary rules, no complete proof | pay the same binary field across both moves; do not identify the two rules

The new check scripts reproduced both JSON records with Python
3.14.4. No cryptographic security or hardness tests. No compiler
or proof has passed the full goal.

## Next questions at Q228

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new terminal task does not use a supplied inverse, a walk
or a table-only reconstruction. One nonlinear product of short
vectors at a time suffices, but the result must be published
jointly. It is not permissible to postulate the selected-key
comparison. There is still no pairing-free construction at the
stated price. The older upper transfers are conditional dependencies.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q227 coordinates | proved at internal scope, conditional transfer | joint ranks; whole output comparison missing | [proof](strip-pivots.md) | [review](discovery-resume/q227-audit.md) confirms the two annihilators and signed integration | both end edits can be eliminated on the paired quotient
Q228 selected questions | conditional transfer at internal scope, anchor alternative author argument | Q160 costs and upward transfers; one-message encoding with the specified joint view missing | [proof](selector-keys.md), [check](check_selector_keys.py), [data](selector-keys-results.json) | [audit](constructive-resume/selector-audit.md) of Sections 1-4, both readings checked on 262144 small designations | use the larger T per-address group budget; no FE assumption
Role 1 paired strips | forward quotient | Q227 good ranks, joint switch of paired inverses missing | [checkpoint](discovery-resume/paired-strips-checkpoint.md), [proof](discovery-resume/paired-strips.md) | coordinator checked P1-P8 incl. preservation of both actions | seek a publisher respecting the correlated motion
Role 1 group pivots | author construction, partial | shared extension, order comparison missing | [checkpoint](discovery-resume/group-pivots-checkpoint.md), [proof](discovery-resume/group-pivots.md) | coordinator inspected end criterion and cost; further review needed | respect actual shared setup
Role 2 low-rank perturbation | author draft, partial | local coupling estimates; global shifted projected product still open | [checkpoint](constructive-resume/one-strip-bank-checkpoint.md), [construction](constructive-resume/one-strip-bank.md) | coordinator inspected remaining middle law; rank estimate needs review | a common mask does not establish a single-row shift

The new check reproduced its JSON record with Python 3.14.4.
These are Boolean identities and counts, not tests of cryptographic
security. No compiler or proof has passed the full goal.

## Next questions at Q230

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new terminal task permits joint publication for an entire group.
The answers can be sampled first as independent uniform bits on
the distinct physical rows, but then the public matrix is conditional,
not independent. The private procedure can use every requested answer.
It cannot store every answer in the printed program. Keep the two
input laws and all companions explicit. The next issue is how to
publish the conditional data while preserving the address price,
not to postulate indistinguishability for this named comparison.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q226 overlay | unconditional author proof | stated optional template, r=2 for the fast walk, fixed p | [proof](hurwitz-overlay.md), [check](check_hurwitz_overlay.py), [data](hurwitz-overlay-results.json) | 32768 core vertices, 16896 in component, distance 5; 16 label transport cases | independent permutations do not remove the cut; a targeted transport with restoration does, on the very same component
Q229 projected inputs | conditional transfer at internal scope | ordinary binary decision premise, actual issuer missing | [proof](projected-switch.md), [check](check_projected_switch.py), [data](projected-switch-results.json) | [review](constructive-resume/projected-switch-audit.md) confirms joint public context and price, 401408 restoration checks | do not treat projected products as sparse
Role 2 alternative panels | author conditional transfer | ordinary binary decision premise | [initial version](constructive-resume/selector-panels.md), [context](constructive-resume/projected-switch-checkpoint.md), [fixed panels](constructive-resume/projected-lanes.md) | coordinator inspected conditional rectangular-matrix draw, different panel law | reduced issuer still missing
Role 1 single graph | author conditional transfer | selected-list law, no new ordinary premise | [checkpoint](discovery-resume/selector-graph-checkpoint.md), [proof](discovery-resume/selector-graph.md), [publisher](discovery-resume/selector-transport.md) | coordinator checked the conditional row count and reserve restoration in Q230 | exact local draw at excessive price, low-price mask fit open
Q230 independent headers | author conditional transfer | Q228 directly or Q229 projected input, full joint publication unproved | [proof](uniform-headers.md), [check](check_uniform_headers.py), [data](uniform-headers-results.json) | finite orbit counts, 903168 forward dictionary identities, 344064 restoration identities | try the whole-group version, Section 6
Role 1 grid | preliminary | joint physical slot convention | [checkpoint](discovery-resume/grid-headers-checkpoint.md) | incidence identity checked by expansion | full filter comparison still needed

Three new checks reproduced their JSON records with Python 3.14.4.
These are functional identities and counts, not tests of security.
The missing constructive comparison and the independent review of
the earlier conditional stack remain necessary.

## Next questions at Q234

21 December, 146675c with direct drafts. **Unrestricted B open.**
The most direct new option is [Q234](linear-deletion.md).
One linear record is set to zero in the comparison. Each row
gets a majority of affine votes. The destination's own votes
stay literally fixed and at most n out of 4n^2+1 votes change
at any other row, always by the *same* record. This proves an
exact read on a high-mass joint event. The printed coefficients
of all affected votes must still be compared, together with all
other fields. Do not equate exact majority agreement with a
description guarantee. A possible next operation is to normalize
the correlated changes jointly at their bucket sums, or to change
the common per-bucket representation under the allowed ordinary
inputs. Individual per-row publication gaps would need an actual
composition argument. Q231-Q233 are a separate route with two
sparse axes. Neither branch uses table-only reconstruction.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q226 overlay | proved at internal scope | stated binary template and prescribed scans, fixed p for fast bound | [proof](hurwitz-overlay.md) | [review](discovery-resume/hurwitz-overlay-audit.md) confirms the product kernel and scope | directed exchanges apply to this example only
Q231 available sparse tapes | conditional transfer at internal scope | ordinary binary decision input for omitted columns only, joint issuer missing | [proof](owned-errors.md), [check](check_owned_errors.py), [data](owned-errors-results.json) | [review](constructive-resume/owned-errors-audit.md) confirms group price and joint inputs | use actual sparse tapes on every available list
Q232 line decoder | forward result at internal scope | Q231 law, (232.3); literal comparison missing | [proof](line-syndromes.md), [check](check_line_syndromes.py), [data](line-syndromes-results.json) | [review](discovery-resume/q232-audit.md) confirms no hidden local interpolation, 125145 finite shifts | remove the local interpolators, pay for majority
Q233 invariant changes | author proof | Q232 event, arbitrary changes at up to n slots | [proof](flat-records.md), [check](check_flat_records.py), [data](flat-records-results.json) | 131072 finite slot reads, 784 bit transports | polynomial number of buckets, arbitrary-slot composition beyond the radius not established
Q234 linear deletion | author conditional transfer and forward issuer | one-sided ordinary input, comparison still missing | [proof](linear-deletion.md), [check](check_linear_deletion.py), [data](linear-deletion-results.json) | 2688 equally likely panel-frame pairs and 1088 literal coefficient comparisons | use direct affine votes; no reserve, selector or nonlinear input record required at reading
Role 1 marginal grid | partial construction | local refresh comparison missing | [two and three axes](discovery-resume/marginal-grid.md) | coordinator inspected middle identity and budget | common single-axis answer sums remove filters
Role 1 entrywise grid | partial construction | only fixed-direction equality | [checkpoint](discovery-resume/pointwise-grid-checkpoint.md), [proof](discovery-resume/pointwise-grid.md) | coordinator inspected rank qualification | no common choice of all directions in Real established
Role 2 arithmetic alias | author partial construction | stated ordinary inputs and private-generator changes | [checkpoint](constructive-resume/uniform-alias-checkpoint.md), [proof](constructive-resume/uniform-alias.md) | coordinator inspected middle and missing terms; not independently certified | common column possible in proof only
Role 2 row routing | author partial construction | Q231 sparse inputs, two end comparisons missing | [proof](constructive-resume/owned-routing.md) | coordinator checked (1)-(3) and pricing idea | use simultaneous sparsity; Q234 removes the selectors

Four new Python 3.14.4 checks reproduced their JSON outputs.
These are functional algebra checks, not security tests.
All 15 freeze-v2 entries reverified against the stated campaign
checkout. This is provenance, not proof of the earlier stack.

## Next questions at Q237

21 December, 146675c with direct drafts. **Unrestricted B open.**
The new [single-block target](one-block-law.md) has independent
uniform coefficients, one common uniform matrix, and iid noise
given by the parity of q independent biased bits per cell. All
data including the individual bits remain available to the
outside comparison. The issue is the law of the whole publication
when one coefficient is withheld, not agreement on answers.
At short height H the Boolean comparison budget is inverse
polynomial in H. [Q236](two-linear-laws.md) retains a constant
budget but needs a joint array. These are alternative sufficient
tasks, not assumptions. A concrete simplification to aim for
would be keeping the independent single-block input with a
constant base budget. Another is a positive common format for
the rare mask insertion of [Role 1](discovery-resume/collision-space.md)
using the improved prices and independent noise, not just
a count of where the two readings can differ.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q234 affine inputs | conditional transfer at internal scope | ordinary inputs as stated | [proof](linear-deletion.md) | [audit](constructive-resume/linear-deletion-audit.md) confirms the full context | Q235 and Q236 split the two dimensions
Q235 three scales | conditional transfer; price at author scope | ordinary binary decision input for two mask switches | [proof](scale-split.md), [check](check_scale_split.py), [data](scale-split-results.json) | [audit](constructive-resume/scale-split-audit.md) of Sections 1-4; 65536 tapes and 4096 cubic identities | local products no longer use K at each tile axis
Q236 two uniform laws | conditional transfer at internal scope | Q235 ordinary inputs and joint deletion procedures still required | [proof](two-linear-laws.md), [check](check_two_linear_laws.py), [data](two-linear-laws-results.json) | [audit](constructive-resume/two-linear-laws-audit.md); 180224 forward checks | two correlated calls use the identical small law, not independent samples
Q237 single block | conditional transfer at internal scope | Q234 and Q235 ordinary premises; one-block issuer absent | [proof](one-block-law.md), [check](check_one_block_law.py), [data](one-block-law-results.json) | [audit](discovery-resume/q237-audit.md) of actual orders; 2097152 forward checks | keep shared U; geometry variants in audit need upstream checks
Role 1 collision space | author partial construction | Q235 affine tasks, mask insertion missing | [checkpoint](discovery-resume/collision-space-checkpoint.md), [proof](discovery-resume/collision-space.md) | coordinator inspected tie identity and common shift | suppressing one generator globally remains open
Role 2 point shares | author partial construction | stated ordinary inputs, two publishers missing | [proof](constructive-resume/line-shares.md) | coordinator checked parity line and four-call sum, full review outstanding | iid on each axis need not give iid squares
Two pins (Q226 extension) | proved at internal scope for Sections 1-5 and exact threshold; Section 6 and final orientation schedule at author scope | fixed binary optional layout, specified conditional kernels | [proof](two-pins.md), [check](check_two_pins.py), [data](two-pins-results.json) | [review](discovery-resume/two-pins-audit.md), 131072 full lines; exact transitions 1/6 and 1/2 | near-total conditional redraw can preserve a cut, no conclusion for other interfaces

Four new Python 3.14.4 checks reproduced their JSON outputs.
These are functional algebra checks, not security tests.
All 15 freeze-v2 entries reverified against the stated campaign
checkout. This is provenance, not proof of the earlier stack.

## Next questions at Q240

21 December, 146675c with direct drafts. **Unrestricted B open.**
[Q238](shared-dictionary-cycle.md) replaces the entire previous
cycle stack between the existing top complete graph and a new
positive base. It bypasses Q159-Q160 and Q228-Q237 as input
transformations. Q237 asked for an inverse-polynomial error
at each short block. The new comparison is on one *full*
block, with constant error, at the cost of one quadratic term.
No claim that these tasks imply each other.

Start with [Q239](one-multiplexer.md). Either a joint deletion
procedure on noisy selectors, or one row printer for the two
lists there, would suffice under the remaining upper transfers.
Do not postulate indistinguishability of either call. The
first task hides one of T^2 records while the supplied answers
stay fixed; the second has no deleted input to the printer,
but changes a whole low-rank quadratic function. The group
and global budgets are different. [Q240](alternating-side.md)
gives an actual canonical positive format within one summand,
and the exact operation still needed to compare complements.
Use the known input forms, not recovery of any absent variable.
The independent upper dependencies in Q238 are still to be
verified if an issuer succeeds.

Claim | Status | Assumptions | Evidence | Independent check | Action
--- | --- | --- | --- | --- | ---
Q238 five-cube cycle | conditional transfer at internal scope | positive base open; ordinary decision input, existing top and outer transfers | [proof](shared-dictionary-cycle.md), [check](check_shared_dictionary_cycle.py), [data](shared-dictionary-cycle-results.json) | [audit](constructive-resume/q238-audit.md) confirms exact schedule and prices; 16777216 quartet identities and 3969 completed sets | keep shared public tables identical across rows and dual edge aliases
Role 2 alternate cycle | conditional transfer, author scope | altered dimensions near terminal, no base comparison | [checkpoint](constructive-resume/cube-cycle-checkpoint.md), [proof](constructive-resume/cube-cycle.md) | coordinator inspected cap and list exponents | do not use rank-three cap in main schedule
Role 1 common dictionary | conditional reduction at internal scope for shears | Q238 law; simultaneous iid over all I not required | [checkpoint](discovery-resume/terminal-frame-checkpoint.md), [GL proof](discovery-resume/terminal-frame.md), [shears](discovery-resume/terminal-shears.md) | coordinator inspected conditional completion, [review](constructive-resume/q239-audit.md) checks four shear changes | use actual joint view for one group
Q239 selector and two-list targets | conditional transfers at internal scope | Q238 and full comparison missing | [proof](one-multiplexer.md), [check](check_one_multiplexer.py), [data](one-multiplexer-results.json) | [audit](constructive-resume/q239-audit.md), 56 balanced nonlinear gates, 432128 exact restorations | omission only in first task; exact pivot restoration in second
Q240 complement | author proof, partial | supplied pair lists; missing complementary publication comparison | [proof](alternating-side.md), [check](check_alternating_side.py), [data](alternating-side-results.json) | 65536 finite lists incl singular cases and 20160 frames | basis canonicalization removes internal choices only
Role 1 collision rotation | author partial construction | earlier Q237, sparse multiplier comparison open | [checkpoint](discovery-resume/collision-rotation-checkpoint.md), [proof](discovery-resume/collision-rotation.md) | coordinator inspected price and final event estimate | different from Q238, small changed fraction does not prove whole comparison
Role 2 ballots and row selector | partial construction | earlier linear problems, residual errors not compared | [global ballots](constructive-resume/global-ballots.md), [checkpoint](constructive-resume/one-block-checkpoint.md) | coordinator inspected common erasure requirement and residual translations | no transfer to the new quadratic law yet

Three new Python 3.14.4 checks reproduced their JSON outputs.
These are functional algebra checks, not security tests.
All 15 freeze-v2 entries reverified against the stated campaign
checkout. This is provenance, not proof of the earlier stack.

## Worker drafts at pause

Five files arrived after the Q240 inventory. The workers stopped before
coordinator review. Preserve these as drafts, not as a solution:

- Constructive: [one-block obligation](constructive-resume/one-block-obligation.md),
  [paired span](constructive-resume/paired-span.md) and
  [error-fold checkpoint](constructive-resume/error-fold-checkpoint.md).
- Discovery: [list-split checkpoint](discovery-resume/list-split-checkpoint.md)
  and [list-split draft](discovery-resume/list-split.md).

## File inventory at Q240

The 121 Python checks below have been run with python3 -B
from the repository root; stdout matched the corresponding JSON
files byte for byte. The eight additional Python files binary_transport.py,
coupled_blocks.py, frame_orbits.py, product_closure.py, word_filter.py,
word_marginals.py, word_refit.py and word_quadrature.py are implementations
imported by tests. All files relative to this experiment directory.
The inventory covers all 708 additions since 146675c, including this
ledger and the five unreviewed drafts above.

```text
address-fit-results.json
address-fit.md
advice-factors-results.json
advice-factors.md
all-arcs-cut-results.json
all-arcs-cut.md
alternating-side-results.json
alternating-side.md
anchor-checksum-results.json
anchor-checksum.md
anchor-issuer-results.json
anchor-issuer.md
arc-balls-results.json
arc-balls.md
balanced-quotient-results.json
balanced-quotient.md
batch-deflation-results.json
batch-deflation.md
batch-lift-results.json
batch-lift.md
biased-tangent-results.json
biased-tangent.md
binary-transport-results.json
binary-transport.md
binary_transport.py
branch-capacity-results.json
branch-capacity.md
bundle-hits-results.json
bundle-hits.md
carry-slice-results.json
carry-slice.md
check_address_fit.py
check_advice_factors.py
check_all_arcs_cut.py
check_alternating_side.py
check_anchor_checksum.py
check_anchor_issuer.py
check_arc_balls.py
check_balanced_quotient.py
check_batch_deflation.py
check_batch_lift.py
check_biased_tangent.py
check_binary_transport.py
check_branch_capacity.py
check_bundle_hits.py
check_carry_slice.py
check_common_weight.py
check_component_probes.py
check_corrected_read.py
check_corrected_tests.py
check_coupled_blocks.py
check_cross_masks.py
check_direct_cross.py
check_direction_flow.py
check_fair_tiles.py
check_flat_records.py
check_flat_vote.py
check_frame_blocks.py
check_frame_orbits.py
check_frame_recovery.py
check_frame_vote.py
check_frequency_transport.py
check_history_frames.py
check_hurwitz_overlay.py
check_inactive_groups.py
check_joint_lift.py
check_joint_tilt.py
check_last_fit.py
check_line_syndromes.py
check_linear_advice.py
check_linear_deletion.py
check_load_bands.py
check_local_replay.py
check_local_winners.py
check_log_price.py
check_log_projection.py
check_marker_bath.py
check_marker_window.py
check_mixed_tangent.py
check_narrow_transfer.py
check_one_block_law.py
check_one_multiplexer.py
check_one_relation.py
check_owned_errors.py
check_phase_labels.py
check_phase_radii.py
check_pivot_columns.py
check_pool_energy.py
check_prefix_laws.py
check_prefix_routes.py
check_price_history.py
check_private_spans.py
check_product_closure.py
check_projected_switch.py
check_publication_center.py
check_radial_merge.py
check_random_cuts.py
check_rank_shift.py
check_rare_rows.py
check_rectangle_charts.py
check_rectangle_union.py
check_relative_traces.py
check_return_path.py
check_rewrite_balls.py
check_row_curves.py
check_sample_selectors.py
check_sampled_cut.py
check_scale_split.py
check_scatter_cycle.py
check_selector_chains.py
check_selector_keys.py
check_shared_dictionary_cycle.py
check_shared_read.py
check_slice_pairs.py
check_span_noise.py
check_sparse_routes.py
check_strip_interpolation.py
check_strip_pivots.py
check_tuple_laws.py
check_two_fiber.py
check_two_linear_laws.py
check_two_pins.py
check_uniform_headers.py
check_uniform_shear.py
check_unlabeled_pairs.py
check_weak_pool.py
check_whole_history.py
check_witness_envelope.py
check_word_filter.py
check_word_frame.py
check_word_marginals.py
check_word_quadrature.py
check_word_refit.py
check_xor_slice.py
check_zero_fold.py
checker-vs-table.md
common-weight-results.json
common-weight.md
component-probes-results.json
component-probes.md
constructive-resume/absorbed-bottom.md
constructive-resume/activity-filter.md
constructive-resume/adaptive-xor-checkpoint.md
constructive-resume/adaptive-xor.md
constructive-resume/address-checkpoint.md
constructive-resume/address-mixture.md
constructive-resume/admission-checkpoint.md
constructive-resume/anchor-audit.md
constructive-resume/arc-panels.md
constructive-resume/balanced-audit.md
constructive-resume/bank-shear.md
constructive-resume/bilinear-bottom.md
constructive-resume/bilinear-checkpoint.md
constructive-resume/block-frames.md
constructive-resume/carry-checkpoint.md
constructive-resume/center-audit.md
constructive-resume/certificate-checkpoint.md
constructive-resume/certificates.md
constructive-resume/chains-checkpoint.md
constructive-resume/checkpoint.md
constructive-resume/coarse-products.md
constructive-resume/coded-bottom.md
constructive-resume/coded-checkpoint.md
constructive-resume/common-exclusion.md
constructive-resume/common-weight-checkpoint.md
constructive-resume/corrected-checkpoint.md
constructive-resume/corrected-cuts.md
constructive-resume/corrected-lift.md
constructive-resume/corrected-parity.md
constructive-resume/cross-forward.md
constructive-resume/cube-cycle-checkpoint.md
constructive-resume/cube-cycle.md
constructive-resume/cut-starts.md
constructive-resume/direction-checkpoint.md
constructive-resume/direction-stops.md
constructive-resume/enlarged-replay.md
constructive-resume/error-attachment.md
constructive-resume/error-fold-checkpoint.md
constructive-resume/factored-ports.md
constructive-resume/filter-checkpoint.md
constructive-resume/four-stream.md
constructive-resume/free-core.md
constructive-resume/full-bank-checkpoint.md
constructive-resume/full-bank.md
constructive-resume/global-ballots.md
constructive-resume/group-collisions.md
constructive-resume/hidden-rows.md
constructive-resume/history-frames.md
constructive-resume/inside-priorities.md
constructive-resume/joint-tag-checkpoint.md
constructive-resume/joint-tag.md
constructive-resume/line-shares.md
constructive-resume/linear-deletion-audit.md
constructive-resume/live-checkpoint.md
constructive-resume/live-factors.md
constructive-resume/local-winners-audit.md
constructive-resume/mask-checkpoint.md
constructive-resume/occasion-bank.md
constructive-resume/occasion-checkpoint.md
constructive-resume/omission-checkpoint.md
constructive-resume/omission.md
constructive-resume/one-axis-program.md
constructive-resume/one-block-checkpoint.md
constructive-resume/one-block-obligation.md
constructive-resume/one-column-checkpoint.md
constructive-resume/one-strip-bank-checkpoint.md
constructive-resume/one-strip-bank.md
constructive-resume/owned-errors-audit.md
constructive-resume/owned-routing.md
constructive-resume/paired-span.md
constructive-resume/panel-splice.md
constructive-resume/panel-tree.md
constructive-resume/panel-vote.md
constructive-resume/pivot-bank-checkpoint.md
constructive-resume/pivot-bank.md
constructive-resume/plaintext-publisher.md
constructive-resume/polarized-calibration.md
constructive-resume/polarized-checkpoint.md
constructive-resume/polarized-publisher.md
constructive-resume/private-bank-checkpoint.md
constructive-resume/private-bank.md
constructive-resume/product-reservoir.md
constructive-resume/program-tape-checkpoint.md
constructive-resume/programmed-checkpoint.md
constructive-resume/programmed-cross.md
constructive-resume/projected-lanes.md
constructive-resume/projected-masks.md
constructive-resume/projected-switch-audit.md
constructive-resume/projected-switch-checkpoint.md
constructive-resume/q238-audit.md
constructive-resume/q239-audit.md
constructive-resume/rank-transfer.md
constructive-resume/refit-checkpoint.md
constructive-resume/report.md
constructive-resume/reservoir-checkpoint.md
constructive-resume/return-path-audit.md
constructive-resume/rounded-checksum.md
constructive-resume/scale-split-audit.md
constructive-resume/scatter-audit.md
constructive-resume/selector-audit.md
constructive-resume/selector-panels.md
constructive-resume/shear-audit.md
constructive-resume/shear-checkpoint.md
constructive-resume/shear-cubes.md
constructive-resume/signed-history.md
constructive-resume/slice-assembly-checkpoint.md
constructive-resume/slice-assembly.md
constructive-resume/slice-audit.md
constructive-resume/slice-checkpoint.md
constructive-resume/slice-issuer.md
constructive-resume/slope-mask.md
constructive-resume/slot-checkpoint.md
constructive-resume/slot-dag.md
constructive-resume/slot-fitting.md
constructive-resume/source-stops.md
constructive-resume/state-couplings.md
constructive-resume/stream-checkpoint.md
constructive-resume/streams.md
constructive-resume/strip-bank.md
constructive-resume/tracks-checkpoint.md
constructive-resume/tracks.md
constructive-resume/two-letter.md
constructive-resume/two-linear-laws-audit.md
constructive-resume/uniform-alias-checkpoint.md
constructive-resume/uniform-alias.md
constructive-resume/uniform-pulses.md
constructive-resume/unit-bank-checkpoint.md
constructive-resume/unlabeled-checkpoint.md
constructive-resume/unlabeled-closure.md
constructive-resume/weak-pool-audit.md
constructive-resume/word-audit.md
constructive-resume/word-counter.md
constructive-resume/word-posterior.md
constructive-resume/zero-switch-checkpoint.md
constructive-resume/zero-switch.md
corrected-read-results.json
corrected-read.md
corrected-tests-results.json
corrected-tests.md
coupled-blocks-results.json
coupled-blocks.md
coupled_blocks.py
cross-masks-results.json
cross-masks.md
direct-cross-results.json
direct-cross.md
direction-flow-results.json
direction-flow.md
discovery-resume/adaptive-checkpoint.md
discovery-resume/adaptive-overlay.md
discovery-resume/adaptive-price.md
discovery-resume/adaptive-results.json
discovery-resume/alternating-checkpoint.md
discovery-resume/alternating-results.json
discovery-resume/alternating.md
discovery-resume/anchor-recoding.md
discovery-resume/arc-issuer.md
discovery-resume/assignment-release.md
discovery-resume/assignment-sets-checkpoint.md
discovery-resume/assignment-sets.md
discovery-resume/balanced-frame.md
discovery-resume/batch-tilt-checkpoint.md
discovery-resume/batch-tilt.md
discovery-resume/branch-layer-checkpoint.md
discovery-resume/branch-layer-results.json
discovery-resume/branch-layer.md
discovery-resume/bundle-checkpoint.md
discovery-resume/bundle-codebook.md
discovery-resume/bundle-paths.md
discovery-resume/bundle-source-results.json
discovery-resume/cap-compression.md
discovery-resume/capped-parity.md
discovery-resume/check.py
discovery-resume/check_adaptive.py
discovery-resume/check_alternating.py
discovery-resume/check_branch_layer.py
discovery-resume/check_bundle_source.py
discovery-resume/check_description_projection.py
discovery-resume/check_flat_audit.py
discovery-resume/check_implicit_pairs.py
discovery-resume/check_moments.py
discovery-resume/check_q134.py
discovery-resume/check_q135.py
discovery-resume/check_rare_bank.py
discovery-resume/check_reader.py
discovery-resume/check_sphere_survival.py
discovery-resume/check_time.py
discovery-resume/check_transport.py
discovery-resume/check_weighted.py
discovery-resume/checkpoint.md
discovery-resume/collision-rotation-checkpoint.md
discovery-resume/collision-rotation.md
discovery-resume/collision-space-checkpoint.md
discovery-resume/collision-space.md
discovery-resume/color-flow-checkpoint.md
discovery-resume/color-flow.md
discovery-resume/color-joins.md
discovery-resume/common-parity-game.md
discovery-resume/cyclic-zero-checkpoint.md
discovery-resume/cyclic-zero.md
discovery-resume/description-checkpoint.md
discovery-resume/description-projection.md
discovery-resume/description-results.json
discovery-resume/difference-only.md
discovery-resume/endpoint-search.md
discovery-resume/entropy-panels.md
discovery-resume/failure-diagram-checkpoint.md
discovery-resume/failure-diagram.md
discovery-resume/fan-refresh-checkpoint.md
discovery-resume/fan-refresh.md
discovery-resume/filter-joins-checkpoint.md
discovery-resume/filter-joins.md
discovery-resume/filtered-reset.md
discovery-resume/filtered-tree-checkpoint.md
discovery-resume/flat-audit-results.json
discovery-resume/folded-slots.md
discovery-resume/frame-banks-checkpoint.md
discovery-resume/frame-banks.md
discovery-resume/gauge-rows-checkpoint.md
discovery-resume/gauge-rows.md
discovery-resume/grid-headers-checkpoint.md
discovery-resume/grid-headers.md
discovery-resume/group-pivots-checkpoint.md
discovery-resume/group-pivots.md
discovery-resume/history-rewrite-checkpoint.md
discovery-resume/history-rewrite.md
discovery-resume/hurwitz-overlay-audit.md
discovery-resume/implicit-checkpoint.md
discovery-resume/implicit-pairs.md
discovery-resume/implicit-results.json
discovery-resume/interval-search.md
discovery-resume/latent-pairs.md
discovery-resume/line-issuer-checkpoint.md
discovery-resume/line-issuer.md
discovery-resume/list-split-checkpoint.md
discovery-resume/list-split.md
discovery-resume/literal-majority.md
discovery-resume/local-load-checkpoint.md
discovery-resume/local-load.md
discovery-resume/majority-checkpoint.md
discovery-resume/marginal-grid.md
discovery-resume/menu-price-check.md
discovery-resume/menu-reset-checkpoint.md
discovery-resume/menu-reset.md
discovery-resume/mixed-motion.md
discovery-resume/moment-checkpoint.md
discovery-resume/moment-dictionary.md
discovery-resume/moment-extensions.md
discovery-resume/moment-results.json
discovery-resume/moving-bridge-checkpoint.md
discovery-resume/moving-bridge.md
discovery-resume/moving-diagrams.md
discovery-resume/one-parity-checkpoint.md
discovery-resume/one-parity.md
discovery-resume/one-strip-checkpoint.md
discovery-resume/one-strip.md
discovery-resume/opposite-pencil.md
discovery-resume/orbit-repair.md
discovery-resume/overflow-checkpoint.md
discovery-resume/overflow-refit.md
discovery-resume/packed-alignment.md
discovery-resume/pair-transport-checkpoint.md
discovery-resume/pair-transport.md
discovery-resume/pair-walk.md
discovery-resume/paired-parses.md
discovery-resume/paired-strips-checkpoint.md
discovery-resume/paired-strips.md
discovery-resume/panels-checkpoint.md
discovery-resume/parity-clients.md
discovery-resume/path-credits-checkpoint.md
discovery-resume/path-credits.md
discovery-resume/path-gram-checkpoint.md
discovery-resume/path-gram.md
discovery-resume/path-slots.md
discovery-resume/phase-sweep-checkpoint.md
discovery-resume/phase-sweep.md
discovery-resume/physical-majority.md
discovery-resume/plan.md
discovery-resume/pointwise-grid-checkpoint.md
discovery-resume/pointwise-grid.md
discovery-resume/pooled-search-checkpoint.md
discovery-resume/pooled-search.md
discovery-resume/pooled-transport.md
discovery-resume/power-patches-checkpoint.md
discovery-resume/power-patches.md
discovery-resume/public-transport.md
discovery-resume/q134-audit.md
discovery-resume/q134-results.json
discovery-resume/q135-audit.md
discovery-resume/q135-checkpoint.md
discovery-resume/q135-reader.md
discovery-resume/q135-results.json
discovery-resume/q135-unmasked.md
discovery-resume/q137-audit.md
discovery-resume/q139-audit.md
discovery-resume/q141-audit.md
discovery-resume/q142-audit.md
discovery-resume/q143-audit.md
discovery-resume/q145-audit.md
discovery-resume/q146-audit.md
discovery-resume/q148-audit.md
discovery-resume/q149-audit.md
discovery-resume/q150-audit.md
discovery-resume/q151-static.md
discovery-resume/q152-chain.md
discovery-resume/q158-audit.md
discovery-resume/q160-audit.md
discovery-resume/q163-audit.md
discovery-resume/q164-audit.md
discovery-resume/q165-audit.md
discovery-resume/q167-physical.md
discovery-resume/q178-audit.md
discovery-resume/q181-audit.md
discovery-resume/q185-audit.md
discovery-resume/q194-q195-audit.md
discovery-resume/q204-audit.md
discovery-resume/q209-audit.md
discovery-resume/q210-audit.md
discovery-resume/q211-audit.md
discovery-resume/q212-audit.md
discovery-resume/q218-audit.md
discovery-resume/q221-audit.md
discovery-resume/q222-q223-audit.md
discovery-resume/q224-audit.md
discovery-resume/q225-audit.md
discovery-resume/q226-audit.md
discovery-resume/q227-audit.md
discovery-resume/q232-audit.md
discovery-resume/q237-audit.md
discovery-resume/rare-bank-results.json
discovery-resume/rare-bank.md
discovery-resume/rare-checkpoint.md
discovery-resume/rare-scale.md
discovery-resume/reader-results.json
discovery-resume/renew-projections.md
discovery-resume/report.md
discovery-resume/residual-accounts.md
discovery-resume/results.json
discovery-resume/row-routing-checkpoint.md
discovery-resume/row-routing.md
discovery-resume/scalar-free-checkpoint.md
discovery-resume/scalar-free-tags.md
discovery-resume/seam-hulls.md
discovery-resume/seam-projection-checkpoint.md
discovery-resume/seam-projection.md
discovery-resume/selected-pack-checkpoint.md
discovery-resume/selected-pack.md
discovery-resume/selector-graph-checkpoint.md
discovery-resume/selector-graph.md
discovery-resume/selector-transport.md
discovery-resume/semantic-edges-checkpoint.md
discovery-resume/semantic-edges.md
discovery-resume/signed-powers.md
discovery-resume/spatial-issuer-checkpoint.md
discovery-resume/spatial-issuer.md
discovery-resume/sphere-checkpoint.md
discovery-resume/sphere-survival-results.json
discovery-resume/sphere-survival.md
discovery-resume/switch-chain-checkpoint.md
discovery-resume/switch-chain.md
discovery-resume/switch-policy-checkpoint.md
discovery-resume/switch-policy.md
discovery-resume/tail-merge-checkpoint.md
discovery-resume/tail-merge.md
discovery-resume/terminal-frame-checkpoint.md
discovery-resume/terminal-frame.md
discovery-resume/terminal-shears.md
discovery-resume/thin-rows.md
discovery-resume/tile-alternating.md
discovery-resume/tile-morphisms-checkpoint.md
discovery-resume/tile-morphisms.md
discovery-resume/time-checkpoint.md
discovery-resume/time-results.json
discovery-resume/trace-reset-checkpoint.md
discovery-resume/trace-reset.md
discovery-resume/transport-checkpoint.md
discovery-resume/transport-results.json
discovery-resume/tree-envelope-checkpoint.md
discovery-resume/tree-envelope.md
discovery-resume/two-fiber-checkpoint.md
discovery-resume/two-fiber.md
discovery-resume/two-fronts-checkpoint.md
discovery-resume/two-fronts.md
discovery-resume/two-name-checkpoint.md
discovery-resume/two-name-refresh.md
discovery-resume/two-pins-audit.md
discovery-resume/two-sided-pooling.md
discovery-resume/unordered-samples.md
discovery-resume/visit-module-checkpoint.md
discovery-resume/visit-module.md
discovery-resume/weighted-results.json
discovery-resume/weighted-support.md
discovery-resume/xor-slice-audit.md
discovery-resume/xor-slice-checkpoint.md
fair-tiles-results.json
fair-tiles.md
flat-records-results.json
flat-records.md
flat-vote-results.json
flat-vote.md
frame-blocks-results.json
frame-closure.md
frame-orbits-results.json
frame-recovery-results.json
frame-vote-results.json
frame-vote.md
frame_orbits.py
frequency-transport-results.json
frequency-transport.md
history-frames-results.json
history-frames.md
hurwitz-overlay-results.json
hurwitz-overlay.md
inactive-groups-results.json
inactive-groups.md
joint-lift-results.json
joint-lift.md
joint-tilt-results.json
joint-tilt.md
last-fit-results.json
last-fit.md
line-syndromes-results.json
line-syndromes.md
linear-advice-results.json
linear-advice.md
linear-deletion-results.json
linear-deletion.md
load-bands-results.json
load-bands.md
local-replay-results.json
local-replay.md
local-winners-results.json
local-winners.md
log-price-results.json
log-price.md
log-projection-results.json
log-projection.md
marker-bath-results.json
marker-bath.md
marker-window-results.json
marker-window.md
mixed-tangent-results.json
mixed-tangent.md
narrow-transfer-results.json
narrow-transfer.md
one-block-law-results.json
one-block-law.md
one-multiplexer-results.json
one-multiplexer.md
one-relation-results.json
one-relation.md
owned-errors-results.json
owned-errors.md
pair-speed.md
paired-sections.md
paired-validation.md
phase-labels-results.json
phase-labels.md
phase-radii-results.json
phase-radii.md
pivot-columns-results.json
pivot-columns.md
pool-energy-results.json
pool-energy.md
prefix-laws-results.json
prefix-laws.md
prefix-routes-results.json
prefix-routes.md
price-history-results.json
price-history.md
private-spans-results.json
private-spans.md
product-closure-results.json
product-closure.md
product_closure.py
projected-switch-results.json
projected-switch.md
publication-center-results.json
publication-center.md
radial-merge-results.json
radial-merge.md
random-cuts-results.json
random-cuts.md
rank-shift-results.json
rank-shift.md
rare-rows-results.json
rare-rows.md
rectangle-charts-results.json
rectangle-charts.md
rectangle-union-results.json
rectangle-union.md
relative-traces-results.json
relative-traces.md
resume.md
return-path-results.json
return-path.md
rewrite-balls-results.json
rewrite-balls.md
row-curves-results.json
row-curves.md
sample-selectors-results.json
sample-selectors.md
sampled-cut-results.json
sampled-cut.md
scale-split-results.json
scale-split.md
scatter-cycle-results.json
scatter-cycle.md
selector-chains-results.json
selector-chains.md
selector-keys-results.json
selector-keys.md
shared-dictionary-cycle-results.json
shared-dictionary-cycle.md
shared-read-results.json
shared-read.md
slice-pairs-results.json
slice-pairs.md
span-certificate.md
span-noise-results.json
span-noise.md
sparse-columns.md
sparse-routes-results.json
sparse-routes.md
split-prediction.md
strip-interpolation-results.json
strip-interpolation.md
strip-pivots-results.json
strip-pivots.md
table-only-scope.md
tuple-laws-results.json
tuple-laws.md
two-fiber-results.json
two-linear-laws-results.json
two-linear-laws.md
two-pins-results.json
two-pins.md
uniform-headers-results.json
uniform-headers.md
uniform-shear-results.json
uniform-shear.md
uniform-word.md
unlabeled-pairs-results.json
unlabeled-pairs.md
weak-pool-results.json
weak-pool.md
whole-history-results.json
whole-history.md
witness-envelope-results.json
witness-envelope.md
word-filter-results.json
word-filter.md
word-frame-results.json
word-frame.md
word-marginals-results.json
word-marginals.md
word-quadrature-results.json
word-quadrature.md
word-refit-results.json
word-refit.md
word_filter.py
word_marginals.py
word_quadrature.py
word_refit.py
xor-slice-results.json
xor-slice.md
zero-fold-results.json
zero-fold.md
```
