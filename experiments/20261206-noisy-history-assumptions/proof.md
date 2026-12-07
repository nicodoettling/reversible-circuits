# Noisy local histories: formal games, obstructions and primitive consequences

Date: 2026-12-06. Coordinator derivations, with separate exact probability
enumeration; no independent referee or agent certification. This note examines
options **4** (noisy trajectory observations) and **6** (interleaved faults).
It does not replace them with the older terminal-noise code assumption.

## 1. Common public model

The security parameter is the wire count n. Use the positive-control NCT
alphabet A_n of size d=(n^3-n^2+2n)/2, acting on {0,1}^n. NOT, CNOT and
two-control Toffoli are involutions. Products act rightmost first. Source
C is uniform in A_n^h and B(C)=C reverse(C) is a length m=2h identity word.
The clean trajectory is X_0=B(C), X_s=Phi_s(X_{s-1}).

The complete public program R=(Phi_1,...,Phi_T) consists of half holding
instructions and half local cyclic-rank shifts: choose r uniformly from
{2,3,4,5} intersect [1,m], choose a nonwrapping window uniformly among the
m-r+1 choices, and choose a public b-bit offset. Sort the same-product
length-r fiber lexicographically by gate IDs and rotate its rank by that
offset modulo its cardinality. The inverse uses the negative offset. For
m<2 use only holding instructions. Every fixed instruction is bijective
on all gate lists and preserves the evaluated circuit.

For a concrete growing family take n>=4, m=2n^2, T=m^2, and
b=n+ceil(log2 T)+ceil(log2 d^5)+40. The precise dyadic offset law is used;
no exact stationary sampling premise or global uniformity claim is needed.
The analysis below also permits any public efficiently computable trajectory
with m,T,d polynomial in n and an efficiently samplable hidden source.

**Proved efficiency:** listing d^r candidate blocks, r<=5, is polynomial
in n. Equality of two r-gate blocks can be checked on the union of their
at most 6r<=30 active wires. The constant truth-table cost is large, but
independent of n. Thus a rank instruction and its inverse are polynomial
in n. Full 2^n truth tables used in the experiments are only a finite
implementation, not this asymptotic efficiency argument.

## 2. Assumption 4: shared source versus independent sources

An observation descriptor u=(s,I,phi) specifies a time, a window of at most
r_0 gates, and an efficiently evaluable Boolean function of that window.
Write f_u(C)=phi(X_s[I]). The constant r_0 does not grow with n. All
descriptors and R are public. In Shared, sample one C and give
z_j=f_{u_j}(C) xor e_j for j=1,...,q, with independent Ber(eta) errors.
In Fresh, use independent C_j for the different observations, with the
same noise and descriptor law. Each one-observation marginal agrees.

This is a menu of games until the joint descriptor distribution is fixed.
The following theorem applies when, conditional on R, descriptors are iid
from a public law lambda_R independent of the hidden source. It also refutes
an interface permitting the adversary to request a repeated nonconstant
probe. It does not settle carefully designed correlated descriptor schedules.

### Proposition 4.1: repeated readouts

**Proved.** Fix R and a descriptor u. Let p=Pr[f_u(C)=1] and c=1-2eta.
For two independent noisy readings of u, the acceptance probabilities of
the equality test are

    Shared: 1/2 + c^2/2,
    Fresh:  1/2 + c^2(1-2p)^2/2.

Their difference is 2c^2 p(1-p). For a balanced readout and eta=1/4 this
is 1/8: equality occurs with probabilities 5/8 and 1/2. Rewrite length
does not enter this calculation. Mixing a marginal cannot remove a shared
latent value between two readings.

For a finite iid descriptor family of size M, accepting only if the first
two descriptors agree and the noisy bits agree gives advantage

    2c^2 E_R sum_u lambda_R(u)^2 p_u(1-p_u).

If a_R=E_u p_u(1-p_u), Cauchy-Schwarz bounds this below by
8c^2 (E_R a_R)^2/M. Bit or parity probes of constant-size gate windows
have polynomial-size descriptor families. Arbitrary Boolean local probes
need not: their number can be exponential. The next proof handles them too.

### Theorem 4.2: an iid local-readout obstruction without duplicate queries

**Proved under the iid descriptor hypothesis.** Let q>=2 and let K bound
the dimension of the real linear span of the centered clean readout
functions f_u-E_C f_u for every R. There is a randomized polynomial-time
test, using only the first two observed bits and four freshly simulated
sources, with distinguishing advantage

    A = c^2 E_{R,u,v} Cov_C(f_u,f_v)^2
      >= c^2 (E_R a_R)^2 / K.

For local windows of size at most r_0 a valid bound is

    K <= (T+1) sum_{r=1}^{r_0} (m-r+1) d^r,

where impossible window lengths are omitted. Hence K is polynomial in n.
Arbitrary efficiently evaluable phi are allowed in this bound.

**Explicit test.** Conditional on public R,u,v, generate four independent
fresh sources A,B,D,E. Set

    H=(f_u(A)-f_u(B))(f_v(A)-f_v(B)).

