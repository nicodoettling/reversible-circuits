# Q72 transcript audit and an inverse-power variant

20 December 2026. **Keep, conditional author argument.**
[Checkpoint](five-audit-checkpoint.md). [Q72](../five-labels.md),
December B, N=2^n, rightmost first. No blocking issue found in the
requested sections. I use the one-row accuracy estimate of Q72
Section 5 as an input here; its review is separate.

**New rate.** With the ordinary local Boolean generator already
allowed in [Q9 Section 2](../common-affine.md), the *same* Q72
publisher task suffices with beta <= N^(-epsilon) for **any fixed**
epsilon>0, eventually at each enlarged nonuniform poly(N) size.
No decrease in the required gain or change in the challenge, and
any fixed final scalar saving below gamma/2 remains possible.
This trades away Q72's independence from locality, not its
unrestricted scalar scope. The local generator used below is
independent of D,Z,R; those can still have arbitrary evaluation
complexity within poly(N). The initial publisher is still missing.

## 1. Checks and the useful simulator

* Q72:21-85. The modulo error bound follows by summing the cell
  discrepancies (each residue has at most one count of rounding).
  Uniform a_0 makes each single label uniform; hence centering
  works exactly in the ideal sampling convention. In an actual
  reversal carry the negligible rounding error, or use half the
  gain. The challenge includes both full label keys and the pad key.
* Q72:87-116. The stated commutator is (1 2)(0 1), a 3-cycle.
  The normal closure argument is in S5; the conjugators need
  not be even. In each conjugate the two conjugators together
  have even B count; replacing C^f by (C^f B)B and bare B by
  C^0 B preserves parity. Pad to one even **worst-case** length,
  not a length chosen from the private row. This also covers
  constant and empty words. B never appears as an A5 letter.
* Q72:118-166. With j=y XOR p, the first label is precisely
  C^(-f_l(j)) S_l(j) Z(d)_y, the second is S_(l-1)(j) Z(e)_y.
  This proves (72.4) in the stated order. At T=2 the two incident
  frames are distinct within one call, though reversed at the
  other position. Conditional on p the two affine coefficient
  changes and the offset translations are bijections. Thus in
  the switch sample p independently and complete all uses of
  both given frames and probe seeds. Do not separately redraw
  either neighbor. No p or probe side information is passed to
  the internal bank besides its specified public input.
* Q72:168-208. Programming uses a fresh pad before that marked
  key is used. At a switch the given bank tape must generate
  *all* other rows there. After the last switch keep the probe
  seeds; the frame keys are no longer used outside (72.4).
  Replacing a D table once handles all shifts, both neighbors
  and every trial. The uniform arrays stay iid after the common
  shifts and multiplications, conditional on their coefficients
  and offsets. The displayed Q recurrence telescopes to Q_T=1
  and fixes every L, not only its product. Thus (72.5) holds.
* Q72:268-302. For a general binary predicate on the product
  first use [Q47 Section 3](../redundant-frames.md) at constant
  factor. Count all control options; use binary indicators for
  five-valued probes. The substitution costs one reindexed
  column per option, and the balanced decoder above the calls
  costs 2^O(log(K+2)+log(T+2)). The price is as stated since
  log K,log T=o(n) there. Verification and fallback cost at most
  two endpoint failure probabilities; no intermediate test has
  to verify an altered transcript.

In fact, for a single fixed row list of length T with answer
table U, there is a channel S(U) producing the shared public data
and selected row transcript within gap

    T [ K (eps_R + beta) + eps_D ] + negligible.                  (1)

Use the marked experiment at the end of Q72 Section 4 with
independent uniform frames and any canonical list of product
C^U (all other factors identity). The list here need not have
normal form: only the L tables are used. Standardize the true
cycle to C beforehand. Uniform finite draws can be rounded as in
Q72. All other rows are a common computation from their own
inputs, the shared data and fresh coins. Bound (1) is uniform
for **fixed** lists by nonuniform hardwiring. It also holds for
T polynomial in N at its displayed loss, as does Q72's one-row
failure bound with that T. The simulator need not produce a short
description of U alone: its public data may depend on U.

