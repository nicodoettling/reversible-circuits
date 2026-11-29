# Frozen blind report v1

Frozen 2026-11-14 before 20:53:36 UTC. Role r5-blind. This report used only the frozen task and the three permitted audit skill files listed in the input-hash appendix. No prior project proof, intake, other worker report, project map, handoff, or coordinator assessment was read. The coordinator communicated scheduling only. This is same-model correlated blind review, not independent certification.

## Verdict

**PROVISIONAL proved boundary result:** for d=2 and every positive even m, the exact frozen kernel has spectral gap 1/m. In particular it is irreducible and exceeds the requested 1/(dm) bound in this dimension. A complete algebraic proof is below. It has not yet received the required fresh recheck, so the audit status remains PROVISIONAL.

**Unresolved:** irreducibility and gap >=1/(dm) for d>=3 throughout even m>=2d+6. I found neither a counterexample nor a proof. Uniform reversibility is explicitly insufficient to infer either assertion.

**Conditional:** the desired gap bound, if valid on the entire fiber, would imply that T=d^2 m^2 steps forget every start to exponentially small total variation in dm. The exact quantitative statement below resolves the meaning of “forget.”

## Frozen model and dependencies

Let q_d=(2^d-1)(2^(d-1)-1). The library consists of all q_d uniquely labeled transvections I+uc with u,c nonzero and c(u)=0. Every pair determines a unique matrix since the field is F_2. Products act rightmost first. The fiber Omega_d,m consists of all ordered labeled words of length m with product I; U is counting-uniform on that complete fiber.

K holds with probability 1/2. Otherwise it picks i<j uniformly, transports the jth transvection left by H at j-1,j-2,...,i+1, uniformly refreshes the adjacent pair at i,i+1 subject to its product, and applies the inverse Hurwitz moves at i+1,...,j-1. There is no wrap. Exact refresh implementation, product preservation, uniform reversibility, and stationarity are assumptions authorized by the frozen task. Neither connectivity nor any quantitative inequality is assumed.

No literature result is used. The algebra below is a direct calculation. No sequential product of marginal probabilistic bounds is used; the cached-prefix regression is therefore not implicated.

## Complete d=2 spectral calculation

For d=2, the action of GL_2(F_2) on the three nonzero vectors identifies it with S_3. Its three transvections are the three transpositions. Identify them with the affine reflections r_a(x)=-x+a on F_3, a in F_3. Then r_a r_b is translation by a-b, and

H(a,b)=(b,2b-a).

For positive even m the identity condition is

V={a in F_3^m: a_1-a_2+a_3-...-a_m=0}.

Thus U is uniform on the (m-1)-dimensional vector space V. For a fixed ordered pair (a,b), all its same-product ordered pairs are exactly (a+k,b+k), k in F_3. A refresh chooses k uniformly.

Consider the entire i,j update on a word a. Moving b=a_j left changes each intervening original a_l into 2b-a_l, while b itself arrives unchanged at i+1. Refreshing the adjacent pair adds k to a_i and to b. The inverse Hurwitz move is H^-1(x,y)=(2x-y,x). During the reverse transport it changes each intervening entry to

2(b+k)-(2b-a_l)=a_l+2k=a_l-k,

and places b+k at j. Therefore this update is exactly

a -> a+k v_ij,

where v_ij has entries 1 at i,j, -1 at i<l<j, and 0 elsewhere. Directly, v_ij lies in V. This formula includes adjacent pairs, where v_i,i+1=e_i+e_i+1.

Let zeta be a primitive cube root of unity. Every character of V can be represented as chi_lambda(a)=zeta^(lambda.a), lambda in F_3^m, with two representatives equivalent iff their difference is a multiple of w=(1,-1,1,-1,...). Pair averaging at i,j fixes this character when lambda.v_ij=0 and sends it to zero otherwise.

Define R_i=sum_{k<i}lambda_k-lambda_i. Since 2=-1 in F_3, a direct expansion gives

lambda.v_ij=R_i-R_j.

The map lambda -> R is invertible: it is triangular with nonzero diagonal -1. Moreover R is constant iff lambda is a multiple of w; indeed constant R=r recursively gives lambda=(-r,r,-r,r,...). Thus the trivial character corresponds exactly to constant R, and every nontrivial character corresponds to nonconstant R modulo addition of a constant vector.

For n_a=#{i:R_i=a}, put b(R)=n_0 n_1+n_0 n_2+n_1 n_2, the number of unordered pairs with unequal R entries. Its character eigenvalue under the lazy kernel is

