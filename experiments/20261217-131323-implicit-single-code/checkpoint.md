# Recycling and motion

Use one common reserve Q! 2^(3m/2) for Q=min(N,m). At v take
only a radix v, use v times the connected index plus that digit
for the lower assembly. Thread the remaining reserve through each
child in order, at the same size before and after each. At return,
take the remaining (v-1)! 2^(t+g) symbols for the promotion, and
return the entire digit v! 2^(t+g) to the pool. Undo siblings in
reverse. The stack of consumed v's is strictly decreasing.

Write a single valid rank as ceil(log2 N)-bit digits with the short
digit first. The cursor stores left prefix and right suffix comparison
flags against V-1. Each crossing redraws one digit, with invalid
outcomes mapped to holds on the digit. Move the boundary regardless.
A persistent motion occasionally reverses and a symmetric reflected
motion is also possible. Only the old cell and two neighboring flags
are needed. A complete passage from the left to the right endpoint
and back contains an exact refresh event. Take the last departure
from the left before reaching the right. If its leading bit was drawn
zero, every other update until the next leading proposal succeeds.
When that last proposal is valid the code is exactly uniform. This
is an observable event of probability at least a quarter.
