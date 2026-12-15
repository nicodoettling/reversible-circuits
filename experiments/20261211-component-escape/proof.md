# Fixed-length ways to escape identity-word components

Date: 2026-12-11. Status: **proved** at the scopes stated below, with
coordinator reconstruction, correlated internal analytic audits, and exact
finite checks. No independent human or formal certification is claimed.

## 1. Models and conclusions

For a declared finite alphabet S of distinct reversible permutations, let

    Omega_S(m) = { (s_1,...,s_m) in S^m : s_1 ... s_m = I }.

Products act rightmost first. The target is uniform on these literal ordered
words. A window is contiguous and does not wrap across the circuit boundary.
For b>=2 and m>=2, the kernel stays put with probability 1/2; otherwise it
chooses k uniformly in {2,...,min(b,m)}, a start uniformly, and a uniform
length-k factorization of the old window product. Each move preserves the
exact m slots. Uniform stationarity follows by symmetric conditional
resampling. In identity-containing alphabets m=0,1 are singleton identity
fibers. The separate B_N theorem uses b=2.

The three principal conclusions are different statements:

1. For any identity-containing finite generating alphabet of diameter D,
   windows of size at most D+1 connect every nonempty fixed-length endpoint
   fiber. This gives O(N log N) windows for Kassabov alphabets on A_N or S_N.
2. For bounded-cardinality symmetric identity-containing alphabets on A_N
   or S_N with diameter O(N log N), every fixed b has maximal component
   mass tending to zero at m=ceil(N^4). In particular no fixed number of
   components carries almost all the uniform law in that regime.
3. There is a larger, succinct universal alphabet B_N=T_N T_N for which
   two-gate moves connect every identity word at every fixed m. Its gates
   act on at most four basis states but can involve all n=log_2 N wires.

The first is a growing-window theorem; the third counts B_N gates, not
elementary Toffoli gates. None is a bridge mixing-time theorem. The second
does not settle m=Theta(N), nor b growing with n.

## 2. A positive constant-window alphabet

Let N>=2 and T_N be all transpositions of {1,...,N}. Define the set of
distinct permutations

    B_N = {ab : a,b in T_N}
        = {I} union {all 3-cycles} union {all double transpositions}.

Thus |B_N|=1+2 binom(N,3)+3 binom(N,4), and B_N generates A_N. For N=2,
B_N={I}; for N=3 it is A_3; for N=4 it is A_4. On N=2^n basis states it
is described by at most four n-bit strings and a constant-size permutation.

**Theorem 1 (proved).** For every N>=2 and every m>=0, the full two-gate
heat bath on Omega_(B_N)(m) is connected. All intermediate circuits have
exactly m gates. Odd m is allowed because I belongs to the alphabet.

We first give a self-contained transposition lemma, independent of the
older unresolved literature classification in historical project documents.

**Lemma.** Every identity word of even length ell in T_N is connected by
adjacent same-product two-transposition replacements to (12)^ell.

**Proof.** Induct on N. For N=2 there is only one possible factor. For
N>=3, call a transposition incident if it moves N. If an incident t is
immediately followed by s fixing N, perform the Hurwitz replacement

    (t,s) -> (s,sts).

It preserves product; sts is still incident. Bubble all incident factors
into a right suffix, decreasing the binary inversion count at each swap.
If the suffix has at least two factors, inspect its first pair. For
distinct incident factors, rightmost-first multiplication gives

    (a N)(b N) = (a b)(a N),       a!=b.

This reduces the incident count by one. For an equal pair replace it by
(12),(12), reducing that count by two. Re-bubble and repeat. If exactly
one incident factor remained, the word would have the form P(a N), with
P fixing N. This moves N, contradicting the identity endpoint. Thus all
incident factors are eventually removed. Apply the induction to the word
on {1,...,N-1}. Length never changes. The empty word is included. QED.

