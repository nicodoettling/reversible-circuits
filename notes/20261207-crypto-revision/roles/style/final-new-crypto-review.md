# Review of the integrated cryptographic sections

Date: 2026-12-07. Files reviewed:
`cryptographic_history_recovery.tex`, `cryptographic_hiding.tex`, the current
shared preamble, and relevant compiler provenance. Scope: mathematical
interfaces, quantifiers, definitions, and LaTeX risks. No manuscript edits.

**Verdict: keep after the small formal fixes below.** The text consistently
separates the recovery assumption from the additional obfuscation premises.
I found no implicit recovery-to-iO implication. This is a focused internal
review, not independent referee certification.

## Fix before final integration

1. **Padding must explicitly preserve functionality.** In
   `cryptographic_hiding.tex`, equivalent-description hiding currently fixes
   only a polynomial-time padding rule. The subsequent exact-obfuscation
   theorem assumes that the padded word still implements the canonical lift.
   State `eval(Pad(W)) = eval(W)`, require the declared common dimensions and
   padded length, and use that padded length as `m` in the kernel and schedule.
   Otherwise the theorem's correctness premise is not formally stated.
   A concise repair is: “Fix a polynomial-time padding map that preserves
   the implemented permutation and gives all starts of the declared common
   size the same wire count and length m.” If padding adds wires, explicitly
   specify identity extension on those wires.

2. **Replace “deterministic readouts.”** The sentence after the local-observation
   theorem says that the shared and fresh laws coincide “for deterministic
   readouts.” Every `f_u(C)` in the model is already a deterministic function
   of the source. The intended condition is that each readout is constant on
   the conditional source support, equivalently `p_u` is zero or one almost
   surely. State that condition instead.

## Recommended precision fixes

- State that the Boolean circuits compiled in the canonical-lift proposition
  use a fixed finite basis with bounded fan-in, for example AND and NOT.
  The fresh-work-register evaluator and the gate bound use this convention.
- State that the Bernoulli noise in the local-observation experiment is
  efficiently samplable, for example at a fixed rational rate. The proposed
  PPT test samples fresh noise at the same rate. Arbitrary unspecified real
  constants should not silently supply a coin-sampling oracle.
- Make descriptor independence from the source explicit, conditional on the
  public program. The covariance proof assumes this, in addition to
  independence between descriptors.
- `Scr(W)=K^T(Pad(W))` is recognizable distribution shorthand, but writing
  `Scr(W) <- K^T(Pad(W), .)` would distinguish the sampling algorithm from
  its output law. This would match the generator notation elsewhere.
- The general recovery model does not explicitly require efficient sampling
  from `mu_n` and `P_n`. The concrete candidate does have that property, so
  the OWF theorem is unaffected. Add it to the general setup if “generator”
  is intended to mean a PPT sampler throughout.
- The OWF proof redefines total variation after the common preliminaries
  already define it. The redundant sentence can be deleted without changing
  the reduction.

## Claims checked and retained

| Claim | Review finding |
| --- | --- |
| Any-history recovery | The verifier accepts any source and at most the allowed number of marked faults. It replays the published program and compares literal words. The exact-t generation/at-most-t verification distinction is explicit. |
| Cyclic-rank efficiency | Constant window size, polynomial alphabet size, and comparison on at most thirty active wires justify polynomial asymptotic time. The finite full-table backend is correctly separated. |
| Constant-budget attack | Backward enumeration uses source recognition and witness extraction as explicit additional premises. The growing-budget assumption remains unaffected by this theorem alone. |
| Internal/terminal separation | The displayed two-NOT rank rotation maps the listed fibers correctly. For source `000000` and the specified internal edit, the endpoint is `100011`; all three clean mirror constraints fail. The distance-three claim follows because each constraint uses a disjoint coordinate pair. The example is correctly identified as outside the full candidate alphabet. |
| Volume and decision implication | The counting proof deletes ineffective faults, counts chronological choices, and makes no injectivity assumption. The stronger decision premise is not inferred from search hardness. |
| OWF reduction | The fixed-tape sampler includes a disjoint failure tag and bounded range rejection. The coupling argument avoids conditioning on adaptive global completion. The stated two-error loss is conservative and sufficient. |
| Canonical lift | `QVQV` gives the claimed all-state action because `U_C` preserves the work register and is an involution. The borrowed-bit recursion preserves dirty inputs. The displayed implementation has even length, so common even padding by square pairs is valid for these lifts. |
| Exact obfuscation | After making padding correctness explicit, the conditional theorem has the needed adversarial-pair coverage, exact functionality, and polynomial overhead. It is based on the separate hiding premise. |
| Statistical overlap barrier | Common valid endpoints and short legal histories certify functional equivalence. Constant-support checks are polynomial in compact input size. The theorem correctly excludes a shared abort symbol and does not apply the argument unchanged to function-changing faults. |
| Local-observation obstruction | The covariance-squared test, rank bound, and coupling give the stated `c^2 Delta^2/(16 D q^2)` advantage. Its independence and efficient-resampling conditions must remain visible. |
| Odd-count criterion | The clean threshold plus at most `2t` change gives the advertised endpoint test. Under `m=2n^2`, the uniform mean deficit is `O(n)`, so bounded differences yields the displayed exponential tail for large n. This stays a conditional criterion for terminal noise. |
| Approximate iO | Correctness is averaged over declared logical inputs and fresh coins; equivalence of the source pair is exact. Nonuniform distinguishers and auxiliary strings are explicitly quantified. The public view includes R. No approximate-to-exact transformation is invoked from recovery alone. |

## Compilation-sensitive review

The shared preamble defines the new macros, theorem environments, and
`enumitem` support used by both fragments. The bibliography contains `HILL`
and `BV16`. The displayed algorithm box and aligned indistinguishability
formula are syntactically consistent on inspection. An integrated LaTeX
build remains the coordinator's verification step.

All repository edits from this review are confined to this report.
