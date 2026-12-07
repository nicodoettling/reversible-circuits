# Global notation audit: checkpoint

Scope: every main-paper input except rank_recursive_sampler.tex, which has a
separate owner; supplement inputs inspected for dependent notation.
Target: presentation/type discipline only. Existing theorem regimes, kernels,
counts, and security premises remain fixed.

Initial finding: outside the rank section, there are no literal formal sums
of permutations. The sole explicit group-algebra dependency is the final
preliminaries paragraph. Ordinary sums of counts, probabilities, matrices,
and conditional variances are valid and should remain.

Concrete issues to repair:

1. Define a transition kernel as a real stochastic matrix before writing its
   mixtures, powers, and eigenvalues; define I and matrix composition.
2. Replace kernel-on-word shorthand for compact scrambling with a draw from
   an explicitly written transition law.
3. Replace an unexplained rank-one covariance tensor by finite real vectors
   and a positive semidefinite matrix with the same trace argument.
4. Identify the random-transposition matrix behind the character calculation;
   clarify that the one-step sign eigenvalue -1 is excluded from a bound on
   other absolute eigenvalues.
5. Define count and distance notation locally in the separate supplement.

No manuscript files have been edited. Proposed copies and a scoped report
will be written only in this role directory.
