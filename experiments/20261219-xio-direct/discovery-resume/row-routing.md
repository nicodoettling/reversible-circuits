# Discovering routed partitions by fitting residuals

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](row-routing-checkpoint.md), [Q182](../phase-labels.md),
[Q121](../universal-graph.md), [contract](../plan.md).
**Proved table algorithm and approximation bound; unresolved
coverage for unrestricted short spellings.** No premise is used.

The compiler can compete to inverse-polynomial **additive**
accuracy with the best of exponentially many joint partitions
of a graph question. It need not find that partition. It finds
several other small partitions, prints their lookups, and reads
one bit of a walk on their votes. There is no assumption that
wrong links between addresses are individually recognizable.

## 1. Hidden benchmark, public ingredients

Use the exact law (121.1), any fixed rational 0<alpha<=1/8
and integer c>=1. N=2^n, k=floor(n/3), H=2^k. For each
question make its sign table s(x,y)=(-1)^f_Z(x,y) by the
public permutation scan. Here x,y split **u**, not the
endpoints X,Y of the graph. Use

    a=floor(k/2), b=k-a, R=2^a, C=2^b, H=RC,
    G=2^floor(k/4), J=2^floor(k/4), K=2^floor(k/32).

Take a poly(N)-size public list of charts t, each with a
rational probability vector pi_t on C bins. For each x,t
take a poly(N)-size list of routes A. Each gives a bin
B(x,y) in [C] and a multiplier sigma(x,y) in {-1,0,1}.
Lists and entries must be deterministically computable in
bounded poly(N) bit work from the endpoint table and question.
The evaluation cost requirement is in Section 4.

For each x,t,A reserve a set E of at most J bins. One
automatic rule is to take the J highest positive excesses
of P_i-K pi_t(i), with P_i the fraction of the row with
B=i and nonzero multiplier. Require on all remaining bins

    P_i <= K pi_t(i).                                         (R1)

Discard a route if this fails. Other public choices of E
are fine, including the empty set. Include a null option
with sigma=0. Uniform pi allows K-to-one maps after setting
aside the J largest fibers. A common profile need not be
flat: a bin can take half of every row. The profile is not
printed. Many profiles for the same chart are allowed.

An unreported benchmark chooses up to G charts. Each row
independently chooses one of them and a route for it. The
labels are

    (shared, chart, bin) outside E,
    (local, row, bin) inside E.

Assign one arbitrary sign to each label, and multiply by
sigma. Permit zero signs too. Write OPT for the largest
uniform signed correlation with s. Equivalently, maximize
the sum of the absolute signed masses over the labels,
using s sigma for the mass. In particular with sigma=1
this is (182.4) optimized over the joint choices, with
at most GC+RJ labels. Repeated copies of a chart with
different lookups are allowed by indexing the G occurrences.
No list of assignments, labelings or lookups is provided.

For any rational 0<tau<=1 of inverse-polynomial size in n
and polynomial bit length the algorithm prints a conditional
bit with signed correlation at least

    OPT - tau - gamma,       gamma=tau^2/(4K).                (R2)

It uses at most poly(n,1/tau) 2^(13k/16) literal positive
gates in the localized Q121 interface. Generation is in
bounded poly(N) time. This is a deterministic guarantee on
**each** question. In particular it applies unchanged if
the proposed benchmark is selected using the spelling
in the proof, and a different one is used for every question.

## 2. One search step

Let e be any rational residual on the table with |e|<=2.
Write <e,h> for the uniform average of e h. If any benchmark
h has <e,h> > tau, the following algorithm gets a ternary
vote g of the same format with <e,g> >= gamma.

For each row and each route in each chart compute the row
vector

    v(i) = (1/C) sum_(y:B=i) e(x,y) sigma(x,y)   for i outside E,
    v(i) = 0                                      for i in E.

The optimal extra contribution of E is the sum of the
absolute values of the omitted entries. Fit these J signs
separately whenever evaluating this route. Make a candidate
shared lookup on this chart from this one row:

    l(i) = v(i)/(2 K pi_t(i)),   zero at zero denominators.

