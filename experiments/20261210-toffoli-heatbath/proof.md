# Toffoli bridge heat baths: precise extension and limits

Status: coordinator derivation with correlated analytic review and deterministic
finite falsification checks. No independent human or formal certification.

## 1. Models, target, and constant-window kernel

Let n>=4, N=2^n, and let S be either the positive-control NCT alphabet
(zero, one, or two controls) or the pure two-control Toffoli alphabet, with
no ancillary wires or initialized-input restriction. Set d=|S|. In both
cases d=O(n^3). Gates are distinct permutations and involutions.
Products act rightmost first. For an endpoint g in G=<S>, define

    Omega_S(m;g) = { (s_1,...,s_m) in S^m : s_1 ... s_m = g }.

The target pi is uniform on literal ordered words in this fiber; identity
circuits use g=e. A different circuit encoding need not induce this law.

For a finite set R of positive window lengths, put R_m={r in R:r<=m}.
If R_m is empty the kernel holds. Otherwise define

    K_R = I/2 + [1/(2|R_m|)] sum_(r in R_m)
                      [1/(m-r+1)] sum_(i=1)^(m-r+1) H_(i,r),

where H_(i,r) replaces its contiguous, nonwrapping window by a uniform
length-r word with the same product. The outside word is unchanged.
We distinguish the original R={3,4,5} and R={2,3,4,5}, which repairs m=2.

**Proved:** K_R preserves the endpoint and is reversible for pi. Each
conditional fiber has the same size when viewed from any of its members;
thus its transition matrix is symmetric. Mixtures with state-independent
weights and a holding branch retain detailed balance. Connectivity and
mixing do not follow from detailed balance.

For fixed r, enumerate all d^r replacements and evaluate their permutations
on N inputs. Cost O(r N d^r), with polynomial storage or reservoir sampling,
is polynomial in N (indeed a union-of-active-wires test makes the bound
polynomial in n for fixed r). For NCT, the two compared blocks jointly
touch at most 6r wires, so equality can be checked on at most 2^(6r) inputs.
This verifies exact conditionals; it proves no mixing bound.

## 2. External synthesis inputs and conventions

The primary source is Shende, Prasad, Markov and Hayes,
*Synthesis of Reversible Logic Circuits*, arXiv:quant-ph/0207001v4:
https://arxiv.org/pdf/quant-ph/0207001 .

- Lemma 11: a gate leaving a wire untouched induces an even permutation.
- Theorem 22: pure Toffoli generates precisely the even permutations fixing
  zero and each weight-one input, for n>3; its constructive length bound
  is at most 3(s+1)(3n-7) when s inputs move.
- Theorem 33: NCT generates all of A_N for n>3, with length at most
  n^2+n+3(N+n+1)(3n-7).

These are source dependencies, not newly proved synthesis theorems. The
coordinator checked their exact statements, no-ancilla setting, and the
adjacent proofs. Reversing the source's circuit ordering, if necessary,
preserves length and produces the required rightmost-first word because
all the elementary generators are involutions. Thus the relevant Cayley
diameter D is O(nN). For pure Toffoli G is A_(N-n-1) on the other inputs;
for NCT G=A_N. In either case log|G|<=log(N!)=O(nN).

An optional sharper NCT endpoint bound follows from Brodsky--Hoory,
*Simple Permutations Mix Even Better*, arXiv:math/0411098v2, Theorem 2:
https://arxiv.org/pdf/math/0411098 . It is unnecessary below. At k=N-2
their tuple action identifies A_N. A width-two simple gate has a four-term
Boolean algebraic normal form and is a product of at most four NCT gates.
The elementary Dirichlet comparison loses at most 16d, giving an NCT
endpoint gap Omega(1/(N n^5)). Together with the odd-relator argument below,
this would allow B=O(N^2 n^6). We retain the simpler common bound for both
libraries in the main statement, rather than optimizing exponents.

## 3. Odd lengths and endpoint smoothing

Odd identity lengths are possible. With one-based wire names, NCT has

    A=NOT_1, B=CNOT_(1->2), C=NOT_2:  ABABC=e.

Pure Toffoli has, on four wires,

    A=T_(12->3), B=T_(12->4), C=T_(13->2): (ABC)^3=e.

For the second identity, if x_1=0 every gate holds. If x_1=1, ABC maps
(x_2,x_3,x_4) to (x_2+x_3,x_2,x_4+x_2+x_3), an order-three linear map over F_2.
Both identities persist with arbitrary spectator wires. The checker verifies
them on several dimensions. Let ell=5 for NCT and ell=9 for pure Toffoli.

Consider the **nonlazy endpoint walk** P(x,xs)=1/d on G. This is different
from the half-lazy chain on circuit words. Set M=|G| and use uniform inner
products on G. Define E_P(f)=<f,(I-P)f>.

**Lemma (proved).** If the Cayley diameter is at most D and an odd identity
word has length ell, then

    1-lambda_2(P) >= 1/(d D^2),
    1+lambda_min(P) >= 2/(d ell^2).

