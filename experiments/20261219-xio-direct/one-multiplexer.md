# Q239. A noisy binary selector, or two descriptions of a single output

21 December 2026 on 146675c with direct drafts.
[Q238](shared-dictionary-cycle.md), [terminal shears](
discovery-resume/terminal-shears.md), [frame completion](
discovery-resume/terminal-frame.md), [Q159](balanced-quotient.md).
**Conditional reduction at author scope.** Two sufficient targets
for the same goal. Neither is proposed as an assumption, and
neither whole-description guarantee has yet been obtained.

Comparison B: every fixed polynomial positive source bound,
n-wire NOT/CNOT/Toffoli, distinct wires, rightmost gate first,
N=2^n, bounded poly(N) generation, exact same-wire action
on every tape, one length Theta(N^(1-eps)), constant eps>0.
Negligible-in-N gap for the complete words given both equivalent
inputs including unequal lengths, nonuniform poly(N) tests
and poly(N) fresh calls. This note uses no additional hardness
premise. Keep Q238's conditional higher transfers separate.

## 1. One common random matrix and a noisy selector

Use Q238 dimensions. Here d=3a=3M/W, J is an iid fair M by d
matrix, C=2^100, delta=2^(-floor(b/8)), and

    tau=2 delta (1-delta).

Per slot draw three **independent** uniform d-vectors s,p,q
and an iid rate-tau M-vector E. The M addresses are the
rows x of J, with their original indexing. Evaluate

    select(t,l,r) = l + t (l+r)
    Y(x) = select(x s, x p, x q) + E(x).                       (239.1)

All products in this display are binary. There are l0=T^2
slots. The printer receives J, all Y and all triples, except
for the usual zero replacement at one slot in Delete. Real
does not know the designation; Delete may know it and must
be bounded on arbitrary arguments. Compare the **whole**
publication given J, all Y, all actual triples, all E and
the designation. Use gap and probability of >M/T honest
errors at the designation each <=1/(128 C) under Q238
prices. No decisions are made on a restricted output test
such as one address or the majority answer alone.

Here is why this suffices.

* At a terminal vertex of Q238 use the four rectangular
  changes of coordinates of the shear proof, at widths
  a,a,a. Thus F=[A|B|D] becomes J=F O^(-1), and the
  embedded u,v0,w become x0,y0,z0 by multiplying by O.
  The original product plus linear term is exactly

      (J x0)(J y0) + J z0.

  There is one O per vertex, not one per slot or one
  across vertices. For a single group, with failure
  charge <=2*2^(l0-a)+2^(3l0-a) per side, the three
  transformed arrays can be taken iid fair independent
  of J in the comparison. Specifically the initial
  first two coefficient arrays must both have rank l0,
  and the updated third block row must have rank 3l0.
  On that event the proof postprocessor in (R3) of
  terminal shears samples the two first updates and the
  two second updates on their prescribed affine fibers.
  It sets F=J O and generates all other groups with the
  **same O** and fresh original triples, retaining all
  incident matrix and error aliases. It aborts to a
  fixed test value on failure. This gives equality of
  the good subprobability measures. There is no 3I-column
  rank claim, and the proof is for the whole vertex, not
  independent repetitions of the small comparison on a
  fixed matrix. In actual Delete, O is obtained just as
  in Real; the missing triple is not needed to form it.
* Set s=x0, p=z0 and q=z0+y0. This linear change is
  invertible on triples and preserves the zero marker.
  The selector gives the claimed product plus linear term.
  Alternatively use majority on the three arguments at
  z0, z0+x0 and z0+y0 since maj(z,z+x,z+y)=z+xy.
* Give the printer only the noisy answers, not the two
  original errors e0,e1. For the proof with all outside
  data, condition on E=e0+e1 independently per cell.
  At E=1 use a fair orientation of (1,0). At E=0 use
  (1,1) with probability delta^2/((1-delta)^2+delta^2)
  and (0,0) otherwise. This accounts for all aliases on
  completion at the parent. Rounding each such probability
  to n^2 binary places costs at most l0 M 2^(-n^2)
  per side; the honest base itself uses the two original
  dyadic draws. The cap coupling remains as in Q238.
  Thus both original error tapes are available in the
  outside comparison; the actual missing printer never
  gets even their parity at i.

In particular the displayed slack to Q238 suffices eventually.
The shear and noise changes are polynomial private work.
A prescribed column of J is one common global control at
its address. It is not necessary to issue O.

In fact **any fixed balanced nonlinear Boolean truth table
on three bits** may replace select. Its algebraic normal
form has no cubic term since its weight is four. The
polar form of the quadratic part is a nonzero alternating
form on three bits, hence has rank two: choose two vectors
whose pairing is one and a nonzero vector orthogonal to
both. In that basis the function is xy plus linear and
constant terms. The coefficient on the third bit must
be one, since xy plus affine terms on two bits has odd
weight. A linear substitution in that third bit removes
the other linear terms. A fixed output complement, if
needed, is applied also to the supplied answers before
the call and undone on reading. Thus invertible changes
on three independent vectors suffice without an all-ones
dictionary column. Affine truth tables are not covered.