**Proof of Theorem 1.** Choose any two-transposition decomposition of each
B_N gate. The m-gate identity circuit becomes a 2m-transposition identity
word. Apply the lemma and keep the original grouping into pairs of slots.
A transposition rewrite within one such pair does not change the B_N gate.
A rewrite across a pair boundary changes exactly two adjacent B_N gates,
and their product stays the same. Every intermediate paired product lies
in B_N by definition. Projecting the path therefore gives valid two-gate
heat-bath edges, possibly with repetitions, ending at I^m. This proves
connectivity without adding any B_N positions. QED.

**Uniformity distinction.** The proof projects paths, not probability
measures. The number of ordered transposition decompositions of a gate is

    c(I)=binom(N,2),   c(3-cycle)=3,   c(double transposition)=2.

The projection of a uniform 2m-transposition identity word weights a B_N
word by the product of its c-values. It is not the uniform B_N law. The
declared B_N heat bath has its own uniform stationary law and is connected,
but no rapid-mixing transfer is proved. Exact pair resampling by enumeration
is polynomial in N (at most O(N^8) candidate pairs), not polynomial in n.

**Compilation cost.** These primitives are global on wires. For n>=4 they
have O(n^2) NCT implementations, using the earlier borrowed-wire construction
in experiments/20261211-a3-connectivity/proof.md, section on the explicit
negative word. That construction implements the NOT controlled by n-2
bits, with one unrestricted borrowed bit, in F(n-3)=O(n^2) gates, restoring
the borrowed bit. Its action is a double transposition on an affine plane.
Two such planes intersecting at one basis point yield double transpositions
A=(a b)(c d), B=(a e)(f g); their commutator is a three-cycle on a,b,e.
Four independent bit directions produce such planes. An affine change of
coordinates sends any ordered distinct triple to any other; two distinct
nonzero differences over F_2 are linearly independent. Binary Gaussian
elimination implements that affine change in O(n^2) CNOT/NOT gates.
Consequently all three-cycles have O(n^2) implementations, and every double
transposition, a product of two three-cycles, does too. Cases n<=3 are
finite exceptions. This does not identify a B_N gate with one Toffoli.

In fact a nontrivial B_N gate cannot have constant Toffoli cost for large
n: if a circuit touches only r wires, every moved assignment to those
wires moves all 2^(n-r) settings of the untouched wires. A nonidentity
permutation moves at least two assignments, so its support has at least
2^(n-r+1) basis states. B_N support is at most four, forcing r>=n-1,
and at least (n-1)/3 elementary three-wire gates.

## 3. A general no-growth theorem using larger windows

**Theorem 2 (proved).** Let S be a finite generating set containing I,
with Cayley diameter D>=1. Windows of size at most D+1 connect every
nonempty length-m product fiber, for all m. A word reaches a canonical
representative in at most max(1,m-D) moves for m>=1.

**Proof.** Fix a shortest representative c(p) for each group element p.
For m<=D+1, the whole word can be refreshed (m<=1 gives singleton fibers).
For m>D+1, take the first D+1 slots of the current nonfrozen suffix. Their
product h has a representative of at most D symbols. Replace that block
by I followed by a representative padded to exactly D symbols. Freeze the
new first idle and repeat. When D+1 positions remain, replace them by the
fixed representative of the total endpoint, with leading I padding. At
each step only one contiguous block is touched and total length is m. For
identity the terminal word is I^m. QED.

D=0 is the trivial group. Without the I symbol this proof does not apply.
The bound is sharp for general groups: on C_(2D+1) with alphabet {0,+1,-1},
the word (+1)^(2D+1) is frozen under windows of size at most D. A k-slot
replacement has integer sum t in [-k,k]; equality to k modulo 2D+1 and
k<=D forces t=k and every letter +1. It is distinct from the all-idle word.

For a bounded-degree expander Cayley family, D=O(log|G|). Kassabov's
Theorems 2 and 3 supply this input for A_N and S_N, giving windows
O(N log N), not O(log n). His original generating sets may be symmetrized
and given an identity symbol, preserving bounded size and expansion.
No efficient geodesic algorithm, conditional sampler, or bridge gap is
inferred from this existence proof. Routing through I^m is used only for
connectivity; no congestion claim is made.

## 4. Why bounded Kassabov alphabets have many substantial labels

