# Watermark building-block audit

Verdict: **keep**, conditional composition with a useful direct consequence;
reject the unsupported blanket implication to planted-program watermarking.
Convention and kernel are exactly those of the root plan. Polynomial means in
security parameter, wire count and compact circuit size. No empirical claims.

## 1. Direct consequence already available

**Conditional:** our bounded-history assumption gives an ordinary OWF, hence
watermarkable signing capabilities. Goyal, Kim, Manohar, Waters and Wu,
*Watermarking Public-Key Cryptographic Primitives* (CRYPTO 2019),
[Corollary 3.12](https://www.cs.utexas.edu/~dwu4/papers/WatermarkPK.pdf), gives
fully collusion-resistant watermarkable signatures from OWFs. Marking and
extraction are public. Usefulness means producing valid signatures on an
inverse-polynomial fraction of messages; an attacker receives complete marked
signing programs and may output arbitrary code. Extraction identifies one of
the marks whose programs it received. The construction uses prefix-constrained
signatures: a marked key signs only pairs `(mark,message)`, and verification
authenticates both components. Removing the mark while still signing requires
forgery. This preserves signing capability, not exact outputs, so it avoids
the exact-function watermarking obstruction. The underlying signature also
remains secure against a malicious watermark authority.

This gives an actual application of **our** assumption, with no second mixing
assumption. Applying a public efficient exact rewriting compiler afterwards
also preserves security: a reduction receiving the original marked program can
itself run that compiler. No secrecy improvement is claimed from this
postprocessing, and the primitive does not require the mark to be hidden.

Adversary-model qualification: the frozen history assumption quantifies over
uniform PPT algorithms. State the implication in that same classical uniform
PPT model, using uniform key-generation, signing and security reductions.
The source paper formulates its games with PPT adversaries; the chain of
implications does not automatically strengthen our hypothesis to security
against nonuniform polynomial-size circuits. Any claim in that stronger model
requires the explicitly strengthened history assumption H_nu and matching
primitive theorems/reductions. No quantum-security claim is made. The same
qualification applies to every conditional implication below.

## 2. What the classical PRF watermarking theorem really needs

Cohen, Holmgren, Nishimaki, Vaikuntanathan and Wichs,
[*Watermarking Cryptographic Capabilities*](https://justinholmgren.com/papers/watermarking.pdf),
Theorems 5.4 and 6.1, assume **injective OWFs** and iO for all circuits.
The former theorem builds puncturable encryption; the latter gives
message-embedding watermarking for puncturable PRFs, with lunch-time marking
queries and agreement threshold `1/2+1/poly`. Ordinary OWFs supply puncturable
PRFs (the paper's footnote 2), but the project's sampler OWF is not injective.
Thus the precise cited route has an extra injective-OWF dependency. Its
puncturable encryption is not merely an unstated use of arbitrary CCA
encryption. Correctness permits negligible functional errors; perfect
function preservation is subject to the paper's iO impossibility. See
Theorem 6.1 and Definition 4.3 for the exact query model, rather than upgrading
the informal introduction to unrestricted post-challenge queries.

**Unresolved:** whether an alternative theorem removes that extra injectivity
dependency. This audit does not claim impossibility or optimality of the
dependency; it only refuses to silently omit it from the theorem checked.

## 3. A narrow useful-range mixing assumption

Fix a declared circuit family H containing the actual planted evaluator and
every intermediate circuit used by its security proof. Fix a polynomial
compiler E, padding rule, and local mixing time B. For each polynomial-time
joint sampler producing `(C0,C1,z)` in H, require:

1. `C0(x)=C1(x)` for every x and both padded compiled circuits have equal
   dimensions/length and compute the **same permutation on every wire state**.
2. The ensembles `(z,K^B(E(C0)))` and `(z,K^B(E(C1)))` are computationally
   indistinguishable, even when z contains correlated public keys, previously
   published marked programs and the auxiliary information of the reduction.
3. E and K preserve the declared evaluator semantics; B, padding overhead and
   each transition are polynomial in compact size and the security parameter.

These are a restricted iO-type compiler hypothesis, motivated by forgetting
the starting representation. A proved common stationary law with negligible
TV error uniformly on these starts would imply item 2 by triangle inequality,
but no such compact result is presently proved. Identity-fiber mixing alone
does not cover H. Nor does ordinary clean-ancilla reversible compilation prove
item 1: equal Boolean functions can induce different permutations on nonzero
workspace inputs. That compiler lemma is a separate first obligation.

**Conditional hybrid composition:** if a watermark construction's proof uses
only q polynomially many iO switches inside H, substitute this compiler at each
switch. Hybrid losses add. The resulting unremovability bound is the original
proof's primitive losses plus q compiler distinguishing losses. This is a
valid restricted route, provided every switch really has all-state equality.
It is not a theorem that arbitrary NCT mixing already instantiates standard iO.

## 4. Explicit planted-program game and failures

Take a secret PRF key k obtained from our OWF, a mark mu and a marking key e.
Construct a deterministic evaluator V[k,e,mu] differing from F_k only on a
negligible set. Publish the entire mixed implementation W, and the public
parameters. An arbitrary PPT adversary outputs code A_W. For a chosen
inverse-polynomial utility threshold alpha, the security event to exclude is

```
Pr_x[A_W(x)=F_k(x)] >= alpha
and Extract_e(A_W) != mu.
```

The game must additionally specify whether the extractor is public, whether
marking/extraction queries occur before or after challenge, and how collusion
is handled. A minimal new target is secret extraction, one challenge, no
oracles. It still needs meaningfulness (unmarked independent code does not
extract as marked) and negligible error probability. Declaring this game hard
is an explicit **new assumption**, not a consequence of history search.

The intuitive role split is useful: history hardness supplies the unknown PRF
host; local mixing hides which equivalent source implementation produced the
marked evaluator. A puncturing argument must bridge from same-function hiding
to the attack game. Mixing does not by itself hide every semantic secret.

**Proved simple attacks and boundaries:**

- Identity-only host: an attacker outputs a fixed doubled-gate identity word
  of matching even length; no history recovery is needed.
- Syntax-only mark within a fixed host function: suppose two equally likely
  marks yield output laws of TV distance delta for each fixed extraction key.
  Any extractor has success at most `(1+delta)/2`. Common-fiber mixing erases
  such marks. Functional planting uses different functions and avoids this
  specific argument; it does not thereby gain unremovability.
- Single secret trigger: even perfect trigger hiding is insufficient against
  approximate attackers. Independently choose a uniformly shifted codimension-k
  subcube of inputs (density delta=2^-k) and erase outputs there. The code
  retains at least `1-delta` of the original behavior but erases a fixed secret
  trigger with probability delta. A one-point extractor then fails with
  nonnegligible probability for inverse-polynomial delta. Use multiple hidden
  challenge points plus a tested threshold, not one trigger, in a serious game.
- Exact local rewrites preserve any semantic mark automatically. This is a
  correctness statement and gives no resistance to general approximate code
  reimplementation. If restricting attackers to legal moves, say so explicitly.
- Do not give the adversary an unmarked implementation or the host PRF key:
  direct reimplementation then defeats the intended game.

## Claim ledger

| Claim | Status | Dependencies | Action |
|---|---|---|---|
| History assumption yields watermarkable signing capabilities | conditional | Existing history-to-OWF reduction; Goyal et al. Cor. 3.12 | Promote as strongest direct consequence |
| Efficient public exact postprocessing preserves that security | proved | Any secure marked-program game with identical functionality | Simple reduction |
| Same-function compiler replaces covered iO hybrids | conditional | All-state compilation; auxiliary-input indistinguishability for every used hybrid | Keep as narrow target |
| Our OWF plus current compact mixing already yields PRF watermarking | unresolved | Injectivity/alternative theorem; compiler; compact mixing | Do not claim |
| Single trigger suffices for approximate unremovability | refuted | Inverse-polynomial damage allowed | Retain random-erasure attack |
| Common-fiber mixing preserves a syntax-only mark | refuted | Fixed-key common law | Use semantic planting |

No benchmark was run. Boundary arguments above are analytic and do not depend
on a finite security sample. Edited files: this report, checkpoint.md, plan.md.
