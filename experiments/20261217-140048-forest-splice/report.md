# A walk that reconnects circuits

[Explore six wires](explore.html) · [Proof](proof.pdf) · [Code](walk.py)
· [Claim ledger](claim-ledger.md) · [Reproduction](run_manifest.md)
· [Files](changed-files.md)

Target the full uniform law on ordered words of m transpositions of N
names multiplying to the identity, acting rightmost first. Throughout
N is at least 2 and length is even. The empty word and N=2 have trivial
walks. At length two the two copies of one swap just need their labels.
Odd lengths are impossible by parity.

**Status.** The elementary fold is self-contained. The forest proof for words assumes the marked conversion in Section 36,
Lemmas 36.2 and 36.3. We use its interface (FS.3) to connect smaller circuits.
Independent proof review is outstanding. The historical AGENTS.md discussion of
open mixing concerns a separate chain that edits short literal blocks.

## Try one move

In [the explorer](explore.html) start with three separate pairs. Advance
through the six swaps to see every signal return. Choose **Connect four
wires**. Keep the two lists of names and gate positions fixed.
The same three packets of times have changed jobs.

| Gate positions | Separate pairs | Attachments to root 1 | Swaps after connection |
| --- | --- | --- | --- |
| 1 and 4 | 12 twice | wire 2 | 12 and 12 |
| 2 and 5 | 34 twice | wire 3 | 23 and 34 |
| 3 and 6 | 56 twice | wire 4 | 24 and 14 |

Here 12 denotes the swap (1 2). The assembly first marks two positions
on each child circuit. These are touches of one wire, pending connection.
Adding the parent joins and splits the cycles through the marked sites.
A tree edge records an attachment, so its two swaps can be different.
The resulting first half has product (1 2 4 3), and the last half
(1 3 4 2). Change the branch containing 2 to include 3 and leave
4 separate. The new list is 12, 23, 34, 24, 12, 34.
[The test](check_moves.py) makes both changes via actual one-setting
transitions. The controls show possible choices, with no attempt to
simulate transition probabilities by which buttons are displayed.

## An elementary move that makes this very jump

Try [fold.py](fold.py) to work directly with the gates. The rule is
independent of the marked-graph construction. For each pair, the first
slot grows a cycle, and the second releases the same name. In the example
start with 1. Insert 2 after 1, 3 after 2 and 4 after 2. At time four
the cycle is (1 2 4 3). The predecessor of 2 is 1, so swapping 1 and
2 removes 2. Next remove 3 using (3 4) and remove 4 using (1 4).
The slider in the explorer shows each of these steps. No sampler for
connected words is needed.

Hold with probability 1/2, then on the active step pick a slot. If it
belongs to one of at least two isolated pairs, fold all of them. If
there are no isolated pairs, try to unfold the component at the slot.
Otherwise hold. See Proposition 39.4 for the recognition scan, choice
of orientations and acceptance rule. A forward choice and its matching
reverse both have mass k/(m max(L,R)), with k pairs, L possible choices
of orientations and insertions, and R possible lists of unused wires
to restore. Unused names matter for detailed balance.

For N=m=6 this elementary kernel leaves the three-pair class with
probability 1/2, including laziness. For the displayed pattern with
N=100 the acceptance on an active proposal drops to 1/380. Six identical
swaps are frozen. Complete enumeration at N=m=6 found only 12,330
mobile words among 72,315, with 21,960 ordered off-diagonal transitions.
[Exact masses](fold.jsonl) match their reverses on every tested fiber.
This kernel is distinct from the forest walk below, which has a different
escape probability and a guarantee for all cuts. Their equal mixture
inherits at least half the word walk's gap.

## Why this representation helps

Each tree is a connected circuit on a specified set of names and slots.
A child owns a nonempty even packet of slots and a choice of one name
in its subtree at each such slot. Give each edge a bit. Counting forests
with two orders in which parents precede children gives exactly
(N!)² copies in total per unit of word count, including after fixing
the component sets and their slots. Those orders are for counting.
The operational shuffles of wires and times have different jobs.

