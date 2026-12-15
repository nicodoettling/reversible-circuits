# Frozen identity words for local Toffoli heat baths

Status: **proved**, by the argument below, with correlated internal analytic
review by two workers and exact finite checks by the coordinator. This is not
external certification. Date: 2026-12-10. The user explicitly selected
fixed-length circuits and contiguous windows.

## 1. Target and kernel

Let n be the wire count and N=2^n. Let S_n be the literal positive-control NCT
library: NOT X_t, CNOT X_t^{x_a}, and ordinary Toffoli X_t^{x_a x_b}, with
distinct target/control wires and unordered controls. There are

    D = n[1+(n-1)+binom(n-1,2)]

gates for n>=2. Alternatively use only the ordinary Toffoli sublibrary.
Each gate is a permutation of all N bit strings. No wire has a prescribed
initial value; the theorem does not use initialized ancillas.

The target is uniform on the literal ordered words

    Omega_S(n,m) = { (g_1,...,g_m) in S_n^m : g_1 ... g_m = id }.

Products act rightmost first. Fix b>=2. For m>=2, let B={2,...,min(b,m)}.
The kernel stays put with probability 1/2; otherwise it chooses k uniformly
from B and a start i uniformly from {1,...,m-k+1}. It replaces that contiguous
block uniformly among all length-k words with the same permutation product.
There is no wraparound window. At m=0,1 take the identity kernel on any
nonempty target. Choosing {3,4,5}, arbitrary state-independent positive
window probabilities, or adding singleton windows does not change the
obstruction below.

**Proved: stationarity.** Two words joined by one specified window have the
same outside context and the same conditional fiber. Forward and backward
transition probabilities are equal. Thus the uniform target is reversible.
This alone does not give irreducibility.

**Proved: computability in the requested parameterization.** Enumerate all
D^k candidate blocks, evaluate them on all N inputs, and retain the equal
products. A uniform choice from the retained literal words is the exact heat
bath. Straight enumeration costs O(k N D^k) elementary truth-table operations
(with at most polynomial bit overhead). For k=O(log n), D^k=exp(O((log n)^2)),
so this is polynomial in N. The failure below is connectivity, not an
inability to compute the update in polynomial-in-N time.

## 2. A path has a unique shortest NCT factorization

**Lemma (CNOT path rigidity; proved).** On distinct wires v_0,...,v_k, define

    P = CNOT(v_0 -> v_1) CNOT(v_1 -> v_2) ... CNOT(v_{k-1} -> v_k).

Its only length-k factorization over the full NCT library, even allowing
additional spectator wires, is the displayed literal word.

**Proof.** Rightmost-first execution gives the final coordinates

    F_{v_j}(x) = x_{v_j} + x_{v_{j-1}}    (1 <= j <= k),
    F_u(x) = x_u                         (all other u),

where + is addition in F_2. Exactly k coordinates differ as functions from
their initial coordinate. Each must be targeted at least once by any circuit
for P. A length-k circuit therefore targets each of these coordinates
exactly once and never targets a different coordinate.

At the unique gate targeting v_j, the target has its original value before
the gate and its final value afterwards. The toggle, as a function of the
original input, must consequently equal x_{v_{j-1}}. This function is 1 on
exactly half the inputs. Every intermediate circuit is a permutation, hence
maps uniform input to uniform input. Under that distribution NOT, CNOT and
Toffoli toggle their target with probabilities 1, 1/2 and 1/4 respectively.
Every replacement gate must therefore be CNOT.

At any stage an untargeted coordinate equals its original variable x_u;
an already targeted coordinate equals x_{v_h}+x_{v_{h-1}} for some h.
Two distinct variables cannot sum to a single variable. Thus the only wire
that can supply control function x_{v_{j-1}} is v_{j-1} itself, before it
has been targeted. The gate targeting v_j must execute before the gate
targeting v_{j-1} whenever j>=2. This forces the unique reverse-path execution
order and the unique displayed word. QED.

