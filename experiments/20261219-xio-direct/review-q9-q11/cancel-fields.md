# Exact cancellation of the pivot field

20 December 2026. [Checkpoint](cancel-fields-checkpoint.md),
[plaintext interface, (1)-(6)](two-column-shift.md),
[Q89](../two-column-shift.md), [December B](../plan.md).
**Keep: conditional constructive comparison.** The smudge that
absorbs the entire discrepancy in (5) can be uniform over the
whole field and cancel *identically* on every honest tape. There
is no translation loss in (5), even for an arbitrary discrepancy.
The remaining matrix noise can have polynomially bounded integer
entries. This gives

    [Delta f(i,j) + w_ij],        |w_ij| <= E + L poly(n),         (C1)

where L=2^(2 n^2) is the original short-tag width and E is the
initial discrepancy. It does **not** make w_ij zero. In particular
this is not a Boolean reader. A second feature is that no bound
on E occurs in the comparison itself.

## 1. Scope and publication

Use N=2^n, Q89's h,I,J and the complete unencoded transcript P0
of the preceding note. It supplies public T_i(j) and common
r-columns A_j with

    T_i(j)=X_i A_j + Delta f(i,j) + e_i(j),   |lift e_i(j)|<=E.

Here X_i is an r-row available to the issuer. Use precisely that
note's raw single-row comparison b_raw, including regeneration of
the other rows. In particular Q89 Section 2 itself works with
independent sources and X_i=alpha_i, E<=2^(n^2+o(n)). One may
use the previous note's Section 4 alternative for E=poly(n) **if**
also using its dyadic raw input. The group part below still uses
the prime-modulus matrix term. All tests are nonuniform poly(N)
including both descriptions, entire records, parameters and
simulation. The target is comparison of records on equal tables.

Use just the three ordinary quantitative inputs of Q89 at their
stated enlarged sizes: G-SEI gap sigma at width L, DDH gap eta,
and dimension d=n^C ordinary matrix gap eps_d at prime modulus p,
ell=ceil(log2 p), m=(d+1)ell+4n^2 samples, integer error mass
proportional to exp(-pi z^2/d^2). As there, log2 p>=16 n^2,
ell=poly(n), C sufficiently large, and the matrix term is uniform
for primes in the group support. Include dimension d-1 separately
for the raw proof. No augmented matrix comparison is assumed.
Use [x]=g^x entrywise. Unless lifted, arithmetic is in F_p.

Let b=ell+4n^2, k=b+ell, l=k+d. Choose independent

* M of shape k by I with iid integers from [0,L);
* W uniform k by d and V uniform d by J;
* U of shape k by J from Section 3, independent of all these;
* S uniform l by r.

Write A for the matrix of A_j. Form the tags and noise together:

    Z = ( M      ),          F = ( U - W V ).
        ( W^T M  )              (    V    )

For z_i the i-th column of Z publish only

    P0,   [Z],   [R_i]=[X_i-z_i^T S] for each i,   C=S A+F.      (C2)

C is plaintext. The bottom d tags may have full-size exponents.
Using powers with known exponents, the address output is

    [T_i(j) - R_i A_j - z_i^T C_j]
       = [Delta f(i,j) + e_i(j) - M[:,i]^T U[:,j]].              (C3)

Indeed Z^T F=M^T(U-W V)+M^T W V=M^T U. The two large terms
cancel before taking lifts. This is not cancellation of a
dummy field: the same V is used to absorb the discrepancy
when the selected row changes.

## 2. Exactly invariant change after programming

For row a program Z by adding 1 in position (k+1,a), **keeping
F**. Write b_z for the cost of the joint change of ([Z],F)
proved below. The entire (C2) is a forward map of these inputs:
generate the numerical raw data, X and S independently, form
the residuals by powers of the supplied tags and add F to S A.
No tag exponent is needed in plaintext at that step.

