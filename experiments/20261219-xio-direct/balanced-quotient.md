# Q159. One balanced quotient of two independent factor lists

21 December 2026, 146675c with the direct drafts.
[Contract](plan.md), [bilinear bottom](constructive-resume/bilinear-bottom.md)
(4), (5), [enlarged use](constructive-resume/enlarged-replay.md),
[two holes](constructive-resume/report.md). **Proved reduction,
not a B construction.** In particular no security property of a
factor list is an assumption. Section 2 is a task for an algorithm.

The input to the remaining publication problem can be **one**
of two identically distributed lists. No index of a designated row,
collection of companion keys, graph of edge tapes, convention for
which side was handed over, or separate recipe for the two sides is
necessary. The reader need only return a value modulo a public
linear space. Two common controls per group restore the orientation.
The proof of reduction uses both inputs as side information throughout
the comparison. This is a more demanding secrecy interface than a
comparison that withholds the lists.

## 1. Parameters and interface

B as in the contract: for each fixed polynomial source length bound,
N=2^n, rightmost gate first, positive NOT, CNOT and Toffoli with
distinct wires, n wires, exact same permutation on all bounded tapes,
poly(N) generation, fixed length Theta(N^(1-eps)), constant eps>0.
Negligible gap in N on full words, given both equivalent spellings
(including unequal lengths), nonuniform poly(N) tests and poly(N)
fresh calls. This is not a uniform bridge law.

Use the homogeneous alternative of bilinear bottom; no inherited
dictionary. At scalar width n/4<=h<=n-3 use

    a=floor(h/2), b=h-a, I=2^a, J=2^b, M=E L=2^(b+o(n)),
    S=2^floor(b/2), W=2^floor(b/64), k=2^(2 floor(b/20)),
    v=floor(b/65536), T=2^v, r=T^3, g=T^2, delta=1/sqrt(k).

E,L and the two powers-of-two grids are exactly those of Sections 1
and 3 there. M/S columns on the S-axis grid, M/W^2 tiles of size
W by W on the other grid. Use the ranks R1,R2 in (5) there:
R1=k^2+(K-1+2(m0-1))k, R2=(14+K-1+2(m0-1))n with
K=2^(2 ceil(log2(log2(n+4)))+1)-1 and m0=ceil(log2(12n)).
Work eventually at large n. All arithmetic below is binary.

A genuine single row packet w contains independent uniform arguments
for (4), two independent uniform k-bit vectors and two independent
length-M error strings (before capping, iid at rate delta). Its
value V(w) is (5): the sum of the two kinds of matrix products,
the two linear contributions and the two errors with their prescribed
tile caps. Concatenate the two independent public bottom matrices
as D of size M by 2k. All packets in an enlarged call share D and
are independent conditional on it. Put C=2^100, the constant for
the seven-vertex cycle, not the earlier local-generator constant.

Use a group of T actual rows. There are g such groups per subbank.
For **each group** sample T-1 independent extra packets and one
more independent extra packet, all on the same D. Form

    U0 = sum of the values of the first T-1 extra packets,
    U1 = sum of all T actual values plus the last extra value,
    U  = U0 + U1.                                             (159.1)

Use U0,U as the two shared controls. For each actual i the following
are disjoint lists of T packets each:

    A_i = first T-1 extra packets and i,
    B_i = other T-1 actual packets and the last extra one.

Order by fixed positions; the labels are external to the packets.
For fixed i these are independent identical lists conditional on D.
Every packet of the group occurs exactly once. With V(A) denoting
the sum over a list, we have

    V(A_i) + V(B_i) = U,        V(A_i) + U0 = V(w_i).           (159.2)

The use of T-1, not T, common extra packets is material.

## 2. A smaller symmetric task

Here is the **uncapped** input law for a single call to a proposed
algorithm. It has no reference to the original circuit. Independently
sample two objects X0,X1. Each contains the following independent data:

* uniform left and right binary factors of inner dimension T R1
  on the large grid;
* on each tile, independent uniform left and right binary factors
  of inner dimension T R2;
* one M-bit string of independent bits of probability

      q = (1-(1-2 delta)^(2T))/2.                              (159.3)

Write F(X) for the sum of the large-grid product, the tile products
and that string. This is an evaluated table, **not** its description.
Take independent uniform D as above and an independent uniform 2k-bit
vector z. Put

    U = F(X0) + F(X1) + D z,
    H = [D | U],     P_H(v) = v + H c_H(v).                    (159.4)

Here c_H is the fixed linear pivot section: keep the first independent
columns, use the first independent rows on them to interpolate v
there, and put zero in every dependent coordinate. Thus P_H kills
im H and is identity on the kernel of c_H. It covers zero, repeated
and dependent columns without any full-rank event.

