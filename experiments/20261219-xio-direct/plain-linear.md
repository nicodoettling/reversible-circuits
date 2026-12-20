# Q18. No point, even in the final linear comparison

20 December 2026. **Author reduction; missing short publisher.**
[Q17](rectangle.md) removed the explicit point from the task of
the local evaluator. Here the remaining comparison does not have
a point, exceptional address, mixed-radix displacement, or arbitrary
challenge distribution either. The hidden extra column has an
ordinary affine description with independent box offsets. Crucially
the observer in this proof knows the offset and both keys. There
is no assumption of secrecy about any of them.

This gives a sufficient *algorithm design problem*, not a premise
on a cryptographic experiment. Only a constructive solution, together
with the ordinary independent premises stated in the surrounding
proofs, would supply the [December B](plan.md) compiler.

## 1. Simple output specification

Take Q17's parameters, in particular

    B=L^2,  D=2^floor(m/1024),   C=2^(n^4),   q=2 C^2,   R=Z/qZ,
    l=n^2,   J=C 2^(7l),     J'=C 2^(8l),    J''=C 2^(10l).

Each box has the indicated width, consecutive signed integers
starting at minus half the width. Work for sufficiently large n.
Seek one bounded issuer Plain on a public L by D matrix A and an
L-column y, private D-column u and bit a. It should issue a
program for the L entries of

    A u + a y.                                                       (18.1)

Use precisely Q17's shared row convention: one common fixed schedule
of instruction variables per output bit (address or bits of that
public row), with both permutation choices published. For every
fixed a on independent uniform A,y,u, allow probability eta0 of
any failure to give whole five-state products for all entry bits
together, up to circular error J' in each residue. For some fixed
0<gamma<1 require length <=L^(1-gamma) for all bits together.
Use bounded poly(N) generation, including every exceptional tape.

The only publication comparison requested of Plain is this one.
Independently draw A, theta*, u uniformly, and e* from independent
J-boxes. Put y=A theta*+e*. Give the test A,y,theta*,e*,u.
Compare the *entire* issued collections for

    Plain(A,y,u,0)       and       Plain(A,y,u-theta*,1).             (18.2)

Denote the required upper bound by beta0. Both eta0 and beta0 must
be negligible in N at the actual nonuniform polynomial budgets.
There is just one fixed law and one positive shift. The shift in
the true values is exactly e*. The issuer never receives theta* or
e*, nor the other private input.

