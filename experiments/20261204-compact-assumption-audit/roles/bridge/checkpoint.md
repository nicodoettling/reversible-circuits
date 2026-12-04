# Bridge-assumption audit checkpoint

Status: independent analytical audit; 2026-12-04.

Target is the literal-word uniform law on length-m identity words over all distinct n-wire NOT, CNOT, and Toffoli gates. Gates are involutions; products act rightmost first. The proposed output starts from CC^{-1}, with C uniform of length m/2, and applies the actual half-lazy, nonwrapping, same-product heat-bath kernel with block sizes 2,3,4,5.

The new Zhandry paper, *Distinguishing Split Random Reversible Circuits*, attacks ideal split-conditional distributions. Its stated result does not directly attack actual obfuscator outputs. The same distinction applies here: replacing the two halves independently by their exact conditional laws is not equivalent to running the whole-word local chain.

An elementary attack on the actual proposed chain is available for short update schedules: test whether the first and last gates are equal. The seed always passes, and before either boundary is updated it continues to pass. Under the uniform identity bridge the test passes with probability at most d/(2d-1), where d is the number of distinct gates. This gives constant advantage for T <= (m-4)/4 and m >= 6. The coordinator supplied this candidate proof; I independently checked its endpoint-touch probability, counting argument, and spectral-moment inequality.

For unrestricted polynomial T, no refutation has yet been obtained. A stronger possible finite-propagation attack needs an audited spectral-gap input for the exact non-lazy, identity-free NCT gate walk; it is not currently promoted.
