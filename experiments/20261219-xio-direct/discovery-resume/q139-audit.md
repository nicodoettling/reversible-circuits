# Q139: partial base and recursion audit

2026-12-21, role 1, checkout 146675c with the shared draft.
[sampled-cut.md](../sampled-cut.md), SHA-256
f561d1c19d4702581186a0487580c8120d27f899668def2df62838c25ff16df9.
**Keep the base unconditionally and the transfer conditionally.
No blocking error found.** Independent single-reader check at
the stated scope. No assumption supplies the refresh operation.

## Frozen claim

Use the [December contract](../plan.md), N=2^n, any fixed
polynomial source bound s, positive distinct-wire NOT, CNOT and
Toffoli, rightmost acts first. For large n use independent local
permutations G on alphabets m=2^floor(n/2), k=2^ceil(n/2),
with single binary exchanges p or stays. Capacity T is the least
power of two >=max(1,6s). For fixed rational 0<eta<1/8 use
h=2^ceil((1/2+eta)n) iid uniform records before deduplication
and E=2^ceil((1-eta/2)n). The sufficient algorithmic operation
of lines 145-157, **not proved**, would imply exact same-wire
comparison B at eventual length 2^floor((1-eta/4)n).

## One exchange on arbitrary partial maps (54-125)

The four alphabets are different copies, including when m=k.
Within each bank label the high part has two positions, 0 and
1. The input factor and the **inverse** output factor have to
be bijections. Thus a common high name contains two input and
two output labels and exactly one of each low bit on each side.
Condition (139.1) is necessary and sufficient on the observed
pairs. No inequality follows merely from a missing observation.

* Each nonisolated connected component lies in one high-name
  group. In a component of size 2 by 1, a second output with
  an edge to an input already there would already be in the
  component, while an edge elsewhere would overfill the input
  shore. Thus a genuinely isolated output is necessary, and
  the reverse case is identical. Isolated vertices in these
  graphs are absent from **all** equalities on the low bits.
  Their arbitrary reservation cannot lose a solution. A
  connected 2 by 2 component need not have four graph edges:
  "full" means all its **positions** are occupied.
* Removing these groups leaves equal counts per shore and an
  even remaining size. A single-edge component means one
  distinct pair, even if several records project onto it.
  For counts A,B,C,D in binary order one can pair precisely
  min(A,D)+min(B,C) pairs of components. The unmatched count
  is |A-D|+|B-C| = max(|(A-D)+(B-C)|, |(A-D)-(B-C)|).
  Those two quantities are exactly the absolute single-edge
  imbalances on the two shores. The remaining isolates suffice
  iff both are within the stated bound. Remaining isolate
  counts have even parity since pairing removes two.
* The binary constraints are XOR equations on a graph. Given
  consistency, the two orientations per connected component
  are exhaustive and independent before imposing the budgets.
  A shore with two active vertices in a group already has
  opposite colors; a singleton needing a reserved isolate can
  always be completed. Thus only the four single-edge sums are
  needed. The dynamic program must keep **joint** sums; choosing
  orientations separately for the two high-name graphs would
  be unjustified. Its box bound and backtracking are polynomial
  in m k. Equality on unused labels is never imposed. Finishing
  the groups and numbering them yields literal bijections of
  the stated alphabets and checks every record simultaneously.
* Empty input, one record, either alphabet of size two, and
  non-power-of-two even sizes present no combinatorial exception.
  A stay is a separate alternative. The physical rendering is
  asserted only for the actual power-of-two alphabets.

## Sample and conditional transfer

**Lines 13-52.** There is room in the larger bank for all
operands, even for a gate using wires already there. Merge local
tables and count at most 2^T(m! k!)^(T+1) paths. The log of
the **pair** count is O((T+1)n sqrt(N)), whereas h E/N
is >=2^((1/2+eta/2)n). For each pair differing on >E points,
the independent draws miss all disagreements with probability
<=exp(-h E/N). Deduplication leaves precisely the same event.
For the transported version one uses capacity 2T throughout
the counting lemma, so the two compositions are simultaneously
covered. No independence of a data-dependent transport and D
is needed. The statement concerns the original uniform draws,
not independent redraws inside subproblems.

**Lines 127-187.** Occupied equivalence classes can be named
by their least record indices even when the bipartite graph
is sparse. Only *at most one* record in a cell is needed.
Changing bank names by H and undoing H at the other boundary
is free, because the two child endpoint G factors are arbitrary.
The normalized child tasks agree exactly on a score match.
This is true of the ordered lists of point values, not just
isomorphism of their unlabeled incidence graphs. The recursive
coupling can condition separately on both witnesses after
matching the scores; the child bound applies to each such
pair. Task closure follows by replacing the interval inside
either valid root path with the same sampled boundary data.
This is a fixed-D statement; the interval variant needs one
good event supporting **all** replacements, as explicitly
required. At a failed meeting the parent task is still exact,
so the lower bound on success applies afresh conditionally on
the entire past. No independence of the rounds is assumed.
After meeting use the same local choices. This proves the
displayed recurrence. With b0=ceil(C n/floor(log2(n+2))),
the log work is O((b0+log n)(1+log T))=O_s,C(n). Counting
recursions as well as local work is essential here.

**Lines 189-219.** The final path still agrees on D, and
only the final root error is charged. The original, exchanges
and replicated local maps are even for n>=4. The residual
P W^(-1) moves exactly the inputs' disagreement count many
**images**. [Q24 Section 1](../orbit-copies.md) suffices for
repair, and both poly(n) E and poly(n)(T+1)sqrt(N) have slack
against the claimed cap. Common-dummy comparison followed by
charging both endpoint fallback probabilities is sound. Public
length maximum, finite canonical enumeration, n=0 and n=1
exceptions are those of Q32. Statistical distance is negligible
in N after polynomially many calls with the two equivalent
spellings given, including different lengths. No conclusion
about uniformity of spellings.

## Check

Python 3.14.4, no randomness, standard library:

    python3 -B experiments/20261219-xio-direct/check_sampled_cut.py

Reran the author script, SHA-256
b7ffe7f7ea8e103d20703b133bde0853999dcc19dddf62b616ef3560894adac4.
It reproduced [the data](../sampled-cut-results.json) byte for
byte. There were 89,778 partial injections, 1,448 reorientations,
and 28,561 count quadruples. The independent proof above does
not rely on those finite sizes. The open part remains the
score operation at unrestricted capacities.

Independent finite cross-check, same checkout and interpreter,
standard library, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_time.py

[Script](check_time.py), [raw counts](time-results.json).
On 2 by 6 take all 1,440 incoming relabelings, use the exchange,
also try swapping images 0 and 3, restrict to a specified prefix
of size the enumeration index modulo 13, and deduplicate. For
each task enumerate candidate incoming relabelings independently
of the high-name algorithm. Outgoing relabelings exist iff both
projected equality relations agree with the requested ones,
since a partial bijection extends. Compare this answer with the
author routine and check every returned image. All 2,217 cases
agreed, 1,364 feasible and 853 infeasible. This is not exhaustive
over all partial maps on 12 points.
