# F2 author proof v2: succinct nonlocal pair refresh

Status: functionality and uniform reversibility proved here; convergence and
F-contract security unresolved. This is the one substantive follow-up to
rejected F1. It uses the same fixed GL_d(F2) library, ordered-label counting
law, product convention, admitted d,m and F security game as proof-v1.md.
Its new ingredient is an implementable exact conditional primitive plus a
nonlocal conjugated conditional kernel. No ideal bridge sampler is assumed.

## Frozen Sample

Run F1 as in candidate_v1.py to obtain W0. Set T=d²m². Independently repeat the
following step T times (for m=0 the count is zero):

- With probability1/2, hold.
- Otherwise choose an unordered position pair i<j uniformly from choose(m,2).
  Apply the deterministic right Hurwitz moves at positions j-1,j-2,...,i+1,
  moving the gate at j to i+1. At positions i,i+1 replace the pair by a uniform
  pair with the same product, using the primitive below. Apply the inverse
  Hurwitz moves at positions i+1,i+2,...,j-1.

Output WT. The implementation candidate_v2.py uses exactly this schedule;
its optional steps argument is a diagnostic override, not the frozen Sample.
Every fresh call uses independent fair randomness. q(d) calls have the product
law of q independent outputs. The public data are d,m and the fixed evaluator;
no secret, trapdoor, oracle, advice or ideal samples are given to Sample.
The baseline adversary is uniform classical PPT. The proved statistical
implications below would also apply to nonuniform or unbounded distinguishers,
but no quantum cryptographic assumption is imported.

## Lemma P2: exact two-factor fibers

Let h be the product of two transvections a=I+uc and b=I+ve. Then
 h-I=u(c+c(v)e)+ve.
The rank of h-I is at most2. Define F2(h)={(a,b) in S²:ab=h}.

(0) If h=I, then b=a because every transvection is involutive. Thus the fiber
has s elements and drawing a uniform symbol and returning(a,a) is exact.

(1) If rank(h-I)=1, write h=I+w f, with w,f nonzero and f(w)=0. There are two
disjoint wings:

 A={(I+w c,I+w(c+f)): c in w-perp minus{0,f}},
 B={(I+u f,I+(u+w)f): u in ker(f) minus{0,w}}.

Each wing has2^(d-1)-2 elements, so the total is2^d-4. To prove completeness,
write h-I as the product of the d-by-2 matrix [u v] and the 2-by-d matrix
with rows c+c(v)e,e. The latter has the same row rank as [c;e]. If both
factors had rank2, their product would have rank2, because the first is
injective and the second surjective. Therefore u=v or c=e over F2. In the
first case involutivity forces c(u)=e(u)=0, and the product is I+u(c+e),
giving A with u=w. In the second case c(u)=c(v)=0 and h=I+(u+v)c, giving B
with c=f. The two cases cannot overlap: sharing both u and c would mean a=b
and h=I. Conversely every listed pair consists of transvections and has
product h, by multiplying the rank-one updates. At d=2 the count is zero,
consistent with the periodic transposition model. At d>=3 sample a fair wing
and a uniform nonzero vector in its indicated hyperplane, rejecting the one
excluded nonzero vector. The rejection succeeds with probability at least2/3.

(2) If rank(h-I)=2, the preceding factorization implies both [u v] and [c;e]
have rank2. Hence
 span(u,v)=im(h-I), span(c,e)=row(h-I).
Each is a two-dimensional space over F2 with only three nonzero elements.
Enumerate the at most9 pairs (u,c) from these two nonzero spaces. Retain those
with c(u)=0 and with b=(I+uc)h a nontrivial transvection. Every retained pair
has product h because a²=I, and every true factorization was enumerated by
the span argument. There is no duplication because the first symbol is unique.
Choose uniformly from the retained list. Since the input h came from an
existing pair, the list is nonempty. Matrix rank and the two bases are found
by Gaussian elimination in polynomial bit time. This enumerates <=9 candidates,
not an exponentially large library or an unavailable ideal fiber.

For any invertible h with rank(h-I)=1, the label w,f is unique over F2 and
invertibility gives f(w)=0 via det(I+w f)=1+f(w); this also follows directly
by applying h to w. The implementation extracts the common nonzero row f
and the bit mask w of nonzero rows. It rejects non-transvection rank-one inputs.
A rank>2 endpoint has empty two-factor fiber and cannot arise from the input.

