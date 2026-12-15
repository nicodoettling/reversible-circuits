# Fixed-length connectivity from Cayley diameter

Worker verdict: **keep / proved**. This report proves a sufficient growing
window size, and a sharp general lower example. It does not prove a constant
window theorem for alternating groups or a heat-bath mixing bound.

## Model and precise kernel

Let G be a finite group and S a finite symmetric set of group elements,
containing the identity e and generating G. Alphabet elements are distinct;
the same proofs extend to explicitly declared labeled duplicate symbols.
Let d=|S|. Products are written left to right algebraically; for permutations,
the rightmost factor acts first. Let

    Omega_m(p) = { (s_1,...,s_m) in S^m : s_1 ... s_m = p }.

The target is uniform on this entire fiber. A heat-bath update chooses a
nonwrapping contiguous window and replaces it by a uniformly chosen word of
the same length and the same ordered product. For an explicit kernel with
maximum window b>=2, set R_m={2,...,min(b,m)}. When R_m is nonempty, use
half laziness, choose the length uniformly from R_m, choose the starting
position uniformly, and perform the exact conditional update. When R_m is
empty, use the identity kernel. The uniform fiber law is reversible. Every
edge used below has positive transition probability under this kernel.

D is the Cayley diameter for S: every element has a representative of length
at most D. Identity slots allow padding to any larger prescribed length.

## Theorem 1: diameter plus one windows suffice

**Proved.** If D>=1 and b>=D+1, the graph of every nonempty Omega_m(p) is
connected, for every m>=0. Every vertex can be taken to one canonical padded
shortest representative in at most max(1,m-D) moves for m>=1. Therefore the
graph diameter is at most twice that number. All intermediate words have
exactly m slots.

**Proof.** Fix a shortest representative c(p), of length q(p). Nonemptiness
implies q(p)<=m. The canonical endpoint is

    e^(m-q(p)) c(p).

If 2<=m<=D+1, replace the whole word in one allowed update. The cases m=0,1
are singleton fibers (or empty), so need no update.

For m>D+1, suppose an initial prefix of ell slots has already been made
identity. Consider the first D+1 slots of the remaining suffix. Their product
h has a representative c(h) of length q(h)<=D. Replace that block by

    e^(D+1-q(h)) c(h).

This preserves its product and length, and creates at least one initial
identity slot. Increase ell by one. Repeat while the remaining suffix has
more than D+1 slots. Once exactly D+1 slots remain, their product is p;
replace them by e^(D+1-q(p)) c(p). This is the canonical word. There were
m-(D+1) preliminary sweeps and one final update, hence m-D moves. Every
update is contiguous and has length D+1. QED.

This argument constructs idle space from a nongeodesic block; it does not
assume an initial reserve of idle gates. It also shows that for m>=D+1,
only windows of the single length D+1 are needed. Smaller m requires allowing
the whole word as a window, as in the declared kernel.

### Boundary audit

- m=0: Omega_0(e) is the singleton empty word; other fibers are empty.
- m=1: each nonempty fiber consists of the one corresponding alphabet symbol.
- m=2: D>=1 implies b>=2, so the entire two-slot fiber is one heat-bath block.
- Odd m: there is no parity obstruction because e is an available symbol.
  In particular every identity fiber is nonempty.
- D=0: G is trivial and S={e}; all fibers are singleton or empty. No window
  is needed.
- D=1: S=G and two-slot moves (a,b)->(e,ab) give the theorem directly.
- A circuit length m smaller than D is allowed: whole-word replacement
  proves connectivity, but is then a global update at that particular m.

No assertion is made for an alphabet without an idle symbol. The padding
step is an explicit hypothesis, not a consequence of symmetry alone.

## Theorem 2: the general D+1 threshold is sharp

**Proved.** For every D>=1, let G=C_(2D+1), additively, with
S={-1,0,+1}. Its Cayley diameter is D. At m=2D+1 the identity word
(+1)^m is isolated under every heat bath of maximum window b<=D, whereas
0^m is a different identity word. The same holds for any positive multiple
of 2D+1.

**Proof.** A k-slot window in this word has product k modulo 2D+1. If a
replacement of length k<=D has integer sum t, then -k<=t<=k and
t=k modulo 2D+1. Since 0<=k-t<=2k<=2D<2D+1, t=k. The only possible
replacement is again (+1)^k. QED.

This is a general-group sharpness result; it is not a lower bound for any
particular alternating-group generating set.

## Lemma 3: a diameter bound gives an elementary spectral gap

**Proved.** For uniform right multiplication Q by a symbol of S, with
nontrivial G and diameter D>=1,

    gap(Q) >= 1/(d D^2).

For the half-lazy walk P=(I+Q)/2,

    gap(P) >= 1/(2 d D^2).

These are group endpoint walks, not the identity-word heat-bath chain.

**Proof.** Let M=|G|. For each g choose a representative
g=s_(g,1)...s_(g,l_g) with l_g<=D. Write A_s=sum_x (f(xs)-f(x))^2.
Using the exact all-pairs expression for uniform variance and applying
Cauchy--Schwarz along the representative path from x to xg gives

    Var(f)
    = (1/(2M^2)) sum_(x,g) (f(xg)-f(x))^2
    <= (D/(2M^2)) sum_s c_s A_s,

