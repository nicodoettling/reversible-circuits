# A single random graph key on pure products

21 December 2026 on 146675c with direct drafts.
[Checkpoint](selector-graph-checkpoint.md), [Q228](../selector-keys.md),
[Q160](../fair-tiles.md). **Unconditional forward reduction, not
comparison for the new message.** No assumption or recovery step.
This uses the supplied factors, even at setup-to-encoder conversion.
All displayed linear algebra is binary.

Use the [contract](../plan.md): positive NOT/CNOT/Toffoli words
(distinct wires, rightmost gate first), every fixed polynomial
source bound, N=2^n, bounded poly(N) generation, exact on every
tape on the same wires with one length Theta(N^(1-eps)), constant
eps>0. Compare the full words given both equivalent inputs even at
unequal lengths, nonuniform poly(N) tests, poly(N) fresh calls and
negligible gap in N. The constant budgets here refer to the
intermediate Q228 experiment, not that whole-word conclusion.

## 1. New experiment

Keep Q228's n/4<=h<=n-3, b=ceil(h/2), M=2^(b+o(n)),
W=2^floor(b/64), T=2^floor(b/65536), l=T^2, K=2 k_b,
k_b=2^(2 floor(b/8)), d=l(R2+2n^2)<=T^3 eventually. Write

    k=K+1,  L=n^2,  a=K/W^2,  M'=M-L(K+W^2).

Here k is a local width, not an earlier stream dimension.
All tile counts are integral eventually, M'=M-o(M/T), and the
following **single fixed panel** is used in the new experiment:

* P consists of a full W by W tiles and the first entry on one
  more tile. Thus P has k bits, in fixed order.
* R consists of M'/W^2 other full tiles, in fixed order.

Sample just the Q160 product tapes on these tiles, in two ordered
lists of l packets each including disabled lanes and their coins.
Use the first list, second list and l-1 companions of Q228 with
exactly the same overlaps. No D, linear seeds, selector or hidden
side bit is used in this experiment. For a supplied list X denote
its concatenated product AB on P by p(X) and on R by f(X).
Use the full extra tile's factors, but only its first entry in p.
Write

    u=p(X0)+p(X1),                  w=f(X0)+f(X1).

Choose a public M' by k matrix E. Independently for each j in R
choose e_j uniform subject to

    e_j u=w[j].                                               (S1)

If u=0 take independent fair rows instead; use this harmless
exception as part of the law. This generation is **proof only**.
Setup is given E and the fixed format, not u,w or the lists.
An encoder gets just one supplied product tape in the same form
as Q228 (masked columns, no requirement to receive disabled
raw coins). Both sides run the **same, unlabelled** encoder.
The desired reading on R is

    f(X)[j]+e_j p(X).                                        (S2)

There is no choice of function left at an address. The two
tables in (S2) agree for u nonzero. The encoder for a companion
uses the corresponding actual companion products.

Compare setup output and the entire l encodings when changing
X0 to X1 at the designated slot, given E and the original
product tapes of both lists including all inactive coins. Include
the other l-1 encodings with their exact prescribed overlaps
and fresh coins under the same master. If setup is public and the
encoder has no private state from setup, **omit all companion
outputs from this test**: the test regenerates them exactly.
This last simplification is not valid merely because E is public.

It suffices to attain at the enlarged polynomial sizes

    absolute Boolean gap           <=1/(256 C),
    honest Pr[>M/T errors on R]    <=1/(1024 C),  C=2^100,       (S3)

at the physical prices of Section 4. In particular use M/T,
not M'/T, as the budget. The weak direction of this reduction
requires no guarantee about other key distributions or arbitrary
inputs. Algorithms must be bounded and total on those inputs.

## 2. Forward implementation inside Q228

The Q228 setup knows D,U. Write H=[D | U]. Reserve the first
L(a+1) tiles in L disjoint panels each having the format of P,
including the whole extra tile in the reserve. R is the remaining
set of tiles and is independent of which panel succeeds. Choose
the **first** panel P for which the k by k H_P is invertible.
In this notation P excludes the unused part of its last tile.
Form privately

    J=H_P^(-1),                E=H_R J.                        (S4)

Use the setup of Section 1 on E. Neither selection nor (S4)
requires any packet. In particular the operation is defined
even if U was formed from an arbitrary supplied answer.

The actual selected Q228 answer for input (A,B,z,sigma) is
Y=F+H c where F=AB and c=(z,sigma). Issue Y on the **whole**
reserve by a fixed scan, and the header J Y_P. Use the Section 1
encoder on the indicated products, with no side label. On R add
H_R (J Y_P) to its read. The identity

    F_R+E F_P + H_R J Y_P
      = F_R + H_R J H_P c = Y_R                             (S5)

is pointwise on every tape. The reserve data and restoration
header are literally common under (228.2). This uses the
**selected** answer, not the raw list answer at the second end.
For off-law arbitrary input the same algebra applies if a panel
exists. On no panel use fixed-layout clear Q228 reads (the
sigma bit may be used there); charge this whole event in the
comparison. Do not select any master by conditioning on success.

## 3. Exact conditional law and full comparison

For the proof only let Z be the sum of the two supplied list
seeds, and put B*=F0+F1 on all tiles. Then

    H=[D | B*] N0,       N0=[ Id_K  Z ; 0  1 ].

Thus a panel succeeds iff [D_P | B*_P] is invertible,
independently of Z. On success

    E=[D_R | B*_R] [D_P | B*_P]^(-1).                        (S6)

Conditional on the full product tapes, D on the reserve, and
all seeds, D_R is still fair iid. For each row, multiplication
in (S6) bijects the possible first K bits onto precisely the
2^K rows satisfying (S1): the last column of [D_P | B*_P] is u.
This gives conditional independence and exact uniformity, not
just a marginal check on the parity. The law does not depend on
the other reserve positions. The inverse direction on a proof
tape is simply

    D_R=E D_P.                                                (S7)

