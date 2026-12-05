# Checkpoint

Frozen-definition instances were generated with the precise b-bit offset law.
The semantic meet-in-the-middle decoder recovered the planted word on all
six initial seeds: three n=4 instances (t=2), three n=5 instances (t=3;
one had two actual substitutions). Every witness was re-encoded and its
Hamming residual checked. Only one or two semantic identity candidates were
examined before the correct public-codeword witness was found. This is a
finite fixed-error baseline, not evidence of an asymptotic break.

The inverse-palindrome mismatch objective is nearly saturated: n=4 baselines
14,15,16 out of 16, and n=5 baselines 23,25,25 out of 25. Removing one actual
error does not reliably improve this score, while wrong repairs sometimes do.
This gives no support for a direct greedy decoder.

The final report will give the defect-product identity underlying the search,
the exact search scope, and a compact-circuit fingerprint implementation route
that removes the 2^n table factor for fixed-error search (without changing its
exponential dependence on growing t).