For each h choose a word of length at most D. Cauchy--Schwarz along its
translate from x to xh, followed by averaging over x,h, gives

    Var(f) <= (D^2/2) sum_s E_x[(f(xs)-f(x))^2] = d D^2 E_P(f).

For the second assertion, write x_0=x,...,x_ell=x along the odd relator.
The alternating sum of f(x_j)+f(x_(j+1)) is 2f(x). Squaring and averaging
over x, and bounding each generator's multiplicity by ell, gives

    4||f||^2 <= ell^2 sum_s E_x[(f(xs)+f(x))^2]
              = 2d ell^2 <f,(I+P)f>.

Let alpha=min{1/(dD^2),2/(d ell^2)}. The spectral expansion of the symmetric
kernel and Cauchy--Schwarz give

    |M P^b(x,y)-1| <= (M-1)(1-alpha)^b.

Consequently, for

    B = ceil(alpha^(-1) log(16M)),

all b>=B and all x,y satisfy |M P^b(x,y)-1|<=1/16. The synthesis bounds
give the conservative common scale B=O(N^3 n^6). This is an endpoint
smoothing theorem, not a local circuit-mixing theorem.

## 4. A fast ideal growing-window heat bath

**Theorem (proved given the checked synthesis input).** For either gate
library, take B as above. At any m>=2B and any endpoint g, partition the
word into q=floor(m/B) consecutive chunks: q-1 chunks of length B and one
last chunk of length in [B,2B-1]. Hold with probability 1/2; otherwise choose
one of the q-1 adjacent chunk pairs uniformly and resample its union
uniformly conditional on its unchanged product. Then

    gap >= 1/[16(q-1)],
    t_mix(delta) <= ceil(4(q-1) log(2(q-1)/delta))
                 + ceil(2(q-1) log(2q/delta)),  0<delta<1.

Each update changes between 2B and 3B-1 consecutive gates. The time bound
counts completed exact block draws, not elementary computational operations.
When m<2B, define instead a half-lazy whole-word refresh; its TV distance
is at most 2^(-t). This small-length rule is a global update.

Proof: write x_i for cumulative products at chunk boundaries, with x_0=e,
x_q=g. Their density is proportional to

    product_i P^(L_i)(x_(i-1),x_i).

Conditionally on these boundaries, chunk interiors are independent uniform
bridges. An adjacent-pair block update is exactly a single-site Gibbs update
of x_i followed by a refresh of its two interiors. Every boundary vector is
feasible since L_i>=B makes all endpoint probabilities positive.

For eta=1/16, every conditional law of x_i dominates a=((1-eta)/(1+eta))^2
times uniform on G. Hence any two such laws have a coupling with failure
probability at most beta=1-a=64/289<1/4. For boundary vectors differing at
only j, updating j erases the difference and only updates at j-1,j+1 can
create a new difference. Including laziness, expected Hamming distance
contracts by at least 1/[4(q-1)]. Path coupling and the diameter q-1 give
the first term of the TV bound. Once boundaries agree, couple subsequent
draws identically; every chunk is refreshed with probability at least
1/[2(q-1)] per step. A coupon-collector union bound gives the second term.
The resulting exponential coupling decay, applied to eigenfunctions of this
finite reversible lazy chain, implies the stated spectral-gap bound.

This is the group-independent part of the proof in manuscript
`sections/growing_windows.tex`, now with Toffoli endpoint smoothing. It
requires neither Hurwitz closure nor transposition support enumeration.

**First unresolved algorithmic lemma:** sample the large Toffoli block
conditional in polynomial time in N,B, or simulate it with a proved
polynomial comparison loss using efficiently implementable updates.
Enumerating G costs roughly N!, not polynomial in N. Rejection of independent
gate words accepts with probability approximately 1/M at smoothing lengths.
Neither is an efficient implementation of the displayed ideal chain.

## 5. A narrower sufficient lemma for constant windows

Let K be K_R for R={2,3,4,5} or R={3,4,5}. Put

    gamma_* = min_(2B<=L<=3B-1, h in G) gap(K on Omega_S(L;h)).

**Conditional reduction (proved):** for B>=5 and m>=2B,

    gap(K on Omega_S(m;g)) >= [(2B-4)/(16m)] gamma_*.

Indeed, apply the Poincare inequality with gap gamma_* inside each
adjacent chunk union. In the sum of those conditional local Dirichlet
forms, any elementary window occurs at most twice. Its normalization in
a union of length L differs from the global normalization by at most
m/(2B-4). Combining these bounds with the ideal gap 1/[16(q-1)] proves
the formula. For gamma_*=0 the inequality is vacuous.

The **unresolved premise** is an inverse-polynomial lower bound for gamma_*,
including connectivity, uniformly over all endpoints at those base lengths.
An identity-only estimate does not suffice for this comparison. An efficient
large-block sampler alone would give an efficient growing-window chain;
it would not establish this constant-window spectral bound.

