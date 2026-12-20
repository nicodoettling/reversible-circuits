# Q19 phase reader: independent internal review, 2026-12-20

**Keep, conditional.** Reviewed the supplied specification and
[Q19](../phase.md), SHA-256
`106d2f7fc4e46431bbfcc822827fb2b009bb59742bed395116bab70d15af4263`.
The reduction gives the
[Q18](../plain-linear.md):17-52 Plain interface, extended to common
trial tables as in Q18:77-85. The average sine bound suffices. The
first open step is a short Bit construction with that bound and the
stated full comparison, not a new premise. No external theorem on
primitives is used. Below, Bit sees only its specified transformed
instance and fresh coins. In particular R and the other preprocessing
can be given to the comparison observer but are not extra Bit inputs.

## Phase and conditional probability

Write q=2^p1, p1=2n^4+1, p0=n^4+8n^2, Q_p=2^p, J'=Q_p0,
J=2^(n^4+7n^2), H=p1-p0+1. Use a known common dyadic lower bound
0<tau<=1 inverse polynomial in n. Work eventually with p0<=p<=p1.
Fix one p, write Q=Q_p, and reduce A,y,u modulo Q. Fix original
row l and bit a. Use fresh independent s,f,P,X,S,rho per trial,
with t=(-1)^f s. For r=P l, true original residue z and transformed
residue z', the proposed equations give

    A' C0=P A,   (a xor f)t=s(a-f),
    z'=s z+d,    d=(A'R)_r-f s y_l.

Let b=(-1)^Bit for the fixed whole-product test. Write e(x)=exp(2 pi i x).
The observed value is exactly

    i s b e(-s d/Q) = e(z/Q) b [sin(2 pi z'/Q)+i s cos(2 pi z'/Q)].

Conditional on the outer inputs and the trial preprocessing, the fresh
mask R makes u' uniform. Average over R and the Bit coins; do not
condition accuracy on R or use a predictor that also sees the original
instance. For fixed s,f,P this gives a bounded complex function F(Y)
of Y=[A' | y'] after removing e(z/Q). Its uniform-Y mean, averaged
over s,f,P, is the real c_p>=tau: the cosine cancels by s, independently
of a'=a xor f and r, which are uniform. This argument works separately
for either fixed a and each l.

**Projection check.** Let Z=[A | y]. Under honest inputs Y is uniform
independently of S,rho for fixed s,f,P, by inverting the change
(Z,X) to Y. Explicitly,

    P Z = Y K,       K = [ C0  -t rho ]
                         [  0     t   ].

