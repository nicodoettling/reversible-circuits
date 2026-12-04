# Formal relation and analytic attacks

## Frozen candidate

Security parameter `n>=4`; half-length `h=n^2`, length `m=2h`, update budget
`T=m^2`, noisy error budget `t=floor(m/16)`. The alphabet consists of each
NOT, CNOT and positive-control Toffoli instruction once, with unordered
controls, so `d=n(1+(n-1)+binom(n-1,2))`. Gates and coordinates are public.
Products use the project's rightmost-first convention.

The source is iid uniform `C in S_n^h`, seed `B=C C^{-1}`, and the lazy exact
uniform same-product heat bath on nonwrapping blocks of lengths 2,3,4,5.
Publish only the resulting complete gate list `W`. In the noisy version,
choose exactly `t` positions uniformly and independently replace each by a
uniform instruction, obtaining `Y`. Replacements may coincide.

The clean relation accepts `(W,B',H)` iff `B'` is any length-m palindrome,
`H` is a sequence of at most `T` legal local equalities of the stated lengths,
and replaying `H` from `B'` yields `W` exactly. The noisy relation instead
accepts if replay yields `W'` with `d_H(W',Y)<=t`. The adversary does not
receive or need to identify the original seed, gate choices or random tape.

The candidate statement is that for every classical PPT adversary, its
probability of producing any accepted witness is negligible in `n` under
the respective source law. The decision seed-hiding game is not substituted
for this search relation. The schedules are an audit target, not a supported
security recommendation.

Local verification is polynomial: each old/new block pair touches at most
30 wires, a fixed constant; brute-force truth-table equality on these wires
is a valid conservative bound. A history is polynomial size. The exact
heat-bath generator is expected polynomial time by enumerating the constant
length fibers and sampling exactly. A bounded-time sampler must specify its
cutoff and resulting deviation rather than silently claiming the same law.

## Exact commutation probability of random NCT instructions

Represent a gate by target `a` and a set `A` of zero, one or two controls,
acting as `x_a <- x_a XOR product_{i in A} x_i`.

**Proved.** Gates `(a,A)` and `(b,B)` commute exactly when either `a=b`, or
both `a notin B` and `b notin A`.

Sufficiency follows directly because neither update changes the other's
control function (equal-target gates also leave all controls untouched).
For necessity take distinct targets and at least one cross-control. If only
one cross-control is present, set the other controls to one: one update
becomes NOT on its target and the other becomes a CNOT, which do not
commute. If both cross-controls occur, set all other controls to one: the
two updates become the opposed CNOTs on the two targets, which do not
commute. The chosen values are consistent even if controls overlap.

Let `D=1+(n-1)+binom(n-1,2)` and `p=(n-1)/D`. Conditional on distinct targets,
each independently selected control set contains the other target with
probability `p`; hence

    rho_n = Pr[two iid NCT gates do not commute]
          = (1-1/n)(2p-p^2) = 4/n + O(1/n^2).

For an iid h-gate seed half-word, the expected number of noncommuting
unordered pairs is `binom(h,2)rho_n`. A union bound shows that the entire
seed half-word is pairwise commuting with probability at least
`1-binom(h,2)rho_n`. This tends to one for `h=o(sqrt(n))`; the bound says
nothing useful for the frozen `h=n^2` schedule. Sparse pairwise interaction
is not an output-law theorem after `T=4n^4` heat-bath steps.

## Trace-cancellation recovery and its certificate budget

Consider words reducible to the empty word by two operations: swap adjacent
commuting instructions, and cancel adjacent equal instructions. A direct
algorithm searches for an equal pair whose intervening gates all commute
with it, moves the second copy left using allowed length-two swaps, and
removes the adjacent pair in a virtual active word. Repeat, returning failure
if no such pair exists. Every successful run supplies an auditable
cancellation ordering; failure is not claimed to prove nonreducibility by
all NCT identities.

Convert the cancellation ordering into a **fixed-length** history. In an
active word of even length `ell`, suppose the found copies occupy positions
`i<j` numbered from zero. The first stage uses `j-i-1` commuting swaps to
make the pair adjacent. Slide an identity pair to the front of the active
word across its `i` preceding gates while allowing its label to change:
in `(b,a,a)`, refresh the last two instructions from `(a,a)` to `(b,b)`.
The new triple is `(b,b,b)`; designate its first two entries as the moved
identity pair and its last entry as the original preceding b. This is one
legal **length-two** update. Repeating moves a doubled pair left while
preserving all preceding gates in the residual suffix. The total cost is
`j-1<=ell-2` updates. Keep the extracted pair as an inactive prefix and
continue on the residual active suffix.

For `m=2h` the total extraction cost is at most

    (2h-2)+(2h-4)+...+0 = h(h-1).

The result is a sequence of h adjacent equal pairs. Refresh each pair to
one fixed common gate using a length-two update. The result is an all-equal
palindrome, at a cost of at most h additional moves. Thus any word for which
this algorithm succeeds has a verifiable route to a palindrome of at most

    h^2

