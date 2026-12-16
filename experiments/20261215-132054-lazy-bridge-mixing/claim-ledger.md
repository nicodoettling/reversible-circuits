# Claim ledger

Single-session internal proof review. Each row concerns the conventions in
plan.md. For endpoint g, require sign(g)=(-1)^m and replace identity by g.
The proof is in the manuscript section lazy_clock_mixing.tex. The finite
calculations check particular identities independently of the deductions.
There was no external, human or formal verification.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Weighted square supply, O(1/q) column sum | proved | k=floor(min(m,N^2)/16), q=k/N^2, q^4 N large | Weighted fourth trace and degree-rank sum | check_supply.py, supply.json | integrate |
| A random Hurwitz passage improves the uniform branch to constant mass | proved | q^2 N much larger than log N, weak stationary supply, retain good outputs only | pair averaging and reverse column count | check_carry.py, carry.json | integrate |
| Stationary suffix sweep and two constant instruction blocks | proved | amplified gate supply, m at least B N^2/log N | symmetric completion and descent by size | literal set evolution tested by check_clock.py | integrate |
| Clock monotonicity and fixed-length comparison | proved | common unchanged constant block and common product | crossing and splice lemmas | exhaustive S3, seeded S3 to S7, clock.json and complete encoded routes in interpolation.json | integrate |
| Full pair and K345 polynomial mixing including quadratic length, all feasible endpoints | proved | previous rows, endpoint estimate (CB.7), bounded-window pair connectivity | comparison by expected visits | arithmetic and conditioning audit in report.md | integrate with coarse rate |
| Old DM.3 all-root threshold at N^3 log N | unresolved | unmodified common maps | new proof uses a different auxiliary space | earlier S5 obstructions persist | keep separate |
| Sharp transition, all-endpoint N log N mixing | unresolved | shorter lengths | no new lower bound | existing rare-cap band retained | continue local chain |
| Independent lazy placements synchronize with probability at most exp(-c N^2/t) in the stated short range | proved | iid placements, all decks | Proposition on the cost of a constant map | exhaustive free assignment images in clock.json | retain as a method obstruction only |
