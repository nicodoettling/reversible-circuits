# Propose boundary letters on unrelated pairs and transport the ties

21 December 2026 on 146675c with direct drafts.
[Q210](../relative-traces.md), [audit](q210-audit.md),
[checkpoint](pair-transport-checkpoint.md),
[two fronts](gauge-rows.md), [contract](../plan.md).
**Keep: direct table algorithm, sound pruning and exact transport.
No unrestricted bound on the number of surviving tables.**

The proposal unit here is a **pair of end blocks**, not a
complete difference history at a fixed pair of addresses.
The algorithm can use different, even disjoint address pairs
to exclude every different wrong proposal. When several
proposals survive, try to prove that it is enough to continue
on just one. This can change the intended spelling during
the computation. No probabilities for strings of unseen
changes, including those for the surviving spelling, are inputs.

## 1. Direct production of partial changes

Use N=2^n, n>=4, any fixed polynomial bound h>=1 for the
positive n-wire NOT/CNOT/Toffoli source, distinct wires,
unordered controls. Use the Q209 mandatory schedule and
its four-letter normalized actions D_i(u,v). Initially
T(d)=P(d)+P(0). Also run on the separate linear section of
[G1-G3](gauge-rows.md), treating a whole switch (at most
six elementary steps) as one token. All lists of allowed
tokens are public. Use execution order and rightmost-first
products. In each trial start with an interval and its
required **complete** table T.

For specificity at each end take up to n tokens without
overlap, splitting a short interval as evenly as possible.
Try every allowed first block A and last block B, retaining
their actual letters. There are at most 4^(2n)=N^4 pairs
for either alphabet. If the middle is empty check T=BA.
Otherwise the proposed middle table is exactly

    R = B^(-1) T A^(-1).                                     (P1)

For the middle compute a Boolean matrix M on ordered pairs
of points. Begin with identity reachability. At each token
take the union of the transitions

    (z,w) -> (a z,a w)

over its allowed a and compose by Boolean matrix product.
Use **the same a on both points**. Retain the proposal only if

    M[(z,w),(R z,R w)] = 1             for every z,w.          (P2)

Equivalently test (A x,A y) against (B^(-1) T x,B^(-1) T y).
There is a literal proposal for the first changes in Q210:
for each x,y compute the XOR of their target changes along
A, and similarly through B backwards from T x,T y. An
inverse gate has the same two unchanged read coordinates,
so the reverse increments are the desired increments in
reverse order. The middle is not guessed. One failed pair
eliminates the two entire blocks even if the pair can be
routed in two separate single-point computations.

Before removing the end blocks of a live interval one
can also prune its alphabet. For each token value in turn
pin just that value, run (P2) on this whole interval with
its target T, and delete it on failure. Repeat to stability.
This only shrinks lists, never presumes that choices from
different surviving pairs are jointly compatible. Use the
remaining lists in all tests below. Further tests can
include (G6)-(G7) and the two-ended solver of Sections 2-3
there. Return on verified success; lack of a successful
bounded split search is **not** a rejection certificate.

### Actual unrelated-pair effect

Take four different wires a,b,d,c. Let the middle be a
single D(a,b;c) with both bits free. Compare

    R : c += ab,        R' : c += ab + ad.

All other wires are unchanged. Both arise from the same
T=R by trying the optional outer switch c += ad off and on
in the section. Every one-point test passes for R': on a
given input set the coefficient of a in D to its value of d
and that of b to zero. But a pair with a=1,b=c=0 and the
two different d's must have equal increments under every
middle choice, contrary to R'. Neither input is the origin.
So the outer choice is obtained exactly. In contrast an
outer alternative c += a really can be absorbed into the
middle. The next step decides this type of tie without
using an estimate of whether any particular suffix is likely.

## 2. A simultaneous linear pass across slots

Here is an additional way to generate pair proposals inside
an interval of elementary gates. Use variables u_i,v_i and
h_i(x) for the individual changes for all x. For each wire j
write its reading just before i as either of

    s_j(x)=x_j + sum_{p<i: target p=j} h_p(x)
          =T(x)_j + sum_{p>=i: target p=j} h_p(x).           (P3)

