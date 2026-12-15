# Exact obstructions to local-collapse shortcuts

Status: **refuted**, by explicit finite counterexamples in S5. Labels below are 0,...,4, products act rightmost first, and instruction (i,j,eta) has the original DM.3 meaning. These are deterministic compositions of common instruction maps, not claims about their typical random behavior.

## Local collapse does not imply full collapse

Apply the six instructions H in this order:

| step | i | j | eta |
|---|---:|---:|---|
| 1 | 1 | 4 | (0 4) |
| 2 | 0 | 0 | (1 2) |
| 3 | 0 | 3 | (1 4) |
| 4 | 2 | 2 | (0 3) |
| 5 | 3 | 3 | (1 2) |
| 6 | 1 | 1 | (3 4) |

The reference identity returns to itself. All 35 even permutations at absolute distance two map to identity. Of the 24 distance-four permutations, 21 map to identity and three remain at distance two. In particular the input tuple (3,0,4,2,1) maps to (4,1,2,0,3), the nontrivial three-cycle (0 4 3).

Thus radius-two collapse cannot replace all-root synchronization as a deterministic implication.

## Local collapse does not ensure a hybrid fixed root

Prepend the four instructions G:

| step | i | j | eta |
|---|---:|---:|---|
| 1 | 2 | 2 | (2 3) |
| 2 | 4 | 3 | (0 1) |
| 3 | 2 | 0 | (0 2) |
| 4 | 1 | 4 | (0 2) |

The composition H after G has no even fixed root. In particular it sends identity to (0 4 3) and that three-cycle back to identity. The exhaustive checker verifies absence of fixed points among all 60 even permutations.

Consequently a suffix that collapses the entire radius-two ball about its own closed reference does not guarantee a root after an arbitrary prefix. The full-synchronizing-half assumption in the existing hybrid proof cannot simply be replaced by local collapse or unique-root preparation.

## Surviving weaker fact

If a common-map composition F fixes p and collapses every same-parity deck at distance two from p onto p, then p is its unique same-parity fixed point. For any other candidate fixed q, choose a geodesic middle z with D(p,z)=2 and D(z,q)=D(p,q)-2. Nonexpansion gives D(p,q)=D(Fz,Fq)<=D(p,q)-2, a contradiction.

The audited D2 theorem and a union bound over O(N^4) neighbors therefore give unique-root preparation in O(N^3 log N). The second counterexample proves that this weaker property alone does not discharge hybrid-root existence.

## Reproduction

* search_local_collapse.py generated the first certificate using seeds 7823, 104729 and 982451653; the successful seed is recorded in local_collapse_search.json. This search is only a way to find the explicit certificate.
* verify_local_collapse_obstruction.py reconstructs literal original instructions, checks the closed reference, enumerates all even S5 inputs, and searches/minimizes the prefix. Its prefix-search seed is 104729.
* local_collapse_obstruction_checks.json records both exact certificates and checks. The proof of refutation is the exhaustive check of these finite explicit maps.
* fixed_root_existence_checks.json separately records that even length-two instruction strings can lack an even fixed root already in S3; this is a supplementary boundary observation.

Commands use Python 3.14.4, no nonstandard dependencies, at baseline commit ae4bfc43122cb495b03c754588730fa61727cf97.
