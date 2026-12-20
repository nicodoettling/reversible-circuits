# Outer comparison B conversion, 2026-12-19

**Verdict: keep the internal conversion, conditional on its interfaces.**
There is room for every fixed positive scalar saving. The old numerical
exponents and fixed 106-tuple search do **not** carry over literally.
The grid and recovery do not require a stronger than negligible-in-N
comparison. This review does not construct the Q9 publisher, derive the
array guarantees, verify a primitive or certify the external shuffle
theorem. In particular it is not a deduction from scalar correctness
and privacy alone with no array input.

## Sources and boundary

[December plan](../plan.md):10-25 and [Q9](../common-affine.md):262-282
govern. Source directory, uncommitted in campaign/xio-pairing-free-20261219
at base 1172f728be6dc00b0588a6f7540a22a2a9962d60:

    /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/worktree/experiments/20261219-xio-pairing-free

From that directory `sha256sum -c freeze-v2.sha256` returned 15 OK.
This identifies texts only. Below T = theorem-v1.md sections 1,3-7,
A = addendum-v1.md:11-18, D13 = direct/array-v1.md:41-71. Relative
to ../../../inputs/prior (frozen prior material, campaign/xio-b-round2-20261219
at the same base per D13:53), Q1, Q2 mean query-v1.md, query-v2.md,
G1 = grid-v1.md, G2 = mask-compiler-v1.md sections 2-3, CT and Thorp =
B2/cm-thorp-v1.md and B2/thorp-v1.md, B3 = B3/conjugate-v1.md,
B1 = B1/blocks-v1.md. Use only deterministic arguments and explicitly
listed output interfaces. No old scalar proof, game, group premise,
or additional implication from the prior theorem or addendum is imported.

Fix a public polynomial s, N=2^n, any equal permutations given by two
possibly different length positive NCT lists of length <=s(n). Rightmost
acts first. No clean data, extra output wires or external setup. For any
polynomial q in N compare q fresh full words on the same side, both
sources and all public parameters, for classical nonuniform poly(N)
tests uniformly over pairs. The inputs needed by the conversion are:

* Use the requested conditional scalar conclusion: each h in [n/4,n-3],
  same public o(n) depth bound, equal Boolean functions, bounded poly(N)
  work, exact whole A5 product on every tape after verification, fresh
  calls, length B_h <= 2^((1-sigma)h) up to polynomial factors. Use
  sigma=xi/2 if xi is Q9's *predecoder* saving, sigma=xi if already the
  final scalar saving. Denote the one-call gap by delta_sc(h).
* From the separately reviewed array/threshold stage take the T:67-81
  interface: an acyclic bit BP of at most M nodes on h selectors yields
  T0 masked permutation matrices on W states represented by F whole
  five-state entry lists of length B_h. Product moves the bank-zero
  start exactly on acceptance (the internal state action is prescribed);
  each step is a permutation on all inputs. Compare the entire collection
  for equivalent BP inputs at cost delta_BP(h). No shared private seed
  is released. The outer argument needs the uniform maximum gap and
  exactness even for the constrained, punctured and exceptional descriptions.
  For clarity the expected T:19-20 interface bound is

      l=ceil(log2(n+2)), k=ceil(sqrt(n)), M=2^ceil(n/l^7),
      W=2M+8, T0=16M^2+4M+6, F=T0 W^2,
      delta_BP(h) <= min(1, 2^h [3F delta_sc(h)
           + 2(2ceil(h/k)+1) eps_H + (T0-1)W(W-1)2^(-n^2-1)]).

  This is an interface budget, not a reproof of scalar-to-array.
