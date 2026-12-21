# Q167: literal price and a smaller physical assembly

21 December 2026 on 146675c with the experiment delta.
[Q167](../direct-cross.md) Sections 2-5, [tracks](
../constructive-resume/tracks.md) Section 2, [Q166](
../cross-masks.md), [array](../binary-route/array.md)
Sections 1, 3-4. **Keep the stated physical count.**
The literal five-state bound (167.3) works. There is also
a **different physical implementation** of the same read
costing 2^o(n) (T^2+M) using temporary labels at the array
handoff. It is not a literal width-five list. Neither
estimate proves the missing comparison.

## 1. Input and bit accounting

Use the draft's original n, n/4<=h<=n-3, t=floor(h/7),
T=2^t, M=2^(h-t), w=2 T(d0+1), d0=n^c for fixed c.
Then M/T^6=2^(h mod 7) is in [1,64]. The dot product
on the requested row i, address m, is

    L[i,:] Y[m,:]^tr - C[i,:] O[:,m] - V[i,:] K[:,m] mod Z.

The relevant distinction is between the requesting row
i and the row r which indexes the track coordinate. In
Y[m,j] for fixed j the track, gadget column and **r**
are constants; the h-t input bits of m are live. There
is no multiplication of the y-bit price by T for choosing
r. In contrast L[i,j] is a column of T distinct residues.

With D=floor(n/ceil(log2(n+2))^6), the universal binary
formula uses O((h+2)2^(D+1)) description bits, including
leaf selectors. The multiplexer over h bits is only at
the leaves, not a multiplexer over a whole preceding
layer at each level. The Boolean depth is O(D+log n).
At each encrypted AND each output entry is a sum of
m0=poly(n) residues gated by single canonical bits.
Group entries into triples in parallel with a shifted
carry, then use parallel generate/propagate for the last
addition. This has bounded fan-in depth O(log n), even
including all needed bit products. The same holds for
modular subtraction. Composition costs O((D+log n) log n)
=o(n) depth. Full five-state expansion is therefore
2^o(n) instructions per y bit, even on a dummy, with
no encrypted addressing. The factor (m0+1) per Boolean
level in (167.1) comes from the ordered error formula
in tracks. Its log2 excess over B is o(n), not a
factor exponential in the physical length of the
expanded program.

Use the same canonical Y lifts in forming the shared
tables and in this read. At the honest endpoint the
normalized upper bounds from Sections 2-3 are

    2^(2 n^2)/q,   w/q,   b' B(J+q Jhi)/Z,   a Jn/Z.

These tend uniformly to zero since log2 w=O(n),
Z>=q^6, J<=sqrt(q), Jhi=q^3 and Jn<=q^(11/2).
The small signed difference of the two active errors
in the row change is bounded by 2^(2 n^2+1). The
middle algebra uses the congruence, not equality of
integer lifts. Counting literal copies below never
requires fresh track or publication coins.

## 2. Literal five-state schedule

Balanced tests of equality to a fixed row or address
use poly(n) instructions. For an arbitrary stored bit
choose disjoint equality tests and concatenate copies
returning a fixed double transposition. This implements
the bit by XOR, including the case of no matches.
Use fixed slots and identities for zero entries. Thus
one bit of L[i,j] costs poly(n) T and one bit of Y[m,j]
costs 2^o(n). A product bit costs T 2^o(n) by parallel
partial products, triple sums and parallel carry,
including copies of both operands. **Reduce each
product modulo Z first**, keeping the low l0 bits.
Then l0+ceil(log2(w+1))+1 positions suffice for the
exact unsigned sum. This width need not contain an
untruncated product of an l0-bit and ell-bit input.

The [literal carry](literal-majority.md) computes parity
and shifted carry with three and twelve copies,
respectively, both returning involutions of the same
type. In its notation v and w0=t0 v t0^(-1) commute,
v^z w0^x=v^(x XOR z)(w0 v)^x. Thus the commutator
with t0^(x XOR y) supplies the remaining factor
(w0 v)^((x XOR y) AND (x XOR z)); no conversion is
charged inside the recurrence. Keep integers of equal
stamp together. A stamp s has per-bit cost bounded by
2^(s/64) times the initial maximum. The two outputs
at s+102 and s+230 use at most the three inputs'
total potential in units 2^(5s/1472), since

    2^(510/1472) + 2^(1150/1472) < 3.

Each retired bit costs at most w^(23/5) times the
initial maximum. At most two integers per stamp
remain; the finish has only O(log w) integers of
poly(n) bits and costs poly(n) copies. This counts
all leaves of the expanded word. The price is

    poly(n) w^(23/5) T 2^o(n) = T^(28/5) 2^o(n),

not this quantity times another w or T.

Compute the other two dot products **outside** this
sum. They have poly(n) terms and each product bit
uses poly(n) copies of an M-entry address scan plus
a T-entry row scan. Compute the factors separately,
not an M by T lookup. Reduce the three totals,
subtract mod Z, and compare the standard lift to
Z/4 and 3Z/4. The last operations cost poly(n)
copies. This gives

    2^o(n)(T^(28/5)+M) <= 2^(6h/7+o(n)).

Since h>=n/4 the gap 7/8-6/7=1/56 permits the
stated padding. Even a separate accounting of
public inputs uses just T 2^o(n) track constants,
poly(n) T^2 row data and poly(n) M shared entries.
The dense M by w evaluations need not be serialized.
Generation can form them in bounded poly(N) work.

