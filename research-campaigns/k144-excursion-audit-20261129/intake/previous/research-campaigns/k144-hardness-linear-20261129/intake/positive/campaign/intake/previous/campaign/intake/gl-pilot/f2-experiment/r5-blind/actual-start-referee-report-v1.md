# Fresh actual-start reduction audit v1

Role r5-blind, NONBLIND exact-version referee. Written 2026-11-14 before 21:05 UTC. Reviewed full r2-quantitative/proof-v2.md, SHA256 f86974aa18f6665ed9fb2ee6c0c4540b7450650d687906d12b75f0c1a4eedb3c. Full request, source hash, and exposure declaration are in actual-start-audit-input-v1.json. This review is correlated same-model review, not independent certification.

## Recommendation

**Accept the mathematical conditional reductions R2-SPLIT (S1), ST-F1 => (S2), and the stated dependency separation. Do not accept ST-F1 itself:** it remains unproved. I found no correction needed in the reviewed version. Final project acceptance still belongs to the coordinator's dependency and artifact gates.

The argument does not infer spectral-tail control from the small initial mass of the hyperplane cuts. It explicitly proves why that inference would be invalid. The refuted global-gap route is therefore not being silently reinstated, and the proposed actual-start convergence claim remains unresolved.

## New spectral split and constants

Under the frozen exact kernel each transported pair refresh is a conjugated conditional-expectation projection. Its spectrum lies in [0,1], and half laziness places K's entire spectrum in [1/2,1]. This is stronger than reversibility alone and is correctly stated as a kernel-structure input.

Let g0=f0-1, with the retained warm bound ||g0||_2^2<2^(4d^2). The reviewed projection P_slow uses the closed interval [1-2/m^2,1]. The complement is [1/2,1-2/m^2), so all complementary eigenvalues have absolute value at most 1-2/m^2. Since admitted nontrivial m>=2d+6>=10, the threshold is positive and the displayed splitting intervals are consistent.

The constant eigenfunction has zero coefficient because g0 has mean zero. If reducibility creates other eigenvalue-one vectors, their centered components are included in the slow projection. Thus the proof does not assume connectivity or replace the full stationary target by a component law.

Writing the eigenbasis expansion and squaring its norm gives an exact orthogonal sum. The slow contribution at time T is bounded by S_F1=||P_slow g0||_2^2; the fast contribution is bounded by (1-eta)^(2T)||g0||_2^2. At eta=2/m^2 and T=d^2m^2,

2 eta T=4d^2,

so the fast squared-norm bound is

exp(-4d^2) 2^(4d^2)=exp[-(4-4 ln 2)d^2].

No factor of two has been lost between the squared L2 norm and total variation. TV<=||K^T g0||_2/2 yields exactly S1. If ST-F1 gives S_F1<=exp(-2d), then sqrt(a+b)<=sqrt(a)+sqrt(b) yields exactly

TV <= (1/2) exp(-d)+(1/2) exp[-(2-2 ln2)d^2].

Both constants 4-4 ln2 and 2-2 ln2 are positive. This upper bound is negligible in d and uniform in admitted m. For polynomially many independent outputs the usual product-measure TV inequality multiplies it by at most the number of outputs; no new mixing assertion is needed for that step. This statistical conclusion does not by itself verify implementation runtime or security properties beyond statistical proximity to the declared target.

Verdict: S1 is a proved deterministic spectral reduction given the retained warm bound and kernel inputs. S2 is conditional on ST-F1. ST-F1 is not proved by either line.

## Retained warm bound and dependency audit

I checked the algebra of R2-WARM in the full retained v1. The raw-word map is injective provided the stated actual F1 construction is retained: the prefix determines its deterministic completion and optional triple, after which the ordered padding symbols can be recovered from their doubled positions. Summing squared raw probabilities gives M^-L E[M^-k(P)], and multiplying by |Omega|=M^m p_m(I) gives p_m(I)M^r E[M^-k(P)]. Independent conjugation and cyclic rotation are permutations of the uniform identity fiber; averaging their L2 isometries contracts the norm.

The bound k(P)>=floor(d/2)+2 follows by separate even/odd rank cases. The endpoint estimate p_m(g)<=1/M is correct: conditioning on the first symbol yields a sum of M distinct previous-endpoint probabilities divided by M. The special d=2,3,4 arithmetic and the d>=5 polynomial exponent comparison support the uniform squared-norm bound <2^(4d^2).

This algebra relies on the actual F1 implementation properties named in the reviewed proof, especially completion length equal to rank and independent fresh padding and conjugation. I did not inspect candidate_v1.py anew in this task. Those remain explicitly retained model/implementation dependencies already reviewed elsewhere; they are not silently upgraded by this spectral audit. Given those dependencies, the warm calculation is valid.

