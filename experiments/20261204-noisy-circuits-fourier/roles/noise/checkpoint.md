# Noise audit checkpoint

Date: 2026-12-04. Starting commit: `48a1e832deb161c7149af3f08755bc7e632b69bc`.
Scope: full gate descriptions; no secret input/output-only interface. The
user's current request authorizes this cryptographic investigation, separate
from the historical mixing-only GOAL_SPEC. This worker edits only its role
directory. No sampler implementation or stochastic experiment is planned.

Read: PROJECT_MAP, HANDOFF, GOAL_SPEC, the project sampler skill and its
sampling/experiment references, the October 29 noisy-bridge report and LC1-v3
proof, and the December 4 compact-assumption audit.

## Claims derived so far

1. For products acting rightmost first, replacing `g_i` by `h_i=e_i g_i`
   transports faults to the total endpoint as
   `eval(h) eval(g)^-1 = product_i P_i e_i P_i^-1`, where
   `P_i=g_1...g_(i-1)`. A replacement of one transposition has relative fault
   supported on at most four points. Thus t replacements of an identity word
   produce an endpoint moving at most 4t points. Later product-preserving
   moves preserve that endpoint, so cannot remove this semantic signal.
2. The corresponding compact NCT bound fails: a NOT gate moves every input.
   Conjugation preserves this number of moved inputs, but not gate locality.
3. Independent uniform gate replacement at rate eta multiplies the
   first/last equality bias exactly by `(1-eta)^2`, between any two source
   laws. Hence constant noise does not cure the existing short-time attack.
   General fixed-coordinate biases survive via the same commuting-average
   decomposition as the already accepted October LC1 theorem.
4. The entire identity-word set is not an ordinary uniquely decodable code:
   its minimum Hamming distance is two whenever the involution alphabet has
   at least two elements and the even length is positive. Pair seeds exhibit
   large nearby lists. This does not refute average-case decoding of a
   separately designed subcode.

Next: state the exact Hurwitz fault transport, distinguish before-rewrite
and after-rewrite noise laws, and specify a useful search experiment with
explicit unresolved distance and efficient-verification obligations.