It lies in [-1,1] by (R1). Include all ternary threshold
versions sign(l) 1_{|l|>=z} for 0<z<=1. Only the distinct
positive absolute entries and a zero lookup are needed.
Their mixtures include l: take z uniform on (0,1]. This is
an averaging proof only. Make these candidates for **all**
rows and routes, plus the zero lookup for each chart.

Give a candidate the following value on row x: maximize
the residual correlation on this row over its allowed
routes on the candidate's chart, with the local signs
refitted. Use the maximum with zero. For a set of candidates
the value is the average, over x, of the largest such value
in the set, starting at zero. Greedily add G candidates of
largest marginal gain, stopping on exhaustion. The output
uses the best candidate and route separately at each row.
Greedy gets at least half the best G-set value: the sum of
the individual gains from adding members of a best set
dominates its remaining advantage, by rowwise maxima.
Thus each step removes at least 1/G of the remaining gap,
and (1-1/G)^G<=1/2. All searches are polynomial scans.

To prove the value lower bound, fix the unreported routing
of h. In one nonempty chart group let w be the **mean** of
its selected row vectors v. Use a uniform member of this
group to propose l and then threshold it as above. With
the original routes the expected shared contribution,
averaged over the group, is

    sum_(i:pi_t(i)>0) w(i)^2/(2 K pi_t(i))
       >= ||w||_1^2/(2K).                                     (R3)

Zero denominators have zero w. The inequality is weighted
Cauchy-Schwarz. This includes the diagonal terms: no
distinct-neighbor, large-group or permutation assumption
enters. Averaging the best local contributions adds their
full value. Let r>=0 be this local contribution over all
rows and h0 the row-weighted average of the group norms
||w||_1. Then r+h0>tau. One candidate per group achieves
in total at least r+h0^2/(2K), by averaging and convexity.
This is >=tau^2/(2K): for h0<=tau use
tau^2-h0^2 <= 2K(tau-h0). Greedy proves the claim.

## 3. No permanent loss from the weak score

Use D=ceil(1/gamma). Start an integer table p=0, bounded
between -D and D. Put e=s-p/D, and sign(0)=0. Repeat:

1. If <e,-sign(p)> >= gamma, take g=-sign(p).
2. Otherwise run Section 2; if its value is >= gamma,
   take its fitted ternary vote g. Otherwise stop.
3. Replace p by p+g clipped to [-D,D].

The mean squared distance from p/D to s decreases by at
least 2 gamma/D - 1/D^2 >= 1/D^2 each step; clipping cannot
increase that distance. Thus at most D^2 steps occur and
all residual arithmetic has polynomial bit length. At
termination every benchmark has <e,h> <= tau. Taking an
optimizer for s gives

    E |p|/D >= OPT-tau,
    <s,sign(p)> = E |p|/D + <e,sign(p)> >= OPT-tau-gamma.

Resolve the zeros by the better common sign on those cells.
This proves (R2). The shrink step in item 1 matters: learning
a table with large absolute values alone would not give
the second inequality. Nothing in Section 2 needs the
chosen lookups to remain unchanged under reweighting.

## 4. A concrete price model, with the read back on n wires

Use the slot of Q182 Section 4, with k unchanged address
bits and at least 2k-o(k)-floor(floor(alpha n/10000)/16)
slot bits (more precisely >=2k-1-floor(floor(alpha n/10000)/16)).
All computations here are permutations even away from
the chosen slot. Only on that slot, translated to zero,
do we require the specified initialized computation.

For definiteness allow each chart poly(n) tables of C
bits each. A row program may run for poly(n) steps using
at most b+floor(k/4) work bits, including the final bin
and multiplier. It may read x,y without changing them.
At each step allow a literal gate or an XOR of a bit from
one chart table into one work bit addressed by b other
bits. The address may change adaptively. Pad all programs
to common length. Allow any public poly(N) list of such
programs, not necessarily all programs of that length.
Here and below poly(n) exponents are fixed. In particular
the proof is not enumerating all polynomial-size sources.

