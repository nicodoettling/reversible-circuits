# Halfway checkpoint v1

2026-11-14, before 20:53:36 UTC. No numerical job run.

## Claim C1: exact connectivity reduction — proved by elementary path expansion

The frozen transported kernel K and adjacent complete same-product pair refresh have identical communicating classes. Every adjacent refresh occurs on a K branch. Every right/inverse Hurwitz move is itself an allowed adjacent refresh. Expanding transport, refresh and inverse transport therefore gives an adjacent-refresh path for every K transition. This concerns connectivity only; probabilities and gaps differ.

## Claim C2: dependent-image exposure — provisional proof ready for review

For any word of m transvections whose nonzero image vectors u_i are linearly dependent, there is a path of at most m² adjacent complete pair refreshes to a word containing an adjacent pair with rank(product-I)<=1. The statement holds at any endpoint and every d>=2.

Track a nonempty zero-sum subset of image labels. Move one selected factor left across unselected factors using right Hurwitz: the selected image stays fixed and the other image changes, so the zero-sum subset remains valid with the same size. Bring two selected factors adjacent. If they share image or covector their pair already has rank<=1. Otherwise call them (u,c),(v,e). If e(u)=1, right Hurwitz gives images v,u+v. If e(u)=0, the valid same-product replacement is (u,c+e),(u+v,e). In both cases replace the two selected labels by the factor with image u+v in the dependence, reducing its size by one. Stop at size two, when the images agree. At most m reductions cost at most m moves each. Every used pair move has positive K probability by choosing adjacent indices.

Every nonempty identity word satisfies the dependence hypothesis: write U=[u_i], C with rows c_i, and A strictly upper triangular with A_ij=c_i(u_j). Then product-I=U(I+A)^(-1)C. Thus identity gives rank(U)+rank(C)<=m, and rank(C)>=1. No class can avoid rank<=1 pairs forever.

## Missing step

Rank-one pairs need not be equal pairs. Their product is a nonidentity transvection. The exposure lemma does not yet supply a square that can be removed in an induction. A precise sufficient open lemma is: for every d>=2 and every even nonempty identity word of length m, the adjacent complete pair relation graph reaches a word with an adjacent repeated transvection. If proved for all even lengths, square removal and square mobility imply full connectivity. A restricted long-length version alone needs additional base/fiber arguments after the length drops below threshold. No irreducibility or mixing conclusion is claimed.

## Failed routes retained

Pure Hurwitz transitivity is insufficient; rank-two complete refresh is used when both cross pairings vanish. Group generation and absence of an obvious span invariant do not prove word connectivity. No universal square claim at odd lengths: a nontrivial identity triple has no equal pair. No canonical-hub congestion estimate is asserted.