Here take G_N=A_N, N>=5, and a marked alphabet
S_N=(s_(N,0),...,s_(N,q_N-1)) of distinct generators. Assume I is symbol 0,
the alphabet is symmetric, q_N<=d for a fixed d, and its diameter satisfies
D_N<=a N log N for a fixed a. Fix b>=2. The same proof applies to any
unbounded subsequence of N, including N=2^n.

**Theorem 3 (proved).** For every epsilon>0, there are constants C_epsilon
and N_epsilon such that for every N>=N_epsilon and every

    m >= C_epsilon (N log N)^3,

each connected component of the b-window identity-word graph has uniform
mass at most epsilon. Therefore at m=ceil(N^4), the largest component mass
tends to zero. Any fixed number of components also has vanishing mass.
The constants depend on the alphabet family, d,b,a and epsilon and are
not asserted useful or effectively computable.

**Step 1: a finite relation table.** Record the alphabet size and, for
each k=2,...,b and every two k-letter index words u,v, the truth value of
eval_N(u)=eval_N(v). There are finitely many possible tables at fixed d,b.
If two indices N,M have the same table, then evaluating words in A_M
using matched gate labels is invariant under every allowed heat-bath move
over A_N. The table includes inverse-pair relations, so paired generators
(s_(N,i),s_(M,i)) form a symmetric alphabet containing (I,I).

**Step 2: the joint group.** If N!=M, both at least 5, the subgroup J
generated in A_N x A_M projects onto both factors. Since the factors are
nonisomorphic finite simple groups, J is the full product. For an explicit
proof, projection kernels give normal subgroups of each factor; if one
factor kernel is full, both factors are contained in J. Otherwise both
kernels are trivial and the projections identify the two factors, a
contradiction. Thus every A_M-valued label is possible over identity in
A_N when lengths are sufficiently large.

**Step 3: a diameter bound for this product.** Write K=|A_M| and D=D_N.
Choose, for each g in A_N, a word r_g of length at most D projecting to g,
with r_I empty. The words r_g s_i r_(g s_i)^(-1) generate the kernel A_M
and have length at most 2D+1: insertion of r_g^(-1)r_g along a kernel word
proves this directly by telescoping. A connected Cayley graph on K elements
has diameter at most K-1. Thus the joint diameter is at most

    Delta = D + (K-1)(2D+1).

**Step 4: endpoint labels become balanced.** A uniform symmetric
q-symbol walk Q on any finite group of diameter Delta satisfies

    gap(Q) >= 1/(q Delta^2).

Indeed choose one word of length at most Delta per group element, route
all ordered pairs by translates of these words, and apply Cauchy-Schwarz.
If H is the group order and A_s=sum_x(f(xs)-f(x))^2, this gives

    Var(f) <= (Delta^2/(2H)) sum_s A_s
           = q Delta^2 E_Q(f,f).

The identity letter has probability 1/q, so lambda_min(Q)>=-1+2/q.
The absolute nontrivial eigenvalue bound is consequently at most
1-1/(q Delta^2). Finite-dimensional spectral decomposition yields

    | |A_N|K Q^m(x,y)-1 |
       <= |A_N|K exp[-m/(q Delta^2)].

At m>=q Delta^2 log(3|A_N|K) the relative error is at most 1/3.
Conditioning on the A_N endpoint being identity, every A_M label then
has probability at most 2/K. Each heat-bath component is contained in one
such label event. M is fixed, so the required length is
O_M((N log N)^3). This uses endpoint mixing solely to measure a proved
component invariant, not to infer bridge mixing.

**Step 5: uniformity across N.** Discard table types that occur at only
finitely many indices; their combined occurrence set is finite. For each
remaining type T choose one fixed partner M_T of that type with
|A_(M_T)|>=2/epsilon. Every recurrent type allows this because its indices
are unbounded. For all sufficiently large N its type is recurrent and N
differs from all selected partners. Apply Steps 1-4 and take the maximum
of finitely many constants. This proves the theorem. Since
N^4/(N log N)^3 tends to infinity, the stated N^4 consequence follows. QED.

