# Interleaved-fault history recovery: formalization and attacks

Date: 2026-12-06. Author derivations and finite checks; no independent referee,
formal proof assistant or worker certification. Status labels below apply at
their displayed scope. The user's explicit hardness task supersedes the older
mixing-only GOAL_SPEC. The project map and recent HANDOFF entries also supersede
older blanket statements that all local-mixing results remain open; none of
those mixing theorems supplies the cryptographic premise considered here.

## 1. The public experiment and its search relation

**Definition.** Let n be the security parameter, A_n a polynomial-size alphabet
of compact reversible gates, and m(n), T(n), t(n) polynomially bounded. Circuit
products act rightmost first. Let B_n be an explicitly specified source family,
sampled efficiently by S_n(z). Its source witnesses z have polynomial length.
When we use a membership test below, we additionally require efficient source
recognition and witness extraction; efficient sampling alone does not imply it.

A sampled **nominal program** R=(Phi_1,...,Phi_T) contains total, deterministic,
efficiently computable gate-list maps. Each Phi_s is local, length preserving,
and circuit-product preserving. In the concrete candidate it is also a
bijection with an efficient inverse. The maps must be defined on nonidentity
words, since a fault can change functionality. Publish every instruction and
all nominal randomness, including holding steps. The actual intermediate
states and fault records are hidden. Exposing a literal trace that identifies
which prescribed replacements failed would define a different game.

For T>=2 the admissible slots are

    D={(s,i): 1<=s<T, 1<=i<=m},    L=|D|=(T-1)m.

A fault pattern E is a set of distinct slots with replacement symbols. At time
s apply Phi_s, then all its marked replacements in increasing position order.
The final instruction Phi_T has no subsequent fault. Write

    X_0=S_n(z),
    X_s=F_{E_s}(Phi_s(X_{s-1}))  (1<=s<T),
    Y=Phi_T(X_{T-1})=:Exec(R,S_n(z),E).

Generation samples R, z, and exactly t distinct slots uniformly without
replacement, replacing their symbols independently uniformly in A_n. A marked
replacement may equal the current symbol. Require 0<=t<=L. Other fault laws
are possible, but are different assumptions and must be specified separately.

