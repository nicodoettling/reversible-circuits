# Q63. Correcting a weak reader by opening one edge

20 December 2026. **Author proof of a conditional reduction.** This
removes the error requirement (62.3) of [Q62](grid-translation.md).
A single reading can be only slightly better than a fair guess.
The comparison still needs to hold; it is not obtained by evaluating
a grid efficiently. [December B](plan.md), N=2^n, rightmost acts first.

## 1. Precise sufficient task

Use Q62 Section 5 with one small change in public parameters. Call
the ordinary grid generator D (including the affine bits of D*).
Use a **fresh separate** public group and hash for the marked
generator D', even when programmers use the same generator family.
The marked publisher and its public preprocessing use **only**
this new parameter, W and the indicated marked key (preprocessing
uses no keys). Its code does not depend on the ordinary group or
hash. This matters when repeatedly reading the same garbling.
Ordinary parameters may be shared across the whole array; each
marked parameter is drawn independently at each vertex and
repetition, shared across the I rows. All parameters are public
in the comparison; independent public bank coins are allowed.
The two keys at the ends of the following expression are masks:

    Y = D(X_1) D(X_2) D(X_3) + D(U) + D(V).

All keys are independent in this one-call definition. Compare the
ordinary and marked whole publications with W=Y+D'(T) as in Q62,
giving every key and both parameters to the test. Require
negligible beta. In the **separate** reading experiment with
independent uniform W allow for each j just

    E (-1)^(reading_j + Y_j) >= delta,    delta >= 2^(-o(n)).       (63.1)

Use an explicit uniform lower bound for choosing the number of
copies. A fixed inverse polynomial in n is more than enough.
The ordinary branch need not be reliable at any fixed key. To
start, require an unprotected exact reader for D at the same
short price, from its own key. Section 4 removes that requirement
at the cost of a simple extra term in each incident mask.

## 2. First change which reading is being measured

For a uniform J-bit vector y let

    f_j(y) = E (-1)^(marked(W; T)_j + y_j),    W=y+D'(T).

Average over fresh marked parameter, key and publisher coins;
by definition this function has no other parameters, including
the ordinary ones. Then

    m_j = E_y f_j(y) >= delta - 2(2e+beta) - negligible
                     >= delta/2                                    (63.2)

eventually, with e as in Q62. Indeed starting with (63.1) program
W by a fresh D'(T), compare the complete publisher laws using
the reading correctness predicate and both keys, and finally
replace D(U) by uniform. After the switch U is used only via
Y. That last replacement makes Y uniform; the marked parameter
and key are independent of it. Convert acceptance probabilities
to sign correlations by a factor two. No conditioning on the
other branch reading correctly is involved.

## 3. A path instead of a cycle

First generate **one** raw garbling per row for all repetitions.
Use the cubic expansion of Q62. In each repetition resample all
dummy pairs and mask keys. Use a path through the P_i vertices
of a garbled bit i (here i indexes the bit position, P_i<=1024).
There are P_i-1 internal edge keys, each used at its two ends.
At the first and last vertex use an independent additional mask
key, say L and R, respectively. Publish the exact unprotected
readers for the two end masks. All these keys are fresh. XOR
the vertex readings and the two exact end readings. The desired
value is the same garbled bit in every repetition: the two extra
masks are removed, and every internal mask cancels.

**Complete comparison.** Program and switch one row as in Q62.
A supplied incident key suffices to regenerate any associated
end reader. Replace the internal edge streams by uniform after
switching. This gives independent uniform splits conditional on

    XOR_v Y_v = F_i + D(L) + D(R),                                   (63.3)

where F_i is the full garbled bit column of the selected row.
The path incidence matrix is injective with image all even
vectors, by successive elimination from the first vertex. All
dummies disappear. **Do not** replace either exposed end key
or its reader here. Conditional on the common garbling, the end
readers and all splits can be generated without any other source
information. The same one-time raw-coin replacement and perfect
garbling simulation from Q62 work. Thus all publications compare,
including any other use of W, either source description, and
any data computed from the end keys.

**Accuracy only.** Fix one row and perform the same programming,
switch and internal replacements, stopping before replacing any
raw coins. The cumulative computational change in the probability
of the event "an incorrect scalar answer anywhere in this row"
is negligible: it is a bounded test on the source, publication and
public data. It evaluates all J addresses. We may discard all
other rows. For this test the exact end reader is needed **only
through its evaluation table**. Replace D(L) by an independent
uniform table in (63.3) and in that correction, by the ordinary
generator comparison. This test never needs L itself. This is
not a hybrid on the complete description. No ordinary group
multiplication needs to be performed by a protected publisher
to justify this replacement.

Now conditional on the fixed raw garbling and ordinary parameters,
at a bit position and repetition the Y_v are mutually independent
uniform strings: the sum constraint is itself uniform. Marked
calls have independent fresh parameters, keys and randomness.
The sign of correctness of the corrected XOR is the product
of their correctness signs. For every j its conditional mean is

    m_j^(P_i) >= (delta/2)^1024.