steps. Reversing this route is a valid any-witness certificate. For the frozen
schedule `T=4h^2`, the certificate always fits. No original seed recovery is
needed. Each selected pair can be found with polynomially many gate
commutation tests, giving a polynomial-time attack on this class.

Choosing the common gate from the first extracted pair saves one refresh,
so `h^2-1` suffices for `h>=1`. The clean bound `h^2` covers the empty case
as well. The common-gate improvement was independently suggested by the
noise worker and checked against the extraction proof here.
The coordinator identified that the earlier literal three-slot slide would
not be legal in a pair-only verifier and supplied the above pair-label-changing
two-slot replacement. It was independently checked here by tracking both the
extracted pair and unchanged residual suffix. The final proof uses only
length-two updates, including all commuting swaps. The existing numerical
route checks still test the earlier length-two/three implementation; no
computer validation of this final stronger pair-only construction is claimed.

This does not establish that the exact heat bath remains inside this trace
class. Equal-function local replacements can use NCT identities beyond
swaps and cancellations. Testing and retaining such obstructions is part
of this attack pass.

## Explicit obstruction to trace-class preservation

Let `a` be CNOT from wire 1 to wire 2 and `b` the opposed CNOT. They obey
`aba=bab` (both interchange those wires), but `a,b` do not commute. The
palindrome `abaaba` admits the single length-three update

    abaaba -> bababa.

The new word still computes identity, since `(ba)^3=id`. It has no equal
adjacent pair, and every equal pair has a noncommuting opposite gate between
it. Consequently the trace algorithm immediately fails. The example embeds
unchanged in every `n>=2`, including the frozen domain `n>=4`. This is a
positive-probability exact heat-bath transition, not a surrogate move. It
refutes universal preservation of the trace-reducible class, but it does
not establish frequent failure on the main growing ensemble or defeat a
more capable identity-template attack.

## The pair-only compact NCT bath is efficiently invertible

This is a different, weaker kernel than the frozen `{2,3,4,5}` candidate.
It is a rigorous negative control, not a break of the full candidate.

### Classification of every length-two NCT fiber

**Proved.** For the positive-control NCT alphabet, a two-gate product has
exactly one of the following fibers: all doubled gates if the product is
identity; the two orderings of distinct commuting gates; or one ordering of
two distinct noncommuting gates. In the commuting case the two orderings
are distinct; distinct same-target gates are included.

Work chronologically for this proof; reverse lists to match the project's
rightmost-first notation. A gate targeted at wire a changes that coordinate
by a nonzero squarefree positive monomial `P_A`, possibly the constant one.
Two distinct-target gates change exactly those two output coordinates as
Boolean functions: the first increment persists because the second targets
another wire, and the second increment is a nonzero monomial composed with
an invertible map. Two same-target gates change only that coordinate, by
`P_A XOR P_B`; this is zero exactly when the two instructions coincide.
Thus the set of output coordinates that differ from their input values
identifies zero, one or two distinct targets.

For one target, uniqueness of the algebraic normal form implies
`P_A XOR P_B=P_C XOR P_D` with A!=B and C!=D only when the unordered
instruction pairs coincide. For two distinct targets, fixing their order
determines the first instruction uniquely from its final coordinate
increment; the second is then determined by composition with its inverse.

It remains to consider opposite orders. Suppose the first order applies
`g_a` followed by `g_b`. The final increment of coordinate b is
`P_B` with the substitution `x_a <- x_a XOR P_A`. If a is a control of
`g_b`, this equals

    P_B XOR P_A (P_B/x_a).

The first monomial contains `x_a`; the second does not, because neither
factor contains it. Both are nonzero positive monomials. They are distinct
in algebraic normal form and their XOR cannot equal the single positive
monomial required of an instruction on b applied first. Hence an opposite
order is possible only if a is not a control of `g_b`, in which case that
first b-instruction must be `g_b` itself. Comparing coordinate a now gives
the symmetric conclusion: b is not a control of `g_a`, and the a-instruction
is unchanged. These are precisely the commuting pairs with distinct targets.

### Complete trace cancellation, not merely a heuristic

Consider words modulo swapping adjacent commuting symbols; an equivalence
class is called a trace here. On traces, allow deletion of two equal symbols
whose intervening symbols all commute with them. This is equivalent to
bringing the equal symbols together by swaps and deleting their adjacent
pair. Deletion decreases length by two, so it terminates.

The following local diamond check proves confluence on traces. Given two
possible deletions, if their pairs use disjoint positions, performing either
deletion leaves the other eligible; deleting both yields the same word. This
also covers crossing and nested intervals, since deleting symbols cannot
introduce an intervening noncommuting symbol. If the pairs share a position,
their symbols are equal. Up to context the only nontrivial configuration is

    a U a V a,

