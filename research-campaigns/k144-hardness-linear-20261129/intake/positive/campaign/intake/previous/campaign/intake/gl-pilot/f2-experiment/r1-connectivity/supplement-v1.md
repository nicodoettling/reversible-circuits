# Connectivity supplement v1: variable-length reduction and preserved gaps

2026-11-14. This supplements, and does not modify, connectivity-proof-v1.md.
Status: the reduction below is an elementary consequence of C2–C3; conversion to a fixed-length path is unresolved. No numerical execution.

## A valid reduction that does not prove the requested connectivity

Allow three operations on a transvection word: complete adjacent two-factor replacement; deletion of an adjacent equal pair; fusion of an adjacent pair whose product is a transvection into that transvection. Every nonempty identity word can be reduced to the empty word by these operations.

Proof: C2–C3 expose a pair with rank(product-I)<=1. At rank zero its factors are equal, so delete them. At rank one the product is an invertible rank-one perturbation of I and hence a transvection, so fuse it. Each operation preserves product and reduces length. Reapply the exposure lemma to the shorter identity word until empty. A terminal length-one identity word cannot occur because I is not an allowed symbol. For initial even m, the number of fusions is even, since a fusion changes parity and deletion does not.

The parity observation does not license pairing two fusions inside the fixed-length chain. A fusion removes one position, and a single position cannot hold an identity buffer. Simulating later pair moves when one factor is represented by two factors requires an additional lifting statement about three-factor fibers or a stable monoid relation. No such statement is established here. Thus this reduction is retained as useful structural information and a failed direct route to irreducibility.

## Explicit common-image regression

At d>=3, set u=e_1, c=e_2*, e=e_3*. The triple

  (u,c), (u,e), (u,c+e)

is an identity word of length three. All factors are distinct. Its image dependence is immediate, so C2 correctly exposes rank-one pairs, but no word in its length-three identity fiber can contain a square. This is a decisive reason not to replace rank<=1 exposure by square exposure without a parity-specific argument.

Concatenating this triple with itself gives an even identity word of length six. The displayed word has no adjacent square, but that alone is not a fixed-length obstruction: reachability, not current appearance, is the open issue. No counterexample to SQUARE-EXTRACTION is claimed.

## More speculative route deliberately left open

One can adjoin a formal common square z to the monoid of transvection symbols under all same-product quadratic relations. All squares are equal under a legal pair replacement, and the two-Hurwitz square-slide identity makes z central. Inverting z makes generators invertible. This suggests investigating a central extension of GL_d(F_2) and then a stable cancellation bound. Neither identification of that extension nor a padding/cancellation bound is proved here. Group generation alone is insufficient, and unverified Schur-multiplier or presentation claims are not imported.

## Scope after the hyperplane obstruction

The r3 hyperplane-cut proof and this role's exact-version audit show that even a future irreducibility theorem cannot restore a uniform inverse-polynomial worst-case gap for the frozen K. Square extraction remains a qualitative mathematical question; it would not resolve actual F1-start forgetting or overcome the cut's adverse-start obstruction. Keep these objectives separate.
