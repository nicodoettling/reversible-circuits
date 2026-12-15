# Synthesis and independent algebra audit

Status: two analytic reports transcribed by the coordinator. Worker tools
were unavailable, so no worker filesystem edits, numerical runs, or halfway
checkpoint are claimed. The coordinator ran check.py after inspecting them.

**Verdict: promote the negative witness and scoped obstruction.**

The Spin construction uses only the standard cover, even Clifford elements
on orthogonal copies, and unique splittings of the proper-wire alternating
subgroups. It does not need a Schur-multiplier theorem. The support bound
n>6b and the double-transposition lift square -1 are correct.

Both the initial unbalanced borrowed-wire recursion and the subsequent
balanced one restore every borrowed wire without initialization. In the
balanced construction, B borrows c in C_1 while z may depend on c. This
causes no conflict: the subroutine specification holds for every complete
input assignment, including correlated values, and restores c exactly.
For k>=3 both recursive control counts are in [2,k-1].

The audited exact length formula is

    F(q)=2^s(3q-2^(s+1)), s=floor(log_2 q).

Writing u=q/2^s gives F(q)/q^2=(3u-2)/u^2<=9/8. Therefore the negative
identity witness UU has length 2F(n-3)<=9(n-3)^2/4. At n=13 its length is
224, and pair windows preserve its sign because 13>12. I^224 has opposite
sign. Appending idles extends the obstruction to every larger length.

The conclusion is disconnection of the full identity fiber. Connectivity
within a fixed Spin sector and a constant component bound remain unproved.
