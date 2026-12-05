# Public local-rewrite codes with coordinate noise

Date: 2026-12-04. **Verdict: keep as a precise new computational assumption
candidate; security unresolved.** The useful change is to publish an invertible
coupling of the rewrite process. This gives a code of exactly known size, so a
decisional noisy-code assumption has a nonvacuous search/one-way consequence.
No computational attack at the proposed growing schedule was completed here.
The finite checks establish implementation identities, not security evidence.

## 1. Model and explicit public encoder

Let n>=4, S_n be the distinct positive-control NOT/CNOT/Toffoli instructions,
d=(n^3-n^2+2n)/2, h=n^2, m=2h, T=m^2, and t=floor(m/16). Gates are encoded in
one fixed public order, and permutation products act rightmost first. The
source B_m is the set of length-m palindromes C C^-1 with C in S_n^h. Since
gates are involutions, inverse here means reversing the gate list.

For any block u of length r in {2,3,4,5}, order its complete same-product fiber
F(u) lexicographically. Write M=|F(u)| and j=rank(u). A public instruction
(i,r,a) replaces the block at i by the member of F(u) with rank

    (j+a) mod M.

**Proved:** this is a bijection on all length-m gate words, not only identity
words. It preserves the full computed permutation. Its inverse uses -a at
the same window: the block product and therefore fiber and ordering are
unchanged. A composition Phi_R of these instructions is publicly invertible
by reversing their order and negating their offsets.

Sample a public program R of T instructions independently of C. At each step,
hold with probability 1/2; otherwise choose r uniformly from {2,3,4,5}, choose
a valid nonwrapping window uniformly, and sample the public offset a.

Two precise offset options are available:

* Exact coupling: D=d^5 and L=lcm(1,...,D). Draw a uniformly from {0,...,L-1}.
  Every possible M divides L, so a mod M is exactly uniform. Conditional on
  any current word, the new block is exactly a uniform fiber member. Averaging
  over R gives the original half-lazy exact heat-bath law K^T.
* Compact public offsets: B=n+ceil(log_2 T)+ceil(log_2 D)+40; draw a uniformly
  from {0,...,2^B-1}. Modulo each M, its distance from uniform is at most
  M/2^B. By stepwise coupling the averaged path law differs from exact K^T by
  at most T D/2^B <= 2^(-n-40). Every fixed program is still an exact bijection
  and preserves semantics exactly; only its averaged heat-bath law is
  approximate. This is the preferred frozen version below.

All algorithms are polynomial in n, although the conservative enumeration is
impractical: at most d^5 candidate blocks, each checked on the union of at
most 30 wires. The LCM option also has polynomial bit complexity because
log_2 L <= log_2(D!) <= D log_2 D. Exact uniform draws can use the existing
bounded-tape construction with a negligible tagged abort. No assumption
about a PRP or a hash is hidden in the offsets.

For a fixed public R define the nonlinear code

    C_R = { Phi_R(C C^-1) : C in S_n^h }.

**Proved:** |C_R|=d^h exactly; every codeword computes identity. The rate is
one-half measured in gate symbols. Unlike the earlier encoder proposal, the
code coordinates are the literal instructions of an identity circuit, and
the local rewrites define the codebook. No evaluation on a selected input is
the secret or the noise location.

## 2. The computational assumption

Public-local-rewrite noisy-code decision candidate, with the compact-offset
distribution just specified:

    Planted: sample R; sample C uniformly from S_n^h;
             W=Phi_R(C C^-1);
             select a uniform t-subset J of positions;
             replace each W_j, j in J, by an independent uniform S_n gate;
             give the complete pair (R,Y).

    Null:    sample the same R distribution;
             sample U uniformly from S_n^m;
             give (R,U).

Replacement may coincide, so d_H(Y,W)<=t. All instructions, offsets, gate
lists, and algorithms are public; only C and the error choices are hidden.
The assumption says every uniform classical PPT distinguisher has negligible
acceptance-probability difference between these ensembles as n grows. A
nonuniform or quantum version would be an explicitly separate assumption.

**Status: conjectured and unvalidated for this frozen schedule.** Lexicographic
cyclic shifts are a concrete coupling, not a proven optimal or secure one.
Their structure is a specific future attack surface. The assumption is noisy
decoding of a public nonlinear code constructed by local equivalences; it
does not quantify over arbitrary equivalent circuits or imply iO as stated.

## 3. Nonvacuity, decoding hardness, and a one-way function

Let V_d(m,t)=sum_{j=0}^t binom(m,j)(d-1)^j. For every fixed R, a union bound
gives

    Pr_U[dist_H(U,C_R)<=t] <= d^(-h) V_d(m,t)
                               <= 2^m d^(t-h) =: epsilon_n.

