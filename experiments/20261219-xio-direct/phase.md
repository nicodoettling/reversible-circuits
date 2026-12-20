# Q19. A weak one-bit correlation is enough for the linear stage

20 December 2026. **Author reduction; missing short bit publisher.**
This is a sufficient route for the point-free step in
[Q18](plain-linear.md), not a security premise. It replaces simultaneous
correctness of many arithmetic outputs by one *average* signed
correlation for each of polynomially many precisions. It retains
a negligible gap for the entire published program, not just for
its answer at a random row. Neither the issuer nor its comparison
is established here. Only known input/output arithmetic and positive
comparisons are used.

## 1. Target and variables

Use the [December B](plan.md) scalar contract. Keep Q17 and Q18
parameters B=L^2, D=2^floor(m/1024), C=2^(n^4), q=2C^2,
J=C 2^(7n^2) and J'=C 2^(8n^2). Use D'=4D. For each precision

    p0=n^4+8n^2 <= p <= p1=2n^4+1,          Q=2^p,

work over Z/QZ. Take sufficiently large n so p0<=p1. Write
chi_Q(x)=exp(2 pi i x/Q) on residues. There is no complex arithmetic
primitive in the output gates.

Seek a Bit algorithm on A' of shape L by D', column y' of length L,
private D'-column u' and bit a'. It prints a list of fixed schedule
and length <=L^(1-gamma), gamma>0 fixed. Allow shared public row
inputs at the selected address r as in Q18. Interpret bit 1 by the
fixed five-state product test of Q7; any other product gives bit 0.
Every tape has bounded legal syntax. The algorithm is uniform and
bounded polynomial time in N. Use e' for an independent J-box column
(the *same* width at all precisions). Require the following two facts.