For literal lists alone the two exponents balance at
t=floor(5h/33), giving 2^(28h/33+o(n)). This is a
different comparison dimension; no estimate at the
old T,M is automatically an estimate there.

## 3. Physical shortcut: count the columns of the products

The array route needs exact scalar **output actions**,
not the ability to interleave a second use of its
workspace during a scalar invocation. Adapt the
[physical majority](physical-majority.md) construction
to all the bits of the unsigned dot product. The
following variant has width O(log(w+1)), not O(l0).
Only the L Y term needs to change.

For each bit position p<l0 separately, take the
w literal programs for bit p of the reduced products
in Section 2. Compute the exact count s_p in [0,w]
of their true values. We want

    sum_(p<l0) 2^p s_p mod Z.

Set A0=4 ceil(log2(w+1)). For each prime <=A0
take its largest power q0<=A0. Their product U
is lcm(1,...,A0)>w: the valuation of binom(A0,j)
is a sum of at most one per prime power <=A0
by the factorial formula, so every such coefficient
divides U, and the maximum is >=2^A0/(A0+1)>w.
All these are **small counting moduli**, unrelated
to the encryption parameters. For each q0 and every
residue r0 make a test of s_p=r0 mod q0.

For clarity, reserve q0 labels c_j, five external
labels including a1,b1,c and a spare pair e,f.
Increment the counter cycle per true bit, coupling
to (e f) for even q0. This even permutation costs
O(q0) renamed copies of a five-cycle bit test:
pair transpositions, use at most two triples per
pair and two five-cycles per triple. The product P
of these increments sends c_0 to c_(s_p mod q0)
and preserves the spare pair. Form

    A=P (a1 c_0)(e f) P^(-1),     B0=(c_(r0) b1 c).

The commutator A B0 A^(-1) B0^(-1) is identity
unless the residue is r0, when it is (a1 b1 c_(r0)).
Rename the entire word to put that triple on any
three external labels. Two such triples give the
specified five-cycle. Every completed test fixes
all other labels for **every** initial state. No
counter initialization or stored residue is needed.
Cost per residue is O(q0) times the sum of input
costs including constants.

For each modulus/residue choose the integer in
[0,U) equal to that residue there and zero at
the other moduli, using coprimality. Add the
selected integers over all modulus/residue tests.
There is exactly one selected per modulus. The
sum is s_p modulo U and below A0 U. Recover the
ordinary integer s_p by testing intervals
[j U,(j+1)U) for 0<=j<A0 in parallel and
subtracting the selected multiple. These circuits
have poly(n) terms and bit lengths: log2 U<=A0
log2 A0. The final weighted sum over p, reduction,
other two totals and interval test have the same
O(log n) extra bounded fan-in depth using parallel
triple sums and carries. All of these Boolean gates
can now use the ordinary five-state rules on the
external output points. The constant number of
O(log n) depth stages costs poly(n) copies together.

Thus we pay a polynomial number of scans of w
product bits, each bit costing T 2^o(n), and only
polynomially many copies of the address controls.
The total is

    2^o(n) (T^2+M).                                           (P)

No CRT label is needed for an integer as large as
Z, or even for w. All choices of labels, extensions,
inverses and copies are fixed postprocessing of the
same publication. In particular the price improvement
does not require changing (167.2) at the same T,M.

## 4. Where the wider list is legitimate

Literally Section 1 of array asks for width five.
For (P) replace that interface by a list on at most
A0+7 labels with output the prescribed five-cycle
or identity **and identity elsewhere**. Each
instruction is still a constant or one-bit choice
acting on at most five labels, extended by identity.
The complete-list comparison follows by exactly the
same deterministic postprocessing from the fields;
it has no premise about inspecting only the external
action. Array Section 3 compares whole objects before
pinning, and uses no intermediate states of a scalar
program. The new list can be padded to a public
length, with bounded poly(N) generation as before.

In array Section 4 the actual target for a single
assignment already has at least 2 W+5 points, with
W=2 M0+8 and M0=2^ceil(n/ceil(log2(n+2))^7).
This dominates A0+7 eventually. For each requested
controlled five-cycle inject the external labels
into its five positions, and inject the remaining
labels anywhere else on the same enlarged target.
These points can include active bank or anchor
positions: the whole scalar use fixes them. Complete
each use before a different relabeling or array step.
Pin the array selectors in the **existing** lists.
All one-bit choices now use unpinned address bits
disjoint from the target. Each instruction is still
a bounded number of triples, including the case
of both values of a selector, with the same positive
NCT compilation. The bank-swap proof uses completed
controlled actions, so the extra labels require
no fresh selectors, wires or clean states. This
justifies (P) for this concrete handoff, not a
generic literal width-five output specification.

At the draft t the M term still dictates the
exponent. At t=floor(h/3) the two physical terms
balance, giving 2^(2h/3+o(n)); any fixed padding
exponent strictly above 2/3 works eventually.
The all-tape margin still applies since log2 w=O(n).
This latter choice needs the comparison at **new**
dimensions T,M and the corresponding hybrid count.
It is not a reduction from the estimate at h/7.

**Status.** No blocking implementation issue found
in the literal count. (P) is an optional modification
of the physical interface. Neither resolves the
negligible joint estimate left open in Q167. I have
not recertified the outer routing or shuffle arguments.