Impose equality. For any grouped switch use its required
affine bit identities. Start from this system and, optionally,
the projection of (G6)-(G7) to the same variables (a change
is a linear form in successive point indicators). For a
gate with reads a,c put

    L_i(x)=s_a(x)s_c(x)+u_i s_c(x)+v_i s_a(x).

On the current affine system work in free binary coordinates.
For every i,x,y consider

    h_i(x)+h_i(y)+L_i(x)+L_i(y) = 0.                          (P4)

If the XORs of both reads at x,y are fixed constants, the
quadratic part vanishes and this is exactly (210.1), now
linear even in the unknown earlier h's of the first address.
Neither state's absolute readings need be fixed. For example
when the read difference is (1,0) we obtain
h_i(x)+h_i(y)=s_c(x)+v_i, including the case of an unknown
common s_c(x)=s_c(y). Thus a second pair with that same
common reading can eliminate it. The differences need not
be proposed consistently along an entire track first.

In fact collect the degree-two parts of all (P4), reducing
squares to linear terms. By binary elimination take a basis
of the **kernel** of the map from equation multipliers to
quadratic coefficients. Impose the affine remainder for
each basis element, including sums across different slots.
Use also h_i(x)+L_i(x)=0; alternatively include y=0 and
h_i(0)=0 since the normalized interval fixes zero. Include
the affine consequences of each individual equation by
enumerating the constantly many readings and changes in
that equation and pulling back the affine hull of satisfying
patterns as in the two-front calculation. Repeat on strict
dimension decreases. No assertion that this gives the full
affine hull of simultaneous solutions.

This pass directly proposes the values of **every** change
XOR constant on the resulting system; more generally it
keeps equations on the still-unknown changes. For an end
block substitute the actual proposed changes in (P3)-(P4)
and repeat. Reject affine inconsistency. If the two controls
at a position are determined, pin them; if all are determined
test the table. In particular known relative increments at
the left edge give the two-bit equations using just that
edge's pairs, and the same is true independently on the
right edge. In every case a genuine assignment remains in
the system. Neither a positive sign estimate nor a putative
cost level is used to delete a choice.

## 3. Transporting an ambiguity using the visible table

Keep a frontier of surviving middle tables and one pair
of outside words per table. These can come from different
earlier choices. Use common interval alphabets for this
comparison: in particular, restore the original allowed
lists before merging if pruning was done separately on
different branches. The pruning tests for the smaller lists
are sound on the original branch because they preserved all
its exact words.

Consider two residuals R and R'. Seek input and output
permutations g,k satisfying

    R' g = k R.                                              (P5)

For two proposals from the same parent try
g=A' A^(-1), k=B'^(-1) B. Always try g=identity, all
translations and any public polynomial list, taking
k=R' g R^(-1) by table composition. Checking (P5) alone
is vacuous. We need that **if R has a word, then R' does**.

Use finite lists of relabelings at the successive cuts,
including g at the input and k at the output. For example
take the union of the identity, translations, all normalized
single letters, their pairwise quotients, g and k. One can
also include all products through n consecutive positions
and their pairwise quotients at polynomial cost. For raw
letter a and replacement a' in the same allowed list, the
necessary transition of a running relabeling G is

    G' = a' G a^(-1).                                        (P6)

Thus given an input G and raw letter, the responding letter
can be selected without a state table of the raw prefix.
At the last cut accept k. Backward at each cut keep G if
**for every** raw letter there is a replacement giving
a kept G'. If g is kept, the response product on any raw
word with action R is k R g^(-1)=R', by telescoping.
This certificate alone therefore permits dropping R in
favor of R'. No responding word has to be produced from
an unavailable raw witness. Continue directly on R' and
retain its own two outside words.

### Terminal values need only be right on words for R

