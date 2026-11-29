# Short identity triples and paired-triple reduction, frozen v1

2026-11-14. Narrow follow-up authorized by coordinator before the 21:00:36 claim freeze. Status: elementary proof below; fresh exact-version review pending. No numerical computation. Same exact model and adjacent complete pair graph as connectivity-proof-v1.md; C1 transfers every move to positive-probability frozen K transitions. This does not change Sample's unsupported odd-length boundary.

## C5. Every d>=3 length-three identity fiber has diameter at most seven

Let a,b,c be transvections with abc=I. Then ab=c=c^-1=ba, and the three factors commute pairwise. They are all distinct, because equality of any two would force the third to be I. Conversely, any two distinct transvections sharing an image label or a covector label commute and have a transvection product; adjoining that product gives an identity triple.

Define an auxiliary graph on all transvections, joining distinct labels when they share an image vector or covector. Its diameter is at most three for d>=3. To see this, consider a=(u,c), b=(v,e). If u=v, the anchors are equal or directly joined. If u and v are distinct, choose a nonzero covector f annihilating both; the annihilator has dimension d-2>=1. The sequence

  (u,c), (u,f), (v,f), (v,e)

consists of valid transvection labels. Each consecutive pair is equal or is an edge. Remove repetitions to obtain a path of length at most three from a to b.

Now let (a,x,y) be any identity triple and let b be adjacent to a in this anchor graph. Since xy=a and b(ab)=a, the complete refresh at the last two positions may replace (x,y) by (b,ab). This gives (a,b,ab). Since a and b commute, the complete refresh at the first two positions may swap them, giving (b,a,ab). Thus the first label advances from a to b in at most two adjacent moves, and the word remains an identity triple throughout.

For any target triple (s,t,r), use an auxiliary anchor path of at most three edges to put s first in at most six moves. The last two factors then have product s=tr, so one last pair refresh replaces them with (t,r). This proves a path of at most seven moves between any ordered identity triples. The proof uses only existence of legal moves; some of their probabilities are exponentially small in d. It therefore supplies no dimension-uniform spectral-gap bound.

## C6. Two adjacent identity triples can be converted into squares

Suppose a six-factor identity word is a concatenation of two identity triples. Choose any fixed triple (a,b,c). By C5, transform each block to (a,b,c) in at most fourteen moves. The factors a,b,c commute, so three adjacent swaps move

  (a,b,c,a,b,c) -> (a,a,b,b,c,c).

For instance move the fourth-position a left across c and b, then move the second b left across c. Refresh the (b,b) and (c,c) pairs to (a,a). This reaches (a,a,a,a,a,a) in at most nineteen adjacent pair moves. In particular, concatenated triples pose no parity obstruction by themselves.

The same operations apply inside any larger word containing two adjacent triple blocks, without changing the exterior. This is a sufficient local configuration only; no statement here says that every even identity word can reach such a configuration.

## Remaining gap and falsification checks

C5 is consistent with the earlier odd-triple regression: its fiber is connected but no length-three word can contain a square. Connectivity of triples does not permit deleting a single triple while preserving length. C6 pairs two actual contiguous identity blocks, not two arbitrary nonidentity rank-one fusions located in a reduction tree.

The variable-length reduction in supplement-v1.md may fuse factors whose future interactions are not confined to such blocks. Lifting that reduction to fixed length, or exposing a square in every general even word, remains unresolved. C5–C6 do not prove SQUARE-EXTRACTION and do not override the hyperplane worst-case gap obstruction.

Boundary d=2 is excluded from C5 because its length-three identity fiber is empty and the annihilator of two distinct images has dimension zero. For d=3 the annihilator used above has exactly one nonzero covector when u,v are independent, which is sufficient. Equal auxiliary anchors are simply skipped. Nonzero distinct same-image or same-covector pairs have nonzero sum on the other side, so their products really are nonidentity transvections; no identity label is introduced.

Dependencies: elementary transvection multiplication, binary annihilator dimension, complete adjacent pair fibers and C1. No literature, probabilistic conditioning, or numerical inference. Requested model/effort/tier and correlated-review limitations are as recorded in task-v1.md.
