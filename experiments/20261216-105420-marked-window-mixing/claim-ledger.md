# Claim ledger

Single-session author derivations on 2026-12-16. Independent checks here
mean distinct calculations, without human or external referee review.
The proof is in [the new section](../../papers/transposition_identity_samplers/sections/marked_windows.tex).

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| Weighted cycle supply from k at least C N^(3/2) | proved | k/d below 1/2, sum of weights at most 3N | Weighted common neighbors lemma | counts.json compares the weighted path formula with literal four-cycles on 3,072 graphs with weights | promote |
| From any word the sweep gives polynomial density and constant completion probability at m at least C N^(3/2) sqrt(log N) | proved | (CB.7), Section 21 stationary preparation, single-group insertion | (MW.2–3) | Reviewed the reverse rank sum, recomputed the earlier supply checks, tested four-symbol tape inversion | promote |
| Decoding transfer preserves polynomial path density after erasure | proved | independent second endpoint before fixing its length, one common public record per comparison | (MW.4–6) | transfer.json, results.jsonl, two distinct initial tails per terminal test | promote |
| All endpoints have worst-case polynomial mixing at the new length, even for width two | proved | fixed-product uniform, half-lazy specified scan | (MW.1) | Conditional variance comparison and literal route tests through S4, counts.json | promote |
| At m at least C N log(N/epsilon), TV at most epsilon from a 1-epsilon fraction | proved | same walks, individual starts counted under uniform law | Most starting words theorem | Reconstructed the missing part of the variance as the exceptional proposal form, checked exact S3 perturbations | promote |
| Worst-case conductance is within a polynomial factor of minimum escape over subsets of the exceptional set | proved | m at least C N log N | paragraph after Theorem 24.3 | indicator test, stationarity and empty exceptional case | promote reduction |
| Windows of at most delta m slots are exponentially slow at a balanced family and at a specified sparse length for each N | proved | identity, uniform stationarity, moment bound from (SC.2) | (MW.7–9) and linear budget theorem | Unrestricted permutation DP minus the component of one label through seven labels and 24 gates, counts.json | promote |
| Logarithmic windows give all-length worst-case polynomial mixing | refuted | original identity model | linear budget theorem | Compare log N to the even rounded sparse length | reject |
| Worst-case mixing with logarithmic windows at m of order N log N | unresolved | typical input control alone leaves rare cuts | preparation condition following (MW.1) proof | Stationary-average telescoping in the typical theorem loses the exceptional set | keep as first question |

Historical caution. The August guide leaves irreducibility conditional and
polynomial mixing open. The later self-contained connectivity proof and
sparse traps supersede that assessment. The earlier overlapping-window theorem
counts completed draws and uses the entire word at short lengths. Its direct
implementation is known at long lengths via the marked exact sampler.
Neither the earlier endpoint smoothing theorem nor the direct sampler
supplies a worst-case short-window gap at the base length.
