# Compact-circuit heat-bath component audit

Date: 2026-12-13 (Europe/Berlin).

Objective: answer the user's first extension question: how many communicating
components can fixed-length, constant-window identity-circuit heat baths have
over ordinary Toffoli gates and over more general reversible gate libraries?

Target: uniform on literal length-m identity words over a specified gate
alphabet on n wires, without initialized ancillas. Products act rightmost
first. The default kernel is half-lazy, then chooses a length uniformly in
1..min(b,m), a nonwrapping contiguous window uniformly, and an exact uniform
same-product replacement from the same alphabet. Empty words stay put.
Other window distributions with the same positive moves have the same
components; {3,4,5} will be discussed separately where necessary.

Scope: audit existing December 10–12 proof artifacts and rerun small decisive
checks. Distinguish an exact component count, a lower bound, an explicit
closed component, and a mixing claim. Distinguish every fixed-arity gate
from an arbitrary permutation of all n bits. No broad literature search,
new sampler implementation, or project-map acceptance is planned.

Roles: toffoli audits frozen words and component lower bounds; local_gates
audits the complete three-wire alphabet; general_gates audits representation
and positive comparison cases. Each writes a checkpoint and final report
only inside its role directory. The coordinator audits final reports,
reruns decisive checks, and records the claim ledger.

Expected failure modes: importing transposition connectivity by compilation;
misreading at least two as exactly two; confusing short relations with
fixed-length connectivity; interpreting poly(2^n) as poly(n); treating older
unresolved claims as current when later source artifacts resolve their scope.

No stochastic experiment is planned; random seed is null. Preserve all
pre-existing untracked experiments and all tracked project files.
