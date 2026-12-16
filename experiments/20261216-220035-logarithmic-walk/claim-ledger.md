# Claim ledger

An author proof here is pending independent mathematical review. All
products act rightmost first. The model uses explicit N and m.

claim | status | assumptions | evidence/artifact | independent check | action
--- | --- | --- | --- | --- | ---
Sorted transfer intervals give equal counts including exceptional tapes | proved by author | full transposition alphabet with tagged holds, endpoint check | Section 35 (LW.2–3), records.py | enumerate actual tapes and separately the public leaves, check all final decks | retain
Validity at least 1/(2e²(T+1)) above M_N | proved by author | sorted sizes, fixed name ties, two rounded phases, (EX.1) for other endpoints | Section 35 (LW.4) | rational initial, transition, floor and terminal tests, independent even identity lower bound | review leading coefficient 7/2
Padded cutoff v=O(m/ln N) in the intermediate range | proved by author | first-slot decomposition, (TJ.2–3), (SC.2), (FB.4) marked series with changed widths | Section 35 (LW.5), stream.py | compare exact and deliberately padded ranks on S3 length eight | retain the invalid description terms
Polynomial-space connected unranking | proved by author | all transpositions, counts to specified endpoints | Section 35 (LW.6–7), stream.py | literal enumeration through S4 length six and previous last-letter counts on S5 and S6 through length eleven | check determinant and finite differences
Stationary uniform display and (LW.1) | proved by author | consistent lifted states, equal valid multiplicity, polynomial random-access storage | Section 35, Lemma 29.2 rank clock, walk.py | all states and choices in small exact reversible and directed clock tests | preserve distinction between word and lift
Early rejection and fixed cleanup | proved by author | independent candidate, fixed post-decision duration, half laziness | Proposition 35.3, serial.py | finite variable-time occupation, serial versus whole integer widths | retain
Arbitrary cleanup preserves exact uniformity | refuted | candidate-specific cleanup | serial_check.py variable, serial.jsonl | explicit three unequal occupation weights | reject
Serial ticks until success | empirical | fair-bit model simulated by seeded Random | serial.jsonl | one byte replay of three seeded trajectories | no timing extrapolation
Polynomial mixing across all intermediate lengths | unresolved | current bound contains exp(O(sqrt(m/ln N))) | Section 35 | finite cutoffs can reach maximum support | seek a cheaper connected decoder
