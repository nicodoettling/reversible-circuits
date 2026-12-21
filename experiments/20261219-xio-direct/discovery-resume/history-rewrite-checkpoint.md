# Rewriting through a sparse history: checkpoint

21 December 2026 on 146675c with the experiment delta.
[Contract](../plan.md), [moving powers](signed-powers.md).
**New unconditional search; universal success is open.**

At time t the two public functions of a trial word

    forward_t(x),    backward_t(P(x))

are equal on every true history. The same holds for
the product on any internal time interval and the
product needed to close the two outside pieces through
P. Use these as algebraic rewriting rules. No hidden
state is supplied.

The idea is to shrink the *total squared mass* of a
diagram by changing its site tensors **in place**.
A change may be certified by a linear combination of
history defects multiplied by other diagram functions.
Only the **sum** has to fit the site being changed.
This tests cancellations between corrections that
would individually increase the stored width. The
comparison is an identity of functions of all letter
choices, checkable by ordinary Gram contractions.
For extracting a response use the signed endpoint
price and the current squared amplitude as a law.

The promise is used as a lower floor of one on the
mass before numerical errors, regardless of how
many failed paths surround a successful one. A
progress argument must protect that floor when
rounding. The unresolved issue is finding enough
gain when the correction space points almost along
the available site but has no large **intersection**
with it. The [note](history-rewrite.md) develops
the finite optimization and the stopping alternative.
