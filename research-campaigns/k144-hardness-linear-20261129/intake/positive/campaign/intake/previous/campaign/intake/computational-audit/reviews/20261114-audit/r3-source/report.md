# R3 Source-Addressed Report: Intake 733b264

Frozen reviewer report, 2026-11-14 UTC. Verdict: **reject the audit as written;
retain the scoped source dictionary and elementary algebra, with repairs
pending independent recheck**. No new hardness endorsement or sampler theorem.

## Exposure, Authority and Limits

This is **nonblind, correlated same-model review**. I received the proposed
audit, checker, definitions, ledger, coordinator audit plan and historical L0
context. It is an independently reconstructed source/algebra check, not a blind
referee result or statistically independent confirmation. I did not read the
new R1/R2 reports or delegate descendants. The historical R1 artifacts were
hashed as provenance, not used to establish the mathematics here.

Authoritative source: local `Literature/2603.19110v1.pdf`, Lu, Poremba, Quek,
Ramkumar, *Post-Quantum Cryptography from Quantum Stabilizer Decoding*,
arXiv:2603.19110v1. Page 1 has manuscript date 20 March 2026 and arXiv margin
date 19 March 2026; these are different date fields, not different versions.
All source locators below are **printed pages**, which equal PDF page numbers
for this file. Source SHA-256:
`bf407333d68d01d210d25a2d9ec1cdcd8090363853ec1b1ed6874178546e6edf`.

Read the relevant primary text in Sections 3-6 (pp. 13-27), overview pp. 7-8
and pertinent context pp. 12-13, using `mutool draw -F txt`. The complete PDF
was extracted, but extraction is not proof reading of every page. **Appendix C
was not audited; neither KLP+25 nor other external proofs were checked.**
The source's theorem statements are attributed statements, not certified
cryptographic proofs. Reading the main-text proof steps does not certify their
dependencies, conditional joint laws, parameter rounding or security hybrids.
No web retrieval was needed. No system packages, configuration, commits,
pushes, descendants, campaign or canonical/map edits were performed.

Frozen repository input: `733b2649eabe9a59af5a000a614245023680a704`.
`input-hashes.json` records all input/source hashes, including the original
audit, checker, definitions, ledger, results and instruction files. The audit
hash is `e5f4c1b6a1b854fff0f58fbb43ce19afe4a14d78668c8bff129f618ac8f6ad37`;
checker hash is `544d8b07f881ad402b91a5b8ab47f22272c4a4dec47d60553e814709cf51525d`.
The original files and frozen `results.jsonl` were not edited or appended.

## Findings and Exact Dispositions

### F1. W2: Unique Word Is False; Unique Decoding Is Repairable

**Refuted as word uniqueness.** `source-audit.md:106` and ledger W2
(`claim-ledger.md:46`) turn a bound on decoding ambiguity into uniqueness of
ordered words. Even n=2, A=(e1,e2), b=e1+e2, noise cap w=0 has one decoding
but the distinct words `(a1,a2,b)` and `(a2,a1,b)`. This persists at large n:
all permutations of a nontrivial selected subset evaluate identically in the
abelian quotient. Inserting doubled symbols gives further ambiguity if length
is unconstrained. Source Definition 3.6, p. 16, is about distinguishing samples,
not literal word uniqueness; Construction 5.1, p. 22, does not assert that.

**Proved within this review:** for uniform full-rank isotropic A of dimension
k<=n, the exact nonzero-codeword expectation is
`rho*(Vol_n(r)-1)`, `rho=(2^k-1)/(4^n-1)`. Thus the audit's expression with
`Vol_n(2w)` is a valid loose upper bound on ambiguity under the explicit
bounded-noise interpretation, not an exact expected count of words. The
checker's `uniqueness_table` docstring incorrectly states an equality without
subtracting zero. The independent universal proof, including symplectic
transitivity for every n, uniform-basis assumptions, boundary cases and
conditioning limits, is in `proof-notes.md`, P1.

The table reproduces numerically. Its mean cap is not a high-probability cap;
its fixed six-sigma proxy has a nonvanishing asymptotic overflow probability.
With `p=Theta(n^-1/2)`, a specified `w=ceil(K sqrt(n))` above the noise mean
does yield negligible overflow and collision probabilities in parameter n.
Statistical distance between the joint structured and unstructured `(A,b)`
laws is then `1-negl(n)` by the explicit coset-ball event in P1. This is not
an efficient test or a statement about arbitrary identity words.