The first decision fixes the number q of isolated doubled swaps and
the number v of used names. Its weight is the exact number of words
in that class. A change reuses both lists and keeps the first min(q,q')
pairs. The remaining lists feed a recursive choice of component size,
number of slots and number of tagged positions. Each choice is weighted
by the number of completions. Formulae (FS.4–5) compute the weights
without ranking any word. Leaving all but a bounded number of packets and
tree edges untouched cannot change q by much. The first decision
is what lets the walk cross a large range of q in one step.

## Two implementations

**Ordinary gate lists.** Hold with probability 1/2. Otherwise expose a
random assembly conditional on the word. Choose equally among refreshing
the first decision, one wire switch, one time switch or the settings
at a single address. Read the resulting word. When opening a word,
choose the next component proportionally to its size, choose the root
uniformly and apply the inverse marked conversion with uniform upper
decorations. A particular preimage alone would not justify reversibility.
With this conditional law the stationary two-word flow is the joint law
of two readings sharing all unrefreshed settings. Exchanging the refreshed
values leaves it unchanged. The independent settings give the variance
bound (FS.6), including for cuts within a profile. For N at least 3 and
m positive the gap is at least 1/(8m). Mixing to error ε takes
O(m(m log N + log(1/ε))) steps. An entire step costs expected
polynomial bit work in m and 1+log N.

From **each word** in a union S of profiles the exit probability is
(1−ν(S))/8 for ν the uniform word law. In particular at N=m=6,
43,200 of the 72,315 words are connected on four names. The chance
of reaching any of them from the three-pair example is 120/1607,
about 7.47% including laziness. This is a class probability.

**Stored instructions.** Keep all independent choices, including unused
ones. On the active half-step choose one of the same four classes uniformly,
then a single setting in it by padding its index range to a power of two.
Excess indices hold. A weighted setting moves on a table of short cards.
Each card in row j has mass proportional to 2^j. A biased move between
rows with a fresh column gives the exact label weights at stationarity.
This takes O(log(N+m)) worst-case bit work per step in a random-access
model, hence O(log N) for m polynomial in N. The full state includes
the settings. There is no second sampled circuit. Setup, storage and
reading the actual word are polynomial. The stored version can use
much more memory than the Section 38 cursor. Its fixed-time mixing
bound is O(D(B+1) log((D+1)/ε)), with D=O((m+1)³) fields and
B=O(m(1+log N)). Exit from each smaller union of profiles is at
least 1/128 per step, even starting from a specified board.

A variant with expected logarithmic step cost redraws a field independently.
After every setting has been selected the word is exactly uniform.
This observable stop takes O(D log(D+1)) expected steps. It applies
only to the independent redraw variant.

## Evidence and limits

Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict
--- | --- | --- | --- | --- | ---
Elementary fold | uniform stationary words | yes | yes | exhaustive flows through (6,6) on listed fibers | keep as a move, reject alone for mixing
Word walk | uniform words | yes | yes when multiple profiles occur | length-four first-decision joint flow, literal round trips through (4,6) | keep, conditional
Instruction walk | uniform word marginal | yes | yes | local weighted kernels, boundary cases, actual six-wire jumps | keep, conditional
Independent field refresh | uniform at the coupon stop | yes | yes | same field weights, seeded stopping traces | keep, conditional
Bounded changes to packets alone | rapid escape across q | depends on rule | may change q a little | bounded change in q | reject for large jumps

The joint flow was summed for the first decision on all 27 and 120
words of lengths four in S3 and S4. There were 144 and 3,144 positive
ordered off-diagonal entries respectively. The other three classes
were tested by actual refreshes on every small input, including 3,936
words at (4,6). Their entire matrices were not enumerated. The separate
parent-map enumeration checks (FS.1) by profile. Diagnostics include
word products, prefix cycle types, per-position swaps, multiplicities,
adjacent repeats, weighted support components and window products.
Finite evidence does not establish a mixing bound.

The Python code favors inspection. It uses dictionaries, Python integers
and recursive calls. The worst-case bound is for indexed arrays with
random access in the proof. In circuit.lift only weighted labels are
needed when conditioning the word walk. It uses a representative card
for each prescribed label. This is a valid start for the persistent
chain, without a claim about conditional card heights. A memory cost
remains for unused settings. The next question is whether a single
gate can be queried quickly after reconnection, starting with the
case of two slots per tree edge. The earlier obstruction to editing
few literal gates still applies.
