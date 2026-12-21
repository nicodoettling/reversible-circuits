# Selecting a whole decryption key rather than publishing its errors

Role 2, 21 December 2026 at 146675c. [Contract](../plan.md),
[checkpoint](tracks-checkpoint.md), [prior JT construction](joint-tag.md).
**New candidate and partial proof, not a solution to unrestricted B.**
I get rid of the inner error *attachment* in both inner ciphertext
hybrids. The remaining comparison has a different location: the
two inner keys and errors are known to the reduction, but changing
one row of the reader also has to preserve the **shared** column
publication. I give an exact cancellation for the divisible part
below. No premise about that remaining change is used.

The target is any fixed polynomial size bound s(n), N=2^n, positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), exact on every tape, bounded poly(N,s) compilation,
no setup or extra wires, public length Theta(N^(1-eps)). Comparison
is of all public data and the whole words with both equivalent
spellings given, uniformly including unequal lengths, for nonuniform
poly(N) tests and poly(N) fresh calls, negligible in N. Not a
uniform word law.

## 1. One ordinary parameter schedule

Keep [the four streams](four-stream.md). At n/4<=h<=n-3 use
a=floor(h/2), b=h-a, I=2^a, J=2^b, w=2^floor(b/2),
L the least power of two >=J n^2, E=2^o(n) the public frame power
of two, M=E L, u=4Ew, r=2^floor(b/1024). Write f(s) for the M-bit
four-stream table on the u-bit key s: one product plus two pads,
blockwise over E independent seeds. Take

    d=n^c,  c>=3 a fixed integer as for the outer array,
    l0=2 ceil(n^4/2), ell=floor(l0/6),
    T=2^l0, Q=2^ell, D=T/Q, Delta=Q/2, p=d l0,
    B=2^(n^2), Bf=Q^2, Jn=Q^5.

In particular Q^6<=T<64 Q^6. Unlike [JT](joint-tag.md) this
normalization does not ask for three ordinary parameter families.
Let eta0 denote the ordinary decision comparison in [array Section
2](../binary-route/array.md): d by R0 uniform matrix mod T,
independent uniform secret, R0=(d+1)l0+4n^2, independent integer
errors with mass proportional to exp(-pi z^2/d^2), versus independent
uniform responses. Use the same nonuniform size convention throughout.
For m samples and width X=B or 2^floor(n^2/2) put

    Ebox(m,X) = eta0 + m 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                         + m R0 d n^2 / X.                      (1)

Here are all changes of presentation. Reduce the challenge entries
including responses mod q, q=T or Q. In the actual branch the secret
reduces to uniform mod q because q divides T. The integer noise can
be viewed as the same before reduction. Take independent uniform
binary combinations of the R0 columns and responses and add new
independent X-box response errors (box = [-X/2,X/2)). With a
uniform j by R0 matrix mod q the mean conditional TV of one binary
image from uniform is <=sqrt(q^j 2^(-R0))/2: two different binary
strings have a unit difference in some coordinate; compute mean
collision probability and use Cauchy-Schwarz. Use j=d+1 in the
uniform branch and j=d in the true branch after dropping the old
errors. Tensor conditional on the matrix. Each old absolute error
is <=d n^2 except with probability <=10 exp(-pi n^4/2), by taking
out the latter exponential and comparing the remaining Gaussian
sum to 1+sqrt(2)d and its normalizer to d exp(-pi/4). Translation
of the m fresh boxes costs <=m R0 d n^2/X. This proves (1).
The real algorithms themselves require only bounded fair bits.

## 2. Two independent encrypted tracks

