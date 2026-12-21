# Alternating-factor checkpoint

2026-12-21, role 1, checkout 146675c. [Contract](../plan.md),
[feedback](../binary-route/feedback.md), [Q26](../two-charts.md).
Take private sets L,R of sizes m,p and a common alphabet A of
size q, with q a fixed power of two (q=8 suffices). U permutes
LA and V permutes AR, leaving the other bank untouched. Rightmost
acts first. Every NCT word has an alternating decomposition with
constant overhead per gate. Seek the factors from P, not from
hidden wires. Keep this distinct from mere cheap rendering.

**Four factors.** Write a putative P=V2 U2 V1 U1 as

    x -> (i,a),   (a,r) -> (b,t),   (i,b) -> (l,c),   (c,t) -> y

where x is an input LA value, r the input R value, l the output
L value, y the output AR value. For each b mark all a which can
reach it and all c it can reach. Glue overlapping sets separately
on the two sides. The resulting components I,J can be disconnected,
so one cannot require a single uniform row labeling.

Guess a constant number of witness pairs (r,t) and (i,l) and
the corresponding boundary x's and y's. The plan is to recover
exactly the small groups of x at fixed i,I and y at fixed t,J.
At each group replace actual opposite ports by local ranks. The
resulting complete bipartite array should be determined by two
lists of constant types. Test each allocation by multiplicities,
not by trying a name for every group individually. Regrouping
different I's into complete i's is allowed because b belongs to
just one I. Check all four permutations. Need the exact witness
recipe, especially when several b use identical port values.

**Longer products.** With an alternating transcript in the shared
alphabet, each bank defines a causal transformation from its input
and incoming messages to its output and outgoing messages. Endpoints
observe intersection of two sets of transcripts, not either set
alone. Test whether the distinct observable row and column types
can be lifted back to complete local transformations. At q=8 a
factorization with polynomially many layers costs poly(n) 2^(n/2)
on balanced private banks. Constant-layer synthesis alone will
not cover unrestricted inputs.
