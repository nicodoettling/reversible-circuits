# Short identity extraction

Started 2026-12-15 18:44:58 UTC, baseline c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b
with the prior 34-file lazy-clock delta already present. Preserve it.
Target global uniform labeled ordered words of length m and product g
in S_N, rightmost-first. For identity take m even. Host law is uniform
length-M identity words, with a separate perturbation estimate for TV
error. The extractor must return literal increasing positions. No kernel
changes or Monte Carlo mixing estimates.

Test the naive fixed mask and repeated-pair shortcuts, an exact new
endpoint sampler using concurrent groups of hidden choices in a lazy
prefix, and a likelihood correction followed by literal embedding.
Key risks are conditioning on actual step counts before reconstruction,
revealing the donor position when groups overlap, a rare but costly
unmatched tail, and ignoring endpoint bias of the host prefix.

Enumerate tiny prefix transcripts and completions, every selected gate
of reconstructed words, simple deletion counterexamples, all tiny bridge
laws including S3 m4, S4 m4,6, nonidentity endpoints and boundary cases.
Test scaled examples with fixed seeds. Commands, parameters and machine
outputs are recorded in the report and results.jsonl. Promote only after
a proof check, with exact-law, expected-cost and extraction scope separate.
