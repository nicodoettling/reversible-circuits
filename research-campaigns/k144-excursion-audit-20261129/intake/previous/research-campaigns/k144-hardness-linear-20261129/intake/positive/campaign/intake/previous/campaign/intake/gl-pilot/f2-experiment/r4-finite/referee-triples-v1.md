# Referee report on C5–C6, v1

Referee: r4-finite, 2026-11-14, after21:01 UTC and before21:04 UTC.
Input: `../r1-connectivity/triple-connectivity-proof-v1.md`, SHA256
`8c2f15a68e1a46006b544b4e86f104955fbabded7b504c1b5c6ff97455abd7cc`.
The complete file was read and its hash independently checked. No mathematical
command, new experiment, model session or repair run was launched.

**Provenance:** the coordinator reports that the claim was communicated before
the21:00:36 UTC claims freeze, while this full exact-version proof file was
completed at21:00:40, four seconds late. Treat it as an optional late-written
supplement. Its mathematical acceptance below does not erase that timing fact.
The review is nonblind and same-model correlated, with prior exposure to R1's
C1–C4 and the campaign's other claims.

## Verdict

**Accept C5 and C6 in their precise local scope:** for d>=3 the adjacent complete
pair graph on ordered identity triples has diameter at most7; two contiguous
identity-triple blocks can be converted to six identical labels in at most19
adjacent pair moves. No defect or required repair was found. Final inclusion
in the capped deliverable remains the coordinator's provenance decision.
General fixed-length square extraction and arbitrary-fusion localization remain
unresolved. Neither local statement gives a mixing-time or spectral-gap bound.

## C5: triple structure and anchor connectivity

If abc=I, involutivity gives ab=c and ba=(ab)^(-1)=c. Hence a,b commute; their
product c commutes with each. If any two coincide, the remaining factor would
be I, which is forbidden. Conversely, distinct transvections with common image
u have product I+u(c+e), a nonidentity transvection because c!=e. The common
covector case gives I+(u+v)c analogously. In each case the pair commutes and
all labels remain nonzero and valid.

For anchors (u,c),(v,e) with u!=v, the two nonzero binary vectors are independent.
Their common annihilator has dimension d-2, which is at least1. A nonzero f in
it therefore makes (u,f),(v,f) valid transvections. The displayed three-edge
sequence joins the anchors by common-image, common-covector, common-image
steps. Repetitions at the ends may be removed without increasing length.
If u=v, the anchors already agree or are joined directly. Thus the auxiliary
anchor graph has diameter<=3, including d3 where the annihilator has just one
nonzero element. d2 is correctly excluded.

For one auxiliary edge a--b, the labels a,b are distinct and commute, so ab is
a valid nonidentity transvection. An identity triple (a,x,y) has xy=a. The
pair (b,ab) also has product a because b(ab)=a. A complete last-pair refresh
therefore gives (a,b,ab), and an adjacent swap of commuting a,b gives (b,a,ab).
Both moves preserve length and total product and occur with positive probability
under the frozen K's adjacent branch. The first factor has changed to b in at
most2 moves. At most3 anchor edges put any prescribed target first factor s
in place; one last pair refresh reaches the prescribed ordered tail because
both tails have product s. The exact count is2*3+1=7. The tail refresh permits
every ordering required by the target, so the argument covers ordered triples.

## C6: move count and embedding

A reference identity triple exists in every d>=3 by embedding the standard
common-image triple in three coordinates. Apply C5 separately to the two input
blocks, spending at most14 adjacent pair moves. Each block remains identity,
so these moves can also be performed inside a larger word without changing
its exterior or total product.

Writing the common reference as (a,b,c), all three labels commute. The three
legal adjacent swaps are explicitly

    (a,b,c,a,b,c)
    -> (a,b,a,c,b,c)
    -> (a,a,b,c,b,c)
    -> (a,a,b,b,c,c).

They use positions3–4,2–3,4–5 respectively, in one-based indexing. Two square
refreshes then replace bb and cc by aa. Thus14+3+2=19 is a valid upper bound.
No identity symbol, length change, cyclic seam or unsupported gate is introduced.
The result is six identical labels, hence three squares, with exterior fixed.

## Scope and regression checks

The odd identity-triple regression remains intact: a length-three identity
word cannot contain a square because its third label would have to be I.
Connectivity within that odd fiber does not supply a removable pair. C6 uses
two actual consecutive identity-triple blocks, not two rank-one products or
fusion events separated through a reduction tree. There is no claimed procedure
that makes arbitrary fusion events into these local blocks at fixed length.
The earlier rank<=1 exposure and variable-length reduction therefore do not
silently acquire a proof of general even irreducibility from C5–C6.

All moves are adjacent complete same-product replacements and hence legal K
edges by reviewed C1. Their probabilities may be exponentially small in d;
a bounded number of possible moves proves no quantitative spectral lower bound.
The high-dimensional hyperplane gap obstruction and actual-start convergence
gap remain unchanged. No finite-to-asymptotic inference or new conditional
probability product is used.
