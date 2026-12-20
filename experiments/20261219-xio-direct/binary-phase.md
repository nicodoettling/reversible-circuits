# Q20. One public bit per row and one global correlation

20 December 2026. **Author reduction; missing short bit issuer.**
Combine the single-modulus method of [the binary key note](binary-route/plain.md)
with the averaged projection in [Q19](phase.md). The task below needs
only a first moment over *all* inputs. The comparison uses a fixed
pair of independent random keys and a binary column computed from
their difference. No extra offset or exceptional row occurs in this
last task. This is a sufficient **construction problem** for
[Q18](plain-linear.md), not a new assumption. The other independent
premises of the [December B](plan.md) route are unchanged.

## 1. Complete local target

Retain Q17 and Q18 parameters. In particular

    q=2^(2 n^4+1), C=2^(n^4), J=C 2^(7n^2), J'=C 2^(8n^2),
    L=2^(m/2), D=2^floor(m/1024), D'=4D, R=Z/qZ.

Use chi(x)=exp(2 pi i x/q). Let B(x) be one on the half-open
integer interval [q/4,3q/4) after reducing x modulo q, zero outside.
The task has public A' in R^(L by D') and b in {0,1}^L. Private
inputs are V in R^D' and one bit c. These can be supplied as
binary digits. Each issuance produces one bounded five-state
program of fixed public length <=L^(1-gamma), gamma>0 fixed.
Apply the Q7 fixed full-product test at each row to give a sign
F_r in {+1,-1}. Use the shared schedule as in Q18, with the
row index, the bits of A'_r and just b_r as public row variables.