In the programmed law restart with the actual numerical private
coins. For e1 the first d-coordinate vector put

    u=(-W e1 ; e1).          Then Z^T u is the a-th unit column.

Write S=S0+u X_a with S0 independent uniform. All R_i are now
computable without X_a: at a use -z_a^T S0 and elsewhere use
X_i-z_i^T S0. Set D_a(j)=T_a(j)-Delta f(a,j). We may issue

    C' = S0 A + u D_a + F                                      (C4)

instead of S0 A + u X_a A + F, at **zero** ideal cost. In
fact replacing V by V+e1 (D_a-X_a A) translates F by exactly
u (D_a-X_a A). V is independently uniform even given the
programmed tags, W,U,S0 and all raw data. It has no other
public use in this step. This argument does not retain F as
an additional field in (C2); F is retained in the tag change
only. In (C4) recompute D_a on every supplied raw transcript
with the common truth row. Use b_raw and reverse. The bound is

    I (2 b_z + b_raw) + tau_draw.                              (C5)

In particular there is no J ||u||_1 E/H term or restriction
that u be short. There is no assumption of independence given
the public columns. The cost for fresh records telescopes.

## 3. Short remaining noise and the price

Set H=4 d k (ell+3), D=H n^2. Let G be k by m, with iid
integer Gaussian entries of width H truncated to [-D,D].
Let B0 be an independent fair bit matrix of the same size.
Independently draw Q of shape m by J with iid entries from
{0,1,2,3}. Use

    U0=B0+G,             U=U0 Q.

Keep all these figures private, in particular Q. The honest
integer entries of U have magnitude <=3m(D+1). Thus (C1) holds
with explicit bound E+3 k L m(D+1), below p/2 for Q89's E.
For large n this is 2^(2 n^2+O(log n)) under either stated
raw instantiation. The short tag factor is still present.

Above P0 one needs I(r+l) group elements and l J field entries.
Here r=poly(n) in both instantiations and l=poly(n). The
record costs (I+J)2^o(n) bits; it does not print U,Q or
the I J values. Address group work uses O(r+l) powers and
products after plaintext evaluation. This is not an estimate
of a five-state Boolean program from arbitrary group circuits.
Generation takes bounded poly(N) bit work. Field sampling and
finite Gaussian sampling are detailed in Section 7.

## 4. The retained-field comparison

Fix a and an offset c=0 or 1. First replace [M] by independent
full-field encodings at k I sigma. Change these to [x y^T] for
independent uniform k- and I-columns x,y at k I eta. This is
the ordinary cell telescope: a single supplied triple suffices
on its cell and the two incident sets of unreplaced products
with known other factors. In both changes W is known and the
lower array is always the W^T combination of the *actual*
upper array plus the fixed offset. Generate the complete F.

At rank one only alpha=x^T W occurs in the tags besides x,y:
the bottom is alpha^T y^T plus the offset. The essential
comparison replaces (U-W V,V) by (D0 Q,V0 Q) with D0,V0
independent uniform matrices at width m, independent of
x,alpha,Q. It retains x,alpha. This needs a proof: alpha
is related to the same W and publishing it does not follow
from a plain matrix comparison. It is not necessary to assert
independence of the expanded fields at width J.

### 4a. Use only m primitive columns

In this hybrid replace V by V0 Q for independent uniform V0
of shape d by m, **jointly with U0 Q**. At a fixed truncated
U0, the cost is at most

    tau_m = (J/2) sqrt( p^d (6m(D+1)+1)^k / 4^m ).              (C6)

For clarity, a single uniform digit column q has 4^m choices,
and U0 q takes at most L0=(6m(D+1)+1)^k values. Conditional on
a value, q is uniform on the corresponding fiber of size s.
Two different columns have a unit difference coordinate, so
their images under random V0 collide with probability p^(-d).
Subtracting p^(-d) from the conditional mean collision bound
and applying Cauchy-Schwarz gives mean TV <=sqrt(p^d/s)/2.
Average over the retained value using E[1/s]<=L0/4^m.
Telescope the J products given V0,U0 before averaging. Q is
not retained by the test. The bound is negligible since
k log(6m(D+1)+1)=O(ell log n)=o(d ell).