## 2. A different target with one published row and no side bit

Instead of designing a joint printer directly, one may solve
the following single-row comparison. Use the same J and
set l0=T^2. Draw independent lists X0,X1, each of l0 pairs
of independent uniform d-vectors (u_i,v_i). Independently
draw a uniform d-vector z and two independent M-vectors E0,E1
of iid rate

    p_* = (1-(1-2 tau)^l0)/2.

Define

    B(X) = sum_i (J u_i)(J v_i),        R_i = B(Xi) + Ei,
    U = R_0 + R_1 + J z,               H = [ J | U ].

For any H define c_H(V) by choosing the first independent
columns, then the first independent rows on those columns,
interpolating V there, and zeroing the other coefficients.
The map P_H(V)=V+H c_H(V) is linear, kills every column of H
and is total also at deficient rank. In particular

    P_H(R_0)=P_H(R_1).

Give a positive printer exactly (J,U,Xi,Ei), with no side
bit, no z and no other list. Compare its two publications
given the **entire** joint trial, including both lists and
both errors. Its read should approximate the common value
above. Require absolute Boolean gap and probability on
side zero of more than M/T errors each <=1/(256 C), and
bounded total generation. All group controls must be common
functions of J,U (or declared shared public independent
coins). Charge every other issued bit and operation at
the row-specific Q238 price, not one private M-bit control
per row. Each row invocation uses independent private coins.
Known J and U may be used in rendering.

Here is the whole-group transformation. Use the invertible
selector coordinates of Section 1 in product form. Take
the actual l0 packets, l0-1 independent extra packets in
a first pool and one more in a second pool. Each consists
of u,v,w and E, giving answer (Ju)(Jv)+Jw+E. At any
available slot E is obtained directly by adding the supplied
answer to its known product and linear term, not by using
an error tape from outside. Compute U0 as the first pool
answer sum and U as the sum of all 2l0 answers. These are
two full controls per group. For every row use as its first
list the first pool and itself. At a missing row use the
other l0-1 actual slots,
plus the last extra packet. In particular no remaining
first list needs the missing triple.

Feed the chosen pairs and the XOR of their errors to the
printer. Put c_H(Y_i+U0) in the external row record
using the given answer, regardless of which list was
used. Add H c_H(Y_i+U0) and U0 to the read. Both list
sums project to P_H(Y_i+U0), so this restores Y_i up to
the printer's read errors. It works for zero or dependent
columns of H. The missing computation is total even if
the supplied Y_i is arbitrary. No unknown error is used.
The restoration costs O(d+1) global alternatives and
O(1) group occurrences up to polynomial factors.

For a fixed comparison row its first and second lists
are disjoint, independent given J and exhaust the data.
Generate all linear vectors uniformly subject to their
total XOR z, by assigning the last one from the others.
They are independent of all the pair and noise data.
Given a parity E_i per list and address, sample l0
rate-tau bits conditional on that parity. With h bits
remaining and required parity t use

    P_h(t)=(1+(-1)^t (1-2 tau)^h)/2,
    Pr(first=1 | t)=tau P_(h-1)(1-t)/P_h(t).

Both parities have positive probability at h>=1 for the
eventual parameters. At h=1 the bit is forced. All these
are rationals of polynomial bit length; rounding to n^2
fractional bits costs <=2 l0 M 2^(-n^2) per trial.
This gives every actual and auxiliary packet, its answer
and every needed tape in the common context, including
the other row prints on their still-genuine first lists.
Only the comparison row changes. Canonical verification,
flagging and exact correction are performed at Q238.
There is no multiplier l0 on the single-row comparison.

## 3. Boundary and first gap

The new single-row object is a sum of l0 paired products,
not an arbitrary truth table. A clear side can even omit
E_i in the evaluation of R_i if it retains the exact pivot
coefficients of R_i. This changes the read by E_i, **not**
P_H(E_i). Indeed B(Xi)+H c_H(R_i)=P_H(R_i)+Ei.
Its expected error fraction is p_*<=2 l0 delta; Markov
bounds the overflow probability by 2 T l0 delta=o(1).
The explicit clear read costs O(l0 d+d) global alternatives
and a constant number of U uses up to polynomial factors,
within budget since W>=T^1024. This is a utility bound
only. A positive method of comparing the complete records
remains necessary. The two targets above are alternatives,
not two further premises of a security theorem.

## 4. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_one_multiplexer.py

[Results](one-multiplexer-results.json). The GL(3,2) change
and output complement cover all 56 balanced nonlinear truth
tables exactly six times. The three-address calculation checks
432128 restorations with arbitrary prelinear sums, including
zero U and dependent H. The exact conditional noise probabilities
reassemble the product law in 834 strings over three rates.
[Internal review](constructive-resume/q239-audit.md) confirms the
two conditional reductions and the need for the exact pivot.
See the [canonical paired representation](alternating-side.md)
for a way of removing all ordered-basis choices within one
input. It does not identify the two complementary inputs.