As a sanity check, adding independent J'-boxes to the actual readings
and printing the results in a fixed order costs O(L J/J') variation
in (18.2), even given the full comparison context. Its price is at
least L. Conversely computing the literal dot product with explicit
key bits has low cost, but does not supply the publication proof.
No claim of a short implementation of both requirements is made.

## 2. Two counters

Write V=[A | b] for the actual Q17 matrix of a bucket axis, and
z=(x,t) for its key, x a D-column, t one residue. These names are
local to this note: t is not a position. Make the same preparations
for the other axis, using independent coins. Let

    S={0,...,3l} union {n^4+1},
    K=5l bits divided into two counters:
    low:  0<=r<4l,     mu_i=2^r,
    high: 0<=r<l,      mu_i=2C 2^r.

The index i specifies a counter and a bit. S indexes the required
comparisons, not the physical counters. This uses the simplification
in the [internal review](review-q9-q11/plain.md).

Once per bucket and axis sample independent uniform D-columns rho_i
and independent J-box columns h_i. The shared preprocessing tables are

    y_i=mu_i b + A rho_i + h_i.                                      (18.3)

All the generating fields can be retained in the comparison.
This extends Q17's public lookup schedule to these additional row
inputs. They are charged as shared data, not derived from just the
addressed bits of V.
For every individual application of the linear reader draw fresh
independent uniform D-columns u_i and fair bits a_i. Issue

    d=t-sum_i mu_i a_i,       x0=x-sum_i (u_i+a_i rho_i),             (18.4)
    Plain(A,y_i,u_i,a_i) for every i.

Do not separately release the a_i,u_i, program tapes or the
linear key. Read the residual A x0 + b d plus all the program
values. With ideal values this is

    A x + b t + sum_i a_i h_i.

Including every permitted numerical error it differs from Vz
by at most K(J/2+J')<=J'' eventually. Hence use J'' **instead of**
C R2 in Q17; the final bound is now

    r_Q9 C R1 + P (2 J'' + 2 C R1 + R1^2) < q/4,

where R1=2^(3l), P=n^2 and r_Q9 is the rank-coordinate count.
The external errors, d0,g, and (17.9)-(17.10) are unchanged.
In particular no large offset h_i becomes part of the linear
key displacement requested by (17.10).

For correctness each marginal A,y_i is exactly uniform. Every mu_i
divides both q and J, since the largest exponent is n^4+l.
For uniform b, mu_i b is entrywise uniform on the multiples of
mu_i. Each interval of J integers hits every residue modulo mu_i
equally often, so adding h_i gives independent uniform entries
even given A,rho_i. Adding A rho_i preserves this law. With the
independent u_i,a_i, Q17 can take

    eta <= K eta0.                                                   (18.5)

A union bound suffices across each reuse of these tables.
The macro's original Q17 share coins and mask choices do not use
the preprocessing. No joint change of the honest tables given
their own randomizers is asserted.

## 3. Hiding every required displacement

In (17.2) write b=A theta+C e_s+e, v=(-theta,1)^T.
Fix one exponent j in S and lambda=2^j. Compare the macro on
z and z+lambda v. If j<=3l add 2^j modulo 2^(4l) to the low
counter, leaving its lower j bits fixed. For j=n^4+1 increment
the high counter modulo 2^l. Leave the other counter unchanged.
Their joint distribution is exactly preserved. Charge the single
wrap, of probability at most 2^(-l), as a coupling exception.
Off wrap, denoting bit changes
by delta_i in {-1,0,1},

    sum_i mu_i delta_i=lambda.

Set theta_i=mu_i theta+rho_i and u'_i=u_i-delta_i theta_i.
The translated keys are still independent uniform conditional
on the outer variables and bits. Both residues in (18.4) stay
**exactly** unchanged since
sum_i delta_i(theta_i-rho_i)=lambda theta. It remains to compare
the changed Plain outputs, with this fixed common residual.

At each changed bit, (18.3) has the form

    y_i=A theta_i+e_i,       e_i=h_i+mu_i(C e_s+e).

The last shift has an integer lift q_i of infinity norm at most
C 2^(4l+1). For j<=3l use mu_i<=2^(4l-1) and |e|<=2^(l-1).
For j=n^4+1 use mu_i=2 C 2^r; then mu_i C vanishes modulo q,
and the remaining term has norm at most C 2^(2l). The separate
high counter is essential: a carry from a low counter is never
propagated through intermediate exponents up to n^4.
Thus the cost of translating all L boxes at this index is at most

    b_err = 2 L 2^(-3l).

Here is the embedding retaining the complete public data, not just
a marginal comparison on y_i. Given (18.2), use its A. Sample
the outer theta,e independently, generate b from (17.2), and take

    rho_i = theta* - mu_i theta,     h_i=e* - q_i.

The right hand side for h_i is signed integer subtraction. In the
intermediate context use a total encoding even outside the original
interval, or a common dummy there. Formula (18.3) holds modulo q
with the supplied y. This is the intended joint law up to b_err:
rho_i is uniform and translation accounts for the complete h_i,
**including** its public copy. Generate all other preprocessing
normally using the same A,b. For a rising bit use the supplied
u as its initial key, for a falling bit use u-theta* and reverse
the comparison. Generate all other original u's and the required
changes using their known theta_i. Compute (18.4) on the original
side with the outer key z, sampled independently uniformly by the
reduction for the Lin comparison. Regenerate every other call under the
same shared preprocessing. No challenged issuer tape is needed.

This holds with the outer witnesses, all residuals, the other
transition keys of Q17 and both original sources. For the larger
composition use the current-key simulation of [the rectangle
review](review-q9-q11/rectangle.md) to fill the rest of the slot
and the other shares; preprocessing is sampled once, not freshly
per occurrence. The two outside changes of public matrices in Q17
can construct (18.3) directly without any programmed witness.
The r-th affected bit, counting from the first incremented bit at
r=0, flips only if all r lower affected bits are ones. Its probability
is 2^(-r) before discarding wraps. Summing the resulting bounds over
bits and averaging over the independent counters gives

    beta <= 2^(-l) + 2 (beta0 + 2 b_err).                            (18.6)

Uniform random bit strings can be averaged with the counter order
fixed for each comparison. No division by a probability and no
exponential hybrid over values of a counter are used.

## 4. Price and first open algorithm

The y_i rows are shared row inputs, as in Q10 Section 6, prepared
once per bucket axis. The secret choices for each Plain list and
the residuals use the same address arities as the corresponding
Lin keys of Q17. The generating fields, even if stored, cost only
poly(n)(I/B)(L+D) entries for both axes together. The affine
residual has a fan-in-two circuit of depth at most
64 log2(D+2)+O(log n) by Q10; its flattened price at these
parameters is at most poly(n) B^(1/8)=poly(n) L^(1/4).
The remaining sum over K terms adds O(log n) levels, including
normalization, modular carries and all offsets. The effective
linear price is at most

    poly(n)(L^(1-gamma)+L^(1/4)).

For example use gamma_eff=min(gamma,3/4)/2 in Q17 once the
deterministic size inequalities fit. All emitting schedules
are independent of private bits. Include every other call and
regeneration in one nonuniform size enlargement, polynomial in
N at fixed parameters. Substitute (18.5)-(18.6) and J'' in Q17,
then use the Q9 and outer ledgers as stated. This yields a fixed
positive saving, not the old numerical exponents. Verification,
fallback and finite exceptions are as in Q17.

**Remaining obligation:** actually construct the short (18.1)
issuer and prove (18.2). The issuer needs no location as input,
no equality on unknown functions, and no implication between
a pre-experiment and a post-experiment. The comparison is still
of complete programs with all auxiliaries. An ordinary decision
comparison alone is not being asserted to imply it.
