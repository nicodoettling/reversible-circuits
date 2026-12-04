# Noisy reversible-circuit codes and Fourier connections

Date: 2026-12-04. User asks for a computational assumption with error, like
LPN, and confirms that FFT means fast Fourier transform/butterfly operations.
This is a bounded assumption-design and attack audit, not a mixing campaign.

## Targets

1. Establish an exact ordinary-LPN benchmark with full circuit descriptions.
2. Specify a nonlinear public reversible encoder conjecture without assuming
   a secure compiler: distinguish U(s,0) XOR e from uniform given public U.
3. Audit noisy identity-word/history proposals and transport of local faults.
4. Explain the algebraic and Fourier connections, including attack implications.

The main new candidate uses n>=4 wires, k=floor(n/4), noise eta=1/16,
and a public n^3-gate circuit U: choose each type NOT/CNOT/Toffoli uniformly,
then its valid placement uniformly. Secret s and Bernoulli output errors are
hidden. The attacker gets U and y, equivalently U and the canonical NOT
translation T_y. The null is the same U with a uniform n-bit y. No oracle-only
restriction. Fresh secrets across multiple challenges; repeated noise on the
same codeword is a separate, easily attacked game.

This is a different target from uniform identity words. The n^3 schedule is a
falsifiable candidate definition, not an accepted or recommended security level.
Circuit application order will be stated explicitly; algebraic products act
rightmost first. No assumption transfers from transposition mixing by analogy.

## Work and validation

Three independent roles own roles/lpn, roles/noise and roles/fourier. Each
records a halfway checkpoint and final report. The coordinator synthesizes
proofs and a claim ledger, retaining attacks and missing dependencies.

Exact deterministic checks: LPN-to-translation encoding; error conjugation;
Bernoulli replacement attenuation of endpoint equality; Boolean Fourier
conjugation of NOT/CNOT/Toffoli; low-weight dual-check noise bias. Small
enumerations corroborate algebraic identities, never security. No sampler
implementation changes. Python standard library, seed null.

Expected failures: revealing secret factors in a published gate list;
unrestricted fault-tape inversion; low-weight dual checks in sparse encoders;
moving noise without tracking its correlations; treating linear-subclass
hardness as a reduction for the random nonlinear ensemble; conflating FFT table
cost polynomial in 2^n with polynomial in n.
