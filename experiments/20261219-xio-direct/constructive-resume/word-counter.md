# Q186: a table-only weak word via real projections and a dirty counter

Role 2 on 146675c with direct drafts.
[Q186 audit](word-audit.md), [task](../uniform-word.md),
[contract](../plan.md), [positive gate rules](../orbit-copies.md).
**New direct construction, restricted utility theorem.**
The procedure uses no formula compression or security
assumption. The score certificate can be evaluated on any
given input. I have not proved that it is large enough
on all the required words.

Sections 6-7 give the stronger prices: small modular
passes allow much wider projections, and repeated fitting
uses unrelated partitions in the same word.

Use the Q186 constants and conventions of the audit. Write
m=n-r and F(x)=(-1)^f(x) for the sign of the shift on the
m control bits; the target output is t_last XOR f(x).
As usual input and output comparisons are for whole words.
Put s=floor(r/1024), R=2^s. We describe all steps for
s>=1 and large enough n, using a size check and blank on
startup. Inner products and norms of tables use uniform
probability on their arguments unless specified otherwise.

## 1. Statement

Try every ordered partition of the m coordinates into
b nonempty blocks, 3<=b<=8, with each block length <=ceil(m/3).
This costs at most 8^(m+1) trials. One may precede the
partition by any of a poly(N)-sized deterministic table-only
list of transformations of x implemented by permutations on
the m wires at price <=L/4, using the table in the transformed
coordinates. Include identity. In each trial call the block
variables x_1,...,x_b. The last is distinguished.

On the first b-1 blocks separately do the greedy linear
projection of Section 2 using the **actual F**, giving
orthogonal projections P_j on spaces of dimension <=R
acting on functions of x_j. Compute

    Q = P_1 ... P_(b-1) F,           e = ||Q||^2.                (1)

These projections commute since they act on different
coordinates. Select the greatest e, with fixed ties.
The value e is rational by the construction. The returned
word is an ordinary positive n-wire NOT/CNOT/Toffoli word of
length <=L, with **last bit** designated. Its signed
correlation on uniform inputs is at least

    e/8 - 4 * 2^(-3s).                                          (2)

The algorithm and every supplied bit of the answer are
deterministic functions of the table. The other wires need
not be clean or give specified answers. It is enough for the
mean e over Q186's actual constructed queries to be >=32p
on each required orientation. In that case (2) gives >=2p
eventually, since d=floor(r/2^28).

One sufficient instance is a trial with a real table G of
norm <=1 and |<G,F>|>=16 sqrt(p) such that at **each**
of the first b-1 one-block versus rest cuts, G has ordinary
real matrix rank <=2^floor(s/4). There is **no** decomposition
or rank requirement on F. The comparison G need not be
given, Boolean, rational, or itself an efficient computation.
This is a theorem about when the concrete algorithm works,
not a new premise on an issuer. Neither the cut tests nor
a chart depending on a preferred spelling is passed to the
printer. Section 5 gives an instance involving words directly.

## 2. Selecting the projections by integer table arithmetic

Fix one cut, with its rows indexed by x_j and columns by
all other variables. Start with the empty column space
and its zero projection P. At each step project each
original column off the current space, obtaining residual
columns v_y. If all vanish, finish. Otherwise add an
original column whose residual direction gives the
greatest decrease of mean squared error, measured on the
whole matrix. After R steps stop in any case. All choices
are made using exact rational projections. To control bit
length, form each projection anew from the chosen independent
**original** columns U as U (U^tr U)^(-1) U^tr. Integer
minor bounds (entries of the Gram matrix at most N in
magnitude) give poly(N) bit lengths. The row measure is
constant, so ordinary and uniformly weighted projection
matrices agree.

For the proof use the positive operator

    C a = E_y v_y <v_y,a>

on the uniform row space. Its trace is the residual
energy <=1. For a unit direction a in the orthogonal
complement the energy gain is <a,Ca>. Choosing a residual
column with probability proportional to squared norm and
using its unit direction gives expected gain

    tr(C^2)/tr(C) >= ||C||_op^2.

Indeed expanding the numerator gives the mean squared
inner product of two independent residual columns.
Write sigma for the largest singular value of the
residual as an operator from uniform column space to
uniform row space (matrix applied by averaging). Then
||C||_op=sigma^2. Greedy gains >=sigma^4. The residual
operator norm cannot increase under further orthogonal
projection, so its final value is <=R^(-1/4).