where every symbol of U and V commutes with a. Deleting the first or the
last pair gives `U V a` or `a U V`, which represent the same trace. The
choice of an adjacent-swap representative does not affect a reduction:
one may track the two selected occurrences through a swap, and their
eligibility is unchanged unless the swap brings them together, in which
case it realizes the same deletion. Thus the diamond check is well-defined
on trace classes.

For completeness, termination plus these local diamonds gives unique
irreducible traces by induction on the sum of lengths of two proposed
reduction branches: compare their first deletions, join at the local diamond,
then apply the induction to the strictly shorter branches. No external
normal-form theorem is required.

The empty trace is therefore the unique reduced trace of any word obtained
from an empty word by equal-pair insertion and commuting swaps. Replacing
`aa` by `bb` preserves it, because either pair reduces to empty in the same
context. Starting from a palindrome, every pair-only heat-bath output has
empty reduced trace by the fiber classification. The greedy cancellation
algorithm must consequently find an eligible pair at every nonempty stage
and reduce it completely, regardless of which eligible pair is selected.

Combine this polynomial-time complete reduction with the fixed-length
certificate construction above. Every pair-only output can be routed to
some palindrome in at most `h^2` moves, without knowing its original seed
or history. In particular its clean any-witness assumption is refuted
for every source update count `T>=h^2`, including the frozen numeric
schedule if used with this pair-only kernel. This is a true polynomial
attack on that variant at growing n, not an extrapolation from small tests.
The full kernel's length-three braid update escapes the proof's invariant.

## Noisy repair by noncrossing matching

Let `F_m` be the set of length-m words that reduce to the empty word by
adjacent equal-gate cancellations alone. Every such reduction defines a
noncrossing perfect matching of equal symbols, and conversely every such
matching supplies a cancellation ordering, by recursively removing an
innermost pair.

For an observed word `Y`, the cost of matching positions `i,k` is zero if
`Y_i=Y_k`, and one otherwise: choose that common gate or either observed
gate respectively. Any other common gate cannot improve this cost. The
minimum Hamming distance to `F_m` therefore satisfies the exact recurrence

    D[i,j] = min over k=i+1,i+3,...,j of
             1[Y_i != Y_k] + D[i+1,k-1] + D[k+1,j],

with empty-interval cost zero. Noncrossing forces the two residual intervals;
choosing their independently optimal matchings proves the converse. Dynamic
programming costs `O(m^3)` operations and `O(m^2)` space and reconstructs a
closest word. Whenever the result is at most t, this word and the h^2 route
give a valid noisy any-witness answer under `T>=h^2`.

This target language is restricted; optimality here is not optimality over
all identity words or all short-history endpoints. It never suffices merely
to report distance at most t without the actual legal bounded certificate.

One quantified control distinguishes this attack from a universally trivial
repair. If Y is iid uniform over an alphabet of size d, then the union bound
over at most `Catalan(h) d^h` freely cancellable words gives

    Pr[d_H(Y,F_{2h})<=t]
      <= Catalan(h) d^{-h} sum_{j=0}^t binom(2h,j)(d-1)^j
      <= 4^h 2^{2h} d^{t-h}.

For frozen `h=n^2`, `t=floor(h/8)`, `d=Theta(n^3)`, this upper bound is
`exp(-Omega(n^2 log n))`. This concerns a uniform-word control, not the
actual identity-source ensemble; it proves no hardness there. At T=0,
every correctly generated noisy palindrome is within t of `F_m`, and this
decoder succeeds, as required by the existing fixed-T exclusion.

## Audit of the deterministic sampler-map interpretation

The coordinator's candidate OWF map can use fixed-size random slots for
the seed, every lazy/window/fiber choice, and the optional t corruption
positions and replacement gates. Exact finite choices use rejection
sampling; cap their rejection trials at a polynomial cutoff and label every
abort output distinctly from every valid circuit output. The cutoff can
make total abort probability negligible, while giving every valid finite
choice a supported nonabort tape (accept its encoding on the first trial).

Any preimage of a valid output gives the replayed legal history and, with
noise, at most t discrepancies. Conversely any accepted relation witness
can be encoded as a supported sampler preimage: rank each legal block in
its polynomially enumerable fiber, choose the corresponding lazy/window
draws, and pad short histories with holds. In the noisy case mark every
disagreement; if fewer than t exist, mark additional agreeing positions
and choose their replacement equal to the observed gate. Encode the
palindrome half-word in the seed slots. Thus the any-witness task and
inversion of this explicit sampler map are polynomial-time equivalent on
valid outputs, with negligible distributional discrepancy from the exact
unbounded sampler.

This is a formal OWF-family candidate, not an OWF proof. Trivial inversion
of tagged aborts contributes only their negligible mass. Unlabeled aborts,
or a finite-choice encoding that omits legal ranks, would invalidate the
stated equivalence. The polynomial exponent for exhaustive local fiber
ranking is large; practical implementability is a separate issue.