* **One-bit utility.** For independent uniform A',y',u',a',r and
  independent issuer coins, with b' the tested bit at r, require

      E[ (-1)^b' sin(2 pi (A'u'+a'y')_r / Q) ] >= tau.             (19.1)

  Take a known rational tau=1/poly(n), 0<tau<=1. No pointwise
  promise on any of these inputs is made. Here r is an address
  sampled for the mathematical average, not sent to issuance.
* **Full comparison.** Draw independent uniform A',theta',u_*,
  draw e', and set y'=A'theta'+e'. Compare the two printed lists

      Bit(A',y',u_*,0),       Bit(A',y',u_*-theta',1)               (19.2)

  retaining A',y',theta',e',u_*. The required gap beta_bit is
  negligible in N uniformly in p,h and at all the enlarged
  nonuniform sizes. This is the same proof target as Q18 with
  modified dimensions and a one-bit reader. It is not inferred
  from accuracy or postulated as a hardness assumption.

For example, predicting whether the phase lies in its second
half-circle with average error <=1/4 suffices for (19.1) with
some constant tau. With a uniform phase the mean absolute sine tends
to 2/pi. A random row of A' contains an odd entry except with
probability 2^(-D'), and on such a row uniform u' gives a uniform
phase. An erroneous bit costs at most two in the expectation.
The converse is not needed.

## 2. A randomized change of coordinates

Build Plain of Q18 for public A,y and private u,a. For each p work
with their reductions modulo Q, writing the same names. The
following table data are prepared *once per Q18 public pair* and
shared across all invocations at that pair. Use independent copies
for each p and each repetition. Choose

    s a uniform sign,       f a fair bit,          k=(-1)^f s,
    P a uniform XOR shift of the log2 L address bits,
    X uniform L by 3D,      S uniform 3D by D,    rho uniform D'-column,
    U=[I_D; S],     A'=[P A-X S | X],     y'=k P y + A' rho.         (19.3)

The notation P l means the image of the address l, so that
(P y)_(P l)=y_l. All these tables can be public. For one invocation
draw a fresh independent uniform D'-column R per precision and
repetition, also allowed to be public. Use fresh Bit coins with

    a'=a XOR f,        u'=s U u+R-a' rho.

For original address l read the program at r=P l. With
z=(Au+a y)_l the true new entry is

    (A'u'+a'y')_r = s z + d,         d=(A'R)_r - f s y_l.            (19.4)

This uses a'(-1)^f=a-f as integers and A'U=P A. In particular
the offset d can be computed without u or a. The ideal random
complex reading of this trial is

    Z = i s (-1)^b' chi_Q(-s d).                                    (19.5)

The output bit need not be a correct half-circle test. The additional
public masks are inputs to the reader and comparison, not to Bit.
Allocate preparations by fixed pair index (bucket, axis, counter
bit) even for two public pairs with identical values.

## 3. Averaging at fixed public data

We prove a probability statement about the **honest** inputs to
Plain. This argument uses a projection trick from the
[accepted-shift note](review-q9-q11/slot-boost.md) with one extra
column. No comparison experiment is conditioned on a success event.

For fixed P,f,s, when A,y are independent uniform, G=[A' | y']
is uniform and independent of S,rho. Indeed fix S,rho and invert
(19.3) to recover X and P[A | y] exactly. Equivalently

    P[A | y] = G T,       T = [ U  -k rho ]
                               [ 0     k   ].

If T_1,T_2 are two independent copies using the same P,f,s, then
the concatenated matrix has full column rank modulo two except
with probability <=2^(1-2D). To see this subtract the first
block from the second. The first block has an identity on the
top D coordinates of its first D columns, and odd bottom entry
on its last column. A nonzero binary combination of the D+1
difference columns has a uniform middle 3D-vector independent of
its top D-vector, bottom zero. Given T_1 these statements still
hold by independence of S_2 and rho_2. Its chance of lying in the
first span is 2^(-3D). Union bound over combinations. A full
minor modulo two is a unit modulo Q. Thus off this exceptional
choice the two projections of a uniform G are independent uniform.

For any bounded complex observable F(G) with |F|<=1 write
m(W)=E[F(G)|GT=W] and mu=E F(G), where the joint law includes
the independent T. With T still random, this is precisely the
mean over the fresh table generation given W=P[A | y]. Then

    E_W |m(W)-mu|^2 <= 2^(1-2D).                                   (19.6)

Indeed for any centered b(W), the squared norm of E_T b(GT)
averaged over G is at most 2^(1-2D) E|b|^2. Expand the square with
two independent T, use independence off the exceptional choice,
and Cauchy-Schwarz on the exception (each individual T is still
onto for a row of G). Take b=m-mu. The inner product of F with
E_T b(GT) equals E|b|^2, proving (19.6), including the zero case.

Apply this to the conditional average, over uniform u' and Bit coins,
of

    F: (-1)^b' chi_Q(-(A'u'+a'y')_r)

at fixed r,a'. Average over P, leaving s,f fixed. By the squared
norm inequality for averages the same variance bound holds around
the global mean kappa_(a') averaged over uniform r. This uses
that for each fixed l, P l is uniform and P[A | y] has the uniform
law for each P. No independence of rows of an issued program or
of the different shifted addresses is used.

For fixed A,y,u,a,l the fresh R makes u' uniform at each fixed
choice of shared data. By (19.4)-(19.5), after division by
chi_Q(z), the mean when s=1 is i times the conditional F mean,
and for s=-1 it is -i times its conjugate, with the corresponding
choice of shared data. At the global means their average is
-Im kappa_(a'). Averaging also over f gives

    c_p = -Im ((kappa_0+kappa_1)/2) >= tau

by (19.1), even at a fixed original bit a. It follows by (19.6)
and Markov that the conditional mean of Z, over a new trial given
the original inputs, differs from c_p chi_Q(z) by at most
tau/256, except for probability <=(256/tau)^2 2^(1-2D) over
the original uniform A,y. This bound is per l,p,a; it is uniform
in u since R removed its dependence after rotation. All reduced
marginals are uniform. No independence across precisions is needed.

## 4. Phase estimates and integer reading

Use T0=ceil(2^22 n^2/tau^2) independent trials per p. For fixed
l,p and one key, conditional on the original inputs, the trials
use independent preprocessing, masks and issuance. For a real
coordinate of Z in [-1,1] the probability of deviation >tau/256
of the empirical mean is at most 2 exp(-T0 tau^2/(2*256^2)), by
the bounded-variable exponential moment bound. Apply it also to
the imaginary coordinate. With g=p1-p0+1, failure on any address
or precision of the one invocation is thus bounded by

    eta0 <= L g [ (256/tau)^2 2^(1-2D) + 4 exp(-32 n^2) ].         (19.7)

This is negligible in N, since log L=O(n) and D=N^Omega(1).
Reusing preprocessing for other keys only requires a union bound.

Here is an explicit finite decoding convention. Use a power of
two K>=2^18/tau, the smallest such, and a table of K unit vectors
at multiples of 1/K turns to Euclidean error <=1/K per vector,
using dyadic coordinates. Such public constants can be generated
in polynomial time in n, for example by the arctangent series for
pi/4 with O(K) terms and fixed extra precision, followed by the
sine and cosine Taylor sums on [0,2 pi] with O(log K) terms and
sufficient guard precision. Alternatively use exact rational sums
with polynomial bit lengths and round at the end. Truncating
d/Q to this grid and using the table perturbs a trial by <8/K.
Outside (19.7) the resulting empirical vector differs from the true
c_p chi_Q(z) by <tau/32. Choose the grid entry of maximum dot
product with it, first on ties. Its distance in turns from z/Q is
<1/8: an exact nearest direction has dot with the true vector
>=c_p cos(pi/K), versus <=c_p cos(pi/4) for any direction at
distance >=1/8. The perturbation of either dot is <=tau/32+2/K.
The strict 1/8 bound suffices for rounding the next step.

Let t_p in [0,1) be that dyadic phase. For the true integer z
modulo q there are integers b_p with

    t_p = z/2^p + b_p + eps_p,      |eps_p|<1/8.

For p0<=p<p1, round 2 t_(p+1)-t_p to its nearest integer a_p.
It is exactly 2 b_(p+1)-b_p since the discrepancy is <3/8.
Keep this signed integer, not a carry clipped to zero or one.
There is no recursive phase computation in the reader. Form

    2^p0 t_p0 + sum_{p=p0}^{p1-1} 2^p a_p           modulo q.

The b terms telescope to 2^p1 b_p1. Round the result to an integer;
its circular error is at most 2^p0/8+1/2 <= J'. This also works
across the boundary of the circle. Ties or failure on a bad trial
use fixed total rules, not flags. Compile every result bit as
identity or the fixed 5-cycle on all five states.

## 5. Full comparison at the shared schedule

Use the Q18 comparison y=A theta+e modulo q, with full context.
Telescope each of the g T0 issued Bit programs for the changed
Plain key. At a selected p and repetition choose P,s,f as usual.
The orientation is forward for f=0, reversed for f=1. The required
Bit relation is

    theta'=k U theta+rho,         e'=k P e                  mod Q.

Indeed at f=0 the change in u' is -theta', and at f=1 it is
+theta'. For a supplied (19.2) draw S independently, take X from
the last 3D columns of A', and set the low residues of A from
P A=A'U. Draw its high lifts uniformly. Independently sample
theta and the original mode-zero key u modulo q. Put

    rho=theta'-k U theta mod Q,    e=k P^(-1) e',    y=A theta+e mod q,

using the signed lift of e'. The only discrepancy in these data
is reflection of a half-open J-box when k=-1, at cost <=L/J
per endpoint. Encode outside-range lifts with a total convention
or a common dummy. The real law of A',S,theta' follows by the
bijection of the A,X variables given S and the fresh rho.
Reconstruct y' by (19.3); it agrees with the supplied one.

Set R=u_*-s U u if f=0. If f=1 the original mode one has a'=0,
so take R=u_*-s U(u-theta), with reductions modulo Q in both
cases. This is conditionally uniform by the fresh supplied u_*,
and the two keys are precisely those in (19.2) in the stated
order. All other trials use ordinary shared preprocessing with
the same lifted A,y. Recompute other keys and every dependent
list under the same tables, including masks, empirical readers and
the surrounding Q18 and Q17 data. The comparisons know both keys
and their witnesses, not the challenged Bit coins. Do not retain
a higher lift of the Bit challenge inconsistent with the generated
A,y. This proves

    beta0 <= g T0 (beta_bit + 2 L/J).                                (19.8)

Independent public transformation signs and orientations can be
averaged before applying the uniform bound. This is a joint proof
on the entire release, not pointwise agreement of estimated phases.
All computational losses are polynomial in N. No exponentiation of
a computational advantage is used.

## 6. Printed price

Use Q10 Section 6 and Q17's two axes. The K and T0 factors are
polynomial in n. Each Bit call uses the shifted l bits and public
row bits of (A',y') prepared once per public pair and trial.
The additional tables cost poly(n) L (D'+1) residues per bucket
axis including all y choices; S has 3D^2 entries and D<=L.
Per-key R is a key-side lookup of length D'. Do not prepare a
separate full table of offsets d per key. A dot product of D'
terms modulo Q above row and key lookups has fan-in-two depth
<=64 log2(D'+2)+O(log n) by Q10, for flattened price
poly(n)L^(1/4). It runs **in parallel** with the Bit reading.
The sign, bit and dyadic grid selection, polynomially many sums,
maximum and all phase-rounding operations use O(log n) additional
depth (pairwise comparisons in parallel and first-index selection,
carry-save sums, parallel products and final carries). There is no
sequential chain over p. Fixed group tests and the whole-product
compiler give combined price per logical Plain call

    poly(n)( L^(1-gamma) + L^(1/4) )

at the shared lookup arities of Q17. Use for example
gamma_1=min(gamma,3/4)/2 in Q18, then its stated gamma_eff in
Q17. All labels, verification, normalization, other calls and
comparison tests fit the same polynomial-in-N convention.

**Open.** Construct Bit and prove (19.1)-(19.2) with the required
saving, or solve an earlier interface directly. The derivation
does not supply a bit algorithm. Accuracy on a few favored rows,
or agreement only of the final approximate linear outputs,
does not substitute for the two specified bounds.
