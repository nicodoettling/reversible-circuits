# Review of the integrated cryptographic theory

Date: 2026-12-07. Scope: the coordinator's new
`cryptographic_hiding.tex` and `cryptographic_history_recovery.tex`.
Read-only review; no manuscript edits. This is correlated internal proof
review, not independent referee certification.

## Finding

The requested algebraic arguments are sound and retain the source notes'
essential scope. The one correction needed to make the exact-obfuscation
construction strictly polynomial-time is a bounded implementation of the
ideal finite-range sampling. The local-observation theorem should also make
its source/descriptor independence and noise-sampling hypotheses explicit.
These points were sent to the coordinator during review.

## Corrections and clarifications

1. **Strict PPT scrambling.** The exact heat-bath law uses uniform choices
   from ranges whose cardinalities need not be powers of two. Exact rejection
   sampling has unbounded worst-case time. The compiler source report already
   addresses this. Cap the attempts per draw using a polynomial bound on the
   number of draws, as in the OWF proof. On exhaustion, output the padded
   original lift. This preserves exact functionality on every run. Coupling
   bounds the change in output law by a negligible quantity, and the triangle
   inequality preserves computational hiding. An abort symbol would instead
   require an additional correctness convention, so returning the valid lift
   is the cleaner implementation.
2. **Local observations.** State that descriptors are sampled independently
   of the source conditional on the public program, as well as independently
   of one another. The proof uses the unchanged conditional source law after
   revealing descriptors. Also require an efficiently samplable public noise
   law, for example a fixed dyadic Bernoulli parameter. The distinguisher
   generates fresh noisy reference bits.
3. **Fixed-length dynamic programming.** Specify the palindrome source, or
   retain the efficient source-recognition and witness-extraction hypotheses
   from the enumeration theorem. For an arbitrary source map, efficient
   sampling alone does not let the dynamic program identify admissible initial
   states and extract their source witnesses.
4. **Boolean circuit basis.** It would be useful to fix a standard bounded
   fan-in Boolean basis before the lift construction. The described evaluator
   is polynomial for the usual AND/OR/NOT or AND/XOR/NOT bases. This is a
   definition clarification rather than a defect in the construction.

## Canonical all-state lift

The source is
`experiments/20261204-mixing-crypto-building-blocks/roles/compiler/report.md`.
The new proof preserves its construction and asymptotic bounds.

The evaluator satisfies

    U_C(x,y,z) = (x, y xor F_C(x,z), z),
    F_C(x,0) = f(x), and U_C^2 = id.

In rightmost-first `Q V Q V`, the exponents of U_C are b and
b xor [z=0]. The predicate is unchanged because U_C preserves z. Their XOR
is [z=0], and the two flag toggles cancel. The resulting permutation depends
only on f and the shared register sizes, including on dirty workspace.
Initializing z=0 shows faithfulness in the reverse direction as well.

The borrowed-bit construction for a multi-controlled NOT is valid for
arbitrary initial values. Each recursive subroutine restores its borrowed
wire. The decomposition splits the quantity j-1 into balanced parts and gives
the stated quadratic recurrence. Adding one control to each NCT gate costs a
constant number of gates, while the zero test has quadratic cost in workspace
size.

Common **even** padding is valid for these lifts. Their implemented length
is `2|Q|+2|V|`, regardless of the parity of the subroutines. Thus pairs of
identical gates suffice. General NCT words can have either parity and would
need a different padding argument; that broader case is not claimed here.

## Statistical-overlap barrier

The source is `experiments/20261204-local-hiding-test/proof.md`.
The manuscript states the same essential hypotheses: common polynomial
dimensions and length, a faithful lift, all equivalent Boolean circuits in
the covered size class, polynomially many constant-window updates, and
overlap on a valid gate word.

A shared endpoint and two legal histories form a polynomial certificate.
Each update is checked on at most thirty active wires. Accepted histories
preserve the full lifted permutation, so they certify circuit equivalence.
The overlap premise supplies completeness. Comparing a formula with the zero
circuit gives UNSAT in NP, and hence NP=coNP.

The scope caveats are correctly preserved. Mere common abort outcomes do not
qualify. Computationally indistinguishable laws need not overlap. Histories
with functionality-changing faults do not certify equivalence. Bounds
polynomial in explicit permutation degree do not satisfy the compact-size
premise. No irreducibility theorem is needed.

