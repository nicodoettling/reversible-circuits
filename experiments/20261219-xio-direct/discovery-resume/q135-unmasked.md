# A single unmasked reader for Q135, in both directions

2026-12-20, role 1, checkout 146675c. [Checkpoint](q135-checkpoint.md),
[exact restricted reader](q135-reader.md), [draft Q135](../flat-vote.md).
**Keep: proved reductions at author scope.** Neither direction
asserts universal discovery. The two budgets differ.

## 1. Statement

Use the positive n-wire NOT/CNOT/Toffoli source convention of Q135
Section 1, rightmost gate first, N=2^n, any fixed polynomial size
bound including its three extra gates. Use the draft's

    r=floor(beta n), 0<beta<=1/64 fixed rational,
    k=floor(n/2)-2r, J=2^r, d=floor(r/4096),
    rho=2^(-d), L=2^(k-3r).

The original side-task dimensions k=floor(n/8), r=floor(beta k)
with 0<beta<=1/8 also work. Both have r=Theta(n), k-4.01r and
n-k linear and positive. F is the uniform affine injection of k
bits into n; f is the first bit of the source permutation.

Give the algorithm **F alone as query**, no mask. Write

    X_u[j] = f(F(u,j)),     |u|=k-r, |j|=r.

Return one formula A on (u,j,z), |z|=n-k, or an n-wire positive
word with one designated bit, optionally XORed with one input
bit. Blank scores zero. Score a reader by

    p(A,F) = max_{e in F2^J} Pr_{u,z}[
                   (A(u,j,z))_{all j} = X_u + e ].             (U)

The extra bits are the **same z across the whole row**. A scan
and a histogram find the mode in poly(N) time without enumerating
2^J strings. Require bounded poly(N,s) work and Q135's full
joint comparison for (F,A), including blanks and the optional
bit, or use only the table. No secrecy or comparison of internal
work is needed. The input pair may have different lengths and
both are given to nonuniform poly(N) tests.

* **Forward.** E p >=3 rho at price <=2^(k-4.01r) suffices for
  Q135 Section 1. The factor 3 is unnecessary for a formula
  reader. Even arbitrary wrong bits on every row are allowed:
  e.g. if A(u,j,z)+X_u[j]=b(j)+a(u,z) then p>=1/2, without
  knowing b or a. More generally, an unknown set of at most
  1/(3 rho) error vectors for a reader that always returns
  suffices, by the pigeonhole principle. If the set is larger,
  only its largest atom matters. A dictionary of poly(N) public
  candidates can be searched directly by (U).
* **Reverse.** A Q135 reader of price L and score >=rho yields
  a randomized unmasked reader with E p >=rho^2/10^6 and
  price <=2^(k-1.99r). In fact this direction already gives
  that much agreement with e=0. Thus there is a raw-row
  discovery task on either side of the masked task. This is
  not a claim of equivalence at identical exponents.

### A polynomial-description option for the forward estimate

If a mask distribution satisfies

    |E_M (-1)^(M dot v)| <= eps     for every nonzero v in F2^J,

the forward bound becomes (E p - eps)/3, with no change to the
reader. For instance take a field of size 2^h >= J/eps, independent
uniform a,b in it, and M[j]=lambda(b a^j), indexing j from 0
through J-1, with lambda any nonzero binary linear form. For a
nonzero v the resulting polynomial in a has degree <=J-1; off
its roots averaging over b gives zero. This uses 2h seed bits,
O(r) for eps=rho/2. Construct the field as in Q115 or by trial
division. A fixed unit offset of M preserves the absolute bound.
This addresses **discovery**, not the inference in Q135 Section 2:
small parity biases do not prove that the *joint question* M+e_i
is independent of the actual slot i. The exact restricted reader
works at every mask, hence has no such difficulty with its utility.

## 2. Forward, including a balanced output

For realized F,A,M put

    g(u)=(-1)^(M dot X_u),   h(u,z)=(-1)^(M dot A_row(u,z)),
    C=E_{u,z} g(u) h(u,z),   b=E_u g(u).

For the modal vector e, averaging (-1)^(M dot e) C over independent
uniform M gives exactly p by cancellation on nonzero differences.
Hence E_M |C|>=p. Under the biased option it is >=p-eps. No need
to print e. For formulas just XOR all selected readings, using
constants for the slot. This costs poly(n) J (size(A)+1).

