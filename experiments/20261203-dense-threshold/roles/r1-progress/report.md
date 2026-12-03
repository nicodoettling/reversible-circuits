# Progress role report

Coordinator transcription of the worker's analytic report and follow-up.
The worker had no tools and did not inspect files or execute checks.

## Proved: fresh-square progress

Normalize the reference entrance to identity. Let q have positive even
transposition distance b, moved support size s, and c2 two-cycles. Choose a
uniform transposition a and the two independent conditional instructions for
the reference gates a,a. The progress probability is at least

    (N-1)/N^4 * [s(s-1)-2c2] >= b^2/(2N^3).

For each misplaced label i, the first reference fallback (i,i,a) has
probability N^-2. On q it corrects i, giving q_i at distance b-1 from
identity, independently of a. Its moved support is s-2 for a two-cycle
label and s-1 otherwise. For an endpoint v of a still misplaced in q_i,
the second ordinary reference instruction places v at position v. All d
unused fallback choices are allowed, so it has probability d/N^2. It also
corrects q_i, reaching distance b-2. Average the number of eligible endpoints
over a. These events are disjoint, giving the displayed exact event count.
Since s>=b+1, 2c2<=s, b>=2 and (N-1)/N>=2/3, the lower bound follows.

## Proved: synchronization budget

The conditional progress probability is at least 2/N^3 while b>0. All
intervening common instructions are nonexpansive. With K=ceil(64N^4 log N),
adaptive thinning gives a binomial mean at least 128N log N. Fewer than N
successes suffice. A Chernoff bound and union over N!/2 entrance decks
give synchronization with probability at least 7/8.

The stronger b-dependent bound also gives a one-input mean square count
at most pi^2 N^3/12 by summing geometric waiting bounds at distances 2k.
This does not by itself remove the all-input logarithmic entropy cost.

## Required integration audit

Fresh labels must be uniform conditional on the past. Refreshing all equal
slots of a fixed disjoint pair grid is stationary and leaves its equality
mask unchanged. Joint conditioning over recolorings and instructions is
essential; a success bound averaged over labels does not imply a bound for
each realized labeled word. The preparation role separately supplied the
needed joint-density lemma. With that input, m>=C dK yields N^6 log N.

## Negative findings retained

For q=(123) and a disjoint reference transposition a, a single conditional
instruction leaves D=2, but each of the three misplaced-label fallbacks
turns the discrepancy into two disjoint transpositions. This happens with
probability 3/N^2. Thus D+alpha*c2 has expected increase 6alpha/N^2 for
every alpha>0. Such a shape potential is not a supermartingale under
arbitrary intervening gates. A fixed-reference-word improvement is not
refuted by this example and would need additional structure.

Nonexpansion alone cannot give a polynomial-size synchronization test set.
On a parity class any two distinct inputs have distance at least two.
Any map into two outputs at distance two is therefore nonexpansive. It can
agree on every proposed proper test subset and disagree elsewhere. This is
not a claim that every such map is an actual instruction composition; a
smaller certificate needs a structural theorem about those compositions.

The worker also proposed an adversary choosing disjoint intervening gates
adaptively to reset cycle shape. Its scope is broader than a fixed prepared
reference word. The coordinator does not promote its claimed asymptotic
sharpness, which used a finite-pattern formula without a complete symbolic
count. It is not a lower bound for the physical chain.

## Boundary checks and verdict

N=2 has one deck per parity class. N=3 has only a 3-cycle positive even
discrepancy; the explicit event probability is 4/27. For N=4, two 2-cycles
give event probability 3/32. Distance zero is absorbing. The bridge theorem
retains even-length and exceptional-case conventions from the root plan.

Verdict: promote the progress and synchronization lemmas; promote the lower
dense threshold only after joint-conditioning and inherited-route audit.
No further unconditional threshold improvement was found in the second pass.
