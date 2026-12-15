# Exact-certificate role: coordinator transcription and execution receipt

Worker role: `/root/exact`. Verdict: **keep** algebraic certificates after
coordinator execution; no worker-executed computation is claimed.

Tool limitation: the worker reported no filesystem, execution, or collaboration
tools. It could not create the assigned role artifacts or run its proposed
script. No halfway artifact was received. The coordinator wrote the shared
checker from the claimed identities using the repository's rightmost-first
convention and recorded all results in ../../results.json.

Certificates supplied:

1. A=T_(12->3), B=T_(34->5): ABA has a cubic control term, so it leaves NCT.
2. NOT_1 CNOT_(1->2) NOT_1 CNOT_(1->2) NOT_2=e (length five).
3. (T_(12->3) T_(12->4) T_(13->2))^3=e (length nine, pure Toffoli).
4. An ordinary Toffoli is N/8 disjoint transpositions; on n=3 the pure
   alphabet is three star transpositions, so odd identity lengths are absent.
5. Fully controlled positive/negative cube-edge gates admit the frozen
   star-cycle identity family described in ../../proof.md.

The proposed worker evaluation loop acted left to right. The coordinator
rewrote evaluation as rightmost-first and explicitly checked the cubic formula
and the order-three map, retaining identity claims but correcting the latter's
coordinate expression. Checked dimensions and exact commands are in the raw
results. The cube-edge check enumerates star-edge orders after the proved
minimal-factorization reduction; it is not misrepresented as exhaustive
enumeration over the full cube-edge alphabet.

Additional independent controls: the coordinator verified 27,120,3936 identity
words in S3,m4; S4,m4; S4,m6, and every width-two Boolean ANF compilation.
No shared sampler code changed, no Monte Carlo claim is made, and no finite
success is promoted to an asymptotic constant-window mixing theorem.
