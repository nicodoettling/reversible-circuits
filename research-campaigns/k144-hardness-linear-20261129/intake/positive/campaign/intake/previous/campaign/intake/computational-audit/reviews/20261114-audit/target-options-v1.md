# Fixed Versus Generated Libraries: Proposed Target Contract

Date2026-11-14. This is a specification comparison, not a construction or a
hardness claim. The two user-preference questions were sent asynchronously
while the proof reviews run. Pending a reply, the recommendations below do
not silently amend the original target or authorize a new research loop.

## Common Model and Resource Accounting

Specify security parameter lambda, permutation degree N(lambda), output length
m(lambda), symbol encoding and public gate evaluator before a construction.
Output is an explicit length-m word with product identity on every execution.
Its comparison law is uniform over that exact ordered-symbol identity fiber,
not uniform group elements, one orbit, arbitrary relators or a setup-defined
easy distribution. Infeasible lengths must be rejected explicitly.

For succinct work, lambda=Theta(log N) and time poly(lambda,m) is an
output-sensitive requirement. It does not imply o(N) total work when m is
already Omega(N); any sublinear claim must name a corresponding length range.
State uniform/nonuniform and classical/quantum adversary classes, advantage,
auxiliary data and query budget. A cited LPN-related quantum assumption does
not by itself give a quantum or classical sampler-security reduction.

## F: Fixed Public Library, Recommended Primary Target

The generating family S_lambda and its public representation are fixed before
sampler randomness and are not chosen to accommodate the sampled identities.
There is no trapdoor setup in this target. An efficient sampler outputs words
computationally indistinguishable from U_(S_lambda)(m;id), with exact identity
correctness. Existing statistical samplers are controls, not cryptographic
assumptions. Public product-preserving moves may postprocess a candidate but
must still overcome its efficiently visible invariants or syntax.

Make repeated sampling an explicit target: for every allowed polynomial q,
the joint q-output interface must match q independent ideal bridges, with
the same fixed public library. Do not infer it from a one-sample statement
without the appropriate reduction/adversary hypotheses, since the ideal
conditional sampler may not be efficiently available. Hardwired ideal samples
are nonuniform advice, and cannot be challenge-dependent without explanation.

This retains the original practical interpretation: anyone can request fresh
identity circuits over the agreed gates. A decoding assumption under which
even finding relevant relations is hard on a random library cannot simply
be declared an enabler for this sampler. That is an obstruction to that named
model and parameter regime, not to every fixed structured gate library.

## K: Setup-Generated Library, Separate Alternative

An explicit Setup(1^lambda) outputs public gate-library description pk and
possibly a secret trapdoor sk. State the public-library law, any required
comparison to a prescribed library law, and the distribution of sk given pk.
Sample(pk,sk,m) must produce correct identity words and hide its planted
structure relative to the uniform identity-fiber law for that SAME pk.

The ideal comparison is (pk, q independent ideal bridges conditional on pk),
with exactly the same setup marginal unless a separate library-hiding game
is declared. An adversary can request repeated outputs under one pk. Generating
a different pk together with every word answers another experiment. A joint
bounded planting result cannot be substituted for adaptive or arbitrary
polynomially many outputs under a preexisting key. No such reusable trapdoor
construction has yet been established by the interrupted run.

This target may be worth studying, but does not count as solving F. The
library must not be chosen after the fact to make its ideal law trivial.
Stating 'LPN-like' or 'pseudo-mixing' alone supplies neither a construction
nor an assumption-to-security reduction. The actual named assumption's
public data, noise, query interface and parameter window must match the proof.

## Density Is a Route-Specific Hypothesis, Not a General Eligibility Rule

The C-dense bridge reduction legitimately assumes a nearly mixed base walk.
Its output-length counting obstruction applies in that regime. The desired
computational identity-word target need not require the endpoint walk to be
statistically mixed or close to uniform over the full generated group.

Recommended: allow statistically unmixed short regimes, but require a declared
nontrivial comparison law and attacks against repetitions, support, parity,
rank, public invariants and obvious mirror syntax. A candidate may instead use
a different theorem with its own hypotheses. Statistical density is not the
definition of computational pseudorandomness, and log|G|=poly(log N) alone does
not guarantee short mixing of a chosen generator walk.

## Proposed Priority and What Remains a User Choice

Recommend F as primary, K as a separately labeled alternative, and no blanket
density eligibility restriction. Preserve full-coverage group goals as another
axis: choosing GL/Sp changes which permutations are realizable and cannot be
advertised as a theorem for arbitrary reversible gates on N points.

Before WP3 or new candidate generation: obtain the user's model preference,
finish exact-version disposition of R1/R2/R3, then specify one concrete library
and first discriminatory test. This audit does not launch WP3, bless GA/GB/GC,
or solve the all-length statistical sampling problem.
