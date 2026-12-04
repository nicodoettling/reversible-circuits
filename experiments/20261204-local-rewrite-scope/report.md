# Computational questions about local circuit rewrites

Date: 2026-12-04. **Verdict: keep the local-rewrite questions open; correct the
research scope.** The public noisy encoder candidate concerns noisy membership
in an encoded subspace. Equivalent descriptions of the encoder give the same
codebook. It therefore does not assert hardness arising from local rewrites.
Its prior attack pass supplies no security evidence for the questions below.

This is a conceptual audit, not a new security benchmark. No secure parameter
schedule, reduction to LPN, or computational hardness theorem is claimed.

## 1. Exact compact model and target laws

Let n>=4 and let S_n contain each distinct NOT, CNOT and Toffoli instruction
once, with unordered Toffoli controls. All gates are involutions and
d=|S_n|=(n^3-n^2+2n)/2. Products act rightmost first. Let m=2h and let B_m be
the literal palindromes C C^-1, with C an h-gate word. Sampling C uniformly
means iid uniform gates from S_n, not type-uniform sampling.

Fix the previous compact kernel K: hold with probability 1/2; otherwise
choose r uniformly from R_m={2,3,4,5} intersect [1,m], choose a nonwrapping
length-r window uniformly, and replace it uniformly with a same-product
length-r word over S_n. If R_m is empty, hold. The original block is a legal
replacement. Every step preserves the complete computed permutation.

This is a different alphabet and window family from the all-transposition
{3,4,5} chain. No compact-gate mixing theorem is imported. A local equality
can be checked on the union of the old and new blocks' wires, at most 6r<=30
wires. Enumerating all d^r replacements therefore implements each update in
polynomial time in n, with a large fixed exponent, without deciding arbitrary
circuit equivalence. Exact uniform choice can use expected-polynomial rejection
sampling; a polynomial cutoff changes the law by a negligible amount.

All statements below expose complete literal gate lists. Their targets are
explicit sampler-defined laws, not an asserted global uniform identity law.

## 2. Decision: hide which public seed was rewritten

Sample two independent uniform h-gate words C_0,C_1 and publish both identity
seeds B_b=C_b C_b^-1. Choose a uniform hidden bit b, sample

    W <- K^T(B_b, .),

and give the adversary (B_0,B_1,W). The question is whether every PPT adversary
has negligible advantage in guessing b for some explicit polynomial schedules
m(n),T(n). **Status: unresolved family; no secure schedule is selected.**

Publishing the seeds is essential: if they were hidden and identically
distributed, the two marginal worlds would be identical by definition. Fixing
the actual transformation K^T is also essential: an unrestricted identity-only
compiler could ignore the seed and return a fixed identity circuit.

Every clean challenge computes identity on every input. Hence the information
to be concealed is the initial description's trace in the final description,
not an unpredictable evaluation. This property alone does not provide a
cryptographic primitive or pseudorandomness relative to global uniform words.

**Proved: all these seeds share a communicating class.** For any involution
alphabet, the legal length-three equality

    (b,a,a) <-> (a,a,b)

slides an identity pair past a gate. Starting at the center of a palindrome,
slide the middle pair to the front, then repeat on the residual palindrome.
For h pairs this takes h(h-1)/2 slides and gives adjacent doubled gates.
Length-two updates (a,a)<->(b,b) change the h pairs to the target extracted
pairs. Reverse the target extraction. The entire route has at most h^2 steps.
All steps have positive K probability. At h=0 the word is unique; at h=1 only
one pair refresh is needed. This is not global identity-fiber irreducibility,
a congestion bound, or a route from an arbitrary supplied scrambled word.

**Proved short-time attack on the actual random public-seed game.** For m>=2,
the probability that a step selects a window containing the first position is

    p = (1/(2|R_m|)) sum_{r in R_m} 1/(m-r+1).

The position is never selected with probability (1-p)^T. The two seed first
gates differ with probability 1-1/d. On that event, compare W's first gate
with the two public first gates (guess randomly if neither matches). Guess
randomly when the seed gates agree, and use a fully random guess if the bound
below is nonpositive. This gives guessing advantage at least

    (1/2)(1-1/d) max{0, 2(1-p)^T-1}
    >= (1/2)(1-1/d) max{0, 1-2Tp}.

To see this, condition on distinct first gates. The event that W starts with
seed 0's first gate has probability at least (1-p)^T in world 0 and at most
1-(1-p)^T in world 1; the symmetric event has the opposite difference. For
m>=6, p<=1/[2(m-4)], so T<=(m-4)/4 already gives constant advantage. This
excludes that regime; it supplies no evidence for longer-time hardness.

