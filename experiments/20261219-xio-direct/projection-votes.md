# Q87. Learning the weights of a published space

20 December 2026. **Partial construction; conditional full transfer.**
For [December B](plan.md), using [Q84](protected-rows.md) and
[Q85](weighted-parity.md), extending the [private class
alignment](binary-route/protected-rows.md) Sections 3-6.
We implement a joint private calibration for up to
M^(2/5-epsilon) **real directions** for every fixed epsilon>0,
including arbitrary overlapping directions. The publisher of
the directions, not their fitted weights, remains to be constructed
for unrestricted inputs. This is a sufficient security proof
obligation, not a new assumption. No unknown input is required
for the calibration: it uses the issuer's actual input and a
specified transform of its own public coins.

The useful effect is that a set of changed positions contributes
its squared density, plus a variance term, to the cost for this
operation. Requiring agreement at every calibration sample would
instead charge a first power. For example, the number of classes
can be M^(1/3) here, rather than o(M^(1/5)) as in the direct
anchor argument at the same parameters.

## 1. Sufficient raw release

Use the Q83 matrices and dimensions, c a fixed dyadic in
(0,1/2), r=M^(-1/5+o(1)), and the two experiments there.
Write A',z' for the matrix and input of one raw release.
Let Y be the known sign table Y_j=(-1)^(A' z')_j.
A bounded raw release, including a common public bank, specifies
an orthonormal system h_1,...,h_R of real M-vectors in the
normalized inner product

    <s,t> = M^(-1) sum_j s_j t_j,       R <= M^(2/5-epsilon).

Empty systems are allowed. Use any deterministic ordered basis
rule from the record, not from its private coins. The analysis
can use the exact orthonormal system if deterministic public
approximations within 2^(-2n^2) at each entry are computable
in poly(N) work. For a varying width, pad missing coefficients
with zeros and inactive directions with zero vectors. All
summations below refer to active directions. Require:

* In the iid utility experiment of Q83, including fresh private
  coins, the mean projection energy satisfies

      E sum_i <Y,h_i>^2 >= v0 > 0.                               (87.1)

* In Q83's other experiment the **raw** comparison gap is at
  most b0 for fixed b0<v0. It covers the whole uncalibrated
  record with both inputs given, not just the space as an
  abstract object. The raw issuer sees only the child matrix
  and its actual input. No fitted weights or parent transforms
  are its inputs.
* For dyadic coefficients |a_i|<=n^3 of precision n^2 bits,
  bounded deterministic postprocessing from the raw release,
  a and public data can emit a Q85 vote program for

      sum_i a_i h_i(j) / L,           L=2^(4n),

  to absolute error <=2^(-n^2), rounding to a common dyadic
  width poly(n). Charge all options including selection and
  copies against M^(1-gamma) 2^o(n), fixed gamma>0. The bank
  depends only on the allowed public data, not a. The scale
  is more than sufficient since |h_i(j)|<=sqrt(M) and M<=2^n
  eventually. This is an explicit pricing requirement, not
  an inference from rank. Section 5 gives examples.

All v0,b0 are fixed constants. Only the R as a power of M
is new in the price; there is no assumption on orientation
or on which individual directions carry gain. Supplying a
single sign reader gives rank one. The present construction
itself does not supply the raw comparison and energy together.

## 2. A randomized calibration

Use the bottom transformation of Q84 with q and protected
I exactly as in that proof. Put a=M/q and J=P I, P the
full bottom permutation. Use the actual input at that child
to compute Y. Before printing, use the coefficients

    t_i = <q 1_J Y, h_i>.

Here 1_J acts pointwise. Compute with the prescribed
approximations of h_i and round to mesh d=2^(-n^2).
Absolute error <=2d suffices. For each coefficient add
independent noise d Z with the following integer law. Take
H a power of two such that

    1/(2 n sqrt(Rmax)) <= H d <= 1/(n sqrt(Rmax))

for a public Rmax>=1 satisfying the bound on R. For |z|<H
set

    Pr[Z=z] = (H-|z|)^2 / C_H,      C_H=sum_(|z|<H) (H-|z|)^2.