where c_s is the total number of appearances of s in all M chosen words.
Translation of x through each prefix makes every step sum exactly A_s.
Since c_s<=M D for every s,

    Var(f) <= (D^2/(2M)) sum_s A_s = d D^2 E_Q(f,f).

This proves the first claim. Half laziness halves the Dirichlet form and
proves the second. QED.

Because e belongs to S, Q=(1/d)I+(1-1/d)R for a symmetric stochastic R,
so lambda_min(Q)>=-1+2/d. Consequently the absolute spectral gap of Q is
also at least 1/(d D^2). This observation is useful when literal words are
uniform on S^m: inserting half laziness into the endpoint walk would change
that literal word distribution, while the actual identity symbol does not.

## Lemma 4: a bounded auxiliary quotient has bounded diameter cost

**Proved.** Let H be a subgroup of G x K generated by a symmetric paired
alphabet T. Suppose projection H->G is onto and its projected alphabet has
Cayley diameter at most D. Let

    L = H intersect ({e} x K).

Then the Cayley diameter of H for T satisfies

    D_H <= D + (|L|-1)(2D+1)
         <= D + (|K|-1)(2D+1).

**Proof.** For each g in G choose a word r_g in T of length at most D
projecting to g, with r_e empty. For g in G and t in T, the element

    r_g t r_(g projection(t))^(-1)

lies in L and has T-word length at most 2D+1. The usual prefix telescoping
identity proves directly that these elements generate L: rewrite a T-word
whose projection is e, inserting the appropriate r_g^(-1)r_g between
successive letters. Since T is symmetric, inverses of these displayed
generators are also among the displayed generators. Any element of L has
a word of at most |L|-1 such generators, by taking a shortest simple path
in its connected Cayley graph. Finally, if h projects to g then
h r_g^(-1) is in L, so h is a kernel word followed by r_g. QED.

Full product H=G x K is NOT implied just by surjectivity onto G. It must be
proved separately before concluding that every K-label occurs or is balanced.

## Conditional corollary: uniform labels on long bridges

**Proved under the stated full-product hypothesis.** Suppose in Lemma 4
that H=G x K, the paired alphabet T has d symbols, and (e,e) is one of
them. Put M=|G||K| and

    B = D + (|K|-1)(2D+1).

For 0<epsilon<1, if

    m >= d B^2 [log(M-1) + log(1/epsilon)],

then every joint endpoint probability of a uniform length-m T-word from
identity lies between (1-epsilon)/M and (1+epsilon)/M. Therefore, conditional
on the G endpoint being e, each K-label k has probability between

    (1-epsilon)/[(1+epsilon)|K|]
    and
    (1+epsilon)/[(1-epsilon)|K|].

**Proof.** Lemmas 3 and 4 give an absolute spectral radius at most
1-1/(d B^2) on the mean-zero subspace. The usual spectral decomposition
(or the operator norm bound on centered point masses) gives

    |M Q^m(x,y)-1| <= (M-1) exp[-m/(d B^2)].

This is at most epsilon at the stated m. Divide the joint probability of
(e,k) by the sum of the |K| such probabilities. QED.

For fixed d and fixed K, if D=O(log|G|), the displayed threshold is
O((log|G|)^3 + (log|G|)^2 log(1/epsilon)). For G=A_N, log|G|=Theta(N log N),
so fixed-error balancing occurs at a polynomial-in-N length. If the K-label
is preserved by a specified heat-bath graph, its components then each have
mass at most (1+epsilon)/[(1-epsilon)|K|]. Preservation is a separate
short-relation hypothesis and is not proved in this report.

## Consequences and limits for the proposed gate-set change

1. For any proposed reversible gate library with an idle gate, a proved
   Cayley diameter D immediately gives all-fiber fixed-length connectivity
   with D+1 windows. This applies to every circuit, not just almost all.
2. A constant-degree expander Cayley family has D=O(log|G|). Applied to
   A_N this means a sufficient window O(N log N), not O(log N) or O(log n).
   This implication is conditional here on the external expansion theorem;
   the present worker did not audit a particular Kassabov construction.
3. This sweep routes all vertices through one canonical representative. It
   is only a connectivity proof. No polynomial congestion, spectral gap,
   or mixing theorem for the bridge heat bath follows.
4. A short representative is an existential input for the sweep. The proof
   supplies neither an efficient compiler for a specified succinct library
   nor an efficient uniform conditional sampler for a large block.
5. Adding macro gates representing all S-words of length at most R gives
   diameter at most ceil(D/R), hence sufficient window ceil(D/R)+1 in macro
   slots. Each macro gate costs at most R original gates, and uniform macro
   words are a different target from uniform original words. This is not a
   free transfer to constant elementary-size updates.

## Dependencies, verification, and first unresolved steps

All numbered claims were proved directly above from finite-group algebra,
Cauchy--Schwarz, elementary Cayley graph paths, and finite-dimensional
spectral decomposition. No external group-specific theorem is used. The
boundary checks are analytic, not numerical experiments. No computations,
package installations, or sampler changes were performed by this worker.

The first unresolved step for a constant-window positive result is a
group-specific bounded-window reduction stronger than Cayley diameter. The
first unresolved step for a negative almost-all result via Lemma 4 is to
construct a nontrivial paired alphabet with both full-product image and all
allowed short same-product relations trivial in K. Those obligations belong
to the coordinator's gate-set audit; neither is silently assumed here.

Files created by this worker: checkpoint.md and report.md, both in this role
directory. No shared project files were edited.