**Lemma (ordinary Toffoli path rigidity; proved).** Add a distinct wire z.
Replace every path CNOT by Toffoli({z,v_{j-1}} -> v_j). Its only length-k
factorization over the full NCT library is this displayed Toffoli word.

**Proof.** The changed coordinates now have final values

    F_{v_j}(x,z) = x_{v_j} + z x_{v_{j-1}}.

Target counting again forces each of the k changed coordinates to be targeted
exactly once and no other wire, in particular not z. The prescribed toggle
has probability 1/4 on uniform input, forcing every replacement gate to be
ordinary Toffoli.

Each such gate must use z as a control. Indeed, on the slice z=0 its required
toggle vanishes identically. Every coordinate at any intermediate stage
equals either its initial or its prescribed final value; on this slice these
are identical. Two controls avoiding z would therefore toggle on a nonempty
set of inputs with z=0, a contradiction. Restricting to z=1 now gives the
CNOT path lemma: the other control must be the as-yet-untargeted predecessor,
and the execution order is forced. QED.

## 3. Cyclic frozen identities

**Theorem (proved).** For n>=3, set d=n-1 and name the wires z,v_0,...,v_{d-1}.
Indices on data wires are modulo d. Define

    a_i = Toffoli({z,v_i} -> v_{i+1}),
    V = a_0 a_1 ... a_{d-1},
    r = ord(V),
    W = V^r,          m_0 = d r.

Then:

1. W is an identity circuit of ordinary Toffoli gates.
2. Every contiguous block of W, or any repetition W^s, of length k<d has
   exactly one length-k factorization in the entire NCT library.
3. There is a bound m_0 < d^2 N. In particular m_0 is polynomial in N.
4. For every integer s>=1 and every b<=n-2, the heat bath on either the pure
   Toffoli or full NCT identity-word space of length s m_0 is reducible,
   has spectral gap zero, and fails to converge globally from every start.

**Proof of 1 and 2.** Identity follows from the definition of r. Every k<d
consecutive edges in the periodic directed cycle are a simple directed path
on k+1 distinct data wires, including windows crossing a period boundary.
Apply the Toffoli path rigidity lemma. All allowed replacements from W^s
are therefore identical to the current block: W^s is absorbing.

**Proof of 3.** On z=0, V acts as identity; on z=1 it acts as an invertible
linear map A on d bits. Thus r=ord(A). The following elementary general bound
suffices:

    ord(A) < 2 d 2^d,           A in GL(d,2).

For completeness, write the minimal polynomial of A as a product of distinct
irreducibles p_j raised to powers e_j, with deg(p_j)=d_j. Its degree is at
most d and no p_j is X. Each p_j divides X^{2^{d_j}-1}-1. Let

    L = lcm_j(2^{d_j}-1),
    s_0 = ceil(log_2(max_j e_j)).

Then L < 2^{sum_j d_j} <= 2^d and 2^{s_0} < 2d. The minimal polynomial
divides (X^L-1)^{2^{s_0}} = X^{L 2^{s_0}}-1 in characteristic two.
Consequently A^{L 2^{s_0}}=I and r<=L 2^{s_0}<2d2^d. Multiplying by d,

    m_0 < 2 d^2 2^d = d^2 N.

**Proof of 4.** There are at least d distinct identity words of this length:
cyclically shift W^s by 0,...,d-1 positions. Their first gates differ, and a
cyclic shift of an identity word still has product identity. Every one is
absorbing by the same path argument. Uniform stationarity therefore has at
least two disjoint closed classes, and its Poincare spectral gap is zero.
Writing pi for the global uniform target, for every time t,

    || K^t(W^s, .) - pi ||_TV = 1-pi(W^s) >= 1-1/d >= 1/2.

Thus t_mix(1/4)=infinity. QED.

**CNOT version (proved).** Without z, take d=n and
a_i=CNOT(v_i -> v_{i+1}). The identical argument gives m_0<2n^2 N and frozen
windows b<=n-1 in the full NCT library. This has a slightly stronger window
threshold, but the preceding construction already uses only Toffoli gates.

