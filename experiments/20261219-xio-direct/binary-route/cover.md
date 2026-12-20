# Correlated covers: sample a cut of the load ordering

2026-12-19, follow-up to [binary route](report.md), base 55749c98
plus the uncommitted [Q9](../common-affine.md). [December B](../plan.md),
Section 5 Step 2 of Q9 only. Independent author argument, not reviewed.
**Keep, partial.** No change to the original seed, gate, H, u or L
generation. The extra randomness is in publication. No search for
alternative representations is used.

1. **Proved:** one short common cover per square for all 64-list
   intersections simultaneously, on every capped input. Two exact
   full-law comparisons are given below. They allow arbitrarily large
   loads but require conditions on how the loads move.
2. **Proved reduction:** the remaining comparison can omit the selected
   row's original representation **and** the alternate tuple. With
   extra independent pad columns and Q9's ordinary decision premise,
   one can omit up to 63 original representations simultaneously.
   The reader, all erased values and every other printed coefficient
   are then common postprocessing. No separate call per 64-subset.
3. **Unresolved:** a negligible bound on the resulting joint cover
   comparison on the unrestricted Q9 distribution. The constructions
   below do not assume one.

## 1. Issuance on the given tuples

Keep the notation and hypotheses of [Sections 1-4](report.md).
In particular B_ij = u_i H_j + E_ij, E_ij = 1[j in L_i], over F2,
with r = O_d(k^d), m = floor(b/(512(d+1))), k = 2^(8m),
s <= 3 M 2^(-m), I = 2^a, M = 2^c. We have D=64, R=127.
Use square side Q = 2^t, t = floor(m/8), square size A = Q^2.
Split columns by public prefix into blocks P of size L = 2^t.
Singleton blocks work too. Use sufficiently large n as in the
report; before Q >= R and all sizes fit, use its finite convention.

Fix a public integer p in [1,63]; start with p=1. Write T=64-p.
In ordinary issuance count all supplied exception lists in a square.
In the Q9 alternate comparison omit the single alternate row w from
the count, **without** omitting its actual table bits or its affine
representation from the rest of the publisher. This rule uses only
the current tuple: the last coefficient is 0 in ordinary mode, 1
in the prescribed alternate. More generally one can ignore at most
p designated rows for counting. If an implementation accepts other
formats it can just count all lists on those inputs.

For square g form integer scores and nested block sets

    h_P = max_{j in P} sum_{i counted in g} E_ij,
    D_z = { P : h_P >= z },             1 <= z <= T.                (C1)

Discard empty sets and deduplicate, obtaining a strict chain ordered
by increasing cardinality. If there are no sets, use the singleton
chain consisting of the empty set. Choose **one member of this chain**
and erase its union K_g of whole blocks. For an explicit bounded law
on a chain of length f use n^2+6 fresh bits as a uniform integer U
and take index floor(f U / 2^(n^2+6)), from zero. Use fresh bits per
square. This depends on the order of the sets, never on how many
thresholds represent each set. Print neither the score vector, the
chain, the chosen level nor the coins. Sorting, maxima and all the
set operations are at the compiler.

Every choice includes D_T. A nonerased column thus has at most
T-1 counted flags and at most p uncounted flags, at most 63 in
total. Consequently **the same K_g covers the intersection for
every 64-subset of rows**, including subsets containing ignored rows.
For a fixed square at most A s blocks have a positive score, by
charging a single marked position in each such block. Hence

    |K_g| <= L A s <= 3 M 2^(-5m/8) <= ceil(M 2^(-m/2))            (C2)

eventually. Thus even the *one-call* cap in (8) of the report
suffices for the joint union, with no binomial factor. The procedure
uses the whole square, not 64 isolated row inputs. It fills sorted
slots to the final public cap, with deterministic dummy values.

Use the common C line parities, the homogeneous coset randomization
on nonerased columns, and explicit B bits at erased positions in
Sections 2-4 of the report. These compute B exactly on every capped
input, all coins. In the rightmost-first whole-product model (identity
or the prescribed 5-cycle on all five states), (7) of the report gives

    poly_d(n) [(I+M)(r+1)^64 + IM/2^t + I(1+ceil(M 2^(-m/2)))].

Here r^64 = O_d(2^(b d/(d+1))). Since a+c=2b+o(n), a saving
xi=1/(32768(d+1)) in the exponent of 2^(a+c) works eventually,
including fixed padding. Bounded generation and verification take
poly(N) time. Uncapped input uses the Q9 cap rule. Nothing changes
the enclosing every-tape verification and fallback requirement.