At t<=m/16 and h=m/2 this is at most 2^m d^(-7m/16), negligible in n. No
assumption about the density of all identity words is needed. The bound also
does not assume the balls are disjoint or that decoding is unique.

**Proved:** the planted and null joint distributions are statistically almost
disjoint: their total variation distance is at least 1-epsilon_n. Planted
samples always lie within distance t of C_R. This is therefore a genuinely
computational indistinguishability claim, not a claim that the two laws become
statistically close after enough rewrites.

**Proved conditional consequence:** under the decisional assumption, no PPT
algorithm can, on a planted (R,Y), output ANY C' satisfying

    d_H(Phi_R(C' C'^-1), Y) <= t

with nonnegligible probability. Run such a decoder and verify that inequality.
On planted inputs acceptance is its success probability; on null inputs it
is at most epsilon_n regardless of the decoder. Thus a decoder of success
delta supplies distinguishing advantage at least delta-epsilon_n. Original
seed recovery is never required.

Consequently the explicit sampler map

    F(random tape) = (R, Phi_R(C C^-1) with the sampled t corruptions)

is a candidate one-way function under this assumption, using fixed-length
tapes and tagged negligible aborts as in the repository's existing sampler
formalization. Any preimage contains an accepted C' and error pattern, so an
inverter gives a decoder. Conversely any accepted C' can be converted into a
valid tape by extending its mismatch locations to exactly t marked positions
and placing coincident replacement gates in the extra locations. Public R is
reproduced in that tape. The relation witnesses may be extremely unlikely;
they still count. This proves an implication, not a hardness theorem.

This new decoding problem differs from the earlier bounded-history problem:
R is fixed and public, and the task is decoding a particular C_R. An arbitrary
alternative rewrite history to some palindrome is not enough. Neither
hardness assumption currently implies the other.

## 3a. Exact linear-code benchmark

There is a precise algebraic comparison with LPN. Work over F_2, replace the
palindrome source by Jx=(x,x) for x in F_2^h, and replace Phi_R by a uniform
public L in GL(2h,2). The public code generator is G=LJ. The action of GL on
ordered independent h-tuples is transitive with equal stabilizer sizes, so G
is uniform among full-column-rank 2h-by-h matrices. Conditional on G, the
remaining information in L is a random invertible completion; it is
independent of x and of the noise and can be sampled efficiently from G.
Consequently distinguishing

    (L, L J x + e)  from  (L,u)

is equivalent to distinguishing (G,Gx+e) from (G,u) for a uniform full-rank
binary matrix G. With independent Bernoulli bit-flip noise this is exactly
the corresponding decisional LPN experiment, conditioned on full column
rank. An unrestricted uniform 2h-by-h matrix fails full rank with probability
at most 2^(-h), by union-bounding over nonzero kernel vectors, so that
conditioning is negligible as h grows. With exactly t marked positions and
uniform replacement bits it is instead the analogous fixed-budget noise
variant; no equivalence between those noise models is claimed here.

This benchmark does not reduce our NCT candidate to LPN. It isolates the
analogy: an easy redundant code becomes a public nonlinear code through local
invertible operations, and noise makes decoding the target task. The NCT
program preserves circuit semantics and is highly structured, whereas a
uniform binary L is an unrestricted random linear change of coordinates.
Ordinary coordinate permutations alone would leave the repetition code easy.

## 4. Falsification attempts and restrictions

**Proved, no noise is easy.** At t=0, compute Phi_R^-1(Y) and test whether it
is a palindrome. This distinguishes with advantage 1-d^(-h). The noise is
essential. Public invertibility is not a hidden weakness omitted from the
definition; it is the reason the clean version is rejected.

**Proved, fixed t is easy.** Enumerate all gate-word corrections within
distance t of Y and invert each by Phi_R^-1. A palindrome supplies a decoder.
The runtime is at most V_d(m,t) poly(n,m,T), polynomial for fixed t. The
proposed t=floor(m/16) grows quadratically with n.

**Proved, insufficient propagation is easy.** Start with clean W and noisy Y
differing on at most t coordinates, then apply the same inverse program to
both. A length-r instruction whose window misses all current discrepancies
cannot create one. A window meeting discrepancies increases their total
number by at most r-1<=4. Thus the inverse image of Y lies within distance
t+4T of the original palindrome. The minimum distance of a word v to the
palindrome set is

    D(v)=#{i<=h : v_i != v_(m+1-i)}.