**Recommended repair, noncertified pending independent recheck:** replace W2
by unique bounded-weight decoding (or unique canonical restricted encoding),
give the probability space/noise cap, subtract zero in the exact expectation,
and separate statistical separation from computational hardness. Do not label
the dense sampler and this decoding model as one theorem's opposite regimes:
the libraries, word shapes, laws and length schedules differ.

### F2. Quotient Commutation and Blanket L0 Transfer

`source-audit.md:23` repeats an imprecision actually present in source p. 14,
after equations (6)-(7): quotient Paulis all commute. Orthogonality specifies
commutation of **lifts** in the Pauli group with phases. X and Z anticommute
as matrices, but their quotient classes commute. T2 (`source-audit.md:87`)
uses the correct lift formulation. Retain that distinction consistently.
Likewise a symplectic matrix describes the Clifford's action on Pauli labels;
it is not the whole Clifford group merely modulo global scalar phases.
Pauli conjugations can act trivially on labels while differing as Cliffords.

**Accepted scoped identification:** Definition 3.6, p. 16, is an additive
F_2^(2n) decoding problem with isotropic full-rank public columns and paired
depolarizing noise. The single-qubit Pauli metric is qubit weight, not binary
Hamming weight. This validates the L1 portion of C2, not a nonabelian
assumption.

**Rejected blanket inference:** `source-audit.md:85` says every L0 result
applies verbatim. The L0 iid uniform matrix ensemble, isotropic full-rank
ensemble and augmented library `{a_i} union T union {b}` differ. Already one
column is zero with probability 1/4 under iid 2-by-1 binary sampling and zero
probability under full-rank isotropic sampling. L0 A3's average and A6/A7's
library assumptions cannot be imported unchanged. Fixed-matrix additive
identities may be used after checking their actual hypotheses; a universal
transfer is not proved. The complete L0 proof is assigned elsewhere.

### F3. Flooding Is Approximate; Relabeling Changes the Library

**Rejected exactness:** T5 (`source-audit.md:141`) says noise flooding restores
the exact noise law. Source Lemma 4.4, p. 20, promises **negligible TV distance**
from product depolarizing noise. Lemma 4.5 on the same page is an exact
convolution identity in its admissible parameter range; composing an exact
convolution with an approximate input does not erase the approximation.
Theorem 4.6's proof, pp. 20-22, uses good-event conditioning, negligible
exceptions, scrambling and this approximation. Its occasional equality
notation does not strengthen Lemma 4.4. This review does not certify that
proof's full joint-distribution argument.

**Rejected fixed-target free-move inference:** T5 (`source-audit.md:140`)
calls a simultaneous Clifford relabeling a free move under Lemma F. An
automorphism maps `U_S(m;id)` to `U_(C(S))(m;id)` bijectively; this is not
stationarity on the original fixed symbol library unless that library and its
weights are preserved. In n=2, the symplectic transvection labeled 3 sends
single-qubit label 4 to label 7 of qubit weight two. The single-qubit library
is not preserved. The source uses instance transformations, not a fixed-fiber
word heat-bath chain.

**Disposition W3:** keep only the scoped reading that the listed operations
are reductions on instances, not implementations of D1/D2 on a declared word
law. Replace the exactness/free-move wording. The assertion about *all steps
anywhere in the paper* cannot be certified while Appendix C and other sections
remain outside the audit. These proposed repairs remain noncertified.

### F4. Two Additional Source Exactness Omissions

At `source-audit.md:44`, the claim `Cf1=r` for uniform r omits source
Definition 4.2's fallback, p. 19: when the last n bits of r all vanish, it
outputs C=I. For r=0 this cannot give Cf1=r, since C is invertible. The
exception has probability 2^-n. The exact claim is false; the source's
Lemma 4.3 distribution conclusion is approximate, as the audit otherwise
reports correctly. Record the fallback rather than silently removing it.

At `source-audit.md:52`, Lemma 6.2 is summarized too strongly if read as
exact uniform full-rank output with an exact inverse. Source pp. 25-26
state statistical indistinguishability and inverse success `1-negl(n)`.
The construction explicitly pads with zero columns on a rare failure.
Indeed at n=1 a deterministic map from 16 equally likely seeds cannot be
exactly uniform on three full-rank isotropic columns. Preserve the negligible
failure/statistical-distance qualifications. Neither this nor flooding is a
new computational word move.

### F5. W1/W7: Algebra Holds, but Subgroup and Noise Scope Matter

**Accepted as elementary algebra:** the W1 displayed commutation, conjugation,
Hurwitz and orthogonal-product formulas, with columns and rightmost-first
products, have the general proofs in P2. The checks at n=1,2,3 reproduce,
including 135 isotropic 3-space products. No finite extrapolation is required.

