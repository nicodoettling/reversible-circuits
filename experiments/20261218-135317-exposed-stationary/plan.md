# exposed-stationary

- Created UTC: 2026-12-18T13:53:17.752671+00:00
- Objective: Reduce full circuit exposure to public tests on one stationary random word. Examine the tests and implement a native compiler.
- Target distribution: Full ordered gate-list compiler with independent masks and same-product walks. Every gate including padding and every factor boundary is public.
- Base f6918c46e048339aa330fb67e978da69df5bcb6e, 18 December 2026.
- Ordinary positive Toffolis, rightmost gate acts first. The attacker has the whole ordered circuit, the public pair and arbitrary polynomial advice fixed before sampling. No black-box limitation. No noise. Target finite-time compiler law, not uniform on identity circuits.
- Freeze a new proposed compiler. At length m, K holds with probability 1/2, else redraws a uniform nonwrapping window of four from its entire same-product fiber including self. Use iid uniform starting words. Test A gives the old first gate with the entire K^t output vs an independent gate. Test B gives the whole input, a uniform window index, and the K^T output vs that output after an extra nonlazy update at the public window before K^T. Distinct challenges release one circuit each. Both tests concern stationary words, no conditioning on endpoint.
- At n even and >=26 take L=n^4, r=L+1, M=2L+5, t=r^3 and T=M^3. At each internal cut draw an independent iid mask word of length L. Surround the original input with two copies of gate zero at each end. Use L copies of zero as identity boundary masks. Each released factor is K^T applied to left mask inverse, a single gate followed by four zero gates, and right mask. All factor boundaries are public. No thinning or burn-in.
- Check algebra for all four-letter words on three and four wires. Verify that one public window test suffices to expose a specified equal-product change. Check reverse conditioning with a small exact Markov calculation. Work out parameter loss including the same hidden mask on the two sides. Check positivity and boundary cases.
- Reduced walk cases n=26, L=12,22, four independent seeds 14101..14104 and 24101..24104 with 128 and 64 replicates per seed respectively. Each test uses fresh samples. Use the existing audited pattern sampler. Test A by occurrence of the old first gate anywhere and by whether it can commute to the start, using analytic independent baselines. Test B by a relay stratum (ACAC or CACA on five distinct wires) and by a braid stratum (ABAD or BABD with D disjoint from the other three wires). Compare the two orientations of the braid with identical padding and ambient iid masks. Use whole-word parity of the first gate for the braid and appearance of either gate for the relay. Report conditional and raw game scales separately.
- Direct compiler comparison on ACAC vs EDED on wires 3 to 8. Preselect whether A or C appears anywhere in any of the four challenge factors. Outside slots are ignored by this test, so only the four factors and their five masks need to be simulated. Also check the first challenge factor alone. No auxiliary hidden keys are used by any detector.
- Use simultaneous 95% independent-trial Hoeffding bounds across tests and sizes. Empirical results are for small dimensions. They cannot validate cryptographic security. Test a shorter-schedule analytic obstruction if possible. No changes to the earlier sampler or manuscript.
- Run bash run.sh and python3 -B check.py > checks.jsonl. Record exact parameters, seeds, compiler versions and hashes. The main risks are leaking the hidden mask through a hybrid, conditioning on rare events without accounting for dilution, and confusing oracle with description security.

## Derived proofs before final checks

For A test a prefix average of gate parity with a linearly decreasing
weight, using the earlier exceptional-window census. For B apply conditional
mutual information to obtain an unconditional finite-time upper bound.
Check the latter with the exact three-wire kernel in a separate check.
For a first-gate or local update counterexample to a short schedule, give
the actual test. Verify the full compilation chain for both directions
across the crossing transfer and its endpoints. Use exact rational weights
for the reversal checks. No chains at the intended n^4 scale will be claimed.

## Boolean exposure test after observing the relay

Take (x0 AND x1) AND x2 and x0 AND (x1 AND x2), same dimensions and
same length. Use two work wires 3,4. Test for T(0,1 to 3) in the single
published factor at the first AND of the forward evaluator. No other
factor is examined. Use n=26,L=22, four fresh seeds 34101..34104,
128 samples per arm per seed. Report a separate 95% independent Hoeffding
interval for this fixed follow-up test. Generate a full reduced example
per arm and re-evaluate the serialized outputs, including dirty inputs.
Run bash boolean.sh. All seeded outputs are research diagnostics only.

## Derived prefix test and a boundary repair

Evaluate a prefix of each saved public release at the first differing
factor and cancel its known Boolean implementation prefix. Check that the
resulting gap is the exact weight-two query expression. Recompute the rates
by integer propagation using counts of bit flips. Check the cancellation on
the actual released words. Use uniform permutations of four points to test
the complete-factor function law after adding a second independent mask
at every boundary. Full gate-list privacy requires a separate argument.
Run python3 -B prefix.py > prefix.jsonl.

## Separating syntax from every complete factor map

Pair-specific diagnostic, deliberately outside the one-input compiler.
For each prefix difference D_i computed from the two fixed associativity
examples, independently choose a uniform power and prepend it to a
common iid mask. Check orders on all 8192 inputs. This exactly equalizes
the joint law of all complete factor functions. At the first changed slot
the left mask is iid of length 22, and the right consists of either gh
or zz followed by 20 iid gates. Here g=T(0,1 to 3), h=T(1,2 to 3), z
is gate zero. Couple the two worlds by opposite choices of this bit.
Use independent walks. The measured factor has identical action sample by
sample. Retain the presence test for g. Use a second matched presentation
with the same function of the bit but a different realization. Specifically
z h z equals gh, so append the length-five identity for the nonzero bit
and use eight copies of z for bit zero. Here the common tail has length
14, so both versions keep L=22. Fix both tests before inspecting results.
Use 4 new seeds per version and 128 paired draws each. Simultaneous 95%
Hoeffding bounds for paired differences. Run bash matched.sh.

## Literal gate access after XOR sharing

Before the stationary compiler, replace each word position by a public
catalogue of all possible letters. Encode the selector of each letter
by r binary shares with that XOR. Each bit is represented by four zero
letters or a four-letter relay. For the tested g=T(0,1 to 3) use the
intermediate wire 4. In the first factor of each share check for the
first relay letter T(0,1 to 4), then take XOR across the r outcomes.
These factors are four positions apart and their randomness is disjoint.
Estimate the single-bit response in 512 trials per branch and evaluate
the exact power identity for r=2,4,8 using a simultaneous confidence event.
New seeds 74101..74104 at L=22, n=26. Also verify the share-string laws
and all-state action on small widths. Run bash share.sh.