Now it suffices to randomize

    U0 - W V0                                                  (C7)

at m columns, then multiply by the same Q on the right. The
goal of this intermediate step retains V0,x,alpha. There is
no requirement to return V0 Q to uniform once both offsets
reach the same middle law.

### 4b. Generate x together with a small matrix

Instead of a uniform x, use the following forward generation.
For a uniform b-row h, independent binary b by ell matrix R
and g0=(1,2,...,2^(ell-1)), put

    x^T=(h, g0-h R),        L0' = ( I  R ).
                                  ( 0  I )

The distance of the x marginal from uniform is at most
tau_x=ell sqrt(p/2^b)/2, by the binary collision estimate
retaining h. We use this change only after reaching rank
one, with no supplied x. In particular R is generated first,
not inferred from anything. Then x^T L0'=(h,g0).
Let H0 be the ell by b binary expansions of h, so g0 H0=h,
and K the ell by (ell-1) matrix of columns 2 e_j-e_(j+1).
Set

    B = L0' ( I      0 ),              v=L0' e_(b+1).
             ( -H0    K )

Here B is k by k-1, full column rank because K has independent
columns over F_p. We have x^T B=0, x^T v=1 and an integer lift
of B with entries bounded by ell+3. This also covers zero h.
Generate alpha independently uniform of length d and take

    W = v alpha + B Y

with Y uniform (k-1) by d. This gives exactly the uniform W
law at every generated x. No public information about the
generation of B is needed.

### 4c. Ordinary comparisons in the remaining directions

Drop truncation on G at the cost tau_tail in Section 7.
Section 6 proves that G is within m rho of

    G' - B E0,

where E0 is (k-1) by m with the independent primitive width-d
integer errors. G' has independent columns of a specified law
depending only on B,H,d, independent of E0 and the other coins
given B. The columns of (C7) together are then

    B0 + G' - v alpha V0 - B (Y V0 + E0).                       (C8)

Change the parenthesized matrix to uniform at (k-1) eps_d.
At each row the challenge supplies V0 and just its ordinary
output row. No other use of that row of Y or E0 remains.
Generate the other output rows with the same V0 and independent
coins, or use independent uniform rows already changed. All
remaining terms are known to the reduction. In particular
alpha is numerical and was sampled independently of this
challenge. This explains why a projection of the original W
can be kept in the joint comparison.

With the parenthesis uniform the last term is independently
uniform on ker(x^T) per column. Hence (C8) is uniform given
its x^T projection, in the corresponding affine fibers.
That projection is x^T B0 + x^T G' - alpha V0. For uniform x
the mean distance of x^T B0 from uniform is at most

    tau_b=m sqrt(p/2^k)/2

by binary hashing and the conditional product inequality.
Under the generated x the mean increases by at most tau_x:
the *conditional distance* is a bounded function of x alone,
since B0 is fresh even given B,G',V0,alpha,x. This proves
uniform replacement of (C7). In particular there is no need
to assert that its original correlated columns were uniform
given a realized transcript.

## 5. Finish the pivot

Both components of F are now generated from independent
uniform m-column matrices and Q. In particular they no
longer need alpha. Generate x by Section 4b, which makes
alpha uniform independently of x. Use one ordinary DDH
triple for alpha_1, y_a and their product, adding c to the
third exponent at the designated cell. The upper column
at a uses x and [y_a]; the other lower entries in that
column use the known alpha_s. The rest of the first lower
row uses [alpha_1] and the known other y_i. There is no
plaintext use of either supplied exponent. An independent
third component erases the offset jointly. Reverse at the
other offset. A bound for the complete tag change is

    b_z <= 2 ( k I (sigma+eta) + tau_m + 2 tau_x
               + tau_tail + m rho + (k-1) eps_d + tau_b + eta ). (C9)

