# Checkpoint: insert a private low-rank error into the extension

Role 2, 146675c with direct drafts. [One strip](../discovery-resume/one-strip.md),
[strip bank](strip-bank.md), [plan](../plan.md). **Partial.**

Write L_s=A_s V_s=P+(H c_s)[:,J] and B_s for the supplied
off-strip right factors, V_s S_s=B_s. Work over F2; no panel
secret or absent input is used. Draw a private local matrix E_s
of controlled rank and use the extension Q=S_s+E_s as a public
field. The off-strip signal has the exact expansion

    P Q + H_Q c_s + L_s E_s,       H_Q c=(H c)[:,off]+(H c)[:,J] Q.

Equivalently in the binary auxiliary of strip-bank use Z+E_s
in place of Z. Only the same product L_s E_s is then missing.

The useful local coupling is in the direction from a *single*
private draw to the joint interpolation law. At the endpoint
use rank h+d_s, at the interpolating point rank h+d_0+d_1.
Here d_s is the actual active dimension. Choose the simultaneous
extension first on the proof tapes. In (O3) take C_1 random
subject to V_0 C_1=0,V_1 C_1=I. It can also be chosen with
B C_1=0 for other short row lists B with enough remaining
dimension. Then

    S_0=S*+C_1 R_1,    E*=E_0+C_1 R_1,    Q=S*+E*=S_0+E_0.

This preserves the whole B E product, including V_0 E_0, not
just its rank. The rank update is close to an independent
uniform matrix at the new rank *averaging the sampled C_1 and
R_1*, not for an arbitrary fixed low-rank increment. One
proof uses a random column space and counts all admissible
C_1 inside it. The off-strip right extension and low-rank
error use the same R_1. It is not uniform given S_0; it is
uniform given S* before keeping the old extension. Reversing
those conditionings would not give the needed comparison.

I am using this to isolate a common random perturbation at
the global step, and checking the entire issued fields. This
does not yet give a joint comparison there.
