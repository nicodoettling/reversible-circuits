# Q228 independent transfer check

Role 2, 146675c with direct drafts. [Q228](../selector-keys.md),
[Q159](../balanced-quotient.md), [Q160](../fair-tiles.md),
[absorption](absorbed-bottom.md), [cycle](bilinear-bottom.md),
[plan](../plan.md). **Keep as a conditional transfer.** I
find no blocking issue in Sections 1-4 under the stated literal
reader, full companion view and enlarged-size requirements.
This is not a construction or certification of the upper stack.

The contract is comparison B: N=2^n, every fixed polynomial
positive n-wire NOT/CNOT/Toffoli source bound (distinct wires,
unordered controls, rightmost gate first), bounded poly(N)
generation, same wires and exact permutation on every tape,
one common length Theta(N^(1-eps)), constant eps>0. Negligible
gap in N for nonuniform poly(N) tests given both equivalent
spellings even of unequal lengths, the whole printed data
and poly(N) fresh calls. A constant bottom budget is not this
last conclusion.

## 1. Sizes and messages

Use Q160's second absorption choice, **not** Q164's smaller
values. At n/4<=h<=n-3 let b=ceil(h/2), I=2^floor(h/2),
J=2^b, M=E L=2^(b+o(n)), v=floor(b/65536), T=2^v.
Then r=T^3 divides I eventually and g=T groups of l=T^2
slots partition the subbank exactly. There are l-1 first
extras and one last extra, not T-1 first extras. W=2^floor(b/64)
obeys W>=T^1024 and W^2 divides the record length on the
existing grid. Thus m=M/W^2 and M/T are integers. At this
scale k=2^(2 floor(b/20)), k_b=2^(2 floor(b/8)), K=2 k_b;
K here is **not** the punctured-cube vertex count. The
incoming affine width E k^2+poly(n) k<=2^(b/5+o(n))
fits k_b and the two exponents 1/32-1/20,1/32-1/8
for the respective sparse tile factors are negative. The
two k_b ports are concatenated for algebra only, not treated
as a different ordinary input of dimension K.

Write Rbase=R2+2n^2, R2 as in Q159 Section 1. Eventually
Rbase<=T, d=l Rbase<=T^3. There are exactly m W d entries
on each side and K+1 others. Indeed

    (2 M d/W + K + 1)/(M/T^2)
       <= 2/T^1019 + (2^(b/4+1)+1) T^2/M = o(1).

The diagonal switch on a port can be incorporated on its
left once, **not** both as a second independent mask and
a retained extra term. Multiplication then gives precisely
the full list XOR without any binary cross terms. Disabled
tape entries stay in the comparison. Neither the masked
columns nor the companion messages need an iid factor law.
Rank zero, all switches off and U=0 preserve the identity.

## 2. Coupled views and the master

Fix a physical designation i. The map from the ordered
2l packet positions to (L0,L1) is a permutation with fixed
cuts. Given D these lists are independent with the stated
honest law. Every packet needed inside this group in the
postprocessing, **including** the unmasked inputs for
clear reads, is in the challenge. Write V_i for its answer
and U0 for the first extras' XOR. At the target,

    V(L0) = V_i+U0,    V(L1)+U = V_i+U0.

At k different from i, exactly the first extras and k are
used in both worlds. They need no designated input. U0 and
U are jointly determined by the two lists. Changing argument
order among companions cannot be justified just by marginal
exchangeability: the same extra packets and labels recur.
The fixed position convention in Q228 takes care of this.

A single group uses **one** setup on D,U. Its full public
output and l ordered encoder outputs have the joint law of
the comparison, with the same latent master and fresh coins
conditional on it. No master, hidden per-call randomness or
unused question keys are inputs to the postprocessor. For
private encoding the l-1 other ciphertexts in the challenge
are indispensable to this proof; the reduction need not
and generally cannot use a second master to create them.
With public encoding regeneration would need the actual
public encoding parameters as well as independent coins.
The algorithm at simulation time samples its own master
given D and the U made from the supplied table. It needs
neither x(L0) nor any coin of the missing row. Even for a
completely arbitrary supplied table, V(L1)+U algebraically
equals that table plus U0. No promise that a proposed reader
is accurate there follows or is needed.

Other groups, other subbanks and their independent masters
can be sampled on the given D. The proof never requests a
gap conditional on a prescribed master, U, D, or other
ciphertexts. If setup is shared between groups, if the
renderer uses any secret state not contained in the
comparison output, or if setup adapts to unprovided inputs,
this argument would require a larger joint experiment.
Q228 does not grant those freedoms. In particular any
normalization or program rewrites affecting syntax must
be part of the comparable fields or common postprocessing
of those fields and the supplied data.

## 3. Correction, designation and aliases

Check every read after the U0 addition and use the canonical
padded list up to and including M/T mistakes. Enable a clear
single-packet read on real overflow and dummy fields for the
simulated designation on overflow. Using dummy for both
designated overflows first is common postprocessing: the
two full packet lists and the outputs of the public reader
suffice, even if a companion overflows. Pay only the honest
probability of changing that one convention. With C=2^100,

    beta <= 1/(128 C)+1/(512 C)=5/(512 C)<1/(16 C),
    p=0 after the exact fallback,  b0<=2 beta<1/(4 C).

