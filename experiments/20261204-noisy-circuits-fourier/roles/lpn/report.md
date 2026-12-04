# LPN, public reversible encoders, and fault syndromes

## Verdict and scope

**Promote the exact reductions and obstructions; keep nonlinear security as a
conjecture.** There is an exact standard-LPN baseline with complete public
circuit descriptions and no equivalent-circuit compiler. A useful second
formulation interprets LPN as recovery of hidden NOT faults in a public CNOT
identity skeleton, given its fully described effective endpoint. A public
nonlinear reversible encoder yields a concrete new decoding assumption, but
the CNOT baseline does not prove its security.

The target here is computational indistinguishability of noisy encoded data
from uniform data, represented canonically as reversible circuits. It is not
uniformity of literal identity words. No Markov kernel is used, and no sampler
mixing result is a cryptographic premise. All circuits act on column vectors,
and products/compositions act rightmost first. Arithmetic below is over F_2.

Status labels: the reductions, circuit identities and elementary counting
bounds below are **proved**; hardness under standard LPN is **conditional**;
the specified nonlinear encoder conjecture is **unresolved/conjectured**.

## 1. An exact full-description baseline

Let k be the security parameter, r=poly(k), 0<eta<1/2, and sample

    A <- F_2^(r x k), s <- F_2^k, e <- Ber(eta)^r, y=As+e.

For v in F_2^r, let T_v(x)=x+v and describe it canonically by one NOT gate on
each wire i with v_i=1, in increasing wire order. Publish A (or equivalently
the canonical circuits for its column translations) and the complete canonical
gate list T_y. Compare this with A and T_u for independent uniform u.

**Proposition 1 (proved).** Distinguishing these circuit distributions is
exactly decisional LPN with the same parameters and advantage.

Proof: (A,y) can be encoded in the stated format in polynomial time. Conversely,
read y from the gate list, or evaluate T_y at 0. Both transformations are exact.
The group identity

    T_y = (product_i T_(A_i)^(s_i)) T_e

is true because translations commute and add. The published circuit is the
canonical T_y, not the right-hand-side factorization. Publishing that
factorization would reveal the selected columns and usually the secret.

This is deliberately standard LPN, not a new independent security claim. It
establishes that exposing the complete circuit description does not itself
preclude an LPN-type assumption: the public object must encode the received
word, rather than a secret-dependent construction transcript.

All nonzero translations on r wires have the same cycle type (2^(r-1)
disjoint transpositions), no fixed points, and even sign for r>=2. The
comparator is uniform in the translation subgroup, not uniform in S_(2^r) or
the full NCT group. Any statistic of the canonical circuit, including its
length, is already a statistic of the ordinary public LPN vector y.

## 2. A circuit fault-syndrome version

Put q=r-k. Take H uniformly from the full-row-rank q-by-r binary matrices.
Sample e <- Ber(eta)^r and publish H and z=He, represented by the complete
canonical circuit T_z on q wires. Compare with H and T_u for uniform u in
F_2^q.

**Proposition 2 (proved).** This decision problem is efficiently and exactly
equivalent to decisional LPN in which A is uniform among full-column-rank
r-by-k matrices. Replacing that A by an unrestricted uniform matrix changes
the distributions by at most 2^(k-r).

Proof, first direction: given (A,y), choose H uniformly among ordered bases of
the annihilator of im(A). Then ker(H)=im(A), H is marginally uniform
full-row-rank, and Hy=He in the real case. For uniform y, Hy is uniform since
H is surjective. A basis and a uniform invertible basis change are computable
by Gaussian elimination and rejection sampling.

Proof, reverse direction: given (H,z), choose A as a uniform ordered basis for
ker(H); find any linear right inverse R_H; choose independent uniform
t in F_2^k, and output

    (A, y=R_H z + A t).

This is uniform in the coset {y:Hy=z}. Conditional on He=z, the LPN value
As+e is also uniform in that coset, regardless of the conditional distribution
of e, because As is uniform in ker(H). For uniform z, the constructed y is
uniform in F_2^r. The conditional distribution of H given A is independent of
s and e. Finally, a union bound over nonzero x gives
Pr[rank(A)<k] <= (2^k-1)2^(-r) < 2^(k-r).

**Proposition 3 (proved: realization as local faults).** If every column h_j
of H is nonzero, a public CNOT identity skeleton with r designated single-wire
NOT fault slots has effective faulty transformation T_(He).

Construction: for each j, choose a public invertible linear circuit P_j with
P_j e_1=h_j. Such a circuit takes O(q) CNOT gates: first swap coordinate 1 to
any nonzero coordinate of h_j, then add that pivot coordinate into the other
required coordinates. Publish the nominal identity loops P_j I P_j^(-1),
with a designated fault slot at I. A fault at slot j replaces I by X_1, so

    P_j X_1^(e_j) P_j^(-1) = T_(e_j h_j).

