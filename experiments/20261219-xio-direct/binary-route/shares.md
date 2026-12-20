# Two-axis homomorphic shares for Q76

20 December 2026. [Checkpoint](shares-checkpoint.md). December B,
N=2^n, rightmost first. **Keep, partial construction.** The setting
is [Q76 Section 1](../independent-batches.md), including inspection
of all original keys. This uses only the ordinary independent
comparisons in [Q9 Section 2](../common-affine.md) and
[Q8 Section 1](../sparse-transfer.md), not their missing publishers.
All sums and products of data below are binary.

**Result.** There is an explicit pair of share generators. One
share is a legal short batch of programs with a shared bank. Its
**entire publication** is simulatable even given the original keys
and target index. Its other share is just one uniform K-bit vector
for the entire batch, with K an arbitrarily small fixed power of M.
The first share specifies a public affine reader

    answer(i,m) = a(i,m) + b(i,m) . v.                          (1)

The constant term and all coefficients can be issued together.
With the private share v plugged in, the answers on both sides
have error o(1) per cell. There are no private choices of row,
public table, gate, nonlinear local evaluator or address selector
in the remaining read. Neither a per-row key nor a per-address
correction is required in that read.

Moreover one can **actually open** arbitrary prescribed linear
checks of the answer column at every address, including dense
checks mixing all slots. They have error zero, compare as whole
publications and hold identically in (1) for *all* v. This is
proved by a projection on the same bank, not by opening any of
the homomorphic masks. The guarantee covers a sublinear number
of checks per address; pivot rows may pay in individual accuracy.

**Not proved:** comparison on publishing v or an implementation of
its action on the individual answers. In particular this is a
protected preprocessing and check-opening step, not a complete
issuer. The uniformity of v below is marginal, not conditional
on the first share.

## 1. Sizes and ordinary ingredients

Take Q76's b,M with delta=1/2, r=2^floor(b/3). Write

    F_m(s) = ((R(x)+R(y)) R(r0) + R(z))_m,  s=(x,y,r0,z).

Use the ordinary Boolean local generator of Q9 with w=2^floor(b/8)
seed bits and a fixed number of compositions sufficient for M
outputs. Each F_m is a public Boolean function f_m of a list
J_m of D input positions among l=4w. Here D>=1 is a fixed
constant; allow dummy repeated positions. This holds by tracing
dependencies, with no premise on the circuit for indexing them.
The gap of the whole F on one uniform tuple to a uniform M-bit
table is <=eta_R, the ordinary bound for R: replace only R(z).

Fix a rational 0<sigma<=1/(256(D+1)), and put

    k=2^(2 floor(sigma b/2)),  K=k^(2D+6),  p=k^D.

The two ordinary binary decision comparisons use dimension k
or K, iid Bernoulli noise of rate k^(-1/2) or K^(-1/2),
respectively, and the sample counts below. These are Q8's
ordinary polynomial sample/size quantifiers at polynomially
related scales. Denote the gaps by eps_k and eps_K. All bounded
generation and enlarged tests are polynomial in N at fixed
parameters. The powers make the noise probabilities dyadic.
Use sufficiently large b so k>=2 and p<r. Small sizes are not
claimed with these rates.

The notation S is the r by l input matrix. The true answer matrix
is Y, Y_im=F_m(S_i). For a real call let S'=S and h=0 in F2^r.
For a simulated call at slot t replace just S_t by a fresh
independent uniform tuple d to get S', and put h equal to the
t-th unit vector. The simulator has Y_t, not S_t. It can compute
every other Y_i. It works for any supplied target column.

## 2. First sharing: a row program and a compressed output share

Sample uniform independent A (r by k), X (k by l), theta (k bits)
and independent rate k^(-1/2) errors E (r by l), e (r bits).
Compute the row data

    T = S' + A X + E,            c = A theta + e + h.          (2)

For the real side let U be a fresh uniform M-bit table. For the
simulator let U=Y_t+F(d). The public row share uses A,T,c and U.
The raw X,theta,E,e and h are **not** published. At row i use
the constant part

    g_im = f_m(T_i[J_m]) + c_i U_m.

Here and below the brackets select the prescribed D positions.

For fixed m, use formal variables a in F2^k and u in F2^D.
Expand this Boolean polynomial on the squarefree basis:

    f_m(u + a X[:,J_m]) + f_m(u) + (a theta) U_m
       = sum_j phi_j(a,u) P_jm.                               (3)