## 2. Two exact comparisons on restricted operands

**Ordinal reindexing, proved.** For two equal B tables at fixed H,
if the chains in (C1) agree as ordered sets, couple identical U.
Then the K arrays agree exactly. Given these arrays each row's two
known expansions has the same image outside K, so translate the
uniform kernel coins by the coefficient difference, as in (2) of
the report. The resulting coefficient arrays agree, including across
all other rows. So do the stored B bits and all instructions.
This proves equality of full laws even given both input tuples, with
no finite-sampling charge. One sufficient condition is equality of
the positive block support and the weak ordering, including ties,
of the **clipped** scores min(h_P,T) there: each distinct nonempty
set is a prefix ending with a complete tie class, highest scores first.
No equality of the numerical scores is needed.

For example take p=1 and two nonempty blocks. Suppose after omitting
w their maxima are 62,10 and including w makes them 63,11. All other
scores are zero. The fixed cut at 63 would change; the two chains
both consist of the first block and the union of both. The example
can be repeated on any number of tied copies within the caps. It
extends to a third, higher-load class if the second largest score
stays strictly below the clipping level on both sides. A block with
70 other marks stays clipped regardless of w. These examples check
the reindexing, not a probability assertion about Q9.

More generally, let f,f' be the two chain lengths and h0 the number
of sets common to them. Uniform laws on their distinct sets have
overlap h0/max(f,f'), by summing the smaller mass on each common set.
The dyadic law above costs at most 2^(-n^2) per endpoint versus
uniform, since f <= 64. Thus the whole one-square publication gap
is at most

    1 - h0/max(f,f') + 2*2^(-n^2).                                 (C3)

For a common erased set use the coupling above; there is no need to
couple kernels for different sets. With identical chains use the
exact result instead. No factor for the number of blocks occurs.

**Shared threshold variant, proved.** Alternatively fix p=1 and
choose one uniform threshold z in [32,63] by five fair bits, shared
across the entire square. Include empty cuts this time. Using the
same z on both sides, a block can change only if its maximum goes
from z-1 without w to z with w. A maximum increases by at most one.
If J is the set of distinct such crossing levels in [32,63], the
gap is at most |J|/32, zero for J empty. This can hold for arbitrary
loads and arbitrarily many changes within blocks, e.g. if every
affected block already contains a column with 63 other marks. A
fixed z=63 works under the weaker requirement that 63 alone not
be crossed. This is a separate choice of publisher, not a choice
made after looking at the comparison tuple.

Boundary: with other maxima 62,63 and ordinary maxima 63,63 at p=1,
two distinct nonempty cuts can become one. The ordinal coupling
requires the tie classes to agree, not just pointwise changes of
size one. With all scores zero the empty cut is necessary. A column
with 63 counted flags is erased at p=1 even if the ignored row has
no mark. This single unit of slack is used next.

## 3. Delete a row from the cover comparison

**Proved reduction, p=1.** The following comparison, if proved small
for one of the explicit rules above, is sufficient. Sample the full
ordinary inputs at the pertinent Q9 hybrid before programming W,V.
Let g contain the selected w. Give the comparison test

    H0, the actual B table, the ordinary (u_i,L_i) for i != w,
    both source descriptions and the surrounding public data,
    and either K_g(all ordinary) or K_g(omit w).                    (C4)

The right hand side counts only the other ordinary rows, not a fresh
noise list for w. Neither side gives out the original u_w,L_w or
the coins of w. Independent surrounding calls can be generated in
the test. Give a common dummy in this comparison if any original list
exceeds the cap, without conditioning on that event. This is solely
an accounting rule for the proof, not an old cap bit carried to the
alternate issuer. Write delta_1 for the gap on this exact distribution
at the enlarged nonuniform size. The comparison is averaged over the
original Q9 row draws as in Step 2.

In the proof test sample W, theta and Z directly, and set

    V = B_w + W theta + Z.

The context of (C4) suffices for this. Generate all other square
covers from their supplied operands. Issue the **alternate** row
((0,theta,1),supp Z) at w in both branches of the test; use
ordinary tuples elsewhere. Given either K_g, every nonerased column
has at most 62 marks from rows other than w. The alternate row adds
at most one, regardless of Z. On the left this follows because
deleting w can only lower counts, even when the ordinal rule would
choose a different cut after deletion. Consequently the alternate
postprocessing is correct on both branches. On the left its law
is exactly the ordinary issuer's conditional law given K, by (2)
of the report. On the right it is the prescribed alternate issuer.
This proves

    beta <= delta_1                                                   (C5)

before overflows. As in Q9, if another ordinary row is over cap both
real publications are dummy; an old-only or new-only overflow at w
costs at most eta0+eta1 separately. The test can also use a common
dummy for a simulated Z overflow. No Step 1 challenge supplies theta
or Z, and no Step 3 issuer uses an original operand for w. In
particular Step 3 can sample K_g(omit w) without any w list.

This is not a reduction to hiding a whole ordinary representation
given the alternate one. The test in (C4) sees only a common table,
the unaffected rows and *one block set*. It can be given H0 even if
the low-level final word does not print that field explicitly.

## 4. Extra masks in the proof of postprocessing

**Conditional on just Q9's ordinary binary decision comparison for
the pad changes.** Fix any p in [1,63] and a set S of p designated
indices in the changed square, containing w. This choice is for the
proof only, fixed independently of the tapes. The two real issuers
still count all rows or omit just w, respectively, and use T=64-p.
Append p-1 independent fresh uniform auxiliary pairs (W_l,V_l) to
the dictionary, exactly the shapes of Q9's (W,V), before forming
the feature tables. Both issuers put zeroes in these additional
coefficient positions. No cover uses the new coins. No row of the
original Q9 instance is changed. The new height is at most
r+(p-1)(k+1)=O_d(k^d), preserving (C2) and the exponent in Section 1.

Let delta_p be (C4) with only the ordinary tuples for i outside S
in the test input. The counts in (C4) **still include** the p-1
companions; only w is omitted on the right. Even the B values of S
are given in full. Then at the same scope as (C5),

    beta <= 2(p-1) eps_L + delta_p.                                (C6)

To prove this, program one auxiliary pair for each i in S except w,
one at a time, on both endpoints:

    V_l = B_i + W_l theta_l + Z_l.

This costs eps_L per pair per side by adding known B_i to the
second part of the ordinary challenge. The challenged pair's
coefficient positions are unused in every issuer input; only the
public columns are needed. All other fields, including the original
programmed pair for w, can be generated around this challenge.
There is no auxiliary-information requirement on challenge coins.

In the fully programmed comparison regenerate all p pairs from the
B rows using direct fresh choices, as in Section 3. For each i in S
use the representation supplied by its assigned pair: put theta_l
on its W_l coordinates, 1 on V_l, zero elsewhere, with correction
Z_l. The outside-S rows have at most T-1 flags on every nonerased
column, on either branch. The simultaneous substitutions thus give
load at most T-1+p=63, with no tail estimate on these new flags.
This is an internal calculation of the expansion and coset only:
the proof test uses the raw Z_l bits there, not a new entrance cap
on the p-1 auxiliary tuples. Only the original endpoint cap rules
apply. The same-image argument now proves exactly the two programmed
endpoint laws given their respective covers. This proves (C6).

All replacements concern the complete joint record, not a cover
marginal. The polynomial test size includes generation of every
other row, the full dictionary, elimination, subsequent compilation,
other calls and the final observer. In Q9 (9.4), the cover and extra
pad contribution for q0 fresh scalar outputs is at most

    2 q0 I [2(p-1) eps_L + delta_p].

The existing overflow and other primitive terms there are separate.
One cannot simply discard more ordinary operands from (C4) without
budgeting the corresponding missing flags or giving another
postprocessing. No implication about the size of delta_p follows
from the ordinary pad comparison.

## 5. First open comparison

For specificity at p=1, use the fixed cut 63. In (C4) form, from
the supplied other rows alone, the set Y of blocks with some column
of other-row load >=63. For each remaining block P form

    J_P = {j in P : other-row load at j is 62}.

Then the omitted cover is exactly Y and the ordinary cover is
exactly Y union {P outside Y : J_P intersects L_w}. Thus this
particular choice works with zero gap whenever these intersections
are empty. In general it is preferable to keep the extra randomness
in (C1): order-preserving changes can have zero gap even when many
such intersections are present. For that explicit rule the remaining
step is a negligible joint bound on the **one sampled cut** in (C4)
or its masked version (C6), without exposing either the chain or the
numerical levels. Neither (C3) nor the row list caps prove such a
bound. In particular a finite collection of levels does not by itself
turn inverse-polynomial error into negligible error.

This is a proof obligation for the given issuance, not an added
hardness premise. The unconditional parts use the line construction
in [report.md](report.md) and elementary counting only. No tests,
assumption assessment, or full NCT comparison claim.
