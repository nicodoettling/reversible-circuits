# Constructive polynomial library report

Date: 2026-12-12. Verdict: inconclusive for the user's desired connectivity theorem; keep the presentation-compression lemma as a precise partial result.

## Target and result

The target is uniform on all ordered identity words of exactly m slots over a distinct-permutation alphabet S_n containing I and inverses. It must generate A_(2^n) or S_(2^n), have polynomially many gate choices, and each gate must have a polynomial-size elementary reversible implementation. Products act rightmost first. The graph permits every same-product replacement of a contiguous block of k slots by k slots, for 2 <= k <= min(b,m). Any lazy heat bath assigning positive probability to all these moves has this graph. The m=0 and m=1 identity fibers are singleton.

**Unresolved:** this worker has not produced such a library with a constant number of components for constant or logarithmic b. Nor has the worker proved it impossible.

## A polynomial alphabet can remove every group-valued short-relation obstruction

**Proved lemma.** Suppose G has a finite presentation on generators X whose total literal relator length is L. There is a symmetric alphabet S of O(|X|+L) distinct elements of G, including I, such that G is presented by the complete set of correct equations ab=c among these elements (and inverse/identity equations). Thus those equations, written as pair replacements ab <-> cI, generate all group relations algebraically.

Proof. For each defining relator x_1 ... x_l=1, with each x_i a generator or inverse, adjoin the evaluated prefixes p_i=x_1 ... x_i for 1<=i<l, their inverses, and I. Identify duplicate elements. Among the true quadratic equations are p_i x_(i+1)=p_(i+1), the first-step definition, and the final equation p_(l-1)x_l=I. These define each prefix and recover every original relator. Let Q be the group on the enlarged symbols subject to all correct quadratic equations and I=1. The original presentation maps onto Q, since its original generators generate all prefixes and all original relations hold in Q. Evaluation maps Q onto G. Their composition G->Q->G is identity on the original generators. Hence both maps are isomorphisms.

In particular, if a proposed label is obtained by mapping the alphabet to another group, maps I to its identity, and respects every equal-product pair replacement, it factors through G. Every identity word therefore receives the trivial label. If the auxiliary image z of I is not initially its identity, pair relations aI=Ia make z central in the generated image. Normalize each gate image by z^(-1). The normalized map factors through G, so every length-m identity circuit has the same original label z^m. This eliminates the algebraic label mechanism used for the bounded-alphabet obstruction. It does not imply connectedness of a fixed-length word graph.

**Literature dependency checked:** Guralnick, Kantor, Kassabov, Lubotzky, *Presentations of finite simple groups: a quantitative approach*, Theorem A, gives alternating groups bounded presentations of total length O(log N); the paper explicitly counts literal word lengths and includes alternating groups as rank N-1 over the field of one element. Applying the lemma gives O(log N)=O(n) distinct gates with correct quadratic equations presenting A_N. The abstract group claim is applicable for N>=5.

Source: https://arxiv.org/pdf/math/0602508, Theorem A on PDF page 2 and length definition on page 3. This is separate from the computational-approach paper's bit-length theorem; binary exponents are not literal short words.

**Two missing steps:** (1) prove every length-m null word can be contracted while never exceeding m occupied slots, and (2) establish polynomial-size NCT implementations for the chosen presentation generators. Prefix gates have polynomial implementation cost conditional on such implementations for the base generators, because each prefix has O(n) factors. Neither missing step follows from the cited theorem.

## Why the obvious compressed Coxeter route stalls

Standard adjacent transpositions have non-increasing braid/cancellation reductions, but require N-1 choices. Replacing the list by a fixed sparse swap and binary arithmetic shifts compresses the generating set. However, the basic conjugation needed to move a shift past a swap produces a new sparse swap absent from the compact alphabet. Expressing it by the compact generators may expand a full circuit. No no-growth simulation of the Coxeter reductions was found.

This is a failure of the attempted proof route, not a proof that such a compact alphabet cannot work.

## A sufficient proof target

A particularly clean sufficient condition would be a system of true local rewrites u<->v of lengths at most b such that every null word admits a derivation to the empty word with non-increasing word length. With the idle primitive, replace deletions by idle padding and commute idles past adjacent gates, obtaining a path to I^m in exactly m slots. The condition must be proved on all null words, including those with no initial idle slots. Merely presenting G, or proving a filling bound c*m with c>1, is insufficient.

## Audit and boundary checks

This report contains no numerical experiment. The presentation-compression proof is elementary and does not rely on testing. Duplicate prefix elements and prefixes equal to identity are identified, which can only add true relations; the two-surjection argument still applies. Inverses are explicitly included. No parity claim for ordinary NCT synthesis of S_N is made: without ancillas all elementary NCT gates are even for n>=4, so direct ancilla-free implementation of odd global permutations is impossible.

Files written by this worker: checkpoint.md and report.md in this role directory only. No shared source or manuscript was edited.