Publish (1^n,R,Y,desc(B_n),t) and the frozen model parameters. An adversary wins
by returning (z',E') with at most t distinct admissible slots and

    Exec(R,S_n(z'),E') = Y.

This compares literal gate lists and replays the *given* program. A different
legal rewrite history, an equivalent endpoint function, a close word, or
recovery of only a semantic error does not suffice. The witness need not be
the originally sampled one. The verifier is polynomial in n and output size;
it never solves unrestricted circuit equivalence.

**Conjecture (strong average-case interleaved-fault recovery, unresolved).**
For every probabilistic polynomial-time A there is a negligible function nu
such that

    Pr[V(R,Y,A(1^n,R,Y,desc(B_n),t))=1] <= nu(n).

The probability includes all generator and adversary randomness. This asserts
hardness on sampled valid instances, not merely worst-case NP hardness or
ambiguity of the original history. It is not a statement that all possible
source families, programs or fault budgets yield hard problems.

### A concrete compact specialization

Use the distinct positive-control NOT/CNOT/two-control-Toffoli alphabet on n>=4
wires. Its size is d=(n^3-n^2+2n)/2, and all gates are involutions. Set

    h=n^2, m=2h, T=m^2, t=floor(m/16),
    b=n+ceil(log2 T)+ceil(log2(d^5))+40.

Sample C uniformly in A_n^h and set S_n(C)=C reverse(C). Each instruction holds
with probability 1/2. Otherwise choose r uniformly in {2,3,4,5}, a uniformly
chosen nonwrapping window of length r, and a uniform b-bit integer a. Sort its
same-product length-r fiber lexicographically by gate IDs and rotate its rank
by a modulo the fiber size. The inverse uses -a. These public maps preserve
the product even on faulty words. The experiment is the exact dyadic law,
not an asserted exact heat bath or a uniform law on identity circuits.

**Proved efficiency.** Enumerate at most d^5 candidate blocks. Compare two
blocks on the union of their at most 30 active wires. The resulting constant
truth-table factor is very large but independent of n, so forward/inverse
updates and certificate verification are polynomial in n. The experimental
implementation instead uses 2^n-entry tables: valid for finite tests, not the
asymptotic efficiency argument. Polynomial in permutation degree 2^n would
not suffice for this cryptographic model.

**Important distinction.** Reversible gates do not make a gate-list update
invertible. A heat-bath instruction that overwrites the block by an absolute
sampled rank can be many-to-one even when its coins are public. The cyclic
rank realization deliberately removes hidden clean-history inversion: here
any hardness must survive efficient inversion of every nominal update.

## 2. Attacks and exact easy regimes

### Proposition 1: a fixed number of faults is easy

**Proved** for invertible public updates and efficiently recognizable sources.
Let d=|A_n| and L=(T-1)m. Recovery takes at most

    poly(n,m,T) sum_{j=0}^t binom(L,j) d^j
      <= poly(n,m,T) (t+1)(Ld)^t

steps, allowing a polynomial factor for each update implementation. Work
backward: enumerate the faulty slots, guess the old symbol at each, save its
currently visible symbol as the forward replacement, and undo the updates.
At time zero test B_n and extract a source witness. The planted explanation
is among the branches, and forward replay checks the returned certificate.

For any constant t and polynomial m,T,d this is polynomial in n. With t=0 it
is just inverse execution. A bounded budget intended to mean a constant
therefore refutes the proposed hardness in this model. A growing budget is
necessary, not sufficient. This bound is XP in t, not an f(t)poly(n) bound;
we do not claim fixed-parameter tractability. At constant m, finite-state
minimum-cost dynamic programming is polynomial in T,d even for growing t.

### Proposition 2: commuting coordinate programs are easy at every budget

**Proved.** Suppose each Phi_s just permutes positions, and the alphabet
commutes, so the updates preserve circuit product. Invert the net coordinate
permutation on Y to obtain W. Each interleaved substitution becomes one
substitution in these coordinates. For the palindrome source, the exact
distance to B_n is the number q of unequal mirrored pairs. Construct a nearest
palindrome by retaining the first half and matching the second half.

For a generated instance q<=t. Apply Phi_1 to both that palindrome and W,
replace their q differing coordinates just after Phi_1, and execute the rest
of the program. The result is Y. This gives a valid witness in polynomial time
for arbitrary t, with all faults strictly between instructions when T>=2.
In particular, at t>=m/2 this benchmark admits a witness for every Y. This
threshold is not asserted for general nonlinear rank programs.

Thus merely distributing faults through time does not create hardness.
NOT-only alphabets with adjacent swaps supply a genuine reversible-circuit
example, not just an abstract bit-string counterexample.

### Proposition 3: moving faults to the endpoint changes the allowed errors

**Proved identity.** Put Psi_s=Phi_T ... Phi_{s+1}. A single fault after time s
has endpoint action

    Y=(Psi_s F Psi_s^-1)(Phi_R(B)).

The transported map need not be a one-position replacement. For multiple
fault layers the corresponding conjugated maps compose in chronological
order (latest on the left). There is no general fault-count-preserving
equivalence to terminal Hamming noise.

**Exact finite refutation** of equality of these neighborhoods: the exhaustive
n=2,m=4,T=32 tests find, for seeds 7601/7602/7603, respectively 72/65/72
endpoints reachable with one interleaved fault but needing at least two
terminal edits from every clean output of the same R. This proves failure of
the proposed general equivalence on those finite programs, not a growing-n
hardness result. The full programs, witnesses, distances and direct enumeration
cross-checks are in results.jsonl. Inverse error spreading alone is not hardness.

## 3. Counting valid endpoints and conditional consequences

### Proposition 4: a space-time neighborhood-volume bound

**Proved.** For any fixed deterministic R on d-symbol, length-m words and any
source set B, let Reach_t(R,B) be all endpoints with at most t replacement
faults in the L admissible slots. For U uniform on A_n^m,

    Pr[U in Reach_t(R,B)]
      <= min(1, |B|/d^m sum_{j=0}^t binom(L,j)(d-1)^j).

For each fixed source, discard all no-op faults; their removal leaves every
state unchanged. Choose its j effective slots and at most d-1 changed symbols
sequentially. This bounds histories and hence endpoints, with overlaps only
reducing the count. Invertibility is unnecessary for this upper bound.

For the concrete palindrome source |B|=d^(m/2),

    Pr[U in Reach_t] <= (t+1)(Ld)^t d^(-m/2).

At m=2n^2,T=m^2,t=floor(m/16), n>=4, use L<m^3=8n^6 and d>=n^3/4 to get

    Pr[U in Reach_t]
      <= (t+1) (2^17 n^-15)^(m/16),

which is negligible in n. Indeed (Ld)^t d^-m/2 <= (L/d^7)^(m/16).
The inequality remains true with the floor because Ld>1. This is a union
bound, not an endpoint-uniformity or minimum-distance assertion.

**Conditional implication.** Indistinguishability of (R,Y) from (R,U) would
imply the any-witness search assumption: run the solver and verify its answer.
Its null success is at most the displayed negligible mass. This *stronger*
decisional assumption has not been established or recommended. The earlier
terminal-noise distinguisher cannot automatically be transferred here, and
search hardness does not imply pseudorandomness of the observed circuit.

### Proposition 5: the search assumption implies one-way functions

**Conditional theorem with a proved reduction.** Encode the generator using
a fixed polynomial-length uniform random tape rho, and output F_n(rho)=(R,Y)
with fixed encodings and a success tag. Each preimage of a successful output
reconstructs a valid source and exactly t marked faults, hence an accepted
at-most-t witness. A nonnegligible inverter therefore violates the assumption.

For exact finite-range choices, reserve n+ceil(log2 J)+40 attempts per draw,
where J is a polynomial upper bound on the number of draws, each succeeding
with probability at least 1/2. Conditional successful draws are uniform. On
any exhaustion output a distinct failure tag and rho, padded to fixed length.
Failure probability is <=2^(-n-40); the function is total and polynomial time.
Its failure-tag branch has no preimages for a successful tagged endpoint.
This handles finite alphabets and sampling t distinct slots without silently
assuming an unbounded-time exact sampler.

This implication needs no unique history, injectivity, decision-to-search
theorem, trapdoor, or semantic equivalence test. It gives no practical security
level. Public-key encryption, time-lock puzzles and obfuscation do not follow
from the reduction supplied here.

## 4. A linear diagnostic, not a hardness reduction

In a separately declared binary linear version, let the source be ker(H_0),
let each public update be an invertible linear matrix M_s, and let faults flip
bits. Put M=M_T...M_1 and H=H_0 M^-1. If e_{s,i} denotes a flip at (s,i),

    Y=M X_0 + sum_{s,i} e_{s,i}(M_T...M_{s+1}) e_i,
    H Y = A_R e,

where column (s,i) of A_R is H(M_T...M_{s+1})e_i. Conversely any binary
e with weight <=t solving this syndrome equation yields

    X_0=M^-1(Y-sum e_{s,i}(M_T...M_{s+1})e_i) in ker(H_0).

**Proved algebraic equivalence** for this linear specialization: recovery is
sparse syndrome decoding with a structured, public space-time matrix. It
explains why public invertibility does not remove a growing sparse-error
constraint. It does not show that A_R is a random matrix, that its columns
are independent, that this variant is LPN-hard, or that NCT rank rotations are
linear. For source context only, [Brakerski--Lyubashevsky--Vaikuntanathan--Wichs,
TR18-056](https://eccc.weizmann.ac.il/report/2018/056/) proves a different
worst-case-to-LPN reduction with specific decoding and high-noise restrictions.
That result is not a dependency or a security reduction for this proposal.

## 5. Boundaries, cryptanalytic coverage and remaining obligation

- m=0: only the empty circuit; no nonzero valid fault budget. Recovery is easy.
- Odd m: not in this palindrome source. This is a source restriction; NCT gates
  are not literal point transpositions, so transposition parity is not imported.
- m=2: constant-state-space dynamic programming makes recovery polynomial even
  with growing T and t. n=1 (two-point domain) with the positive NCT alphabet
  has one gate; every even-length source and replacement is identical.
- T=0 or T=1: there are no internal fault slots. Only t=0 is allowed and the
  clean inverse works. d=1 is similarly trivial. For general models, exclude
  empty source families and impossible t>L rather than condition implicitly.
- All NCT gates at n>=4 have sign +1, including faulty gates. The sign test
  carries no source or fault-location information here. The finite code checks
  it directly. Cycle counts, fixed points, moved points, the standard character
  fixed_points-1, and the two-subset permutation character are recorded as
  semantic diagnostics. They can filter histories but are not recovery
  certificates. Complete endpoint tables and these exact counts cost 2^n in
  the finite backend; pointwise evaluations are polynomial in compact size.
- Literal wire support, gate multiplicities, adjacent repeats and inverse
  palindrome mismatches are exposed and tested. An identifiable nonuniform
  marginal can defeat a decisional proposal without finding a witness for this
  search relation. The complete one-fault semantic filter checks inverse syntax
  and replays a witness, instead of calling a statistic a search attack.
- The tiny minimum-cost DP is cross-checked by enumerating every one-fault
  history, all returned certificates, and separate meet-in-the-middle cost
  computations. Midpoint matching has no general polynomial bound when the
  circuit state space or source frontier is exponentially large. Failure of
  the one-fault decoder on a two/three-fault input is not evidence against
  unrestricted decoding. No large-budget solver was implemented here.
- Faulty endpoints need not compute identity. If the eventual application
  requires exact identity circuits, conditioning faults on semantic cancellation
  or appending corrections changes the experiment and requires a separate
  assumption and analysis.

**First unproved claim, standalone.** For the frozen growing NCT family in
Section 1, every PPT algorithm has negligible probability of finding a source
palindrome and <=floor(m/16) admissible interleaved replacements replaying to
the public endpoint under the public program.

No theorem in this audit establishes that claim. The proofs establish a valid
efficient relation, easy variants, a counting bound and conditional consequences.
The next substantive cryptanalytic target is a solver using the full growing
budget (for example a bounded layered-constraint solver), measured by verified
any-witness success. Finite error diffusion, slow local mixing and lack of an
obvious attack are not substitutes for this missing hardness evidence.

## Dependency list

Proved here: backward enumeration; commuting recovery; transported-fault
identity; endpoint counting; implication from the separately postulated
decisional game; sampler-map OWF reduction; linear syndrome algebra.

Existing scoped input: the cyclic-rank Encoder and fixed-window active-wire
efficiency argument in the December 4/5 computational-code reports. The earlier
untracked December 6 note already contains the core A6 game, fixed-t argument,
one-fault semantic formula and OWF reduction; those are not claimed as new.
The present audit preserves that note and adds the explicit easy family,
space-time counting, neighborhood counterexamples and finite candidate tests.

Empirical/exact finite evidence: check.py and results.jsonl, with all seeds,
commands, input witnesses and replay checks. Conjectured input: growing-budget
search hardness (and, only where invoked, the stronger new decision assumption).
No Hurwitz classification, mixing theorem or external cryptographic hardness
theorem is used to prove an attack or an unconditional security claim.
