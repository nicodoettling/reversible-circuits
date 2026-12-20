# A one-bit common column and binary key digits for Plain

2026-12-20. **Keep, conditional reduction.** This is a sufficient
algorithmic step for [Q18](../plain-linear.md), not a solution of
the remaining issuer problem or an assumption. No external premise
is used here. The target is December B, whole lists, not a uniform
word law. See also [phase.md](phase.md) for a different proposed
weakening with an average over matrices and rows.

The public column of the smaller task has **one bit per row**.
There is a single modulus and a single comparison law, with two
independent uniform binary strings for the keys and **no error
variable**. The requested output is one bit. Accuracy is only a
first moment over the keys and issuer coins, averaged also over
the private control bit. This version needs that moment for most
public inputs at each row, not just on global average.

## 1. Sufficient task

Use the large branch and parameters of [Q17](../rectangle.md) and
Q18: N=2^n, L=2^(m/2), D=2^floor(m/1024), h in [n/4,n],
m=2 floor(ceil(h/2)/(2^21(d+1))) for fixed d. Put

    k=2n^4+1,  q=2^k,  J=2^(n^4+7n^2),  J'=2^(n^4+8n^2).

Write e(x)=exp(2 pi i x) and B(x)=1[x mod 1 in [1/4,3/4)].
All matrix operations on residues use Z/qZ. Let V be the residue
column formed by packing Dk binary digits in blocks of k. Thus for
row i the phase x_i(V)=A_i V/q mod 1 is the sum of those **bits**
times the publicly shifted entries (2^j A_ih mod q)/q. No independent
law of these shifted entries is claimed.

Seek a bounded poly(N) issuer on public A of shape L by D, b of L
bits, private digits V and a bit c. Use <= L^(1-gamma) one-bit A5
instructions for some fixed gamma>0, with the fixed Q18 schedule
on the address, A_i and b_i. Interpret its answer at i as F=+1
or -1 by normalizing the entire product (identity for bit zero,
the prescribed 5-cycle for one; use a fixed default otherwise).
The reader can enforce this normalization. Compare **all choices**.

* Draw A,V0,V1 independently uniformly and set
  b_i=B(x_i(V0)-x_i(V1)). Retain A,b,V0,V1. Require negligible
  gap beta for the complete publications on (V0,0) and (V1,1)
  at the enlarged nonuniform sizes. Both are positive calls.
* On independent uniform A,b require for each fixed i, except with
  probability nu negligible in N over A,b,

      alpha_i(A,b) =
        E_{V,c,tape} F (-1)^(c b_i) cos(2 pi x_i(V)) >= tau.       (P1)

  Here V,c are independent uniform, and tau=n^(-k0) for some
  fixed nonnegative integer k0. No condition on the sine moment
  or either separate value of c is needed.

The claim is that such an issuer suffices for Plain. The issuer
does not get both keys at issuance, and the two laws of b in this
specification are used separately.

## 2. Positive calls and reconstruction

On (A,y,u,a) of Q18 let T=k-log2 J'. For each t=0,...,T set w=2^t.
Make n^2 independent trials at that level. In one trial take uniform
sigma in (Z/qZ)^D and put

    Y=w y+A sigma,       b_i=B(Y_i/q),       v=w u-a sigma.

For each s in {0,1}, eta in {-1,1}, use H=n^(2k0+4) independent
calls with fresh uniform rho and fresh tapes on

    (A,b, V=rho+eta v, c=a XOR s).

The masks sigma,rho can be made public. Do not separately release
b, v, V, c or a. At i use the first trial satisfying

    dist(Y_i/q,b_i/2) <= 1/128,                                    (P2)

where dist is circular distance in turns. Use a fixed default if
none. For that trial average the following complex quantities over
all four groups and their copies:

    (-1)^(s b_i) F e(-eta x_i(rho)).                               (P3)

For fixed operands and sigma, V is uniform by translation. Put
chi_c=E_{V,tape} F (-1)^(c b_i) e(x_i(V)) at this A,b,i. Since
x_i(rho)=x_i(V)-eta x_i(v), the mean in (P3) is

    e(x_i(v)+a b_i/2) times
       conjugate(chi_c) for eta=+1, or chi_c for eta=-1.

Averaging eta and s gives exactly alpha_i(A,b) times that phase.
The sign factor in (P3) is public; no sign depending on a is used.
The phase differs from w(A_i u+a y_i)/q by at most 1/128 on (P2).

On honest independent A,y, each A,b is uniform: conditional on
A,sigma, w y_i is uniform on the multiples of w and a translated
half interval contains exactly half of them. Thus union bound (P1)
**before** selecting any trial. For any row of A with an odd entry,
Y_i is uniform over sigma conditional on A,y, giving (P2) with
probability at least 1/32 independently by trial. The exceptional
probability of a row without an odd entry is 2^(-D).

Conditional on the data through sigma the copies in (P3) are
independent and bounded by one. The bounded-variable exponential
bound on the two coordinates gives failure exp(-Omega(n^4)) for
complex error tau/1024, with fixed constant factors understood.
The numerical implementation below lets us read the phase to
within 1/32 of its true direction when alpha_i>=tau. Consequently
the estimates h_t of w(A_i u+a y_i)/q have circular error <1/16
simultaneously, except with probability at most

    L 2^(-D) + L(T+1) [ n^2 nu + exp(-n^2/32)
                                  + n^2 exp(-Omega(n^4)) ].

