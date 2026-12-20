# Two-tier routing: checkpoint

20 December 2026. Q109 charges sqrt(N) full predictions at a middle
transition. New sufficient interface: two much cheaper lists predicting
only complementary partial addresses of the opposite endpoints, plus
an arbitrary fixed-saving full reader on just one side. No demand to
choose correctly from the lists with a cheap reader.

Work in charts (A,U,t), (B,V,s), |A|+|B|=n-b, |t|=|s|=b.
For each fixed t and each proposed B(x) build one literal permutation
carrying x to a slot in the bucket (A,B(x)). Use a sequence of
single-coordinate changes from U to B(x). Each transition enumerates
at most 2^|B| completions, paying only the B reader. Sort and assign
by short tags *inside the printed circuit*, no per-bucket offset table.
Repeat symmetrically for y. For correct proposals the records now
meet in the same bucket and a list of all slot translations suffices.
Use the full expensive reader only to select among literal composed
permutations at the end, by Q110.

Wrong proposals can make huge piles. Across source slices there
are O(N/2^b) overloaded piles per position. A second moment check
on the *true* projection loads bounds the true loss there regardless
of which positions are overloaded. Random binary tags, fixed by
conditional expectation, separate the records on the smaller piles
up to sparse losses. Working through literal prices and the precise
additional profile condition next. No general reduction from just
two high-price full readers yet.