Here b0 is the signed [-1,1] base of bilinear-bottom Section 5.
No additional term is charged for simulation overflow, for
checking the entire table or for all companion corrections.
Generation uses only polynomially many calls and full table
scans. Exact Real execution includes the clear branch even
on the worst possible assignment of master coins.

If using the averaged variant the designation must be retained
with the inputs and publication. A fresh cyclic shift of the
**whole packets** modulo r in each subbank is sufficient.
For a fixed logical row and iid data conditional on D, the
physical group and within-group location are uniform independent
of the shifted ordered packets. Conversely the reduction can
choose the group uniformly and use the given uniform slot,
then form the shift sending the named logical row there and
invert it on the sampled data. Retain the shift and the correct
row actions. This gives one averaged experiment, not an average
of gaps for tests that cannot see the position. A bound for
each i allows the simpler fixed-position argument. In neither
case is there an I/r, g or l multiplier on beta.

At a stopped nonneighbor pair, the two enlarged batches have
the needed independent laws: their incident edge sets are
disjoint and at least one free edge remains in each color of
(D1). Complete the other matrices, polynomial shares and port
aliases from the full supplied packet tapes. A translation
of a free uniform column in (D2) preserves its law; copy the
same Q160 factors and switches to the mate. Grouping and
issuing private encodings happens **inside** the completed
postprocessor, except for the actual challenged fields.
At a completed branch a surviving tree edge contributes only
its two table values, with the same response and prescribed
translation. Each simulated target's setup, encoder, companions,
checking and dummy use that edge only through the supplied
answer. Unexposed target ports are not requested in order
to form a private master or any companion. Recompute the
whole affected publication at the ordinary switch. The
parent-independent internal exposed pair still uses only one
color share. Thus the absence of private target data is
consistent with the stop rule that *does* require full inputs.

## 4. Physical accounting and boundaries

The row header K T^4, tile record T^4, and two axis records
T^4 cost at most K T^4+(m+2M/W) T^4 bits per row before
copies, within poly(n) M/T. The stated **total unfolded**
occurrence counts give at most

    poly(n) [T^8 M/W + K^3 + T^8 + M/T]

global alternatives, since m<=M/W, K^3<=2^(3b/4+3) and
W>=T^1024. This covers the D bits as global controls, clear
one-packet fallback and padded corrections. T occurrences
up to poly(n) of group bits plus U,U0 give
poly(n) g (T+2)=poly(n) T^2 batch alternatives per subbank.
The selector may be public but its scans still count. As a
raw bit check, (I/r) g M T = I M/T group bits. The literal
scalar cost at the inherited menu interface is

    2^o(n) [(I+J) M/T + (I/r)(r+J) T^2]
              <= 2^(h-v+o(n)).

The first term uses I<=J<=2I and the second uses r=T^3.
As in Q159, addresses are restricted to common name
representatives and each alternative pays the stated row
flags and program copies. A fixed scheduling convention
for the **named controls** matters: if a row secretly
indexes an arbitrary new D or group control at a leaf, a
multiplexer must be paid for after unfolding. The Q228
sufficient layout reads fixed addressed bits, not an
unpriced RAM or a separate layout per row. The constant
product depth / long parity rule is the existing five-state
one, not a bound on general Boolean circuits. T=1 is
outside the asymptotic saving; use the existing bounded
small-size and padding conventions.

No FE premise follows from any of these steps. The only
inherited inputs here are the earlier ordinary binary
decision comparisons at the specified scales, the separate
higher cycle, frame, array and outer dependencies and their
respective independent inputs. This check neither replaces
nor assesses them. In particular no generic FE security term,
evasive or decomposed input, pairing construction or iO
oracle has been used. Conditional xi=1/(4*65536) and
eps=xi/[144(8+xi)] are the previous ones. Only a negligible
whole-word conclusion at enlarged sizes could telescope over
fresh calls. **First gap:** an actual Q228 publisher at these
budgets with the stated joint comparison and honest utility.

## 5. Anchor addendum (Q228 Sections 6-7)

**Keep as a separate transfer.** Write p0 for the designated
anchor, and let X be the desired pre-U0 answer. At the change
use X=V_i+U0, with the supplied answer replacing V_i in Sim.
The encoder's raw answer is X on the first list, X+U on the
second. For the map

    B_U(Y)=Y+U Y[p0]

we have B_U(U)=0, since U=0 or U[p0]=1. Consequently
B_U(X+U)=B_U(X), and both sides restore X by adding U X[p0].
The extra bit **must be X[p0] on both sides**. In particular
Sim need not use the anchor of its own encoded list for that
extra field. This also handles arbitrary supplied answers as
an identity of desired values without imposing Sim accuracy.
Addition of two identical restoring strings preserves the
error pattern, so all checks and the dummy convention are as
in Section 3. The bit of every companion is determined by the
same first pool and its actual row. The same-master experiment
must use the anchored companion encodings as well.

The anchor index is a function of U, costing O(log M) bits
if explicitly retained. The restoration outside the decoder
uses one more global row bit and one more occurrence of U,
with no D[p0,:] scan. This charge does not include computing
the anchored question *inside* any proposed decoder. For the
encoder in [selector-panels](selector-panels.md) that work
can all be done on the encoding tape. The direct 0/1
comparison for an arbitrary method does not imply a comparison
with changed argument bits. No additional premise is provided
by the references or finite identities in Q228 Section 7;
none is used for this check.