This is negligible in N. The union needs no independence across
rows or levels.

For X=(A_i u+a y_i)/q in turns write h_t=2^t X-k_t+err_t with
integer k_t and |err_t|<1/16. Then

    d_t=round(2h_t-h_(t+1))=k_(t+1)-2k_t.

Output in residues modulo q the sum

    J' h_T + sum_{0<=t<T} (q/2^(t+1)) d_t.

It telescopes to qX-q k_0+J' err_T. Using a 256-point dyadic grid
makes the displayed sum integral for large n. No serial chain of
round-and-update operations is needed. The sign of a wrap follows
from the formula even at X=0 or across the cut at one.

## 3. Complete publication comparison

Telescope the 4H n^2(T+1) calls in a fixed order. Keep the original
Q18 context and all public masks. In an individual change the two
keys, indexed by **their own** control zero and one, obey

    V0-V1 = h (w theta*+sigma),      h=(-1)^s eta.

Here theta* is as in (18.2); s=1 reverses the order. The pair is
independent uniform given A and the original Q18 context, by the
two independent translations using sigma and rho. For this one
call the comparison column required in Section 1 is

    B(h A_i(w theta*+sigma)/q).

This equals the actual b_i except near the two quarter boundaries:
B(-x)=B(x) off them and |w e*_i|/q<=J/(2J'). At an odd row the
unperturbed argument is uniform over sigma. Including endpoint
ties, a union bound for any mismatch costs at most

    b_err = L (2^(-D)+2 J/J'+4/q).

For clarity, given the bit comparison context, sample the original
theta*,u,e* independently as in Q18, compute y, and set

    sigma = h(V0-V1)-w theta*,
    rho   = V_s-eta w u.

These are exactly the mask laws by the preceding bijection. Use
the actual Y,b for every other call in that trial, all other
public masks and all reader computations. Generate other calls
on their respective hybrid sides with ordinary fresh tapes. The
challenge program alone comes from the bit comparison. On matching
columns this is the desired embedding on both sides; no condition
on a rare event is used. Even retaining both Q18 keys and e*, the
complete gap is at most

    4H n^2(T+1) (beta + 2 b_err).

There is no multiplication of the original error by a random
large mask and no division by a probability. The resulting gap
is negligible in N.

## 4. Printed price and precision

Use a 256-point unit circle grid; maximize the dot product with
the estimated vector, breaking ties in a fixed order. With exact
mean of length >=tau, the best grid point beats every point at
distance >=1/32 by at least

    tau (cos(2 pi/512)-cos(2 pi/32)) > tau/64.

Allow total dot-product error <tau/256 per candidate. This covers
the above sampling tolerance and, for example, phasor errors
<=tau/4096 in Euclidean norm for both inputs and grid constants.
Use O(log n) leading phase bits with a sufficiently large additive
constant and dyadic coordinate tables; the angular change is at
most 2 pi times the truncation. Constants can be computed by the
convergent arctangent series for pi/4 with polynomially many terms
at this precision and Taylor series on a bounded interval. Keep
dyadic sums/products exact with polynomial bit counts, comparing
sums without division. These fixed tables have polynomial size in n.

One subtlety is the price of the derived bit b_i. Compile each
short program **twice**, setting that one input to zero and one
respectively. Normalize the resulting products and select by the
computed b_i **once**, not once per instruction. Normalization of
an arbitrary A5 product costs a constant factor: for each possible
group value test equality by a fixed group word with constants
in the product and its inverse. To see existence, for a target
g and competitor h the word X h^(-1) is one at h and nonidentity
at g. Merge such words by commutators after conjugation so that
the two nonidentities at g do not commute. Such a conjugate exists
since a nonidentity's conjugates generate A5 by simplicity and
its center is trivial. Conjugates and inverses of the final word
then produce the prescribed cycle at g, keeping identity elsewhere.
All choices are constant-sized and independent of operands.

The mask products A_i sigma and A_i rho use the [Q10](../point-slot.md)
depth bound 64 log2(D+2)+O(log n) by carry-save summation and prefix
carries. Their expanded cost is poly(n) L^(1/4). All subsequent
grid, trial selection (parallel first-live predicates), signed
sums, and bit extraction have fan-in-two depth O(log n). This uses
carry-save trees for polynomially many summands and balanced
comparisons, with polynomially many parallel branches. Whole-product
commutators above the base programs thus give total price

    poly(n) ( L^(1-gamma) + L^(1/4) ).

Private constants and public masks can be hardwired at fixed slots.
The variable schedule for each bit is fixed across all calls and
all tapes, using only row address and actual A_i,y_i bits. Both
permutation choices are covered by the comparison via deterministic
postprocessing. Failure tapes still give legal products, rightmost
acts first. All work is bounded poly(N), with Q17's finite cutoff
convention. This leaves any fixed saving below min(gamma,3/4).

**First open step:** actually construct the short one-bit issuer
of Section 1 with its complete comparison and (P1). The small
coefficients here are digits of known inputs, not an algorithm
for obtaining a representation from a public matrix. No premise
or conclusion about such a task is used.
