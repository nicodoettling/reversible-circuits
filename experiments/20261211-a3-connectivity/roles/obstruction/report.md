# Obstruction role: coherent Spin invariant

Status: analytic final report, transcribed by the coordinator from the
worker's message. The worker had no functioning tools and wrote no files
or halfway checkpoint. This is correlated internal review, not external
certification.

**Verdict: promote the stated obstruction after coordinator audit.**

For n>=6 use the pullback of Spin(2^n)->SO(2^n) over permutation matrices
A_(2^n). On a four-wire set T, H_T=A_16 is repeated an even number of times
over spectator fibers. Its cover splits by multiplying identical lifts on
orthogonal copies: even Clifford elements commute and sign errors cancel
in the even multiplicity. Perfectness makes the section unique.

Every <=3-wire gate is even on every four-wire superset. Its lift through
H_T is independent of T: move between supersets by single-wire exchanges;
the five-wire union remains proper, and its unique section restricts to
both choices. The same restriction argument covers any proper union R of
gate supports. Every identity word collectively omitting a wire lifts to
+1. Thus equal b-slot replacements preserve spin when n>6b.

A double transposition has lifts squaring to -1. If U realizes it, UU is
a negative identity word, whereas all idles are positive. The worker's
initial report used a synthesis bound to obtain polynomial-in-N length.
The coordinator replaced that dependency by an explicit recursion, and
the other workers audited a quadratic-in-n improvement. The final theorem
uses the explicit construction in ../../proof.md, not the initial external
synthesis estimate.

The obstruction proves at least two components. It gives no upper bound
on components and no within-sector connectivity result. The earlier NCT
frozen-state argument was not claimed for the enriched alphabet.