Use all monomials of degree <=D containing an a variable. The
polynomial vanishes identically at a=0, so these suffice. The
number L of basis elements is O_D(k^D), not proportional to r
or to the number l of seed positions. Use the same ordered
basis at every m. Computing the coefficients by the constant
truth table and distributing products has bounded polynomial cost.
Write Phi_m for the r by L matrix whose i-th row evaluates these
monomials at (A_i,T_i[J_m]). It need not be printed explicitly.
Then

    g_im + (Phi_m P[:,m])_i
       = F_m(S'_i+E_i) + (e_i+h_i) U_m.                      (4)

Thus the correction share has L M bits instead of r M, despite
the nonlinear local calculation. No actual product on r by M
secret operands is needed online. At a simulated target the
no-error value in (4) is F_m(d)+U_m=Y_tm, also for arbitrary Y_t.
At every other slot on either side it is Y_im. The probability
of a discrepancy per cell is <=(D+1)/sqrt(k), for fixed inputs.
No union over M is intended. Equation (3) alone would leave
coefficients depending on X and theta in the publication.

## 3. Second sharing: protect the entire coefficient bank

Index the L M coefficient bits by (j,m) in a fixed order.
Draw a uniform L M by K matrix B, an independent uniform vector
v in F2^K and iid rate K^(-1/2) bits Z. With B_m the L by K
block and Z_m the L-bit block, print

    W_m = P[:,m] + B_m v + Z_m.                               (5)

The **first share** is now the complete data A,T,c,U,B,W,
compiled by the same fixed rules on both sides. The **second
share** consists only of v. The affine reader before openings is

    a_m = g_m + Phi_m W_m,          b_m = Phi_m B_m.            (6)

In (1) this adds just Phi_m Z_m to (4). A sufficient error bound
on each side and at each cell is

    nu = (D+1)/sqrt(k) + L/sqrt(K) = O_D(k^(-1/2)).

In particular there is no r factor from opening responses to
other queries. This is an accuracy statement only. Notice that
the mask in (5) is **one** linear expansion across the complete
flattened bank, not a separate length-K key per coefficient or
per slot. The dummies, U and c give the two procedures the same
public syntax even though a simulator programs one slot.

**Whole first-share comparison, proved under the stated inputs.**
Fix even all original keys and t. On each side:

1. Replace the whole W by independent uniform bits at cost eps_K.
   The reduction generates (2)-(3) itself and adds the actual P
   to the one ordinary challenge. It uses neither v nor Z. All
   program fields in (6) are computed from the resulting data.
2. With W uniform no use of X or theta remains except in (2).
   Replace the l columns of T and the one c column successively
   by independent uniforms, paying (l+1) eps_k. The common A
   comes from the current ordinary challenge. Generate all
   remaining independent columns on that A; add the prescribed
   translation S'[:,j] or h to the challenge column. In the
   simulated case sample d once and keep its reuse in U until
   the last replacement.
3. Only on the simulated side now replace F(d) in U by a uniform
   table. No part of d is required elsewhere. This costs eta_R,
   after which the two laws coincide.

The total first-share gap is at most

    2 eps_K + 2(l+1) eps_k + eta_R.                            (7)

This includes all row fields, all coefficients of (6), and any
common postprocessing also using Y. The proof does not first
condition on the published W or use an ordinary comparison on
a revealed expansion key.

## 4. Actual homomorphic openings, with no v

For each m let C_m be any p by r full-row-rank binary matrix,
chosen independently of the sharing coins, with p as in Section 1
or smaller. It can even be chosen by a common rule on the Y's.
Select p independent pivot columns. Let J'_m be the right inverse
supported on these pivot rows (the inverse of the pivot submatrix
there, zero elsewhere). This is ordinary elimination on the
requested check matrix. No change of the sampled keys is made.

Replace the public affine map (6) by

    a'_m = a_m + J'_m ( C_m Y[:,m] + C_m a_m ),
    b'_m = b_m + J'_m C_m b_m.                                (8)

Only a list of p pivot row indices and p strings of length K+1
is needed at m beyond (6). In particular a dense C_m need not be
copied into a program. For externally prescribed checks their
description is fixed; if selected by a common rule do not print
an arbitrary dense list for free. Compute the updates at issuance.

This is a common postprocessing in (7). For **every** key value
v', even unrelated to the bank, one has

    C_m (a'_m + b'_m v') = C_m Y[:,m].                         (9)

Thus evaluating the public first share at v'=0 already answers
all the specified parity requests exactly, including their joint
law across addresses. They are parities of the actual answers
that will be read with the private share, not extra unchecked
answers stored separately. At most p entries per address have
changed, so the real mean sign gain with v is >=1-2(nu+p/r).
The simulated nonpivot guarantee is unchanged. For coordinate
checks the selected entries themselves are exact; for a dense
parity one pivot can absorb discrepancies on every other row.
The empty family gives (6) with no update.

One can first compute (6) and (8) and then erase any intermediate
fields not needed by the fixed reader. The gap bound holds even
retaining them. These openings are nonadaptive in the sharing
coins. They do not give r independent answers at the stated cost.

## 5. Opening linear functions and leaving only k secret bits

**Variant with a constant-size majority per coefficient.** Take
a fixed invertible binary map Q and write

    Q v = (u,z),        |z|=k,          B Q^(-1) = [B0 | B1].

Repeat (5) for each coefficient q=4D+11 times with the **same**
v but fresh independent B rows and noise bits, now of rate
k^(-1/2). Publish u. This rate change matters: projecting the
original (5) alone to dimension k would ask for lower noise than
the cited dimension-k comparison. The map Q can extend any
K-k independent linear functionals requested before sampling B
and v, including by a common rule on the pre-bank public data.

Conditional on those data, B0 and B1 are independent uniform.
For step 1 of (7) use a single dimension-k challenge with q L M
samples as B1 and its response. Add B0 u and the repeated P
array to the response and reconstruct B by the forward map.
This proves (7) with eps_K replaced by that dimension-k gap.
For steps 2-3 draw u and B independently; even for a varying Q
the joint uniform distribution of u,B does not change.

Fold B0 u into each W (one may drop B0 and u after folding).
Use the majority of the q corrected bits W + B0 u + B1 z
for each coefficient, then use (4). A coefficient error now
has probability at most

    2^q k^(-(q+1)/4) = 2^q k^(-D-3),

by a subset bound on the actual independent noises. After all
L terms, error is still O_D(k^(-1/2)) per cell. There are just
k private bits. The reader is affine in the L decoded bits, but
not in z. Apply (8) using these L bits as the formal input in
place of v, with g_m and Phi_m in place of a_m and b_m. Thus
(9) still holds with no secret, including with z set to zero.
This variant permits publication of the indicated extra linear
fields; it does not change the remaining issue of private use.

## 6. Literal price and remaining step

Here are details for realization as Q76 packed options. Formula
depth over masks is not charged as if it were constant when
computing a long XOR. Use a fixed double transposition for
parity: concatenate its controlled copies, and take a second
conjugated copy of the product so that the two involutions
multiply to a five-cycle, e.g. (12)(34) and (23)(45).
Conversely a specified double transposition is a constant product
of conjugates of a five-cycle and its inverse by simplicity of
A5. These conversions, fixed arity logic and each binary AND
between whole products have constant cost factors. Thus a fixed
number of layers of possibly long sums costs a constant times
the number of leaves of the unrolled expressions. The majority
in Section 5 has fixed arity.

* Scan the l row bits at each of the D requested positions with
  the global tests [J_m[j]=a] for each a. These are fixed tables
  independent of every batch. A,T,c and constants of a fixed
  response are row choices, using constant options per position.
  The truth table of f_m takes O_D(1) global bits. All monomials
  in Phi use at most D selected bits. No M-entry array per
  slot is used.
* In (6) use the L inner sums W_jm + B[j,m,:] v before the
  outer multiplication by Phi. In (8) scan the p pivot indices
  by equality against the row number using poly(n) copies and
  add the selected K+1 corrections. In the repeated variant
  the pivot correction uses L formal bits instead, each read
  by the same q sums and a majority. All coefficients for this
  correction are computed offline. The shorter circuit need not
  print r values of a_m or r K entries of b_m explicitly.
* Including every copy, both counts of allowed options are
  bounded conservatively by

      batch:  poly_D(n) (1+p)(1+L)(1+K),
      global: poly_D(n) (1+p)(1+L)(1+K)(1+l).

  Indeed factors depending on both a row lookup and a bank
  sum use an AND of the two, not a row scan for every bank
  position. The loose counts cover repetition and pivot choices.
  Their log exponents in b are at most (4D+6)sigma+o(1) and
  1/8+(4D+6)sigma+o(1), respectively. Thus alpha=1/8,
  omega=1/2 and lambda=1/3 fit Q76. With the constant term
  alone, or with a supplied value in the terminal register,
  these are actual whole-product programs with a fixed identity
  or specified five-cycle outcome. Issuance including dense
  check postprocessing takes bounded poly(N) work.

**First open step.** For the two specific sampling algorithms
above, include a protected evaluation of the last term b_m v
in (6), without disclosing v, with the whole batch comparison
given the original keys and t. It is enough to take no openings
and to retain a constant positive mean sign gain. Equivalently
for the smaller-key construction one can seek protected use
of z inside the repeated sums. These are alternative sufficient
steps, not assumed primitives. The comparison (7) concerns the
full preprocessed view only; appending a correlated key is not
postprocessing of that view. In particular a public execution
with v=0 proves (9), not the individual accuracy bound. Revealing
one prescribed coordinate per address gives an exact publicly
simulated answer there, but even p/r tends to zero as a fixed
power, not Q76's subpower gain. No unrestricted SC conclusion.