The distance terms inside parentheses were needed only in
this programming proof. In (C4) the independent full V is
back. Neither the restricted support V0 Q given Q nor any
Gaussian comparison is used to justify that translation.

**Optional smaller comparison count.** Take M=M1 P1 with M1
k by b iid short and P1 b by I independent fair bits. Neither
factor is printed. The initial scalar and cell comparisons
now cost k b (sigma+eta) per offset: compute the tags in
the group with known P1,W. At rank one for M1, y has length
b, and y^T P1 takes the place of the old y^T. Replace just
y^T P1[:,a] by a fresh uniform scalar at cost sqrt(p/2^b)/2
per offset by binary hashing retaining y and all the other
binary columns. The chosen binary column has no remaining
use. At the final triple step sample y and the other binary
columns numerically, using the supplied second base for
that one uniform scalar. Equations (C3)-(C4) still hold
and (C1)'s second summand increases by at most b. This makes
the primitive count **per pivot** polynomial in n, not I;
the outer telescope over I and full test sizes are unchanged.

## 6. Noise splitting used in (C8)

**Elementary distribution identity up to negligible TV.** Write
D(P) for the lattice law with masses proportional to
exp(-pi z^T P^(-1) z) on all integer vectors of the dimension
of a real symmetric positive definite P. In this section B
denotes its small integer lift. Put

    P=H^2 I - d^2 B B^T,        K0=d^(-2) I + B^T P^(-1) B.

Since ||B||_op <= k(ell+3) <= H/(4d), we have
P >= (15/16) H^2 I and K0^(-1) >= (3/4) d^2 I in quadratic
form order. Take independent g' from D(P) and e from D(d^2 I)
in dimensions k and k-1. The probability of g'-B e=z is
proportional to

    exp(-pi ||z||^2/H^2)
        sum_(a in Z^(k-1)) exp(-pi (a+c)^T K0 (a+c)),
    c=K0^(-1) B^T P^(-1) z.

Indeed substitute g'=z+B a and complete the square; the
remaining matrix is P^(-1)-P^(-1) B K0^(-1) B^T P^(-1),
whose product with P+d^2 B B^T is the identity.

The sum as a periodic function of c has constant coefficient
det(K0)^(-1/2), and frequency w has the same factor times
exp(-pi w^T K0^(-1) w). To see this, integrate over one
unit cube and sum the translates, obtaining the integral on
the whole space. The real change of coordinates by K0^(1/2)
reduces it to the product of scalar Gaussian transforms.
For the scalar integral, differentiating in frequency and
integrating by parts gives derivative -2 pi t times the
integral, with value 1 at zero. These coefficients are
absolutely summable and determine the continuous periodization:
for instance convolve with the product of the one-dimensional
kernels |sum_(j=0)^(s-1) exp(2 pi i j t)|^2/s. Each has
integral one and vanishing mass outside any fixed neighborhood
of zero by the geometric-sum bound, so these finite Fourier
averages converge uniformly to the function.

Relative to the constant coefficient the absolute sum of the
remaining coefficients is at most

    a0=exp(-3 pi d^2/4),
    delta=(1+2 a0/(1-a0))^(k-1)-1.

Thus the multiplicative perturbation before normalization is
in [1-delta,1+delta]. After normalization the TV distance to
D(H^2 I) is at most rho=delta/(1-delta) for large n. This
bound is uniform in the generated B. Taking m independent
columns costs at most m rho; reducing modulo p cannot increase
it. This step uses no algorithm on supplied group data.

## 7. Sampling, costs and a simpler variant

In (C9) one may take

    tau_tail = 2 k m exp(-pi n^4)/(1-exp(-2 pi n^2/H)).