There is no conditioning of a computational assumption on a
particular garbling in this calculation; it is an identity in
the last experiment. Different repetitions are independent
conditional on that same garbling. Set a=(delta/2)^1024 / 2.
Use the next odd integer >=8 n^2 / a^2 repetitions. By the
bounded independent signs inequality the majority error at
this bit and address is <=exp(-4n^2). Majority **before**
decoding now works. Union-bound over J E positions, then
transfer back using the single row test and sum over I.
Only 2^o(n) trials, hence only poly(N) ordinary comparisons,
are required. The bounds include generated W's shared with
other rows but do not require success jointly conditioned on W.

**Price.** Charge Q62's per-position cost also for the two
unprotected programs, then a 2^o(n) factor for the repetitions,
the logarithmic-depth majorities and the final decoder. The
full output comparison above holds before verification. Both
actual failure probabilities are negligible, so exhaustive
verification and the original fixed-length fallback give
correctness on every tape. No selection or rejection of keys.
Fresh calls and the remaining conditions for SC and comparison B
are as in Q62.

## 4. No exact group reader needed

Here is a version that only adds rank-one **binary** functions
to the two ordinary masks. Include in each independent mask key
a fresh pair of binary arrays l,r of dimensions A,B as in Q62,
and use the mask

    M(U,l,r)_(x,y) = D(U)_(x,y) + l_x r_y.

Use this modified Y in the same comparison and (63.1).
Equation (63.2) is unchanged because replacing the D component
of one mask by uniform suffices. Pseudorandomness of the binary
rank-one functions is neither true in general nor required.

Close the path again by using a single D key at the two free
ends. Use **independent** l,r there. All internal edges have
identical augmented keys at both ends. There are at least
three vertices, so every vertex still has the prescribed
independent keys. Publish both binary end products as exact,
cheap corrections, not the group key. A selected vertex's
keys allow completion of the context: copy the end D key to
the other end, sample the missing binary vectors independently.
After switching and replacing internal edges, the closing D
stream cancels from the sum and (63.3) has the independent
binary products in place of D(L),D(R). Complete comparison is
unchanged.

For accuracy it suffices to do this with k independent binary
rank-one products per mask (sum them, also in the corrections).
Let Z be the sum of the 2k independent end products. For every
nonzero binary A by B character matrix C,

    |E (-1)^<C,Z>| = 2^(-2k rank(C)) <= 2^(-2k).

For one product, average over the right vector first; the left
vector must be in the left kernel, of probability 2^(-rank(C)).
Condition on F_i and the ordinary parameters as above. Write
hat f(C) for the normalized Fourier coefficient of f_j in
Section 2. At fixed Z, averaging the product of the P_i
correctness signs over a uniform split of F_i+Z yields exactly

    sum_C hat f(C)^(P_i) (-1)^<C,F_i+Z>.

Indeed expand every factor; averaging the P_i-1 independent
tables forces all characters equal to the last. Since P_i>=2,
the sum of absolute powers is at most sum_C hat f(C)^2<=1 by
orthogonality. After averaging Z the conditional mean is at least

    m_j^(P_i) - 2^(-2k) >= a

for k=n and sufficiently large n. This calculation needs the
marked calls to be independent of the corrective vectors except
through the programmed W as specified. It does **not** condition
on the values of the published corrections. The same majority
bound follows with this a. The exponential Fourier sum is an
identity, not part of the algorithm.

Each correction uses O(n) two-vector products. Read a selected
bit of each vector by a fixed scan with address-equality controls,
then combine the two readings by AND. A vector scan costs
poly(n)(A+B) letters via mutually exclusive controls. Combining
n products by balanced parity costs a polynomial factor in n.
The extra per-row price before joint packing is J^(1/2) poly(n).
Thus in this variant replace gamma by min(gamma,1/2).
All gate counts still have a fixed power saving.

## 5. Scope

For the path version, a direct sufficient structural condition
for the exact D reader is a bounded fan-in group multiplication
circuit of depth o(n/log(n+2)), on poly(n)-bit representations.
Precompute the powers [2^t u_x] for each row coordinate x,
look up those bits and the bits of v_y by separate scans, then
multiply the selected factors in a balanced tree and hash.
Depth above the scans is o(n), so 2^o(n)(A+B) letters suffice.
This is a structural condition only, not a property asserted
for every group. Section 4 has no such condition.

The path argument applies also to [Q48](xor-translation.md):
replace the two outer cycle pads there by exposed independent
R pads and use two cheap exact readers for them. The generator
and both publishers then have no shared random group parameters.
Replace one exposed pad **only for accuracy**, exactly as above.
The marked mean in (63.2) follows by replacing a hidden pad
of H on either side in the respective step. This relaxes the
ordinary utility for Q48 itself while keeping its negligible
comparison demand. It does not automatically improve the
constant-gap recursive publisher of Q50.

**Open step.** Neither version constructs the initial short,
comparable publications with correlation (63.1). In particular
the other rows receive the same public W in the complete
comparison, which rules out treating W as private randomness
for an ordinary issuer. This is a sufficient target for a
construction, not a new security premise.