Given one fitted vote, write its chart occurrence number
under the row x by R equality controls. At each program
step apply the chosen literal operations conditioned on x,
cost poly(n) R. For table calls **group by instruction**
(table index, source register, destination). Use fixed
address register positions, or route them there and back
by row-controlled swaps. Compute a flag for the rows
using this instruction by at most R equality controls.
With that flag set, perform the lookup on chart occurrence
and b-bit index by GC equalities. Erase the flag via x.
There are poly(n) instruction types after fixing the index
positions. Thus the price is additive, not R times the
cost of a table. Supplied operations are reversible; for
a table query its target cannot be an index bit.

Read the selected sign on the occurrence and final bin
for cost GC, with at most RJ overrides specified on
(x,bin). This can just XOR the difference in the two-bit
encoding on each exceptional pair. Multiply by sigma
with a constant truth table, copy the ternary result and
reverse. The per-vote cost in positive gates is

    poly(n)(R+GC+RJ).

Use the equality and borrowed-bit implementations in
Q24 Section 1 as in Q182. All temporary register bounds
allow spare wires. Unselected rows can have zero multiplier,
including on an empty set of candidates.

**Reversible walk read.** Let T<=D^2 be the number of steps.
To test the final p>=q start with q=0 or 1 as fixed by the
chosen tie sign. In reverse step order keep a threshold in
{-D+1,...,D}, meaning the still-required inequality. At a
vote use q'=q-g: clipping does not affect a threshold in
this interval. At a shrink use

    q'=q+1 if q>0,     q'=q-1 if q<=0,

since the forward map moves one unit towards zero, with
zero fixed. A result <=-D gives constant true and one >D
gives constant false. Use two new terminal names for this
step and leave terminals reached at earlier reverse steps
fixed. For each fixed g the map on live thresholds is
injective, including the two possible boundary exits.
The same holds for the shrink, including at q=0. Thus
these specified transitions plus the fixed used terminals
extend to a permutation by matching unused names in order.
The new terminal names were not required to be fixed.

Use ceil(log2(2D+2T+2)) bits for the names and O(D+T+1)
string transpositions per step and per vote value. Compute
each vote before its permutation and undo the vote after;
neither pass reads the threshold. In particular a shrink
never needs to recompute the prefix producing p. At the end
test the constant terminals or 0>=q on live thresholds,
since the walk started at zero. A final small lookup copies
this bit. The empty walk also works. This calculates the
sign +1 test; complement as needed for (-1)^answer.

The simultaneous work count, including chart number, is

    b+floor(k/4) + ceil(log2(G+1))
      + ceil(log2(2D+2T+2)) + O(1)
      <= (1+1/16) k + O(log n).

The threshold initializer, gate flags and controlled
transpositions fit with linear room to spare. Use the
compute, controlled pile triple and inverse followed by
the commutator localization of Q182 Section 4: all
address changes cancel on every tape, and the second
triple tests the original slot, so the off-slot answer
cannot affect the action. The specified pile triple
on the slot now uses the computed bit. This is a direct
localized reader, **not** an ordinary bit with a promise
of clean wires, nor a claim that the common refinement
of all the votes has few labels. For known affine
coordinates conjugate the calculation by the public
coordinate change.

Including reversals and localization the price is

    poly(n) (D^2+1)(R+GC+RJ+D^2+1)
      <= poly(n,1/tau) 2^(13k/16),

since GC,RJ<=2^(3k/4+1) and D^2=O(K^2/tau^4).
This is below 2^floor((1-alpha)k) eventually, including
alpha=1/8. All tables, routes, public tie breaks and
permutation completions use bounded poly(N) work even
by enumeration. The actual exponent of the menu size
affects generation, not this printing bound.

## 5. Generating charts using the word promise

Here is one specific menu. Positive distinct-wire n-bit
NOT, CNOT and Toffoli symbols are involutions, products
rightmost first. Let m be the number of symbols, and use

    d=floor(n/ceil(log2(m+2))).

