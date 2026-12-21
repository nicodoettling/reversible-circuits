# Switch representations of prefixes, not whole time segments

21 December 2026 on 146675c with the direct drafts.
[Q175](../log-price.md), [history identities](history-rewrite.md).
**Unconditional deterministic progress test; no universal
passing bound.**

At each cut pick a row of public functions of **the
whole word**, with at most D columns. Starting at 1
and ending at A, require the row at t-1 times a
matrix of just the next letter to equal the row at
t on genuine words. This is a linear system modulo
the certified vanishing space. Keep only the matrix
of each transition. The intermediate functions are
never multiplied into the stored chart.

For any fixed chain the least Gram transfer at each
step minimizes the final mass over **all** transfers
of that chain, even though the objective involves
their product. Positive order of Grams is the key.
For a graph of alternative chains a separate shortest
path calculation upper bounds mass by products of
matrix inequalities, with no switch index in storage.
The [note](switch-chain.md) gives both rules, numerical
precision, public chart construction and a strict
saturated-width example.