**Rejected or qualified wording:** the Hurwitz map is linear in its first
label with the second fixed, not jointly linear (`source-audit.md:163`).
Only nonzero vectors label nontrivial transvections. The full set of labels
from a Lagrangian generates all symmetric matrices; a selected subset
generates only its rank-one span (`source-audit.md:178`). The paper's n
independent columns generate a dimension-n subgroup, not generally the whole
dimension-n(n+1)/2 shear subgroup. The seven-label relation uses dependent
labels, unlike the paper's basis.

**Disposition W7:** an additive symmetric rank-metric dictionary is valid
when the code **and noise** stay in that shear subgroup, with its induced
rank metric. General Sp noise need not do so; the diagonal map is not a
homomorphism on all Sp and does not produce depolarizing noise from arbitrary
low-rank errors. Specify those restrictions before promoting W7. The paper
does not supply their hardness or a reduction to sympLPN. Proposed narrowing
remains noncertified pending independent recheck.

### F6. W4-W6/C1: Rank Claims and Empirical Boundaries

W4/O1 seeded rates reproduce exactly: for seeds 17,29,43, complete recoveries
are respectively 196/197/197, 200/200/200, and 195/199/196 in the three
listed below-diameter settings. Beyond-diameter bit errors lie in
0.4815-0.503. This is **empirical evidence**, not a universal decoder theorem.
Taking public T, secret 1 and noise T in GL_3 gives Z=I and greedy output 0,
even with k+t=2 below the diameter. "Generic additivity" needs its own
distributional bound before supporting a quantitative security conclusion.

P3 gives an elementary general proof that GL_d(F_2) length in **all GL
transvections** equals rank(g-I). This checks the O1 equality without an
unverified literature dependency. It does not prove greedy success. Do not
transfer it to symplectic transvections: the explicit Sp_4 example in P3 has
rank defect two but symplectic transvection length three. C1's dense onset
and relaxation-time conjecture remain **conjectured and unverified**; no
Hildebrand theorem was looked up or accepted, and finite E1/E2 do not prove it.

W5's inequality is **proved**. Its unqualified distinguishing conclusion
needs a noise bound. P3 independently proves for uniform g in Sp_(2n)(F_2)
that `E[2^dimFix(g)-1]=1`, hence
`Pr[dimFix(g)>=s] <= 1/(2^s-1)`. If rank(E-I)<=t<n, the threshold n+t
accepts all structured products and at most `1/(2^(n-t)-1)` of uniform g.
For t>=n the inequality is vacuous. This is a proposed quantitative repair,
not certification of the original unspecified regime; fresh recheck required.

W6/O3 remains **unresolved**, not a linear-algebra decoding theorem. A public
commutative algebra permits coordinate extraction and membership testing,
not automatic noisy decoding. P3 embeds arbitrary binary decoding into a
public commutative square-zero algebra with rank noise equal to Hamming
weight. Even uniqueness fails without a radius/code promise. No torus or
Gabidulin claim is verified here, and no hardness is endorsed.

## Primary Source Statement Ledger