## Lemma H2: exact nonlocal kernel and reversibility

For involutive a,b, right Hurwitz H(a,b)=(b,bab) and its inverse
H^(-1)(a,b)=(aba,a) are mutually inverse, preserve the product, and stay in S
because conjugation preserves transvection labels. In labels, conjugating
(u,c) by (v,e) yields
 (u+e(u)v,c+c(v)e).
Thus deterministic transport T_ij is a bijection on every full word-product
fiber, computable in O(m) such elementary label operations. Its inverse is
exactly the increasing-position sequence specified above.

Let H_i be exact adjacent same-product pair refresh at i,i+1. Conditional on
all other symbols under U_d,m, the pair product is fixed and all pairs with
that product are equally likely. Thus H_i is a self-adjoint idempotent Markov
operator under U: if words x,y agree outside that pair and have its same
product, H_i(x,y)=1/|F2(h)|=H_i(y,x), and otherwise both probabilities vanish.
Transport is a permutation of the uniform fiber. Therefore
 K_ij=T_ij^(-1) H_i T_ij
is likewise reversible and preserves uniformity. Here the expression denotes
transporting the state, refreshing, then inverse transporting; no operator-
composition convention changes the explicit state procedure. The full kernel
 K=(1/2)I+[1/(2 choose(m,2))] sum_(i<j) K_ij
is lazy, reversible and uniform stationary. For m=0 take K=I. At m=2 it is
half hold and half exact global doubled-symbol refresh. It preserves identity
and literal length on every execution. No boundary wrap is used: positions
are1,...,m, and all pairs are chosen uniformly. No assumption of cyclic
transport or hidden seam rule is made.

This proves neither irreducibility nor uniqueness of stationarity. Uniform
counting remains stationary even if there are several communicating classes.
The chain may also have a small gap despite finite-state connectivity. Pure
Hurwitz alone is not being claimed to sample globally; the conditional refresh
is a distinct operation and can change subgroup/invariant data.

## Bit cost and strict implementation

One rank-zero or rank-one refresh takes expected polynomial bit time; rank-two
enumeration uses at most9 candidates and Gaussian elimination, conservatively
O(d^4) bit operations. Transport uses O(md) elementary bit operations under a
bit-cost model, so O(md^2+d^4) is a conservative per-step bound. Initial F1 cost
is O(md^3+d^5). Overall expected bit cost is
 O(md^3+d^5+d²m²(md²+d^4)),
polynomial in d,m. Output costs Omega(md) bits. Therefore this is sublinear in
N=2^d for m=poly(d), but not for arbitrary output lengths. Storage is polynomial
and no group-sized state table is part of Sample.

The exact uncapped kernel uses expected-time rejection. For strict=True, each
rejection loop has cap d². F1 has its already specified valid fallback. At any
later exhaustion the algorithm returns the current valid word. There are at
mostT(d²+6)+2m+3 integer rejection invocations, each with per-attempt failure
probability <=1/2, and at mostT rank-one exclusion loops, each with per-attempt
rejection probability <=1/3. Together with the GL initialization, an explicit
union bound couples exact and strict output distributions with error at most
 delta2=[T(d²+6)+2m+3]2^(-d²)+(3/4)^(d²)+T(1/3)^(d²).
For polynomial m, this is negligible in d. The bound does not multiply marginal
sequential events: each fresh rejection invocation has the indicated conditional
bound for every possible preceding transcript; the final step is a union bound.
The mathematical stationarity statement is about uncapped exact K. Strict
Sample need not be exactly stationary, but is within delta2 of exact Sample.

## First unproved step, isolated rather than concealed

UNRESOLVED sufficient lemma GAP-F2: For every d>=2 and each admitted even
m>=2d+6, the displayed K is irreducible on Omega_d,m and its spectral gap
is at least1/(dm).

This is a concrete stronger mathematical sufficiency condition, not a claimed
hardness assumption and not a reformulation declared secure by fiat. It is
currently unproved and unrefuted. It may fail and is not asserted as a conjecture
with evidentiary support. A different proof of warm-start forgetting could be
weaker and sufficient. We do not have either proof, or a reduction from a named
LPN/sympLPN problem.