## 2. Small address circuits without assuming an index oracle

Fix a large constant integer s with 4/s<min(gamma,epsilon)/2.
We can take it still larger for any desired final saving.
Construct an auxiliary generator G to J=2^b bits. Split the b
address bits into s digits of lengths b_i differing by at most
one. Start with s axes each of length k0=2^floor(b/s^2); thus
the initial seed length k0^s is <=2^(b/s). In order along each
axis i, on every line apply the independent-input generator of
Q9 to expand length k0 to length 2^b_i, using a constant number
of compositions and truncation. Here 2^b_i means 2^(b_i).

At the uniform input to a stage the lines are independent.
Replace their outputs individually by uniform, computing the
later stages on this new array. This proves negligible ordinary
gap for G: poly(N) replacements, and k0=N^Omega(1). The final
dependency count and binary degree are constants depending on s.
For fixed seed the bit as a function of its address has bounded
fan-in depth <=2b/s+O_s(log n). Indeed for every digit look up
its constant-size local truth table and constant list of predecessor
indices in parallel by equality tests and balanced OR. Along a
path through the axes, the digit for each still unprocessed axis
is unchanged. Thus all path indices are concatenations of these
lookup answers; no sequential chain of s table searches is needed.
Select the seed bits by a second scan of length k0^s and combine
the constantly many bits. The small public tables come from the
actual local circuit descriptions; no efficient indexing premise
was used.

Take the original Q9 uniform garbling, using one independent G
stream across the J addresses for each raw coin position.
Write F(v) for the vector of all E=2^o(n) output tables of that
garbling, with v the private inputs and these seeds. Its binary
degree d>=1 is bounded by a constant. For fixed v each output
offset needs only constantly many stream bits, private bits and
public inputs as in Q9, so has the same depth bound up to O_s(log n).
With fair raw coins its joint law is simulatable from the row
answers by Q9 Section 3. No public call sees v.

## 3. One graph for the whole garbling

Set t=ceil(log2(n+2)), m=d t+1 and use the nonzero binary m-vectors
as vertices of a complete graph, P=2^m-1=poly(n). At each row
evaluate a random binary multilinear polynomial of degree <=t,
constant v and independent uniform vector coefficients otherwise.
Write v_i for its evaluations at the vertices. Any <=t are
independent uniform for fixed v: isolate a chosen point from zero
and the other points by a product of <=t affine linear factors.
Moreover XOR_i F(v_i)=F(v), because each output has degree <=dt<m
in the evaluation point and its sum over the full cube is zero.

For each edge draw an independent vector of E seeds for G, private
to the row. At each vertex i form the vector of J-bit tables

    U_i = F(v_i) + XOR_(edges incident at i) G(edge seeds),

with G acting separately per offset. Thus XOR_i U_i=F(v).
Issue each offset of U_i by Q72 with fresh independent calls;
all public randomness for one call is shared over rows as in Q72.
Use 2n^2+1 independent repetitions and majority per answer before
XORing the vertices and decoding the original garbling. Give
each repetition its own independent public data. Use the fixed
layout including all vertices, offsets and repetitions.

The additional parity over poly(n) terms adds O_s(log n) depth.
Consequently the Q72 lists can use one public even length

    T <= 2^(4b/s+O_s(log n))

by whole-product expansion (four copies per binary depth).
Use (1) jointly for **all offsets and repetitions at one vertex**
by a telescope. For fixed vertex data let O_i be its raw channel,
S_i the product of the simulators at U_i, and Delta_i=O_i-S_i.
The gap of each Delta_i is <=N^(-epsilon/2) eventually by (1),
since E,K=2^o(n). Likewise the Q72 one-row failure estimate for
a single repetition is o(1) even at this T. Conditional on all
the original data, shares and edge seeds, repetitions of the
actual calls are independent at that row. Thus majority and the
union bound give negligible error, including after all rows.
Final verification and exact fallback are unchanged.