For a matrix G of rank at most W at this cut, its left
column space has an orthonormal basis with <=W members.
Residual energy after projecting on those directions is
at most W sigma^2. Consequently

    |<G,(I-P_j)F>| <= sqrt(W) R^(-1/4) ||G||.

To telescope I-P_1...P_(b-1), move the preceding P's onto
G by adjunction. They are contractions and act only on
the **column side** of cut j, so they cannot increase
its rank there. Under Section 1's sufficient condition,

    |<G,Q>| >= 16 sqrt(p) - (b-1)2^(-s/8) >= 8 sqrt(p)

eventually. Thus e>=64p. This reasoning does not infer a
compact description from an unspecified implicit rank
factorization: all the projections were found on F itself.

## 3. Bounded integers and a modular score

Choose an orthonormal basis a_(j,i) of each selected
space by ordered orthogonalization of original columns.
Use the uniform norm and, for example, the sign from
the unnormalized residual. There is a tensor expansion

    Q(x) = sum_I c_I(x_b) product_(j<b) a_(j,I_j)(x_j),           (3)

where I ranges over basis indices, at most R^(b-1) tuples.
Each c_I is obtained by averaging F times that product on
the first b-1 blocks. By orthogonality the sum of their
squared uniform norms on the last block is e<=1. Thus
each of the b single-block factors of any term has norm
<=1. If any needed basis is empty take the sum to be zero.

Let D=2^(10s). Replace each factor a by floor(Da)/D,
including the c factors, and call the result Q'. These
integers can be computed without comparison of general
sums of radicals. Each basis vector is a rational residual
divided by the square root of its rational squared norm.
In any coefficient c_I the entire denominator from
normalization is common over the average, a single square
root of a product of positive rationals. Binary search
with signed rational comparisons and squaring gives the
exact floors, including ties and negatives. Integer parts
also have polynomial bit length since unit norm bounds
each entry by sqrt(N). Projection, averaging and all
rounding therefore take bounded poly(N) bit work.

Telescope the b factors in one product. Its expected
absolute error is at most b/D times (1+1/D)^(b-1),
using independence across **input blocks**, not
independence between different terms. Indeed each
factor has mean absolute value <=1 before rounding.
Hence

    E|Q'-Q| <= 16 R^7 / D = 16 * 2^(-3s)                         (4)

eventually. There is deliberately no bound on a pointwise
spike in Q or Q'. Work modulo Z=16 D^b. The integer for
the counter shift is

    A(x) = Z/4 - D^b Q'(x)  mod Z.                               (5)

In (3) after rounding and multiplying by D^b, each term
is simply the product of b signed integer lookup values.
They can be reduced modulo Z before multiplication. The
printer never has to store a table on all m inputs.

## 4. A literal word, not a threshold circuit