**Wanted:** a bounded positive polynomial-time issuer K(D,U,X),
with a fixed common program format, that reads P_H(F(X)). Compare
the entire literal issuance on X0 with that on X1 given
D,U,z,X0,X1. The issuer receives neither z nor the other X and has
no side bit. The two requested readings coincide because

    F(X0) + F(X1) = U + D z.

It is enough that each read fail on more than M/T addresses with
probability <=1/(512 C) and that the nonuniform Boolean gap on
the full issuance at all enlarged polynomial sizes be <=1/(128 C).
Use worst-case bounded time and format even off distribution.
These constant targets, not a new indistinguishability hypothesis,
are what remains to be constructed and proved. Alternatively use
a routine that privately returns any representative of the right
coset **together with the necessary conversion** to a normalized
read; all issued conversion data count in the comparison. Just
having an unknown representative is not sufficient.

Use the five-state program interface of bilinear bottom Section 7:
at most poly(n) M/T global options in a fixed schedule, with
row-specific actions; at most poly(n) batch options shared per
group, on common public controls, including uses of U. Count all
ancillary strings and copies. In particular a separate M-bit
column control per actual row is *not* this interface.

## 3. Application if this task is met

At a genuine list concatenate the uniform factor pairs across the
T packets in the order of the list and XOR all 2T **given** error
strings. This computes X. Write z_j for the XOR of the T vector
pairs in list j (each pair concatenated as one 2k-vector). Without
the caps, the resulting X's are independent with exactly the law in
Section 2, by the parity bias formula for independent bits. The two
z_j are independent uniform, and (159.4) uses z=z_0+z_1.

Real issues independently for each i from the first list A_i.
Use the same routine for the designated row in Sim, from B_i.
Both obtain U0 and U by (159.1) from the answer tables, with
the supplied arbitrary answer at the designation in Sim. At all
other rows use the ordinary first list. These lists use **no**
packet of i. On either side set the external coefficient to

    c_i = c_H(V(w_i)+U0)

using only that row's answer and the common U0. Add H c_i and U0
to the read from K. The wanted normalized value is
P_H(V(w_i)+U0) for either list by (159.2), since D and U are
annihilated, so this gives precisely the right table up to the
issuer errors. In particular it would be incorrect to publish
the index of the selected list or to restore with the coefficients
of the list actually used. This identity holds for capped tapes
as well, by using their actual aggregate errors.

Privately compare the resulting table with V(w_i); print a
fixed-layout address list of at most M/T differences, or on
overflow an enabled clear read of the actual packet in Real.
Disable all unused fields canonically. On designation overflow
Sim uses dummy fields; all other rows are handled as in Real.
The procedure behaves in bounded time on any supplied table.
The same correction operation, with a dummy on overflow, is
postprocessing of the challenge string and supplied data.
Changing the genuine designated clear branch to this dummy
costs at most the genuine probability of overflow, not a sum
over all rows. Real itself is correct on every tape.

### Full side information

First compare with caps undone throughout the two lists. Given
both aggregated objects and z, the following algorithm generates
the rest of the data for the comparison, including the individual
**inputs** in the test. Split factor columns at their fixed
boundaries. For vector pairs sample all but one uniformly and
complete by XOR to z; this is uniform on the required fiber.
For error bits at an address in a list one has the **supplied**
parity b of 2T independent bits. To sample the first with h bits
remaining use weights

    (1-delta) p_(h-1)(b),   delta p_(h-1)(b+1),
    p_j(c) = (1+(-1)^c (1-2 delta)^j)/2.

Use the corresponding conditional probability, update the parity
and iterate, forcing the last bit. This is just conditional
generation from an explicit parity of fresh independent coins,
not a procedure receiving a noisy response. The formula follows
by conditioning on the first bit; all denominators on actual
prefixes are positive. Exact rational arithmetic has polynomial
bit length. To model bounded fair draws, round each conditional
probability down to a multiple of 2^(-n^2); the sum of errors
is at most 4TM 2^(-n^2). The absolute gap loss for two laws is
at most twice this quantity. This argument also allows retaining
each original independent coin in the packet when the bit was
drawn by comparing a uniform dyadic integer with a threshold:
sample that integer on its appropriate interval with the same
precision allowance. Alternatively define the packet to contain
the bits themselves, as in Section 1.

All other groups and subbanks are generated directly on D.
In particular U0, the other row issuances (including all dummy
and correction data), designated external coefficients and
the input to the joint test can be recreated before or after
receiving the one challenge program. Use fresh independent K
coins per row, not repeated random coins conditional on the
dummy list. The argument works at each fixed physical designation.
The proof does **not** condition an ordinary assumption on the
particular D. Both iid inputs, z and all additional data are in
this proof-only middle comparison. Nothing gives the algorithm
a second representation. To switch back to the capped law couple
the original coins. For either full procedure the chance that
any of the 4T strings of these two lists needs a cap is at most

    4T (M/W^2) (3 W^2 delta/(n+1))^(n+1) = 2^(-Omega(n^2)).