Use zero mass elsewhere. One may use the same noise on
inactive zero slots. The partial sums of squares give exact
cumulative counts; binary search and interval sampling cost
poly(n) per slot even though H can be very large. Only the
rounded noisy coefficients and the corresponding deterministic
program are needed, not those private noise tapes. The
resulting a_i are within n^3 since |t_i|<=sqrt(q) by
Cauchy-Schwarz, and q=O(n). Use the prescribed vote program
with the ordinary shift correction of Q84 at the requested
address. Any issuer failure outside its legal bounds has
a fixed syntactic default.

### Translation bound

For any two coefficient lists t,t' of this form, the TV
between the rounded noisy arrays is at most

    O(n sqrt(Rmax)) ( ||t-t'||_2 + 4 d sqrt(Rmax) ),               (87.2)

where coefficient space uses ordinary Euclidean length. In
fact the squared Euclidean norm of the unit difference of
the square root of the integer law is 2H/C_H=O(1/H^2),
by the triangular shape. Telescope shifts of any integer
length; for independent products the squared root-distance
is at most the sum of those distances squared, by multiplying
the affinities in [0,1]. TV is at most the root-distance by
Cauchy-Schwarz. This proves (87.2) including both rounding
errors. All conclusions charge the bounded tape replacements
of Q83 separately.

## 3. Comparing calibrated records

Use Q84 Section 2, at fixed parent difference d0, neutral
input z and pattern f with the two weights in (84.2). The
matrix A is uniform subject to A d0=f. Let

    d'=Q d0,   f'=P(f+B d0),    A'=P(A+B) Q^(-1),    z'=Q z + V.

In mode e the raw procedure receives z'+e d'. For now
condition on A', d', f', z', the child setup and the raw
record in the actual mode. Do **not** condition on parent
fields, P, B or V. Put

    K=supp(f'),    k=|K|,    F=J intersect K,   J=P I.

Then F is a uniform w_1-subset of K. Indeed B is zero on I,
and conditional on B and f' the uniform permutation matching
the patterns assigns the w_1 protected ones uniformly among
the k ones. For each fixed transform (before V), the matrix
is uniform on the child fiber and z' is independently
uniform by V. Nothing in the child procedure depends on the
other details of the transform. Thus neither the matrix nor
the raw record further biases F, even for directions chosen
using that record. By (84.3), k>=c M/2 except with probability
exp(-Omega_c(M)): the mean is c M+o(M), and the independent
off-I indicators have bounded ranges.

Change only the fit to use the **neutral** z', leaving the
raw release, directions and all parent fields intact. This
changes nothing in mode zero. In mode one the coefficient
differences up to a common sign are

    (2q/M) sum_(j in F) Y^0_j h_i(j),   Y^0_j=(-1)^(A'z')_j.

For k>=c M/2 let alpha=w_1/k=O_c(r/q). For any real g on K,
the first two inclusion probabilities for this uniform subset
give

    E (sum_F g)^2 <= alpha^2 (sum_K g)^2 + 2 alpha sum_K g^2.

Indeed the off-diagonal probability w_1(w_1-1)/(k(k-1))
is at most alpha^2, and the remaining diagonal coefficient
is at most alpha. By Bessel applied to 1_K Y^0,

    sum_i (sum_K Y^0 h_i)^2 <= M k,     sum_i sum_K h_i^2 <= M R.

Consequently on these child data,

    E ||t-t^0||_2^2 <= O_c(r^2 + q r Rmax/M).

Apply (87.2) **at fixed full data including all parent
fields**, then average by the preceding calculation and
Cauchy-Schwarz, charging TV one on the rare small counts.
The joint comparison cost of this replacement is at most

    O_c(n sqrt(Rmax) (r+sqrt(q r Rmax/M)+4d sqrt(Rmax)))
        + exp(-Omega_c(M)) = o(1).

In particular, no secrecy of the permutation against the
final observer is needed. The subset argument bounds the
mean cost of changing the randomized coefficients, not
the cost of concealing the subset.

With this neutral fit the reverse sampler of Q84 Section 2
works unchanged: given the raw comparison data including the
neutral input, draw the incident transform, compute J and
calibrate the supplied directions with Y^0. The comparison
is on the **single joint raw release**. No separate charge
per direction is needed. The entire bottom gap is therefore
<=b0+o(1), uniformly under (84.2).

## 4. Gain at an ordinary protected address

With A iid and parent input fixed, J is now a uniform
a-subset independent of the child matrix, input and raw
release. Conditional on these and J, the image of any fixed
j in I is uniform on J, independently of the noise and
fit, which use J but not its internal ordering. Write
t*_i=<Y,h_i> and u_n=E||t*||_2^2. The subset calculation
in Section 3, subtracting the squared mean, gives

    E[t | child data]=t*,   E||t-t*||_2^2 <= 2 q Rmax/M.

The rounding and bounded noise change the Euclidean vector
by at most 2d sqrt(Rmax)+1/n. Call the resulting vector Acoef.
We have E||Acoef-t*||_2^2=O(1/n^2+q Rmax/M), and
u_n lies in [v0,1] by (87.1) and Bessel. Multiply the
actual vote by L in the analysis; its uniform approximation
error is at most Ld=o(1). The shift correction cancels
against the true sign at the parent. The signed first
moment after rescaling is therefore

    E[t dot Acoef] + o(1) = u_n + o(1),

by the two mean-square bounds. For the second moment the
mean squared error at the retained address in replacing
Acoef by t* is at most

    q E||Acoef-t*||_2^2 = o(1),

by dropping the indicator and using orthonormality; here
q=O(n) matters. The exact t* vote before division by L
has second moment u_n because it is independent of J given
the child data. The triangle inequality in mean square now
gives the claimed second moment for the actual vote too.
Thus the unscaled moments of Q85 are

    mu=(u_n+o(1))/L,     v=(u_n+o(1))/L^2,     mu^2/v >= v0-o(1).

These are common over fixed j in I and parent inputs.
Choose a fixed rational u strictly between b0 and v0
and eta>0 with b0<(1-eta)u. Apply Q85 Sections 3-4
**after** this bottom step, with constant K and repetition
count. The polynomial number of parts of Q84 suffices:
the bottom comparison loss need only be o(1), and the
relative projection errors of Q85 are negligible even
at this scale L. All downstream hypotheses and the
unresolved raw release in Section 1 remain necessary
for this route.

## 5. Examples of the pricing condition

A public partition into at most Rmax nonempty classes,
with each address carrying an arbitrary sign from a
single raw program, gives one direction per class:
the sign on that class times sqrt(M/class size), zero
elsewhere. The projection energy is the weighted mean
of the squared within-class sign correlations. Approximate
each scale by rational square comparisons, using extra
guard bits before rounding each scaled coefficient divided
by L. Read the selected signed dyadic by a scan of all
classes using public membership tests and one coefficient
per class. The sign program is charged only poly(n) times,
not once per class. This also works for classes refined by
one constant-state raw product: condition the membership
lookup on each possible final state and select by that
state. Empty classes can be assigned zero. In this example
the scale and coefficients can be combined off-line even
if the actual class sizes depend on the raw record.

For overlapping directions, take any publicly indexed
orthonormal system with at most poly(n) nonzero entries
per address, multiplied pointwise by the same raw sign.
For example one may take a subset of the dyadic Haar
system: on each selected dyadic interval of size >=2
use opposite signs on its halves, scaled as above.
Nested intervals have zero inner product because the
larger direction is constant on the smaller interval.
At each address read publicly the indices and values
of its active directions, padding with zeros. For each
index select its coefficient by a scan, multiply and
sum with guard bits, and apply the common sign. Public
entry accuracy 2^(-2n^2) and final rounding to n^2
fractional bits suffice. Equality on O(n)-bit indices,
a disjoint selector by parity, and poly(n) signed
arithmetic as in Q85 use poly(n) copies per coefficient
and of the sign program: use the linear parity product
for the long disjoint scan, not a generic deep OR circuit.
Thus the extra cost is poly(n) times Rmax plus the
charged sign program up to polynomial factors. All
lookup tables independent of the release must be
generated from the allowed public data. A general
dense response-dependent system does not get this
price for free.

**Open.** The calibration issues useful weights from a
suitable system. It does not construct an unrestricted
short release of the system with both properties of
Section 1.
