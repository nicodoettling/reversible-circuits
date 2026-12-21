# Fresh-zero follow-up: checkpoint

Target: remove the cold-to-warm step of [bank-shear](bank-shear.md).
Use its parameters, complete B contract and ordinary input only.
No change to the user's separate recursion on adjacent differences.

For an evaluated GSW first block C and d_t=2e_t-e_{t+1}
(or d_last=2e_last), Gamma d_t=0 modulo q. Thus C d_t
is a zero encryption, including for a nonzero evaluated bit.
The bottom e_0 is exceptional. A candidate is to switch or
rerandomize these zero columns with a fresh bank, allowing the
bank's key rather than the unused track's challenged secret to
pay for the mask. Requirements: the active signal must factor
through the same printed columns as the carry changes; the
fresh bank must be simulable while installing a track without
its key; and both public fields must match, not only their read.
These requirements are not yet proved. Follow-up in zero-switch.md.