## Independent local-observation obstruction

The source is Theorem 4.2 of
`experiments/20261206-noisy-history-assumptions/proof.md`.
Let c=1-2 eta and gamma=Cov(f_u,f_v), conditional on the public program and
the two independently sampled descriptors. The new test has

    E H = 2 gamma,
    E G_shared = c^2 gamma,
    E G_fresh = 0.

The fresh source draws used by H and G are disjoint, so H and G are
independent under this conditioning. Acceptance `(1+HG)/2` therefore has
advantage c^2 gamma^2.

The indicator span contains every function of a constant-width gate window.
Its dimension is at most the displayed D, even though the number of possible
Boolean readout functions can be much larger. The covariance operator has
trace a and rank at most D, giving `tr(M^2) >= a^2/D`. Averaging over the
public program and applying Jensen gives the stated advantage lower bound.
Coupling each experiment to its descriptor-wise majority bits gives
Delta <= 4q E a. Combining the inequalities yields the exact constant
`c^2 Delta^2/(16 D q^2)`.

The theorem correctly restricts to D>0, fixed observation width, polynomial
description parameters and independent descriptors. It does not refute
arbitrary correlated observation schedules. The two explicit sampling
hypotheses listed above should be included for a fully stated PPT theorem.

## Terminal-noise syntax criterion

The source is Section 1 of
`experiments/20261205-public-rewrite-code-attack/roles/theory/report.md`.
The manuscript's hypothesis and bound match that source.

A substitution changes the odd-multiplicity count by at most two.
Since 2t <= m/8, the clean event at threshold `(7/8-epsilon)m` forces
the noisy word below `(1-epsilon)m`. For a uniform word, the exact
expectation is `d/2 [1-(1-2/d)^m]`. The equal-symbol-pair bound gives mean
at least `m-m(m-1)/d=m-O(n)` under the specified schedule.

For large n, the gap from the mean to the threshold is at least
epsilon*m/2. Each of the m independent coordinates has bounded-difference
constant two, so the concentration exponent is

    -2 (epsilon*m/2)^2 / (4m) = -epsilon^2*m/8.

The stated distinguishing advantage follows. Its asymptotic hypothesis on
p_n remains unresolved. The theorem is not a recovery attack and does not
apply automatically to interleaved faults.

## Elementary internal/terminal separation

The affine three-symbol map has linear part

    A = [[1,1,0],[0,1,0],[0,1,1]]

and offset 011. It rotates the two parity fibers in their stated
lexicographic orders. A commutes with reversal, so its two-block clean code
is exactly `w=reverse(v) xor 101`.

The single internal fault produces `(100,011)`. It violates all three
disjoint coordinate-pair constraints. Every clean word differs in exactly
one coordinate of each pair, hence in exactly three coordinates overall.
The theorem's assertion of distance three from every clean endpoint is
therefore correct. The alphabet and short schedule differ from the frozen
growing NCT candidate, as the text explicitly states.

## One-way-function reduction

The revised proof correctly uses a coupling rather than exactness of the
generator conditioned on global successful sampling. A uniform tape with
fixed reserved fields defines a total polynomial-time function. Exhaustion
probability is at most delta=2^(-n-40), including adaptive range choices.

A successful tagged output can only have successful-tape preimages. Each
such tape yields an accepted source/history witness, regardless of ambiguity
or differences from the originally planted witness. Restricting inverter
success to the successful branch loses at most delta, and replacing the
bounded law by the ideal law loses at most another delta. The stated
epsilon-2 delta recovery bound is conservative and valid.

The reduction uses the uniform classical assumption as stated. It does not
upgrade to nonuniform or quantum security. The later obfuscation definition
explicitly uses a stronger nonuniform convention and asserts no implication
from the recovery assumption. The approximate-iO discussion correctly
separates input-distribution correctness from computational hiding of exactly
equivalent circuits.

## Disposition

Keep the mathematical claims at their displayed scopes. Incorporate the
strict-PPT scrambling implementation and the explicit observation-sampling
hypotheses. Retain the unresolved labels on the recovery assumption,
equivalent-description hiding, asymptotic terminal-noise event, and
approximate-obfuscation obligations.

Changed file in this review phase: this report only. No experiments were run;
the coordinator is independently checking the small separation example.
