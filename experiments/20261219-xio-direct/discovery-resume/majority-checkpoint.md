# Q161 physical majority checkpoint

21 December 2026 on 146675c with the experiment delta.
[Q161](../weak-pool.md) Section 6, [array](../binary-route/array.md)
Section 4. **Positive construction.** Count by translations on
separate small counters, the largest prime powers <=4 ceil(log2(L+1)).
Their product exceeds L by the binomial coefficient bound on lcm.
Test a counter point by a conjugated swap and a commutator. This
leaves exactly a triple on the output labels, identity on all
other states. Reconstruct the strict threshold by a log-depth
circuit in the bit length, costing polylog(L+2) copies.

The [proof](physical-majority.md) yields linear times polylog
total operand cost in a physically expanded implementation.
For a small target, pin O(log log(L+2)) address bits after outer
substitutions, reuse those wires and restore them. This is not
a claim about a strict five-state alphabet at intermediate
times. [Strict width five](literal-majority.md) gives a separate
O(L^(23/5) polylog(L+2)) multiplier on the largest input cost,
using a twelve-copy carry and a three-copy parity on equal
stamps. No change in vote law, comparison invocations or repairs.