| Audit item | Primary locator | Exact disposition |
| --- | --- | --- |
| Pauli convention, isotropy, noise | pp. 13-15, (5)-(10), Def. 3.1, noise paragraph | Bit order and noise correct. Correct quotient/lift and Clifford-action wording as F2. |
| stateLSN | Def. 3.3, pp. 15-16 | Fidelity/search summary matches; k physical/logical feasibility is implicit. No quantum reduction proof certified. |
| LSN | Def. 3.4, p. 16 | A and B individually isotropic and jointly full rank; **not** jointly isotropic. If k>0, joint isotropy would be impossible at rank n+k. T4's coset description is valid. |
| Equivalence | Thm. 3.5, p. 16 | Correctly attributed only for k=O(log n); KLP+25 unchecked. |
| sympLPN | Def. 3.6, p. 16 | Argument order (logical k, physical n, p) confirmed. Full-rank isotropy requires k<=n. x law omitted in the definition, explicitly uniform in Thm. 4.6 proof p. 20 and Constr. 5.1 p. 22. |
| LSN reduction | Thm. 4.1, p. 17; proof p. 18, (16); overview p. 8 | Unrestricted k is printed, but the displayed inverse-polynomial improvement uses k=O(log n). Quantitatively the simple one-call strategy gains distinguishing gap divided by 2^k. Do not certify the unrestricted printed theorem. |
| Hyperplane rotation | Def. 4.2, Lemma 4.3, p. 19 | Omitted fallback in F4; Lemma 4.3's near-uniformity accurately reported, not proved here. |
| Noise symmetrization | Lemma 4.4, p. 20 | Known set of m=omega(log n) qubits, independent uniform pairs there; conclusion approximate, F3. |
| Depolarizing convolution | Lemma 4.5, p. 20 | Exact for independent one-qubit errors; specify p<3/4, p<=q<=3/4 in the fraction. At p=q=3/4 its printed fraction is 0/0 and uniformity is a separate endpoint case. |
| One fewer logical bit | Thm. 4.6, p. 20; proof pp. 20-22 | n>=2, 3/4-p=Omega(1), noise increment log^2(n)/n, one call and one-of-two-reductions summary match. Asymptotic admissible parameters and rounding still need proof checking; no certification here. |
| Encryption | Constr. 5.1, Thm. 5.2, p. 22 | Formulas and stated constant-error correctness match. Does not promise negligible decryption error at every constant in Theta(n^-1/2). Appendix C proof unchecked. |
| Dual-mode/security | Lemma 5.3 pp. 23-24; Thm. 5.4 p. 24 | Source prints (n,n-1,p); proof starts with 2n-by-(n-1) A, i.e. (n-1,n,p) under Def. 3.6. Audit correctly detects argument-order inconsistency. No full security proof certification. |
| Strongly uniform keys | Def. 6.1 and Lemma 6.2 pp. 25-26; Cor. 6.3 p. 26, Cor. 6.4 p. 27 | Approximate sampler/inverse, F4. Seed-key representation and reduction claims are source statements, not fixed-library sampler guarantees. |
| Context claims | overview p. 8, discussion pp. 12-13 | The exact n refers to logical dimension of sympLPN, not to logical k of stateLSN. Unknown search/decision equivalence and heuristic security scale are faithfully reported as context, not certified lower bounds. |

## Random, Keyed and Fixed Libraries

**Disposition C3:** retain only a prescribed-shape planted-relation analogy;
reject "settled as stated" as a complete Shape-I sampler identification.
Construction 5.1, p. 22, samples A randomly without a secret trapdoor in A,
then x and noise e; sk is **x**, not a literal word. With pk and x one can
recover e and construct a canonical relation if desired. The secret word is
not output, but neither is there a secret conditional identity-word sampler.
General decision/search equivalence is explicitly unknown (source p. 8).

Under the structured/unstructured distinction A has the same marginal law;
the planted correlation is in (A,b). Only the **augmented, labeled** library
including b and T is the planted-library analogy. Its relation shape uses
each chosen a_i once, b once and a short reduced error encoding. It is not a
uniform identity word. Arbitrary relation finding there is easy (`t t`,
commutation relations, or a length-at-most-n coordinate expression of b using
T). H1 must mean finding the specified bounded-noise decoding relation, not
finding any identity word.

Public random setup and keyed setup are not exclusive descriptions: a keyed
scheme can have a random public A. The paper provides no replacement of an
externally fixed library by an indistinguishable generated one in the user's
word-sampling model. Security averaged over random A does not imply security
for every fixed A. Lemma 6.2/Corollary 6.4 change the public representation to
(s,b); they do not provide a trapdoor sampler for a prescribed fixed library.
No multi-word conditional target, PF/PU2 reduction, repeated-word interface or
length law is established by this paper-to-project dictionary.

Thus `source-audit.md:230` is programme commentary conditional on the precise
L0 A6/A7 hypotheses, not an exhaustive impossibility/classification theorem
from this paper. Density is not imposed as necessary for all computational
targets. GA/GB/GC remain unendorsed proposals. The fixed-versus-generated
library choice requires an explicit new user target, not a literature verdict.

## W/C Dispositions for Coordinator

| ID | Status of exact intake wording | Retained scope / action |
| --- | --- | --- |
| W1 | **proved**, displayed algebra checked | Preserve formulas; qualify joint linearity and full-family interpretation in prose. P2. |
| W2 | **refuted** as literal unique word | Replace by precisely bounded unique decoding. Numerical loose bound valid. P1; F1. |
| W3 | **conditional/scoped reading**, not unrestricted certification | Listed main-text reductions are not D1/D2; correct exactness and fixed-library free-move inference. F3. |
| W4 | **empirical**, reproduced | No universal greedy success; explicit below-diameter cancellation failure. F6. |
| W5 | **proved** inequality; conclusion conditional on noise | Specify t<n and tail/error using P3; proposed repair pending independent recheck. |
| W6 | **unresolved/conjectured** | Do not promote public algebra knowledge to noisy decoding. P3. |
| W7 | **conditional identification** | Same shear subgroup for code and noise; selected rank-one span, not full Sym by default. P2. |
| C1 | **conjectured**, unchanged | No asymptotic onset/gap theorem verified. |
| C2 | **proved scoped L0/L1 identification** | Isotropic additive code with qubit noise, not all L0 ensembles verbatim; L2 general transfer open. |
| C3 | **conditional analogy**, overbroad as written | Prescribed-shape augmented-library relation only, not a uniform sampler or literal secret word. |