For null Y, Phi_R^-1(Y) is uniform for every R and D has the exact law
Binomial(h,1-1/d). For t=m/16 and T<=m/32 the planted statistic is at most
3m/16, while the null mean is h(1-1/d)>0.48m at n>=4. A standard concentration
bound gives an overwhelming distinguisher. This attack does not rule out
T=m^2. The deterministic bound is deliberately conservative; influence-cone
and fault-localization algorithms remain important attacks at larger T.

**Proved baseline failure for commutations alone.** If the public encoder
only permutes gate positions, each clean gate multiplicity remains even.
After t substitutions at most 2t alphabet symbols have odd multiplicity.
For iid null words in the frozen m=Theta(n^2), d=Theta(n^3) regime, almost all
positions have unique gate labels: the expected number of equal-label pairs
is O(n), whereas m=Theta(n^2). Markov's inequality already proves that the
number of odd-multiplicity symbols exceeds 2t with probability 1-o(1).
Thus this degenerate encoder is rejected. Pair refreshes also preserve
multiplicity mod two; the same attack applies to commutations plus equal-pair
refreshes. Full NCT r<=5 rewrites do not have a nontrivial globally preserved
gate-additive invariant for n>=4, by the prior audited invariant theorem.
That theorem does not show the chosen schedule actually destroys this bias,
nor rule out nonlinear, positional, or public-program-dependent invariants.

**Semantic tests remain open.** Every clean word has identity semantics.
After t faults the semantic permutation is a product of at most t conjugates
of products of two NCT gates. The null word is an iid NCT product. One must
test fixed points, short cycles, repeated evaluations, and low-dimensional
characters of those distributions; no closeness theorem is supplied here.
For n>=4 every NCT gate is an even permutation, so the sign is identical in
both worlds and is not an attack. At t=0 fixed-point/identity tests are also
immediate, consistent with the rejected clean version.

**Other boundaries:** m=0 is trivial; m=2 is too small for a growing security
claim; odd m is outside the chosen code family. n=2 is used only for finite
algebra checks, not for the assumption. The old t>=m/2 zero-step repair for
the unrestricted-history problem does not automatically transfer to C_R:
after a general public bijection, its covering radius need not be m/2. For
R=identity it does transfer. For arbitrary R, t>=m/2 merely loses the present
simple soundness bound; we do not claim a generic decoder there.

## 5. Relation to mixing and the split-sampling problem

The exact-offset construction has the identical clean marginal K^T(B), with
B uniform over palindromes. Applying the same construction to a matching
transposition alphabet/kernel would give exactly that model's heat-bath
marginal. The dense transposition theorem therefore motivates choosing local
rewrites as a representation-scrambling encoder. It does not prove security:
our alphabet is compact NCT, our length is polynomial in n, R is published,
and the challenge is noisy. Even a matching marginal-mixing theorem would
not control the joint distribution with public R. Conditioning on R leaves
only d^h clean codewords, whereas marginalizing R can greatly enlarge the
support. This distinction is the source of the proved statistical separation.

No independently randomized semantic halves or fixed midpoint law are used.
The Canetti/SCP split-to-global implication is not assumed. Nevertheless the
known gate-support and first-gate tests motivate the propagation, multiplicity,
and semantic attacks above; avoiding that exact theorem is not security
evidence. The new claim should face direct attacks on its actual joint law.

## 6. Reproduction and evidence

Run `python3 experiments/20261204-computational-local-mixing/roles/decision/check.py`.
The script imports the existing exact finite Core backend and uses only the
standard library. `results.json` records commit, Python version, command and
three independent program seeds (421,809,1223). Its public offsets are 128-bit
dyadic offsets: every encoder is exactly bijective; the averaged marginal is
only approximately heat bath. The full truth-table backend is exponential
in n and is a diagnostic implementation, not the polynomial compact verifier.

All checks passed: all 256 length-four n=2 words for each of three programs
preserve their semantic product and invert exactly; each program's palindrome
image has exactly 16 words; the exhaustive radius-one neighborhoods obey the
union bound. A further 180 random n=3/4 round trips and identity-codeword checks
passed. Five growing-parameter records evaluate the conservative soundness
bound. These facts validate the construction and counting, not its hardness.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Public reversible compact rewrite code | Uniform on C_R conditional on R; noisy output versus iid null | Clean words, proved; noisy words need not be identity | NCT model; no transposition orbit claim | Exhaustive small bijections, size and noise-ball checks | Keep definition and implications; security unresolved |

First unproved security obligation: rule out an efficient distinguisher of
the two joint distributions for the frozen schedule, particularly public
inverse propagation/decoding and noisy semantic tests. No result from this
worker should be reported as a successful security test.