**Proved mixing implication.** If the two T-step laws are each within epsilon
of one common law, their total variation distance is at most 2 epsilon.
Compact mixing would therefore prove statistical seed hiding. Slow mixing
does not imply computational hiding: an efficiently recognizable invariant
or low-flow cut can distinguish. The all-transposition bounds polynomial in
N=2^n are not polynomial-in-n results for this compact kernel.

## 3. Search: find any short local explanation

Sample B uniformly from B_m and W from K^T(B,.). Given W, the adversary must
produce **any** palindrome B' and any sequence of at most T legal local
rewrites taking B' to W. Equivalently, route W back to the palindrome set in
at most T steps. A shorter history can be padded with holds.

This formulation makes the local moves part of the witness relation itself.
Verifying the witness is polynomial in n,m,T by local equality checks. The
adversary need not recover the sampled seed or the original random history.
Many histories can be valid; their multiplicity does not prove hardness.

An efficient bounded routing algorithm breaks this search problem directly.
Fast forward mixing alone does not construct such a route: a predecessor in
a history conditioned on endpoint y has law proportional to

    q_{j-1}(x) K(x,y), where q_j = Uniform(B_m) K^j.

Reversibility does not remove the early-time q factors. Neither mixing nor
the palindrome-to-palindrome path above supplies the required conditioned
history. Conversely, a polynomial-time route longer than T need not satisfy
this particular verifier; the certificate budget must always be stated.

**Status: unresolved.** The missing assertion is an explicit growing
polynomial schedule for which every PPT algorithm has negligible any-witness
success. The existing encoder audit does not test this assertion.

## 4. A noisy extension that preserves the local-move question

After sampling W, select exactly t positions uniformly and replace their
gates independently with uniform alphabet gates, producing Y. Replacements
may coincide, so d_H(W,Y)<=t. Given Y, find any palindrome and a legal history
of at most T updates ending at W' with d_H(W',Y)<=t.

The noise is on gate coordinates, not on the value at one input. An accepted
answer still contains a short proof assembled from local equalities. This is
an analogy to noisy decoding, not a reduction from LPN. More admissible errors
also create more possible witnesses; noise is not automatically beneficial.

**Proved exclusions.** An unrestricted Bernoulli noise-tape preimage task is
trivial by replacing every position. A hard budget is necessary. For t>=h,
mirroring Y's first half gives an accepted zero-step witness. Constant m is
exhaustively invertible in polynomial n.

**Proved new boundary: constant T is easy even when t grows.** Enumerate T
instructions, each a hold or a window and proposed replacement block. There
are at most L^T schedules, where

    L = 1 + sum_{r in R_m} (m-r+1)d^r.

At most 5T original palindrome pairs meet a selected window. Enumerate their
initial gate values. Every other mirror pair remains untouched, so choose its
common value optimally against its two observed Y symbols (cost zero if they
agree, one otherwise). These choices cannot affect local legality. Replay
each history and check the budget. The true history and touched-pair seed
values appear in the enumeration; optimizing untouched pairs cannot worsen
its distance. Runtime is at most

    L^T d^{min(h,5T)} poly(n,m,T),

polynomial for fixed T, independently of t. This argument was supplied by the
search worker and rederived by the coordinator. Thus growing m,T and t<h
are necessary restrictions, not a security guarantee. At T=0 this is simply
optimal palindrome repair. Odd m is outside the chosen source family; NCT
odd identity relations exist, so transposition parity must not be imported.

## 5. Evidence, limitations and next obligation

Both worker checkpoints and final reports were read. The coordinator audited
the fixed-T noisy inverter, the TV and boundary arguments, and the explicit
seed connection; the decision worker separately checked that connection and
the random-seed boundary argument. This is correlated internal review, not
external certification. The deterministic script exhaustively checks the
connection on the cases recorded in `results.json`, including N=2, m=0, m=2,
S_3 at m=4,6 and S_4 at m=4,6. It supplies no mixing or security evidence.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Fixed compact K, two public palindrome seeds | Two explicit K^T laws | Proved | Pair refresh can change generated subgroup; global connectivity not asserted | Seed routes and boundary leakage | Keep as open question; reject short schedules |
| Bounded rewrite-history search | Uniform(B_m) K^T | Proved | Same kernel | Constant-T inverter proved | Keep growing-parameter question open |
| Hard-budget noisy history search | Gate-corrupted preceding law | No endpoint identity promised for Y; witness W' is identity | Same clean kernel | t>=m/2 and fixed T easy | Keep only explicitly restricted open question |

The next substantive security task would be attacks on bounded repair/routing
and public-seed discrimination for a fixed growing schedule, with any-witness
success as the search metric. No such attack pass is performed or claimed in
this scope correction. The noisy encoder remains a separate baseline. Prior
SCP findings retain their exact split-half scope; no new external-paper claim
is made here.