At each of the r slots provide two ciphertext arrays. One array
has u entries of size d1 by m0 with d1=d+1, m0=d1 ell. The
first coordinate of the secret is one, so the remaining secret
has exactly dimension d. Use [PP Section 2](plaintext-publisher.md)
with this d1 and the new ell. Explicitly for a bit x, fresh
uniform d by m0 matrix H, independent B-box row e, and the same
uniform row k' throughout an array, publish

    C_x = [ e - k' H ; H ] + x Gamma     mod Q,

where Gamma has the powers of two on the d1 disjoint blocks.
Thus k=(1,k') satisfies k C_x=x k Gamma+e. All arrays have
independent coins. An unused dummy array consists just of iid
uniform residues. No key is required to evaluate any array.

For address m evaluate f by its fixed local Boolean formula on
encrypted bits, with public constants times Gamma, NOT by
subtraction from Gamma, AND by C_left Bits(C_right) using canonical
binary columns. Each input bit lookup is determined by m, not
encrypted addressing. The relation above propagates: the AND
error is e_left Bits(C_right)+bit_left e_right, and NOT negates
the error. Hence at constant depth a0 the last column of the
first block, denoted y(m), satisfies

    k y(m) = Delta f(s)_m + g(m) mod Q,
    |g(m)| <= H0 = B (m0+1)^a0 <= 2^(2 n^2).                    (2)

The depth is fixed because the composed ordinary generator has
constant locality and the coordinate truth table is public.
All index choices, repeated positions and truth bits are
included. No statement about g on uniform dummies is needed.
In particular the two tracks do **not** evaluate a common
encrypted mode gate.

Form an M by t matrix Y, t=2r d1+1. Row m concatenates the
transposes of y(m) in all 2r arrays in public order and one
last entry Delta W_m, where W is a single public M-bit table.
Use canonical lifts to [0,Q). For slot i with track j in {0,1},
write h_ij for the t-column with that track's k^tr in its own
block, zero in every other block and j in the last position.
The actual active column h_i is h_ij on a populated track,
never on an unkeyed dummy.

## 3. Direct candidate and reads

Issue fresh V uniform binary r by p, uniform P mod T of size
p by t, independent Bf-box rows rho_i and independent Jn-box
N0 of size p by M. In addition to V,W, all ciphertexts and
the deterministically rendered programs, issue mod T

    L_i = V_i P + D h_i^tr + rho_i,       K=P Y^tr + N0.        (3)

Do not include P, rho, N0, h, modes or other private coins. This
is the *direct* candidate; Section 5 makes a different, still
compact, choice of K and an additional row label. Read one just
when the circular distance to T/2 is <T/4 in

    L_i Y_m^tr - V_i K[:,m].

For active j the result before the interval test is T/2 times
the bit f(s)_m XOR j W_m plus an error of magnitude at most

    D H0 + t Bf Q + p Jn < T/8.                                (4)

Here add the two half-modulus signals modulo T, so even the case
of two ones decodes correctly. All tapes work for large n.

Real on s_1,...,s_r puts each s_i on the left (track 0), using it
as active, and all dummies on the right, with W fair. Sim on a
target index i*, the companions and any answer table U samples a
fresh uniform key z, takes W=U XOR f(z), uses the right track of
i* with z as active and a dummy left track there. Leave the other
slots as in Real. In particular simulated reads are exact for U
without requiring it to have a short description.

## 4. Inactive replacement, no error attachment

Fix the target i* and the real keys. In order:

1. Set W=f(s_(i*)) XOR f(z) with z fresh but as yet unused. This
   costs <=E eta_R (one independent pad of z block by block).
   Do not give the tester z at this step. W enters the **entire**
   common generation, including K.
2. Fill i*'s dummy right array by the encryption of z. Cost
   <=Ebox(u m0,B). The challenge matrix supplies all the bottom
   blocks H; the true response with secret -k' supplies the
   top blocks before the known x Gamma addition. Under uniform
   responses that addition is a translation of uniform matrices.
   The proof now knows z but not its challenged k' or errors.
   Compute all of Y and K from the actual ciphertexts; none of
   the h_i require the missing k'. There is no exposure of g.
3. With both tracks honestly generated change just h_(i*) from
   h_(i*,0) to h_(i*,1). This is the **unproved** transition at
   compact cost. It is legitimate at this step to generate both
   arrays and know both keys and both errors in the reduction.
4. Erase i*'s left array to uniform, now using exactly the reverse
   of Step 2 on s_(i*). None of the h_i uses the old key. Cost
   <=Ebox(u m0,B). The result is Sim(f(s_(i*))) exactly.

Steps 1,2,4 are also valid for Section 5 because all additional
public features there are functions of the ciphertexts and W,
not the inactive key, and the same h_i are used. With complete
publications and fixed paired side information, the cost outside
Step 3 is thus

    E eta_R + 2 Ebox(u m0,B).                                   (5)

This does not argue security from equal evaluated bits. In Step
3 put delta=h_(i*,1)-h_(i*,0) in integers. By matching W and
(2) there is a known integer vector a with

    Y delta = Q a + g_right - g_left.                            (6)

The two g here are available only in the proof of that step.
Step 2 could not have generated an extra public column containing
their difference. The distinction matters even with a single
changed input row.

## 5. A joint cancellation for the comparison, not for individual errors

Here is a second concrete candidate with an exact proof of one
part of Step 3. It replaces the random tag matrix and the
coarse-source machinery of JT by a direct auxiliary row. Start
with **any** integer R computed publicly from the two input
arrays per slot and W (and the fixed format), of shape M by k,
k<=N^O(1) and row 1-norm <=2^o(ell). Use R empty for a compact
example with no extra low dictionary. For A=[Y|R] let Cplus be
the modular kernel generators followed by Q Id, as in JT Section
2, and define

    q=t+k,   Rhi=A Cplus/Q in integers,   Rbar=[R|Rhi].

All maps are computed on all arrays, dummies included. For
||z||_infty<=2Q and A z=0 mod Q, one can find b with
A z=Q Rhi b and ||b||_infty<=q Q+2 in poly(N) work: diagonalize
mod Q, solve for canonical kernel coefficients, then append the
integer difference divided by Q. This covers nonunit pivots.
The row 1-norm of Rhi is at most Q 2^o(ell).

Use L_i as before, and instead of the previous K take

    C = V Theta + E2,      K=P Y^tr - Theta Rbar^tr + N0,       (7)

publishing both C and K with the rest. Theta is uniform independent
p by (k+2q) mod T. E2 has independent Jl=2^floor(23 ell/4) boxes
in the k low positions and Jh=2^floor(9 ell/2) boxes in the
2q high positions of each row. Subtract C_i Rbar[m,:]^tr in
the read. The new error term is -E2_i Rbar[m,:]^tr, bounded by
(Jl+Q Jh) 2^o(ell), so (4) still has total <T/8 eventually.

**Constructive switch.** Consider any known integer change v in
one h_i with ||v||_infty<=2Q. Suppose the reduction knows an
integer t0 with ||t0||_infty<=H1=2^(2 n^2+2) satisfying

    Y v = R t0 mod Q.                                           (8)

It need not know (8) when running the inactive hybrids. Apply
the kernel identity to (v,-t0), obtaining

    Y v = Rbar b1,          b1=(t0,Q b),  ||b||_infty<=q Q+2.

Take the ordinary r-sample response y on A0=V G from (1) at
modulus T with small box Bb=2^floor(n^2/2); G is the p by d
binary powers gadget. Thus V is obtained by the canonical
binary expansion of A0, exactly iid fair. Sample independent
uniform P0,Theta0 of the prescribed sizes. For j=0,1 take
y'=y+j D unit_i. With H the old matrix of h_i^tr rows, return

    L=V P0+D H+rho+y' v^tr,
    C=V Theta0+E2+y' b1^tr,
    K=P0 Y^tr - Theta0 Rbar^tr + N0.

The uniform-y laws agree. In the true case y=V G s+e the unknown
translations P=P0+G s v^tr, Theta=Theta0+G s b1^tr jointly
preserve independent uniformity and cancel in K **exactly**.
The L shift programs the desired row; its e v^tr term fits rho.
The high C shift vanishes since DQ=T. Translating the independent
boxes after conditioning on e bounds the cost of the switch by

    2 Ebox(r,Bb) + 2 [
        2 r t Bb Q/Bf
      + k (r Bb + D) H1/Jl
      + 2q r Bb Q (q Q+2)/Jh ].                                 (9)

The statistical terms are negligible in N. The switch is proved
on the entire output, including C and all programs generated from
it. This calculation needs no distribution for the known (v,t0).
It uses no programming on a chosen index in the real algorithm.

Consequently, one can first remove the **entire congruence kernel**
from (6) at the compact price with R empty. For example solve
Y v0 = g_right-g_left mod Q by public elimination in the proof,
taking a canonical solution. Then v=delta-v0 satisfies (8) with
no t0, and the intermediate h_(i*,0)+v may be used in the proof
even if not one of the two allowed active vectors. The remaining
change is by v0. This does **not** make v0 small; with a unique
solution it can be delta modulo Q. In particular (9) does not
apply to the rest just from the size bound on the right of (6).

As a fully paid check, with R=Id_M, take t0=g_right-g_left and
v=delta. This proves Step 3 with (9) **without individually
representing either inner error**, and a total gap of at most
(5)+(9). There is no gain in size: the low C alone then has
r M residues, and scanning its coefficients takes M positions
per row. This is a joint proof at full price, not an issuer at
the required price. A public low dictionary for just the paired
difference, rather than all single-track errors, would suffice
if its arbitrary coefficient products were inexpensive. A
dictionary made using the hidden k' or exposing the right
error in Step 2 is not covered.

## 6. Full cost, including the mask and programs

For (3) and for (7) with R empty there are O(t poly(n)) row
constants per slot for the fine fields, O(u poly(n)) ciphertext
bits per slot and O(M poly(n)) shared column bits (K and W).
Per reading row all 2r arrays may also be copied into constants,
not extra shared tables. Cplus is deterministic preprocessing:
for c the high coefficients of C_i^tr compute Cplus c mod T Q
in advance; Y_m(Cplus c) mod T Q then shifts right by ell exactly.
Use this and the direct dot product in parallel. The two
calculations reuse data but pay for all physical copies.

For fixed W_m=0 or 1 each array supplies a d1-vector by a constant
number of prescribed lookups and polylog(n)-depth arithmetic.
A selected bit uses <=u disjoint public index tests with per-row
constant actions. Evaluate the 2r block dot products, then
carry-save sum these block residues. As in JT Section 6, at most
4 log2(2r)+O(1) stages of triples reducing to two at AND/NOT
depth <=12 per stage cost <=r^100 2^o(n) copies with the 5-cycle
commutator, including the final logarithmic-depth carry. Make
the W_m selection and the V_i K[:,m] calculation **outside**
the sum. Thus all program copies together cost

    global <= (u+1) r^100 2^o(n) <= M^(1/2+100/1024) 2^o(n),
    batch  <= 2^o(n).

No table of r arbitrary columns of Y is offered at unit price.
The global address tests are fixed by the generator and public
bounds. Their descriptions and the programs are generated by
bounded poly(N) work; program labels and all shared columns enter
the comparison. At R=Id_M the low coefficient scan instead costs
M, so this estimate is not for that execution.

## 7. A different positive switch: integer local-generator masks

There is a way to *prove the full change* even with (6) in place
of divisibility, without the JT auxiliary tags or any error
dictionary. The following attempt changes the **row masking**
primitive itself. It proves comparison at excessive price and
illustrates a different remaining cost from that of the identity
dictionary. In particular there is no public dummy-dependent
correction vector and no challenge carrying any g.

Keep (3), dropping C entirely. Replace V by the following fixed
integer matrix B0. Use a separate ordinary local generator on
w0=2^floor(log2(r)/2) bits, composed a fixed number of times
to reach r output bits and truncated there. For sufficiently
large n, w0=N^Omega(1) even with this small batch exponent.
Write t0 for its constant locality. Use a list of the distinct
squarefree monomials appearing in its **integer** multilinear
expansions, including a constant slot if needed. Let l be the
length, z(seed) their column of zero-one values. Form B0 with one
row per output bit so that in the integers

    R0gen(seed) = B0 z(seed),  l<=r 2^t0,  ||(B0)_i||_1<=3^t0. (10)

Indeed the alternating sum over the subsets of S has absolute
value at most 2^|S|. Sum those bounds over S in the support of
one output. All lists and coefficients come from the public
uniform circuit's truth tables, not a sampled generator key.

In (3) use P of size l by t, N0 of size l by M. For this section
only, replace Jn by Jmask=2^floor(11 ell/2) in N0, retaining
Bf for rho and J=2^b as before. The read uses B0 in place of V,
with absolute error <=D H0+t Bf Q+3^t0 Jmask < T/8 eventually.
Every matrix in the actual algorithm is efficiently samplable;
the selector seed and expansion vector z are used only in the proof,
not issued or required by the reader.

Fix the two honest arrays at i* with matched W, so both internal
keys are available to the reduction. Put H equal to the old
matrix of active key rows. For an r-bit generator challenge y,
and j=0,1, put y'=y XOR j unit_(i*). Return (3) with

    L=B0 P0 + D H + rho + D y' delta^tr,
    K=P0 Y^tr + N0,                                             (11)

using a fresh uniform P0. Here y' is lifted bitwise into integers.
Uniform y makes the two laws identical. With y=R0gen(seed), (10)
allows the proof to set P=P0+D z(seed) delta^tr. It is still uniform
independent of the seed and arrays. When j=0 this gives the true
old L. When j=1 there is a sign issue: XOR adds 1-2 y_(i*)
in the target coordinate, not 1. Thus (11) by itself does **not**
produce the new row. The following signed telescoping fixes it.

For an integer m write Law(m) for (3) with active rows H except
for the addition of m delta^tr at i*. Law(1) is the desired
right version. In (11) use m as a public baseline and scale the
last term by an arbitrary integer b1>=1. At j=0 this produces
Law(m) up to column translation. For j=1 it produces a mixture
of Law(m+b1) and Law(m-b1) with weights 1-p0 and p0 respectively,
where p0=Pr[R0gen(seed)_(i*)=1]. Indeed the translated P is uniform
even conditional on that bit and its seed. The magnitude of
the K translation is at most 2 b1 D H0 per entry: D Q a vanishes
**before** estimating the norm, and every entry of z(seed) is zero
or one. The total price per law for this translation is at most

    tau(b1) = 2 l M b1 D H0 / Jmask.

The two uses of the generator comparison cost 2 eta0gen on
Boolean tests at enlarged sizes, and replacing p0 by 1/2 costs
at most eta0gen by the single-coordinate test. This proves,
for any such test with expectation F(m) under Law(m),

    |F(m)-(F(m-b1)+F(m+b1))/2| <= 3 eta0gen + 2 tau(b1).

No correctness assertion about the intermediate m is needed.
They are just matrix publications with the same deterministic
program construction. In particular take b1=1. If gamma is
the right side, consecutive discrete first differences change
by at most 2 gamma. For any positive integer Hmax,

    |F(1)-F(0)| <= 1/Hmax + (Hmax-1) gamma.                     (12)

Sum the first Hmax differences, using 0<=F<=1 and the bound
2 j gamma for the j-th deviation from the first. For any fixed
requested power N^(-c0), take Hmax=ceil(N^(c0+1)) in the proof.
Each individual test may hardwire its m, costing O_c0(n) bits,
with fixed matrices regenerated inside the test as appropriate.
Uniformly over these choices the right side is negligible to
the requested power. The real sampler has no Hmax parameter.
Together with (5), this proves negligible comparison of the
**whole two-track issuance**, including the true changed row,
under the ordinary terms for this version. No decryption error
is attached and no scalar comparison is used in this argument.

**Price.** There need not be l copies of K in one reading: a
particular row uses at most 2^t0 of them, in a fixed padded
schedule, with row-dependent choice of which column table to
request. But the menu counts *all* l alternatives at those
positions. The direct bound is l 2^o(n) batch options, up to
r 2^o(n), and (I/r) l M poly(n) bits for the K banks. The
bound from JT Section 6 requiring <=M^(1/2048) 2^o(n) batch options
has not been proved. A completely explicit implementation with
one distinct monomial slot per row and local subset, instead
of merging repeats, uses between r and 2^t0 r such slots.
It gets exact reads and (12), but no power saving. The masks
needed in (11) are *integer* expansions; just counting one
generator seed, doing a GF(2) XOR after arithmetic, or counting
only the lookups actually performed by a row would not pay for
the published K. I do not posit any property of a generator's
monomial count.

This alternative is independent of the kernel proof in Section 5.
The outstanding constructive problem here is to implement the
column masking at strictly sub-r price, with a fixed power saving,
while preserving the whole-law switch, or avoid it. The comparison
is not a claim that the full-size publication can be compressed.

## 8. Dependency and parameter check

The checks below concern the statements used, not independent
certification of the external proofs or a claim that the open
compact switch follows from them.

* **Generator.** [Jain, Lin and Sahai, Definition 3.3, PDF
  p. 14](https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14)
  specifies a uniformly constructible Boolean local generator
  with fixed polynomial stretch and negligible gap against
  nonuniform polynomial tests. Use just this ordinary generator
  black box, with one fixed uniform family as in that definition.
  No setup distribution, combiner, FE construction, pairing
  or obfuscator from the paper enters. For stretch at least
  k^(1+tau), fix a smaller rational positive exponent and compose a
  constant number of times to exceed k^5; truncate in the public
  schedule. The old seed w has log2 w>=n/16-O(1), the new seed
  w0 has log2 w0>=n/16384-O(1). Thus all lengths used are
  between N^Omega(1) and N^O(1); every enlarged poly(N) test
  is of polynomial size in the challenged length and every
  negligible-in-length term is negligible in N. Use independent
  calls, not the security of an answer given its seed. A
  fresh call can be replaced block by block before exposing a
  secondary payload. In (11) use the generator **output**;
  z(seed) is for change of variables only.

* **Ordinary decision input.** See (1) and [the direct array
  calculation](../binary-route/array.md). For the general
  finite-sample uniform-secret definition see [Brakerski et al.,
  Definition 2.11, PDF p. 7](https://arxiv.org/pdf/1306.0281#page=7).
  That definition uses the torus for the response, not the
  literal discrete distribution of (1). The finite ring notation
  here is precisely the direct checkpoint's ordinary input.
  For comparison of conventions, in the torus syntax use
  phase error (Z+U)/T with Z the specified integer error and U
  independent uniform on [0,1); floor T times the response in
  [0,1) gives exactly the finite samples, including under the
  uniform alternative. This is a distribution identity only.
  No result on attacks, reductions of hardness or rates is
  invoked. The quantitative accounting **retains eta0** at
  the stated enlarged sizes. It needs this ordinary term
  negligible in N throughout, not merely in d for tests of
  size poly(d). In particular T, d and R0 here agree literally
  with the separate outer input. (1) supplies all additional
  widths; there is no assumption involving Y, W, V, P or a
  propagated error. In neither of the two proofs does the
  reduction obtain a second challenge sharing a hidden secret.

* **Four-stream reduction.** Use [the leaf](four-stream.md)
  and [the two-hole proof](report.md) Sections 2-7. The
  constant comparison threshold is 1/(16 C0) with
  d0=2 max(1,tgen), P0=5(2^(2d0+1)-1), C0=2^(10 P0+30)
  for tgen the locality of the original composed generator
  on w bits. The extra selector in Section 7 is not part of
  the payload, so does not change its degree. Utility failure
  is zero at large sizes. Sampling and alias completion in the
  signed proof are coordinatewise over r slots; they need no
  lower bound r>=M^(1/4). With r as here there are still two
  independent nonadjacent batches, and 2^floor(b/1024) divides
  I. The depth ceil(log2(12n)) has signed list length at most
  3^(24n-1)<=N^40 and the test enlargement per fixed final
  exponent stays polynomial in N. The final complete graph
  uses polylog(n) vertices, one ordinary call per incident
  edge and block, not a product of signed lists over E.
  These are proof-only sums; the honest sampling branch takes
  no signed steps.

* **Physical and outer handoff.** The alternative which has
  (12) exceeds the menu price. If the compact one had the
  missing comparison, the [JT Section 6](joint-tag.md)
  packing with global and batch caps M^(7/8) and M^(1/2048)
  times 2^o(n) would give at most

      2^o(n) [(I+J) M^(7/8) + (I/r)(r+J) M^(1/2048)]
          <= 2^(h-b/2048+o(n))

  scalar instructions. This includes row point tests, branch
  flags, tag copies, program choices and the frame output
  tests. Thus xi=1/8192 is below the available saving in h
  uniformly for h>=n/4. [Array Sections 2-4 and 8](
  ../binary-route/array.md) use the same (1) at m<=d+N^4.
  Its e=4n gives log2((d B)^(e+1))=O(n^3)<l0-2 eventually,
  and d n^2>=l0. The entry functions, including one puncture,
  have depth O(sqrt(n) log^2 n+n/log^7 n)=o(n), and their
  number per BP is 2^o(n). Its fixed-address replacements
  retain no other seed reference. With chi=xi/4, alpha=chi/(2+chi)
  and eta=alpha/8, the prepad transition exponent 1-7 alpha/16
  is strictly below 1-alpha/3.
  [Outer conversion](../review-q9-q11/outer.md) explicitly
  uses the constructive routing, array and table postprocessing,
  not a conclusion of the excluded prior theorem. Its cited
  analytic input is [Signed tensor densities and diagram budgets
  for the Thorp shuffle, Corollary 1.2, pp. 1-2](
  https://www.emergentmind.com/openai-math-explorer/papers/475.pdf?v=adc7f12#page=2).
  I checked the full permutation density statement for 2^m
  positions, independent fair coordinate-pair switches, not
  single-card marginals. The fixed number of sweeps is
  eventually below ceil(log2(n+2)); convolution by additional
  sweeps contracts centered L2 and inversion preserves it. This
  suffices for the bound <=1 required there. Leaf widths grow
  since m>=3 ceil(n/log2(n+2)^10)/5 up to rounding of the log.
  No effective value of the external fixed number is needed
  by the algorithm. These checks are of the dependency interfaces;
  the detailed earlier routing and mask proofs remain the cited
  internal inputs, not newly proved here.

In particular the conditional outer price would use
eps=alpha/144=xi/[144(8+xi)], a gate-count target
2^floor((1-eps)n), or the floor after division by
g=2+3 ceil(log2(n+1)) if counting serialized bits. Each gate
is positively spelled, controls sorted. Use the actual surplus,
eventually >=6, first the identity X_a CX_ab X_a CX_ab X_b when
odd, then doubled NOTs. For fixed small n>=2 enumerate a common
shortest representative and pad to s(n)+6; n=0 empty and n=1
needs identity or NOT according to the endpoint parity. Finite
leaf fallbacks can print the common table. Use the common s(n),
never the supplied length, for all public bounds. All honest
algorithms including full verification are bounded poly(N,s)
with fair bits. Only complete-law comparisons allow the final
postprocessing and fresh-call telescope with both spellings
known; polynomial losses require the stated uniform negligible
bounds at every enlarged polynomial size.

**Verdict.** No proof here has both compactness and the full
comparison. (5) removes the inner error attachment, (9) pays
for exact publicly representable changes, and (12) gives an
alternative entire-law switch at too high a table price. The
first gap for the compact candidate is Step 3 of Section 4 in
the presence of both honest encrypted tracks. This is not a
request to assume that step. No security testing was done.
