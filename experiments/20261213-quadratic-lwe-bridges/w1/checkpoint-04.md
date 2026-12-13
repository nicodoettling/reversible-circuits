# W1 checkpoint 04, O1 test correction

13 Dec 2026 UTC 21:05. The F2Q reviews are complete at the hashes in review-f2q-01.md and review-f2q-s-01.md, with review-f2q-s-clarification-01.md correcting wording in my report only. Optional O1 statement [freeze-stream-01](freeze-stream-01.md) and source [c1_stat_stream_v1.py](c1_stat_stream_v1.py) prepared. A test failure follows.

Exact coordinator report.

> J016 incomplete, exit 1 with cleaned normal helper return at 21:05:01 UTC base 51c77ea3582bed82492ca6880cd51af0549ef99b. Minimal fixture ran out of values at check_stat_stream_v1.py line 244 callback next(values), c1_stat_stream_v1.py line 236 c=take(m.w). Inspect jobs.json J016. Likely missing a forced-rank draw, preserve old script and rejected fixture, publish v2 harness and distinct JSON under new reservation. Check all scripted consumption before retry.

**Rejected** tape budget in [check_stat_stream_v1.py](check_stat_stream_v1.py) SHA-256 101a4ef7a4b0b1ec4b2320eb4cfe124a92721fe6951291665fc7d39766162a62. At k=a=1,q=2,r=t=1 the minimal fixture gave only J and three coefficient draws, four requests in total. The actual calls have widths (15,1,1,15,1), covering J, two non-A coefficients, one unrecorded A index rank and its coefficient. The rank has one completion but still consumes a draw. The exhausted callback was the fourth value being used as that rank instead of as the final coefficient. This also invalidates the first-turn diagnostic count of controls alone at width u+precision. For t=1 the rank width is identical and the implementation uses one extra rank per A class. The assertion must include ak extra requests. No result file was created. All evidence claims depending on this run remain open.

Other scripted inputs checked by hand. At p=9,r=7,t=5 the initial 1+2p+4p index requests and 2p raw prefix coefficients are distinct widths. A successful tail has 45−5=40 coefficient requests and ten unrecorded A ranks. A missing or overflow tail needs none. The grid test calls exactly one rank and the CRT count needs no random input. The public cap and one-way completion logic remain unchanged.

Next publish a distinct version of the checker which validates exact widths for the complete minimal tape at both extreme legal ranks and corrects the t=1 aggregation. Retain the J016 trace in the coordinator ledger. Do not infer success from the partial test.
