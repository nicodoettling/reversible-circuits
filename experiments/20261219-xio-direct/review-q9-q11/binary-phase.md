# Q20 binary phase: independent internal review, 2026-12-20

**Keep, conditional.** Reviewed the supplied specification and
[Q20](../binary-phase.md), SHA-256
`fc57e6f5c37fb610cf2053a9b1078e7a7c823be9758c2b3af54133e02fb01fdf`.
The combination works for the
[Q18](../plain-linear.md):17-52 interface. Use the fixed schedule
and full-list comparison of [binary Plain](../binary-route/plain.md):18-53,
with D'=4D and only the stated **global** cosine bound. The first
unproved step is the short binary issuer satisfying both requirements,
not a new premise. No per-table positivity, trial acceptance, or
independence between answers at different rows is needed.

## Probability and the shared low digits

Use Q19's p0,p1, H=p1-p0+1, Q=2^p, w=q/Q. All matrix arithmetic
here is at q. Put chi(x)=exp(2 pi i x/q), and B_q(x)=B(x/q).
Prepare Xi independently uniform in {0,...,w-1}^L once per public
pair index and p. Use independent P,X,S,sigma per repetition.
Within each issuance use fresh independent rho,eta,f and Bit tapes.
Bit sees only A',b,V,c and its own coins; the comparison can retain
all public masks. Average over rho,eta,f even when they are printed.

