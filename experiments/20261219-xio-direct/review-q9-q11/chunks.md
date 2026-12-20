# Arbitrarily many chunks across one partition

20 December 2026. **Keep, restricted; author proof.** [December B](../plan.md),
N=2^n, any fixed polynomial source bound s(n), positive n-wire NOT,
CNOT and two-control Toffoli with the usual distinct wires, rightmost
acts first. No additional premises. This starts from the tensor idea of
[the Q21 review](balanced.md) Section 4, but uses just **one** partition,
not the successive bounded ranks down to eight small leaves. The change
is to synthesize a whole matching from its graph, bypassing the scalar
reader and its depth/degree budget. The main new step is Section 2.

## 1. Gate and communication theorems

Fix a rational 0<lambda<=1/8, k=floor(lambda n), d=floor(k/100).
Here are sufficient conditions on **some** representation of the
endpoint P, not necessarily either supplied word. Let Q be P or its
inverse. First take Q itself, on two banks of a and c=n-a wires.

* Permit an arbitrary number of chronological reversible chunks. Each
  bank can do arbitrary computation internally. If the total number t
  of NCT letters touching both banks satisfies

      6t + k <= min(a,c),                                         (1)

  the endpoint qualifies. The partition need not be known. In particular
  for equal banks one may alternate Theta(n) times, with arbitrarily
  many polynomial-length circuits acting on the two halves in between.
  No coordinate, local degree, or local change of basis is required to
  persist within a half.
* More generally, across each chunk let the two banks compute the new
  two local strings by any deterministic two-party protocol. Sum the
  worst-case numbers of communicated **bits** to obtain t. This also
  suffices, including variable-length protocols given by binary trees.
  Alternatively use one end-to-end protocol. Wire allocations may
  change along the computation: each intermediate output allocation
  must be the next input allocation. Only the initial partition is
  used in the compiler. At the end each party holds its specified set
  of output coordinates. Nothing requires the inverse protocol to be
  inexpensive. These are ordinary finite descriptions of functions;
  no protocol or transcript is given to the compiler.
* In both versions one can instead require the condition only for
  H in Q=G H, provided d independent directions b satisfy
  G^(-1) T_b G = T_v for some v depending on b. T denotes bitwise
  translation. This includes arbitrary affine output mixing, or any
  suffix with <=floor((n-d)/2) Toffolis and arbitrary affine gates:
  in reverse order propagate differences by the linear parts and
  impose zero difference at both controls of each Toffoli. These
  <=n-d linear constraints make propagation exact by induction.

**Conclusion.** Deterministic bounded poly(N,s) compilation, exact
on every tape, eventually public length 2^floor((1-lambda/200)n),
identical complete words on every pair with the qualifying endpoint,
including unequal input lengths and any number of fresh calls. The
usual verification, finite conventions and fallback apply outside the
class without the comparison guarantee. Section 4 gives a count theorem
for superlinear depth without specifying any partition or messages.

## 2. A low-rank involution gives a short literal word

Let X,Y be the two banks, of sizes A=2^a, B=2^c, a,c>=1. Let C be
any fixed-point-free involution on X times Y. Form the **binary**
matrix with A^2 rows and B^2 columns

    M[(x,x'),(y,y')] = [ C(x,y)=(x',y') ].

If r=rank M over F2, there is a deterministic table construction with
price

    poly(n) (A+B) r^3.                                             (2)

Assume n>=4. All tables and intermediate lists take poly(N) bit work.