**Consequences for constant/logarithmic windows (proved).** For any fixed
constant c, b(n)<=c log n is smaller than n-1 for all sufficiently large n.
Hence even the pure-Toffoli construction applies. Increasing m does not
remove these frozen states: all repetitions remain frozen. If even lengths
are desired, start with W^2 of length L_0=2m_0. For any positive threshold
H(N) polynomial in N, choose s=ceil(H(N)/L_0). The identity (W^2)^s has an
even length M satisfying

    H(N) <= M < H(N)+2n^2 N.

It is still frozen. This refutes an eventual worst-case fast-mixing theorem
at *every* sufficiently large polynomial-in-N length for these windows,
including a threshold of the transposition form C N^6 log N. It does not
assert reducibility at every individual length m.

## 4. Why polynomial gate simulation does not transfer this chain

**Proved distinction.** Functional simulation alone does not identify a
uniform law on literal circuit descriptions, nor a graph of allowed
equal-length local changes. A length-a encoding of each source gate turns
k source positions into ak target positions. Polynomial a does not preserve
a constant or O(log n) window bound. The encoded image also need not be all
target words, and target words can have unequal numbers of encodings.

For a quantitative transfer one needs a measure-preserving encoding/lift and
paths of legal target moves with controlled congestion. A source fast-mixing
theorem cannot establish global mixing for a target chain with the absorbing
states constructed above. Restricting the target to a coded image would be
a different distribution and kernel.

This argument does not say all gate-set comparisons fail. It identifies
precisely why polynomial circuit expressiveness is insufficient for the
fixed-length local-mixing transfer proposed here.

## 5. Boundaries, checks, and remaining scope

- n=1 (N=2): pure Toffoli has no gates. NCT consists of one NOT; its nonempty
  fixed-length identity space is a singleton at even lengths. The theorem
  starts at n=3 for pure Toffoli and at n=2 for CNOT.
- m=0: the empty word is a singleton. m=1: the stated NCT/pure library has no
  identity word. m=2: identity words are gg; a two-gate heat bath refreshes
  the entire word uniformly. These do not contradict the long frozen family.
- Odd m need not be impossible for NCT/Toffoli. With four wires (three data
  wires and z), the constructed pure-Toffoli cycle has r=7 and length 21.
  The even-length version above avoids any parity restriction when comparing
  to the transposition theorem.
- The rigidity lemma holds also at k=1 and k=d-1, including windows crossing
  the cycle seam. It does not assert rigidity at k=d; no sufficiency claim
  for b>=n-1 follows from the theorem.
- No assertion is made for changes at noncontiguous positions, variable
  length, arbitrary initial padding, or efficient direct sampling. A frozen
  state refutes worst-case convergence, not necessarily typical-start mixing.
- No unproved hypothesis is needed for the negative theorem. For a positive
  theorem with larger windows, the first missing obligation is irreducibility
  of that newly specified chain; an inverse-polynomial gap would be additional.

The exact finite audit is in frozen_check.py / frozen-results.json. It checks
orders for 2..12 data wires using truth-table cycle lengths and independently
using repeated linear action on basis vectors. Complete NCT replacement
fibers are enumerated, without imposing the proof's target-count restriction,
for every cyclic window of lengths 2..5 on six CNOT data wires; lengths 2..3
on four CNOT data wires; and lengths 2..3 on the common-control lifts with
five and seven total wires. Every fiber has size one.

Examples: four data wires give order 15 and identity length 60; six data
wires give order 21 and identity length 126. Thus on seven wires the pure
Toffoli word

    [ T(z,0 -> 1) T(z,1 -> 2) ... T(z,5 -> 0) ]^21

is frozen for all contiguous windows of at most five gates, even when NCT
replacements are allowed. Its order and identity evaluation are checked
exactly; the five-gate uniqueness for this controlled example is supplied
by the proof (the direct seven-wire fiber enumeration stops at length three).