Dependency summary: source definitions -> additive/qubit dictionary; elementary
symplectic algebra -> uniform-vector inclusion -> first moment -> bounded
decoding uniqueness; an explicit noise cap -> high-probability uniqueness and
statistical separation. None of these arrows reaches word-uniformity or
computational security. The L2 dictionary additionally needs same-subgroup
noise, while the rank distinguisher needs a rank cap and a declared null law.

## Regressions and Reproduction

`regressions.py` uses an independent column-matrix implementation, standard
library only, Python 3.12.3, deterministic exact arithmetic. Its output contains
29 records: first moments for all isotropic dimensions at n=1,2,3 (including
k=0 and r=0/saturated balls), independent fixed-error ambiguity checks at
n<=2, all basic transvection identities with zero labels included, general
formula boundary checks, full GL_2/GL_3 and Sp_4 BFS, 5,760 structured rank
inequalities, quotient/lift and word/decoding counterexamples, source fallback
and finite-seed exactness, library-law mismatch, an ambiguity example in a
commutative algebra, and exact depolarizing convolution examples. CP-1 is also
retained: marginal lightness does not give the old product bound; joint mass
21/2000 exceeds 1/100 and the next residual incidence is 21/221. No new proof
here multiplies marginal sequential-event estimates. The universal arguments
are the written proofs, not these finite checks.

`wp2-rerun.jsonl` is a fresh invocation of the unchanged historical checker,
with seeds 17,29,43 and 200 trials per setting. All its assertions pass.
Its passing status does **not** test the false prose interpretations above.
The original first-moment table is reproduced, not silently corrected in the
frozen file. The new output is not appended to historical results.

Commands, run from repository root:

```sh
mutool draw -F txt -o /tmp/intake733b264-r3-2603.19110v1.txt Literature/2603.19110v1.pdf
python3 -B experiments/20261113-computational-moves/reviews/20261114-audit/r3-source/regressions.py --out experiments/20261113-computational-moves/reviews/20261114-audit/r3-source/regressions.jsonl --manifest experiments/20261113-computational-moves/reviews/20261114-audit/r3-source/input-hashes.json
python3 -B experiments/20261113-computational-moves/scripts/check_wp2.py --out experiments/20261113-computational-moves/reviews/20261114-audit/r3-source/wp2-rerun.jsonl
```

The original checker opens its output in append mode: reproduction must use
a fresh output pathname, not rerun that last command into an existing file.
The independent regression driver overwrites only its two explicitly named
role-local generated outputs. No package/dependency installation was needed.

## Open Obligations and Recommended Repairs

1. Independently recheck any exact proposed replacement of W2/W3/W5/W7/C3.
   Repairs in this directory are **noncertified, pending independent recheck**;
   no canonical theorem was edited or marked accepted through a dependency change.
2. Choose and freeze the library law, permitted relation syntax, target length,
   security parameter, repeated-sample interface and fixed/setup quantifiers
   before any sampler implication. The paper supplies no missing PF/PU2 or
   computational-global reduction for this project.
3. If a source security theorem becomes load-bearing, separately audit its
   complete proof, Appendix C, required KLP+25 inputs, good-event conditioning
   and parameter translation. This report does not discharge those obligations.
4. Keep C1/W4/W6 empirical or unresolved as appropriate; neither numerical
   success nor public commutativity closes the corresponding general claims.

Accepted scope of this review: exact source-addressed attribution checks,
the elementary identities and counterexamples detailed above, reproduction
of the historical finite outputs, and the explicitly restricted derivations
in P1-P3. **No full paper-proof acceptance, asymptotic mixing claim, hardness
endorsement, uniform-word sampler, or fixed-library security guarantee.**

Files authored only in this role directory: `plan.md`, `checkpoint.md`,
`proof-notes.md`, `report.md`, `regressions.py`, `regressions.jsonl`,
`input-hashes.json`, `wp2-rerun.jsonl`, `workspace-status.txt`. The last file
reports every changed/untracked path seen at freeze, including parallel work;
other reviewers' changes are not mine. Final verification checked every
recorded input/source hash and found no drift. The scoped `git diff` of the
original source audit, checker and results was empty.