**S_N extension.** For N,M>=5 distinct, a subdirect subgroup of S_N x S_M
has common quotient trivial or C2, using the normal-subgroup classification
of S_N. It is the full product or the equal-sign subgroup. Its kernel over
S_N is S_M or A_M, of order at least |A_M|. The same Schreier and spectral
bounds applied to that subgroup give conditional label mass at most twice
the reciprocal kernel order. The finite-table proof is unchanged. The sign
constraint is thus accounted for, rather than assuming independent signs.

**Limits.** This does not exclude a giant component at m=Theta(N); it does
exclude the proposed uniform constant-component or giant-component repair
throughout all polynomial-N length regimes. Fixed b and bounded alphabet
cardinality are essential. No conclusion for b=O(log n) follows from this
finite-table proof because its constants would then depend on N.

The local-move invariants here are distinct from the previous Spin and
support-path invariants. Also, a bounded number d of gates each acting on
three wires can touch at most 3d wires and cannot generate A_(2^n) for
n>3d. Thus Kassabov's bounded list consists of global permutations; it is
not a constant list of ordinary local Toffoli primitives.

## 5. The previous explicit traps need not obstruct almost-all sampling

For the full three-wire alphabet A_3(n), the number of distinct gates is

    d(n)=1+n+21 binom(n,2)+40253 binom(n,3).

These coefficients count exact minimal support: 24-1-2=21 on two wires,
40320-1-3-3*21=40253 on three. For m=2q, the injective map w -> w w^(-1)
gives at least d(n)^q identity words. With the earlier canonical Spin lifts
all these words have positive spin as well.

Let R be the particular previously selected rigid family: one component
on each (2b+2)-wire subset, each of size 2^(m-1), at the admissible lengths
of experiments/20261211-a3-two-components/proof.md. Then both globally
and conditioned on positive Spin,

    pi(R) <= (1/2) binom(n,2b+2) (4/d(n))^(m/2).

This is tiny at m=Theta(2^n) for fixed b. It bounds only the exhibited
family, not every nongiant component. The conjecture of a component with
1-o(1) mass within one Spin sector remains **unresolved** for A_3(n).

## 6. Dependencies, verification, and next unproved steps

External input: Kassabov, *Symmetric Groups and Expander Graphs*,
https://arxiv.org/html/math/0505624v1, Theorems 2 and 3. The source
statements, bounded-degree hypothesis, and expansion-to-diameter use were
checked. Its theorem is used only for global endpoint diameter. All
connectivity and component-mass arguments above are proved here; the
simple-group and S_N normal-subgroup facts are the elementary group inputs.

Inherited inputs used only for the scoped A_3 rarity and compilation
paragraphs: the previous rigid component size and canonical lifts in
experiments/20261211-a3-two-components/proof.md; the borrowed-wire recursion
in experiments/20261211-a3-connectivity/proof.md. The new connectivity and
Kassabov obstruction do not depend on a Spin classification theorem.

Boundary tests: m=0,1; odd m for alphabets with I; transposition odd length
empty; N=2; small A_N exceptions; k-window bounds; inverse matching; and
same length throughout every construction. Exact checks and metadata are
in check.py and results.json. They enumerate complete fibers and connected
components, not only a selected subset of rewrites.

First unproved positive steps under the original local-wire constraints:

- Prove a giant-component theorem within a specified Spin sector for A_3(n)
  at a stated m, or find a typical-mass obstruction. Rarity of the known
  examples is insufficient.
- Find a universal gate alphabet with suitable physical Toffoli cost and a
  no-growth local path theorem; B_N solves the graph problem at a different
  primitive cost.
- Prove quantitative mixing of uniform B_N identity words. Connectivity and
  transposition lifting do not give this because of unequal lift weights.
- For a growing-window Kassabov chain, implement the large exact conditional
  and prove a gap if efficient sampling, rather than connectivity, is needed.

The worker reports preserve the broader abstract short-presentation
obstruction and its initially missing rate; the finite-product argument
above supplies a polynomial-N rate without assuming nonamenability of an
unknown presentation. No failed positive result is silently promoted.
