# A plaintext tagged publisher and simulator for the four-stream leaf

20 December 2026. Role 2, continuation at 146675c. [Contract](../plan.md),
[leaf](four-stream.md). **Candidate, not a proved issuer.** These
are two bounded algorithms, not a new assumption. Both issue ordinary
bit programs. No returned element needs an external decoding secret.
I obtain exact reads and the two menu bounds. I can compare a
modified joint transcript using ordinary decision LWE, and isolate
what is still missing for the actual pair in Section 6. No conclusion
about unrestricted B.

The design replaces the encoded tags of [Q89](../two-column-shift.md)
by a *plaintext* vector of tags per row. In particular it does not
use group encodings or a procedure to extract any hidden exponent.
A small shared integer at each source occurrence is multiplied by
a row tag. In a proof distribution, a single selected row gets a
large multiple of exactly this integer. A second, finer label noise
absorbs the residuals of the tag programming in **all** rows.
Only the large selected contribution needs a special simulation.
The columns for decryption are amortized over r independent rows.

## 1. Sizes, inputs and outputs

Retain a,b,J,w,E,L,M,r from the leaf:

    n/4 <= h <= n-3,  a=floor(h/2), b=h-a, J=2^b,
    w=2^floor(b/2), L=least power of two >=J n^2,
    E=2^o(n) a public power of two, M=EL, r=2^floor(b/4).

Let G concatenate E ordinary generator calls R, each from w to L
bits, of fixed locality t. Define

    F(s)=G(x)G(y)+G(p)+G(q'),     s=(x,y,p,q'),   u=4Ew.

The four arguments have Ew bits each. Use the same independent
Boolean generator as [report](report.md) Section 1. Put d0=2 max(1,t),
P0=5(2^(2d0+1)-1), C0=2^(10P0+30). Required eventual bounds:
Boolean gap <=1/(16C0) including the original keys and target index,
and probability <=1/(16C0) of more than floor(M^(7/8)) wrong reads
there. Menus are summed over positions, global <=M^(7/8) 2^o(n),
batch <=M^(1/8) 2^o(n). All comparisons are of the joint transcript
at enlarged nonuniform poly(N) sizes, N=2^n.

Here are the actual algorithms. Use the same routine Publish below
on both sides, with the same schedule and independent fair bits.

* **Real** on r keys takes a fresh uniform M-bit table W. Set every
  row payload to (s_i,0). Return Publish(payloads,W).