For independent K,K' the concatenation [K | K'] has full column
rank mod two except with probability epsilon <= 2^(1-2D).
Indeed, pivot on the first D rows and last row of K. Mod two, the
other columns reduce in the remaining 3D rows to

    [ S'-S | (rho'-rho)_tail - S (rho'-rho)_head ].

The last column is uniform even given both S matrices and the head
difference. Thus the residual matrix is uniform of size 3D by D+1;
union bound over nonzero binary column combinations. An odd maximal
minor gives surjectivity modulo Q. On good pairs the two projections
of the same uniform Y are therefore independent uniform. Each single
projection is uniform for every K.

Here is the direction of conditioning needed for the proof. For any
centered complex g on outer tables, expanding the square gives

    E_Y |E_K g(P^-1 Y K)|^2 <= epsilon E_Z |g(Z)|^2,

since good cross terms vanish and bad ones cost at most the second
moment by Cauchy-Schwarz. Put g(Z)=E[F(Y)|Z]-E F. Then
E|g|^2=E_Y F(Y) conjugate(E_K g(P^-1 Y K)), so E|g|^2<=epsilon
by the same inequality and |F|<=1. Jensen over s,f,P gives this
bound for the deviation of the rotated conditional mean from c_p.
It is a mean-square statement over honest outer tables, not a
pointwise assertion for every A,y. Uniform u is unnecessary here.

Set b0=tau/4096 and use T=ceil(4 n^2/b0^2) trials per p. For fixed
l,p,a the probability of conditional mean error >b0 is <=epsilon/b0^2.
Conditional on the original full A,y,u,a the actual observations at
this address are independent across fresh trials. The two real
components are in [-1,1]; Hoeffding at b0/sqrt(2) gives sample
error >b0 with probability <=4 exp(-T b0^2/4). Consequently

    eta0 <= L H (epsilon/b0^2 + 4 exp(-n^2))

is negligible in N. Reusing the setup across keys and collecting
different p from the same full inputs needs only union bounds.
No independence across rows, precisions or Plain calls is claimed.

## Finite reader and wrap

**Draft constants.** Q19:166-214 works as written: T0 gives exponent
32 n^2 per coordinate and 1/8 turn suffices. The same constants even
give the proposed 1/32 turn if one retains the tighter errors instead
of first relaxing the vector error to tau/32. The empirical vector
error is <=(1+sqrt(2)) tau/256 + 8/K, and table approximation adds
<=2/K to each score. Twice the total is <0.019 tau, whereas the
nearest-versus-far score gap is at least
tau (cos(pi/K)-cos(pi/16)) > 0.0191 tau. For the latter use
cos(x)>=1-x^2/2 on the first term and cos(x)<=1-x^2/2+x^4/24
on the second, with 3.14<pi<3.15. The pi/3.5 aside at line 196
can be dropped. Lines 53-59 also check out: the absolute sine mean
is at least (1-2^(-4D))(2/pi-o(1)), and the error charge is <=1/2.

**Alternative with more slack** (T and b0 above).
Use a dyadic lookup of at least 2^16/tau equally spaced phases for
the dither, indexed by the high bits of -s d mod Q. Approximate
each tabulated unit vector within tau/16384 in Euclidean norm.
Truncation adds at most 2 pi tau/2^16, so each observed vector
changes by <b0. These polynomial tables can be generated with
O(log n) fractional bits plus guard bits, for example by rational
alternating arctangent sums for pi/4 and Taylor sums on [0,2 pi].
Use exact integer sums of the scaled dyadics, with no division by T
needed for comparisons.

Maximize the dot product against 128 equally spaced unit directions
approximated to the same precision, breaking ties by index. Off the
two error events the average is within 3b0 of c_p e(z/Q); each
normalized score is within 4b0 of its ideal score. The nearest grid
point has angle <=pi/128, and any point at circular distance >=1/32
turn has angle >=pi/16. The ideal gap is at least
tau (cos(pi/128)-cos(pi/16)) > tau/256 > 8b0. Thus the winning
dyadic phase h_p has circular error <1/32 turn.

For the same full residue z put x_p=(z mod Q_p)/Q_p and write
h_p=x_p+k_p+e_p with integer k_p and |e_p|<1/32. Then

    round(2 h_(p+1)-h_p)
       = (2 x_(p+1)-x_p) + 2 k_(p+1)-k_p,

since the first parenthesis is a bit and the residual is <3/32.
**Do not clip the rounded integer to a bit.** Sum Q_p times these
signed integers for p0<=p<p1, plus Q_p0 h_p0. This equals
z+q k_p1+Q_p0 e_p0, hence gives circular error <J'/32 modulo q.
The initial grid denominator divides Q_p0. Fix total tie rules even
on bad tapes. No error factor H is needed in the numerical tolerance.

## Full comparison and price

In (18.2) write the original zero-side key as u, the one-side key
as u-theta, and y=A theta+e. For the selected trial put
theta'=t C0 theta+rho modulo Q. Then y'=A' theta'+t P e.
The transformed key at a=1 minus that at a=0 is
-s C0 theta-(1-2f)rho = -(-1)^f theta'. Thus f=1 reverses the
Bit comparison even when s=-1.

Given the Bit challenge A',y',theta',e* and zero-side key u'0,
choose s,f,P and S independently. Take X from the last 3D columns,
set A mod Q=P^-1 A' C0 and sample independent uniform high lifts
to q. Sample theta,u uniformly at q. Put

    rho=theta'-t C0 theta,       e=t P^-1 e*,      y=A theta+e,
    R=u'0-s C0 (u-f theta)  mod Q.

The inverse matrix change gives the correct joint law, including X,S.
Uniform theta' and u'0 make rho and R independently uniform conditional
on the earlier choices. The zero-side transformed bit has a'=0,
so no rho term belongs in this R formula. Reflect the **signed** box:
for t=-1 the two half-open intervals differ by one endpoint, costing
<=L/J per endpoint law. Totalize out-of-range encodings, without
resampling. Use the reversed challenge for f=1. These assignments
reproduce y' and both key possibilities exactly modulo Q.

For Q19:65-67 use fixed public pair *indices* (bucket, axis, Q18
counter bit), independent preparations across indices even for equal
values. Telescope one complete program at a time, rebuilding all other
precisions from the same lifted A,y. Reuse the selected preprocessing
in *every* call sharing that public instance; draw fresh R and Bit
coins per other invocation. The original witness and keys are available
for Q18:159-185's outer simulation; no challenged Bit tape is needed.
The dither and score computation use public fields, revealed R and the
program, not a, so postprocessing is common. For uniform Bit gap beta
at the enlarged budgets, beta0 <= H T (beta + 2 L/J) suffices.
There is no row factor on beta. Do not select or verify trials in
this comparison.

Use [Q7](../weak-prediction.md):287-316's constant-copy test on each
whole product, rightmost first. The dither dot product on 4D terms
is parallel to Bit, not substituted into its instructions. Its
carry-save expansion costs poly(n)(4D+2)^128 <= poly(n)L^(1/4).
The phase tables, score sums, parallel comparisons, rounding and
signed modular summation have O(log n) bounded-fan-in depth above
these leaves. Use fixed schedules per precision. Charge the public
shifted row inputs A',y' by bucket and axis row, not per private
key; the new setup costs poly(n)(I/B)(LD+D^2) entries. R uses
the key lookup arity, with 4D coordinates absorbed in the dot price.
Thus the effective Plain price is poly(n)(L^(1-gamma)+L^(1/4));
the two successive reductions of the exponent at Q19:282-284 and
Q18:213 fit. All generation and
tests of the stated comparisons fit poly(N). Preserve Q17's finite
prefix and final verification and fallback. No general Bit issuer
is established by this implication.