**Physical cost.** Do not expand a general depth-O(log T) Boolean
decoder with an unspecified constant when T is this large.
The five-by-five permutation or default at a position is determined
locally at cost 2^o(n) above its K trials. Multiply T recovered
permutations by a balanced tree: each output bit is an OR of
five two-input ANDs on entries (depth <=4 per level). This gives
at most O(T^8) copies per final entry via commutators. Even
charging T separately for the calls, total packed length is

    <= 2^(h-gamma b+36 b/s+o(n)).

Here log E=o(n), the outer garbling decoder has depth o(n), and
all other multiplicities are polynomial in n or 2^o(n). Choose
s also with 36/s<gamma-2 xi for the desired xi<gamma/2.
Every search, simulation and honest expansion takes poly(N) work.

## 4. Why the signed terms cancel

Compare one row at a time **before** verification. Conditional on
the shares, private inputs and edges the vertex channels are
independent. Include the public data at each vertex in its channel,
not as independently fixed advice. Regenerate other rows from these
data, using their own inputs, as common postprocessing. Expand
O_i=S_i+Delta_i in vertex order, stopping a term at its t-th
difference, leaving later channels real. There are at most
(P+1)^(t+1)=2^O_s(log^2 n) terms.

**Stopped terms.** For any fixed desired exponent c, keep a fixed
q<t of the differences with q epsilon/2>c+3. Expand all further
differences into their two branches (<=2^t overhead). Conditional
on the data the q independent signed channels give gap at most
2^(q-1) N^(-q epsilon/2) plus arbitrarily small inverse-power
error. To see the product estimate, for a [0,1] test integrate all
but the first difference; its conditional signed expectation lies
in [-a,a] by the previous estimate with one fewer difference and
any fixed first output. Estimate it to mean absolute error N^(-D)
by direct samples of the 2^(q-1) branches. Clip to [-a,a],
scale to [0,1] and test the first difference. This costs <=2a
times its gap plus O(N^(-D)), allowing dyadic rounding, as in
[the two-sign proof](xor-leaf.md) Section 3. Take D>c+4 fixed.
Each step needs only polynomial-size tests since q is fixed; the
uniform bounds hold over hardwired vertex data. Neither q nor D
enters the issuer. The 2^o(n) term count therefore preserves
negligibility for every c.

**Completed terms.** Expand the fewer than t differences on the
set A into unsigned branches with their signs. Expose v_i for i
in A and all their incident seeds, also at a simulator branch.
This joint law is independent of v. Outside A only simulators
remain. These need just U_i, so replace the vector streams on a
spanning tree of the complement by independent uniform tables,
at negligible cost by the ordinary G hybrids. No tree seed is
needed at an exposed vertex. Conditional on all other data the
remaining U_i are now uniform subject only to

    XOR_(i outside A) U_i = F(v) + XOR_(i in A) U_i.

This follows by leaf elimination, including separately at every
address and offset. Hence every resulting unsigned expectation
can be generated from F(v) alone and public parameters: draw the
exposed data, compute their channels, split the indicated sum
uniformly, and use S_i elsewhere. No signed sum is sampled by
the honest compiler. Keeping all offsets together avoids taking
a product of separate signed expansions over E offsets.

Finally replace the raw G arrays inside the one F(v) by fair
arrays in each such expectation. No private seed for those
arrays remains. Q9 gives identical garbling laws for equivalent
rows. Reverse the changes on the other side. The total number
of unsigned terms, rows and hybrids is poly(N); the ordinary
generator losses and rounding costs remain negligible. This
proves the stated inverse-power variant conditional on the Q72
publisher with that weaker bound, Q72's accuracy estimate, and
the indicated allowed ordinary generator. It does not show
constant beta suffices or remove the publisher requirement.