The product of all faulty loops is exactly T_(He). Its nominal noiseless
value is identity, and its total public skeleton size is O(qr). Here the
Bernoulli noise acts only at the designated slots; this is not a claim about
independent noise on every physical CNOT instruction.

For a uniformly random full-row-rank H, each column is zero with probability
(2^(r-q)-1)/(2^r-1), so the probability of any zero column is at most
r (2^(r-q)-1)/(2^r-1). This is negligible when q=Omega(r). One can condition
on having no zero columns at that statistical cost. Alternatively zero
columns can be assigned dummy slots whose errors are ignored, but they then
are not effective single-NOT faults on the q visible wires.

**Interface restriction (essential).** The adversary gets the full public
skeleton and the full canonical endpoint T_z. The adversary does not get the
fault-location record or the literal concatenated faulty gate list: that list
would identify which slots contain X_1 and reveal e. In an ordinary physical
fault-diagnosis interpretation, these locations are unobserved faults, not
secret gates in a published circuit. For the user's full-description setting,
the published challenged circuit is explicitly T_z. This distinction must
remain in the definition.

The search problem asks for an error vector in the syndrome fiber with
appropriate noise weight. Gaussian elimination finds arbitrary preimages
e' of z, but generally not low-weight ones. If the task merely asks for any
preimage without a weight/noise restriction, it is easy and is not an LPN
assumption.

