# Predeclaration v1, before model release or testing

UTC 2026-11-28. Source HEAD 72ff6e626d0b10815459607c0e87a0bd163f15c9. Author r2-construction. Status: untested hypotheses, one frozen candidate schema. Concrete encoding and examples await the primary model release. No mathematical job has run in this role.

## Target and two nested tests of scope

The target is the counting-uniform law on literal length-m words with product identity in the frozen fixed public primary group, rightmost-first, at a specified unbounded even m polynomial in lambda. Duplicated symbols count separately. We require a public inverse map on the finite alphabet, an involution including self-inverse symbols. This is a hypothesis to check at model release, not permission to add symbols.

**Balanced-presentation compilers (B1).** A construction in B1 certifies its output by a finite derivation from the empty word using any collection of valid identity relators with an even total multiplicity in every inverse-symbol orbit. Wrapping by arbitrary conjugators, arbitrary splicing, cyclic rotations of relators, arbitrary word inversion, and both directions of every equality certified by the relators are permitted. Number of steps, their distributions, the lengths of intermediate words and the choice of balanced relators are unrestricted. In particular the implementation need not expose a derivation. A stronger obstruction would apply to every identity-output law whose inverse-orbit count vector modulo two is zero, or approximately so. This includes both global compiler designs that sample equal paths with prescribed letter inventories and local rewrite-chain designs enforcing balanced relator moves. The class does not assume that all true relators are balanced.

**Componentwise synthesis (B2).** If the supplied library comes with distinguished subalphabets (e.g. directional factors), a second model implements relators supported in single parts as well as conjugation, splicing and arbitrary globally valid inter-part commutations. It may also use any globally valid rewrite preserving upon deletion of other parts the product in each retained part. B2 need not be contained in B1. Its projected component return condition is efficiently falsifiable on a displayed point if evaluation there fails. Which relators can evade B2 in the actual model is open.

## Actual architecture F-CP1, completely specified conditional on its model interface

Inputs are unary lambda, positive even m, an ordered list S with inverse involution, and a public polynomial-time sound predicate Comm(a,b) on pairs of letters. Use the canonical predicate true when a=b or a=inv(b), false otherwise until a concrete release documents an additional certified commuting table. All fair bits used below are fresh and independent, across loops and invocations. DrawV(n) reads ceil(log2 n) bits and returns their integer reduced modulo n (zero bits if n=1). Its modulo bias is part of the law. 

1. Draw m/2 independent letters X via DrawV(|S|) in the given order. Set Y=X.
2. For m^2 rounds (if |Y|<2 use no rounds), draw j=DrawV(|Y|-1) in zero-based indexing, draw a fair bit b, and if b=1 and Comm(Y[j],Y[j+1]) then swap these adjacent symbols in Y. X stays fixed.
3. Form W = X followed by reverse/inverse(Y). Draw j=DrawV(m), rotate W left j positions, then independently with probability 1/2 reverse/invert the whole W. Output the resulting word. At m=0 return the empty word. No claim covers odd inputs. No retries or conditional sampling oracle occur.

The product is always identity since every performed interchange preserves the product of Y, and rotations and group inversion preserve identity. Repeated queries use the same public inputs with fresh random tapes. The sampler uses polynomial time given the interface. Candidate membership in B1 follows from the paired starting word, commutator substitutions and invariance under the displayed symmetries. A different B1 architecture grows random nested relation diagrams from independently sampled balanced relators and conjugators, then runs global same-length balanced substitutions. B1 also includes samplers drawing directly from a tractable neutral model and so need not make local edits in their actual implementation.

## Intended question and release gates

Quantify ideal bridge mass outside B1 or B2 for the exact primary alphabet; establish any nonnegligible bound on an infinite sequence. Consider poly-many independent observations. Do not equate the existence of a relator with quantitative mass. Primary model sources, finite raw bridge references, actual relation witnesses, and reduction/security assessments remain pending.

A class-escaping construction must admit unbalanced relations (for B1), or cross-part relations with a nonidentity projected endpoint (for B2). Record the precise surviving and failing properties after any repair. Every change in model, predicate, law, target or class receives a new version.
