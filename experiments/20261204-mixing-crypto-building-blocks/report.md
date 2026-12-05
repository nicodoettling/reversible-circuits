# Cryptographic building blocks from local rewrites

Date: 2026-12-04. Verdict: **keep conditional constructions and the canonical
compiler lemma; leave every growing-parameter hardness/mixing claim open.**
Starting commit: `b96b214f636af3e865bf3eb3bbf44859205d1a13`.

The useful architecture is our history-derived one-way function, a separate
equivalent-description hiding hypothesis for the local walk, and, for delay,
a separate sequential-computation hypothesis. These inputs play different
roles. This audit proves the compiler bridge and checks which published
applications accept these inputs. It does not validate any security parameters.

## 1. Models and the retained computational assumption

All adversaries see complete circuit descriptions. Products act rightmost
first. On n wires use the distinct positive-control NOT/CNOT/Toffoli alphabet.
The kernel K on length-m words holds with probability 1/2; otherwise it chooses
uniformly a feasible r in {2,3,4,5}, uniformly a nonwrapping window of length r,
and uniformly a length-r word with exactly the same permutation as that window.
At m<2 define a hold. Evaluation and all asymptotic costs use compact gate
lists: polynomial in n and m, not in N=2^n. Constant-window enumeration is
polynomial with large constants; strict polynomial-time sampling uses negligible
truncation error as in the existing formalization.

Let H denote the frozen clean bounded-history assumption in
[the prior formalization](../20261204-rewrite-history-attack/formalization.md):
for n>=4, h=n^2, m=2h and T=m^2, sample a uniform palindrome B=CC^-1 and
publish W drawn from K^T(B). No uniform classical PPT algorithm recovers
**any** palindrome and legal history of at most T updates ending at W with
nonnegligible probability. The noisy candidate is separate and need not be
assumed for the applications here. The target is this finite-time distribution,
not global identity-uniformity.

**Proved previously:** H is equivalent, up to negligible sampling truncation,
to one-wayness of its explicit tagged sampler map F on uniform random tapes.
**Conjectured/unvalidated:** H itself. The previous attacks recovered all 40
distinct main clean instances (n=4..8) and all 32 noisy instances (n=4,5)
eventually tested, using methods exponential in n. This adverse finite evidence
is retained; it neither proves asymptotic inversion nor supports deployment.
Write H_nu for the explicitly stronger assumption against classical nonuniform
polynomial-size circuits. Nothing in this audit proves that upgrade.

## 2. A useful-range local-mixing assumption

Fix a circuit class C, a common padding rule Pad, a supported range R of
(lambda,n,s,m), and an explicit schedule T(lambda,n,m). All dimensions, padding,
update costs and T must be polynomial in the security parameter and compact
input size. Set

    Scr(W) = K^T(Pad(W)).

**Candidate M_R (computational equivalent-description hiding):** for every
pair W0,W1 in the supported class computing exactly the same permutation on
all wire states, with the same public dimensions, the two full descriptions
Scr(W0), Scr(W1) are computationally indistinguishable. Quantify over chosen
equivalent pairs and polynomial auxiliary data z independent of the fresh
walk coins; z may contain the pair itself, correlated keys and earlier outputs.
Use the strong nonuniform version when invoking the strong applications below;
the uniform version must be named separately.

This is a falsifiable assumption about our specified local algorithm, rather
than an unnamed obfuscator. Its intuition is that local replacements erase
the starting implementation while preserving the computed function. Under
correctness and polynomial overhead, its cryptographic content is scoped
indistinguishability obfuscation (iO). It is a substantial new hypothesis;
H does not imply M_R, and no reverse implication is established here.

**Proved sufficient condition:** suppose a single law nu_(pi,n,m) exists for
each supported endpoint such that every allowed padded W computing pi obeys

    TV(K^T(W), nu_(pi,n,m)) <= epsilon(lambda).

Then the distinguishing advantage between two such starts is at most
2 epsilon, by the triangle inequality, also after conditioning on z. A
uniform common-component stationary law is sufficient if that component
contains every supported start. Separate mixing in different components is
insufficient. Negligible epsilon, for example 2^-lambda, and polynomial
T(n,m,log(1/epsilon)) would suffice statistically. Computational M_R may hold
without such statistical mixing; no equivalence is asserted.

A concrete way to state the **broad** useful-range hypothesis is to fix
polynomials p,q and require the property for all canonical lifts in Section 3
of size-s Boolean circuits, padded to common length m=p(lambda,s,k,ell),
after q(lambda,n,m) updates. The polynomial p must cover the O((s+ell)^2)
lift size. We do not know valid p,q. A **restricted** version need cover only
the evaluator family and every hybrid circuit in one named security proof.
Typical random starts, identity endpoints alone, and bounds polynomial in
N=2^n do not establish either required coverage.

