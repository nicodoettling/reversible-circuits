# A decomposable family as the basis for the assumption

**Verdict — keep the conditional reduction for review. The computational
assumption is unresolved.** [Seven-page argument](proof.pdf)

It suffices to consider conjugates of one fixed Toffoli. With z the low
bit, A a data-only Toffoli word and τ = T(i,h→z), the whole product is

    π_A(y,z) = A⁻¹ τ A(y,z) = (y, z XOR ((Ay)_i AND (Ay)_h)).

Every π_A has exactly 2^(n−3) disjoint neighbor swaps. Index the other
n−3 bits of Ay by r, set bits i,h in Ay to one and invert A to find the
swapped pair. For a prefix of b swaps, add a comparison r < b to the
predicate. This is uniform in the description of A and the index.
[Shmueli and Zhandry, Definition 38 and §5](https://opencryptology.org/2025/486/versions/20250716T143701Z.pdf#page=54)
give the relevant decomposition convention. No PRP theorem is assumed.

Restricting to all succinctly decomposable permutations would include
every polynomial-size word of ordinary Toffolis. Restricting to one
literal fixed permutation would lose the variable function. The family
above retains a fixed cycle type while changing which pairs are swapped.
Section 7 explains the additional local implementation condition needed
to use a general decomposition.

## Two precise options

1. **Keep the earlier game.** Require the [contiguous identity game](../20261218-110716-four-gate-hybrids/proof.pdf)
   only when the endpoint belongs to the family above. This is a
   semantic promise. Section 5 proves sufficiency. The previous
   [short-time obstruction](../20261218-113701-public-identity-test/proof.pdf)
   also extends to this version even if only τ itself is considered.
2. **Use a challenge with a directly checkable description.** On n−1 data
   wires take a public uniform eight-letter identity H = U⁻¹V. Between
   fixed outside words form

       W(U,V) = (P U Q)⁻¹ D (P V Q),

   where D is a fixed four-gate implementation of τ. Privately resample
   one of U,V at its old product, choosing the side fairly. The challenge
   is the full word after scrambling from the original or updated start.
   The change is in one contiguous four-gate window. All starting pairs
   have exactly equal all-state action by construction. The old short-time
   obstruction uses a fully random prefix on all n wires, so that proof
   does not establish a lower bound for this version.

Use even n ≥ 26, κ=n⁴, |P|+|Q|=(κ−4)/2−4 in the second game, ordered
positive Toffolis and rightmost-first evaluation. Scr appends κ identical
T(0,1→2) letters. Take M³ attempts at M=2κ. Hold with probability 1/2,
else choose a uniform nonwrapping window among M−3, then a uniform
four-letter word of the same product on **all n wires**, including the
current choice. No noise. The freshly sampled update, side and walk
history remain private. P,Q,H are public.

Assume advantage at most ε = 2^(−κ^α) for some 0 < α < 1 and every
polynomial-size nonuniform test, uniformly over P,Q at all large n.
Section 3 proves a 2Jε bound between the two diagonal starts for any
selected pair of four-letter words u,v of the same product. J is the
number of data-only eight-gate identities, at most d⁷ for alphabet size d.
The hidden local update is reducible across different half products.
The proof works separately in each square of a product fiber using
three signed test functions. That removes any need for global mixing.

For iO the remaining input is [Theorem 1 and equation (7)](../20261218-110716-four-gate-hybrids/proof.pdf)
of the compiled path study, pending independent review. The chosen A
toggles h by i s t [w=0] C(x), preserving all other data bits. Set i,s,t
to one and h,z,w to zero to recover C(x) in z. On k Boolean inputs
the advantage bound is 2^k poly(S,κ) 2Jε. Enlarging n polynomially
absorbs this cost. The compiler does not need to find the path.

## Finite falsification checks

The [exact checks](results.jsonl) cover all 675 public identities on three
data wires, 13,386 side-and-replacement choices including holds, and 34,719
entries in the linear identity of Lemma 2. They check all prefix actions for
one word per n=4 through 9 and all 32,768 inputs to two guarded AND
implementations. Product mismatch and allowing the conjugator to act on
the target have explicit failure examples.

The [walk diagnostic](trials.jsonl) uses reduced n=κ=26, M=52, T=140,608,
with no burn-in or thinning. Set z=0, i=7, h=2 and central intermediate
wire j=1. Q is empty. In written order P consists of T(1,2+l→3+l) for
l=0 through 6. The chosen blocks are u=ACAC and v=EDED, using the
following local names for individual gates only.

    A=T(3,4→5)     C=T(6,5→7)
    E=T(3,4→8)     D=T(6,8→7)

Accept when A or C appears anywhere. This detector and the contexts were
fixed before the runs. In 1,024 trials per arm the hits were 321 on
W(u,u), 46 on W(u,v), and 17 on W(v,v). The first two inputs differ
in four consecutive slots. Their acceptance gap was 0.26855. The diagonal
gap was 0.296875 with a conservative 95% independent-trial Hoeffding
interval [0.23685,0.35690]. J = 174,870,761,752,854,600. Applying the
2J bound to the lower confidence endpoint gives only about 6.77 × 10⁻¹⁹
for some public test at this reduced size.

For 2,048 uniform H trials compare a uniform letter of H to the whole
output and separately to its original position. The paired gaps were
−0.000610 and −0.000305, with standard errors 0.000473 and 0.000589.
Only 15 and 87 paired observations respectively had nonzero differences.
By symmetry of the half update, pairing the same output with the original
or updated public H gives the exact two marginals. Each test sees a
single public H. These null results have limited resolution. The 26.9
percentage-point gap concerns a chosen edge. Neither is evidence settling
security at κ=n⁴.

The stored trials use the previously [audited C++ conditional sampler](../20261218-113701-public-identity-test/report.md)
on 25 data wires for H and 26 wires for Scr. Whole outputs at 26 wires
were checked on 16 deterministic states in addition to the local rule.
Uncapped sampling and the capped implementation differ by the negligible
integer exhaustion term in §2. Sign, cycle types, support, fixed points
and characters of the product agree across each comparison. Naive
meet-in-the-middle history search costs exponential time in the general
schedule. The detector tests syntax.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Separate check | Action |
|---|---|---|---|---|---|
| Indexed optimal neighbor decomposition | Proved | Data-only A | §1 | Prefix truth tables | Keep |
| Split game controls diagonal starts | Proved implication | Uniform public H and hidden fair side | Lemma 2 | All small-fiber coefficients | Keep |
| General Boolean iO | Conditional | Compiled path and quantitative hiding in either game | §§4–5 | Guarded AND | Review |
| Short schedules for the old contiguous test at τ | Refuted | Earlier computer-assisted parity theorem | §6 | Agreement boundary recalculation | Reject |
| Chosen edit finite leak | Empirical | Reduced length | Four seeded runs | Separate uniform trials | Keep scoped |
| Security of the new split game | Unresolved | Full length, all large n | No proof | No direct full-scale simulation | Open |

## Reproduce

From the repository root at f6918c46e048339aa330fb67e978da69df5bcb6e.
Python 3.14.4, g++ 15.2.0, C++20, TeX Live 2025. No external runtime
libraries. The walk uses mt19937_64 seeds 8201 through 8204. Deterministic
checks use no seed.

```sh
cd experiments/20261218-123555-decomposable-toffoli
bash run.sh
python3 -B check.py > results.jsonl
mkdir -p /tmp/rev-dec-pdf-1218
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=/tmp/rev-dec-pdf-1218 proof.tex
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=/tmp/rev-dec-pdf-1218 proof.tex
```

[File inventory including pre-existing checkout changes](changed-files.md).
No sampler logic, project map or manuscript was modified.