Independently generate noisy w_1 from f_u(D) and w_2 from f_v(E), using
the challenge's noise law. For challenge bits z_1,z_2 set

    G=(z_1-w_1)(z_2-w_2).

Accept Shared with probability (1+HG)/2, which is 0,1/2 or 1. No
covariance estimate, source recovery or training set is required. Write
gamma=Cov_C(f_u,f_v). Then E H=2gamma. In Shared, E G=c^2 gamma;
in Fresh, E G=0. H and G are independent conditional on R,u,v. The
acceptance gap is therefore c^2 gamma^2, always nonnegative.

**Dimension bound.** Every local function is a linear combination of the
indicators 1[X_s[I]=w], indexed by time, window and local word w. Centering
these indicators spans all centered f_u. In the Hilbert space L2(C), let
g_u=f_u-Ef_u and M=E_u(g_u tensor g_u). This positive operator has rank
at most K, trace a_R, and squared Hilbert-Schmidt norm
E_{u,v}<g_u,g_v>^2. Its nonnegative eigenvalues imply
tr(M^2)>=tr(M)^2/K. Average over R and use Jensen to obtain the bound.
There is no need to compute M or enumerate the hidden source space.

**Nonvacuity dichotomy.** Let Delta be TV(Shared,Fresh), including public
R and q iid descriptors. For each R,u use the more likely clean bit as a
reference, followed by independent noise. A coupling of Shared to this
reference fails with probability at most q E_{R,u} min(p_u,1-p_u);
the same holds for Fresh. Since min(p,1-p)<=2p(1-p),

    Delta <= 4q E_R a_R,
    A >= c^2 Delta^2 / (16 K q^2).

For fixed eta<1/2 and polynomial q,K, a nonnegligible statistical gap
therefore has a polynomial-time distinguisher. If the decisional statement
holds, the two worlds must already be statistically negligibly close.
This is a scoped obstruction to a nontrivial computational assumption,
not an assertion that the distributions always differ.

### Scope, boundaries and possible revisions

- q=0 or q=1: the laws coincide. At eta=1/2 all noisy bits are independent
  fair bits, so they coincide for every q and every descriptor schedule.
- Constant readouts or a deterministic source also make the game vacuous.
- At m=0 there is no nonempty window. An even-length source with n=1 is
  deterministic. Odd m does not belong to this palindrome-source family.
  The transposition identity parity condition is not being imported to NCT.
- Forbidding literally equal (s,I,phi) does not by itself remove equal
  functions: if no instruction touches I between two times, the same phi
  reads exactly the same state. The finite check exhibits this explicitly.
- The theorem assumes iid descriptors. Arbitrary correlated schedules,
  observation width growing with n, a hidden public-setup key that prevents
  source simulation, or other reference laws require new definitions and
  analysis. None is claimed secure here. A schedule must defeat dependencies
  beyond mere duplicate descriptors.
- This explains a difference from ordinary LPN: parity probes of a
  growing-length secret can span exponentially many functions. Constant
  local readouts of polynomially many gate-alphabet states have the above
  polynomial-dimensional span, even after long nonlinear rewrites.

## 3. Assumption 6: public program with interleaved faults

Use the common model with n>=4 and t=floor(m/16). Sample t distinct slots
from {(s,i):1<=s<T,1<=i<=m}, uniformly without replacement, and replace
each selected gate with an independent uniform gate after Phi_s. Apply
simultaneous different-position replacements in increasing position order.
Coincidental replacements are allowed. Finish the remaining public program
and publish (R,Y). The public interface exposes the complete literal circuit
Y, the full program R and all parameters; only C and the fault pattern are
hidden. The target is this sampler-defined law, not uniform circuits.

