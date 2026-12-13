# Running the bridge algorithms

Use Python 3.14 with the standard library. The test interpreter was /usr/bin/python3 3.14.4. The reference code implements the mathematical bit algorithms. The space claims count an injective bit encoding of the live data, counters, indices, retained random bits and control. They are not measurements of interpreter memory. A test harness may collect the outputs to inspect them, but the streaming algorithms cannot consult those outputs.

Every random input below is a callback taking a nonnegative bit width and returning a fresh independent uniform unsigned integer of that width. The bits supplied across a call form one forward-only tape, including prefetched bits if any. Two callbacks in the static split model must use independent tapes. Supply fresh bits for every new word. The fixed integers in the diagnostic harnesses only reproduce tests. The proof assumes ideal fair input bits.

With this experiment directory as the working directory, put `coordinator`, `w1` and `w2` on the Python module search path. The essential C1 call and the exact signed comparator for example are

```python
import sys
sys.path[:0] = ["coordinator", "w1", "w2"]
import c1_small_v1
import stream_f2q_v1

def c1_bridge(k, take):
    yield from c1_small_v1.sample(k, take, d=2)

def signed_ideal(k, take):
    yield from stream_f2q_v1.sample(k, take, statistical=True)
```

A call returns literal pairs. C1 uses (tag, coefficient), signed rotations use (translation, sign bit). Keep that exact order. The first pair is the leftmost factor, applied last to a point. Use a word sink that processes each pair once. The bridge-law comparison never exposes auxiliary values or timing.

| Entry point | Inputs and default | Output and scope |
|---|---|---|
| [C1-small](coordinator/c1_small_v1.py) sample | k≥1, take, d fixed positive integer (default 2) | Streaming, exact prescribed length from k, optional length keyword |
| [C1R](coordinator/c1_replay_v1.py) sample | k≥1, take | Streaming, default p² ceil(log₂ p)², supply length for the other quadratic multiples |
| [C1P](coordinator/c1_probe_v2.py) sample | k≥1, first_bits, second_bits | Static split reference, full word tuple. The server and client functions implement the split. The statistical flag switches to uniform X on good draws |
| [O1](w1/c1_stat_stream_v1.py) sample | k≥1, take | Streaming statistical control at the C1-small default, negligible TV error asymptotically |
| [L1](w1/c1_law_v1.py) sample | k≥1, bits, optional L | Strict statistical reference with digit cap |
| [E1](w1/c1_exact_v1.py) exact | k≥1, bits, optional L | Exact uniform law, expected polynomial time at quadratic length, possible nontermination on exceptional tapes |
| [F2Q](w2/stream_f2q_v1.py) sample | k≥2, take, default length n² | Streaming, statistical=True gives the exact law |
| [F2Q-S](w2/stream_f2q_s_v1.py) sample | k≥2, take | Streaming expansion using DLWE-S |
| [F2Q-O](w2/stream_f2q_order_v1.py) sample | k≥2, take | Exact signed control in column order. Each item gives (slot, literal) |
| [Gate compiler](coordinator/gates_v1.py) c1 or f2 | k and the two fields of a valid literal | Clean reversible network with compact point encoding |

Use eligible multiples in a fixed positive quadratic length band for the combined claims. C1P takes at least two turns. Extreme tapes and tiny parameters test closure, with no claimed finite security level. The C1 implementation rescans a potentially enormous expansion many times, so a small space exponent can come at considerable runtime cost. It is a theoretical separation. Neither a practical parameter recommendation nor an unrestricted time comparison follows.

## Evidence runs

See [jobs.json](../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) for the actual serialized commands, run-base revisions, pre-run SHA-256 bindings, estimates, exit statuses and result hashes. Each computational job used the sealed bounded wrapper with a live admission check. The original filenames already exist. Never overwrite them. For the deterministic single-result drivers the positional final argument is a new basename in the driver's directory. The clean replay driver creates private temporary input trees from git blobs, runs the same argument vectors with their original result names inside those trees and compares exact bytes. Its own output must be a fresh name. The proof and raw evidence remain usable without an operational campaign. No previously recorded path grants permission to run a new job or reuse an expired lease.
