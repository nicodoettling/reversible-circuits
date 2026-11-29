# Common model and target v1 (frozen)

The pilot is G_d=GL_d(F_2), d>=2, acting on F_2^d, fixing zero.
S_d consists of exact labels (u,c), with u,c nonzero d-bit vectors and c(u)=0,
representing I+u c. Labels are uniquely determined by their matrices over F_2.
Use uniform counting measure on symbols. Products g_1...g_m act rightmost first.
The target U_d,m is uniform on the ordered symbol words with product I.
Security parameter is d; N=2^d. The library is succinct, not an explicit list.
Sampling one uniform symbol, multiplying matrices, and evaluating gates must
have polynomial bit cost in d. Explicit output length m costs at least m.
Any proposed runtime is poly(d,m); sublinear-in-N additionally requires m=poly(d).

F: The public S_d is fixed independently of sampler randomness. For each
polynomial q(d), compare q independent calls to Sample(d,m) to q independent
U_d,m words. State uniform or nonuniform classical PPT adversaries and any
auxiliary information. An ideal sampler is not an available reduction primitive.

K: Setup(1^d) -> (pk,sk), with an explicit public-library law. Compare
(pk, q outputs of Sample(pk,sk,m)) to (pk, q independent uniform identity
words over that SAME public library conditional on pk). Setup marginal is
identical in the two games. Online repeated sampling is not finite word-first
batch planting. Neither K nor F silently solves the other. Classical PPT is
the baseline; quantum security requires separate assumptions/proof.

Every output must have prescribed length and identity exactly. Handle m=0,
infeasible m=1, m=2, d=2 periodicity and odd relations for d>=3. Density is
not a universal eligibility condition. State each admitted length regime.
No MCMC kernel is implicit: a recipe using one must specify its full kernel.
No statistical or computational security follows from finite experiments.

Common obligations: identity/length; exact tiny references and normalization;
word syntax/invariants and repeated samples; named missing reduction; full
proof dependencies; bit costs and randomness model (expected exact sampling
versus strict worst-case PPT). Freeze versions; preserve rejected recipes.