For a word, an output coordinate on uniform n bits must be
balanced. Pair the u values along a fixed nonzero difference v.
Use invertible linear coordinates (w,b0) with the two b0 values
indexing that pair. Take three bits of z as additional local bits
and temporarily evaluate h at **one fixed setting** of those three,
writing z' for the remaining bits. The four local bits are initially
arbitrary. For each fixed external (w,i,z'), obtain the two signs
h_0,h_1 as whole conditional triple actions on the local register.

For each fixed pair endpoint and each offset j, apply [Q134](
../component-probes.md) to A at the corresponding u, the slot i+j
(binary addition), and z given by z' and the fixed three bits.
This is an affine injection of **all** external bits. Include the
optional XOR of an input literal. Gate the reading by M[i+j].
The mask predicate is a J-entry equality scan with poly(n) work
per entry. XOR over j. As j runs, i+j visits all slots, so the
sign obtained is independent of i. This costs

    2^o(n) J (size(A)+1+J).

Use the Q109 binary rules or directly implement XOR by converting
each desired conditional triple to a common double swap, multiplying,
then converting once. For the latter, two overlapping triples give
a double swap, and two conjugate double swaps sharing a transposition
with their other swaps meeting at one point give a triple. AND
uses the one-point commutator. All local actions here have constant
size, with arbitrary initial values.

If h_0,h_1 are opposite, leave b0 or flip it so its observed sign
is h_{b0}. If equal, swap b0 with one of the three uniform local
bits. The choices have even sign on 16 labels and use constantly
many conditional triples; apply the conditions computed from
external data only. Conditional on the original b0, the resulting
mean sign is (h_{b0}-h_{1-b0})/2. Thus averaging signed correlation
over v and the pinned setting gives, with D=2^(k-r),

    D/(2(D-1)) (C - b E h).

This follows by summing h(u+v,z) over all nonzero v. Try all v
and eight settings by table scans. The best absolute score is
at least (|C|-|b|)/2 when positive. Also try the constant formula
with score |b|. The best of these is >=|C|/3. No conditional
branch on an initialized wire or on a tape bit of the source is
used. The price fits L eventually with the .01r slack and
2r<k-3r by a linear margin. All choices use only common data
and the single answer to F. Appending a fresh M and postprocessing
preserve the joint comparison.

## 3. Reverse: isolate one correlated row

Orient each answer to a mask by its actual full uniform signed
correlation, with fixed ties and a fair sign for blank. For fixed
F,u let a(m) in [-1,1] be its expected output sign at mask m over
fresh coins and uniform ignored bits. Define

    chi_x(m)=(-1)^(m dot x),  c=E_m a(m) chi_{X_u}(m).

Then E_{F,u} c >=rho. The function a is for analysis, not a
table the algorithm computes. Fresh coins at m and m+e_j do
**not** give independent masks; the simple squared-mean argument
fails (see checkpoint).

Try all scales tau=1,1/2,...,rho/2. At some scale

    tau^2 Pr_{F,u}[|c|>=tau] >= rho^2/16.                         (R1)

Indeed below rho/2 the contribution to E|c| is at most rho/2.
Bound each remaining dyadic band by 2 tau times its upper-tail
probability, and use sum 1/tau <4/rho.

At one scale take T=2^h the least power >=512/tau^2. Choose h
independent uniform J-bit masks defining a linear map B from h
bits to J bits by its columns, and independently guess a uniform
h-bit label y. For fixed F,u with |c|>=tau, y=B^t X_u has
probability 1/T, and conditioning on this match **does not bias B**.
Consider

    a'(m) = (1/T) sum_s chi_y(s) a(m+B s).

Expand a in the orthonormal signs chi_x (orthogonality by pairing,
and their number is the dimension). The projection keeps exactly
those frequencies with B^t x=y. With a match, X_u survives, and
each other frequency survives with probability 1/T. Squaring,
averaging over m and using sum of squares <=1 gives

    E_B E_m (a'(m)-c chi_{X_u}(m))^2 <= 1/T.

Thus with conditional probability >=7/8 over B, the inner error
is <=tau^2/64. Fix such a B. For a uniform m estimate a'(m)
by all T fresh oriented readings with the indicated signs.
Use independent response coins and independent uniform shifts
of ignored bits for every term, even if some masks coincide.
At a fixed external input these estimate the summands independently
conditional on m,B,F,y,u. The mean-square error against
c chi_{X_u}(m) is <=tau^2/64+1/T. Its estimated sign, with
either tie rule, fails with probability <=9/512. The very same
bound holds at m+e_j by uniformity. A union bound shows the
product of the two signs reads (-1)^X_u[j] with error <1/16.

Use 4(n+1) independent repetitions per j with B,y held fixed.
At a fixed external input, a majority failure including ties
costs at most 2^t (1/16)^(t/2)=2^(-t) for t repetitions by the
union bound over half-sets. Union over J gives probability <1/2
of any wrong bit. This is conditional on the matched label and
good B, not on any other rows or later selections. Since
1/T>=tau^2/1024, (R1) gives at least rho^2/10^6 expected mass
of completely correct rows. Select the best scale by (U) after
building the candidates, never conditioning their generation.
For the e=0 version select by exact agreement instead.

## 4. Reverse cost and full-law comparison

Reserve max(h+4,C_eta) of the ignored z bits as local labels,
where C_eta is a fixed bank threshold for [Q130](../formula-products.md)
and Q129 Section 4. This fits eventually even when h grows, and
also covers the case of constant h. The bank has O_eta(T) labels,
enough for a cycle of length 2T+1 and four extra points.
Each raw reading keeps the input slot i and the other z bits
live, completes the missing local bits with zeros and translates
all ignored bits by its own fresh uniform shift. Thus it is an
affine injection of all external coordinates. For each fixed
(u,i,z outside the bank) this supplies exactly the uniform
ignored input used in Section 3. Use Q134 on supplied words or
Q130 on supplied formulas with eta small enough that
eta k <= .001r eventually. A single conditional triple costs

    P0 = (L+1) 2^(.001r+o(n)).

For each projected sign use a cycle of length 2T+1. For each
negative summand advance by one under that conditional action,
using O(T) triples since the cycle is even. The product advances
by the count regardless of starting label. To test count q,
conjugate (0 a b) by the product and commute with (q c d') for
four spare labels off the cycle. This gives (q a c) precisely
on equality and identity otherwise. Convert to one standard
triple by affine conjugation. Combine the mutually exclusive
passing counts for a threshold, paying O(T^3) copies of the
single-reading cost up to poly(n) factors. The two signs,
majority of O(n) repetitions, and gating on i=j use poly(n)
copies by the bounded-depth majority and commutator rule of
Q109. Only then combine the J slot cases by disjoint products.
The net conditional triple can toggle a single bank bit at
every setting using O(T) more copies: pair the transpositions
of a complete bit flip on the local labels, decompose into
triples and conjugate. Read the resulting designated bit XOR
its input bit. Thus the raw result ignores all bank bits, with
no initialization. The full literal price is

    poly(n) J T^4 P0 <= 2^(k-1.99r)

eventually since T<=4096/rho^2 and 8d<=r/512. The exponent
loss .001r is in addition to the Q134 sublinear term. At
finite startup return blank on insufficient space or price.

Preallocate the entire mask, scale and shift schedule. At each
position m+B s or m+e_j+B s, the public query is uniform
conditional on F. With that position supplied as a joint
challenge, draw B,y and recover the corresponding base m by
undoing the offset. Generate the other positions, including all
correlated copies sharing m or B, according to their conditional
law. No matched-label or good-B event enters this simulation.
Independent answer coins elsewhere can be simulated from the
two given sources. Orientation, cost checks, word formation and
selection are bounded postprocessing of the answers and common
tables. There are only poly(N) positions. Thus joint comparison
survives polynomially many switches, also over polynomially many
fresh outputs, with equality for table-only algorithms. Exhaustive
enumeration of F or M is not used.

## 5. Scope and checks

The open discovery step in this formulation is to find A with
the **forward** mass and price, not to take its existence or
the raw spelling as an assumption. Evaluating R on a fixed
zero-filled n-k suffix need not give the score on uniform z.
Nor can Q134 acting on only three of 2^(n-k) patterns by itself
turn that reading into a full-register bit. The exact class in
[the reader note](q135-reader.md) avoids both issues, but not
every source is known to satisfy it.

At 146675c with the role files, Python 3.14.4, standard library,
no randomness:
`python3 -B experiments/20261219-xio-direct/discovery-resume/check_q135.py`.
[Script](check_q135.py), [raw output](q135-results.json).
All 65,536 pairs of four-row two-slot tables satisfied the
paired-bit price-independent score inequalities. Also checked
the four local even actions and 1,024 slot-shift cases. For
three-bit masks and two random columns, 2,048 sign-table and
frequency pairs (1,048,576 positions) gave the exact projected
error identity including rank-deficient maps. The false paired
mean assertion is a regression. The 1,497 cycle tests check
all counts and requests for T=1,2,4,8,16,32. These are finite
checks of identities, not of asymptotic coverage.
