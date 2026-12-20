# Claim ledger

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| Recycled code in O(m log N) bits | Conditional author proof | Section 36 connected bijection (IC.2) | Lemma 38.2, codebook.py | Literal words and inverse multiset checks, all small ranks through (4,4) | Promote for review |
| Stationary uniform rank from a single code | Proved | Integer interval, deterministic flags | Section 38, walk.py | check_cursor.py uses independent whole-integer arithmetic and actual bit branches | Keep |
| Persistent linear mixing in moves for constant error | Conditional author proof for words | (IC.1), explicit rank interpretation, fixed parity | Theorem 38.1 and (IC.6–7) | Passage checks on small intervals, phase parity audited separately | Promote for review |
| Reversible quadratic mixing in moves for constant error | Conditional author proof for words | Same code | Theorem 38.1 | Entire reversible kernel symmetry on 18 interval settings, independent endpoint hitting calculation | Promote for review |
| Successful passage is an exact uniform rank | Proved | Proposal monitor as written, independent fair bits | Lemma 38.3 | Exact equal output masses for every starting rank on finite passages, including reversals | Keep |
| Every small union of profiles exits in mean at most 20 | Conditional author proof | Contiguous intervals by (q,v) and specified high alphabet | (IC.3–5) | Exact congruence counts for each suffix class in grouped.jsonl and earlier cut witness | Promote for review |
| Profile readout with short updates | Proved for interval endpoints | Additional polynomial static index | Proposition 38.4 and observe.py | Exhaustive tiny ranks at each phase, 36,864 updated comparisons against binary search | Keep |
| Fast gate queries or near-linear full output time | Unresolved | Would require a faster decoder or different representation | Current readout is polynomial | No such data structure supplied | Retain |
| Universal fast mixing by editing few literal gates | Refuted | Stationary uniform output, worst-start regime of Section 27 | Earlier small-edit theorem | Here a single head digit changes up to m gates | Keep distinction |

## Audit details

A register passed through children has the same size, not necessarily
the same contents. Inversion must undo siblings in reverse order.
Ancestor sizes strictly decrease, so their product times the current
factorial divides the top factorial. The ordinary and tagged assembly
tables differ. The restrictions on isolated edges apply only at the top.

For phase mixing, conditioning on a single reversal anywhere in the
last L actions alone would leave the earlier parity unspecified. The
proof also requires all earlier actions in the block to be forward.
For exact stopping, a rejected equality proposal can leave the leading
value unchanged. A test just on the resulting value could bias the
suffix. The implementation uses the proposed value. The monitor
forgets any partial passage when starting the experiment.

The proof of uniform rank dynamics is independent of the connected
construction. The application to uniform words needs its exact
multiplicities. This is a new internal proof and finite audit with
no independent referee certification.