Generate all products on at most d symbols including
identity, at most (m+1)^d by padding. Use both orientations
of P. For each A,B in this list include

    W = B^(-1) P A^(-1).

In particular for **every** proposed spelling P=B W A
with short ends the middle permutation is included, at
any middle length. The same holds for the inverse. This
uses only forward evaluations of explicitly specified
permutations and inverses on the full public table. No
test for which words are fragments of a given spelling
is used.

Complete U from (121.1) to an affine bijection X -> (u,v)
by elimination. For every fixed x0,v0 include a chart
with the n bits of

    y -> W(X(x0,y,v0))

and optionally the inverse in the same coordinates. Also
include the b-bit permutation taking each y to its rank
in the lexicographically sorted output list (distinct
by injectivity), and its inverse. These are actual C-entry
tables paid for once per selected occurrence. A different
choice is to take the **whole fiber**: include the bits
of F_(x0,y)(Z') of (121.1) computed on W for any fixed
question parameters in the Q121 support, with U from that
question. Use separate charts for different seeds. This
is O(n) bits of seed for fixed alpha,c. Any fixed constant
number of such tables may be put together by enumerating
their Cartesian product. None is evaluated by an unpriced
call to W in the printed reader.

For example a row can choose its own two translations,
linear field multipliers, short NCT words on b wires
and a chart permutation, composed in any fixed constant
number of stages. For the chart permutation use one b-bit
work register and otherwise unused original y as an
unchanged input: if two b-bit work registers are needed,
the bound in Section 4 may be increased by b, still
fitting the slot by a linear margin. To replace a work
word by the permutation, XOR its image into the empty
word, erase the original using the inverse lookup, and
swap. Nonzero field multipliers can use binary linear
elimination. Every such route meets (R1) with uniform
pi and K=1. The two-register variant increases the
workspace inequality by b only, with unchanged price.
More generally the program can read the raw chart bits
in any order and use noninvertible bins: verify (R1)
on the tables and apply Section 1. Short words in the
program menu need not come from the same ends as W.
For example a length d fragment on n wires supported
on at most b positions can be tried under every injection
of its used wires into b positions: it uses at most 3d
wires, so this still costs 2^O(n). This inclusion is
about individual changes of coordinates, not arbitrary
sequences of unreported fragments.

Thus different groups can choose unrelated expensive
sections of the same endpoint, with unrelated per-row
changes of variables *before and after* the section and
arbitrary missing shared terminal functions. Searching
one coordinate change common to all rows would not give
this guarantee. Neither the group labels nor even a list
of useful chart occurrences is a required input.

## 6. Exact gap and scope

Put rho=(n+1)^(-c), tau=rho/4. An explicit sufficient
remaining lemma is:

> For some fixed c and alpha, for each fixed polynomial
> source bound there is an allowed public menu for which
> every such permutation has E_(D,T,Z) OPT >= 3 rho/2
> under exactly Q121 with those c and alpha.

By (R2) this would give at least rho including the rounding
of D in Section 3 (there D denotes a walk scale, not the
chart seed). In fact the same implication holds with
rho+tau+gamma. It also suffices to have a separate proof
of the score for each source in its own spelling, since
the returned reader and all selections are deterministic
functions of the table and question. With that lemma,
Q121 would yield the full December B claim, eps=alpha/10^6,
including inverses, unchanged n wires and exactness on
every tape, bounded poly(N) compilation and identical
complete outputs on equivalent inputs of possibly unequal
lengths, hence also with both inputs given and polynomially
many fresh calls. Retain the Q121 finite conventions.

**Not proved.** Removing short ends makes the stated
sections available. It does not show that aggregating the
products over a fiber in characteristic two preserves a
common terminal lookup across enough different x. Even
the hypotheses that every route is a permutation and
that the source has short ends give no score estimate by
themselves in this argument. For arbitrary unbalanced
maps one cannot just set J=C/K: printing RJ exceptions
on each of order K^2 steps would lose the saving.
Neither the answer bits nor all row identifiers are
available for free as labels. This is an actual search
for partitions and a near-best reader in its model, not
unrestricted coverage.