Take a register of a=log2 Z=4+10bs bits from the r-1
idle wires other than t_last. The register starts at
its actual value v. Toggle t_last by the high bit of v,
add A(x) modulo Z to v, and toggle t_last by its new
high bit. One may leave the changed v as is. The signed
mean of these two toggles, conditional on x, is

    phi(Q'(x)),  phi(y) = 1 - 4 dist(1/4 - y/16, integers).

Indeed a shift with circular distance l in a Z-cycle
changes the top bit on exactly 2l inputs. This is the
one use of uniformity of v, which is independent of x.
The actual operations are permutations on *all* settings.
No output is discarded and no response coin must be
conditioned on a correct evaluation.

The function phi equals y/4 for |y|<=4, is globally
1/4-Lipschitz and has absolute value <=1. Furthermore
<F,Q>=e exactly by orthogonal projection. Off the
interval [-4,4], 1+|y|/4<=y^2/8. Thus

    <F,phi(Q)> >= e/4 - e/8,
    <F,phi(Q')> >= e/8 - 4 * 2^(-3s).

This is (2) since the target and output use the **same**
t_last. The sign of the constant quarter shift in (5)
matters. Thresholding an arbitrary approximation without
controlling its tails need not have this guarantee.

Here is the arithmetic with no initial zeros. To add
one lookup into a register, enumerate its address values
and conditionally add the corresponding constant. A
constant addition is at most a increments starting at
the selected bit positions. Use high-to-low toggles
controlled on the lower bits within that increment,
so each test uses the pre-increment lower values. An
extra control is allowed. To add a lookup times the
value of another unchanged register, expand the latter
in binary and use one extra control per shifted constant.
This all costs poly(n) 2^ceil(m/3) positive gates per
lookup operation. Use NOT conjugation for zero controls
and Q24 Section 1's restored spare for large controlled
flips.

To add a product of l>=2 lookups to a target register,
use one distinct temporary register initially at v0.
Recursively add the first l-1 factors' product P there.
Add the last factor times that register to the target,
undo the recursion on the temporary, then subtract the
last factor times the restored temporary. This changes
the target by precisely P times the last factor in the
ring, regardless of v0. No inverse of a factor is used.
The recursion may not disturb the outer target in its
net action. Take the inverse to subtract a product.
There are at most b registers including the accumulator
at peak, and

    b(4+10bs) <= 32+640s < r-1

eventually, leaving a spare. All lookups are on
unchanged control bits. Summing all terms in (5),
the constant shift, both CNOTs and, if used, the
input transformation, gives price at most

    L/4 + poly(n) 2^(ceil(m/3)+7s).

Indeed at b<=8 the recursive repetition count is a
constant. For beta<=1/128 the exponent is strictly below
floor(n/2)-5r by a linear margin. All loops, approximation
data and intermediate products at generation are poly(N)
with a fixed exponent; only the transformations and actual
positive gate letters are printed. On the transformed
input option the permutation need not be undone, since
only t_last is scored.

## 5. Relation to ordinary words

One possible witness to the rank hypothesis is a circuit
on control bits and fixed constants that need not agree
with the supplied U except for a weak sign correlation.
Allocate its registers to b parties, initially with
the specified block bits at each party, and any fixed
constants assigned arbitrarily. Suppose for each j<b
at most floor(s/16) of its NCT gates meet both party j
and the rest. The orders of these gates at the different
cuts need not match any order of the input blocks.
The witness sign is one bit of the final result.

Indeed across that cut two sides can transmit the
control bits of any spanning gate to the side with
the target, at most two bits. No communication for
other gates is needed. Fixing a transcript imposes
conditions separately on each side, since each check
of a sent bit uses just earlier fixed received bits and
local data. Thus each feasible transcript has rectangle
support, and its sign on that rectangle is a function
of the final bit's own side. Each such signed rectangle
has matrix rank <=1, so the total rank is bounded by
2^(2 floor(s/16)) <= 2^floor(s/4). Apply Section 2 if
the correlation is at least 16 sqrt(p). The compiler
requires neither transcripts, a decomposition, nor
a word realizing that witness. In particular late or
highly repeated operations *within* a party incur no
price at issuance. This illustration does not infer a
small communication count from total length <=H.

**Gap.** I do not have a lower bound of 32p on the average
in (1) for the actual Q186 row masks over arbitrary polynomial
sources. Nor do I have another table procedure achieving
2p on that whole law. The proof gives a positive word
construction and a numeric certificate for an individual
table, not a general comparison-B result. In particular
the cost of a candidate spelled directly by the original U
says nothing here about the empirical projections or the
distribution of its written gates.

## 6. Higher rank at the same price by modular passes

The preceding arithmetic used s=floor(r/1024) because its
temporary registers had to hold a full-precision product.
Here is a **stronger version** that instead uses

    s = floor(n/(9(b-1)))       for the chosen b in [3,8].

In particular for three blocks one can take R=2^floor(n/18)
in (1), and allow the rank in the sufficient condition to
be 2^floor(s/4). Use the same selection procedure with this
new s depending on b. The new signed guarantee for the
chosen trial is

    e/8 - 4 * 2^(-3s) - p/8.                                    (6)

In particular mean e>=32p still suffices. All projections
and rounding bounds through (4) are unchanged; now the
literal implementation does **not** allocate a bits per
temporary as in Section 4. We give details because a
simulation with a separate initialized register per
modulus would not meet the wire budget.

### 6.1. Approximate a very fine phase by small residues

Write U0(x)=-D^b Q'(x), the signed integer sum **before**
modular reduction, Z=16 D^b. We want the phase

    1/4 + U0(x)/Z   mod 1.

Each rounded integer factor is bounded by D sqrt(N)+1.
Thus |U0|<=R^(b-1)(D sqrt(N)+1)^b <= 2^(32n) eventually.
Use B0=128(n+1). For each prime <=B0 take its largest
power <=B0 as a modulus m_i. They are pairwise coprime
and their product M=lcm(1,...,B0) exceeds 2^(64n).
For an elementary bound, every binomial coefficient in
row B0 divides this lcm: for each prime the valuation
computed from the three factorials is a sum of at most
floor(log_prime B0) terms, each zero or one by the floor
difference formula. The maximum coefficient is at least
2^B0/(B0+1). Trial division here is on integers <=B0.
All coefficients below are fixed by these small moduli.

Choose c nearest to M/Z, and for each i choose d_i
inverse to M/m_i modulo m_i. With u_i(x) the ordinary
residue of U0 modulo m_i,

    sum_i c d_i u_i(x)/m_i = c U0(x)/M  mod 1.

Indeed after multiplying by M the difference is divisible
by every m_i. Hence the sum is within |U0|/(2M) of
U0/Z in circular distance. Rounding **the common
multiplier c**, not trying to reconstruct an unwrapped
signed integer from the residues, avoids carry or sign
information at the product modulus.

Take a phase register of

    l = d + ceil(log2(B0+1)) + 8

bits among the r-1 idle bits. Use quarter shift 2^(l-2),
then add for each i the constant
floor(2^l (c d_i u_i/m_i mod 1)) according to its residue.
The total circular error is at most 2^(32n)/(2M)+B0/2^l
<=p/32 eventually. Toggle t_last by the initial and
final high bits as before. The phase wave is 4-Lipschitz
in turns, proving the additional p/8 loss in (6) provided
the increments are correct independently of initial
scratch. In particular no statistical independence of
residue errors is needed.

### 6.2. Read the small residues with arbitrary starting bits

For fixed i first make a word C_i on controls x and a
work block of O(log n) bits that returns u_i in a field
of the work block **when it starts zero**. Loop over all
I in (3). For each factor write its residue by XOR into
its own small field using the same single-block lookup
tests. For each possible tuple of those fields, controlled
on their values, translate a running register by the
negative product modulo m_i. Act on states <m_i of that
register, fixing other states. This permutation is printed
by a polynomial number of string swaps with restored spare
(Q24), since b<=8 and m_i<=B0. Undo the factor lookups,
not the running sum. Each completed term is a permutation
on every starting pattern and leaves x unchanged. The
word acts on no phase bits. Its full price is

    poly(n) R^(b-1) 2^ceil(m/3).

A polynomial repetition now makes any residue test usable
on **every** starting work pattern. To implement a desired
triple on three separate local bits controlled by u_i=j,
loop over every possible original work pattern v0. XOR
v0 into the work block, run C_i, perform a local triple
conditioned on the residue field being j, then reverse C_i
and undo the XOR. This net map fixes the work block and
on v0 is correct, though its predicate may be wrong
elsewhere. Commute it with another triple controlled on
the original work pattern v0, sharing just one of its
three local labels. Off v0 the commutator is identity;
on v0 it gives a specified triple up to relabeling, as
in the Q182 slot proof. Multiply these localized products
over the polynomial number of v0. An extra conjunction
on unchanged external bits is permitted at the second
triple. All controls are priced; the initial residue word
and its inverse are repeated only polynomially often.

Specifically, each high-to-low toggle of a constant
addition to the phase register also tests lower phase
bits. Use the toggled bit and two idle bits outside all
controls as local bits. Flipping the designated local
bit on all eight patterns is four swaps, hence four
triples, so the two idle bits are restored. Include the
lower-bit controls in the second triple above. Repeat
for all possible j with the corresponding constant.
Use spare wires distinct from all controls, targets and
work fields as necessary. The net work block is unchanged,
all x fixed, and the phase increment is as prescribed.
This uses l+O(log n)+O(1)<r-1 eventually besides t_last.
No step assumes that the phase register or work patterns
initially give an independent success event of small
probability. Only the initial phase value is averaged,
after the full net action has been proved for every tape
and address.

The total log gate price beyond optional preprocessing is

    ceil(m/3)+(b-1)s+O(log n) <= 4n/9+O(log n).

Since 1/2-5/128>4/9, it fits L with strict slack.
All integer coefficients and residue tables are obtained
by the same table-only compiler. The number of terms is
<=2^(n/9); no enumeration of M states is used. This
construction therefore extends the measurable range
of (1), still without a general lower bound on it.

## 7. Combining many unrelated cuts

The same construction can exploit a **sum** even if none
of the individual cuts captures enough of F. Here is a
precise version. Take s=floor(n/64) for all 3<=b<=8 and
u=floor(s/16), tau=2^(-2u). Limit optional control
permutations to price <=2^floor(n/3) each, with a fixed
poly(N) list determined by the common table as before.

Call a real table G a component if it has norm <=1 and
satisfies the one-block rank bounds 2^floor(s/4) of
Section 1 in **one** of the tried layouts. Let Y of
norm <=1 be any finite linear combination of components,
of total absolute coefficient weight <=2^u. Components
need not share charts or even b. No list of components
or coefficients is provided to the procedure. If

    |<F,Y>| >= 16 sqrt(p),

the following algorithm produces a literal word with
signed score >=2p. In particular this covers witnesses
with many different divisions of the input registers.
Norm control is asked of the total Y, not a pointwise
range guarantee on the separate summands.

Start a residual table Z0=F. At a step, treating the
current residual Z0 as the data in Sections 1-3, choose
the layout and Q maximizing e. The proofs use only norm
<=1 to bound the trace. All comparisons can again be
exact on the dyadic data described below. Stop if
sqrt(e)<tau. Otherwise subtract Q' in the original
coordinates, retaining its rounded factors and layout.
Here **the rounding error (4) also holds in norm**:
telescope each product and take the L2 norm instead of
the mean absolute value. Independence across blocks makes
the product norm exactly the product of the factor norms,
and pointwise rounding has norm cost <=1/D per factor.
Use the triangle inequality over the terms. Hence

    ||Z0-Q'||^2 <= ||Z0||^2 - e + 2 epsilon + epsilon^2,
    epsilon=16 * 2^(-3s).

This saves >=tau^2/2 per step eventually, preserving the
unit norm bound. There are <=2/tau^2 accepted steps. The
entries at the next step have common denominator D^8,
since each b<=8. Their absolute values are at most sqrt(N)
by the norm bound. Thus projection minors with denominators
cleared have polynomial bit lengths at every iteration;
one does not feed repeated exact rational projections back
into the solver. Each stored summand is already exactly the
table to be used in the final printed computation.

On termination, for any component G the telescoping cut
bound of Section 2 gives

    |<Z0,G>| <= tau + 7 * 2^(-s/8).

Thus |<Z0,Y>|<=8 * 2^(-u), eventually <sqrt(p). Put
V=F-Z0, the sum of the retained rounded tables. We have
||V||>=15 sqrt(p). Also <F,V> >= ||V||^2/2 because the
residual has norm <=1. Use the same dirty phase counter,
now with wave phi_16(y)=1-4 dist(1/4-y/64, integers).
It equals y/16 on [-16,16] and is bounded by one. For
a sharper tail estimate note that on |y|>16 the error
from y/16 is at most 1+|y|/16 <= y^2/128. Therefore

    <F,phi_16(V)> >= ||V||^2 (1/32 - 1/128).

This gives >5p before modular rounding.
Use U0=-D^8 V, Z=64 D^8 in Section 6.1. The integer
|U0|<=2 sqrt(N) D^8 since ||V||<=2, well below the same
cap 2^(32n). Multiply each stored integer product by
D^(8-b) when computing a residue, and temporarily transform
the control coordinates for its layout, undoing the
change after that group of terms. The O(log n) residue
scratch and phase register are unchanged in size. The
wave error is still <=p/8.

The complete log price is at most

    ceil(m/3) + 7s + 4u + O(log n)
      <= (1/3 + 7/64 + 1/256)n + O(log n)
      < floor(n/2)-5r

eventually. All loops remain poly(N); on all tables one
can evaluate the actual score and choose the best among
this word and the preceding individual proposals, using
common ties. This argument imposes no new condition on
the implementation of an unknown functional compressor.
It is still open whether the class gives enough coverage
for the Q186 query law.
