# Test of strong local equivalent-description hiding

User authorized testing the stronger hypothesis on 2026-12-04. Starting commit
`b96b214f636af3e865bf3eb3bbf44859205d1a13`; the preceding building-block audit
and its map integration are already uncommitted and must be preserved.
Start time approximately 17:28 UTC. This is a bounded falsification pass,
with three independent roles and coordinator review, not a security campaign.

Target: the finite-time laws K^T(Pad(W0)), K^T(Pad(W1)) for equivalent compact
NCT circuits, complete-description adversaries, and the stronger conjecture
that some polynomial padding/time schedule hides all supported equivalent
canonical compiler outputs. No schedule was previously fixed: failures of a
tested schedule do not refute existence of a better polynomial schedule.

Convention: rightmost-first products; distinct positive-control NOT/CNOT/Toffoli
gates. K holds with probability 1/2, otherwise chooses uniformly among feasible
r in {2,3,4,5}, uniformly among nonwrapping windows of length r, and uniformly
among all length-r words with the same exact permutation. No surrogate chain
may be reported as this kernel. All dimensions/time are compact, polynomial in
wires and gate-list length rather than 2^n. Public finite laws need not be
uniform on a whole endpoint fiber or irreducible.

Roles: theory seeks an analytic obstruction, including presentation/complexity
and canonical-compiler leakage; invariants exhaustively test short-relator
invariants and disconnected fibers; empirical runs exact-kernel chosen-pair
distinguishers in feasible small dimensions. Each worker writes a plan,
halfway checkpoint and final report in its own role directory. No worker edits
shared files, commits, pushes, installs packages, or requests approval.

First tests: sign, cycle type, fixed points and support of the endpoint;
gate/type/position counts, gate-word invariants, boundary leakage, local
relation reachability and finite sampling biases. Equivalent endpoints defeat
semantic distinguishers automatically, so syntax is the main test surface.
Use multiple fixed seeds and independent held-out labels for trained attacks.
Record exact commands, parameters, versions and raw outputs. Enumerations are
deterministic. Full truth tables are allowed only as explicitly exponential
finite diagnostics, never claimed as a polynomial-wire attack.

Root independently reconstructs decisive arguments and reruns the smallest
checks, reconciles contradictory claims and writes a claim ledger. If changing
shared sampler logic, validate the prescribed S3,m4 and S4,m4/m6 cases; new
compact-only code instead needs exact compact fiber checks. Preserve all failed
attacks and bounded-run truncations. Stop a branch when a decisive obstruction
is obtained or its next step requires an unavailable premise. No positive
finite result validates asymptotic iO or secure parameters.