## 6. Why the transposition fast and slow proofs do not directly transfer

**Proved obstruction to the fast proof's mechanism:** with A=T_(12->3) and
B=T_(34->5), ABA changes x_5 by x_3 x_4 + x_1 x_2 x_4 and fixes the other
coordinates. It is not a single NCT gate. Thus the Hurwitz transport
(a,b)->(b,bab) used to extract squares leaves the ordinary gate alphabet.
The all-transposition instruction coupling and two-transposition connectors
also need replacements. This refutes direct substitution, not fast mixing.

**Proved obstruction to direct transfer of the slow proof:** one ordinary
Toffoli gate is a product of N/8 disjoint transpositions. A fixed number of
gate replacements can therefore change order N support edges, whereas the
rare-component proof bounds the number of joined components using a bounded
number of individual transpositions. Moreover, uniform NCT words expand to
a very special matching-block language, not uniform transposition words.
The original counting and boundary-flow inequalities have not been
established for this target. No ordinary NCT slow band is proved here.

Existing six-gate NCT frozen witnesses in the December 4 experiment have a
nonidentity endpoint, and were checked only in dimensions 3,4,5. They do not
prove an asymptotic frozen identity family. A common square repairs that
specific example. Both negative and repair findings remain relevant.

## 7. A rigorous warning: polynomial simulation does not preserve mixing

Here use a deliberately different library E_n: all hypercube-edge
transpositions on {0,1}^n. They are fully controlled Toffoli gates with an
arbitrary positive/negative pattern on all n-1 controls. This is not the
ordinary NCT or pure-Toffoli alphabet and is not the library of all possible
control counts. Both E_n and the all-transposition library generate S_N.
An arbitrary transposition (x,y) is a product of at most 2n-1 hypercube-edge
transpositions: use a shortest x-to-y cube path forward and then back,
omitting the last edge on the return. The reverse simulation has cost one.

**Theorem (proved):** for n>=5 the E_n {3,4,5} heat bath has frozen identity
words of arbitrarily large lengths, including polynomial-in-N lengths in
the dense fast regime of the all-transposition chain.

Take the n distinct edges a_1,...,a_n incident to 0 and set

    w=(a_1 ... a_n)^(n+1).

The star-edge product is an (n+1)-cycle, so w=e. Any length-r consecutive
window, r<=5<=n, contains r distinct star edges and has an (r+1)-cycle as
its product. A factorization of that permutation into r transpositions is
minimal. Every step must merge two cycles: starting with N cycles and
ending with N-r requires r merges and no splits. Therefore every intermediate
cycle lies within one final cycle. No outside vertex is available, and the
support graph is a tree on precisely those r+1 vertices, with no repeated
edge. The induced cube graph on the center and those leaves is a star.
Thus its only possible edge set is the original one, and the order of the
star factors is determined uniquely by the resulting cycle. The window
fiber is a singleton. All repetitions of w have the same property.

Distinct cyclic rotations give distinct frozen identity words. Hence the
global uniform target cannot be reached from every start. At m=k n(n+1),
choose polynomial k large enough that m>=C N^6 log N: the all-transposition
chain is in its recorded fast regime at the same N,m, whereas this chain
is disconnected. This is a true counterexample to gate-set independence,
not an ordinary-Toffoli slow-mixing theorem. The exact checker verifies the
cycle identities and uniqueness over all star-edge orders for n=5,6,7;
the minimal-factorization argument supplies completeness.

## 8. Complexity scope and boundary cases

The compact-overlap obstruction needs histories and circuit descriptions
of polynomial length in the original compact input. Allowing poly(N,m)
resources with N=2^n removes that particular NP=coNP conclusion: a history
may now be exponentially long in n. Equality of explicit circuit functions
can itself be checked on all N inputs in O(Nm) gate evaluations.
Merely enlarging the permitted upper bound on m while insisting on
polynomial-in-n computation would not remove the compact obstruction.

- m=0: a singleton identity fiber; set gap conventionally to one.
- m=1: empty identity fiber in these nonidentity elementary alphabets.
- m=2: identity words are (s,s); the {3,4,5} chain holds, while adding
  length two gives a half-lazy global refresh with gap 1/2 when d>1.
- Odd m: not uniformly empty; the length-five and length-nine examples
  above apply, and appending squares gives further feasible odd lengths.
- n<3: the pure two-control alphabet is empty; positive-length identity
  fibers are empty. In particular N=2 is not the transposition singleton
  exception for this library. NCT on one wire has one identity word at
  each even length.
- n=3 pure Toffoli: the three generators are star transpositions on four
  nontrivial inputs; odd identity lengths are empty there. The n>=4
  endpoint-smoothing argument above deliberately excludes this periodic case.
- No assertion about fixed-window near-minimal identity factorizations or
  a sharp fast/slow threshold is made; those require new proofs.
