# Synthesis review v1

2026-11-14 20:28:40 UTC. Reviewed coordinator draft:
research-campaigns/computational-candidates-20261114/report.md,
SHA256 d0bf9e62fb82b66df897afa6f4b1c898360cfc39a265df1aee172df44f93148e.
Scope: K contract/quantifiers, balanced exception, shared-secret independence,
and conditional versus unconditional F2 claims. No mathematical job was run.

**Disposition: no substantive discrepancy in the scoped results.** The draft
correctly keeps the same public-key marginal in both K games; distinguishes
conditional-on-pk single-output equality after averaging sk from repeated
same-key sampling; gives K1's exact1/(2t) two-output advantage; and retains
the balanced-bank/fresh-family exact all-query exception. It does not turn
this obstruction into a general K impossibility result or a fixed-library
result. The length3 limitation and lack of a longer-word conclusion remain.

The corrected general quantity is preserved:

    2 E_pk[Var_sk(P(pk,sk) | pk)].

This is the equality-test advantage under exact conditional class means
and independent calls conditional on the full (pk,sk). Only the setup average
must be negligible; a negligibly rare bad key need not have small conditional
variance. K1 itself has variance1/(4t) for every admissible pk, so the correction
does not alter its rejection.

Two precision edits are recommended, without changing any result:

1. In the general variance-formula paragraph, explicitly add the conditional
   independence hypothesis: "With exact conditional class means and calls
   independent conditional on (pk,sk), ..." The concrete K1 mechanism already
   satisfies it. The abstract formula should not rely on inferring this
   hypothesis from the earlier mechanism description.
2. Replace "perform T=d^2 m^2 independent steps" with "perform T=d^2 m^2
   steps with fresh independent random coins." Markov states are correlated;
   the random innovations are independent. The actual kernel description and
   spectral proof use the correct interpretation.

The F2 wording correctly distinguishes proved exact functionality and uniform
stationarity from unproved irreducibility/mixing/security. GAP-F2 is adjacent
to the schedule estimate, expressly unresolved and potentially false. The
draft separates exact uncapped stationarity from the strict approximation,
and uses independence of whole F calls only for the repeated-output TV bound.
The below-threshold tiny connected kernels are expressly not instances of the
admitted GAP-F2 claim. No unconditional F2 security conclusion is implied.

This is a same-model nonblind synthesis check, not external certification.
The reviewer did not re-audit the draft's new F1 bound, replication analysis
or operational job inventory in this narrowly assigned pass. Only this report
and its SHA256 sidecar were added; no outside-role file was edited.