A concrete asymptotic baseline is r=4k, q=3k and eta=1/16. This is a declared
standard-LPN parameter family, not a claim of a concrete security level.
Choose a fixed delta>0 with h_2(eta+delta)<3/4. The actual error has weight at
most (eta+delta)r with probability 1-exp(-Omega(r)). For fixed e, a union bound
over other vectors e' of weight at most that threshold, together with

    Pr_H[H(e-e')=0] = (2^k-1)/(2^r-1),  e' != e,

shows that its syndrome has a unique such preimage except with probability
exp(-Omega(r)). Thus recovering any low-weight preimage also recovers the
planted error with overwhelming probability in this particular regime.
This is an information-theoretic uniqueness statement, not an algorithm.

## 3. A public nonlinear encoder: the stronger new candidate

The coordinator suggested the following fully specified extension. Let n be
the wire count and security parameter, k=floor(n/4), and eta=1/16. Sample a
public NCT circuit U of length n^3: at each step choose NOT, CNOT or Toffoli
with probability 1/3 and choose a valid placement uniformly within that type.
For Toffoli the two controls form an unordered distinct pair and the target
is distinct. Assume n>=3. Publish the full gate list U and the canonical
translation circuit T_y, where

    real:    s <- F_2^k, e <- Ber(eta)^n, y=U(s,0^(n-k))+e;
    random:  y <- F_2^n independently of U.

**Candidate assumption (conjectured).** No PPT adversary distinguishes these
two joint distributions with nonnegligible advantage in n.

This is decoding/noisy-membership hardness for the public nonlinear code
C_U={U(s,0):s in F_2^k}. It needs no hidden compilation procedure and no
unproved claim that word descriptions become uniformly random. Public U can
be evaluated and inverted efficiently, as is already true for a public
linear encoder. The question is whether one can remove sparse output noise
before applying that inverse.

**Linear baseline (proved).** Replace the NCT distribution by U uniformly
random in GL(n,2), published with a fixed polynomial-time CNOT decomposition.
The first k columns of U form uniform full-column-rank A, and the sampled
word is As+e. Conditional on A, all remaining columns of a uniform U can be
sampled efficiently as a uniformly random ordered completion of A. They
carry no additional information about s or e. This establishes equivalence
with full-rank LPN, with rank-conditioning error at most 2^(k-n) relative to
unrestricted LPN.

**Distributional limitation.** This does not reduce standard LPN to the
proposed random-NCT distribution. A hard affine subfamily inside a larger
class says nothing about average-case hardness under that larger class's
sampling law. Length n^3 is a concrete parameter choice, not a proven
security or mixing threshold.

**Statistical separation (proved for every reversible U).** Let
t=floor((eta+delta)n). The real output lies, except with exp(-Omega(n))
probability, in the union of Hamming balls of radius t about C_U. That union
has cardinality at most

    2^k sum_{j=0}^t binom(n,j) <= 2^(k+n h_2(eta+delta)).

Whenever k/n+h_2(eta+delta)<1 with a constant margin, uniform y belongs to
that union with probability exp(-Omega(n)). Hence real and uniform outputs
are statistically far for every U. For example delta=1/64 gives
eta+delta=5/64 and satisfies the inequality. The conjecture is computational,
not an information-theoretic hiding claim. This ball-union bound does not
establish unique decoding for arbitrary U.

The immediate attack obligations are public inverse-circuit decoding,
linear/low-degree constraints on C_U, identifiable weakly mixed coordinates,
and combinatorial or algebraic decoding of the circuit constraints. U=id is
an explicit easy boundary case: the last n-k output coordinates are biased
Bernoulli bits. With constant n^3 length no such coordinate assertion is
being made. Brute-force enumeration of error vectors of weight at most t,
testing whether U^(-1)(y+e') has a zero suffix, solves the problem with
exponential cost; constant fault count would instead give polynomial cost.

This candidate is more reviewable than a product-of-public-blocks assumption
with an unspecified obfuscator. It should be described as a new nonlinear
decoding conjecture, not as a consequence of the present transposition
mixing results or as an already established cryptographic assumption.

## 4. Identity circuits, noise, and local moves

The noiseless fault skeleton in Section 2 is an identity circuit. Its noisy
endpoint generally is not identity. In the encoder formulation the public
challenge generally is not identity either. Appending its inverse trivially
creates an identity word, but the result is visibly paired and gives no
pseudorandom identity-word theorem. Conditioning the endpoint to identity
instead changes the error law to a kernel-conditioned distribution; it is no
longer iid Bernoulli noise. This is the exact limitation when importing the
baseline into the project's original identity-word goal.

Same-product rewrites need not preserve an independent fault law. A minimal
example uses two wires a,b, D=CNOT_(a->b), and X_b a NOT on b. Both DD and
X_b X_b compute identity. Insert the same NOT fault X_a at their middle:

    D X_a D = X_a X_b,
    X_b X_a X_b = X_a.

Thus equal noiseless products do not imply equal noisy distributions at fixed
physical slots. If faults are transported together with the rewrites so the
effective endpoint remains fixed, their new locations/types and dependencies
must be recorded. They cannot silently be declared fresh independent noise.

Even conjugating a simultaneous two-wire Bernoulli error by a CNOT sends
(e_a,e_b) to (e_a,e_a+e_b). The second marginal changes from eta to
2 eta(1-eta), and the coordinates become correlated for 0<eta<1/2. Uniform
noise at eta=1/2 is invariant but makes the LPN received word exactly uniform;
coordinate permutations preserve the ordinary iid Bernoulli law, general
linear changes do not.

Toffoli breaks the closure needed for a linear syndrome description. For
F=Toffoli_(a,b->c),

    F X_a F = X_a CNOT_(b->c),

which is not a constant translation. Consequently a single NOT fault can
propagate to input-dependent behavior, and longer nonlinear circuits need
not admit a representation He with a fixed binary matrix H. The encoder
candidate avoids this issue by defining noise at the output, rather than
claiming iid gate faults remain ordinary LPN noise. If internal Toffoli
faults are the intended model, it needs a separate exact distribution and
new reduction.

## 5. Boundary and attack audit

* eta=0: public linear membership solves the decision problem. For any public
  reversible encoder U, test the zero suffix of U^(-1)(y).
* eta=1/2: output is exactly uniform; decision hardness is statistically
  trivial and does not encode meaningful recovery security.
* O(1) noise weight: enumerate error supports and test code membership in
  polynomial time, for both affine and public reversible encoders.
* k=0: the encoder supplies a known center U(0); Hamming-distance testing
  distinguishes constant-rate noise from uniform in polynomial time.
* r<=k with full-row-rank A: As is already uniform, giving trivial decision
  equality rather than a meaningful hard noisy-code instance.
* Publishing the selected column-product transcript, explicit noise circuit,
  or physical fault-location list: syntax exposes the hidden decomposition.
* For translations sign, cycle type and fixed-point tests separate only zero
  from nonzero translations; they do not produce an extra invariant beyond
  the received vector already present in LPN.
* Exhaustive search, meet-in-the-middle and specialized decoding attacks remain
  relevant to concrete parameters. No concrete-bit security estimate is
  asserted here.
* Ordinary AND/OR overwrite gates are not reversible. Their use in a
  reversible-circuit model requires an explicit reversible embedding and
  workspace convention. The statements above use only NOT/CNOT/Toffoli.

## 6. Literature and dependencies

The circuit reductions in this report are self-contained. Standard-LPN
hardness is their only cryptographic assumption. A directly checked primary
source for the LPN-to-CNOT encoding viewpoint is Poremba, Quek and Shor,
*The Learning Stabilizers with Noise Problem*, ITCS 2026, Section 2.1,
Equations (1) and (2):

https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.108/LIPIcs.ITCS.2026.108.html

It describes a full-column-rank binary generator as a reversible CNOT encoder
and Bernoulli errors as X errors. The work's quantum extensions are not
invoked as security evidence for the new NCT distribution. Classical parity
learning algorithms are already an important limitation; the primary BKW
paper is *Noise-Tolerant Learning, the Parity Problem, and the Statistical
Query Model*:

https://arxiv.org/abs/cs/0010022

No experimental or asymptotic hardness inference is made from the absence
of a proposed attack. The first unproved statement in the nonlinear route
is precisely the displayed indistinguishability conjecture for the specified
public random-NCT encoder distribution.

## Delivery record

Analytical worker; no experiments, package installation, shared-file edits,
commits or pushes. The only files created by this worker are checkpoint.md
and this report.md in its assigned role directory. The coordinator must
independently audit the reductions before integrating any claim.