The density evolution f_t=K^t f0 follows from reversibility and is correctly used. The terminal Rayleigh derivation in v1 uses its explicitly normalized tilted spectral weights q_j and Jensen's inequality in the correct direction. It includes extra eigenvalue-one modes and is a valid alternative sufficient route, with TE-F1 itself still unresolved.

ST-F1 and TE-F1 are not claimed to imply each other. That is appropriate: a mode exactly at the threshold belongs to the closed slow projection but can still satisfy TE-F1 after substantial decay; conversely tiny slower mass can dominate a terminal Rayleigh average after faster mass has disappeared.

## Rare-cut mass does not certify the new condition

For a normalized centered indicator h_A, direct expansion gives

<g0,h_A>^2=[mu0(A)-pi(A)]^2/[pi(A)(1-pi(A))].

The stationary denominator is essential. The example pi(A)=epsilon^3, mu0(A)=epsilon makes this squared coefficient asymptotic to 1/epsilon even though the actual initial event mass tends to zero. The formula is correct for any event of nontrivial stationary mass, and the example is a valid pair of event probabilities.

Moreover an indicator with small Rayleigh quotient need not itself be an eigenvector. Its Rayleigh quotient controls a weighted spectral average; no identity turns initial event probability into the coefficient of the entire slow spectral subspace. Therefore the R2-CUT-START estimate supplies neither ST-F1 nor its negation.

The proof explicitly states all these limitations and does not later use the cut-mass bound as an input to S1 or S2. Its updated claim graph is correct: R2-WARM plus spectral structure implies S1; ST-F1 plus S1 implies actual-start TV convergence; the initial cut-mass estimate remains a separate side lemma. The global hyperplane theorem refutes a worst-case gap and arbitrary-start guarantee while leaving this actual-start branch open.

The initial mass bound's own conditioning is sound under the stated actual F1 construction: condition on the independent conjugator, then on the full iid prefix, and only then use the fresh independent padding. The completion/triple constraints can only reduce the event probability. A union bound over 2^d-1 hyperplanes gives the stated span-deficiency probability. This is not a sequential multiplication of selected marginal probabilities.

## Three-state regression, checked by hand

For u=(1,-1,0), v=(1,1,-2), the vectors are orthogonal in the ordinary and uniform-pi inner products. Their ordinary squared norms are 2 and 6, so the matrix J/3+(1/4)uu^T+(33/200)vv^T has nonconstant eigenvalues 1/2 and 99/100. Expanding entries gives K13=K23=1/300, K12=149/600, K11=K22=449/600, K33=149/150. All entries are nonnegative, rows sum to one, and every diagonal is at least one half.

The proposed density (111/100,91/100,98/100) is positive and has mean one. Its slow squared mass is 1/5000 and fast squared mass 1/150. At t=10, Bernoulli's inequality gives A>=1/6250 and B<1/100000000. Thus B/A<1/16000<1/48, which is exactly enough for (A/100+B/2)/(A+B)<1/50. Scaling the slow amplitude down while allowing sufficient fast-mode decay demonstrates that small final error need not satisfy that terminal Rayleigh threshold.

This regression does not test ST-F1 for the transvection kernel. It tests only an invalid necessity interpretation of TE-F1. I was told the coordinator's exact regression passed but did not read or rerun that file; the arithmetic above is a separate hand check.

## Boundary and status ledger

| Claim | Referee disposition | Dependency or limitation |
|---|---|---|
| R2-WARM algebra | valid | retained actual F1 completion/padding/conjugation properties |
| R2-SPLIT S1 | accept conditional reduction | warm bound and exact K spectral interval |
| ST-F1 => S2 | accept implication | ST-F1 is locally explicit and unproved |
| ST-F1 for d>=3 | OPEN | no slow-projection bound supplied |
| Inclusion of centered lambda=1 modes | correct | reducibility is tolerated rather than assumed absent |
| d2 S_F1=0 for admitted m | correct | gap=1/m>2/m^2 for m>=10; fresh reviewed boundary theorem |
| Tiny initial cut mass => ST-F1 | rejected inference, correctly excluded | missing stationary normalization and spectral control |
| TE-F1 necessity | rejected, fixture valid | terminal Rayleigh can be small after useful mixing |
| Actual-start convergence in general d | OPEN | requires ST-F1 or another proved sufficient condition |

The m=0 and m=2 controls are outside this spectral-tail formulation and are correctly handled separately. Odd feasible words in d>=3 remain excluded by the declared sampler interface. No bound polynomial in 2^d is substituted for one polynomial in d.

No mathematical tool execution, new code, descendant, Git command, or network operation was performed for this audit. The only new files are this immutable report and its input/exposure JSON.
