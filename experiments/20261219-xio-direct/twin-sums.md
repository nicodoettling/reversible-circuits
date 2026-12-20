# Q77. Two independent keys for one list of small modular sums

20 December 2026. **Author proof of a conditional reduction** for
[December B](plan.md). This takes the iid batch problem of
[Q76](independent-batches.md) to a single Boolean reader with
poly(n) private bits and an array of public queries. The private
strings in the comparison are within 2^(-n^2) in total variation
of independent uniform strings, before
conditioning on the queries. At every query their two modular
sums are very close **in turns**, not merely in the same half
circle. Coefficients need O(log n) bits, and the half-circle test
has a constant margin. There is no simulator in the reader task.

The construction below supplies both otherwise equivalent input
formats, the switch from comparison to simulation, and an exact
short evaluator with **no** privacy guarantee for its literal
description. It does not construct the required private reader.
In particular, this is not obtained by assuming security of a
decryption program with its key in the clear.

## 1. Task and conclusions

Keep the parameters of Q76. Use the ordinary array of [A](binary-route/array.md)
Section 2, restricted to the first M padded addresses, for R. Call
its ordinary gap eta, bounded in (A1); its seed has poly(n) bits,
sampling uses bounded fair bits, and the addressed bit has a
uniform poly(n)-size fan-in-two circuit of depth O(log^2 n).
Use the same black-box ordinary LWE term of A, with all enlarged
nonuniform bounds as there. Take

    d=n^C, C>=3 fixed,   ell=2 ceil(n^4/2),  Q=2^ell,
    k=2 d ell + n^2,     p=2^ceil(log2(256 (k+2))).

At each slot i and address m the public query consists of
c_(i,m) and k entries a_(i,m,l) in Z/p. For one private
z in {0,1}^k use the test

    V_z(i,m) = c_(i,m) + sum_l a_(i,m,l) z_l      mod p,
    B_z(i,m) = 1[ V_z(i,m) >= p/2 ].                             (77.1)

Use the canonical residue. The public data may include the
fixed evaluation layout and constants in Section 3, making it
easy to read queries without printing the whole matrix. The
publisher is given just these data and **one** z. Print a joint
batch with the packed price and option conventions of Q76
Section 1. Only a fixed sign of each program's five-state
product is read. In particular public query tables cannot be
used as free row-dependent gates. Ask for the following algorithm.

* In the **ordinary** law of Section 4, using z0, require mean
  response sign times (-1)^B_z0 at a uniform slot and uniform
  address >=delta, averaged over everything, delta>=2^(-o(n))
  with Q76's explicit convention. Requiring exact evaluation
  on all well-separated queries is sufficient but not necessary.
* In the **mixed** law of Section 4 require comparison gap
  beta negligible in N at enlarged nonuniform poly(N) size,
  between the complete publications on z0 and z1. Supply the
  full generation context to the observer: all queries, both
  keys, all input strings, slot, public fields, even the coins
  preparing those data. Not the publisher's private coins.
  For both keys, V_z/p is within 1/64 of 1/4 or 3/4 at **all**
  entries and the chosen center agrees, so this is strictly
  inside the high-bit regions. There is no noisy predicate
  correctness convention here.

This one comparison suffices. For example, an algorithm working
for **every** fixed pair and public data with the stated center
condition and price, with pointwise utility, would work. We do
not require a proof for every such pair, nor is the public
matrix independent of the two keys in the mixed law.

## 2. A small public evaluation calculation