**First unproved lemma for this route:** choose a growing polynomial compact
range and schedule for which these supported pairs satisfy M_R. Proving
negligible-error convergence to one common law would discharge a stronger
obligation. This audit does not establish common-component membership.

## 3. Proved bridge: canonical reversible compilation on every state

Let C compute f:{0,1}^k -> {0,1}^ell with Boolean size <=s. Give all circuits
the same work register z of size s'=O(s+ell), output y, dirty flag b and one
dirty borrowed bit a. A usual reversible NCT evaluator A_C writes gate values
into fresh work positions by XOR. On nonzero z its values may differ. Let
Copy XOR the designated output work bits into y, and set

    U_C = A_C^-1 Copy A_C.

For all states, U_C(x,y,z)=(x,y xor F_C(x,z),z), with F_C(x,0)=f(x).
Consequently U_C is an involution. Let Q flip b exactly when z=0, and let V
apply U_C controlled by b. Then

    L_C = Q V Q V
    L_C(x,y,z,b,a) = (x, y xor ([z=0] f(x)), z,b,a).

**Proof:** z stays fixed. The two applications of U_C have exponents b and
b xor [z=0], whose XOR is [z=0]. Both flag flips cancel. Thus the resulting
permutation depends only on f and the common register sizes, including on
dirty workspace. This closes the gap left by ordinary clean-ancilla
compute-copy-uncompute compilation.

