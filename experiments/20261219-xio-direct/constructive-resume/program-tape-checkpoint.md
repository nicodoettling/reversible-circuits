# Checkpoint: insert an input shift before rounding

Role 2 on 146675c with direct drafts. [Plan](../plan.md),
[previous publisher](rounded-checksum.md), [arc moves](../discovery-resume/arc-issuer.md).
Partial constructive comparison. No assumption on a joint change.

I switched to a simulator using a rounded zero-message panel,
**including** its actual carry product, at the missing packet.
It can generate this on its own tape. No auxiliary hidden
refresh path is necessary. To compare a left factor A to zero,
change the final uniform column g of the panel matrix [G,g]
into G t + p D0 A + eta mod Q, by one ordinary comparison.
Here G has the ordinary d columns. In that comparison the
panel's own (d+1)-coordinate key x is freshly sampled and
unrelated to the unavailable t. Program on both sides; do
not use this ordinary term with an attached carry of t.

In the intervening proof generate both keys. Translate x by
(-t,1) modulo Q. This preserves the uniform law; the rounded
response without A agrees with the old one with A except
near a rounding boundary. The actual change in (13) of the
previous note is, modulo *small public directions*, minus

    E = (sum z_jk t_jk - [g]_Dv + eta)/Dv,

where Dv=v D0, z_jk=[2^k G_j]_Dv and t_jk are low digits.
The sign follows by keeping the incoming and outgoing
binary carries in the subtraction. The quotient is integral
and independent of A because v divides p. The translation
is on one axis only: in the product the other factor is
already known on an independent tape.

This allows the unresolved term to be charged before supplying
any of the ordinary panel openings, responses of the publisher,
or opposite-axis data. The mask for that charge must be
inserted jointly with the full table; it is not enough to
state a projection comparison without that insertion. I am
using a small extra mask to do this. It does not by itself
prove the change by E.

For the minimal arc path, changing the idle mirror is free if
an issuer ignores it, and the change of center is legal when
the two actual conjugates coincide. A proof for a change of
**one input bit** does not yet prove that center comparison:
the active spelling can change at every coordinate on that
single step. I am keeping that distinction separate from
the one-column tape calculation.

**Follow-up.** [The compact issuer](one-axis-program.md)
gives the single-vector insertion (16)-(17) and pays for
even changes on the banked axis. [The arc calculation](arc-panels.md)
uses a higher joint quotient for an actual paired unit
change. The direct application to trajectories still costs
full address length. Neither calculation proves B.