1-b(R)/(2 binom(m,2)).

Every nonconstant R satisfies b(R)>=m-1. To see this, take any nonempty proper color class of size n; its pairs with the complement already number n(m-n)>=m-1. Equality is attained by a vector with m-1 entries of one color and one entry of another. Since every R has a lambda preimage, such an eigencharacter exists. Hence

gap(K)= (m-1)/(2 binom(m,2))=1/m.

All nontrivial characters have eigenvalue less than one, so the eigenspace at one is one-dimensional. Equivalently, the permitted adjacent vectors span V, so this chain is irreducible. The latter gives a separate elementary connectivity check. For m=2 the formula yields gap 1/2, matching the direct boundary calculation below.

## Boundary and near-minimal cases

* m=0, any d: Omega is a singleton; K is identity and TV distance to U is already zero. A nontrivial spectral-gap claim is unnecessary; the singleton gap depends on convention.
* m=1, any d: the identity fiber is empty, because the library excludes I.
* m=2, any d: the only words are (t,t). The one pair refresh is global uniform resampling on q_d states; K=(I+J)/2 and gap=1/2.
* d=2, odd m: the fiber is empty by the sign homomorphism in S_3.
* d>=3, odd m>=3: the fiber is nonempty. With e_i standard basis and e_i^* coordinate covectors, choose A=I+e_1 e_2^*, B=I+e_1 e_3^*, C=I+e_1(e_2^*+e_3^*). These are distinct permitted transvections, AB=C, and ABC=I. Appending doubled transvections realizes every larger odd length. These fibers are excluded by the stated Sample regime; oddness alone is not an emptiness argument in d>=3.
* m=4, any d: connectivity follows for any involution library, independent of special transvection structure. If abcd=I then ab=dc. Refresh the first pair to obtain (d,c,c,d); refresh the middle (c,c) to (d,d), giving (d,d,d,d); refresh the first and last doubled pairs to a fixed reference doubled label, reaching a common word. Every step has positive probability in K because adjacent pairs are allowed. This is a qualitative result only; it supplies no requested spectral bound.
* Every even m has at least one identity word by repetition of a doubled label. The admitted nontrivial regime starts at m>=2d+6, but existence does not prove connectivity.

The m=4 reduction does not extend automatically: a general longer identity word need not have a contiguous four-factor identity block. Any argument assuming such a block is an unproved reduction lemma.

## Exact missing inequalities for higher dimension

For a chosen i,j let B_ij denote the Hurwitz transport bijection and let Q_ij be conditional expectation in transported coordinates given every outside coordinate and the adjacent pair product. Let P_ij=B_ij^-1 Q_ij B_ij denote the conjugated conditional expectation as an operator, with the pullback convention chosen consistently. Each P_ij is an orthogonal projection in L^2(U). Define

D_ij(f)=<f,(I-P_ij)f>_U.

Equivalently D_ij(f) is the U expectation of the conditional variance of f in those transported pair fibers. With C=binom(m,2),

E_K(f,f)=<f,(I-K)f>_U=(1/(2C)) sum_{i<j}D_ij(f).

Consequently the following are exact standalone obligations:

**Connectivity lemma IC(d,m):** if D_ij(f)=0 for every i<j, then f is constant on Omega_d,m. For this finite chain, IC is equivalent to irreducibility. It only asks that locally constant functions be globally constant.

**Quantitative lemma PI(d,m):** for every real f on Omega_d,m,

Var_U(f) <= [d/(m-1)] sum_{i<j}D_ij(f).

Since 2C=m(m-1), PI is equivalent to gap(K)>=1/(dm) and implies IC. This is a precise minimal missing analytic lemma, not a newly established proof. A structural proof could instead provide a stronger explicitly quantified comparison or coupling inequality, but it must actually imply PI with the declared constants. Mere availability of pair substitutions or existence of a common normal form does not supply it.

Dependencies: IC depends only on the move graph. PI depends on exact refresh probabilities and the chosen laziness and pair selection. The global mixing conclusion depends on PI, not merely stationarity or IC. A support or orbit invariant would refute IC; a test function violating PI would refute only the claimed numerical gap unless it also had zero energy.

## What T=d^2 m^2 would prove, conditionally

For m>=2, laziness makes K positive semidefinite. If its global spectral gap gamma is positive, the standard finite-dimensional spectral expansion and Cauchy-Schwarz give, for every starting state x,