* For actual **mask coins** require D13:43-49's fixed-address joint
  frontier switch, exact off-list evaluation, and separate full inner
  switch-array replacement. In the notation of that interface

      b_ext=ceil(16n/k), z_max=1000(n+2)^2,
      eps=2 b_ext z_max eps_H,  eps_in=eps_H.

  Take u=poly(n) seed bits sufficient for each signed prefix, injective
  e=4n local indexing, and uniform poly(n) fan-in-two evaluation depth
  O(log^2 n) on seed and address, or the same BP resource bounds below.
  Use the supplied negligible costs for full nonuniform budgets. Marginal
  uniformity of queried bits is not this interface. The full-array
  comparison does not expose a generating seed. Only one fixed puncture
  set at a time is needed. The remaining analytic input for independent
  switches is stated below.

## Literal controls and even transitions

**Checked (T:81-103, A, Q1 sections 3-6, Q2 sections 1-4).** Choose a
computable rational 0<chi<min(sigma,1), e.g. xi/4 for rational 0<xi<1
under either convention. For a conditional triple on at least three
target bits, specialize at most ceil(log2(2W+5)) extra selectors, over
O(W) assignments, after any nine ordinary pins. This fits since h>=n/4
and log W=o(n). Use those bits and the target as two W-state banks,
three anchors and two parity points. For a true entry u->v swap 0:u
with 1:v and swap the parity pair. Follow the W successful exchanges
by W similarly paired aligned exchanges. Bank zero gets exactly the
matrix; the parity pair cancels. No inverse-product claim for bank one
is needed. For the resulting action U, A'=(s b)(c e), B'=(b c e) on
the start s and fixed anchors, [U A' U^-1 A',B'] is identity if s is
fixed and (b s c) otherwise. Indeed the first argument is then
(b s U(s)). Relabel these three points to the desired extended target;
other assignments' helpers need not be disjoint, only the final triples.

Each paired swap uses two triples, a triple uses two 5-cycles, and
each branch of a five-state instruction on the selector-extended target
needs at most two triples **per branch**. Q1:59-67 gives O(n) NCT per
literal triple: send the two independent differences to unit vectors,
use the squared product of balanced flips with one common point, undo
the affine map. The two dirty ladder passes differ exactly by the control
product; with one spare repeat the half-toggle and its guarded use twice.
All destinations outside the triple return unchanged. Hence the cost is

    O(n(B_h+1) T0 W^3) <= poly(n) 2^((1-chi)h)

eventually, since log2(T0 W^3)=O(n/l^7)=o(h). This is a gate charge,
not an independent publication for each physical copy. Linear XOR
of many predicates uses equal double swaps and two relabelings of the
whole parity; bounded fan-in depth O(log n) above it costs poly(n).

Set the following new public parameters consistently:

    alpha=chi/(2+chi), eta=alpha/8, gamma=1-alpha/3,
    b=floor(alpha n), m0=n-b, C=2^b, htag=b+ceil(eta n),
    h1=floor(htag/2), h2=htag-h1, dtag=floor(1/eta)+1, Ktag=2^dtag.

For an even transition H use affine labels x=A_in u, y=A_out H(u).
At boundary i bucket by i high y bits and the remaining high x bits.
Tags use disjoint low h1,h2 bits of x,y; order by tag then u. Q2:15-43's
variance bound follows by affine one- and two-point sampling. The expected
forbidden tuple count is <=16m0 N^(dtag+1)2^(-dtag(m0-1+htag))=o(1).
Conditional row choices minimize variance divided by four times its
bound plus this count. With filled span dimension r and intersection
j with the annihilator of dtag differences, the next constrained row
has 2^(n-dtag)-2^j choices; for unconstrained growth of the intersection
use 2^(n-dtag+r-j)-2^r. These are exact polynomial-size counts. A larger
tie than Ktag allows greedy extension avoiding both affine spans.
Search costs N^(dtag+O(1)) poly(n) by direct enumeration; bounded-pattern
projection and rank logic can use n^O(Ktag^2) operations. Both are fixed
powers for fixed chi, not uniform polynomial degrees as chi tends to zero.

After discarding the last two slots on either side, dyadic prefix
discrepancies D_g satisfy sum_g(D_g+1)=O(poly(n)N/sqrt(C)). For each
transition enumerate records in tag order. Each retained rank k in
source f with k<=C-D_f-6 and destination rank j in [D_g+6,C) survives:
after r departures its position k-r stays below the boundary pair,
and after v arrivals C-v+j stays in the destination suffix. These
inequalities use processed counts in [c-D,c+1+D] for coarse tag c,
including ties. The exchange of source zero and destination last
connects the two formulas even in the same pile. The final **addition**
of the retained destination count modulo C sends it to j, away from
the sign swap. Union over logical failures costs poly(n)N/sqrt(C).

The time order in A:13-18 matters: A_in, input sort, sweeps and offsets,
inverse output sort, A_out^-1, then the left even correction H times
the inverse of this realized word. Endpoint insertion j counts earlier
original keys. Translate by C-1-j, rotate the counted suffix and undo
the translation; the last two slot labels translate below the cutoff.
Q1:77-103's edge parity is the parity of the number of eligible upper
prefixes. Mask by the largest endpoint before using the signed difference
modulo 16C. The nine temporary pins provide four high arithmetic bits,
two isolation bits, one dirty guard and two spectators; each pattern
is restored outside its selected triple. Interior intervals have fixed
cutoffs: dyadic ranges of upper prefixes give polynomially many flips.
Move odd full swaps past fixed operations by conjugation and pair at
the end of an even event. No factor C per such event is needed.
All remaining discrepancy is corrected by pairing swaps in cycle order.

Use forward/inverse restricted coordinates once per candidate, then
reuse literally. At endpoints h=m0, and inside h=max(i,m0-i-1);
the remaining common bits are tested outside those programs. These h
are in the required interval eventually. A tag fixes at least h1
additional positions on the enumerated side. Singleton projection
tests separate each member using <=Ktag-1 coordinates; a spurious parity
point has a nonempty symmetric difference isolatable with <=Ktag
coordinates. Deduplicate and rank with fixed bounded projections.
A sufficient number of independent BP collections per transition is

    J_Q = 2 n C + m0 n 2^htag 2^(n-ceil((m0-1)/2)-h1).

The counts are for endpoint low labels and (transition,tag,completion),
each times n coordinates. Other pins specialize those same outputs.
The prepadding exponent is at most

    max(1-alpha/2, 1+(alpha+eta)/2-chi(1-alpha)/2,
                    1+alpha-chi(1-alpha)) + o(1)
      = 1-7alpha/16+o(1) < gamma,

from the sparse correction, candidate cost and C^2 insertions respectively.
Pad each transition to L_H=2^floor(gamma n). Semantic choices depend on
H, never its spelling. One equal-transition change costs J_Q max delta_BP;
use delta=2 J_Q max delta_BP for a pair.

## Grid masks and Thorp input

**Checked conditionally (G1 sections 1-7; T:105-131).** Use D13:53-71's
schedule, not the older leaf cutoff or repetition numbers:

    w=ceil(n/l^10), Rg=l^13,
    a=floor(2m/5), d=2^a, mu=2^(m-2a), Hs=2^floor(m/10),
    B0=4(a+1)^2 Hs, L0=mu+B0                (interior width m>w).

In each block permute within input rows, transport with equal cell
rank, then permute within output columns. The dyadic potential is
zero on outer boundaries. Its mixed differences telescope to zero
on every row and column; cell sizes are in [mu-B0,mu+B0], with
B0=o(mu). Prefix boundaries differ by at most B0/2 from nominal;
test just the quotient and its two neighbors in either direction.
All tapes yield permutations. A point-swap comparison works as follows.

* If the input rows coincide, put the input swap on that row child.
  If only columns coincide, swap the two ports before the column child.
  Otherwise lower the occupied diagonal by one and raise the crossed
  cells by one. The potential change on (min i,max i] x (min j,max j]
  has sign -sgn(i'-i)sgn(j'-j), as checked at the four mixed differences.
  Use at most 4(a+1)^2 disjoint aligned tiles. Require in-range shifts
  and two admissible insertion ranks under equal weight L0^-2 per
  formal pair. Delete and insert by post-rotating the two row children,
  pre-rotating the columns by the inverse position changes. Other tokens
  retain order within cells, so exactly the two outputs exchange.
  Swapping the new column names reverses the sign and the deleted ranks
  become reverse marks. This is a bijection of *successful marked*
  configurations on the uniform tile domain, not of generation tapes.
* Partition by fixed ports, cells, boundaries and ranks before each
  puncture. Recompute case indicators from supplied data. Puncture
  everywhere, switch the selected values jointly, reindex on success,
  use equal-function comparison, and express success in reverse coordinates.
  Restore the distribution and unpuncture **before** removing rotations
  by child comparisons. Left swaps partition by the invariant unordered
  preimage pair. Fixed rotation prefixes are interval moves. Each
  enclosing filter reads the child's current effective action only;
  an extra unrotated version or its hidden coins would invalidate this
  step. Recompute forward and inverse uses, signs, tables and repairs
  throughout. No computational bound is conditioned on a guessed case.
* For the unresolved weight f_t use the product of analytical failure
  fractions on the original first t blocks. Move a surviving input swap
  across the next block to its two actual output images. Successful
  weights telescope to 1-f_Rg. For the residual estimate discard the
  bounded observer, guess the incoming pair and row ports anew, and
  puncture the union of possible tiles for at most nine column pairs.
  The guess event and f_t use domains outside this union. With the new
  uniform values, the endpoint loss is <=36(a+1)^2/Hs; rank loss is
  <=4B0/L0 <=16(a+1)^2/Hs since mu>=Hs^2. Switch back for the weighted
  event as well. Hence E f_(t+1) <= p_m E f_t plus additive switch
  costs. There is no independence assertion for keyed failures and
  no product of guessing costs over Rg trials.

At a leaf m in [3w/5,w] use l(1+ceil(20 n l/m)) coordinate sweeps.
The **only shuffle input** needed here is eventually centered density
L2 norm <=1 relative to uniform on the *whole symmetric group* after
l sweeps, on 2^m labels, coordinates visited in order with independent
fair pair switches in every layer. The fixed-sweep convergence cited
in Thorp:5-7 (Signed tensor densities and diagram budgets for the
Thorp shuffle, Corollary 1.2 as cited there) would imply this by
contraction. That external statement is not checked here.
Inversion preserves the norm. Individual-card
bounds do not supply this input.

For completeness let K=2^m. Convolution by that centered density has
Hilbert-Schmidt norm <=1 and kills constants and sign (one fair switch
balances parity). Each positive squared singular space is invariant
under opposite translations. Under K/2 disjoint swaps, a nonconstant
simultaneous sign pattern gives at least K/2 orthogonal patterns by
permuting pairs. Otherwise all double swaps act trivially by conjugacy,
so all triples do using two spare letters, leaving only constants and
sign, impossible. Thus the operator norm is <=sqrt(2/K). The extra
ceil(20 n l/m) independent blocks give

    v_m <= (1/2)(2/K)^(ceil(20n l/m)/2) <= 2^(-5n l)

in total variation. This uses T's extra initial block, not the older
sweep count. Puncture one exterior seed, switch it to uniform, replace
the active leaf by the canonical effective table and inverse, deleting
the seed, then use the full inner array comparison. No filter retains
its switch bits. Absorb the fixed swap into this table on the changed
side. Uniform full permutations are translation invariant; the ideal
comparison costs <=2v_m. Reverse the replacements.

**Implementation price (G2 sections 2-3, CT sections 2-4, D13:43-71).**
The child width is m-a; path widths sum to <4n with O(log log n)
levels. Only one child is selected per high label and stage, so
(4Rg+4)^O(log log n)=n^o(1) chronological stages suffice. The high
labels together need <=n bits, block names O((log log n)^2), and
dyadic names fit the 16n layout. Exterior frontier size is bounded by
b_ext z_max 2^k seeds plus explicit entries. Traversing the selected
formula after frontier choice takes depth O(sqrt(n) log^2 n). Ordinary
boundary bits use a constant number of substitutions of signed sums,
comparisons or rotations with short carry state. Fixed extra swaps,
suffixes and inverses fit the same schedule.

At most 24 n l^2 switch layers split into O(n^(2/5) l^2) chunks of
<=ceil(n^(3/5)) layers. With a fixed flip history the switch sees input
literals and true key bits, so the chunk polynomial degree is at most
1+ceil(n^(3/5)) 2^O(log^2 n); precisely one history survives on Boolean
data. Use the D13 binary extension field with O(log^2 n) bits and more
nonzero points than that degree or m. For arbitrary old scratch Y,
interpolate a chunk at zero along V_prev+rY: scale, recursively add
the previous true vector, accumulate the weighted chunk in the other
array, undo, unscale. Recursive additions preserve the opposite array;
earlier key calls restore both and never query non-Boolean key inputs.
An exceptional table uses one degree-m chunk without any earlier call
while enumerating. Two shared arrays cost O(w log^2 n), with additive
O(w) table scratch. Local stacks cost n^(3/5+o(1)) bits; time satisfies

    T_j <= 2^(n^(3/5+o(1))) (1+T_(j-1)) + 2^O(w).

Consequently log time and mutable bit space are both O(n/l^8).
Unroll time and configurations including hardwired address indices;
BP size 2^O(n/l^8) < M eventually even with a constant number of mask
compositions and affine substitutions. These registers are generator
state, not NCT wires. Tables for full semantic work and filters remain
outside the BP.

**Finite loss.** One contextual swap may use

    p_m=min(1,1000(m+1)^2 2^(-floor(m/10))),
    Delta_m=4 delta+2 eps+2 eps_in+2 v_m+10 2^(-n^2)           (m<=w),
    Delta_m=2^(256(m+1))(n+2)^32
             (Delta_(m-a)+delta+eps+2^(-n^2)+p_m^Rg)         (m>w).

G1 section 6 allows <40(m+1) case bits and <=8(m+1) further guessed
bits, four rotations of <=2^m swaps, and even two 2^(2m) preimage
partitions. The time slices, switches and rounding of bounded weights
fit the slack. Product of multipliers <=2^(1024n+o(n)) along a path;
p_m^Rg <=2^(-Omega(n l^3)) above leaves. The recurrence thus preserves
negligibility for every polynomial test budget; it does not turn a
single inverse-polynomial error estimate into negligible error.

## Conjugates and recovery

**Checked (B3:8-118, B1 sections 1-5, T:133-145).** For n>=4 each
NCT is even, as is a mixed flip with at least one unused position.
The other formal slots are identity or two disjoint label swaps.
For a chronological padded slot list g_i take independent interior
raw masks M_i and identity endpoints. Use P_i=(0 1)^signbit(M_i) M_i
and publish the even H_i=P_i g_i P_(i-1)^-1 separately. Their product
telescopes. For equal adjacent products g_(j+1) g_j=g'_(j+1) g'_j,
set d=g_j (g'_j)^-1=g_(j+1)^-1 g'_(j+1). The primed side with M_j d
has exactly the same two transition functions since d is even. This
costs delta. Remove d in <=2N point swaps: enumerate each flip's free
assignments lexicographically, so a remaining portion needs a cutoff
and fixed literals, or just explicit labels for a double swap.
Recompute parity of the **entire effective mask** even on odd prefixes;
neither the parity nor raw mask is a separate release. Cost per
adjacent edit <= delta+2N Delta_n.

Use these bounds for affine conjugators absorbed into the input:

    s'=s(n)+10(n+1)^2, W0=(n+1)(2s'+2),
    C0=W0 L_H, D_path=1000N(W0+1)^3.

For R X R^-1 split X using one unused bit and insert R^-1 R by
identity moves and adjacent equal involutions. Transform the two
conjugates separately, parking at most one per level. At one unused
bit X is a double swap. Move it through R by updating the four labels
and cancel R R^-1. Equal input permutations give identical leaf labels.
Reverse the steps on the other spelling. There are <2N nodes, O(W0)
operations per node and at most W0^2 identity moves per operation;
T:137's constants suffice. This concerns conjugates only; it is not
a derivation path for arbitrary equivalent words.

For the last stage write lambda=1-gamma and take

    dB=floor(lambda n/36), D=2^dB, P=D^4,
    K=2^floor(lambda n/2), J_B=dB+D-1.

Use B1's notation for blocks and bins; 4dB+3<=n and K<=N/8 eventually.
Choose output linear L by conditional pair counts for the prefix
thresholds of x in bins of y=L pi(x). A nonzero difference lands in
one bin with probability (P-1)/(N-1); the expected total squared
count deviation is <=DN. Greedy independent rows of L use uniform
nonzero completions when a difference has been annihilated so far.
Cauchy-Schwarz over <=DN/P boundaries gives <=DN/sqrt(P) wrong blocks
after exact sorting by (prefix,slot) and moving the top dB slot bits
to the front.

To implement each prefix bit, V=L pi T_t pi^-1 L^-1 uses one package,
where T_t(x)=x+x_j t, nonzero t with t_j=0. This is a linear conjugate
of CNOT; choose a set bit of t to distribute to the others. Over t a
moved point's mate is uniform among N/2-1 other moved points. Choose
the first t with <=2N/K bad three-bit contexts over K high colors by
full semantic scan. For each color take B3's six distinct local labels.
On a good context [V(a b c)V^-1,(a d e)] in the color products gives
(a Vb d) when a is fixed and identity when moved. This uses involutivity:
no other same-color context can send a point into a good one. Commuting
with (d e l') gives (d a e) in the fixed case, identity otherwise.
Multiplying the inverse by (d a e) therefore selects the moved case.
Errors per color occupy at most 16 points per bad context including
images. Bi-invariant Hamming distance gives <=32N/K total. Repair the
even residual by pairing swaps; cost per exact bit triple is
poly(n)(K C0+N/K), including eight V occurrences per color.
Reuse that one package at all slots, charging each copy. Its choice
of t and every sparse repair depend only on the common permutation.

B1:167-267 isolates the slot by commuting with a fixed triple meeting
the active triple at one point. Include three temporary high bits
fixed at each of eight patterns, then relabel on the whole local
register. The predicates now depend only on exterior data. For inverse
sorting, after placing smaller labels the position of v is v+C_v,
where C_v counts later labels preceding it in priority. Test C_v>j-v
in descending adjacent positions. A comparison is logarithmic depth;
each increment on P slots replicated eight times is even and costs O(P)
comparison triples. Up to P increments form the counter. Conjugate a
threshold toggle by the counter and commute with a double swap meeting
it only at the zero test point; the other three points have a fixed
inactive temporary bit. At zero C_v never wraps. Relabel the resulting
triple into the requested pattern and repeat for all patterns. Nothing
is initialized. Thus <=P^2 thresholds cost P^4 times the bit price up
to poly(n). Skip j=1 (at most two swaps) and pair the remaining swaps
with (0 1), cancelling j=0. The reserve commutes with j>=2, costing
at most two further points. Reverse this actual list for the desired
sort, with <=6 disagreements per bin.

Let U be L then actual sort then wire rearrangement. Complete A=U pi
within each block to Q by retaining all correct-block images and
filling missing outputs in order. With E=DN/sqrt(P)+6N/P, choose anchor
h of minimum error e_h<=E/D. Apply Q_h to every suffix at once, costing
poly(n)N/D by path swaps borrowing a prefix bit; D even permits odd Q_h.
For each j!=h use equal-suffix prefix exchange F_j followed by
A F_j A^-1=U(pi F_j pi^-1)U^-1. Each F_j is a prefix-affine conjugate
of a flip with a spare. With Q replacing A the two-exchange factor on
block j is Q_j Q_h^-1; following the common Q_h gives Q_j. Replacing
each conjugate costs <=4(e_j+e_h) disagreements, summing to <=8E.
Allow all N/D anchor points, apply U^-1 and add E. The final left
repair pi times the inverse realized permutation is even with support
<=N/D+9E. This works also for an identity source and a perfect bin sort.

## Final accounting

**Conditional conclusion (T:147-161, adjusted).** The unpadded length is

    poly(n,s) [ N/D + D P^4 (K C0 + N/K) ].

Since DP^4=D^17, its exponent is <=1-lambda/36+o(1).
Take rho=1-lambda/48, Lout=2^floor(rho n): the final saving is
alpha/144, e.g. xi/[144(8+xi)] when chi=xi/4. Use rational lower
bounds if needed. No constants depend on the input spelling. Each
literal positive NCT has g=2+3ceil(log2(n+1)) label bits. Gate count
is Theta(N^rho); serialized length is **g Lout** bits, not Theta(N^rho)
bits. Both retain a fixed saving. If the public length unit is bits,
choose floor(2^floor(rho n)/g) gates instead; the strict slack persists.

Pad actual transition and final surpluses (eventually >=6) by doubled
NOTs, first using the five-gate identity X_a CX_ab X_a CX_ab X_b for
odd surplus. For finitely many exceptional n>=2 choose the canonical
shortest equivalent list by length-lex enumeration and pad to s(n)+6.
At n=0 use empty; n=1 needs empty or NOT according to the endpoint
(fixed public length across both permutations is impossible). Finite
cutoffs concern deterministic dimensions and length inequalities,
not a convergence rate or security threshold.

Use J_B independent conjugate packages per sample and deterministic
reuse including every affected inverse, correction and padding.
For t_BP,z_BP,r_BP the per-collection time, space and coins, and
t_M,z_M per mask, sufficient sequential costs per word are

    time  Aout + J_B ((W0-1)t_M + W0 J_Q t_BP)
    space Aout + max(z_M,z_BP)
    coins J_B ((W0-1)u + W0(J_Q r_BP + floor(L_H/2))) + floor(Lout/2).

Here Aout includes tables and stored outputs. Apart from the searches
above, B1:337-351 uses poly(n,s) times O(N^4+N(Lout+J_B C0+1)) work;
allow all J_B W0 transition searches, gate processing and full scans
additionally. All costs are poly(N,s) for fixed schedules. The Q9
scalar calls within one T collection number F, not the counted gate
copies. The final comparison bound is

    min(1, q J_B D_path (delta + 2N Delta_n)).

For test size Ttest, pair and public length Lpair, a sufficient size is

    S=Ttest+Lpair+q g Lout+2Astar+c_machine(Astar+1)^2+10,

where Astar bounds auxiliary bits and steps of one complete challenge
context, including all filters, other calls and dependent regenerations.
Use one quadratic multitape simulation, not repeated squaring. All
private description couplings are used only at equal functions;
challenge-dependent labels are recomputed, not hardwired. Intermediate
pairs and fixed guesses are covered by the same uniform bounds. Take
maxima over h, both directions, addresses and descriptions at that
budget. For nonuniform bounds a violating maximizing sequence would
itself be an admissible sequence. Since h>=n/4 and all total losses
are poly(N,q), negligible in N at **every** required polynomial size
suffices; negligible only in n would not. This closes the outer
bookkeeping, not the remaining scalar, array or external dependencies.