In this conditional construction B*_R=w is already supplied.
One does not use (S1) to determine any missing value.

Here are details on the change from the first successful panel
to the single fixed panel law. The unconditional probability
gamma that u=0 is at most (3/4)^a. For each full tile use its
first cell and one always active Q160 base lane. Its two factor
bits are independent fair, independent of all remaining terms
at that cell. Their product has largest atom 3/4; adding the
other bits independently cannot raise it. Different tiles use
independent tapes. This argument does not require the switched
columns to be iid. Given any nonzero u, the success probability
over D_P is

    p_K=product_(j=1)^K (1-2^(-j)) >= 1/4.

Indeed the K random columns must give a basis modulo the line
of u. For the bound separate j=1, and use that the remaining
product is at least one minus the remaining sum. Thus success
per panel has probability (1-gamma)p_K, eventually >=1/8.
Failures on all L panels cost <=(7/8)^L. Conditional on the
first success being at a specified index, the product tapes of
that panel have **exactly** the unconditional law conditioned
only on u!=0. The earlier failed panels are independent draws
conditioned on failure, and the later panels are unconditioned.
The R products retain their original law. This uses the
independence of the packet tile coins, not independence of
seeds across different panels of the same packet.

For explicit bounded postprocessing of the new experiment,
abort to a fixed output if u=0. Otherwise generate independent
panels in order with all product coins and independent D entries
until success or the L-panel limit. On no success also return
the fixed output. Keep the failed panels, discard the first
successful trial and insert the supplied panel in its place.
At this position sample D_P conditioned on success with that
panel, by up to n^2 independent attempts. Use fair entries in
the rest of its extra tile. Generate later panels directly,
use (S7) and independent fresh original seeds (once per packet)
and assemble U and the other fields. All fields are now present,
including the full original inputs to Q228's test. Use the
supplied new setup and encodings on R; generate all common
restorations including those of companions. This works also
for a private master: no further call using that master occurs.
With public encoding and no companion outputs in the challenge,
regenerate them as in Section 1. All other outside computations
can now use D as in Q228. Bounded failure on the inserted D_P
costs at most (3/4)^(n^2). The dummy abort on u=0 costs at most
gamma. The same completion proves the honest utility transfer.
Even charging twice the sum of the three exceptional probabilities
gives 2^(-Omega(n^2)), sufficient for the slack in (S3).

This is a distributional identity on the complete trials,
not indistinguishability for each E. In particular one may
not erase (S1), replace E by an independent iid table in the
comparison, or simulate an absent factor at actual setup.

## 4. An addressed key row is cheaper than k separate U reads

Use the literal [Q228 Section 4](../selector-keys.md) budget.
Setup can compute arbitrary private functions of E in poly(N)
time. It may spend the allowed poly(n) T group occurrences on
selected precomputed bits at j. In addition the following
**free choice of raw public arguments within the global bill**
is available for a decoder on a single addressed e_j.

* A parity e_j x with a supplied global header x costs O(K)
  global alternatives and one group bit before fixed program
  overhead: form J x privately when x is an already issued
  field and read D[j,:] against its first K bits plus U[j]
  times its last bit. The same applies to the restoration.
* For a general fixed-depth formula, fix U[j] to 0 and to 1
  symbolically in the expression for **the raw e_j only**.
  At a leaf e_j[c] substitute the parity

      sum_(a=1)^K D[j,a] J[a,c] + b J[k,c]                     (S8)

  in branch b. Select between the two assembled formula results
  by U[j] once. This works even for nonlinear uses of the same
  row, with constant extra product depth. Every precomputed
  setup field and encoded field in both branches stays the
  one actually issued. There are not two setups or two keys:
  no second set of precomputed values, secret-dependent slots
  or off-selector evaluations is needed. The branch constants
  are public functions of D,U alone. One could equivalently
  use the Boolean identity g(0)+U[j](g(0)+g(1)) after this
  substitution. Do not charge a separate U read at every leaf.

In particular allow poly(n) K^2 total occurrences of raw e_j
bits at fixed named positions, in addition to the Q228 budget
for non-key fields. The substitution costs poly(n) K^3 global
choices and a constant number of extra U occurrences, including
copies. Use row actions for J and other fixed header data, not
a dense E table at every group. If J itself is carried, its
K^2 constants fit this general physical option bound; the
illustrative K T^4 header layout of Q228 is not necessary.
The rule for (S8) is for one current j, not hidden indexing
of arbitrary other rows. A precomputed selected bit involving
many rows can instead be charged in the actual group bank.

The reserve scan adds poly(n) K global choices, using the
fixed positions, and the flags, restoration and clear program
fit as in Q228. With the rest of the indicated layout the
total remains

    poly(n) [T^8 M/W + K^3 + T^8 + M/T] <= poly(n) M/T

global, poly(n) T per group and poly(n) T^2 per subbank.
Here W>=T^1024 and K^3<=2^(3b/4+3). As in Q228 this uses
parity concatenation with fixed product depth and includes
disabled choices and corrections. Scalar length therefore
remains at most 2^(h-floor(b/65536)+o(n)). All arithmetic,
including dense private passes over E, takes bounded poly(N)
work. Use the preexisting finite conventions for small n.

**First gap.** The transformation eliminates the message label,
all seed fields in the compared encoder and all conditioning on
the setup except one parity per independent row. It does not
make the two supplied products coincide. Encoding (S2) by
printing p(X) and the factors has utility but no proved (S3).
An issuer that achieves both for this random graph remains
needed. Constant intermediate bounds would still require the
separate higher transfers of Q228.