* For independent uniform A',b,V,c,r and issuance tapes require

      E[ F_r (-1)^(c b_r) cos(2 pi A'_r V / q) ] >= tau,            (20.1)

  tau a known inverse polynomial in n. This is a *single* average;
  the two modes need not both contribute positively. Nor is there a
  conditional guarantee for any fixed row, matrix, key or column.
* Separately, draw independent uniform A',V0,V1 and set

      b_r = B(A'_r (V0-V1)).                                        (20.2)

  Retaining A',b,V0,V1, compare all instructions on (V0,0) versus
  (V1,1). Require gap beta_bit negligible in N at every enlarged
  nonuniform poly(N) size, uniformly in the public parameters.
  Neither issuer is given the other key.

Use bounded poly(N) generation and the conventions of Q19.
The two distributions of b are not interchanged in this proof.
We do not claim a construction attaining these properties.
For comparison, a conventional uniform-row prediction of the sign
of the cosine corrected by c b_r with error <=1/4 on the *first*
law would give (20.1) with a positive constant, by the mean
absolute cosine and the odd-entry bound of Q19. No prediction of
a comparison key from public data is requested or used.

## 2. Trials for Plain

We construct approximate readings of z_l=(Au+a y)_l on the public
A,y and private u,a of Q18. All modular operations here use q.
Only the weights w=q/2^p change as p ranges from
p0=n^4+8n^2 to p1=2n^4+1. Write g=p1-p0+1.
For each p and public pair draw an independent L-column Xi of
independent uniform integers in [0,w). Use it in all trials at
this p. This small added term makes w y+Xi exactly uniform for
uniform y; do not condition on Xi before using that fact.

Each trial uses independent *shared public preprocessing* as in Q19:

    P a uniform XOR shift of addresses,
    X uniform L by 3D,      S uniform 3D by D,      U=[I_D;S],
    A'=[P A-X S | X],       sigma a uniform D'-column,
    Y=P(w y+Xi)+A' sigma,    b_r=B(Y_r).

Keep all these fields. For each key in this trial take fresh
independent fair f in {0,1}, eta in {-1,1}, and uniform D'-column
rho, which may all be revealed. Use one fresh issuer on

    V=rho+eta (w U u - a sigma),        c=a XOR f.

At original address l read r=P l. Form the ideal complex observation

    Z=(-1)^(f b_r) F_r chi(-eta A'_r rho).                           (20.3)

It uses neither private a nor u outside the one bit issuer. There
is no acceptance test or postselection. In particular every trial
can be used even far from the two half-circle centers.

## 3. Averaging the rounding error

For fixed A',b,r let alpha(A',b,r) be the expectation in (20.1)
over uniform V,c and issuer coins alone. Its overall mean on
independent uniform A',b,r is a real number alpha0>=tau.
Given the shared data, for any fixed eta,f the translation of rho
makes V uniform. Substituting for rho in (20.3), averaging over
eta gives a cosine, since F_r is real, and averaging over f gives

    E[Z | shared data,u,a,l]
      = alpha(A',b,r) chi(w z_l+a Xi_l) chi(a (b_r q/2-Y_r)).        (20.4)

Indeed the sign (-1)^(f b_r)=(-1)^(c b_r)(-1)^(a b_r), and
A'_r(w U u-a sigma)=w z_l+a Xi_l-a Y_r.
The entire dependence on the original key u is now a phase factor.

For honest uniform A,y the pair A,w y+Xi is independent uniform.
At fixed P the matrix G=[A' | Y] is uniform, independent of S,sigma,
and

    P[A | w y+Xi] = G [ U   -sigma ]
                       [ 0      1   ].

Apply (19.6) to the bounded observable
alpha(A',b,r) chi(a (b_r q/2-Y_r)). It is a function of G alone
for fixed r,a. Average over P for this fixed l as in Q19.
For uniform G the residual b_r q/2-Y_r has the **same** uniform
law on the integers in (-q/4,q/4] for either value of b_r, and is
independent of A' and every other b entry. Hence the global mean
is alpha0 times

    1 if a=0,     (2/q) sum_{j=-q/4+1}^{q/4} chi(j) if a=1.

For a=1 the sum including its prefactor has imaginary part 2/q
and real part (2/q) cot(pi/q), eventually >=1/2 by the small-angle
limit (or the elementary finite geometric sum). Thus the averaged
observable has mean within 2/q of a real c_a>=tau/2.
No hypothesis about the imaginary moment of the private-key law
is needed. Multiplication by chi(a Xi_l) moves a point of the
unit disk by at most 2 pi/J' for every realization.

Put tau0=tau/2. The conditional mean over a fresh trial given the
original data and Xi is within tau0/256 of c_a chi(w z_l) except
with probability <=(512/tau0)^2 2^(1-2D) over A,y,Xi, eventually.
Indeed apply (19.6) and Markov at tau0/512, then add
2/q+2 pi/J'. The event is per p,l and fixed a; it is uniform in
u. Although the projection calculation uses the random Xi together
with y, the mean being bounded uses only fresh trial randomness
after fixing both. In particular no per-invocation low-order mask
needs to be secretly changed in the comparison.

Use T0=ceil(2^22 n^2/tau0^2) trials per precision.
Q19 Section 4 now applies to the phase chi(w z_l), with tau0
in place of tau. After the same dyadic grid, dot maximization
and parallel wrap corrections, every residue is within J' and
has the proper bit products except with probability

    eta0 <= L g [ (512/tau0)^2 2^(1-2D) + 4 exp(-32 n^2) ].         (20.5)

Trials for a single key are conditionally independent given the
original A,y,Xi,u,a at that level. Union bounds over levels, rows
and other calls do not require independent success on reused data.

## 4. One comparison distribution

In Q18's comparison draw y=A theta+e with e in the J-box. Hold
A,y,u,theta,e and the additional shared data in the comparison.
For a fixed trial set h=(-1)^f eta. The two private V inputs
when indexed by their **own** c values satisfy

    V0-V1=h(w U theta+sigma).

In fact conditional on the original inputs, P,S,X,eta,f,Xi these
are independent uniform by the bijective change of sigma,rho.
This conditioning is before releasing those two masks. Their
joint law also has uniform A' when the original A is averaged.
The trial's real column uses

    Y=h A'(V0-V1)+P(w e+Xi).

For an odd-entry row the unperturbed residue A'_r(V0-V1) is
uniform given A'. Away from the two boundary points B(-x)=B(x).
The perturbation has size at most w(J/2+1). Including exact ties
and a row with no odd entry, an upper bound on the chance that
**any** bit differs from (20.2) is

    b_err = L [2^(-D') + (2J+4)/J' + 4/q].                          (20.6)

This uses a direct interval count at both boundaries. Only
unconditional probabilities for a fixed trial are used.

To embed (20.2), sample P,S independently and take X from the
last 3D columns of A'. Set A=P^(-1) A'U. Draw u,theta,e in the
original law, form y, and generate the proper independent Xi for
this level. Draw eta,f and take

    sigma=h(V0-V1)-w U theta,
    rho=V_f-eta w Uu.

These are uniform in the requisite joint law by the same two
bijections. On the original side with a=0 the submitted key is V_f.
For f=1 reverse the challenge. Generate all other preprocessing
and masks, including every other invocation sharing this one
public A',Y,b. On a column mismatch return a common dummy or use
the actual column for all nonchallenged calls and charge the
discrepancy on each side. The lifted original observation includes
both private inputs and every printed instruction as specified in
Q18. This construction needs neither issuer's hidden tape.
Thus a fixed-order telescope gives

    beta0 <= g T0 (beta_bit + 2 b_err).                              (20.7)

The selection of the challenged trial is fixed before sampling.
No confidence, estimate or successful decoding is conditioned on
in this argument.

## 5. Price, composition and open step

P, A', b and Y are shared by all keys for an index (bucket, axis,
Q18 counter bit, precision, trial). Use the index, not equality of
the realized tables, for reuse. Xi is shared across trials at each
precision for a given pair index. Bit receives only A',b,V,c and
its own coins, not the public masks used by the rest of the reader.
The offset A'_r rho is computed once alongside the Bit program by
Q19's parallel dot product, not substituted into each instruction;
rho is on the key side. At each address the shifted input
and the additional binary b_r are public row lookups, not new
private full columns. The printed price, including all input
multiplexing, is poly(n)(L^(1-gamma)+L^(1/4)) at the Q17 shared
lookup arities. Use Q19's fixed rational precision implementation
and length adjustment, then substitute (20.5) and (20.7) in Q18.
The 5 n^2 counter terms of revised Q18 do not depend on the
particular Plain issuer. They use the actual shared preprocessing
everywhere. All computation, comparisons, checks and fallbacks
are bounded polynomially in N.

**First open step.** Give an explicit short issuer satisfying both
(20.1) and the full comparison (20.2). This note weakens the
needed utility of the [single-modulus proposal](binary-route/plain.md);
it does not supply that issuer or infer a new security premise.
It uses no algebraic promise about the public matrix beyond the
specified draws. The sign of a cosine in the moment is an analytic
tool, not a hardwired decryption oracle.
