# Final role jobs and integrated normal entry points

All jobs were serialized, with the same pinned bounded.py, run.json and /usr/bin/python3 -B documented in bounded-smoke.json. Every row completed with exit 0. No result depends on a stochastic histogram for its asymptotic guarantee.

| Reservation | Reproducible child command under the experiment root | Limits and pre-run bound | Raw |
| --- | --- | --- | --- |
| REF-04 | r3-reference/check_retry_v2.py | 60s / 0.25 GiB. ≤8,448 forced rank failures per API, small trace probes and two finite capped laws. | r3-reference/ref-04-results.json |
| ACCURACY-01 | r1-star/check_accuracy_v1.py --output (role)/accuracy-raw-v1.json | 90s / 1 GiB. All 2^14+2^16 binary words, finite walk rational data and three production seeds. | r1-star/accuracy-raw-v1.json |
| R2-03 | r2-triangular/check_front_v1.py --source-commit 01a0f5355e3582be049b8fe70a169fc6bbd449a6 --out (role)/front-results-v1.json | 90s / 1 GiB. ≤59,049 words for full moment enumeration; ≤31 killed-chain states; n≤6 production. | r2-triangular/front-results-v1.json |
| REF-05 | r3-reference/check_front_accuracy_v1.py | 60s / 0.25 GiB. ≤16,384 literal words in one exhaustive mixture, ≤31×31 exact systems. | r3-reference/ref-05-results.json |
| COORD-02 | coordinator/check_integrated_v1.py (role)/integrated-raw-v1.json | 90s / 0.75 GiB. Longest word n=5,L=600000, ≤32 small row images for validation, two selected strict high-precision modes forced to choose their profitable branch. | coordinator/integrated-raw-v1.json |

The high-precision and exact production traces record all forced choices explicitly. They check code paths and identity, alongside independent full-fiber and fair-tape tests of the finite laws. The proofs give the TV and runtime bounds.