**Local edge colors.** Project the matching edges to unordered pairs
on X, keeping loops and suppressing duplicates. At each x there are
at most r neighbors, counting a loop once. Indeed the nonzero rows
(x,x') for fixed x have disjoint supports: for given y,y' there
cannot be two output values x'. They are therefore independent.
Involutivity includes every incident edge in this argument. The same
proof uses columns on Y. Greedily color each projected graph with
<=2r colors so no distinct edges sharing an endpoint agree in color;
at most 2(r-1) colors are forbidden. Split loops from nonloops within
each color, for <=4r local matchings per bank.

**Rectangle toggles.** Fix one local matching per side. Their edge
products are disjoint cells, each of size one, two or four. A pair
of loops needs no action. With one nonloop, orient it increasingly
and test the corresponding directed global edge. With two nonloops,
orient the X edge increasingly and consider both orientations of
the Y edge separately. These give the two disjoint diagonals of
the four-point cell. Each global transposition occurs exactly once
in these tests.

For each fixed pair of colors and orientation the bit matrix of desired
swaps on local-edge indices is a submatrix of M, hence a sum over F2 of
<=r outer products by ordinary deterministic elimination. For each
product perform that oriented swap on **all** combinations of selected
X and selected Y edges. This includes swaps not in C. Within this
one color pair and orientation, however, all possible swaps are
disjoint or equal. They commute, so repeated swaps cancel exactly
as in the binary sum. Finish this sum before changing colors. It
would not be valid to apply arbitrary overlapping rectangles of a
factorization of M globally, since wrong edges need not commute.

**Literal realization of one product.** Skip empty factors. Relabel
the local strings on each bank separately. Put the m selected oriented
nonloops at consecutive pairs (2i,2i+1), i<m, in the chosen orientation,
or m selected loops at i<m. Complete each to a permutation in fixed
order. This costs poly(n)(A+B) by string swaps on each bank with a
spare bit on the other bank. In these coordinates the two index ranges
are independent. Partition each [0,m) into <=n+1 aligned binary
intervals; use the full range of the index if appropriate. For each
interval pair control on its two fixed prefixes and ignore the free
index bits. With one orientation bit flip it; with two swap 00 and
11, fixing 01 and 10. The latter is a two-bit string swap on the path
00,01,11 and back except for the last step. Undo the relabelings.
This treats singleton loops, the case of only one bit in a bank,
and partially filled ranges without controlling separately on each
global vertex.

Use the positive mixed-control rule of [Q24](../orbit-copies.md)
Section 1. As in [Q25](../rooted-types.md) Section 2, if a flip
would have no spare, omit it and charge two points of disagreement.
Composition of permutations adds these charges by bi-invariance,
including across the cancellations above. There are O(r^3) products
and only poly(n) such omissions per product. Compare the final word
to C everywhere and append the exact sparse even correction of Q24:
C has N/2 transpositions and all emitted gates are even. This proves
(2), without assuming an isolated full-register transposition is
available. In particular r=1 needs no division by r-1.

## 3. From arbitrary chunks to the graph test

Across possibly different input and output allocations of a map H,
write its ordinary binary transition matrix as

    sum_i U_i tensor V_i,

where each factor has the input and output indices of one party.
The minimum number of terms is the rank of the reshaping in Section 2
with those allocations, directly by matrix rank factorization. The
factors may be rectangular. Composition multiplies the bounds by
distributing the product and contracting the two intermediate banks
separately. For a permutation the inverse just transposes the factors.

A bit-protocol of depth t has at most 2^t leaves. At a fixed transcript,
the allowed input pairs form a rectangle: every bit decision restricts
only the speaking party's local input, given the preceding bits. The
two local outputs there are functions of their respective inputs.
Thus each transcript contributes one tensor product of restricted
local transition matrices; disjointness makes their sum exact over F2.
This also proves the bound for changing intermediate bank sizes.
A crossing NCT gate costs one bit: the side without the target sends
the AND of its controls. An affine chunk can alternatively send the
two off-diagonal linear contributions in bases of their images, paying
the sum of their binary ranks. Repeated uses of already communicated
values in one protocol cost nothing extra.

Consequently H has rank <=2^t. Every translation on its output has
rank one for that allocation. Hence

    C_b = Q^(-1) T_b Q = H^(-1) T_v H,      r(C_b)<=2^(2t).

Here use G=identity if there is no suffix. By (1), (2) costs at most
poly(n) N/2^k. In fact the algorithm simply tries each orientation Q,
each nonzero b and each nontrivial subset of input coordinates as
one bank. Accept a split when

    r(C_b)^3 2^k <= 2^min(a,c).

Keep the first success per b, and select d independent successful
b greedily within one orientation. Different b may use unrelated
partitions. All scans, rank computations, ties and emitted lists
are determined by P. The protocol is never reconstructed. This is
bounded poly(N,s) even with the N possible subsets and N choices
of b. Nothing needs to be found among 2^Theta(n^2) linear bases.

Apply the exact matching interface of Q24 Section 2 (deterministic
D2, D2.1, uncommitted campaign/xio-pairing-free-20261219 base 1172f72,
source and hashes there, both hashes rechecked; D2.1 "Recovering from
any such short words"). The only required words are those for
the d independent C_b; all their subset products have the same
price up to polynomial factors. With D=2^d and bins of size D^6
the assembly cost there is

    poly(n)(N/D + D^28 N/2^floor(k/2)) <= poly(n) N/D.

Reverse the resulting list if Q was the inverse. Verify the table,
allow six spare positions and pad deterministically with the five-gate
identity and NOT pairs. For n>=2 use the maximum of the stated length
and s(n)+6, and the same fixed finite prefix convention as Q24 (direct
canonical enumeration through s(n) suffices). Use the padded original
on failure; eventually the qualifying class cannot need it. At n=0
use the empty word, at n=1 the shortest spelling, with no possible
common length for the two parities. The comparison is equality of
complete outputs on the stated class, not uniformity on a fiber.

## 4. A quadratic span budget

Choose **any** order of the n wires, not supplied to the compiler.
Let S be the sum over gates of the last touched position minus the
first; NOT contributes zero. If an endpoint has some spelling with

    S <= (1/24 - epsilon) n^2                                    (3)

for fixed rational 0<epsilon<1/24, then the conclusion holds for
lambda=epsilon, for all sufficiently large n. One may apply this
to H alone with the suffix allowance of Section 1.

Indeed let t_j count letters crossing the j-th prefix split.
Then sum_j t_j=S exactly. If no split passes (1), then

    6S > sum_(j=1)^(n-1) (min(j,n-j)-k)
       = floor(n^2/4) - (n-1)k,

contradicting (3) eventually. The compiler tests every subset, so
does not guess the ordering. For instance arbitrary-depth circuits
with all gates on at most three consecutive positions and at most
(1/48-epsilon)n^2 non-NOT gates qualify (take epsilon<1/48).
This counts actual locality, not the arity of a gate on far-apart
wires. More generally one may first commute wire permutations through
a spelling by tracking wire labels, absorbing the last permutation
into the free output affine change; then measure span in the tracked
order. Unlimited local gate counts inside two banks remain possible
via (1) even if (3) fails.

## 5. A separator anywhere in the computation

There need not be a persistent split of the physical wires. Consider
any acyclic circuit computing **all** the bits of H together, with
one vertex per input bit (shared at its repeated uses), binary Boolean
gates and also arbitrary fan-in AND, OR and XOR. Allow constants, unary
gates and unrestricted fan-out. Forget edge orientations. Suppose that
deleting w vertices leaves components each containing at most n/2 input
vertices. Then

    12w + k <= n/3

suffices. In fact treat the deleted input vertices as separate singletons
for balancing. Assign these and the undivided components to two sides
by taking pieces until their input count first reaches n/3. If this
exceeds 2n/3, take just the last piece, whose weight then exceeds n/3
and is at most n/2. Allocate zero-weight components arbitrarily.
Every nondeleted gate can be evaluated on its own side if deleted
predecessors are known on both. Broadcast each deleted input once.
Process gates topologically. For a deleted binary gate one side can
compute it after receiving at most one bit from the other, then
broadcast its result. For a deleted AND, OR or XOR the sides exchange
one local aggregate each, assigning already public operands to just
one side and using neutral elements for empty parts. Hence t<=2w.
Output bits are allocated to their computing side, with arbitrary
fixed choices for public ones. This is a protocol for the whole graph
as in Section 3, not separate protocols charged once per output.

For instance **all** such circuits with treewidth at most n/64-1
qualify at lambda=1/8, since 12/64+1/8<1/3. To see the separator
directly, in a tree decomposition each vertex occurs in a connected
nonempty set of bags, adjacent vertices share a bag, and the maximum
bag size is one plus the width. Charge each input to one containing
bag. Move along a tree edge whenever more than half of all weight is
on its far side; this cannot retrace an edge, so stops. Delete the
stopping bag's vertices. Every remaining component has all its bags
of occurrence on one side of that bag, by connectedness and the edge
condition, hence has at most half the inputs. No tree decomposition
or gate description is sought in generation. The single separator is
strictly all this argument uses: the regions beyond it can have high
internal width and arbitrary polynomial depth.

**Scope.** This does not ask for low degree after guessing intermediate
gates, a supplied partition, or a certificate for any activation pattern.
The earlier eight-leaf reader cannot simply substitute two n/2-bit
lookups into an n/3-bit slice budget. Here the two lookups are paid
as actual independent bank permutations on the original register.
No separation from all previous sufficient tests is asserted. For
unrestricted polynomial-length circuits the missing step is a general
way to get cheap conjugate matchings: neither (1) nor a small rank
on one partition per direction has been established in that generality.