Define V(R,Y,C',E')=1 if B(C') is a palindrome of the required length,
E' contains at most t distinct admissible slots and gate replacements, and
the prescribed replay equals Y. This verifier checks the actual public
program; it does not accept arbitrary legal rewrite histories. No equality
of the recovered and originally planted witnesses is required.

**Conjecture A6, unresolved:** every PPT algorithm given a generated (R,Y)
finds a V-valid witness with only negligible probability in n. This specifies
a strong average-case search assumption. Local mixing alone does not prove
it. The full public program is already sufficient to invert the clean map.

### Proposition 6.1: easy regimes and limits of the small check

**Proved.** With no faults, apply Phi_R^{-1} and recover the palindrome.
For any constant t, enumerate at most ((T-1)m d)^t times a polynomial
factor in possible inverse fault corrections. Work backward through the
public program, restoring guessed previous symbols at guessed slots; at
the start, test the palindrome grammar and replay any candidate. This is
polynomial in n for constant t and succeeds on every generated instance.
No search over C is needed. It is not polynomial for t=Theta(n^2).

For a single fault, full endpoint tables give a faster finite filter. At a
candidate fault time let P=eval(V)=A y B, where A is a prefix and y the
current gate. The only possible identity-restoring gate at that position is

    g=A^-1 P^-1 A y.

Test whether g is in A_n, restore it, undo the earlier public prefix, and
check palindrome syntax. The planted single-fault explanation will be found.
Truth tables cost 2^n; this implementation is not an efficient asymptotic
attack. The generic fixed-t enumeration above supplies the polynomial claim.

### Proposition 6.2: sampler one-way function

**Conditional implication, proved reduction.** If A6 holds, one-way
functions exist. Fix a polynomial-length uniform random tape rho for the
generator and define

    F_n(rho) = (0,R,Y) on successful generation.

Use bounded rejection for uniform non-power-of-two choices. If at most J
range draws are needed, reserve n+ceil(log2 J)+40 independent attempts
per draw, each succeeding with probability at least 1/2. On any failure
output (1,rho), with padding to a fixed output length. Failure probability
is at most 2^(-n-40). Uniform range choices conditional on success have
the intended law; dummy fields give a fixed tape length. This modification
has negligible statistical effect and F is strictly polynomial-time.

Any preimage of a successful (0,R,Y) decodes to a valid source and exactly
t marked faults, hence to an accepted at-most-t witness. Failure-tagged
preimages cannot invert a successful output. Therefore any inverter with
nonnegligible probability contradicts A6. Random-tape ambiguity and multiple
valid explanations cause no problem: finding any preimage is enough.
This direction does not require every at-most-t witness to be converted
back to a sampler tape. Nor does it require a small null neighborhood,
pseudorandom Y, injectivity, a trapdoor, or hidden R.

## 4. Primitive consequences and what remains missing

Under A6, Proposition 6.2 gives an OWF. The following standard consequences
are conditional on that hardness; they are existence results with potentially
large overhead, not proposed practical protocols:

| Primitive | Reduction/dependency |
| --- | --- |
| Pseudorandom generator | HILL, **A Pseudorandom Generator from any One-way Function**, main theorem: [paper](https://www.cs.bu.edu/fac/lnd/pdf/hill.pdf). |
| Pseudorandom function | GGM, **How to Construct Random Functions**, main construction: [MIT primary source](https://dspace.mit.edu/entities/publication/9f471780-59e3-4c58-8165-dfa032e9b200). |
| Secret-key encryption and MAC | From the PRF: encrypt via a fresh random nonce r and pad PRF_k(r); use a separate PRF key for tags PRF_k(message). Nonce collisions must be negligible; extend outputs/domains for the chosen message lengths. |
| Bit commitments | Naor, **Bit commitment using pseudorandomness**, PRG-based interactive protocol: [author publication record](https://research.ibm.com/publications/bit-commitment-using-pseudorandomness). |
| Digital signatures | Rompel's OWF-to-UOWHF theorem plus Naor-Yung; use Katz-Koo's corrected full proof, **On Constructing Universal One-Way Hash Functions from Arbitrary One-Way Functions**: [paper](https://www.cs.umd.edu/~jkatz/papers/rompel.pdf). |

These are classical PPT implications. Quantum security would need a separate
quantum hardness statement and applicable quantum reductions. No claim is
made here about practical security levels or implementation cost.

Time-lock puzzles need an explicit sequential-time/parallel-depth hardness
statement and an intended solving mechanism. A6 only asserts inversion
hardness and supplies neither. Public-key encryption needs additional
structure beyond the reduction given here. Watermarking needs a defined
embedding/extraction game and resistance to functionality-preserving removal;
recovering a fault history is not that property. None follows from this audit.

Bare A4 decision hardness does not supply these primitives: at eta=1/2 it
holds identically and contains no computational hardness. The iid constant
local-window version has the stronger obstruction of Theorem 4.2. A repaired
decision-to-search construction would need a newly stated nonvacuous game
and its own reduction; it is not established by calling the noise LPN-like.

## 5. Validity assessment and first unproved obligations

**4:** reject adversarial repeated-readout variants and reject nontrivial
computational hardness for iid constant-local readouts under the common
publicly simulatable setup. The first obligation of any proposed repair is
to specify a descriptor design outside Theorem 4.2 and rule out cheaply
detectable dependencies. Hardness of such a repair remains unresolved.

**6:** keep as a formally meaningful candidate, with hardness unresolved.
Its first unproved claim is exactly strong average-case any-witness hardness
at the growing fault budget. No inference from dense transposition mixing
to this compact, public-program fault decoding problem is known. The small
check solves four one-fault instances, deliberately outside that growing
budget; it neither verifies nor refutes A6.

Basic obstruction audit: for n>=4 every NCT gate is an even permutation,
so sign is always +1, including after faults. Cycle type, fixed points and
the defining permutation character can filter semantic candidates, but
a statistic alone does not solve this search game. A fault changes the
endpoint by a prefix-conjugated product of two gates; multiple such defects
interact. Prior odd-multiplicity distinctions against uniform lists do not
recover fault witnesses and cannot be carried over as a search break.
Literal support and inverse-palindrome syntax are exposed; noiseless syntax
inversion and the one-fault filter are checked. Enumerating all bounded
fault explanations or splitting searches by intermediate states remains
exponential in a growing fault count without a new decoding argument.
No claim of a complete cryptanalysis or a lower bound against such algorithms
is made.