Conditional implication, proved: if GAP-F2 holds, then the frozen T=d²m² has
 TV(Law(WT),U_d,m) <=(1/2) exp(-(1-ln2)dm).
Indeed a finite reversible lazy irreducible chain with gap gamma contracts
mean-zero L2 by(1-gamma)^T. A point mass has density L2 norm at most
sqrt(|Omega|), and convexity gives the same uniform upper bound for any initial
law. By Cauchy-Schwarz, TV<=(1/2)sqrt(|Omega|)exp(-gamma T). Since
|Omega|<=s^m and s<2^(2d), the logarithm is at most md ln2-gamma T.
If gamma>=1/(dm), gamma T>=dm, giving the claim. For q independent exact
outputs TV from U^q is at most q times this error by telescoping product laws
(or independent coupling). Strict outputs add at most q delta2. Thus the
stated gap would imply repeated-sample F security unconditionally, for every
polynomial q,m, and also against unbounded tests. No ideal sample is invoked
inside the real algorithm or an efficient reduction: this is a measure-level
bound and the exact ideal exists solely in the definition.

For m=0,2, F1's exact starting law is already uniform and K preserves it, so
F2 exact is uniform there. These trivial boundary controls do not prove the
unresolved growing-length statement. d=2 odd lengths remain infeasible;
d>=3 odd feasible lengths remain unsupported by this frozen Sample, although
the kernel and pair lemma are valid on any nonempty fixed-length fiber.

## Falsification programme and dependencies

Exact tests must compare the complete GL2 and GL3 pair fibers against the
succinct cases, both directions of transport, and every row/symmetry entry of
tiny kernels. GL2,m4 has27 identity words; GL3,m3 has84. GL3,m4 can be included
if bounded. Finite connectivity is only a finite fact. Prefix ranks, label
frequencies, multiplicities, equal image/covector events, window-product ranks,
span dimensions, common fixed space, and repeated samples are word-level
controls; matching them proves no computational security. F1's cycle-repeat
attack remains a mandatory regression but need not survive the new update.

All proof dependencies are elementary finite linear algebra, exact conditional
counting, and the standard finite symmetric-matrix spectral contraction whose
argument is supplied above. No literature or group mixing theorem is invoked.
No claim transfers to Sp or the full symmetric group. CP-1 remains rejected:
no local-independence-to-global-product inference is used. Exact ideal bridge
sampling is restricted to tiny validation code, explicitly outside Sample.

## Additional exact controls

Expected fair random bits are O(md+d²+log(m+1)+T(d+log(m+1))): all rejection
probabilities above are bounded away from one uniformly in d>=2, and each
pair step draws at most two position indices, a wing/lazy bit and O(d) vector
bits on average. Strict caps enlarge this to a polynomial worst-case bound;
for example O(md³+d^4+T(d^5+d² log(m+1))) is conservative. Randomness is fresh
across all steps and calls. The algorithm makes no external-oracle queries.

The refresh really can cross pure-Hurwitz components, which preserve the
subgroup generated by the factors. For d>=3 embed a=(1,2), b=(1,4), t=(1,6)
in the first three coordinates. The word (a,b,t,a,b,t) is identity and its
factors generate a four-element subgroup whose nonidentity maps have image
line span(e1). Replace its first pair by a'=(6,6), b'=(7,6). Both are
transvections and a'b'=t=ab. The new generated subgroup contains a', whose
image line is span(e2+e3), so it differs from the old subgroup. Appending an
even number of a's embeds this move in every admitted even length. The move
has positive probability under the i=1,j=2 branch of K. At d=2, from the
all-a even identity word, refresh one adjacent aa to bb with b!=a; the
nontrivial generated subgroup changes. These are qualitative orbit-crossing
examples only; no lower bound on typical conductance follows.

Every individual position of F1 exact is a uniform symbol, despite its strong
word-level rejection. Indeed all GL transvections form one conjugacy class:
choose a basis beginning with u and a vector v with c(v)=1 to put I+uc into
one fixed rank-one Jordan form. Uniform conjugation therefore makes any fixed
symbol uniform. F2 exact retains these uniform one-position marginals because
its transport and uniform pair-fiber refresh commute in law with simultaneous
GL conjugation, so it preserves conjugation invariance of the starting word
law. This observation is not stationarity and does not control joint symbol
statistics. Strict variants inherit the stated negligible-error approximation.
