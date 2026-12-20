# General-hash checkpoint: Q118

20 December 2026. December B, same positive NCT conventions, rightmost
first. Constructive transfer only. I have a candidate single forward
query with exactly Q118's k and L. Hash only x by one random surjective
affine map to k bits. Replace chart-dependent label weights by independent
random field-affine factors in (1,x,y), so interpolation can impose all
binary affine literals. Output-side use is the same task on a reversed
word.

Use two independent random charts with a fixed reservoir of k+floor(alpha n/8)
main bits per side. Each can have above-threshold conditional score with
inverse-polynomial probability, enough to select both and still pass the
P7 chart tests. A transition may lack some of the reservoir. Enumerate
those extra bits, XOR-sheared by bits of the opposite side to maintain
affine injections on each branch.

The main issue is not to pay the domain expansion in the sparse errors.
Use Q117's wrong-nonabstention bound pointwise even on low-score lines.
Threshold many fresh trials, without feeding fair votes for final
abstentions. Smooth only sets of true one cells: one distinct original
record per such cell, so their reservoir projection loses no extra
entropy from branch enumeration. I am checking threshold constants,
simultaneous comparison and the literal price.
