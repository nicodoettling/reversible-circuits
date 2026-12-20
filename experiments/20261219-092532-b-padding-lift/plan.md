# Stationary B and decomposable prefixes

Created 2026-12-19, 09:25 UTC. Base commit f6918c46e048339aa330fb67e978da69df5bcb6e.

**Target.** Stationary iid positive Toffoli words in experiment B and the finite-time public output of the padded compiler. Each step holds with probability 1/2, else redraws a uniform nonwrapping window of length four uniformly among all same-product alternatives including self. Products act rightmost first. No identity conditioning. The logical decomposition check is deterministic.

**Claims to check.** The signed reduction should match each coefficient of the entire public view, including both random pads and the insertion index. A fixed endpoint test need not detect index errors. A compact prefix of a guarded gate should agree with explicit neighboring swaps at every cut and split into its two descendants, with dirty scratch restored.

**Parameters.** Exact rational checks at 3 wires and lengths 4 through 6, plus a four-wire case. Times 0 through 2 on small cases. Include interior edits, both boundaries, a singleton replacement class if available, and nontrivial classes. For prefixes use small logical cubes including zero and several free bits. These are unit checks outside the asymptotic security regime. No sampler tuning, random seeds or statistical inference.

**Failure modes.** Off-by-one indices, bias from repeated occurrences, loss of a factor of two, silent conditioning on valid locations, orientation reversal, unguarded behavior outside the selected slice, dirty scratch left changed. Stop on exact disagreement.

Run `python3 -B check.py > results.jsonl` here with Python 3.14.4, standard library only. Report sizes and exact residuals. Record proof dependencies separately.

**Extension before execution.** Check conditional affine transport, pivot exchange, orthogonal controls, the incident-swap relation, and logical reduction of equal-product words. Enumerate ordered transpositions on a three-bit cube for the semantic checks and all words of lengths up to four over four points for normal forms. Check elementary identities at their actual native widths. These checks cover semantic identities and selected derivations only. The proof of paths uses the earlier ordered-products, label and padding lemmas, whose independent audit remains pending.

**Additional deterministic checks.** For k=3 and 4 enumerate all logical gates and all point swaps. For every applicable pair check the at-most-three-bit line restriction, the two affine images and the conjugation on all physical states. Verify the number of prefix merges through the all-ones boundary, and distinguish support of the coded logical walk from the native law via an editable identity pad. No parameter selection by test outcome.

**Logical simulation extension.** Start from the literal concatenated expansion of four logical gates g,h,h,g on k bits with g=(0,1 -> 2) and h=(1,2 -> 0). Take 128 attempts at k=4,6,64,128 for each seed 19001,19002,19003. Hold half the time. Otherwise choose a uniform admissible length from 3,4,5 and uniform nonwrapping window, and redraw uniformly by exact completion counts. The target is this logical finite-time law. Test sparse storage against a materialized word at k=4,6 and window equality at every width. Exercise all completion ranks on S2 through S4 for lengths up to 5, and verify exact identity word totals and component counts for S3,4 and S4,4 and S4,6. Check the midpoint count formula at small b. No inference of mixing. Run `python3 -B logical.py > logical.jsonl` with the same Python environment.

**Executable check.** Emit actual guarded Toffoli words from the final dictionary at k=4,6 and evaluate all assignments including dirty wires. Validate each end-to-end logical block against direct expansion with selectors on and off, to avoid a whole-identity-only test. No physical padding path or large-width output is materialized.