The previous universal terminal requirement can miss even
the Q209 translation gauge. Here is the pair version.
Form the layered graph of **all** allowed transitions (P6)
between the chosen lists, starting at g. For each terminal
G other than k try to find an ordered pair x,y such that
no path ending at G sends that pair by its **raw** letters
to (R x,R y). To do so transport the two raw states
alongside the running relabeling and compute Boolean
reachability. Accept such a G as an additional terminal
for the backward game. The pair excluding it may be
different for every G. Use fixed transition lists in
both passes; one may run separate games on smaller lists.

Proof: given any word for R, use the winning responses.
They give a path starting at g. Its raw action necessarily
sends *every* pair to its R endpoints. Hence it cannot
end at any of the additionally accepted terminals. It
ends at k, as required. A bad terminal is not excused
merely because there exists a good path on a different
pair. This argument also allows imposing (P3)-(P4) or
the span test on the raw paths to a claimed bad terminal
as an extra inconsistency check, with the finite
relabeling state carried along.

For example restrict to translations on the full Q209
alphabet. Starting with translation by d, at a raw gate
choose the recentered bits and continue by translation
by a(d), updating d to this value. This follows by
expanding (G1). Conversely for translations (P6) forces
that update by applying the equality to zero. Consequently
the pair (0,d_initial) excludes every terminal translation
except the one by R(d_initial). **All** tables

    R'(z)=R(z+d_initial)+R(d_initial)

therefore coalesce, even when the running d cannot be
computed from the table at intermediate cuts. One may
canonicalize by the lexicographically first of those N
tables as a key and retain one actual member. This
automatic translation rule does not apply to a restricted
letter section unless closure or the game has been checked.

As a second example, through any nonempty run on one fixed
control pair and target, a difference of two control
settings is a shear adding a linear combination of the
two reads. Any such incoming shear can be absorbed by
changing the first remaining letter's two bits, reaching
identity in one step. With multiple commuting patches one
can compose certificates: from R to R' with (g,k), and
R' to R'' with (g',k'), the composed labels are (g'g,k'k).
The word-existence implications compose even if the
two terminal exclusions used different pairs. There is
no need to store a product transducer to use a chain of
certified implications. Do not reverse a table-dependent
implication without its own proof.

## 4. Complete bounded procedure and remaining issue

At each layer take all live tables, generate the boundary
proposals, reject as above and identify equal tables.
Draw the directed graph of certified implications and keep
one **actual table** per sink strongly connected component.
Every vertex has a path to such a representative. Thus
before a width cutoff, if any live table was feasible,
at least one remains feasible. In particular no designation
of a single spelling across the search is required.
Outside words are updated by composing A after the old
input prefix and B before the old output suffix. A verified
remaining action realizes the initial table by induction
using (P1). It need not realize a discarded branch.

Use a public cap N^C, for fixed positive integer C, on
the retained frontier and return no word on overflow.
All expansions before merging cost at most N^(C+4)
children per layer in each trial. The pair matrix has
N^4 entries; the relabeling graph adds a polynomial
factor for the lists. Even testing all pairs of children
and all listed gauges by direct composition takes polynomial
time in N,m. The affine pass has O(mN) variables before
optional lifts, O(m N^2) individual pair equations and
at most the number of variables many strict reductions.
The optional (G6) moments have fixed order; optional
two-front splits use k=O(n). There are at most m layers.
No computational assumption is used.

For a successful trial verify P after restoring P(0) by
translation. The printed word can use the actual Q209
mandatory controls, at most 3m+n gates. Apply Q209's
public length max(floor(sqrt(N)),3m+2n+h+6), the two
and five padding identities and its finite conventions.
When a trial succeeds the whole result is table-only:
this gives identical full words also for unequal source
lengths, both inputs supplied and polynomially many calls.
On failure use the padded original for exactness, with no
comparison guarantee from this argument on that case.

**First remaining gap.** Long, freely switchable interiors
can pass many pair reachability tests. The fact that two
choices pass all of them does not give a strategy in (P6).
I do not know that the number of surviving, unmerged tables
stays polynomial for some fixed cap on every promised
input. Thus the procedure produces and uses actual
table-derived partial proposals but does not establish
unrestricted coverage or comparison B.