This accounts even for common controls and companion programs
affected by such a change. Other groups can keep their caps.
Hence the full Boolean gap is <=1/(128 C)+1/(512 C)+o(1),
eventually below 1/(16 C). The exact clear branch is already
accounted for. This supplies the interface of bilinear bottom
Section 4 with p=0 **if** Section 2 is achieved. There is no
loss of I/r, T or g on the proposed issuer gap.

### Price

The additional row arithmetic is an XOR of up to 2k global
controls selected by row bits, a single selected copy of U and
a copy of U0. Share the M-bit controls for each group at the
subbank price, with row flags. The extra global scans for
corrections and clear fallbacks cost poly(n)(M/T+Q+k+n M/W^2)
options, with Q=(S+M/S)R1+2(M/W)R2 from bilinear bottom. This
is poly(n) M/T; the controls total poly(n) g per subbank.
H, its pivot rows and all test computations can be processed at
issuance; the pivot matrices need not be printed. Taken with
the K interface the scalar price is at most

    2^o(n) [(I+J) M/T + (I/r)(r+J) g] <= 2^(h-v+o(n)).

This is conditional on the actual program accounting, not just
a count of private bits. The cycle, complete-graph, frame, array
and outer transfers in bilinear bottom Sections 5-7 are separate
dependencies, including the independent ordinary decision inputs
and the analytic shuffle calculation, not recertified here.
The same conditional exponents are xi=1/(4*65536) and
eps=xi/[144(8+xi)]. Only the final negligible gap could then
telescope over poly(N) fresh calls.

## 4. Preferred simplification: no large-grid products

The [last-cycle absorption](constructive-resume/absorbed-bottom.md)
with (D3) gives a cleaner input. Use its second parameter choice,
replace k at the bottom by k_b=2^(2 floor(b/8)), and delta by
1/sqrt(k_b). Leave T, W and the **upper** parameters alone.
Delete the entire large-grid term of X. The remaining law is

    F(X)[t,x,y] = sum_(j<=T R2) L[t,x,j] R[t,y,j] + e[t,x,y].

All factor bits are independent uniform, and e has the independent
distribution (159.3). Only a matrix of dimension M by 2k_b and
a single extra M-bit column U enter (159.4). The public comparison
comes with both X's and z; issuance still uses just one X and
neither z nor a side marker. All arguments in Sections 1-3 apply
literally after this deletion, with Q=2(M/W)R2 and the new linear
control count. In particular W^2 delta is exponentially small,
2k_b=o(M/T) and T R2=o(W). The distribution of e is independent
on the uncapped law, not conditional on passing every tile cap.

This step relies on the separate cycle proof in that note, not
on replacing a prescribed fixed public dictionary by a random
matrix in an ordinary premise. For the use here the important
facts are (i) each new vertex marginal has the stated iid data,
(ii) two nonneighbors see independent such data, and (iii) a
single designated change includes its inputs, so the outside
ports can be completed in the stopped terms. The two classes of
edges in (D1) have sizes 3 and 4: a nonneighbor pair meets at
most 2 and 3 of them respectively; at two exposed neighbors at
most one translated edge is seen from both ends. These checks do
not replace verification of the full signed recursion.

### Further freedom: local representatives

For a fixed address partition into at most M/T binary intervals
one may instead ask K to read P_H(F(X)) normalized *again* modulo
one fixed known vector on each interval, for example U restricted
there. Choose each local pivot by the same first-nonzero rule.
These extra pivot bits are common because P_H(F(X)) already
agrees. Restore each with an equality test on the address prefix,
its row bit and one common control (for U reuse the **one** group
read after combining the prefix tests). More generally apply
one projection killing H and the interval vectors at once. The
pivots for restoration now come from the supplied V(w_i)+U0,
not the particular representative. Sum the prefix bits and
multiply by U once; do not make a new M-bit control per interval.
An arbitrary separate vector at every interval is not free.

If U=0, if U belongs to im D, or if both aggregated tables are
equal, no orientation test or division is necessary. For T=1
the empty extra sum is zero but there is no batch saving. The
standalone rank notation does not make the error strings free:
they are explicit private data. A direct scan of the given
factors and the sparse string, with a pivot restoration, can
read the answer cheaply on capped inputs, but emitting those
individual factors does not supply the comparison in Section 2.

**First remaining step:** construct the one-input issuer for
this last normalized tile law with both the constant comparison
and error bounds. Neither symmetry of the two inputs nor the
existence of their common normalized table proves this. Nothing
here studies the hardness of a comparison or requires inferring
an edge tape or a factor from a response.