||K^T(x,.)-U||_TV <= (1/2) sqrt(|Omega_d,m|-1) (1-gamma)^T.

For completeness, the point-mass density relative to U has squared centered L^2 norm |Omega|-1; each nonconstant eigencomponent contracts by at most (1-gamma)^T, and L^1<=L^2. No assumptions about independent time steps beyond the Markov kernel enter this bound.

The last label is determined by the first m-1 labels when it is permitted, so |Omega_d,m|<=q_d^(m-1). If gamma>=1/(dm) and T=d^2 m^2, then

||K^T(x,.)-U||_TV <= (1/2) exp[-dm+((m-1)/2)log q_d].

Since q_d<2^(2d-1), a simpler weaker bound is

||K^T(x,.)-U||_TV < (1/2) exp[-(1-log 2)dm-(log 2)m/2].

Thus the proposed T would indeed give exponentially small error in dm conditional on the claimed gap. It is not exact uniformity after finite time, and a requested numerical tolerance epsilon should instead be tracked explicitly through

T >= gamma^-1 [ (1/2)log(|Omega|-1)+log(1/(2 epsilon)) ],

with a ceiling and trivial-small-state handling. A positive but unspecified gap alone does not justify the proposed polynomial T. A bound polynomial in 2^d would likewise not prove efficiency polynomial in d.

## Failed approaches and residual scope

The blind pass did not find a high-dimensional invariant or bottleneck. That failure is not evidence of polynomial mixing. Hurwitz moves themselves can be realized through same-product pair choices, but this observation neither proves that the additional pair choices merge every orbit nor controls their probabilities. Equal-pair refresh can introduce arbitrary labels, so invariants based solely on the subgroup generated by labels require careful checking and cannot be asserted without proof.

No finite enumeration, numerical spectrum, random experiment, or symbolic mathematics command was run. The only shell/Python operations created immutable text, read allowed skill files, checked time, and hashed inputs. One initial authoring command failed because `python` was unavailable; retry with `python3` successfully preserved task-v1.md. No package was installed. No blind claim was influenced by another worker's conclusions.

Recommended next check after release: a fresh referee should verify the exact d=2 update vector and Fourier diagonalization, then the Poincare normalization and TV exponent. The general d>=3 theorem remains OPEN until IC and PI are proved or explicitly refuted.

## Claim ledger

| Claim | Mathematical status | Audit status | Assumptions | Evidence | Required independent check | Action |
|---|---|---|---|---|---|---|
| d=2, even m>=2, gap=1/m | proved by derivation | PROVISIONAL | frozen K | full Fourier calculation above | fresh algebra/model recheck | consider promotion after check |
| arbitrary d, m=2, gap=1/2 | proved | PROVISIONAL | global doubled refresh | direct matrix formula | boundary recheck | retain |
| arbitrary d, m=4, irreducible | proved | PROVISIONAL | all doubled pairs permitted | explicit adjacent path | path recheck | retain qualitative scope |
| d>=3 odd fibers exist from m=3 | proved | PROVISIONAL | frozen transvection library | explicit triple | multiply three matrices | retain exclusion distinction |
| d>=3 admitted irreducibility | unresolved | OPEN | none beyond frozen assumptions | no proof or counterexample | IC | do not claim |
| d>=3 admitted gap>=1/(dm) | unresolved | OPEN | none beyond frozen assumptions | exact PI obligation | PI or violating function | do not claim |
| T=d^2m^2 gives exp-small TV | conditional | PROVISIONAL | global gap>=1/(dm) | spectral expansion/counting | constants and quantifiers | keep hypothesis adjacent |

## Input SHA-256 hashes

* `experiments/20261114-f2-convergence/r5-blind/task-v1.md`: `3b12f07e719c982415874346587e67bac0d0c6208dad90e9f8ea71045d4dd3ad`
* `/home/nico/.codex/skills/mathematical-proof-audit/SKILL.md`: `9350ffeb5aebe0b126710786586f94ef5d990be35b8b9defc8004136dae40318`
* `/home/nico/.codex/skills/mathematical-proof-audit/references/audit-protocol.md`: `2d076ba631c340d71f6259757c6207dbe230872810e9bad3188b215f46d095f4`
* `/home/nico/.codex/skills/mathematical-proof-audit/references/probability-regressions.md`: `ad7eecf93ed02e5b2957243a9bbb2cac8e8eeeb991971f4d77d0818cd04a4fa4`