* **Sim** on t*, the other r-1 keys and any M-bit Y samples an iid
  four-stream key s'. Set W=Y+F(s') by XOR. At t* use (s',1);
  elsewhere use (s_i,0). Return Publish(payloads,W).
* Publish realizes at address m the bit

      f_i(m)=F(payload_key_i)_m XOR (mode_i AND W_m).

  No mode, selected index, raw payload or extra tape is appended.
  The transcript includes W, all public matrices, input ciphertexts,
  label arrays, tags, column tables and the programs. Programs are
  a deterministic compilation of the fields. Every simulated read
  at t* therefore gives Y, including on inputs outside the image.

This W device only uses a fresh pad as in [Q77](../twin-sums.md)
Section 4. It does not hand the publisher a programmed column as
an extra comparison obligation. To compare, first put W=F(s_t*)+
F(s') on the real side at cost <=E eta_R for the ordinary generator
gap eta_R: only the output of the last independent stream of s'
is needed here. Thereafter the two sets of payloads differ at one
slot and have identical answer bits at every address. The inner
analysis below works with **fixed** such pairs and W, and can even
retain both payloads. Real does not know t*.

## 2. A label routine with free source coordinates

For sufficiently large n take a fixed integer c>=3 as in the direct
ordinary decision LWE input. Put

    d=n^c, ell=n^4, Q=2^ell, m0=d ell, Delta=Q/2,
    D=2^(3 ell), T=D Q, B=2^(n^2), Bf=2^(2 ell).

An H-box means uniform integer in [-H/2,H/2). Use the base ring
mod Q, the fine ring mod T. Gadget Gamma is the d by m0 matrix
of binary powers in d blocks; Gamma Bits(A)=A by columnwise binary
expansion of canonical residues. For clarity all vector secrets
on the left are rows. This section gives the exact changes needed
to Q89 Section 2; no conclusion of that paper's antecedent
publication tasks is used.

**Inner calculation.** Independently per row take k=(1,k') with
k' uniform mod Q. For every input bit x of the u-bit payload key
and the mode, publish

    C_x = [ e - k' H ; H ] + x Gamma,

where H is fresh uniform (d-1) by m0 and e has iid B-box entries.
For a public bit use x Gamma. Thus k C_x=x k Gamma+e. NOT
subtracts from Gamma and AND uses C_left Bits(C_right). Evaluation
gives the same identity with error at most B(m0+1)^a0 for a
depth-a0 circuit. Indeed the new error at AND is left error times
Bits(C_right) plus the left bit times the right error. Take the
last column of the first block, a d-vector y, giving

    k y = Delta f_i(m) + e_in(m) mod Q.

Here a0 is **constant**: for each m select the at most 4t
input positions of the local predicate and its truth table
before performing any encrypted gates. Use a fixed universal
truth-table formula on those positions, public truth bits and
W_m and the encrypted mode. Repeated positions are harmless.
The lookup is in the array of ciphertexts by a public map,
not a homomorphic multiplexer on u entries. All layout choices
are functions only of the generator, bounds and address.

**Outer formulas.** For every bit j of every y_l make a public
Boolean formula on selected ciphertext bits and public bits.
Binary carry-save sums of m0 selected residues and final parallel
carry give depth a1=O((a0+1) log^2(m0+2)); unfold with NOT and
AND. The public input selectors are still leaves, not part of
this depth bound. This gives 2^o(n) occurrences. Use the interval
rules of Q89: all roots start at the same formal source; each
root ends at the sink with secret k_l times the first unit row.
At an AND give the left and right children consecutive intervals,
using a fresh middle vertex with independent uniform d-secret mod
Q. At NOT use two parallel intervals for a constant one and the
child. Every edge points forward. Use independent internal
secrets across rows, and distinct occurrences even for repeated
bits. Never supply the source or sink secrets.

For every non-source leaf g from vertex v to vertex w use one
uniform d by m0 matrix A_g shared across rows and a label per row

    a_ig = alpha_iv A_g + mu_ig alpha_iw Gamma + e_ig    mod Q,

where mu is the actual ciphertext bit at a private leaf, 1 at
a public leaf; e_ig has independent B-box entries. For a lookup
leaf do this **separately for every possible index**, including
fresh independent A for different indices. At m select the pair
for the prescribed index. At a public leaf multiply both fields
by the public boolean, including W_m when applicable. Public
leaves need just one instance.

At a source leaf use instead a free m0-vector z_ig and the label

    z_ig + mu_ig alpha_iw Gamma                            mod Q.    (1)

Again there is a separate vector for every lookup alternative.
There is no source A matrix and no source noise in (1). Equation
(1) describes the algebra; Section 3 specifies the actual fine
label to print. Non-source labels and matrices are always printed
in base units. At a NOT subtract the child from the constant.
At an AND the rule for the label is

    -a_left Bits(A_right) + bit_left a_right.

The right interval is never source-starting in an AND. Its matrix
is computed by the same subtraction at NOT and by
-A_left Bits(A_right) at AND within that non-source interval.
The multiplier bit_left is the **actual Boolean subformula value**
on the published ciphertext bits and public data, not a hidden
plaintext bit. For non-source intervals this rule cancels the
middle secret and retains the two end terms and small error.
For a source interval it propagates its free source term through
the same matrices, plus the same sink and error terms. This is
why (1) can use unstructured masks.

Sum the first-block j-th entry of each root corresponding to bit
j of y_l over l,j (positions numbered from 0). Collect all source
entries, across occurrences, alternatives and gadget coordinates,
into a vector with index g, length s. There is a common integer
row lambda_m of length s such that the result in row i is

    U_i(m) = lambda_m z_i + Delta f_i(m) + e_i(m) mod Q,            (2)
    |e_i(m)| <= B (m0+1)^a0 + d ell B (m0+1)^a1 =: H0.

The coefficients of a source term are obtained only by index
selection, multiplication by a public bit, subtraction and right
multiplication by signed binary matrices. In particular no private
bit_left ever multiplies a source term. Take the actual integer
coefficients of these operations. Uniformly,

    ||lambda_m||_1 <= d ell (m0+1)^(a1+1) =: H1,
    s <= (u+1) 2^o(n),    H0 <= 2^(2n^2),    H1=2^o(n).

These follow by induction on the formula depth; at NOT add the
two bounds, at AND multiply the left bound by <=m0 and add the
right bound. Use the same public matrices and selectors in all
rows. Thus lambda_m depends on public data only. It can be
computed offline, and is not an extra table needed by the reader.

## 3. Publish: actual fine labels and common columns

Use the inner and all non-source fields above. Sample independently

    V uniform r by d mod T,        ctag uniform r-vector mod T,
    P uniform d by s mod T,        z uniform in [0,Q)^s,
    rho_i iid Bf-box vectors of length s.

Publish V and ctag. At every source coordinate g in row i print
the entry of the following vector instead of (1):

    L_i = V_i P + ctag_i z^tr + D b_i + rho_i    mod T,             (3)

where b_i collects just the destination terms mu alpha_iw Gamma
of (1), and z is a column. Use consistent row/column transpositions
in dot products. Do not publish P,z,b_i or the fine noises.
For every address m publish just the d+1 residues

    K(m)=P lambda_m^tr,       Z(m)=lambda_m z         mod T.        (4)

No side information about the tag generation is released. This
finishes the randomized part of Publish.

**Read.** Evaluate the same outer formulas, but at source leaves
use (3) and at other leaves multiply the coarse labels by D.
Subsequent operations on labels are in the fine ring, using the
same *base* matrices to compute all binary decompositions. This
is valid because multiplication by D embeds the additive group
mod Q into that mod T and the propagators are integer matrices.
Subtract V_i K(m)+ctag_i Z(m). By (2) the remaining residue is

    D Delta f_i(m) + D e_i(m) + lambda_m rho_i^tr    mod T.

The error has magnitude <=D H0+H1 Bf < T/8 eventually. Decode
by membership in [T/4,3T/4). This proves the read on **all**
tapes, all positions and all payloads. In particular the
overflow probability in the leaf specification is zero.
The program never needs access to a secret or to the original
keys. For finitely many dimensions before the displayed bounds
hold, the common literal full-table publication of the answers
works at finite cost; the rate is asymptotic.

**Price.** The non-lookup layers have depth polylog(n): the
formula operations use carry-save and parallel addition on
poly(n)-bit fields, a polynomial-size family of parallel binary
products followed by such sums for the final dot product, and
two high bits for the test. In particular a1 compositions of
these operations still have polylog(n) depth. Their fixed
unfolded Boolean formulas with A5 commutator conversion cost
2^o(n). Use the conversion at [report](report.md) Section 7:
acting on all states, identity on zero, one specified 5-cycle
on one. Every operand from W or (4) takes one batch bit-column
per requested bit and copy. All A, tags, ciphertext and label
bits are constants or selected using the global tests
[address requests index j here]. Implement each selected bit
by concatenating controlled cycles for disjoint j with that
stored bit enabled. This costs O(u+1) global alternatives per
lookup, including constants, with a fixed position per index.
Shared batch-specific A bits indexed in this way are also row
choices of constants; **no** index test depends on A, W or
the payload. No selection among arbitrary row-specific tables
is treated as one control. Thus the option counts are

    global <= (u+1) 2^o(n) = M^(1/2) 2^o(n),
    batch  <= (1+(d+1) log2 T) 2^o(n) = 2^o(n).

These fit 7/8 and 1/8 respectively. Complete transcript bits
including program choices, with fixed global tests specified by
the common public layout, are bounded by
2^o(n) [ r(u+1) + M(1+(d+1) log2 T) ]. Explicit global tables
if stored once additionally cost <=M(u+1) 2^o(n) bits shared
across batches. In particular (4) is **not** r separate answer
tables. Matrix, program and transcript construction is bounded
poly(N) with only fair bits and fixed loops. This is the
specified leaf, not a change to the outer count.

## 4. A proved change of the complete data

Use ordinary independent uniform-secret decision LWE, with
dimensions k in {d-1,d}, modulus 2^l for l in {ell,4ell} as
needed, R_k=(k+1)l+4n^2 columns and independent integer error
mass proportional to exp(-pi x^2/k^2). Write eps_(k,l) for the
ordinary gap. This is the same type of quantitative input as
[the array argument](../binary-route/array.md) Section 2; retain
each size and modulus explicitly. For m samples the B-box
version has gap at most

    E(k,l,m) = eps_(k,l) + m 2^(-2n^2)
      + 2 R_k exp(-pi n^4)/(1-exp(-2 pi n^2/k))
      + m R_k k n^2/B.

Indeed multiply the supplied matrix and row by fresh independent
binary columns, and add independent B-box errors to the row.
Outside the displayed tail all old errors are <=k n^2 in absolute
value (sum the geometric tail). Omit the old projected errors
by box translation. For a uniform a-row matrix the mean TV of
a binary column's image from uniform given the matrix is
<=sqrt(2^(a l-R_k))/2 by collision probability, since a nonzero
binary difference has a unit coordinate. Telescope conditional
on the matrix with a=k and a=k+1 on the two sides. There is no
auxiliary-secret premise. All tests may include the whole
remaining compilation. Negligible rates here would require
the ordinary gaps negligible at the enlarged poly(N) sizes;
the inequalities do not assert instantiations.

Fix the two equal-answer payload lists, the common W and any
target row a at which they differ (a row index here, not the
row address length). For **either** endpoint, replace ctag by

    ctag = V theta + D unit_a + e_tag mod T,

with independent uniform d-column theta and iid B-box e_tag.
Cost E(d,4ell,r) by transposition; the uniform branch remains
uniform under the known translation. Importantly the reduction
can still compute **all** of (3)-(4) from just the challenge
and freshly sampled data, not theta or e_tag.

Now inside the programmed distribution write

    S = P + theta z^tr.

Conditional on theta,z this is a fresh independent uniform matrix.
The exact expressions for the fine labels and columns become

    L_i = V_i S + D (b_i + 1[i=a] z^tr)
                  + rho_i + e_tag,i z^tr,
    K(m)=S lambda_m^tr - theta Z(m),     Z(m)=lambda_m z.

Remove the last summand of each label, simultaneously, by
translation of the rho boxes. This costs at most

    tau = r s B Q / Bf

in TV, negligible since log2(r s)=O(n). This step keeps the true
integer Z in the columns. In particular, even the rows **other
than a** are now generated without z except through (4).
The shift may depend on the sampled errors, z and all keys since
rho is independent and used nowhere else. These changes apply
to the honest joint laws, not just to the addressed read.

## 5. Precisely what the target transcript supplies

In the resulting experiment let the selected coarse transcript
contain the public non-source matrices and the selected row's
inner ciphertexts, non-source labels and

    L0 = b_a + z^tr mod Q.

It does **not** contain the source masks z separately. It supplies
the selected label in (3) as V_a S+D L0+rho_a. This entire
coarse transcript has the usual ordinary comparison between the
two payloads, with bound

    b0 = 2 E(d-1,ell,m_in) + 2 sum_v E(d,ell,m_v),
    m_in=(u+1)m0,    m_v=m0 times the outgoing instance count.

Here v ranges over internal vertices, counting all lookup
alternatives in m_v. To see the bound, L0 is already independent
uniform, since there is one independent z entry per source
coordinate. In a topological ordering replace all outgoing labels
of each internal vertex at once by uniform on the concatenated
matrix, adding the known destination terms to the supplied
challenge. Incoming labels have already been replaced. Other
rows can still use the same public A's: they use their own known
internal secrets and the common S, never the challenge secret.
At the end the inner secret appears only in its input ciphertexts.
A single comparison on their concatenated lower matrices makes
them uniform after their known gadget translations. This common
law is independent of the selected spelling. Reverse on the other
endpoint. This argument needs no claim about encryptions given
a secret. The size of every concatenation is polynomial in N.

Apply the formula evaluation **in base units** to the selected
transcript and set, with [ ]_Q denoting canonical residue,

    Z0(m) = [U_a(m) - Delta f_a(m)]_Q
          = [lambda_m z + e_a(m)]_Q.                             (5)

The first expression needs only the supplied transcript and the
known answer, including in intermediate hybrids where (2) is not
promised. Construct the following *modified* publication: use
Z0 in both column positions, that is return
(S lambda_m^tr - theta Z0(m), Z0(m)) and leave all other fields
as immediately after Section 4. Recompile programs from the
changed fields. By the preceding paragraph the **full modified
publication** has gap <=b0: sample theta,V,e_tag,S,rho, generate
the other rows with their actual data, and use the transcript
and the known common answer in (5). There is no reliance on a
simulator for unrelated unknown labels.

The modified distribution itself has exact utility for sufficiently
large n. Indeed let

    R_m = Z(m)-Z0(m) = Q k_m - e_a(m),
    |k_m| <= H1+2,

using the signed lift lambda_m z in (4), possible since H1 Q<T/2.
With the old columns and after the omission in Section 4 the
extra read error compared to Section 3 is -e_tag,i Z(m).
Changing both columns adds (D 1[i=a]+e_tag,i) R_m. The D Q k_m
part vanishes mod T. The total error after the change is thus

    D (e_i(m) - 1[i=a] e_a(m)) + lambda_m rho_i^tr
                         - e_tag,i Z0(m).

Its magnitude is <=2D H0 + H1 Bf + B Q < T/8. This verifies
every address of every slot, **not** equality of publication
laws. The modified procedure depends on the proof's specified
target and is not the honest publisher.

## 6. The open comparison for the actual algorithms

There is a useful exact bookkeeping identity here. Use the same
random draws for the Section 4 publication A_j and the Section 5
publication B_j, j=0,1 for the two spellings after programming.
In A_j the e_tag z terms have already been omitted; in B_j the
columns have additionally been changed. The only required edit
on the primitive printed fields from B_j to A_j is the single
vector R over all M addresses acting by

    (K0(m), Z0(m)) -> (K0(m)-theta R_m, Z0(m)+R_m) mod T.          (6)

Recompile the full supplied programs as part of this edit. For
each original Boolean test Dtest on the entire record define
the signed number

    d_j = E[ Dtest(A_j) - Dtest(B_j) ].

The expectation includes the same fixed input context on both
sides of each difference. Keeping the signs, a bound for the
actual Real/Sim gap is

    E eta_R + 2 E(d,4ell,r) + 2 tau + b0 + |d_0-d_1|.              (7)

One may average the signed last difference over the matched
input preparation before taking its absolute value, including
the supplied original keys and uniform slot in the test. The
first E before eta_R counts blocks. All other terms are ordinary
independent comparisons or statistical errors. At the stated
negligible rates they eventually sum to <1/(32C0). The concrete
remaining proof budget is therefore 1/(32C0), **not** a new
premise. No upper bound of that size on the last term is proved.

More precisely the missing work is to handle the joint attachment
of the vector

    ( Q floor((lambda_m z + e_a(m))/Q) - e_a(m) )_(m in [M])

through (6), or redesign the columns to avoid it. The integer
part is not invented independent randomness per address. The same
z occurs inside L0 at every use of its coordinate. The small error
is the actual signed error of the inner and outer calculations.
The topological comparison uses the independence of L0 from
the destination terms; adding this correlated attachment is not
postprocessing of that comparison. Also, theta times even the
small-error component is a full fine-ring operation in (6).
Simply suppressing the high parts by reducing modulo Q does not
supply the fine-ring column pair in (4). Bounding d_0 and d_1
separately is not necessary for (7); a proof preserving the
attachment across the two payload laws would also suffice.

There is one exact comparison for the unmodified algorithms
worth separating out: **the joint fields other than the two
column tables and their derived program material** agree up to
E eta_R+2 E(d,4ell,r)+2 tau+b0 by the proof above. This includes
all companion and target labels, tags, input ciphertexts and
non-source matrices, not just independent marginals. It is not
the requested full view. Conversely no such omissions are made
in (7).

## 7. Scope and boundary checks

* At a single source-to-sink bit the propagated term is exactly
  the chosen free coordinate, so dropping a source A is valid
  without an internal vertex. At a NOT with two source children
  both free terms are retained with opposite signs. At an AND
  only the left can be a source child: otherwise multiplication
  by the row-dependent bit would invalidate the common columns.
* A zero predicate, a repeated local input and W_m=0 need no
  simplification of the public schedule. In particular there is
  no special clear position for the simulated row. All signs
  in (6) use old arguments: subtracting the changed dot product
  adds (ctag_i-V_i theta) R_m to the read.
* The construction charges the exact two menu types, and both
  laws use bounded dyadic coins. It needs no external setup.
  There is no invocation of a noisy joint-issuance theorem or
  hidden premise about functions of challenge secrets. This is
  a mathematical candidate calculation, not security testing.
* It is the fixed four-stream interface of the previous note,
  with the same all-tapes and comparison B conventions including
  all public data, both source descriptions and fresh calls.
  No conclusion about a word compiler follows without the open
  step. There is no claim of an unconditional result, or of
  correctness of any unproved comparison.
