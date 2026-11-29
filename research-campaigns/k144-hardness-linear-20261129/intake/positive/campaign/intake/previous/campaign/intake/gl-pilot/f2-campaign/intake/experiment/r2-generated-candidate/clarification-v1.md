# K-INVARIANT-CALIBRATION: average over public setup

2026-11-14. Immutable clarification to proof-v1.md Section7 and report-v1.md.
Provenance: the coordinator relayed r3's observation that the computational
game averages over public setup, so a necessary variance condition must
also average over pk. The author agrees. Original artifacts and their hash
bindings remain unchanged. The concrete transverse-library theorem is
unaffected because its attack probability is identical for every pk.

## Corrected general statement

Let Setup have public-key marginal mu_d. Conditional on pk, let sk have its
specified setup law. Let phi(pk,w) in {0,1} be one uniformly efficiently
computable class test. For each pk set

    alpha(pk) = Pr_{W from U_pk}[phi(pk,W)=1],
    P(pk,sk)  = Pr_{Y from Sample(pk,sk)}[phi(pk,Y)=1].

Assume that the two online calls use independent random tapes conditional
on the same full (pk,sk), and that the conditional one-output class mean is
exactly correct:

    E_sk[P(pk,sk) | pk] = alpha(pk)

for every positive-probability pk. No efficient algorithm for alpha(pk) or
for the ideal sampler is required by the distinguisher below.

Then the uniform polynomial-time test that the two observed class bits
agree has real-minus-ideal acceptance difference exactly

    2 E_{pk from mu_d}[ Var_sk(P(pk,sk) | pk) ].

Proof. Fix pk. Conditional on sk the real equality probability is
P^2+(1-P)^2. Its conditional expectation is
alpha(pk)^2+(1-alpha(pk))^2+2 Var(P|pk). The ideal conditional equality
probability is the first two terms. Integrating this nonnegative difference
against the SAME public-key marginal mu_d proves the formula. All random
variables and conditioning are explicit; no marginal independence is used.

Consequently K security against this efficient test requires

    E_pk[ Var_sk(P(pk,sk) | pk) ] = negligible(d).

It does not require negligible variance separately at every possible key.
The latter is a stronger worst-key requirement than the stated averaged
computational game. The corrected statement concerns each fixed uniformly
efficient class test; it is not a sufficient condition for full security.
The exact conditional-mean and conditional-independent-call hypotheses must
remain adjacent to it. A merely computational one-output statement is not
silently substituted for exact conditional class balance.

## Why the quantifier matters

For an elementary counterexample to the stronger interpretation, let pk be
a public bit with Pr[pk=bad]=2^(-d), and let the target output be one fair
bit at either key. For a good key, use fresh fair output bits on every
call; for a bad key, Setup chooses one fair secret bit and every call
repeats it. The one-output joint law is exactly ideal. The conditional
variance is0 at good keys and1/4 at bad keys, so it is not negligible at
the bad keys. Nevertheless its setup average is2^(-d)/4 and the two-output
advantage is2^(-d)/2. More generally, for any polynomial number of outputs
the real and ideal games differ only when pk=bad, so their total variation
is at most2^(-d). Thus nonnegligible conditional variance confined to
negligibly rare keys cannot itself refute the averaged K game.

## Effect on the frozen candidate and status

For the iid seed-bank construction of proof-v1.md,

    Var(P | pk) = 1/(4t)

for EVERY admissible pk, so the setup average has the same value and the
exact two-output advantage remains1/(2t). The classification, Setup/Sample
algorithms, strict bounded-time attack, balanced-bank exception, raw checks
and candidate rejection are unchanged.

The general calibration wording in proof-v1.md Section7 and report-v1.md
must be read with this correction. Author status: corrected/proved by the
displayed expectation identity, pending fresh reviewer confirmation. This
addendum changes no code and requires no new computational job.
