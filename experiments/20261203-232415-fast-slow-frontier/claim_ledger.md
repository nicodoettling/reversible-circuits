# Fast/slow frontier claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Conditional component switching CB.2--CB.4 | proved, inherited | even m<=c0N; k>=2; cap<=m/2 | unchanged conductance_obstruction.tex; original audit | coordinator checked uniformity and all bounds used; two excerpt auditors checked parameter substitution | reuse scoped dependency |
| Rare cap has mass in (0,2^-m] for EVERY Am<=N<=a0 m^1.5/log²m | proved | large even m, absolute constants | rare_cap_mixing.tex RC.1--RC.4 | independent r1/r2 derivations, nonempty matching witness | promote |
| Every stationary b-slot kernel has escape <=CN4^-sb | proved | sb=floor((K-b/2)/(b+1))+1>=2 | RC.5; old bounded-slot geometry | 4446 arbitrary-slot boundary checks in exact small fibers | promote |
| Worst mixing >=exp(c_bN/sqrt m) throughout band | proved | fixed b; uniform stationarity | RC.6, substationarity and Markov argument | r1/r2 independent analytic audits; 31 nonreversible exact escape checks | promote |
| Exponential ordinary gap upper bound | proved | reversible kernel | indicator Rayleigh quotient in proof | exact finite cut form and two-state check | promote with reversibility guard |
| All even C N^(2/3)log^(4/3)N<=m<=epsilon N are slow | proved | sufficiently large N, C large, epsilon small | Corollary explicit-slow-length-band | independent inversion by both auditors | promote broader parameter range |
| Almost all globally uniform starts are slow over whole new band | unresolved; not implied | new trap mass <=2^-m | report; old balanced theorem retained separately | conditional-start quantifier audited | do not claim |
| Growing b=o(N/(sqrt m log(N+m))) gives superpolynomial worst mixing | proved | same band; budget may grow | exact RC.5 and RC.6 | sb/log(N+m) divergence verified algebraically | promote scoped extension |
| Fresh-square V=D+c2/8 contracts at order N^-2 | empirical finite evidence | N3..10 only | fast-results.jsonl, preserved exact transitions | all 65 even nontrivial types | keep; no asymptotic inference |
| Fresh-square W=D+c2/128 contracts by 1/(50N²) | unresolved proof candidate | worker's branchwise adverse-event bounds | r3-fast/report.md | universal branch audit not completed | retain proposal, do not promote |
| V supermartingale through arbitrary intervening gates | refuted | q a 3-cycle, disjoint prescribed gate | exact increase 3/(4N²); report proof | N5..20 exact conditional instruction checks | reject shortcut to N^5 threshold |
| Many squares can be compacted with bounded density | refuted at specified scope | output supported on a contiguous K-square run; m-2K>=B | event count <=kappa m d^-K | seven exact small event-count identities | promote density obstruction, not mixing lower bound |
| Fast threshold lowered below N^6 logN in this pass | unresolved; not claimed | needs improved physical preparation or local transport | r3 report, endpoint-buffer predecessor | scattered-square issue and localization remain | retain current fast theorem |

Review is correlated internal analysis. Workers had no tools and saw supplied
excerpts; the coordinator read actual source proofs and executed checks. No
human or formal certification is claimed. Negative findings are retained.