We include the matrix construction so that no functional
encryption theorem is needed. The method is the binary
decomposition and approximate eigenvector calculation of
[Gentry, Sahai and Waters, Sections 3.3-3.4](https://courses.csail.mit.edu/6.857/2021/files/Gentry-Sahai-Waters13.pdf)
in rectangular, transposed form. The following bounds and
ordinary comparison are derived directly. This is a private
encoding step; there is no public encryption key.

Work modulo Q. Let D=(d+1)ell, and G the (d+1)-by-D matrix
whose block j consists of 2^a e_j, 0<=a<ell, for each unit
column e_j. Expand the entries of any such matrix B into
binary digits vertically, giving a D-by-D matrix Bits(B)
such that G Bits(B)=B. With one independent uniform secret
s in (Z/Q)^d let h=(-s^t,1). To encode a bit x choose fresh
uniform d-by-D A0 and a row e of D independent box errors,
width B0=2^(n^2) centered as in A. Use

    C_x = [ A0 ; s^t A0 + e ] + x G.

Thus h C_x = x h G + e. All input bits of **all r slots** in
one copy are encoded under the same s, with independent columns.
For a public bit use x G with zero error. For NAND use

    C_new = G - C_x Bits(C_y).

Indeed h C_new = (1-xy) h G - x e_y - e_x Bits(C_y).
A circuit of logical depth L has error bounded in absolute
integer lift by B0 (D+1)^L. Fanout does not multiply this
bound beyond what the depth recurrence charges. Use just the
last column (the most significant power of the last block) of
the result. If it is (a,b), upper d entries a, last b, then

    b - s^t a = (Q/2) output + small error    mod Q.               (77.2)

All computations of matrices on the right of the definition
of C_new are public. Only constructing the inputs and the
analysis of (77.2) use s.

**Unused copy.** Let u be the seed length of R and
L0=r(4u+1)D. When neither s nor any other private data using
s is needed by the observing computation, all input matrices
can be changed from any one known batch of strings to another
at cost <=2 E(L0), with E from A Section 2. Condition on
the strings and all independent context. Use the ordinary
uniform-secret box comparison for the concatenated matrix
once each way, adding the chosen shifts by G. The intermediate
uniform matrix law is invariant under these shifts. Recompute
all gate calculations, rounding, published hints and reader
coins from these inputs. L0 is polynomial in N. This does
**not** change an encoding under a secret given to the test.
In particular the extra mixed-law context supplied for the
reader comparison is not part of this unused-copy change.

## 3. From two copies to one public query formula

Write s_i for Q76's four-seed payload of slot i, not a matrix
secret. Use H from Q76, and a single M-bit public W, with
the Boolean row function

    f_m(s_i,e_i) = H(s_i)_m + e_i W_m       over F2.              (77.3)

Prepare two copies with independent uniform matrix secrets
s^(0),s^(1), independently encoding the appropriate payloads
and mode bits as specified below. Use the same public W.
Evaluate (77.3) using Section 2; whether a mode is on or off
is encoded, not a choice between different public circuits.
The logical NAND depth is O(log^2 n) uniformly before matrix
evaluation. Thus B0 (D+1)^L/Q < 1/512 eventually. In particular
this bound costs no probability of a decoding error, including
for the doubling and parity operations implemented by NAND.

At each output (i,m) the two resulting columns are (a0,b0),
(a1,b1). Write X0,X1 for the little-endian bit decompositions
of the matrix secrets (d ell bits each). Draw n^2 independent
dummy bits w, replacing the all-zero string by the first
unit vector. Let j be the first 1 of w. Take private vectors
before translation

    v0=(X0, 0, 0),          v1=(0, X1, w).

Form one public modular affine form over Z/Q on k input bits:

* constant b0+Q/4;
* coefficients -2^t a0_l and -2^t a1_l on bit t of coordinates
  l in the first two blocks respectively;
* coefficient b1-b0 on dummy bit j, zero elsewhere in that block.

At v0 and v1 it gives respectively the two values (77.2)
translated by Q/4. Compute **all** public coefficients from
the two public evaluated columns, not from either secret.
Independently draw a fair k-bit string t0. Precompose the
form with bitwise XOR by t0: at a toggled coordinate add
the old coefficient to the constant and negate that coefficient.
The two inputs are now z0=v0 XOR t0 and z1=v1 XOR t0. This
uses no private secret from the other copy when preparing
the indicated input. If w were completely uniform then
v0 XOR v1=(X0,X1,w) would be uniform, independent of z0 and
z1 would be uniform independent of z0. With the actual forced
nonzero w the joint marginal of the pair is within 2^(-n^2)
of independent uniform. Each individual key remains exactly
uniform. **No such independence is used conditional on the
public data.** The forced choice ensures every tape defines
a legal query.

Replace each coefficient and constant individually by its
leading log2 p bits, i.e. round downward after scaling by p/Q.
Circular error in turns at a binary vector is <=(k+1)/p.
Together with the preceding 1/512 this is <1/64. This is
why **small coefficients** suffice even for uniform, not
binary, original secrets. Rounding the original d coefficients
before expanding the secret bits would not justify this bound.
At a matched entry the two residues in turns are in the same
central interval, while B_z equals its respective f bit exactly.

**Literal layout.** A row of input ciphertext matrices contains
poly(n) bits. A bit of a matrix product with a binary matrix
uses depth O(log n) by carry-save sums and a final binary adder,
with reduction by truncation. Thus the public query generator
has depth O(log^3 n) on input m, the two rows of ciphertext
constants, the public offsets and dummy data, and the one bank
bit W_m. This includes addressing R, selecting the first set
dummy, binary expansion and rounding. Computing (77.1) given
the private bits has only another O(log n) depth. Unfolding
and the whole-product conversions of Q76 therefore use
2^O(log^3 n) options including address tests and W, with
public structure and hardwired row data. This is a genuine
short correct implementation at both endpoints. It can reveal
the private bits and is **not** a private publisher. The public
layout can include both sets of ciphertexts, W,t0,w and the
query circuit. Other than W these are constants or row data;
the full evaluated matrix is never a free bank. Use a fixed
padded layout and bound all loops by poly(N). The comparison
can include all these public fields.

## 4. The laws and the transfer

Let s_1,...,s_r be independent uniform four-seed tuples.

* **Ordinary.** Draw W uniformly and independently. Both copies
  encode the same batch (s_i,0). Generate the preceding data
  and issue on z0.
* **Mixed.** Draw an independent uniform slot j* and independent
  fresh four-seed tuple t. Set W=H(s_j*)+H(t) (XOR of tables).
  Copy zero encodes (s_i,0) everywhere. Copy one does the same
  except at j*, where it encodes (t,1). Generate all remaining
  data as before. Compare publication on z0 versus z1 under
  these same data. The two tables of (77.3) agree everywhere,
  by definition of W.

Implement Q76 Real by the ordinary experiment. Its response
gain is the one in Section 1 since the answer at z0 is exactly
H(s_i)_m. Implement Q76 Sim given j*, other payloads and an
arbitrary M-bit Y: draw fresh t, set W=Y+H(t), and make **both**
copies encode the batch with (t,1) at j* and all other original
rows in mode zero. Issue on z1. In particular no secret or
payload for the missing slot is used.

For comparison include the supplied original tuples and j*.
From Real first program W=H(s_j*)+H(t) with a fresh t not yet
used elsewhere. Cost <=eta by the ordinary comparison of
the last independent R stream in H(t). Then change copy one
to the mixed layout at cost <=2 E(L0): its secret is unused
in the publisher and t is now known to this reduction. Change
the **publication** to z1 at cost beta. Finally change copy zero
to the same inputs as copy one at cost <=2 E(L0), since only
z1 is now used. This is exactly Sim at Y=H(s_j*). Therefore
the batch comparison loss is at most

    beta_batch <= eta + 4 E(L0) + beta.                          (77.4)

This proof uses actual distributions of w throughout, with
no idealization in (77.4). Each change is an ordinary comparison
of full publications. It makes no claim that the two keys
can be used interchangeably inside arbitrary public code.

Take Q76 Sections 2-6 including G, L there, the companion
schedule, all address changes, pins and endpoint checks at
this beta_batch and the stated gain. Alternatively use the
[separate five-state packing](binary-route/open-audit.md)
with its own shape and bounds. All new operations are bounded
poly(N) and the additional multipliers are polynomial in N.
Thus the same fixed exponent saving, exactness on each tape,
same-wire public-length padding, unequal-input comparison and
fresh samples would follow with the ordinary inner and outer
terms. The issuer rather than an ordinary encryption statement
is the first missing step.

## 5. Which costs are not covered by long-output results?

The issue is a **shared compact description** of all the
answers, not just evaluating an individual encrypted bit. In
[The Landscape of Reusable Garbling, Section 5.2, Figure 29](https://opencryptology.org/2026/492.pdf#page=40)
the input encoding in that construction includes a share
of the output. Applying that recipe directly to the whole rM-bit
answer would include a full rM-bit share. Similarly the
[construction in Section 7.3, Figure 1](https://eprint.iacr.org/2020/764.pdf#page=38)
has per-output functional-key material; instantiating the
outputs with every cell incurs at least that many entries.
In the literal applications, the cost per slot is already at
least M before implementing an address lookup. Treating a
separate output vector per batch as free global advice would
miscount Q76. These observations concern the two direct
applications only. Neither theorem nor its assumptions are
used in (77.4).