Fix original row l, mode a, inputs A,y,u, Xi and preprocessing
through sigma. Let r=P l, v=w U u-a sigma and z=(Au+a y)_l.
Since V=rho+eta v is uniform even at fixed eta,f,

    (-1)^(f b_r) F chi(-eta A'_r rho)
      = chi(A'_r v + a b_r q/2) F (-1)^(c b_r) chi(-eta A'_r V).

Averaging eta removes the sine term; averaging f makes c uniform.
Thus the conditional mean is exactly

    chi(w z+a Xi_l) alpha(A',b,r) chi(a (b_r q/2-Y_r)).            (1)

Here alpha is the real conditional cosine moment, possibly negative.
The global mean of alpha on independent uniform A',b,r is >=tau.
The sign correction uses f, not the private mode.

**Projection.** Write Z=[A | w y+Xi] and G=[A' | Y]. For fixed P,

    P Z = G K,          K = [ U  -sigma ]
                            [ 0     1   ].

Z is uniform over honest A,y **and Xi together**, not conditional on
Xi (except w=1). Given S,sigma, the change from Z,X to G is bijective,
so G is uniform independently of K. After dividing (1) by its first
factor the remaining observable F_a(G) has norm at most one. For
fixed original A,y,u,a,l,Xi the average of this observable over a
new trial with fixed P is exactly E[F_a(G) | G K=P Z], with K still
random: generation uses the original data only through Z. This last
point allows the outer probability bound to average Xi once even
though the trial repetitions share it.

For two independent K's, pivot on the first D and last rows of the
first copy. Modulo two the residual columns of the second have first
D columns S_2-S_1 and final column the tail of sigma_2-sigma_1 minus
S_1 times its head. This is a uniform 3D by (D+1) binary matrix.
The union bound over nonzero combinations gives rank failure at
most epsilon=2^(1-2D). Otherwise an odd minor gives joint surjectivity
modulo q and the two projections of a uniform G are independent uniform.
Each projection separately is always onto. As in [Q19](../phase.md):121-133,
expanding the square for centered g gives

    E_G |E_K g(G K)|^2 <= epsilon E|g|^2.

Taking g(W)=E[F_a(G)|G K=W]-E F_a(G) and applying Cauchy-Schwarz
to the inner product with F_a proves E|g|^2<=epsilon. Jensen averages
this bound over P at the same Z. In the global means r=P l averages
uniformly, without treating r and the shifted outer rows as independent.

**Global mean.** Under uniform G the residual b_r q/2-Y_r has signed
representatives -q/4+1,...,q/4 uniformly, conditionally on A' and
the **entire** b. The two half intervals translate to the same set.
Hence the global mean after averaging P is E[alpha] times m_a, where

    m_0=1,   m_1=(2/q)(cot(pi/q)+i).

This follows by summing the geometric series. The real part is >=1/2
for q>=4 by tan(x)<=4x/pi on [0,pi/4]. The imaginary part is at
most 2/q. Returning to (1), the desired real amplitude is therefore
>=tau/2, and the deterministic perturbation from the imaginary part
and Xi is at most 2/q+2 pi/J', since w/q<=1/J'. Do not factor the
residual out at fixed projected data; independence is used only for
the uniform G mean.

In Q20:128-148 take tau0=tau/2 and T=T0 as there. At one row and p,
the conditional-mean error exceeds tau0/512 with probability at most
(512/tau0)^2 epsilon over A,y,Xi before the deterministic perturbation.
That perturbation is itself <=tau0/512 eventually. Conditional on
A,y,u,a,Xi the repetitions are independent. For each real coordinate
the deviation threshold tau0/256 gives Hoeffding exponent
T tau0^2/(2*256^2)>=32 n^2. Thus (20.5) holds:

    eta0 <= L H ((512/tau0)^2 epsilon + 4 exp(-32 n^2)).

This is negligible in N. Use a union bound also across reuses of the same
public pairs. At w=1, Xi=0 and the same proof applies.

Use [Q19](../phase.md):180-214's dyadic reader with amplitude lower
bound tau/2: the conditional mean and the two sampling coordinates
cost at most (1+sqrt(2))tau0/256 in norm, so
the total vector error including the 8/K grid error there is below
(tau/2)/32. The 1/8-turn conclusion suffices. For estimates t_p of
z/2^p in turns, use the signed rounds of 2t_(p+1)-t_p, **not**
the opposite precision order. Their errors before rounding are
<3/8. Weight them by 2^p and add J' t_p0; integer wraps telescope
modulo q and the error is <=J'/8+1/2. No row or trial is rejected.

## Full comparison

Use y=A theta+e from (18.2). Number V0,V1 by their own Bit controls.
Then V_f=rho+eta w Uu and V_(1-f)=rho+eta(w U(u-theta)-sigma).
Consequently V0-V1=h(w U theta+sigma), h=(-1)^f eta. Orientation is
reversed exactly for f=1, irrespective of eta. Given the Bit challenge
A',b*,V0,V1 and list, sample P,S,f,eta independently. Take X from
the last 3D columns, A=P^-1 A'U, sample theta,u,e as in Q18, form y,
draw Xi once and put

    sigma=h(V0-V1)-w U theta,       rho=V_f-eta w Uu.

The A,X change for fixed S,P and the sigma,rho change for fixed
remaining data are bijections. In the latter, the difference and
V_f are independent uniform; w need not be invertible. This yields
the correct joint masks even with their public copies. No supplied
Bit tape is used.

Let x=A'(w U theta+sigma). The challenge uses b*=B_q(h x);
the actual b=B_q(x+P(w e+Xi)). Each signed displacement has absolute
value <=w J/2: the upper endpoint of e is J/2-1 and Xi<=w-1.
Before revealing sigma, conditional on the other input data and an
A' row with an odd entry, x_r is uniform. At a fixed integer shift
j the symmetric difference for B_q(x_r+j) versus B_q(x_r) has
2|j| residues here. Reflection changes only the two quarter endpoints.
A uniform row lacks an odd entry with probability 2^(-4D). Thus
(20.6) is conservative; the probability of **any** mismatch is at most

    b_err <= L (2^(-4D) + J/J' + 2/q).

For Q20:167-176 one can fix e,P,Xi and h as well as A' before
averaging the uniform unperturbed residue, since sigma remains fresh.
This is averaged before exposing the keys, not a bound conditional
on the challenge b* or the realized public masks. Rebuild the actual
Y,b and use them in the reader and every other invocation sharing
this trial. Retain the same Xi throughout the precision. Generate
all other trials, calls and Q18 contexts from the same A,y, with
their prescribed fresh coins. Insert only the selected challenge
list. Off mismatch both endpoint embeddings agree with the desired
experiments. Use total postprocessing on mismatch and charge it once
per endpoint, with no conditioning. With the full comparison gap beta
at enlarged nonuniform sizes, the telescope gives

    beta0 <= H T (beta + 2 b_err).

This changes one complete program at a time, not one row at a time.

## Price

Shifted A' and b are public row tables prepared once per indexed
Q18 pair, precision and trial. If b is computed instead, use the
two specialized lists and a single final select as in binary Plain
lines 194-207. Never substitute a full dot product into each Bit
instruction. The A'_r rho dither is parallel to Bit, with depth
64 log2(4D+2)+O(log n) and flattened price poly(n)L^(1/4).
Shared tables use poly(n)(LD+D^2) entries per bucket axis. Q7's
whole-product normalization and the parallel grid, maximum and
signed sums leave price poly(n)(L^(1-gamma)+L^(1/4)) at Q17
arities. Use Q19's smaller fixed savings and Q17's finite branches
and final verification. This is a conditional scalar implication only.