This bounds the probability that any untruncated honest entry
would lie outside [-D,D] by the first omitted Gaussian term
and a geometric series. Both this and m rho are negligible
in N. All remaining statistical costs in (C9) are negligible
by their displayed exponents. The other costs are conditional
on the stated terms at the enlarged sizes, uniform over the
input pair, prime support for the matrix terms and the public
dimensions. Use eventual inequalities only; finite unsupported
dimensions give no asymptotic claim.

The honest issuer needs only the independent truncated scalar
law. Enumerate its polynomially many masses and round the
cumulative probabilities to a dyadic grid with error at most
2^(-3n^2) per threshold, maintaining monotonicity. For example
evaluate each exponential to absolute error 2^(-4n^2) before
normalization; the sum is >=1 and the count polynomial. The
arguments have magnitude <=pi n^4. A polynomial Taylor cutoff
larger than a sufficiently large constant times n^4 suffices
by the factorial remainder, with polynomial-bit rational
arithmetic and pi to the needed precision (e.g. the geometric
arctangent series at 1/5 and 1/239 in Machin's identity).
Use a bounded grid draw for each entry. Reduce ell+2n^2 fair
bits per field draw. Charge in tau_draw the number of draws
and thresholds over all relevant endpoint couplings times
2^(-2n^2), also including raw sampling charges. No rejection
loop is required and the lift bound holds even on rounding
tails because of the finite support.

The auxiliary G' of (C8) is **not** an honest sampling duty.
For nonuniform tests, conditional on the fixed public metadata
one may fix all independent simulation coins jointly in a
single matrix comparison, including the generated B, the
residues of G' and the independent other primitive errors.
They have a joint law independent of the supplied matrix and
challenge row. The uniform nonuniform-size bound applies to
each resulting circuit, then average the bound. This does
not fix group parameters inside an averaged group comparison:
there the context is generated given the supplied metadata
with the ordinary bounded procedures. All dimensions,
presampled residues and polynomially many bit operations fit
the enlarged poly(N) sizes. No numerical auxiliary data are
given by the ordinary challenges beyond their usual interface.

**Simpler, larger-lift alternative.** To remove Sections 4a
and 6, take U=B0+G directly at k by J, with B0 fresh bits
and G iid centered boxes of width H1=2^(n ceil(log2(n+2))).
Keep V independent uniform and the same exact (C3)-(C4).
In Section 4c inject -B E0 into G by translation, now with
independent centered boxes of width H2=2^floor(log2(H1)/2)
in E0. This costs <=k J (k-1)(ell+3) H2/H1. Use the Q89
Section 2 ordinary binary sample expansion with width H2 in
place of its box width, M=J samples, and the same m original
columns. Its total per comparison is at most

    eps_d + J 2^(-2n^2) + Pr[max primitive |e|>d n^2]
          + J m d n^2/H2.

After k-1 such comparisons the projection argument uses J
instead of m in tau_b. These are all negligible at the same
conditional rates. This gives E+k L (H1+1) as an honest bound
with no Fourier calculation. It shows separately that the
full-field cancellation is not dependent on the sharper
Gaussian width argument.

If metadata have varying lengths, pad printed slots to public
maxima. In (C9) use the maximum counts for group comparisons;
an unused cell in a padded telescope gives the same output
on the two branches. Statistical terms can use their uniform
upper bounds. A single address or row, a zero tag and zero
discrepancy require no exceptional divisions or rejection.

**Verdict.** The dependence of F on W gives the cancellation,
and the
ordinary matrix replacements in (C8) account for that
dependence while retaining the one projection needed by the
tag proof. The full-field smudge disappears from the honest
output exactly. What remains is the initial discrepancy and
the product of short tags with polynomial-size integer noise.
Neither is an exact Boolean instruction, and the proof gives
no map from arbitrary encodings to one. No general B handoff
or security conclusion beyond the stated comparison follows.
