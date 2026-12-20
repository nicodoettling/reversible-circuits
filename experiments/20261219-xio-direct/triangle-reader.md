# Q74. A product and two masks, with an average reading

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md). This version of [five ordinary streams](binary-route/frame-stream.md)
uses four streams, does not require bounded degree and allows only
a weak average signed gain, **but** asks for negligible comparison
gap. It is an alternative, not a simultaneous improvement in all
rates. No publisher is constructed here.

The new step is to correct a record by the parity of the edges
of a triangle on three public streams. At every vertex of the
**publication** cycle, including all three correction terms,
the two product inputs have independent ordinary keys. In the
accuracy argument the triangle supplies an iid fair correction.
A product of noisy answers then reads a single bit of an entire
record, even when individual responses can depend arbitrarily
on the other bits of their columns.

## 1. Four independent streams

Use [Q73](paired-probes.md) dimensions through M, including
0<delta<=1 and delta>=2^(-o(n)). All arithmetic in streams and
matrices is binary. Let R be an ordinary M-bit generator with
a complement bit: from any ordinary R0 use

    R(r,c) = R0(r) + c 1,           bar(r,c)=(r,c+1).

It has the ordinary gap eta of R0 as an upper bound, since this
postprocessing preserves a uniform column. Take the four-stream
function

    H(x,y,z,w) = R(x) R(y) + R(z) + R(w).                       (74.1)

Products are coordinatewise. Let P be any fresh independent binary
pad generator with ordinary gap eps, e.g. R itself or H (use one
of its pads). The two ordinary gaps must be negligible in N at
enlarged nonuniform poly(N) size. There is no locality input.

Use O(W;s), Mkd(W;u) as in [Q72](five-labels.md) Section 1 with
the same one public column W, whole-product reader and packed
option cap M^(1-gamma) 2^o(n). Write A_m in {-1,1} for the sign
given by its fixed binary product test. Require

* independent uniform W and four independent uniform keys s:
  E A_m(O(W;s)) (-1)^H(s)_m >= delta averaged over uniform m
  and all coins;
* independent uniform s,u and W=H(s)+P(u): comparison of the
  full two sides given W,s,u, gap beta negligible in N. Use
  only the displayed operands inside each algorithm.

Equivalently one can ask for **one product and one pad** of a
particular ordinary generator G. Take G(a,b)=R(a)+R(b), and use
H'=G(x)G(y)+G(z) on three independent double keys. Apply the proof
below with G throughout in the product slots (complement by
toggling the first component), and use the two R slots of z on
the edges. G has the ordinary bound by one summand. In this
alternative even P=G is allowed. This is not a reduction to a
one-pad challenge for every prescribed generator.

For each m let g_m be its ordinary gain. Estimate all g_m from
the same sample of independent ordinary experiments and choose
D as in Q73 Section 2. Except with probability <=2 M exp(-100 n^2),
|D|>=delta M/8 and g_m>=delta/4 on D. The proof there applies
with range two. Let

    F_m(y) = E A_m(Mkd(y+P(u);u)),
    theta_m = E_y F_m(y) (-1)^y_m,             y uniform.

Program W with a fresh pad, switch, then replace one of the
additive R streams of H by a uniform column using only the table.
The same bounded statistic gives

    theta_m >= g_m - 2 (eps + beta + eta) >= delta/8

on a good D for large n. No correctness promise on a fixed
marked input or shifted key is used.

## 2. A record with no repeated operand in a product

For the public b-bit column names use b independent R streams
across M positions, shared for all rows, with seeds u_t. Use the
first occurrence in D of every desired name, with dummy on absence.
The probability of missing a name on a good D is <=b eta +
J exp(-32 n^2) by replacement of the name streams **only** for
this coverage event. Keep the actual names and their seeds
throughout the publication proof. Use all M addresses.

Use the same T>=2 schedule of five-state permutation matrices
P_l(c) as Q73 Section 3, with c the public digit t read at that
layer and identical choices for row constants. Products have the
rightmost letter first. In each row make T boundaries, repeating
zero at T. Each has L=ceil(2^50 n^2) independent candidates. Each
candidate has two 5 by 5 matrices U,V with **all** entries fresh
independent R streams in this row. For each boundary and candidate
make the record matrix

    U^t V.

Here and below superscript t on a matrix is transpose. For each
layer l, both c, and every pair of candidates at boundaries l and
l-1 respectively, make the record matrix

    U_l^t P_l(c) V_(l-1) + (R(u_t)+c) B_(l,c,pair).             (74.2)

Every entry of every B matrix is a fresh independent R stream
in this row. Draw every U,V entry seed independently, without
rejecting accidental collisions. Each scalar record is
a sum of exactly five or six products of independent-key streams.
The first five use just the one nonzero entry per permutation
row, or the diagonal for a Gram. The sixth uses u_t or bar(u_t).
Product *positions* are public; their operand choices need not be.