All gates can be compiled to NCT with polynomial overhead. A k-controlled
NOT uses one arbitrary borrowed bit d: split controls into A,B, let U toggle
d on A and V toggle the target on (d,B). The word UVUV toggles the target
by the product of all original controls and restores d. Recursively borrow
an inactive control or the target, restoring it exactly; balanced splits
give O(k^2) NCT gates. The bases have at most two controls. Hence Q costs
O((s')^2), and controlling each NCT gate in U_C costs a constant using a.
The full lift has O((s+ell)^2) gates and O(s+k+ell) wires. The dirty extra
registers also avoid a silent parity obstruction in the large-register NCT
group. See the [compiler proof](roles/compiler/report.md) for the recurrence.

Length padding is possible using gg=id and, on two distinct wires,
c a c a b=id where a=NOT_x, b=NOT_y, c=CNOT_(x->y). These length-2 and
length-5 identities realize every padding deficit >=4. The present lifts
are even-length, so common even padding alone suffices for them. Padding
does not prove local connectivity. Odd transposition identity words remain
impossible in the different all-transposition model.

**Conditional theorem:** if broad M_R covers all these padded lifts, then
compile C to L_C, scramble it, initialize z=y=b=a=0 for evaluation and read y.
Equivalent Boolean circuits give exactly equal input permutations for M_R;
the result is general Boolean iO with polynomial overhead and the same
adversary quantifiers. Restricted coverage gives only restricted iO.

The coordinator independently reconstructed the two cancellation arguments
and implemented [exhaustive checks](check_compiler.py). All 6,160 input checks
passed, including dirty borrowed bits for 0..8 controls, eight Boolean
formulas on every 9-wire state, three equivalent formula pairs, empty
workspace and the odd padding identity. [Raw output](compiler-check-results.json)
records the commit, command, Python version and script hash. These are finite
implementation checks; the algebra supplies the general argument. No sampler
logic changed and no empirical security or mixing inference is made.

## 4. Applications that actually retain our OWF

**Conditional: H gives watermarkable signing capabilities.** Goyal, Kim,
Manohar, Waters and Wu, *Watermarking Public-Key Cryptographic Primitives*,
[Corollary 3.12](https://www.cs.utexas.edu/~dwu4/papers/WatermarkPK.pdf), gives
fully collusion-resistant watermarkable signatures from OWFs, with public
marking and extraction. Usefulness means producing valid signatures on an
inverse-polynomial fraction of messages; attackers receive complete marked
programs. Use the same uniform PPT model as H. Claiming nonuniform security
requires H_nu and matching reductions. This corrects the overly broad claim
that every watermarking application requires a second mixing assumption.
Signing capability, rather than a fixed signature output string, is preserved.
Public efficient exact local rewriting can be applied afterward: a reduction
can perform the same postprocessing itself. It is not needed for this theorem.

**Conditional: H_nu plus a nonparallelizing-language premise gives weak
time-lock puzzles.** In Bitansky et al., *Time-Lock Puzzles from Randomized
Encodings*, [Definitions 3.6/3.8 and Theorems 3.10/3.11](https://eprint.iacr.org/2015/514.pdf),
the OWF provides ordinary randomized encodings. The additional premise, denoted
NP_eta here (unrelated to the complexity class NP), is: for fixed 0<eta<1 and
each polynomial delay t, there is L in DTIME(t) that no polynomial-size circuit
family of depth t^eta decides at all sufficiently large input lengths. Security
uses any smaller exponent epsilon<eta and a polynomial minimum delay.
Weak generation has depth poly(log t,lambda) but size/work poly(t,lambda);
solving takes t poly(lambda). It permits parallel generation, not a cheap
sequential sender. The cited strong theorem uses nonuniform security, so the
upgrade from H to H_nu is explicit.

**Conditional: H_nu + broad M_R + NP_eta gives succinct time-lock puzzles.**
The canonical lift supplies the all-circuit iO input to Bitansky et al.
[Theorems 3.4 and 3.7](https://eprint.iacr.org/2015/514.pdf). Together with our
OWF this gives succinct randomized encodings and time-lock puzzles with
generation polylog(t) poly(lambda), solving t poly(lambda), and the specified
polynomial depth gap. This is a composition through succinct encodings, not
scrambling a literal t-gate unrolling at zero cost. For a restricted M_R,
coverage of every encoding-construction hybrid remains a separate obligation.
No quantum security, tight wall-clock delay, or VDF verification follows.

The ePrint version numbers the weak-puzzle theorem 3.11; the older
[author-hosted version](https://ntt-research.com/wp-content/uploads/2022/06/Time-Lock-Puzzles-from-Randomized-Encodings.pdf)
numbers it 3.10. We checked the premises, not just theorem numbers. The main
proof's hard-language hybrids explain why an unspecified counter-only circuit
class is insufficient. Neither mixing time nor length of a recorded rewrite
trajectory lower-bounds the depth of all algorithms producing a terminal value.

## 5. Planted functional watermarks: retained gaps and attacks

The checked PRF watermarking route has an extra dependency. Cohen et al.,
*Watermarking Cryptographic Capabilities*,
[Theorems 5.4 and 6.1](https://justinholmgren.com/papers/watermarking.pdf), uses
injective OWFs and all-circuit iO; Theorem 6.1 gives message embedding with
lunch-time marking queries and usefulness above 1/2 by an inverse polynomial.
Our sampler OWF is highly noninjective. We have not supplied injective OWFs
or an alternative theorem removing this premise. Thus H plus M_R alone does
not instantiate that cited construction. Functional correctness there allows
negligible error. Do not silently strengthen its query or collusion model.

**Refuted narrow prototype:** a single secret-trigger query is insufficient
for extraction against approximate reimplementations. An attacker independently
selects a uniformly shifted codimension-k subcube of density delta=2^-k and
erases outputs there. It retains at least 1-delta of the program's behavior,
but erases any fixed hidden trigger with probability delta. For inverse-
polynomial delta, the query-only extractor fails nonnegligibly. This refutes
that extractor, not all code-aware extraction from one-point planted programs.
Redundancy and an actual unremovability argument are still needed.

**Proved scope obstructions:** an identity host admits direct identity
reimplementation; exact local rewrites preserve semantic marks but do not
cover arbitrary useful attacker code. If two syntax-only marks mix to laws
of TV distance delta for each fixed extraction key, their optimal bit
extraction success is at most (1+delta)/2. Common-fiber mixing erases such
marks. A semantic plant changes the function and avoids this particular
obstruction, without automatically proving unremovability.

## 6. Reconciliation and next mathematical target

The delay and watermark workers correctly flagged all-state reversible
compilation as missing in their independent reports. The compiler worker's
construction and coordinator algebra/checks resolve that specific gap for
the broad class. Those reports are preserved as independent snapshots;
this synthesis supersedes that open-lemma assessment. Restricted hybrid
coverage, the compact mixing/hiding schedule, H's security and NP_eta remain
unproved. The injective-OWF and single-trigger findings are retained negatives.

The next focused local-mixing target is M_R for the canonical guarded-XOR
lifts above, first on an explicitly selected family needed by an application.
Search for invariants or syntax distinguishers between equivalent compiled
formulas, then determine whether their padded words share a component.
Connectivity alone is not the final goal: the cryptographic requirement is
negligible chosen-pair distinguishing advantage at polynomial compact size.
No further run is launched or security schedule selected in this audit.