At each address use the first candidate with U^t V=I at each
boundary. In particular V U^t=I. Read (74.2) at the active c.
The resulting product is conjugate to the original by the
selected boundary-zero matrix. Test for nonidentity, with fixed
default on failure. In the independent uniform table law, missing
a candidate costs <=exp(-n^2) per address and boundary by the
event U=V=I. In that law, for equivalent products choose
Q_l=P'_l Q_(l-1) P_l^(-1), Q_0=Q_T=I separately at each address
using the active letters. Replace every candidate there by
(Q_l U, Q_l V). These are permutation matrices Q_l, so Grams
and all active records stay fixed. Inactive records are independent
uniform conditional on the candidates by their unique B entries.
This proves equality of the joint ideal record laws for the two
sources, without selecting or revealing any frame keys.

## 3. A public triangle on a private cycle

Let F=25 T (L+2 L^2) count scalar records. For each one use

    K=ceil(256 n^2 (8/delta)^18)

independent trials. For one trial take three fresh public R streams
a,b,c, shared across all rows at this index. Append the products
ab,bc,ca to each row's list of terms for the record. These three
contribute

    C = ab + bc + ca.

Make a cycle of the resulting v=8 or 9 products. At each vertex
use that term's two operands as the first two keys of (74.1)
and the two incident edge keys as the last two. Every edge key is
fresh private independent in this row and trial. Issue O at each
vertex with its own uniform W and bank, shared across rows but
independent across vertices, trials and records. At m output the
majority sign over trials of

    (-1)^C_m prod_(i=1..v) A_(i,m),                              (74.3)

where i indexes these calls. Output +1 on ties, meaning bit zero.
Only C as a table is needed by the decoder, not the public seeds.

For one fixed row program all columns using fresh independent
P pads and switch all its calls to Mkd. Each call individually
has the required independent key law. The programming reduction
knows all ordinary operands. For a switch embed the supplied
product keys in their two seed variables and use the two supplied
edge seeds at both ends of those edges. If the first operand
is a complemented name, invert the complement. If it is a
triangle edge, fill the two specified public streams and choose
the third independently. Regenerate all remaining reuses,
including the name map, choice of representatives, C and other
rows' publications from the same W and bank coins. This samples
the correct context, not a product approximation to that context.
The estimates defining D are independent of all these choices.

After the switches replace the edge streams in each cycle by
independent fair tables. Only their two values in the programmed
H columns are needed. Conditional on the original terms, each
cycle is now a **uniform split** into v columns subject to their
XOR being the record plus C. Indeed the kernel of the incidence
map consists of the common constant on every edge, and every
image has even parity. This law depends on the record but no
individual summand. It also holds jointly across trials by
independent edges. Keep the public triangle and names unchanged
for privacy. Replace the private U,V,B entries by independent
fair streams and use the ideal record coupling from Section 2.
This step uses the joint law of record values and the splits,
not later recovery success. Other rows see the same programmed
columns and their own unaffected materials. A safe one-side
cost for one row is

    a_* = 9 F K (eps + beta + eta)
          + (50 T L + 50 T L^2) eta.

Thus the raw description gap is <=2 I a_*. No compiler needs to
issue any programmed column or reveal even a single edge key.

## 4. Why the sign estimates a single address

For the event of wrong answers on a fixed row make those same
changes at cost a_*, ignoring the other rows. **Only here** replace
the three public triangle streams per trial by iid tables at cost
<=3 F K eta. The test sees the corrected parity C but does not need
their seeds. Each C is now iid fair: simultaneously complementing
three independent bits toggles their triangle parity. At a fixed
record let Z denote its true whole table. Conditional on the true
frames, branch pads, names and retained set D, the v split
columns Y_i are now mutually independent uniform tables, with
C=Z+sum_i Y_i. This follows by
first sampling uniform C and then its prescribed uniform split.
Different trials are independent under this conditioning.

The marked answers use independent pad keys and bank and private
coins given the split columns. Their conditional means are F_m(Y_i).
Consequently the mean of (74.3) at **any fixed** m in a good D is

    E [ (-1)^Z_m prod_i ((-1)^Y_(i,m) F_m(Y_i)) ]
       = (-1)^Z_m theta_m^v.

No collision or higher moment bound on a nonlocal reader is
required. The sign is correct with margin >=(delta/8)^9.
Hoeffding gives wrong sign or tie probability <=exp(-128 n^2).
Including all honest endpoint errors by union bounds gives

    rho <= 2 M exp(-100 n^2) + b eta + J exp(-32 n^2)
           + I [ a_* + 3 F K eta + M T exp(-n^2)
                 + F M exp(-128 n^2) ].

The hybridized test checks only the actual final answer against
the known source. The probability of missing a candidate and the
conditional estimates for the true record bits are used inside
the final ideal calculation, not supplied to that test.

Use the same verification, finite conventions, packing, fixed
padding and transfers as Q73 Section 6, with the three-product
correction table precomposed like every other public column.
Counts of K, selection from L and balanced products have depth
O(log(K L T+2))=o(n). All loops, estimates and generation take
bounded poly(N) resources. This gives SC at any xi<gamma/2
with gap <=2 I a_*+2 rho. The remaining inner and outer terms
are separate, as in Q72; the permitted input lengths, whole-word
comparison with both sources, nonuniform sizes and fresh calls
are unchanged. This does **not** realize O or Mkd. A comparison
only for independent W, or a program disclosing its four seeds,
would not supply the stated programmed comparison.
